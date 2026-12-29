---
title: "Tartarus-Lite Air-Gapped IaC Blueprint"
last_verified: "2026-12-29"
---

# Tartarus-Lite — Air-Gapped Synthetic Cyber Range IaC Blueprint

> **STATUS — Source-Only Uncompiled Blueprint:** All files under `labs/source-only/tartarus-lite/` carry explicit uncompiled status headers because OpenTofu/libvirt, Kubernetes/SPIRE, and NixOS VM toolchains are not installed on this documentation host. These manifests serve as declarative reference blueprints for the **HeavenForge Tartarus Tier-4 Cyber Range** (`SYS-221`, `PRG-211`, `SEC-311`).

Return to [Labs Portal](index.md).

---

## Zero-Trust Air-Gapped Topology

```mermaid
flowchart LR
    subgraph HOST["Isolated Tartarus-Lite Hypervisor Node (Zero WAN Route)"]
        subgraph CTL["Control Bridge 10.240.10.0/24 (mode=none)"]
            SPIRE["SPIRE Server & CSI<br/>Trust Domain:<br/>tartarus-lite.chu.internal"]
            K8S["Control Plane<br/>PodSecurity: restricted"]
        end

        subgraph TGT["Synthetic Enclave Subnet 10.240.20.0/24 (mode=none)"]
            VM["NixOS Immutable VM<br/>(flake.nix · ip_forward=0)"]
            POD["synthetic-service Pod<br/>Non-Root · RO RootFS<br/>SPIFFE X.509-SVID"]
        end

        subgraph TEL["Telemetry Mirror 10.240.30.0/24 (mode=none)"]
            COL["telemetry-collector<br/>OTLP TCP/4317<br/>Default-Deny Allowlist"]
        end
    end

    WAN["Campus / Internet<br/>(Physically & Logically Severed)"]

    SPIRE -- "mTLS X.509-SVID" --> POD
    POD -- "Allowed Egress TCP/4317 Only" --> COL
    VM -. "Snapshot Reset (QCOW2)" .-> POD
    HOST -.-x|"allow_external_egress = false<br/>iptables FORWARD DROP"| WAN
```

---

## Declarative Blueprint Components

### 1. OpenTofu Network & Snapshot Provisioning (`labs/source-only/tartarus-lite/main.tf`)

- **Air-Gap Guardrails:** Enforces `variable "allow_external_egress"` with validation `var.allow_external_egress == false` plus a resource `lifecycle.precondition` preventing accidental NAT or external routing.
- **Three Non-Routable Bridges:** Provisions `tartarus_control` (`10.240.10.0/24`), `tartarus_synthetic_targets` (`10.240.20.0/24`), and `tartarus_telemetry` (`10.240.30.0/24`) using `mode = "none"` and `dns { local_only = true }`.
- **Fast Snapshot Rollback:** Backs ephemeral student enclaves (`student_ephemeral_disk`) by a shared immutable NixOS base QCOW2 image (`nixos_base_image`) so compromised synthetic pods reset cleanly between exercises.

### 2. Zero-Trust Kubernetes & SPIFFE/SPIRE Manifest (`labs/source-only/tartarus-lite/k8s-zero-trust.yaml`)

- **Namespace Hardening:** Enforces the Kubernetes `restricted` Pod Security Standard (`enforce`, `audit`, `warn`) on namespace `tartarus-lite` and disables automatic service-account token mounting (`automountServiceAccountToken: false`).
- **Cryptographic Workload Identity (NIST SP 800-207 Control/Data Plane & NPE Hardening):** Registers a `ClusterSPIFFEID` issuing short-lived X.509-SVIDs under trust domain `spiffe://tartarus-lite.chu.internal/ns/tartarus-lite/sa/<service-account>` mounted read-only via the SPIRE CSI driver, separating the Policy Engine/Administrator control plane from data-plane enforcement and mitigating static Non-Person Entity (NPE) credential theft (NIST SP 800-207 §3 & §5.7).
- **Default-Deny Microsegmentation:** Applies `default-deny-all` across all ingress and egress, opening solely TCP port `4317` from `app: synthetic-service` to `app: telemetry-collector`.
- **Container Least Privilege:** Runs `synthetic-service` as UID/GID `65532` with `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `RuntimeDefault` seccomp, and `capabilities.drop: [ALL]`.

### 3. Hermetic NixOS Enclave Flake (`labs/source-only/tartarus-lite/flake.nix`)

- **Reproducible System Closure:** Pins `nixpkgs` (`nixos-24.11`), disables mutable users (`users.mutableUsers = false`), disables DHCP, and builds a deterministic read-only `/nix/store` enclave image.
- **Defense-in-Depth Firewall & Sysctls:** Hardens kernel settings (`net.ipv4.ip_forward = 0`, `kernel.kptr_restrict = 2`, `kernel.unprivileged_bpf_disabled = 1`) and installs explicit `iptables` rules rejecting any non-`10.240.0.0/16` outbound traffic.
- **Sandboxed Telemetry Service:** Runs a synthetic heartbeat emitter under `DynamicUser = true`, `ProtectSystem = "strict"`, and an empty capability bounding set.

---

## Safety, Export Control & Legal Framing

1. **Isolated Synthetic Targets Only:** Tartarus-Lite hosts strictly synthetic educational workloads. Zero production infrastructure, live third-party software, or external scanning workflows are permitted.
2. **EU Dual-Use Regulation (EU) 2021/821 Alignment:** In accordance with CHU's Internal Compliance Programme and the November 20, 2026 Annex I replacement (*Commission Delegated Regulation (EU) 2026/2288*), physical and logical air-gapping prevents unintended Intangible Technology Transfers (ITT) and confines adversarial exercises to the supervised HeavenForge range under the **CHU Adversarial Covenant**.
3. **SLSA v1.2 Alignment:** Range base images built via Nix derivations (enforcing hermeticity as an institutional Foundry tightening beyond Build L3's minimum) and signed inside the Foundry target **SLSA v1.2 Build L3** (isolated build platform + unforgeable provenance) paired with **Source L3 / Source L4** (continuous technical controls and two-party review on protected infrastructure branches).

---

## Bibliography

1. Kevin Cardwell, *Building Virtual Pentesting Labs for Advanced Penetration Testing*, Packt Publishing, 2014 (ISBN `978-1-78328-477-1`).
2. Jeff Geerling, *Ansible for DevOps: Server and Configuration Management for Humans*, Midwestern Mac, 2020.
3. Yevgeniy Brikman, *Terraform: Up and Running* (3rd ed.), O'Reilly Media, 2022.
4. Scott Rose, Oliver Borchert, Stu Mitchell, and Sean Connelly, *Zero Trust Architecture* (NIST SP 800-207, DOI: `10.6028/NIST.SP.800-207`), National Institute of Standards and Technology, 2020.
5. Liz Rice and Michael Hausenblas, *Kubernetes Security*, O'Reilly Media, 2019; and Chris Dotson, *Practical Cloud Security* (2nd ed.), O'Reilly Media, 2023.
6. Cory Altheide and Harlan Carvey, *Digital Forensics with Open Source Tools*, Syngress, 2011.
7. Richard Bejtlich, *The Practice of Network Security Monitoring*, No Starch Press, 2013.
