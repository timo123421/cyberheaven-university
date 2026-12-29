---
title: "Track D: Formal Verification, Verified OS & Compilers"
program: "msc"
track: "D"
total_ects: 30
us_ch: 15.0
image: "../../../assets/images/institution/track-d-formal-os.webp"
last_verified: "2026-12-29"
---

# M.Sc. Track D: Formal Verification, Verified OS & Compilers

![Track D Formal Verification, Verified Operating Systems, and Compilers](../../../assets/images/institution/track-d-formal-os.webp)

| Program | Track Code | Specialization Load | US CH (2:1) | Semester Split | Primary HeavenForge Labs | Dominant AI Tiers |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (`120 ECTS`) | `MSC-D` | **`30 ECTS`** (`6 × 5 ECTS`) | **`15.0`** | `S1`: `10 ECTS` (`6D1–6D2`) · `S2`: `20 ECTS` (`6D3–6D6`) | **Foundry** (all 6), **Prometheus** (`6D3`, `6D5`) | `Tier 0/1` (`6D1–6D4`, `6D6`) · `Tier 1` (`6D5`) |

---

## Track Mission & 2031 Engineering Horizon

Software testing demonstrates the presence of bugs; machine-checked proof eliminates entire vulnerability classes before code reaches silicon. As CyberHeaven University's first M.Sc. cohorts graduate in Summer 2029 and lead critical-infrastructure engineering teams into the 2030s, the verification boundary has shifted decisively from academic toy languages to production kernels, Rust systems libraries, confidential-computing hypervisors, optimizing compilers, and agentic proof-synthesis loops.

Four empirical realities verified as of `2026-12-29` define the architecture of **Track D**:

1. **Memory Safety Alone Does Not Yield Concurrency or Logic Soundness:** Following the December 2025 decision at the Linux Kernel Maintainers Summit to conclude Rust's experimental phase in mainline Linux, the first Linux kernel Rust vulnerability—**CVE-2025-68260** (a lock-ordering race condition inside an `unsafe` linked-list operation in `rust_binder`)—proved that ownership type systems do not automatically discharge aliasing invariants across `unsafe` boundaries or concurrent protocol state machines. Production systems require foundational separation-logic refinement (`RefinedRust`, Iris/Rocq), linear ghost-state SMT verification (`Verus`), and functional translation into interactive proof assistants (`Aeneas`/`Charon` targeting Lean 4).
2. **Hardware Trust Boundaries Demand Machine-Checked Software Models:** November 2026 disclosures of **Mior (`CVE-2026-0462`)** and **Skyfall (`CVE-2026-40671`)** against AMD SEV-SNP demonstrated outside-in platform and microarchitectural isolation failures, while inside-out remote code execution flaws in confidential inference engines (such as SGLang inside Confidential VMs) underscored that hardware attestation never proves guest software correctness. Formal hypervisor verification (`SeKVM`, `pKVM`/`CN`, `CertiKOS`, `Komodo`) paired with symbolic model checking (`TLA+`, `Apalache`, `Kani`) is indispensable for closing both sides of the TEE boundary.
3. **Compilers Can Silently Undo Source-Level Security Guarantees:** Optimizing compilers routinely exploit undefined behavior (`poison`/`undef` propagation) or substitute variable-time hardware division instructions for source-level arithmetic—reintroducing secret-dependent timing leaks exemplified by **KyberSlash** in post-quantum cryptography. Verified compilation (`CompCert`, `CakeML`), LLVM translation validation (`Alive2`), formal IR semantics (`Vellvm`/`VIR`), and constant-time-preserving languages (`Jasmin`, `FaCT`, `Spectector`) convert security assumptions into machine-checked preservation theorems.
4. **The SpecGen and ProofGen Chasm Under Frontier AI:** On **VeriContest v2** (`arXiv:2605.08553v2`, NeurIPS 2026, `1,006` problems), the strongest of ten evaluated models (`GPT-5.5`) achieved `97.51%` pass@1 on Rust `CodeGen` yet dropped to `57.16%` on `SpecGen`, `13.82%` on `ProofGen`, and `6.76%` end-to-end. Bridging this gap requires disciplined agentic synthesis loops (exemplified by `Rust-Prover`, `arXiv:2610.03994v2`, where Lean-4-kernel-backed agents proved all `1,325` theorems across `1,007` problems, alongside `AutoVerus`, `LeanDojo`, `DeepSeek-Prover-V2`, and `AlphaProof`) anchored strictly to a **zero-trust proof kernel** (the de Bruijn criterion in Rocq `9.3.0` and Lean 4) alongside modern metaprogramming (`Ltac2`, `MetaRocq`, `Rocq-Elpi`).

---

## 30-ECTS Curriculum Architecture (`S1–S2`)

Within the `120 ECTS` **M.Sc. in Frontier Cybersecurity & Autonomous Defense (FCAD)**, Track D delivers `30 ECTS` across six tightly coupled `5-ECTS` modules (`2-3-0` contact hours: `2 h` seminar/theory + `3 h` intensive verification studio per week), following the M.Sc. Universal Core (`CHU-501..CHU-504`, `20 ECTS` in `S1`) and preparing students for Cross-Track Seminars (`20 ECTS` across `S2–S3`), Graduate Residency (`CHU-701`, `20 ECTS` in `S3`), and the `30-ECTS` M.Sc. Thesis / Landmark Artifact (`CHU-702` in `S4`).

| Semester | Code | Course Title | ECTS | US CH | Contact | AI Tier | HeavenForge Labs | Prerequisites | Core Proof Stack |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **S1** | [`CHU-6D1`](./chu-6d1.md) | **Machine-Checked OS Verification (seL4)** | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Foundry | `CHU-500` | Isabelle/HOL, seL4 refinement chain, AutoCorres, translation validation, MCS/SMP |
| **S1** | [`CHU-6D2`](./chu-6d2.md) | **RefinedRust 2, Verus & Lean 4 Backends** | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Foundry | `CHU-500` | RefinedRust / Iris / Rocq / Lithium, Verus (linear ghost types + SMT), Charon/Aeneas -> Lean 4 |
| **S2** | [`CHU-6D3`](./chu-6d3.md) | **Hypervisor & TEE Model Checking** | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Foundry, Prometheus | `CHU-502`, `CHU-6D1` | SeKVM/pKVM/CertiKOS/Komodo, TLA+/Apalache/Kani, IOMMU/EPT/NPT/RMP, TDX & SEV-SNP |
| **S2** | [`CHU-6D4`](./chu-6d4.md) | **Verified Compilers & LLVM Soundness** | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Foundry | `CHU-502`, `CHU-6D2` | CompCert, CakeML, Alive2, Vellvm/VIR, UB/poison/undef, Jasmin/FaCT/Spectector |
| **S2** | [`CHU-6D5`](./chu-6d5.md) | **Agentic Proof Generation** | `5` | `2.5` | `2-3-0` | `Tier 1` | Foundry, Prometheus | `CHU-502`, `CHU-503`, `CHU-6D2` | VeriContest, Rust-Prover, AutoVerus, LeanDojo, DeepSeek-Prover, zero-trust proof kernels |
| **S2** | [`CHU-6D6`](./chu-6d6.md) | **Rocq 9.3 Metaprogramming** | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Foundry | `CHU-502`, `CHU-6D1` | Rocq `9.3.0`, Corelib/Stdlib split, `rocq.theory`, Ltac2, MetaRocq, Rocq-Elpi, reflection |

*(All six courses uphold CyberHeaven University's Five-Phase Loop—**Build -> Prove -> Break -> Defend -> Litigate**—and enforce the `<= 18%` Living Syllabus separation between NVAO-locked stable Intended Learning Outcomes and dated frontier modules.)*

---

## Dependency & Progression Architecture

Track D enforces strict prerequisite progression from the Pre-Term Diagnostic Bridge (`CHU-500`) and Universal Core (`CHU-502` Formal Assurance & Specification Science; `CHU-503` Autonomous Cyber Systems & Evaluation) through Semester 1 foundational verification engines (`CHU-6D1`, `CHU-6D2`) into Semester 2 frontier systems (`CHU-6D3`–`CHU-6D6`) and the `50-ECTS` Capstone sequence (`CHU-701`, `CHU-702`).

```mermaid
flowchart TB
    B["CHU-500<br/>Pre-Term Diagnostic Bridge (0 ECTS)"]
    C502["CHU-502 (S1 Core)<br/>Formal Assurance & Spec Science"]
    C503["CHU-503 (S1 Core)<br/>Autonomous Cyber Systems & Eval"]

    subgraph S1["Track D — Semester 1 (10 ECTS)"]
        D1["CHU-6D1<br/>Machine-Checked OS Verification (seL4)"]
        D2["CHU-6D2<br/>RefinedRust 2, Verus & Lean 4 Backends"]
    end

    subgraph S2["Track D — Semester 2 (20 ECTS)"]
        D3["CHU-6D3<br/>Hypervisor & TEE Model Checking"]
        D4["CHU-6D4<br/>Verified Compilers & LLVM Soundness"]
        D5["CHU-6D5<br/>Agentic Proof Generation"]
        D6["CHU-6D6<br/>Rocq 9.3 Metaprogramming"]
    end

    subgraph CAP["Semesters 3-4 Integration & Capstone"]
        SEM["Cross-Track Seminars (20 ECTS)<br/>CHU-6S1, 6S5, 6S6 + External Track"]
        RES["CHU-701 (S3, 20 ECTS)<br/>Graduate Residency / Lab Rotation"]
        THS["CHU-702 (S4, 30 ECTS)<br/>Thesis / Verified Landmark Artifact"]
    end

    B --> C502
    B --> C503
    B --> D1
    B --> D2

    C502 --> D3
    D1 --> D3
    C502 --> D4
    D2 --> D4
    C502 --> D5
    C503 --> D5
    D2 --> D5
    C502 --> D6
    D1 --> D6

    D3 --> SEM
    D4 --> SEM
    D5 --> SEM
    D6 --> SEM
    SEM --> RES
    RES --> THS
```

---

## HeavenForge Lab Integration (`Foundry` & `Prometheus`)

Track D operates primarily inside two physically and logically isolated **HeavenForge Labs**:

- **Formal Verification & Reproducible Build Foundry (`Foundry`):** Dedicated high-core-count proof-checking servers running pinned Nix/hermetic toolchains for Isabelle/HOL, Rocq `9.3.0` (`rocq-core`/`rocq-stdlib`, Dune `rocq.theory`), Lean 4, Verus, Kani, Apalache, CompCert, and Alive2. All student deliverables are compiled and machine-checked inside hermetic runners targeting **SLSA v1.2 Build L3** (isolated build platform with unforgeable provenance) and **SLSA v1.2 Source L3 / Source L4 (Two-party review)**, with air-gapped HSM-signed attestation bundles and strict zero-stub CI checks rejecting any unproved proof holes or trusted axioms outside audited TCB manifests.
- **Prometheus Sovereign AI & Fuzzing Cluster (`Prometheus`):** Supports `CHU-6D3` (AMD SEV-SNP and Intel TDX confidential-computing hosts and isolated hypervisor model-checking sandboxes) and `CHU-6D5` (local inference and reinforcement-learning nodes for agentic proof-synthesis pipelines, isolating synthetic benchmarks from public API telemetry to prevent benchmark contamination and enforce **EU AI Act** compliance).

---

## Research vs. Principal Engineer Capstone Trajectories

Every Track D candidate completes `CHU-701` (`20 ECTS`) and `CHU-702` (`30 ECTS`) along one of two equally rigorous modalities, both requiring a zero-stub machine-checked artifact verified in `Foundry` and defended before an independent examiner panel (within CyberHeaven's calibrated viva workload of `62.7 examiner-hours/year` per faculty member):

| Trajectory Dimension | Research Modality | Principal Engineer Modality |
| :--- | :--- | :--- |
| **Target Output (`CHU-702`)** | Publishable paper targeting POPL, PLDI, OOPSLA, SOSP, OSDI, IEEE S&P, USENIX Security, CAV, or CPP accompanied by a containerized/Nix reproducibility artifact passing formal Artifact Evaluation | Production-hardened verified subsystem merged upstream or deployed to critical infrastructure (e.g., verified seL4 user-space component, Verus-verified Rust kernel/hypervisor module, Alive2 LLVM pass validator, or certified Rocq `9.3.0` extraction pipeline) |
| **Residency Setting (`CHU-701`)** | Supervised rotation inside CyberHeaven's Formal Verification & OS research groups or affiliated academic partner laboratories | Principal verification attachment with an open-source foundation (seL4 Foundation, Linux/Rust ecosystem, LLVM, Rocq community) or EU critical-infrastructure engineering partner |
| **Mandatory Assurance Bar** | Machine-checked proofs (`0` unproved holes), audited TCB/axiom footprint (`Print Assumptions` / `#print axioms`), formal threat model, and independent peer artifact replay | Machine-checked proofs (`0` unproved holes), **SLSA v1.2 Build L3 + Source L4 (Two-party review)** provenance, EUCC / EU CRA technical-file readiness, and measurable runtime/maintenance TCO analysis |
| **Cross-Track Synergies** | Pairs naturally with Track A (`CHU-6A6` Autonomous Patch Verification), Track B (`CHU-6B2` Constant-Time Crypto), or Track C (`CHU-6C2` CHERI OS Porting) | Pairs naturally with `CHU-6S1` (Artifact Evaluation), `CHU-6S5` (Systems Security), or Track E/F (`CHU-6E5` SLSA v1.2, `CHU-6F6` High-Risk AI Audit) |

---

## Academic Integrity, Governance & Cross-References

- **Bimodal AI Policy:** Courses `CHU-6D1`, `CHU-6D2`, `CHU-6D3`, `CHU-6D4`, and `CHU-6D6` enforce **Tier 0/1** separation: core proof foundations, written derivations, and live chalkboard/terminal oral defenses execute strictly in **Tier 0** air-gapped environments (RF-shielded where required), while large-scale proof engineering and artifact integration permit **Tier 1** audited AI orchestration subject to signed prompt logs and independent kernel verification. `CHU-6D5` operates at **Tier 1** by design, treating agentic proof generation itself as the object of scientific measurement and EU AI Act governance (Art. 5, Art. 50 active August 2, 2026; Annex III deadline December 2, 2027; Annex I deadline August 2, 2028 under Digital Omnibus Reg. `(EU) 2026/1744`).
- **Dual Shadow Transcript:** Mastery across Track D is attested via legally recognized **ELM / European Digital Credentials (EDC)** alongside cryptographic **1EdTech Open Badges 3.0 / CLR 2.0** assertions on **W3C VCDM 2.0** linking each graduate's verified theorem corpus and Foundry build digests.

See the complete program structure in [M.Sc. FCAD Program Overview](../../../programs/msc.md) and the full course table in the [M.Sc. FCAD Catalog](../../../catalog/msc-catalog.md).
