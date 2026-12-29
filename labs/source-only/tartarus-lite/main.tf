# STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed)
# Course: SYS-221 / SEC-311 (Tartarus-Lite Air-Gapped Synthetic Cyber Range IaC Blueprint)
# Target Toolchain: OpenTofu >= 1.8.0 with local libvirt / air-gapped private provider

terraform {
  required_version = ">= 1.8.0"

  required_providers {
    libvirt = {
      source  = "dmacvicar/libvirt"
      version = "~> 0.8.0"
    }
  }
}

variable "range_id" {
  description = "Unique synthetic cohort identifier for isolated Tartarus-Lite range instance."
  type        = string
  default     = "tartarus-lite-s4-cohort01"

  validation {
    condition     = can(regex("^[a-z0-9-]+$", var.range_id))
    error_message = "range_id must contain only lowercase alphanumeric characters and hyphens."
  }
}

variable "allow_external_egress" {
  description = "Constitutional kill-switch variable; MUST remain false to preserve air-gapped isolation."
  type        = bool
  default     = false

  validation {
    condition     = var.allow_external_egress == false
    error_message = "External internet egress is strictly prohibited in Tartarus-Lite ranges."
  }
}

variable "student_pod_count" {
  description = "Number of ephemeral synthetic student enclaves provisioned on the air-gapped bridge."
  type        = number
  default     = 4

  validation {
    condition     = var.student_pod_count >= 1 && var.student_pod_count <= 32
    error_message = "student_pod_count must lie between 1 and 32 per Tartarus-Lite node."
  }
}

locals {
  # RFC 1918 isolated non-routable range addressing (zero NAT, zero default gateway)
  control_cidr   = "10.240.10.0/24"
  synthetic_cidr = "10.240.20.0/24"
  telemetry_cidr = "10.240.30.0/24"
}

# 1. Air-Gapped Control-Plane Bridge (mode = "none" enforces zero host/WAN forwarding)
resource "libvirt_network" "tartarus_control" {
  name      = "${var.range_id}-control"
  mode      = "none"
  addresses = [local.control_cidr]
  autostart = true

  dns {
    enabled    = true
    local_only = true
  }

  lifecycle {
    precondition {
      condition     = var.allow_external_egress == false
      error_message = "Refusing to provision Tartarus-Lite control network with external egress enabled."
    }
  }
}

# 2. Synthetic Target & Exercise Subnet (strictly isolated from campus and internet)
resource "libvirt_network" "tartarus_synthetic_targets" {
  name      = "${var.range_id}-targets"
  mode      = "none"
  addresses = [local.synthetic_cidr]
  autostart = true

  dns {
    enabled    = true
    local_only = true
  }
}

# 3. Read-Only Telemetry Mirror & Collector Network (Aegis Commons training tap)
resource "libvirt_network" "tartarus_telemetry" {
  name      = "${var.range_id}-telemetry"
  mode      = "none"
  addresses = [local.telemetry_cidr]
  autostart = true
}

# 4. Ephemeral Student Range Storage Pool (snapshot-backed fast rollback)
resource "libvirt_pool" "tartarus_pool" {
  name = "${var.range_id}-pool"
  type = "dir"
  path = "/var/lib/libvirt/images/${var.range_id}"
}

resource "libvirt_volume" "nixos_base_image" {
  name   = "${var.range_id}-nixos-base.qcow2"
  pool   = libvirt_pool.tartarus_pool.name
  format = "qcow2"
  size   = 10737418240 # 10 GiB deterministic immutable base volume
}

resource "libvirt_volume" "student_ephemeral_disk" {
  count          = var.student_pod_count
  name           = "${var.range_id}-pod-${count.index}.qcow2"
  pool           = libvirt_pool.tartarus_pool.name
  base_volume_id = libvirt_volume.nixos_base_image.id
  format         = "qcow2"
}

resource "libvirt_domain" "student_enclave" {
  count  = var.student_pod_count
  name   = "${var.range_id}-enclave-${count.index}"
  memory = 2048
  vcpu   = 2

  disk {
    volume_id = libvirt_volume.student_ephemeral_disk[count.index].id
  }

  network_interface {
    network_id = libvirt_network.tartarus_synthetic_targets.id
  }

  network_interface {
    network_id = libvirt_network.tartarus_telemetry.id
  }
}

output "range_isolation_summary" {
  description = "Verification metadata confirming strictly air-gapped synthetic addressing."
  value = {
    range_id              = var.range_id
    allow_external_egress = var.allow_external_egress
    control_cidr          = local.control_cidr
    synthetic_cidr        = local.synthetic_cidr
    telemetry_cidr        = local.telemetry_cidr
    enclave_count         = var.student_pod_count
  }
}
