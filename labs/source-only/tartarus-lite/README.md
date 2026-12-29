<!-- STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed) -->

# Tartarus-Lite — Air-Gapped Synthetic Cyber Range IaC Blueprint

> **STATUS:** Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed). These manifests serve as declarative reference blueprints for the **HeavenForge Tartarus Tier-4 Cyber Range** (`SYS-221`, `PRG-211`, `SEC-311`).

---

## 1. Synthetic Air-Gapped Scope & Constitutional Safety Boundary

Tartarus-Lite is a miniature, single-node reproducible blueprint of CyberHeaven University's air-gapped **Tartarus Cyber Range**. Every resource in this directory obeys three hard safety invariants:

1. **Zero External Routing:** `main.tf` enforces `allow_external_egress = false` via OpenTofu validation and `lifecycle.precondition`, configures `libvirt_network` bridges with `mode = "none"`, and restricts DNS to `local_only = true`. `flake.nix` independently enforces `ip_forward = 0` and rejects all non-`10.240.0.0/16` egress at the VM firewall layer.
2. **Zero-Trust Cryptographic Workload Identity:** `k8s-zero-trust.yaml` enforces the Kubernetes `restricted` Pod Security Standard, drops all Linux capabilities (`drop: [ALL]`), mounts a read-only root filesystem, enforces a namespace-wide `default-deny-all` `NetworkPolicy`, and binds workload identities via SPIFFE/SPIRE X.509-SVIDs (`spiffe://tartarus-lite.chu.internal/...`).
3. **Strict Dual-Use & Legal Boundary:** All targets deployed inside Tartarus-Lite are synthetic educational services. In alignment with **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced by *Commission Delegated Regulation (EU) 2026/2288*, effective November 20, 2026) and the **CHU Adversarial Covenant**, zero weaponized tooling, real third-party software targets, or internet-reachable hosts are ever provisioned.

---

## 2. Artifact Inventory

| File | Target Toolchain (Foundry / Tartarus Host) | Role |
| :--- | :--- | :--- |
| `main.tf` | OpenTofu `>= 1.8.0` + `dmacvicar/libvirt` | Provisions isolated control (`10.240.10.0/24`), synthetic target (`10.240.20.0/24`), and telemetry (`10.240.30.0/24`) virtual networks with QCOW2 snapshot rollback |
| `k8s-zero-trust.yaml` | Kubernetes `>= 1.30` + SPIRE CSI Driver | Enforces default-deny microsegmentation, SPIFFE workload identity, and non-root read-only container hardening |
| `flake.nix` | Nix `>= 2.24` (Flakes enabled) | Builds deterministic, immutable NixOS enclave images with kernel sysctl hardening and sandboxed systemd telemetry units |

---

## 3. Intended Verification Commands (On Equipped Tartarus Host)

```bash
# 1. Validate OpenTofu syntax and air-gapped preconditions (offline provider mirror)
tofu init -backend=false
tofu validate

# 2. Dry-run Zero-Trust Kubernetes manifests against an isolated range cluster
kubectl apply --dry-run=client -f k8s-zero-trust.yaml

# 3. Evaluate NixOS flake derivation deterministically
nix flake check --no-build
```
