---
title: "Track B: Post-Quantum Cryptography & Privacy-Enhancing Technologies"
program: "msc"
track: "B"
total_ects: 30
us_ch: 15.0
last_verified: "2026-12-29"
---

# M.Sc. Track B: Post-Quantum Cryptography & Privacy-Enhancing Technologies (`30 ECTS`)

![Track B Post-Quantum Cryptography and Privacy-Enhancing Technologies](../../../assets/images/institution/track-b-pqc-pets.webp)

| Program | Track Code | Specialization Load | US CH (2:1) | Semester Distribution | Primary HeavenForge Labs | Dominant AI Policy |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (`120 ECTS`) | `MSC-B` | `30 ECTS` (`6 × 5 ECTS`) | `15.0` | `S1`: `10 ECTS` (`6B1–6B2`) · `S2`: `20 ECTS` (`6B3–6B6`) | Foundry, Silicon, Prometheus, Moot Court | **Tier 0/1** (Air-Gapped Proofs & Core Audits; Audited Tier 1 Synthesis & Experiments) |

---

## Track Mission & 2031 Engineering Horizon

Modern cryptographic infrastructure is undergoing its most consequential architectural transition since the invention of public-key cryptography in the 1970s. On August 13, 2024, NIST finalized its inaugural post-quantum standards—**FIPS 203 (ML-KEM)**, **FIPS 204 (ML-DSA)**, and **FIPS 205 (SLH-DSA)**—followed on March 11, 2025 by the selection of the code-based key encapsulation mechanism **HQC** (`NIST IR 8545`, with final standard publication projected around 2027 in secondary transition trackers) as an algorithmic hedge independent of structured lattices, while forthcoming **FIPS 206 (FN-DSA / FALCON)** remains in development. Simultaneously, **NIST IR 8547** (Final, October 2026) establishes transition milestones deprecating quantum-vulnerable 112-bit public-key systems after 2030 and disallowing classical RSA, finite-field Diffie-Hellman, and elliptic-curve key establishment and signatures after 2035. Alongside the quantum transition, **IETF PQUIP** standardized post-quantum hybrid terminology in **RFC 9794** (June 2025), and **ETSI TS 103 744** (V1.2.1 in March 2025; V1.2.2 in February 2026) specified hybrid key-exchange combiners for European telecommunications and sovereign infrastructure.

Graduates of CyberHeaven University's **M.Sc. in Frontier Cybersecurity & Autonomous Defense (FCAD)** entering the workforce between 2029 and 2031 will not merely swap algorithm identifiers inside TLS configuration files. As **KyberSlash** (2024–2025) proved on production ML-KEM stacks, post-quantum mathematics inherits—and in many cases amplifies—microarchitectural timing leaks, compiler optimization hazards, electromagnetic power side-channels, and physical fault-injection vulnerabilities. At the exact same moment, enterprise and sovereign AI deployments demand mathematical privacy guarantees—verifiable zero-knowledge compute, threshold key custody eliminating single points of compromise, and tightly audited differential privacy for large language models operating under the **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** and **EU Cyber Resilience Act (Reg. (EU) 2024/2847)**.

**M.Sc. Track B (`30 ECTS` / `15.0 US CH` at exact `2:1`)** bridges rigorous algebraic cryptanalysis, constant-time hardware-software co-design, distributed threshold and multi-party computation, zero-knowledge proof systems and circuit verification, differentially private machine learning, and global cryptographic standardization. Anchored in CyberHeaven University's **Math-to-Metal Traceability** and **Five-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`)**, Track B trains cryptographic researchers and principal security engineers who can prove a security reduction at the chalkboard, inspect assembly and oscilloscope power traces for leakage, audit an under-constrained zkVM circuit, empirically detect a broken DP-SGD accounting loop, and defend a hybrid migration roadmap before European regulators and standards bodies.

---

## Curriculum Architecture (`30 ECTS` Specialization Core)

Track B forms the `30 ECTS` specialization core of the `120 ECTS` M.Sc. FCAD single-student path (`20` Universal Core `CHU-501..CHU-504` + `30` Track B + `20` Cross-Track Seminars `CHU-6S1..CHU-6S6` or cross-track electives with at least one outside Track B + `20` Graduate Residency `CHU-701` + `30` Thesis or Landmark Artifact `CHU-702`). Semester 1 establishes post-quantum mathematical hardness and constant-time hardware/software discipline (`CHU-6B1`, `CHU-6B2`), unlocking four frontier privacy, verifiable-compute, and migration modules in Semester 2 (`CHU-6B3..CHU-6B6`).

| Sem | Code | Course Title | ECTS | US CH | Contact | AI Tier | HeavenForge Labs | Prerequisites |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **S1** | [`CHU-6B1`](./chu-6b1.md) | Advanced Lattice & Code-Based Cryptography | `5` | `2.5` | `3-1-1` | **Tier 0/1** | Foundry | `CHU-500` |
| **S1** | [`CHU-6B2`](./chu-6b2.md) | Constant-Time Hardware/Software Cryptography | `5` | `2.5` | `2-3-0` | **Tier 0/1** | Foundry, Silicon | `CHU-500` |
| **S2** | [`CHU-6B3`](./chu-6b3.md) | Threshold & MPC Protocols | `5` | `2.5` | `3-2-0` | **Tier 0/1** | Foundry | `CHU-502`, `CHU-6B1` |
| **S2** | [`CHU-6B4`](./chu-6b4.md) | Zero-Knowledge Proofs & Verifiable Compute | `5` | `2.5` | `3-2-0` | **Tier 0/1** | Foundry, Prometheus | `CHU-502`, `CHU-6B1` |
| **S2** | [`CHU-6B5`](./chu-6b5.md) | Differential Privacy for LLMs | `5` | `2.5` | `2-2-1` | **Tier 1** | Prometheus | `CHU-503`, `CHU-6B1` |
| **S2** | [`CHU-6B6`](./chu-6b6.md) | Cryptographic Standardization & Migration Studies | `5` | `2.5` | `2-1-2` | **Tier 0/1** | Foundry, Moot Court | `CHU-501`, `CHU-6B1`, `CHU-6B2` |

---

## Track Dependency & Capstone Trajectory Graph

```mermaid
flowchart TB
    subgraph PRE["Pre-Term & M.Sc. Universal Core (S0–S1)"]
        C500["CHU-500<br/>Diagnostic Bridge (0 ECTS)"]
        C501["CHU-501<br/>Frontier Threat Calculus & Geopolitics"]
        C502["CHU-502<br/>Formal Assurance & Spec Science"]
        C503["CHU-503<br/>Autonomous Cyber Systems & Eval"]
        C504["CHU-504<br/>Research Methods & Dual-Use Gov."]
    end

    subgraph S1["Track B Foundations — Semester 1 (10 ECTS)"]
        B1["CHU-6B1<br/>Advanced Lattice & Code-Based<br/>Cryptography (Foundry)"]
        B2["CHU-6B2<br/>Constant-Time HW/SW<br/>Cryptography (Foundry, Silicon)"]
    end

    subgraph S2["Track B Frontier PETs & Migration — Semester 2 (20 ECTS)"]
        B3["CHU-6B3<br/>Threshold & MPC Protocols<br/>(Foundry)"]
        B4["CHU-6B4<br/>Zero-Knowledge Proofs &<br/>Verifiable Compute (Foundry, Prometheus)"]
        B5["CHU-6B5<br/>Differential Privacy for LLMs<br/>(Prometheus)"]
        B6["CHU-6B6<br/>Cryptographic Standardization &<br/>Migration Studies (Foundry, Moot Court)"]
    end

    subgraph CAP["Seminars & Capstone Modalities (S2–S4, 70 ECTS)"]
        SEM["Cross-Track Seminars (20 ECTS)<br/>e.g. CHU-6S6 Standardization Practicum<br/>+ >=1 Outside Track B (Track C / D / F)"]
        C701["CHU-701<br/>Graduate Residency / Lab Rotation (20 ECTS)"]
        C702["CHU-702<br/>M.Sc. Thesis / Landmark Artifact (30 ECTS)"]
        RES["Research Modality<br/>CRYPTO / EUROCRYPT / CHES / IEEE S&P Paper<br/>+ Reproducible Artifact"]
        ENG["Principal Engineer Modality<br/>Verified PQC/ZKP/MPC Library or<br/>Enterprise Hybrid CBOM Migration Stack"]
    end

    C500 --> B1
    C500 --> B2
    C502 --> B3
    B1 --> B3
    C502 --> B4
    B1 --> B4
    C503 --> B5
    B1 --> B5
    C501 --> B6
    B1 --> B6
    B2 --> B6

    B3 --> SEM
    B4 --> SEM
    B5 --> SEM
    B6 --> SEM
    C504 --> SEM
    SEM --> C701
    C701 --> C702
    C702 --> RES
    C702 --> ENG
```

---

## HeavenForge Lab Infrastructure & Assurance Governance

Track B bridges symbolic mathematics, cycle-accurate silicon physics, GPU-scale privacy auditing, and statutory litigation across four physically segmented HeavenForge facilities:

| HeavenForge Facility | Track B Courses | Specialized Apparatus & Cryptographic Workload |
| :--- | :--- | :--- |
| **Formal Verification & Reproducible Build Foundry** | `CHU-6B1`, `CHU-6B2`, `CHU-6B3`, `CHU-6B4`, `CHU-6B6` | Parallel proof-checking servers (`Rocq 9.3.0`, `Lean 4`, `Verus`, `Jasmin`, `EasyCrypt`, `Picus`), HSMs, air-gapped signing nodes, and hermetic Nix runners paired with **SLSA v1.2 Build L3** isolated unforgeable provenance and **Source L3 / Source L4 (Two-party review)** across every cryptographic library release and CBOM artifact. |
| **Silicon/Photonics & Side-Channel Lab** | `CHU-6B2` | High-bandwidth digital oscilloscopes, ChipWhisperer side-channel capture platforms, electromagnetic probes, and FPGA boards for Test Vector Leakage Assessment (TVLA), first- and higher-order masked ML-KEM power-trace verification, and Intel Tunable Replica Circuit (TRC)-inspired glitch-sensor calibration experiments. |
| **Prometheus Sovereign AI & Fuzzing Cluster** | `CHU-6B4`, `CHU-6B5` | Local Intel TDX / AMD SEV-SNP hosts paired with Nvidia H200/B200 confidential-computing nodes executing GPU-accelerated multi-scalar multiplication (MSM) and FRI/zkVM proving benchmarks (`CHU-6B4`) as well as differentially private LLM fine-tuning (DP-SGD), Privacy Loss Distribution (PLD) accounting, and single-run canary privacy audits (`CHU-6B5`) without leaking sensitive synthetic corpora to public APIs. |
| **Hague-Style Moot Court & Crisis War Room** | `CHU-6B6` | Simulated IETF/ETSI/NIST standardization hearings, European CRA Art. 14 cryptographic vulnerability disclosure briefings, and cross-examination of hybrid migration liability postures under `NIST IR 8547`, `DORA`, and `NIS2/Cbw`. |

### Bimodal AI Policy & Viva Capacity Discipline

Five of Track B's six modules (`CHU-6B1..6B4`, `CHU-6B6`) operate under **Tier 0/1** bimodal governance: chalkboard security proofs, manual cryptanalytic derivations, constant-time assembly audits, and summative oral defenses run strictly air-gapped (**Tier 0**, RF-shielded where required), whereas large-scale lattice-estimator parameter sweeps, SMT-backed circuit auditing, and CBOM automation leverage audited **Tier 1** workflows with signed Git provenance and full prompt/tool audit logs. `CHU-6B5` operates under **Tier 1** for GPU-scale LLM privacy experiments while maintaining **Tier 0** human viva examination on formal $(\varepsilon, \delta)$-DP and Rényi DP derivations.

Across the university's steady-state assessment model (`800` total students—`600` B.Sc. and `200` M.Sc.—examined by `67` faculty examiners), oral defense capacity is budgeted at the verified operational baseline of **`62.7 examiner-hours/year`** per examiner (`2,400` annual regular viva hours plus `1,800` Qualifying Gate panel hours divided by `67`). All Track B oral assessments are conducted strictly by human faculty in full compliance with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** Art. 5 (prohibition on emotion recognition in education) and Art. 50 transparency rules.

---

## Research vs. Principal Engineer Trajectories & ECSF Alignment

Track B maps directly to the ENISA European Cybersecurity Skills Framework (**ECSF**) profiles of **Cybersecurity Researcher**, **Cybersecurity Architect**, and **Cybersecurity Implementer**, with mandatory cross-track breadth (`>= 1` seminar outside Track B, commonly drawn from Track C silicon fault physics `CHU-6C1`, Track D verified compilers `CHU-6D4`, or Track F comparative cyber law `CHU-6F1`, alongside Track B's natural companion seminar `CHU-6S6` *Cryptographic Standardization Practicum*).

- **Research Modality (`CHU-701` + `CHU-702`):** Students complete a research lab rotation and produce a publication-grade paper targeting IACR CRYPTO, EUROCRYPT, ASIACRYPT, CHES, IEEE S&P, USENIX Security, ACM CCS, or NeurIPS/ICML accompanied by a reproducible Nix/container artifact. Representative theses include tightening hybrid BKZ-sieving cost models for Module-LWE / HQC parameters, machine-checking higher-order masked ML-DSA signing in `Jasmin`/`EasyCrypt`, proving UC security for two-round threshold post-quantum signatures, building automated SMT/abstract-interpretation detectors for under-constrained zkVM lookup arguments, or deriving tighter single-run DP-LLM auditing lower bounds.
- **Principal Engineer Modality (`CHU-701` + `CHU-702`):** Students embed with a European payment infrastructure operator, sovereign cloud provider, HSM vendor, telecom operator, or open-source cryptographic foundation to ship a production-hardened, independently audited landmark artifact. Representative deliverables include a formally verified, TVLA-clean Rust/assembly ML-KEM + HQC hybrid library, a `RFC 9591` FROST threshold custody engine integrated with HSM root-of-trust attestation, a CycloneDX 1.6 CBOM discovery-and-remediation pipeline executing zero-downtime `X25519MLKEM768` TLS 1.3 / QUIC migration, or a sovereign DP-LLM fine-tuning pipeline certified for **EU AI Act Annex III** readiness (active December 2, 2027) and **SLSA v1.2 Build L3 / Source L4** release provenance.

See the complete graduate degree rules in [M.Sc. FCAD Program Specification](../../../programs/msc.md) and all 49 registered graduate units in the [M.Sc. FCAD Course Catalog](../../../catalog/msc-catalog.md).
