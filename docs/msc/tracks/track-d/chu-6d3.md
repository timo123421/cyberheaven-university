---
code: "CHU-6D3"
title: "Hypervisor & TEE Model Checking"
program: "msc"
semester: 2
discipline: "MSC-D"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Prometheus"
prerequisites:
  - "CHU-502"
  - "CHU-6D1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
assessment:
  "Tier 0 Air-Gapped Model-Checking & TEE Invariant Exam": 30
  "Five-Phase Hypervisor & TEE Isolation Crucible": 40
  "Live Chalkboard & Model-Checker Oral Defence": 20
  "Weekly TLA+, Apalache & Kani Verification Sets": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6d3.webp"
last_verified: "2026-12-29"
---

# `CHU-6D3`: Hypervisor & TEE Model Checking

![CHU-6D3 Hypervisor and Trusted Execution Environment Model Checking](../../../assets/images/courses/chu-6d3.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track D) | Semester 2 | `MSC-D` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry, Prometheus | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Modern cloud infrastructure and sovereign AI clusters rest on a thin boundary of hypervisor code and hardware Trusted Execution Environments (TEEs): Intel Trust Domain Extensions (**TDX**), AMD Secure Encrypted Virtualization with Secure Nested Paging (**SEV-SNP**), and confidential GPU nodes (Nvidia H100/H200/B200/B300 CC and Confidential Bare Metal announced in beta in October 2026). When that isolation boundary breaks, multi-tenant cloud workloads, regulated health and financial records, and proprietary AI model weights collapse simultaneously.

Events verified through December 2026 expose why architectural checklists alone cannot secure virtualization and confidential computing. In November 2026, two landmark hardware-firmware disclosures against AMD SEV-SNP demonstrated **outside-in** isolation failure even under hardened host configurations: **Mior (`CVE-2026-0462` / AMD-SB-3059)** exploited insufficient granularity of access control in AMD SEV firmware to redirect MMIO accesses over Infinity Fabric via a PCIe device (*Device-as-Memory*)—coordinating hypervisor, BIOS/UEFI, and a PCIe device to tamper with encrypted guest memory and forge attestation reports; **Skyfall (`CVE-2026-40671` / AMD-SB-3061)** exploited incomplete microarchitectural cleanup during `VMRUN` error handling to leak guest register state and disk-encryption keys via transient execution. Simultaneously, Cloud Security Alliance analyses in November 2026 documented **inside-out** remote code execution flaws inside high-performance confidential AI inference engines such as **SGLang** running within Confidential VMs—demonstrating starkly that hardware attestation verifies launch measurements against a hostile host, yet offers zero defense against unverified guest software inside the enclave. Meanwhile, documented Confidential VM configurations continue to omit MIG, MPS, and GPUDirect RDMA, CPU-TEE compromise inheritance into GPU-CC remained undemonstrated as of late 2026, and **ARM CCA** deployment assurance status remained unverified in primary 2026 baseline sources and is therefore tracked conservatively as an architectural study topic rather than an unverified maturity claim.

`CHU-6D3` bridges production virtualization defense-in-depth with rigorous formal verification and symbolic model checking. Students synthesize classical enterprise hypervisor isolation invariants—KVM/QEMU user-space confinement, **sVirt / SELinux Multi-Category Security (MCS)** labeling, **IOMMU / VFIO** DMA address translation, virtual-switch segmentation, and VM lifecycle hardening—with landmark verified hypervisor architectures (**CertiKOS**, **Komodo**, **SeKVM**, **pKVM / CN**, **Hyperkernel / Serval**, and **Hyper-V** verification efforts). Using **TLA+**, symbolic SMT model checking (**Apalache**), bit-precise Rust model checking (**Kani**), and SMT invariant synthesis inside the **Foundry** and **Prometheus** labs, graduates learn to formalize and check Nested/Extended Page Table (**EPT/NPT**), **IOMMU**, and **RMP** ownership invariants before flawed transitions ever ship to silicon.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6D3` (`>= 84%` of course content) and remain invariant across annual Living Syllabus updates:

1. **ILO-1 (Hypervisor Isolation Architecture & Multi-Layer Confinement):** Decompose commodity Type-1 and Type-2 hypervisor attack surfaces (KVM/QEMU, pKVM, Hyper-V), formalizing the security invariants enforced by sVirt/SELinux MCS process-and-storage labeling, virtual networking segmentation, VM lifecycle controls, and IOMMU/VFIO DMA sandboxing.
2. **ILO-2 (Verified Hypervisor & Enclave Decomposition):** Analyze and compare microverification and layered-refinement architectures—specifically **CertiKOS** (deep certified concurrency), **Komodo** (verified enclave monitor), **SeKVM** (retrofitted Linux KVM `KCore`/`KServ` decomposition), **pKVM** (Arm Stage-2 host-untrusted hypervisor verified with **CN**), and **Hyperkernel/Serval** (push-button symbolic verification).
3. **ILO-3 (Temporal & Symbolic Model Checking with TLA+ and Apalache):** Author precise **TLA+** state-machine specifications for two-dimensional address translation (`EPT`/`NPT`), IOMMU DMA-remapping tables, TLB shootdowns, and SEV-SNP RMP page-ownership transitions, checking safety and liveness invariants via explicit-state TLC and SMT-backed symbolic bounded model checking in **Apalache**.
4. **ILO-4 (Bit-Precise Implementation Model Checking with Kani & SMT):** Verify low-level Rust virtual machine monitor (VMM) and paravirtual device-emulation code (`virtio` ring parsers, MMIO trap handlers, attestation-report verifiers) using **Kani** harnesses and SMT assertions to rule out integer overflows, out-of-bounds DMA descriptors, and panic paths.
5. **ILO-5 (Bidirectional TEE Threat Modeling & Remote Attestation Formalization):** Formally model trust boundaries on both sides of Intel TDX and AMD SEV-SNP—distinguishing outside-in host/PCIe/RMP/transient-execution threats from inside-out guest-software RCE—and verify end-to-end cryptographic remote attestation and key-release state machines.
6. **ILO-6 (Adversarial Invariant Violation, Remediation & Assurance Litigation):** Discover and reproduce injected EPT/IOMMU aliasing flaws, RMP state-machine race conditions, and attestation-verification bypasses in synthetic Foundry/Prometheus models; engineer verified fixes; and defend confidential-computing residual-risk disclosures under EU CRA, NIS2/DORA, and EUCC standards.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Model-Checking Exam + Weekly Verification Sets | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Five-Phase Hypervisor/TEE Crucible (`Build`, `Prove`) + Weekly Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Tier 0 Exam + Live Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-6` | Five-Phase Crucible (`Break`, `Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies temporal logic, transition-system semantics, refinement theory, and specification-hygiene discipline required to express hypervisor invariants without vacuity.
- **`CHU-6D1` (Machine-Checked OS Verification (seL4), Semester 1):** Supplies kernel isolation architecture, hardware virtual-memory invariants, capability confinement, and TCB-boundary auditing skills that `CHU-6D3` extends across hardware virtualization and untrusted-host TEEs.

### Math-to-Metal Traceability Chain

`CHU-6D3` traces temporal-logic invariants directly to multi-level hardware page tables, PCIe bus transactions, and attestation certificates:

1. **Temporal Safety Invariants (`[] Inv`) $\to$ EPT/NPT & RMP Ownership:** A single TLA+ invariant asserting pairwise disjointness of physical page frames assigned to distinct Confidential VMs and the host hypervisor translates directly into the hardware ownership table semantics of AMD SEV-SNP's Reverse Map Table (RMP) and Intel TDX's Physical Address Metadata Table (PAMT)—the exact invariant subverted when boot-time RMP initialization fails as in **Mior (`CVE-2026-0462`)**.
2. **DMA Isolation Relations $\to$ IOMMU/VFIO Passthrough:** Modeling PCIe device memory accesses as concurrent actors restricted strictly to IOMMU page-table domains reveals how misordered IOMMU teardown relative to page reclamation permits silent cross-VM DMA reads even when CPU EPT mappings are clean.
3. **Bounded Symbolic Execution (`Kani`) $\to$ VMM `virtio`/MMIO Safety:** Bit-precise Rust MIR-to-CBMC model checking verifies that untrusted guest-controlled descriptor rings cannot induce arithmetic wraparound or out-of-bounds host reads inside paravirtual device handlers.
4. **Cross-Track Synergy (`CHU-6C3`, `CHU-6D6`, `CHU-701`):** Pairs tightly with Track C's **`CHU-6C3` (Confidential GPU & Rack-Scale Architecture)** and feeds Semester 3/4 verified hypervisor or TEE-monitor capstones in **`CHU-701`/`CHU-702`**.

---

## 16-Week Schedule

Aligned with CyberHeaven University's Edition v1.1 semester calendar (**16 teaching weeks** + 1 buffer week + 2–3 exam/viva weeks; `5 ECTS = 140 h`), `CHU-6D3` spans hypervisor confinement, verified VMM architectures, TLA+/Apalache/Kani model checking, and Intel TDX / AMD SEV-SNP trust-boundary assurance:

| Week | Module Topic & Formal Architecture | Foundry & Prometheus Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Hypervisor Attack Surfaces & Enterprise Confinement: KVM/QEMU Process Model, sVirt/SELinux MCS & VM Lifecycle Hardening | Inspect isolated Foundry KVM/QEMU lab topology; audit sVirt MCS categories, virtual-network boundaries, and VM-escape surfaces | Weekly Set 1 (Virtualization Threat Model Matrix) |
| 2 | Hardware DMA Isolation: IOMMU (Intel VT-d / AMD-Vi), VFIO Passthrough & Ordering Hazards During Device Detach | Model concurrent CPU + DMA device memory accesses in TLA+; verify basic IOMMU domain separation invariant | Weekly Set 2 (IOMMU TLA+ Safety Spec) |
| 3 | Deep Certified Hypervisors: **CertiKOS** Layered Abstraction & Concurrent Kernel/Hypervisor Refinement | Study CertiKOS certified abstraction layers (CAL); formalize a minimal nested page-table shadow-mapping layer | Studio Checkpoint 1 (Layered Abstraction Model) |
| 4 | Enclave Monitors & Push-Button Verification: **Komodo**, **Hyperkernel** & **Serval** Symbolic Verification | Construct a finitized syscall/hypercall transition model amenable to automated SMT verification; audit finitization assumptions | Weekly Set 3 (Finitized Hypercall Model) |
| 5 | Retrofitting Commodity Hypervisors: **SeKVM** (`KCore`/`KServ` Microverification) & **pKVM** (`CN` Separation Logic) | Analyze SeKVM's split between trusted `KCore` and untrusted Linux host; examine pKVM Stage-2 isolation under Arm EL2 | Studio Checkpoint 2 (`KCore` Boundary Audit) |
| 6 | **TLA+** Mastery for Virtualization: Action Composition, Stuttering, Weak/Strong Fairness & TLB Shootdown Liveness | Specify multi-core EPT/NPT unmap + IPI TLB shootdown protocol in TLA+; catch stale-TLB counterexample with TLC | Weekly Set 4 (TLB Shootdown TLA+ Proof) |
| 7 | Symbolic Model Checking with **Apalache**: Type Annotations, Inductive Invariants (`--inv`) & SMT Encoding | Port multi-VM EPT/IOMMU model to typed TLA+ and check inductive invariants symbolically in Apalache | Studio Checkpoint 3 (Apalache Inductive Invariant) |
| 8 | Mid-Term Integration: Checking Multi-Tenant Hypervisor Memory & Interrupt Isolation Across State Spaces | Run Foundry Apalache/TLC harness across synthetic multi-core hypervisor spec (`0` counterexamples on safety) | Mid-Term Tier 0 Model-Checking Checkpoint (Formative) |
| 9 | Bit-Precise VMM Verification with **Kani**: Rust MIR Model Checking, Function Contracts & `virtio` Ring Safety | Implement a synthetic Rust `virtio` queue & MMIO trap handler; verify panic-freedom and DMA bounds via Kani harnesses | Weekly Set 5 (Kani VMM Harness Suite) |
| 10 | Confidential Computing Hardware Architecture: **Intel TDX** (TDX Module, PAMT, SEAM) & **AMD SEV-SNP** (PSP, RMP, VMPL) | Inspect TDX/SEV-SNP state transitions on Prometheus confidential-compute test nodes; map hardware vs. firmware TCB | Lab Milestone 1 (TEE State-Machine Spec) |
| 11 | Formalizing RMP & PAMT Page-Ownership Protocols: Boot Initialization, `RMPUPDATE`, `PVALIDATE` & Replay Prevention | Model SEV-SNP RMP page-state transitions (`Hypervisor` <-> `Guest-Shared` <-> `Guest-Private`) in TLA+/Apalache | Weekly Set 6 (RMP Ownership Model) |
| 12 | Outside-In vs. Inside-Out TEE Failures: **Mior (`CVE-2026-0462`)**, **Skyfall (`CVE-2026-40671`)**, **SGLang RCE** & ARM CCA Monitoring | Model *Device-as-Memory* boot-RMP violation (Mior class) and unverified guest-input RCE (SGLang class) on Prometheus/Foundry | Lab Milestone 2 (`Build` + `Prove` Freeze) |
| 13 | Remote Attestation & Key-Release Verification: Quote Verification, Nonce Freshness, TCB-Version Floors & GPU-CC Boundaries | Build and Kani-verify a synthetic TDX/SEV-SNP attestation-report verifier enforcing minimum firmware TCB SVN floors | Lab Milestone 3 (Verified Attestation Verifier) |
| 14 | **Hypervisor & TEE Crucible (`Break` Start):** Discovering Injected EPT/IOMMU/RMP & Attestation State-Machine Flaws | Receive Break-team faulted synthetic hypervisor/TEE specs and Rust VMM code in Foundry/Prometheus; hunt counterexamples | Lab `Break` Counterexample Hunting |
| 15 | **Crucible Resolution (`Break` & `Defend`):** Reproducing Traces, Hardening Models & Re-Verifying End-to-End Isolation | Produce minimal Apalache/Kani counterexample traces for all 3 injected faults, patch models + Rust VMM, and re-verify cleanly | Lab `Break` + `Defend` Submission |
| 16 | Regulatory & Cloud-Assurance Litigation (`Litigate`): Confidential-AI TCB Disclosures, CRA/NIS2/DORA & Mock Oral Defences | Draft a confidential-computing assurance & disclosure brief addressing Mior/Skyfall/SGLang lessons; conduct mock vivas | Final Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = buffer/recovery and trace review; Weeks 18–20 = Tier 0 Air-Gapped Model-Checking & TEE Invariant Exam and 25-minute Live Oral Defence.)*

---

## Five-Phase Signature Lab

The Signature Lab of `CHU-6D3`—**The Sovereign Micro-Hypervisor & Confidential-VM Verification Crucible**—runs inside air-gapped **Foundry** model-checking clusters paired with **Prometheus** confidential-compute telemetry nodes.

### Build

Students construct a paired formal-model and executable-Rust verification workbench for a synthetic **Sovereign Confidential Micro-Hypervisor**:

1. **Formal Virtualization & TEE State Machine (`TLA+` / `Apalache`):** Model a multi-core host running two Confidential VMs, an untrusted host OS, a simplified trusted monitor (inspired by `SeKVM`'s `KCore` / `TDX` module), an EPT/NPT translation table, an IOMMU DMA-remapping table, and an SEV-SNP-style Reverse Map Table (RMP) tracking page ownership, `Validated` flags, and boot-time lock bits.
2. **Rust VMM Paravirtual & Attestation Crate (`no_std` Rust + `Kani`):** Implement a synthetic `virtio`-style shared-memory bounce-buffer descriptor validator and a remote-attestation policy verifier checking launch measurement digests, nonce freshness, debug-disabled policy flags, and platform firmware TCB-version floors (preventing rollback to pre-mitigation PSP/SEAM versions).
3. **Host Confinement Blueprint:** Document a defense-in-depth KVM/QEMU host isolation configuration combining sVirt/SELinux MCS categories, VFIO IOMMU group segregation, and virtual-network boundary rules (synthesizing enterprise KVM and virtualization hardening frameworks).

### Prove

Foundry CI checks both the formal TLA+ specifications and the Rust Kani harnesses hermetically:

1. **Disjoint Memory & DMA Non-Aliasing (`Apalache` + `TLC`):** Prove that no physical page frame owned as `Guest-Private` by VM $A$ is simultaneously mapped writable in the host OS EPT/NPT, VM $B$'s EPT/NPT, or any IOMMU DMA domain assigned to an untrusted PCIe device (`[] DisjointPrivateMemory`).
2. **TLB & Page-Reclamation Ordering (`TLA+`):** Prove that reclaiming a page from a Confidential VM back to the host requires prior EPT unmapping, cross-core TLB shootdown acknowledgment, IOMMU teardown, and cryptographic/zero-wipe sanitization before reuse.
3. **Bit-Precise Rust VMM & Attestation Verification (`Kani`):** Verify that the bounce-buffer validator rejects all overlapping host/guest descriptor ranges without integer overflow or panic, and that the attestation verifier never releases synthetic sealing keys if debug flags are active, nonce binding mismatches, or firmware SVN lies below policy minimum.

### Break

In Weeks 14–15, an assigned **Break-team** injects **three architectural and implementation flaws** into each team's synthetic Foundry challenge bundle (strictly isolated synthetic models and VMM crates; zero attacks on production cloud or host firmware):

1. **Defect 1 — Boot-Time RMP / PCIe *Device-as-Memory* Race (Mior `CVE-2026-0462` Analog):** The formal TEE model omits an access-control lock preventing an untrusted PCIe DMA range from overlapping the RMP metadata base during early boot initialization, permitting a synthetic Apalache counterexample trace in which the host silently re-enables a guest's debug bit and forges an attestation report.
2. **Defect 2 — Missing TLB/IOMMU Teardown Ordering:** A hypervisor page-reclamation transition frees a guest frame back to the host pool before completing asynchronous IOMMU cache invalidation, producing a bounded model-checking counterexample of stale cross-tenant DMA exposure.
3. **Defect 3 — Inside-Out Bounce-Buffer Overflow & Attestation Replay (SGLang/Guest-Boundary Analog):** Inside the Rust VMM/attestation crate, an unchecked `u64` length addition wraps around in the bounce-buffer boundary check, while the attestation verifier fails to bind the TLS session key to the attestation report's `report_data` field—allowing Kani to synthesize a concrete counterexample violating key-release isolation even when the simulated CPU TEE itself is uncompromised.

### Defend

Students resolve all three counterexamples at both the specification and code levels:

- **Close Boot-Time RMP & DMA Invariants:** Add explicit immutable hardware range-lock guards covering RMP/PAMT memory prior to PCIe enumeration and prove via Apalache inductive checking that no *Device-as-Memory* alias state is reachable from any valid boot configuration.
- **Enforce Atomic Reclamation State Transitions:** Introduce explicit `Reclaiming -> IommuFlushed -> TlbFlushed -> Scrubbed -> Free` state-machine phases in TLA+ and confirm zero counterexamples under TLC and Apalache.
- **Verify Arithmetic & Channel Binding in Kani:** Replace wrapping address arithmetic with checked bounds logic (`checked_add`), enforce cryptographic binding of ephemeral session public keys into attestation `report_data` plus minimum platform TCB SVN policy floors, and confirm all Kani proofs pass deterministically in Foundry CI.

### Litigate

Confidential computing is frequently sold under sweeping "zero-trust cloud" warranties that collapse under forensic scrutiny. Teams produce a **Confidential-Computing Assurance & Regulatory Dossier**:

- **Dual-Boundary Liability Brief:** Distinguish clearly for an EU regulated financial or healthcare board (under **DORA**, **NIS2**, and **EU CRA**) between outside-in platform risks requiring vendor firmware/microcode remediation (citing **Mior `CVE-2026-0462`** and **Skyfall `CVE-2026-40671`**) and inside-out guest-software liability resting squarely on the workload operator (citing **SGLang RCE** inside Confidential VMs), plus explicit architectural constraints around confidential GPUs (no MIG/MPS/GPUDirect RDMA in documented CC-VM profiles).
- **Attestation Revocation & CRA Art. 14 Escalation Plan:** Specify the operational workflow for raising minimum acceptable TCB SVN thresholds immediately upon a vendor SEV-SNP/TDX advisory while executing 24-hour/72-hour statutory notifications without triggering cascading service outages.

---

## Assessment & Rubric

Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Tier 0 Air-Gapped Model-Checking & TEE Invariant Exam** | `30%` | 3-hour closed-book written & air-gapped TLA+/Kani exam in RF-shielded Tier 0 hall (zero AI, zero internet) | `>= 65%` |
| **Five-Phase Hypervisor & TEE Isolation Crucible** | `40%` | TLA+/Apalache model + Rust/Kani VMM (`Build`/`Prove`), 3 counterexample traces (`Break`), hardened re-verification (`Defend`), dual-boundary dossier (`Litigate`) | `>= 70%` |
| **Live Chalkboard & Model-Checker Oral Defence** | `20%` | 25-minute individual live viva: derive EPT/IOMMU/RMP invariants on board + diagnose live Apalache/Kani counterexample in air-gapped terminal | `>= 70%` |
| **Weekly TLA+, Apalache & Kani Verification Sets** | `10%` | Six bi-weekly graded verification scripts checked via Foundry CI | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` with mandatory passing floors on Exam, Lab, and Oral Defence | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **TLA+ & Apalache Specification Rigor** | Concise, non-vacuous action specs with inductive invariants covering EPT, IOMMU, TLB, and RMP transitions; clean fairness assumptions | Sound safety invariants checked by TLC/Apalache; minor state-space inefficiency or overly constrained bounds | Checks trivial happy-path traces; misses concurrency interleavings or DMA actors | Spec fails to parse, contains vacuous invariants, or misses glaring memory-aliasing traces |
| **Kani VMM & Attestation Verification** | Complete panic-freedom, overflow-freedom, and channel-binding proofs with tight symbolic preconditions and zero `unsafe` soundness gaps | Verifies core bounds and attestation checks with minor harness over-approximation | Partial Kani coverage omitting arithmetic edge cases or policy-rollback checks | Harnesses fail or vacuously pass via over-constrained `kani::assume` statements |
| **TEE Threat Modeling & Break/Defend** | Reproduces all 3 injected flaws with minimal counterexamples; sharply separates outside-in hardware flaws from inside-out guest RCE | Identifies and fixes 2–3 defects cleanly with minor gaps in attestation revocation detail | Fixes code symptoms without updating the formal state machine or identifying root cause | Fails to locate injected flaws or conflates TEE attestation with bug-free guest software |
| **Live Oral Defence** | Traces Mior/Skyfall/SGLang boundaries crisply; interprets live Apalache/Kani counterexample traces in `< 4 min` | Explains own TLA+ actions and Kani harnesses accurately with minor prompting | Confuses TLC explicit state search vs. Apalache symbolic checking or EPT vs. IOMMU roles | Cannot explain own submitted specs or harnesses (triggers integrity review) |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 questions during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Outside-In vs. Inside-Out TEE Boundaries:** *Contrast **Mior (`CVE-2026-0462`)** and **Skyfall (`CVE-2026-40671`)** against an **SGLang RCE** running inside an AMD SEV-SNP Confidential VM. Why does cryptographic remote attestation fail to prevent either failure class on its own, and what additional formal or architectural mechanism addresses each?*
   - *Expected Mastery:* Explains Mior's boot-time PSP/RMP *Device-as-Memory* integrity bypass and Skyfall's `VMRUN` transient-execution leakage (outside-in platform/silicon flaws requiring microcode/firmware updates and TCB SVN revocation) versus SGLang RCE (inside-out application bug requiring memory-safe/verified guest software inside the TCB).
2. **EPT/NPT vs. IOMMU vs. RMP Disjointness:** *On the board, draw the three address-translation/ownership tables mediating a Confidential VM with PCIe passthrough (`EPT/NPT`, `IOMMU`, `RMP`). Give a concrete interleaving where `EPT` is perfectly updated yet an untrusted device still reads confidential guest memory.*
   - *Expected Mastery:* Shows how DMA bypasses CPU EPT/NPT entirely, requiring synchronized IOMMU domain updates, IOTLB invalidation, and RMP ownership checks before physical pages change hands.
3. **KVM Defense-in-Depth (`sVirt`, `SELinux MCS`, `VFIO`):** *Explain how enterprise KVM architectures combine QEMU process isolation, sVirt/SELinux Multi-Category Security (`s0:cX,cY`), and VFIO/IOMMU to contain a VM escape. Which threat model do these controls protect against, and why are they strictly insufficient against a malicious cloud host in Confidential Computing?*
   - *Expected Mastery:* Explains that sVirt/SELinux/VFIO rely on an honest host Linux kernel enforcing MAC policies against compromised guests; Confidential Computing flips the threat model to treat the host kernel and hypervisor themselves as untrusted adversaries.
4. **Microverification (`SeKVM` & `pKVM`) vs. From-Scratch Verification (`CertiKOS`):** *Compare the engineering trade-offs between building a verified hypervisor from scratch (CertiKOS) versus retrofitting Linux KVM by factoring out a minimal trusted core (SeKVM `KCore`, pKVM EL2 monitor). What security guarantees are lost or preserved in the split?*
   - *Expected Mastery:* Explains preserving Linux driver/ecosystem compatibility by untrusting host scheduling and I/O (`KServ`) while proving memory/CPU confidentiality and integrity solely inside the small trusted core (`KCore` / EL2), trading availability guarantees for tractable verification cost.
5. **Explicit-State TLC vs. Symbolic Apalache:** *When model-checking a multi-VM hypervisor specification in TLA+, why does TLC rapidly hit state-space explosion as guest-memory addresses and core counts grow, and how does Apalache's SMT-based bounded/inductive checking overcome—and remain limited by—that barrier?*
   - *Expected Mastery:* Contrasts explicit breadth-first graph enumeration (TLC) against symbolic transition constraints fed to SMT solvers (Apalache), noting bounded depth limits versus genuine inductive-invariant checking (`Init => Inv` and `Inv /\ Next => Inv'`).
6. **Inductive Invariant Strengthening:** *Suppose Apalache verifies that `DisjointPrivateMemory` holds for `k = 10` steps from `Init`, yet fails when checked as an inductive invariant (`--inv`). Does that mean the hypervisor definitely has a bug? Explain how you distinguish a genuine reachability bug from a non-inductive invariant.*
   - *Expected Mastery:* Explains unreachable spurious counterexample states (CTIs) under inductive checking versus genuine bugs; demonstrates strengthening `Inv` with auxiliary state invariants (e.g., linking page-table entries to RMP state) until induction closes.
7. **Kani `kani::assume` Vacuity Trap:** *Inspect a Kani harness for a `virtio` descriptor parser containing two `kani::assume(...)` constraints on ring indices and buffer lengths. How can contradictory `assume` clauses cause Kani to report `VERIFICATION:- SUCCESSFUL` on blatantly vulnerable Rust code, and how do you audit against it?*
   - *Expected Mastery:* Explains vacuous truth (`False => Assertion`), specifying reachability/cover checks (`kani::cover!`) to confirm valid non-trivial execution paths actually reach the asserted postconditions.
8. **Remote Attestation Channel Binding & TCB Rollback:** *Why is verifying a valid hardware signature over an SEV-SNP or TDX quote completely insecure if the verifier ignores `report_data` or skips checking the platform TCB Security Version Number (SVN)?*
   - *Expected Mastery:* Explains relay/man-in-the-middle attacks without cryptographic session-key binding inside `report_data`, and explains downgrade/replay attacks against unpatched firmware (e.g., pre-Mior/Skyfall PSP versions) without minimum SVN enforcement.
9. **Confidential GPU Architectural Boundaries (2026 Baseline):** *A client proposes running multi-tenant LLM inference on Confidential H200/B200 GPUs using NVIDIA MIG slices and GPUDirect RDMA for low latency. Based on verified late-2026 CC-VM constraints, what architectural and threat-model objections must you raise?*
   - *Expected Mastery:* Notes that documented CC-VM configurations do not support MIG, MPS, or GPUDirect RDMA; highlights that guest inference engines remain inside the TCB (SGLang RCE class) and that CPU-TEE compromise inheritance to GPU-CC must be modeled defensively even where full end-to-end inheritance remained undemonstrated as of late 2026.
10. **Live Counterexample Diagnosis:** *Examiner introduces a missing `PVALIDATE` check or removes an IOMMU flush action from the student's TLA+ spec (or weakens a bounds guard in the Kani harness) on an air-gapped terminal. Run the checker, interpret the failing counterexample trace step by step, and explain the physical attack it represents.*
    - *Expected Mastery:* Reads multi-step TLA+/Apalache state traces or Kani concrete inputs accurately, mapping formal variable assignments back to physical page-table or DMA security failures.

---

## AI Policy

`CHU-6D3` enforces CyberHeaven University's **Tier 0/1 (Bimodal)** doctrine:

- **Tier 0 (Air-Gapped — Zero AI Assistance):** Mandatory for the `30%` Model-Checking & TEE Invariant Exam, the `20%` Live Oral Defence, and Weeks 1–4 foundational TLA+ specification exercises. Conducted inside **RF-shielded Tier 0 halls** on air-gapped Foundry workstations to ensure students can author non-vacuous temporal invariants and read raw counterexamples unaided.
- **Tier 1 (Audited Orchestration — Weeks 5–16 Signature Crucible):** Permitted for generating Apalache type annotations, Kani harness scaffolding, and invariant-strengthening hypotheses during Weeks 5–16, strictly subject to signed **Git Provenance & Prompt Audit Logs**, deterministic Foundry CI replay (`TLC`, `Apalache`, `Kani` with `kani::cover!` non-vacuity checks), and unaided defense in the Tier 0 Oral Defence.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). Any pilot formative self-study viva assistant complies with **Art. 50** transparency (active August 2, 2026), human-only final grading, and **Annex III** conformity prior to **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`).

---

## Safety & Dual-Use Scope

`CHU-6D3` focuses strictly on formal modeling, invariant verification, and defensive hardening of hypervisors and hardware TEEs:

- **Isolated Synthetic Foundry & Prometheus Scope Only:** All counterexample generation, KVM/sVirt configuration audits, and `Break` exercises execute strictly against synthetic TLA+ state machines, pedagogical Rust VMM crates, and isolated campus Foundry/Prometheus testbeds. Zero live cloud hypervisors, vendor production firmwares, or third-party hosts are ever probed or targeted.
- **Conceptual Analysis of Real CVEs Only:** Disclosures such as **Mior (`CVE-2026-0462`)**, **Skyfall (`CVE-2026-40671`)**, and **SGLang RCE** are studied strictly at the architectural, state-machine, and defensive-mitigation level. Zero functional hardware exploit PoCs, malicious PCIe firmware images, or transient-execution exfiltration binaries are authored or distributed.
- **Export Control & Ethical Governance:** Students operate under the **CHU Adversarial Covenant**, **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** protocols, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026 via **Commission Delegated Regulation (EU) 2026/2288**).

---

## Readings & Resources

### Seminal Papers, Verification Systems & Books
1. **Ronghui Gu, Zhong Shao, Hao Chen, Xiongnan (Newman) Wu, Jieung Kim, Vilhelm Sjöberg, and David Costanzo**, *CertiKOS: An Extensible Architecture for Building Certified Concurrent OS Kernels*, Proceedings of the 12th USENIX Symposium on Operating Systems Design and Implementation (OSDI 2016), pp. 653–669 — [https://www.usenix.org/conference/osdi16/technical-sessions/presentation/gu](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/gu).
2. **Andrew Ferraiuolo, Andrew Baumann, Chris Hawblitzel, and Bryan Parno**, *Komodo: Using Verification to Disentangle Secure-Enclave Hardware from Software*, Proceedings of the 26th ACM Symposium on Operating Systems Principles (SOSP 2017), pp. 287–305 — [https://www.microsoft.com/en-us/research/publication/komodo-using-verification-disentangle-secure-enclave-hardware-software/](https://www.microsoft.com/en-us/research/publication/komodo-using-verification-disentangle-secure-enclave-hardware-software/).
3. **Shih-Wei Li, Xupeng Li, Ronghui Gu, Jason Nieh, and John Zhuang Hui**, *Formally Verifying the Security of a Commodity Multiprocessor Hypervisor* (`SeKVM`), Proceedings of the 30th USENIX Security Symposium (USENIX Security 2021) — [https://www.usenix.org/conference/usenixsecurity21/presentation/li-shih-wei](https://www.usenix.org/conference/usenixsecurity21/presentation/li-shih-wei).
4. **Christopher Pulte, Dhruv C. Makwana, Thomas Sewell, Kayvan Memarian, Peter Sewell, and Neel Krishnaswami**, *CN: Verifying Systems C Code with Separation-Logic Refinement Types* (applied to Google's pKVM hypervisor), Proceedings of the ACM on Programming Languages (POPL 2023), Vol. 7 (DOI `10.1145/3571194`) — [https://doi.org/10.1145/3571194](https://doi.org/10.1145/3571194) and [https://github.com/rems-project/cn](https://github.com/rems-project/cn).
5. **Luke Nelson, Helgi Sigurbjarnarson, Kaiyuan Zhang, Dylan Johnson, James Bornholt, Emina Torlak, and Xi Wang**, *Hyperkernel: Push-Button Verification of an OS Kernel* (SOSP 2017) & *Scaling Symbolic Evaluation for Automated Verification of Systems Code with Serval* (SOSP 2019) — [https://unsat.cs.washington.edu/projects/serval/](https://unsat.cs.washington.edu/projects/serval/).
6. **Leslie Lamport**, *Specifying Systems: The TLA+ Language and Tools for Hardware and Software Engineers*, Addison-Wesley (2002) — Openly available at [https://lamport.azurewebsites.net/tla/book.html](https://lamport.azurewebsites.net/tla/book.html); paired with **Apalache Symbolic Model Checker** documentation — [https://apalache-mc.org/](https://apalache-mc.org/).
7. **Kani Rust Verifier Team (AWS)**, *Kani Rust Verifier Documentation & Verification Guide* — [https://model-checking.github.io/kani/](https://model-checking.github.io/kani/).
8. **IBM Corporation**, *Kernel Virtual Machine (KVM): KVM Security*, IBM Technical Documentation (Enterprise Linux Virtualization Architecture covering KVM/QEMU isolation, sVirt/SELinux MCS confinement, and IOMMU/VFIO DMA protection).
9. **Dave Shackleford**, *Virtualization Security: Protecting Virtualized Environments*, Wiley / Sybex (2012) (hypervisor attack surfaces, virtual networking segmentation, VM lifecycle hardening, and isolation auditing).
10. **AMD Security Advisories & Cloud Security Alliance (November 2026)**, *AMD-SB-3059 (`CVE-2026-0462` / Mior)*, *AMD-SB-3061 (`CVE-2026-40671` / Skyfall)*, and *Confidential AI Threat Boundaries (Outside-In SEV-SNP vs. Inside-Out SGLang RCE)* — [https://www.amd.com/en/resources/product-security.html](https://www.amd.com/en/resources/product-security.html) and [https://cloudsecurityalliance.org/](https://cloudsecurityalliance.org/).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6D3` (`volatile_pct: 16`, strictly `<= 18%`) tracks confidential-computing hardware advisories, microarchitectural disclosures, and verification tooling updates refreshed annually via Curriculum-CI without modifying the NVAO-locked ILOs:

- **Confidential Computing Disclosure Baseline (`2026-12-29`):** Anchors Weeks 10–12 on November 2026 AMD SEV-SNP outside-in vulnerabilities (**Mior `CVE-2026-0462` / AMD-SB-3059** boot-time PSP/RMP *Device-as-Memory* flaw; **Skyfall `CVE-2026-40671` / AMD-SB-3061** `VMRUN` transient-execution leak across EPYC Zen 3/4/5) contrasted with inside-out Confidential VM inference RCEs (**SGLang**) and Nvidia H100/H200/B200/B300 CC / Confidential Bare Metal (beta announced October 21, 2026) deployment constraints (no MIG, MPS, or GPUDirect RDMA in documented CC-VM profiles).
- **Explicit Verification Status Notes (ARM CCA & Tooling Versions):** Primary 2026 deployment and attack-surface verification data for **ARM CCA** (Realm Management Monitor) were not covered in the December 2026 institutional audit baseline; ARM CCA is therefore taught architecturally and flagged for annual Living Syllabus refresh once primary evidence lands. Similarly, exact 2026 release numbers for **TLA+**, **Apalache**, **Kani**, **Z3**, **CVC5**, and **Bitwuzla** are pinned solely in Foundry Nix lockfiles rather than asserted as unverified prose claims.
- **Regulatory Alignment:** Tracks **EU CRA Art. 14** (live September 11, 2026; CE conformity December 11, 2027), **NIS2 / Dutch Cbw** (active August 15, 2026), and **DORA** (active January 17, 2025) incident and firmware-assurance obligations for sovereign cloud operators.

---

## Diagrams

### Bidirectional TEE Trust Boundary & Formal Verification Surfaces

```mermaid
flowchart TB
    subgraph HOST["Untrusted Host & Outside-In Attack Surface"]
        OS["Host OS / Malicious Hypervisor<br/>(KVM/QEMU, sVirt/SELinux MCS)"]
        PCIE["PCIe Devices & Firmware<br/>(IOMMU/VFIO DMA, Boot PSP/BIOS)"]
    end

    subgraph HW["Hardware & Verified Monitor Boundary (Model-Checked in TLA+/Apalache)"]
        MON["Trusted Monitor / TDX SEAM / SEV-SNP PSP<br/>(SeKVM KCore / pKVM EL2 / Komodo)"]
        TBL["Ownership & Translation Invariants<br/>EPT/NPT · IOMMU · RMP/PAMT · TLB Flush"]
    end

    subgraph GUEST["Confidential VM & Inside-Out Attack Surface"]
        APP["Guest OS & Workload (e.g., Inference Engine)<br/>Inside-Out RCE Risk (SGLang Class)"]
        VMM["Rust VMM Bounce-Buffer & Attestation Verifier<br/>(Verified with Kani: Bounds + TCB SVN + Channel Binding)"]
    end

    OS -->|"Outside-In: VMRUN Transient Leak (Skyfall)"| MON
    PCIE -->|"Outside-In: Boot RMP DMA Alias (Mior)"| TBL
    MON --- TBL
    TBL -->|"Enforces Disjoint Private Memory"| APP
    APP <-->|"Untrusted Shared Buffers"| VMM
```

### `CHU-6D3` Five-Phase Hypervisor & TEE Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry + Prometheus)<br/>TLA+ EPT/IOMMU/RMP Model +<br/>Rust virtio & Attestation Crate"] --> P["2. PROVE<br/>TLC + Apalache Inductive Inv +<br/>Kani Panic/Bounds/SVN Proofs"]
    P --> BR["3. BREAK<br/>Hunt 3 Injected Faults:<br/>Boot RMP DMA · Stale IOMMU<br/>Wrap-Around + Attestation Replay"]
    BR --> D["4. DEFEND<br/>RMP Boot Lock · Atomic Reclaim<br/>Checked Bounds + Channel Binding<br/>Clean Foundry CI Replay"]
    D --> L["5. LITIGATE & VIVA<br/>Outside-In vs Inside-Out Dossier<br/>CRA/DORA SVN Revocation Plan<br/>+ 25-Min Tier 0 Live Viva"]
```
