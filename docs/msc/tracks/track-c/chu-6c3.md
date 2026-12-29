---
code: "CHU-6C3"
title: "Confidential GPU & Rack-Scale Architecture"
program: "msc"
semester: 2
discipline: "MSC-C"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Silicon"
prerequisites:
  - "CHU-503"
  - "CHU-6C1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
assessment:
  "Confidential Architecture & Attestation Protocol Exam": 25
  "Rack-Scale Confidential GPU & Boundary Audit Lab": 45
  "Attestation & Threat-Boundary Oral Defence": 20
  "Weekly Telemetry, Benchmarking & Threat-Model Critiques": 10
volatile_pct: 17
image: "../../../assets/images/courses/chu-6c3.webp"
last_verified: "2026-12-29"
---

# `CHU-6C3`: Confidential GPU & Rack-Scale Architecture

![CHU-6C3 Confidential GPU and Rack-Scale Architecture](../../../assets/images/courses/chu-6c3.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track C) | Semester 2 (Year 1) | `MSC-C` | `5` | `2.5` | `2-3-0` | **Tier 1** (Force-Multiplier) | Prometheus, Silicon | `17%` (`<=18%`) |

---

## Overview & 2031 Horizon

By 2029–2031, sovereign AI inference, multi-tenant frontier-model training, and autonomous cyber-defense workloads will execute overwhelmingly across multi-GPU, rack-scale accelerator fabrics hosted in hyperscale clouds, specialized neoclouds, and federated European compute consortia. Protecting proprietary foundation-model weights, regulated clinical or financial training corpora, and long-context agentic memory against a compromised host hypervisor, malicious data-center administrator, or co-resident tenant requires extending hardware-rooted Trusted Execution Environments (TEEs) beyond single CPU sockets across PCIe switches, high-bandwidth GPU memory (HBM), and rack-scale NVLink fabrics.

Commercial GPU Confidential Computing (GPU-CC) has crossed a decisive inflection point by December 2026. NVIDIA Hopper (`H100`, `H200`) and Blackwell (`B200`, `B300`) GPU-CC platforms are commercially deployed atop **Intel Trust Domain Extensions (TDX)** and **AMD Secure Encrypted Virtualization with Secure Nested Paging (SEV-SNP)** Confidential Virtual Machines (CVMs), and NVIDIA announced **Confidential Bare Metal (CBM)** in beta at GTC Berlin on October 21, 2026 to separate hardware-provider control planes from tenant host stacks without hypervisor virtualization overhead. Yet marketing headlines conceal sharp architectural realities that graduate security architects must measure rather than assume:
1. **Performance vs. Interconnect Bottlenecks:** While NVIDIA reported up to `98%` near-native inference throughput on selected workloads in July 2026, independent empirical benchmarking (August 2026 arXiv measurements on `B200 + Intel TDX`) and PCIe firewall/register studies (MLSys 2026 context) expose non-trivial PCIe bounce-buffer encryption overhead, host-to-device DMA latency penalties, and multi-GPU NVLink fabric scaling constraints—alongside hard operational exclusions in documented CC-VM configurations (no **MIG** multi-instance GPU partitioning, no **MPS** multi-process service, and no **GPUDirect RDMA**).
2. **Bidirectional Trust-Boundary Failures:** Remote attestation cryptographically proves firmware and boot measurements, **never** that guest software is bug-free. Cloud Security Alliance (CSA) technical analysis (November 2026) crystallizes the dual threat surface: **inside-out** guest application compromises (such as remote code execution inside an **SGLang** inference server running inside a Confidential VM, which accesses decrypted weights and prompts inside the enclave directly) versus **outside-in** CPU-TEE microarchitectural and hypervisor-interface attacks (**Mior `CVE-2026-0462`** and **Skyfall `CVE-2026-40671`** targeting AMD SEV-SNP, building on the **HECKLER** malicious-interrupt and **CacheWarp** selective-state-reset classes from USENIX Security). Crucially, as of late 2026, end-to-end compromise inheritance from a broken CPU-TEE directly into an isolated GPU-CC domain has **not yet been publicly demonstrated**, making rigorous measurement of the CPU-GPU trust coupling a prime frontier research problem.

`CHU-6C3` equips M.Sc. Track C engineers to architect, benchmark, attest, and adversarially audit confidential GPU clusters from single-node PCIe Protected-PCIe bridges up to rack-scale NVLink domains and Confidential Bare Metal topologies. Running inside CyberHeaven University's **Prometheus Sovereign AI Cluster** (local TDX/SEV-SNP + Hopper/Blackwell nodes) and **Silicon Lab**, students build end-to-end composite attestation verifiers, analyze PCIe/NVLink cryptographic state machines, execute both inside-out and outside-in boundary stress tests on synthetic isolated inference stacks, and evaluate sovereign build-versus-rent compute economics under EU AI Act and NIS2/DORA concentration-risk regimes.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6C3` (`>= 83%` of course content) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (CPU-TEE & GPU-CC Hardware Trust Architecture):** Formally specify the memory-encryption, integrity-protection, page-ownership, and root-of-trust mechanisms of Intel TDX (SEAM module, MKTME, PAMT), AMD SEV-SNP (PSP/ASP, Reverse Map Table RMP, VMPL privilege levels), and GPU Confidential Computing (GPU Hardware Root of Trust, SPDM sessions, bounce-buffer AES-GCM over PCIe, and rack-scale NVLink encryption domains).
2. **ILO-2 (Composite Remote Attestation & Key-Release Protocols):** Design and verify cryptographic multi-entity attestation chains binding CPU-TEE quotes (Intel DCAP / AMD VCEK), GPU hardware evidence (SPDM / NVIDIA Remote Attestation Service local/remote verifiers), and workload container measurements into nonce-bound, replay-resistant Key Broker Service (KBS) key-release policies.
3. **ILO-3 (Inside-Out vs. Outside-In Threat Modeling):** Rigorously partition the confidential-AI threat surface into inside-out guest software vulnerabilities (inference-engine RCE, prompt/tool injection, weight exfiltration via authorized APIs) and outside-in host/interconnect attacks (hypervisor interrupt injection, page-fault side channels, PCIe/MMIO register tampering, DMA replay, and CPU-TEE microarchitectural fault propagation).
4. **ILO-4 (Confidential Bare Metal, Interconnect Scaling & Operational Constraints):** Evaluate trade-offs between Confidential VMs, Confidential Containers, and Confidential Bare Metal (CBM) across multi-GPU tensor/pipeline-parallel workloads, quantitatively modeling throughput degradation, PCIe/NVLink encryption latency, and architectural gaps caused by unsupported MIG, MPS, and GPUDirect RDMA features.
5. **ILO-5 (Empirical Measurement, Defense-in-Depth & Hardening):** Instrument an isolated synthetic confidential LLM inference node to verify end-to-end attestation, enforce guest-side sandbox hardening (seccomp/capability confinement for inference engines), detect anomalous hypervisor/PCIe telemetry, and validate graceful key-revocation on attestation drift.
6. **ILO-6 (Sovereign Compute Economics, Compliance & Liability):** Perform total-cost-of-ownership (TCO) and concentration-risk analyses comparing owned confidential GPU clusters against hyperscale/neocloud rentals, and translate confidential-computing guarantees (and non-guarantees) into legally defensible EU AI Act Annex III, DORA operational-resilience, and contractual SLA assurances.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Confidential Architecture & Attestation Exam + Lab (`Build`, `Prove`) | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Rack-Scale Signature Lab (`Break`, `Defend`) + Weekly Critiques | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-5` | Rack-Scale Signature Lab (`Build`, `Defend`) + Oral Defence | Cybersecurity Implementer, Cybersecurity Researcher |
| `ILO-6` | Rack-Scale Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Supplies LLM/agentic serving architectures, inference-engine attack surfaces, and rigorous anti-contamination empirical evaluation methodology required to analyze inside-out confidential-AI failures.
- **`CHU-6C1` (Microarchitectural & Optical Fault Injection, Semester 1):** Supplies physical fault physics, speculative-execution leakage, and microarchitectural side-channel modeling directly underpinning outside-in CPU-TEE and PCIe/GPU boundary analysis.

### Math-to-Metal Traceability Chain

`CHU-6C3` links cryptographic protocol composition, bus-level hardware state machines, and queuing/economics mathematics to real multi-GPU data-center silicon:

1. **Authenticated Encryption & SPDM Session Algebra $\to$ PCIe/NVLink Hardware Engines:** AES-256-GCM nonce uniqueness and key-rotation counters over multi-terabyte-per-second DMA and NVLink transfers dictate hardware cipher-engine pipelining, bounce-buffer sizing, and replay-window enforcement (`2^32` vs. `2^64` frame limits before mandatory SPDM re-keying).
2. **Evidence Composition Graphs $\to$ Nonce-Bound Key Release:** Expressing composite CPU + GPU + guest-image attestation as a formal endorsement-and-evidence graph prevents relay, rollback, and split-world attacks where an untrusted host pairs a genuine GPU quote with a tampered non-confidential CPU VM.
3. **Microarchitectural Fault Models (`CHU-6C1`) $\to$ Hypervisor-Guest ABI Auditing:** Understanding asynchronous interrupt injection (`HECKLER`), cache/RMP state reset (`CacheWarp`), and SEV-SNP outside-in classes (`Mior`/`Skyfall`) connects physical/microarchitectural fault primitives directly to guest kernel hardening (`#VC`/`#VE` exception-handler validation) and Track D's TEE model checking (`CHU-6D3`).
4. **Stochastic Capacity & TCO Mathematics $\to$ Sovereign Compute Governance:** Break-even modeling (`215.8-day` pure CapEx parity between an owned `8× HGX H100` server at `~$285K` secondary OEM guide and AWS `p5.48xlarge` at `$55.04/h` = `$482,150/yr`, adjusted for power, cooling, colocation, operations, and neo-cloud `$1.88–$3.99/GPU-h` pricing) connects architectural security decisions directly to institutional survival and DORA/NIS2 sovereign cloud exit strategies.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours), `CHU-6C3` advances from single-node CPU-TEE fundamentals through GPU-CC interconnects, bidirectional attacks, and rack-scale Confidential Bare Metal engineering:

| Week | Module Topic & Confidential Systems Theory | Prometheus & Silicon Lab Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Confidential Computing Threat Model Evolution: From SGX Enclaves to Confidential VMs (Intel TDX, AMD SEV-SNP) & Sovereign AI | Provision isolated TDX/SEV-SNP guest VM on Prometheus lab cluster; inspect guest measurement registers (`MRTD` / `LAUNCH_DIGEST`) | Studio 1 (CPU-TEE Measurement Audit) |
| 2 | CPU-TEE Internals: Intel TDX SEAM/MKTME/PAMT vs. AMD SEV-SNP PSP/RMP/VMPL & Architectural Status of ARM CCA (Monitoring Note) | Inspect `#VE` (TDX) and `#VC` (SEV-SNP) paravisor/exception-handling paths in Linux guest kernel; trace untrusted hypervisor calls | Critique 1 (TDX vs. SEV-SNP TCB) |
| 3 | GPU Confidential Computing Foundations (Hopper H100/H200): Hardware Root of Trust, Secure Boot, Firmware Signing & Protected PCIe | Configure GPU-CC mode on Prometheus test node; verify SPDM 1.1/1.2 session establishment and PCIe bounce-buffer encryption | Studio 2 (SPDM & Protected PCIe Trace) |
| 4 | Blackwell (`B200`/`B300`) GPU-CC & Rack-Scale NVLink Encryption Domains: Multi-GPU Fabrics, NVSwitch Security & Key Synchronization | Analyze NVLink fabric attestation topology and compare single-GPU Protected PCIe vs. multi-GPU NVLink encrypted collective ops | Critique 2 (NVLink Scaling Bottlenecks) |
| 5 | Confidential Bare Metal (CBM — Beta Oct 2026): Splitting Hardware-Provider Control Plane from Tenant Host OS Without Hypervisor Tax | Model CBM firmware-lockdown, BMC isolation, and bare-metal secure-wipe lifecycle between sequential sovereign AI tenants | Signature Lab Milestone 1 (CBM Threat Model) |
| 6 | Composite Remote Attestation Architecture: Intel DCAP, AMD VCEK, NVIDIA NRAS/Local Verifiers, RIM/CoRIM & Key Broker Services (KBS) | Implement a Rust/Python composite attestation verifier binding CPU quote + GPU SPDM evidence + container digest to a single fresh nonce | Signature Lab Milestone 2 (Composite Verifier) |
| 7 | Operational Constraints & Multi-Tenancy Realities: Why MIG, MPS & GPUDirect RDMA Are Excluded in Documented CC-VMs | Benchmark synthetic inference throughput, token latency, and host-GPU transfer overhead under CC-enabled vs. non-CC modes on Prometheus | Critique 3 (Empirical Overhead Audit) |
| 8 | PCIe Firewalls, MMIO Register Attack Surfaces & Host-Device I/O Confusion (MLSys 2026 PCIe Analysis Context) | Audit synthetic GPU driver MMIO/BAR command-submission buffers for TOCTOU, unvalidated DMA descriptors, and PCIe register spoofing | Mid-Term Architecture & Attestation Exam |
| 9 | Outside-In CPU-TEE Threats I: Asynchronous Interrupt Injection (`HECKLER`), Selective State Reset (`CacheWarp`) & Page-Fault Side Channels | Analyze conceptual `#VC`/`#VE` exception validation gaps in synthetic isolated guest kernel harnesses; verify microcode/kernel mitigations | Studio 3 (`#VC`/`#VE` Hardening Audit) |
| 10 | Outside-In CPU-TEE Threats II: `Mior` (`CVE-2026-0462`), `Skyfall` (`CVE-2026-40671`) & Evaluating CPU-to-GPU Compromise Inheritance | Construct formal attack-propagation trees assessing whether host CPU-TEE faults can subvert GPU-CC key-release or PCIe session keys | Critique 4 (CPU-GPU Inheritance Analysis) |
| 11 | Inside-Out Confidential-AI Threats: Inference-Engine RCE (**SGLang** Case Study), Weight Extraction, Prompt/Tool Injection & AgBOM Drift | Deploy an intentionally vulnerable synthetic inference-wrapper container inside an attested Prometheus CVM; verify why attestation misses RCE | Signature Lab Milestone 3 (Inside-Out Test) |
| 12 | Defense-in-Depth Inside the Enclave: Least-Privilege Inference Sandboxing, Memory-Safe Frontends, Egress Filtering & Model-Weight Sealing | Harden the synthetic inference stack with seccomp-bpf, read-only rootfs, encrypted ephemeral swap disablement, and egress policy gateways | Studio 4 (Enclave Runtime Hardening) |
| 13 | GPU Microarchitectural & Physical Side Channels: Kernel-Launch Timing, HBM Contention, PCIe Traffic Analysis & Power/EM Leakage (`CHU-6C1` Link) | Measure whether packet-size/timing metadata over encrypted PCIe leaks output token lengths or MoE expert routing on synthetic workloads | Critique 5 (Encrypted-Bus Traffic Analysis) |
| 14 | Sovereign AI Compute Economics & Operational Resilience: Owned Cluster TCO vs. Cloud/Neocloud Pricing, Supply-Chain Attestation & Cold-Start | Run deterministic TCO sensitivity analysis (AWS on-demand vs. owned HGX vs. neo-cloud + power/cooling/colo) and SLSA v1.2 image attestation | Signature Lab Freeze (`Build` + `Prove`) |
| 15 | **Confidential Rack Crucible (`Break` & `Defend`):** Peer Bidirectional Boundary Audit (Attestation Relay, Inside-Out RCE & Telemetry Drift) | Swap attested Prometheus confidential-inference stacks with peer team; execute 48h relay, inside-out, and side-channel stress tests; patch | 48-Hour Boundary Breach & Remediation Report |
| 16 | Regulatory & Contractual Assurance (`Litigate`): EU AI Act High-Risk Data Governance, DORA Concentration Risk, CRA & Mock Oral Defences | Draft sovereign AI cloud-architecture legal brief distinguishing hardware attestation from software correctness; conduct practice vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = independent review and benchmark validation; Weeks 18–20 = Confidential Architecture Exam and 30-minute individual Attestation & Threat-Boundary Oral Defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6C3` is the **Rack-Scale Confidential GPU & Boundary Audit Lab**, executed inside CyberHeaven University's isolated **Prometheus Sovereign AI Cluster** (using local TDX/SEV-SNP + Hopper/Blackwell GPU-CC test nodes or calibrated confidential-VM emulation slices where physical B200 slots are scheduled in shared cohorts).

### Build

Students engineer an end-to-end **Zero-Trust Confidential Inference Service** combining hardware attestation, enclave-internal hardening, and deterministic telemetry:

1. **Composite CPU + GPU Remote Attestation Verifier & Key Broker (`kbs-verify`):** Built in Rust (with signed Git provenance and Tier 1 audit logs), validating (a) fresh 256-bit verifier-generated nonce binding across both CPU-TEE quote (TDX DCAP / SEV-SNP VCEK certificate chain) and GPU SPDM attestation evidence (RIM/CoRIM reference integrity manifests), (b) exact boot/initrd/container image digest (`SLSA v1.2 Build L3` provenance verified), and (c) TCB firmware security-version-number (SVN) floors before releasing AES-256-GCM model-weight decryption keys over an attested TLS channel.
2. **Hardened Confidential Inference Runtime:** Wraps an open-weights small LLM inference engine inside an attested Confidential VM/Container with strict guest-internal defense-in-depth: read-only root filesystem, strict `seccomp-bpf` / Landlock sandboxing on API parsers, disabled debug/shell endpoints, strict outbound egress allow-listing (blocking arbitrary HTTP exfiltration of decrypted weights even under parser bug), and encrypted-memory-only weight loading.
3. **PCIe/Attestation Telemetry & Benchmark Harness:** Continuously records throughput (`tokens/s`), TTFT/TPOT latency, PCIe bounce-buffer transfer times, host-to-guest interrupt anomalies (`#VC`/`#VE` rates), and attestation-freshness heartbeats, comparing non-CC baseline against GPU-CC enabled execution.

### Prove

Before adversarial testing, teams submit four formal and quantitative assurance proofs:

1. **Composite Nonce-Binding Protocol Proof:** Model the CPU-TEE + GPU-CC + KBS key-release protocol in a symbolic protocol checker (or formal state-transition proof), proving that an untrusted host cannot perform a **split-world relay attack** (combining a genuine GPU quote from Machine A with a non-confidential VM on Machine B) or replay an expired attestation quote after downgrading firmware.
2. **Trust-Boundary Separation Matrix:** Formally classify every data asset (model weights, user prompts, KV cache, SPDM session keys, TLS private keys) against both inside-out (malicious prompt / inference-server RCE) and outside-in (malicious hypervisor / BMC / PCIe interposer) adversaries, explicitly identifying which controls fail open versus fail closed.
3. **CC-VM Operational-Constraint Capacity Proof:** Quantitatively prove workload scheduling and latency SLO feasibility without MIG, MPS, or GPUDirect RDMA—calculating the memory/utilization tax of whole-GPU exclusive tenant assignment and encrypted bounce-buffer staging.
4. **Encrypted-Bus Leakage Bound:** Derive an analytical bound on what an untrusted host observing only encrypted PCIe DMA transfer sizes and kernel-launch inter-arrival times can infer about token count or Mixture-of-Experts (MoE) routing, proving the padding/bucketing overhead required to cap leakage.

### Break

In Week 15's 48-hour **Confidential Rack Crucible**, peer Break-teams receive a competing team's attested service deployment inside isolated Prometheus test namespaces (with a simulated untrusted-host harness and synthetic seeded vulnerabilities) and test both sides of the trust boundary:

1. **Attestation Relay & Rollback Probe (Outside-In):** Using the simulated untrusted-host proxy, attempt to replay stale GPU/CPU quotes, strip TCB SVN checks, desynchronize CPU and GPU nonces, or supply an unverified cloud/neocloud GPU quote (mirroring real-world external B200 TDX providers lacking verified GPU attestation as of November 2026) to trick `kbs-verify` into releasing model keys.
2. **Inside-Out Inference-Server Compromise Simulation (SGLang Class):** Exploit a deliberately seeded synthetic serialization/API parser flaw inside the guest inference frontend (strictly isolated synthetic code, zero real external targets) to test whether an inside-out guest compromise can read decrypted model weights or exfiltrate sensitive synthetic prompts past the guest's internal sandbox and egress gateway.
3. **Encrypted-PCIe Side-Channel Measurement:** From the untrusted host telemetry monitor, capture encrypted PCIe transfer timing and sizes during inference on synthetic prompt classes to test whether token lengths or routing decisions remain distinguishable despite AES-GCM encryption.
4. **Hypervisor-Interface Anomaly Injection:** Inject synthetic abnormal `#VC`/`#VE` interrupt bursts or memory-reclaim delays (modeling `HECKLER`/`CacheWarp` disruption patterns conceptually) to verify whether the guest monitoring plane detects abnormal host interference and triggers fail-closed key zeroization.

### Defend

Teams patch every exposed flaw across verifier, guest runtime, and telemetry planes:

- **Cryptographically Coupled Verifier Hardening:** Enforce strict single-nonce cryptographic binding (`H(nonce || tls_exporter_pubkey)`), mandatory certificate-revocation checking (CRL/OCSP cached offline for air-gapped reliability), minimum TCB SVN enforcement for both CPU microcode and GPU VBIOS, and strict rejection of unattested GPUs.
- **Inside-Out Blast-Radius Containment:** Split the untrusted API/serialization frontend into a separate sandboxed compartment/process holding zero file descriptors or memory mappings to the raw model-weight tensor buffers, enforce strict egress-proxy filtering preventing bulk weight exfiltration, and require `SLSA v1.2 Build L3` + `Source L4` two-party review for inference-runtime updates.
- **Traffic-Padding & Interrupt-Rate Guardrails:** Implement fixed-bucket response padding / constant-cadence streaming to suppress token-length PCIe side channels, and deploy guest-side `#VC`/`#VE` rate watchdogs that halt key usage and zeroize weights upon sustained hypervisor-interface tampering.

### Litigate

Confidential computing is frequently oversold in procurement contracts as an absolute compliance shield. Each team submits a **Sovereign AI Infrastructure Legal, Economic & Compliance Brief** addressing:

- **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744):** Distinguish clearly between hardware-rooted data-in-use confidentiality (protecting training/inference data from the cloud operator) and high-risk AI conformity obligations (data quality, logging, human oversight, Annex III conformity due **December 2, 2027**; Annex I **August 2, 2028**; Art. 50 transparency active **August 2, 2026**), proving why a TEE never excuses an insecure inference engine (`SGLang` lesson).
- **DORA & Sovereign Concentration-Risk Analysis:** Combine Prometheus empirical overhead measurements with a transparent build-vs-rent TCO comparison (clearly labeling AWS `p5.48xlarge` `$55.04/h` vs. secondary OEM hardware guides and neo-cloud `$1.88–$3.99/GPU-h` sensitivity bands, including power, cooling, colocation, and depreciation) to advise a European financial or public-sector board on avoiding hyperscaler lock-in.

---

## Assessment & Rubric

`CHU-6C3` is designated **Tier 1 (Force-Multiplier Orchestration with Mandatory Verification)** for lab engineering and benchmarking, paired with **Tier 0** air-gapped closed-book examination and live oral interrogation. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Confidential Architecture & Attestation Protocol Exam** | `25%` | 2.5-hour closed-book Tier 0 exam (TDX/SEV-SNP/GPU-CC architecture, SPDM attestation protocols, inside-out vs. outside-in failure modes) | `>= 60%` |
| **Rack-Scale Confidential GPU & Boundary Audit Lab** | `45%` | Composite verifier (`Build`), protocol/leakage proofs (`Prove`), 48h bidirectional audit (`Break`), hardened runtime (`Defend`), sovereign TCO/legal brief (`Litigate`) | `>= 65%` |
| **Attestation & Threat-Boundary Oral Defence** | `20%` | 30-minute individual Tier 0 viva examining own `kbs-verify` code, benchmark plots, AI audit logs, and attack-tree reasoning | `>= 65%` |
| **Weekly Telemetry, Benchmarking & Threat-Model Critiques** | `10%` | Bi-weekly reproducible Prometheus measurement notebooks and primary-paper critiques | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Composite Attestation Rigor** | Airtight nonce-bound CPU + GPU + image verifier with SVN floors, revocation handling, and formal split-world proof | Verifies both CPU and GPU quotes cleanly with minor gaps in revocation or TCB-floor policy enforcement | Verifies CPU quote only or fails to cryptographically bind GPU SPDM evidence to the same TLS session | Trusts self-reported host claims, omits nonce binding, or fails verification |
| **Bidirectional Threat Depth** | Rigorously demonstrates and defends against both inside-out (SGLang-class) and outside-in (relay/interrupt/traffic) threats | Covers both sides of the trust boundary effectively with minor gaps in side-channel padding or anomaly detection | Treats TEE as a magic security box or addresses only one side of the trust boundary | Misstates TEE guarantees or ignores guest software RCE exposure |
| **Empirical Benchmark & TCO Integrity** | Reproducible Prometheus measurements with confidence intervals, honest CC-VM limits (no MIG/MPS/RDMA), and full-TCO transparency | Accurate throughput/latency measurements and realistic cost sensitivity bands | Cherry-picked benchmarks ignoring bounce-buffer latency, power/colo TCO, or hardware limits | Unreproducible numbers or uncritical repetition of vendor marketing claims |
| **Tier 0 Oral Defence** | Traces every line of `kbs-verify`, distinguishes demonstrated vs. undemonstrated CPU-to-GPU inheritance, and defends Tier 1 AI verification logs | Explains architecture, measurements, and legal nuances accurately with minor prompting | Confuses SEV-SNP RMP with TDX PAMT or conflates attestation with software correctness | Cannot explain own verifier code or AI-assisted scripts |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Attestation & Threat-Boundary Oral Defence**, examiners challenge the student using questions drawn from (and perturbed from) this 10-question bank:

1. **Split-World Attestation Relay Attack:** *Suppose a Key Broker Service verifies a valid Intel TDX quote and a valid NVIDIA GPU SPDM quote independently, checking that both contain the same freshness nonce, yet fails to bind the GPU's SPDM certificate hash or session key into the CPU-TEE's `REPORTDATA` / TLS channel. Show exactly how a malicious cloud host executes a relay attack to steal decrypted model weights.*
   - *Expected Mastery:* Demonstrates forwarding the verifier's nonce to a genuine GPU-CC instance while executing the workload inside a colluding or non-confidential host bridge; specifies binding the ephemeral TLS public key and GPU evidence digest directly inside the CPU quote's `REPORTDATA`.
2. **Why Remote Attestation Cannot Stop an Inside-Out SGLang-Class RCE:** *An enterprise architect argues that deploying an LLM serving stack inside an attested Blackwell B200 + TDX Confidential VM eliminates the risk of prompt-triggered or API-parser remote code execution stealing model weights. Refute this argument precisely and specify three enclave-internal mitigations.*
   - *Expected Mastery:* Explains that attestation measures only initial boot/image hashes, not absence of runtime bugs in the serving engine; once RCE occurs inside the CVM, the process holds authorized access to plaintext weights in enclave memory; specifies privilege-separated frontend/tensor-engine processes, strict seccomp/egress controls, and minimal memory-safe parsers.
3. **Outside-In CPU-TEE Failures (`Mior`, `Skyfall`, `HECKLER`, `CacheWarp`) & GPU-CC Inheritance:** *Explain the core mechanism of an outside-in hypervisor-interface attack on AMD SEV-SNP (e.g., malicious interrupt injection or selective state reset). Why does late-2026 security guidance still carefully distinguish demonstrated CPU-TEE compromises from CPU-to-GPU-CC compromise inheritance?*
   - *Expected Mastery:* Explains hypervisor control over asynchronous event injection (`#VC`/interrupts) and memory/cache management; notes accurately that while a compromised CPU-TEE guest kernel controls the GPU driver and SPDM endpoint (creating a theoretical inheritance path), direct end-to-end GPU-CC compromise inheritance from `Mior`/`Skyfall` had not yet been publicly demonstrated as of November 2026, requiring both microcode patching and architectural compartmentalization.
4. **Confidential Bare Metal (CBM) vs. Confidential VMs:** *Why did NVIDIA introduce Confidential Bare Metal (beta October 2026) alongside TDX/SEV-SNP Confidential VMs? What trust boundary shifts when removing the hypervisor, and what new firmware/BMC scrubbing risks emerge between tenants?*
   - *Expected Mastery:* Explains elimination of hypervisor virtualization tax and improved bare-metal orchestration for frontier model builders leasing dedicated nodes; identifies BMC/UEFI/NIC/SSD persistence risks requiring hardware-enforced root-of-trust attestation, full NVMe/HBM/NIC cryptographic wipe, and locked firmware measurement on tenant handover.
5. **Protected PCIe vs. Rack-Scale NVLink Confidentiality:** *Contrast the performance and security architecture of single-node Protected PCIe (host-to-GPU AES-GCM bounce buffers) against rack-scale NVLink encryption (e.g., Blackwell NVL72 domains). Why does multi-GPU tensor parallelism suffer disproportionately when only PCIe is protected?*
   - *Expected Mastery:* Explains that tensor-parallel AllReduce collectives saturate high-bandwidth NVLink links; without hardware-encrypted NVLink domains, inter-GPU communication would either fall back to slow encrypted PCIe bounce buffers or expose plaintext activations on physical NVLink cables/switches.
6. **Operational Impact of Missing MIG, MPS & GPUDirect RDMA:** *Documented CC-VM configurations omit Multi-Instance GPU (MIG), Multi-Process Service (MPS), and GPUDirect RDMA. How does each omission alter either multi-tenant cluster utilization or distributed multi-node training latency?*
   - *Expected Mastery:* Missing MIG/MPS prevents hardware-partitioned sub-GPU sharing across distrusting tenants (forcing whole-GPU allocation and stranding compute on small models); missing GPUDirect RDMA forces inter-node network traffic through CPU bounce buffers, inflating AllReduce tail latency.
7. **Encrypted-PCIe Traffic Analysis:** *Even with AES-256-GCM encrypting every byte crossing the PCIe bus between a TDX guest and an H200/B200 GPU, how can an untrusted host still infer private attributes of an LLM query or Mixture-of-Experts forward pass, and what is the latency cost of mitigating it?*
   - *Expected Mastery:* Explains packet-length, transfer-count, and kernel-duration metadata leakage revealing output token count, prompt bucket, or sparse expert activation; analyzes constant-size bucketing and dummy-transfer padding latency penalties.
8. **Evaluating `98%` Throughput Claims Scientifically:** *A vendor blog claims up to `98%` throughput in GPU-CC mode, whereas an independent academic benchmark measures markedly higher overhead on a specific `B200 + TDX` workload. Identify three workload parameters that explain this divergence without either measurement being fabricated.*
   - *Expected Mastery:* Identifies compute-bound large-batch decode (amortizing PCIe encryption) vs. I/O-bound small-batch prefill / frequent CPU-GPU synchronization / cross-node collectives without GPUDirect RDMA / large prompt-transfer ratios.
9. **Sovereign GPU Cluster TCO & Concentration Risk:** *Walking through CHU's Prometheus cluster model (`8× HGX H100` at `~$285K` secondary OEM guide vs. AWS `p5.48xlarge` at `$55.04/h`), explain why the `215.8-day` pure-CapEx break-even figure is incomplete and how power/cooling/colocation and neo-cloud pricing (`$1.88–$3.99/GPU-h`) change a European institution's build-vs-rent decision.*
   - *Expected Mastery:* Accounts for 10+ kW rack power/cooling OpEx, colocation, SRE labor, 3–4 year depreciation, hardware residual value, and utilization factor—plus DORA/sovereign attestation requirements where external providers may lack verifiable GPU attestation.
10. **Live `kbs-verify` Perturbation:** *Examiner points to the certificate-chain and RIM verification module in the student's `kbs-verify` Rust code: "If an adversary intercepts the NRAS/verifier JSON response over a misconfigured TLS proxy or omits the firmware SVN check, which exact assertion in your code fails—and how did you independently verify any Tier 1 AI-generated parser lines?"*
    - *Expected Mastery:* Points to exact signature-verification and minimum-SVN policy lines, explains pinned root certificates/local verification, and produces the signed Git commit and test suite verifying personal comprehension.

---

## AI Policy

`CHU-6C3` is designated **Tier 1 (Force-Multiplier Orchestration with Mandatory Verification)** for laboratory development, protocol automation, and benchmark analytics, bounded by **Tier 0** air-gapped accountability for examinations and oral defenses:

- **Tier 1 Permitted Workflows:** Students are encouraged to orchestrate coding agents and LLM assistants to scaffold SPDM/CoRIM JSON parsers, generate synthetic telemetry stress harnesses, automate Prometheus throughput sweeps, and explore formal attack trees. Every Tier 1 deliverable MUST include a **signed Git provenance trail**, complete **prompt/agent audit log**, and documented **independent verification checks** (unit/fuzz tests, negative attestation-relay tests, and manual review of every cryptographic check).
- **Tier 0 Mandatory Checkpoints:** The Confidential Architecture Exam and the 30-minute Attestation & Threat-Boundary Oral Defence operate strictly air-gapped with zero AI assistance; inability to trace one's own `kbs-verify` verification logic triggers formal academic integrity review.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion recognition (**EU AI Act Art. 5**); any formative practice-viva aid respects **Art. 50** upfront disclosure (active August 2, 2026), human-only final evaluation, and **Digital Omnibus Reg. (EU) 2026/1744** high-risk timelines (`2 Dec 2027` Annex III, `2 Aug 2028` Annex I).

---

## Safety & Dual-Use Scope

`CHU-6C3` trains defensive confidential-computing architects and evaluates boundary failures strictly within isolated institutional infrastructure:

- **Isolated Prometheus & Silicon Lab Scope Only:** All attestation-relay tests, synthetic inside-out inference-wrapper compromises, and `#VC`/`#VE` anomaly injections execute exclusively against CHU-owned, air-gapped Prometheus nodes and deliberately seeded synthetic containers. Zero production cloud providers, live neocloud tenants, or third-party AI APIs are ever probed or targeted.
- **Defender-Framed Vulnerability Science:** Discussions of real-world vulnerabilities (`HECKLER`, `CacheWarp`, `Mior`, `Skyfall`, `SGLang`) remain strictly architectural, conceptual, and mitigation-focused—never distributing weaponized hypervisor exploits or commercial CVM breakouts.
- **Export & Disclosure Governance:** High-performance accelerator cryptography, dual-use compute hardware benchmarks, and any incidental open-source attestation-verifier bugs discovered during research follow **EU Dual-Use Regulation (EU) 2021/821** (incorporating the November 20, 2026 Annex I update via **Commission Delegated Regulation (EU) 2026/2288**), the **CHU Adversarial Covenant**, and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**.

---

## Readings & Resources

### Primary Technical Specifications & Industry Architecture Papers
1. **NVIDIA Corporation**, *Confidential Computing on NVIDIA H100 GPUs for Secure and Trustworthy AI* (Technical Whitepaper, 2023–2024) and *NVIDIA Blackwell Confidential Computing & Confidential Bare Metal Documentation* (2025–2026) — Core architecture of GPU Hardware Root of Trust, SPDM sessions, Protected PCIe, NVLink encryption domains, and CBM — [https://www.nvidia.com/en-us/data-center/solutions/confidential-computing/](https://www.nvidia.com/en-us/data-center/solutions/confidential-computing/).
2. **Intel Corporation**, *Intel Trust Domain Extensions (Intel TDX) Module Architecture Specification* — Canonical architectural specification covering SEAM mode, MKTME memory encryption, PAMT ownership tracking, and `#VE` exception handling — [https://www.intel.com/content/www/us/en/developer/tools/trust-domain-extensions/documentation.html](https://www.intel.com/content/www/us/en/developer/tools/trust-domain-extensions/documentation.html).
3. **AMD**, *AMD SEV-SNP: Strengthening VM Isolation with Integrity Protection and More* (Whitepaper, 2020–2024) — Canonical design of the Reverse Map Table (RMP), VMPL privilege levels, and VCEK hardware attestation chains — [https://www.amd.com/en/developer/sev.html](https://www.amd.com/en/developer/sev.html).
4. **DMTF**, *Security Protocol and Data Model (SPDM) Specification (DSP0274)* and **IETF RATS Working Group**, *RFC 9334: Remote ATtestation procedureS (RATS) Architecture* (January 2023) — Standard device attestation transport and formal Attester/Verifier/Relying-Party roles — [https://www.rfc-editor.org/rfc/rfc9334](https://www.rfc-editor.org/rfc/rfc9334).

### Peer-Reviewed Security & Systems Research
5. **Benedict Schlüter, Supraja Sridhara, Mark Kuhne, Andrin Bertschi, and Shweta Shinde**, *HECKLER: Breaking Confidential VMs with Malicious Interrupts*, USENIX Security Symposium 2024 — Foundational demonstration of outside-in interrupt injection attacks against SEV-SNP and TDX CVMs — [https://www.usenix.org/conference/usenixsecurity24/presentation/schl%C3%BCter](https://www.usenix.org/conference/usenixsecurity24/presentation/schl%C3%BCter).
6. **Ruiyi Zhang, Lukas Gerlach, Daniel Weber, Lorenz Hetterich, Youheng Lü, Andreas Kogler, and Michael Schwarz**, *CacheWarp: Software-based Fault Injection using Selective State Reset*, USENIX Security Symposium 2024 — Demonstrates hypervisor-induced architectural state-reset fault injection against AMD SEV-ES/SEV-SNP — [https://www.usenix.org/conference/usenixsecurity24/presentation/zhang-ruiyi](https://www.usenix.org/conference/usenixsecurity24/presentation/zhang-ruiyi).
7. **Amean Asad and Ansgar Grunseid**, *Benchmarking Confidential Computing Performance on NVIDIA Blackwell GPUs*, arXiv:2608.26575 (August 2026) — Independent empirical measurements of Blackwell B200 + Intel TDX and NVLink throughput/latency overhead complementing NVIDIA's July 2026 throughput reports and MLSys 2026 PCIe register/firewall analyses — [https://arxiv.org/abs/2608.26575](https://arxiv.org/abs/2608.26575).
8. **Cloud Security Alliance (CSA)**, *Confidential AI & GPU-CC Threat Analysis Note* (November 2026) — Synthesizes inside-out guest compromises (SGLang RCE), outside-in CPU-TEE flaws (`Mior CVE-2026-0462`, `Skyfall CVE-2026-40671`), and the current undemonstrated status of CPU-to-GPU-CC compromise inheritance — [https://cloudsecurityalliance.org/](https://cloudsecurityalliance.org/).
9. **Confidential Computing Consortium (Linux Foundation)**, *A Technical Analysis of Confidential Computing* (v1.3+, Linux Foundation) — Standard taxonomy of hardware-based TEE properties, attestation models, and deployment patterns — [https://confidentialcomputing.io/](https://confidentialcomputing.io/).

---

## Living Syllabus Frontier Layer (`17%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`17%`** of `CHU-6C3` (`volatile_pct: 17`, strictly `<= 18%`) captures fast-moving confidential-GPU hardware releases, interconnect disclosures, and empirical vulnerability tracking, updated annually via Git-versioned Curriculum-CI as of **`2026-12-29`**:

- **Hardware & Interconnect Release Baseline (`2026-12-29`):** Covers commercially available NVIDIA `H100`, `H200`, `B200`, and `B300` GPU-CC platforms, **Confidential Bare Metal (CBM)** beta (announced GTC Berlin, October 21, 2026), July 2026 NVIDIA `98%` throughput claims contrasted with independent August 2026 arXiv `B200 + TDX` / NVLink measurements, and documented CC-VM exclusions (no MIG, MPS, or GPUDirect RDMA). **ARM CCA** production confidential-GPU status is explicitly flagged as unverified in 2026 baseline sources and placed on the Curriculum-CI watchlist for annual reassessment.
- **Live Vulnerability & Inheritance Watchlist:** Tracks **SGLang** inside-out RCE lessons alongside **Mior (`CVE-2026-0462`)** and **Skyfall (`CVE-2026-40671`)** outside-in SEV-SNP disclosures (CSA November 2026 note), monitoring whether any peer-reviewed research demonstrates end-to-end CPU-TEE-to-GPU-CC compromise inheritance in 2027+.
- **Sovereign Economics & Regulatory Refresh:** Refreshes cloud/neocloud GPU pricing sensitivity bands (clearly marked as secondary market guides: AWS `p5.48xlarge` `$55.04/h`, owned `8× HGX H100` `~$285K`, neo-cloud `$1.88–$3.99/GPU-h`) alongside **EU AI Act Omnibus Reg. (EU) 2026/1744** milestones (`2 Dec 2027` Annex III, `2 Aug 2028` Annex I) and **SLSA v1.2** (`Build L3` + `Source L3/L4`).

---

## Diagrams

### Confidential GPU & Rack-Scale Trust Boundaries (Inside-Out vs. Outside-In)

```mermaid
flowchart TB
    subgraph HOST["Untrusted Host & Cloud Provider Control Plane (Outside-In Threat Surface)"]
        HYP["Host Hypervisor / BMC / PCIe Root Complex<br/>(Interrupt Injection: HECKLER · State Reset: CacheWarp · Mior/Skyfall)"]
        NET["Host NIC / Storage<br/>(No GPUDirect RDMA in CC-VM)"]
    end

    subgraph CVM["CPU-TEE Domain (Intel TDX / AMD SEV-SNP)"]
        GK["Attested Guest Kernel (#VE / #VC Hardened)"]
        FE["Sandboxed Inference Frontend<br/>(Inside-Out SGLang-Class RCE Boundary)"]
        DRV["Confidential GPU Driver + SPDM Initiator"]
    end

    subgraph GPU["GPU-CC Hardware Domain (Hopper / Blackwell / CBM)"]
        ROT["GPU Hardware Root of Trust + SPDM Responder"]
        HBM["Encrypted HBM Weights & KV Cache<br/>(No MIG / No MPS in Documented CC-VM)"]
        NVL["Encrypted Rack-Scale NVLink Fabric<br/>(Multi-GPU Collectives)"]
    end

    subgraph VER["Relying Party & Key Broker Service (KBS)"]
        KBS["kbs-verify: Nonce-Bound CPU Quote +<br/>GPU SPDM/CoRIM + SLSA v1.2 Digest -> Key Release"]
    end

    HYP -. "Outside-In Boundary" .-> CVM
    FE --> DRV
    DRV -- "Protected PCIe (AES-256-GCM Bounce Buffers)" --> ROT
    ROT --> HBM
    HBM <--> NVL
    GK -- "Composite Evidence (Single Nonce)" --> KBS
    ROT -- "SPDM Evidence" --> KBS
    KBS -- "Attested TLS Model Key Release" --> CVM
```

### Rack-Scale Confidential GPU Audit — Five-Phase Lab Pipeline

```mermaid
flowchart LR
    B["1. BUILD (Tier 1)<br/>Rust kbs-verify Verifier,<br/>Hardened Inference CVM &<br/>Prometheus Telemetry Rig"] --> P["2. PROVE<br/>Split-World Relay Proof,<br/>Bidirectional Threat Matrix<br/>& PCIe Leakage Bounds"]
    P --> BR["3. BREAK (48h Prometheus)<br/>Peer Quote Relay, Synthetic<br/>Inside-Out RCE, PCIe Timing<br/>& #VC/#VE Burst Stress"]
    BR --> D["4. DEFEND<br/>Nonce-TLS Coupling, Split<br/>Frontend/Weights, Traffic<br/>Padding & Key Zeroization"]
    D --> L["5. LITIGATE & VIVA<br/>EU AI Act / DORA Brief,<br/>Full-TCO Build-vs-Rent Model<br/>& 30-Min Tier 0 Viva"]
```
