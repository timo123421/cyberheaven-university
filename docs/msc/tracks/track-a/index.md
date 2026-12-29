---
title: "Track A: Autonomous AI Security & Cyber Reasoning Systems"
program: "msc"
track: "A"
total_ects: 30
us_ch: 15.0
last_verified: "2026-12-29"
---

# M.Sc. Track A: Autonomous AI Security & Cyber Reasoning Systems (`30 ECTS`)

![Track A Autonomous AI Security and Cyber Reasoning Systems](../../../assets/images/institution/track-a-ai-crs.webp)

| Program | Track Code | Specialization Load | US CH (2:1) | Semester Distribution | Primary HeavenForge Labs | Dominant AI Policy |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (`120 ECTS`) | `MSC-A` | `30 ECTS` (`6 × 5 ECTS`) | `15.0` | `S1`: `10 ECTS` · `S2`: `20 ECTS` | Prometheus, Tartarus, Foundry, Aegis Commons | **Tier 1** (Audited Force-Multiplier) |

---

## Track Mission & 2031 Engineering Horizon

The August 2025 **DARPA AI Cyber Challenge (AIxCC)** finals permanently altered the economics of software security. Autonomous Cyber Reasoning Systems (CRSs) analyzed over `54 million` lines of code, discovered `54 of 63` synthetic vulnerabilities (`86%`), synthesized verified patches for `43 of 63` (`68%`), and uncovered `18` real-world vulnerabilities (`6` in C, `12` in Java; `11` patched) at an average runtime of roughly `45 minutes` and `~$152` per task. With the open-source release of **Team Atlanta's `Atlantis`** ($4M first place) and **Trail of Bits' `Buttercup`** ($3M second place), automated vulnerability discovery is rapidly becoming commoditized and dual-use.

Yet empirical benchmarks expose an equally decisive asymmetry. On **VeriContest** (Xie et al., arXiv:2605.08553v2, May 2026; `1,006` Rust + `Verus` problems; revisited by `Rust-Prover`, arXiv:2610.03994, October 2026), the strongest of ten evaluated frontier models achieved `97.51%` `pass@1` on natural-language-to-code generation (`CodeGen`) while dropping sharply to `57.16%` on formal specification generation (`SpecGen`), `13.82%` on machine-checked proof generation (`ProofGen`), and `6.76%` end-to-end. Simultaneously, enterprise adoption of autonomous tool-calling agents has expanded the attack surface documented across the **OWASP Agentic Top 10** (`ASI01–ASI10`, December 2025), the **OWASP Top 10 for LLM Applications 2026** (August 2026, where Excessive Agency rose from LLM06:2025 to `LLM03:2026` as the ranking began blending expert consensus with real-world incident data), the **Agent Control Standard (ACS) & Agent Bill of Materials (`AgBOM`)** (September 2026), and **MITRE ATLAS v2026.12** (23 December 2026; `17` tactics, `240` techniques, `44` mitigations, `85` case studies; the earlier `v2026.10` snapshot listed `16` tactics and `129` techniques with `92` subtechniques).

**M.Sc. Track A** trains frontier researchers and principal security engineers who master both sides of autonomous security: building deterministic-plus-agentic Cyber Reasoning Systems that discover, triage, and formally verify patches at scale, while architecting mathematically bounded runtime containment, contamination-resistant evaluations, and mechanistic internal-state detectors that prevent autonomous agents from becoming high-speed confused deputies.

---

## Curriculum Architecture (`30 ECTS` Specialization Core)

Track A pairs directly with the `20 ECTS` M.Sc. Universal Core (`CHU-501..CHU-504`) in Semester 1, expands into four specialized frontier modules in Semester 2, and feeds into `20 ECTS` of Cross-Track Seminars (`CHU-6S1..CHU-6S6`, with at least one outside Track A), `20 ECTS` of Graduate Residency (`CHU-701`), and the `30 ECTS` Thesis or Landmark Artifact (`CHU-702`).

| Sem | Code | Course Title | ECTS | US CH | Contact | AI Tier | Labs | Prerequisites |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **S1** | [`CHU-6A1`](./chu-6a1.md) | Advanced Fuzzing & Symbolic Execution | `5` | `2.5` | `2-3-0` | Tier 1 | Prometheus, Tartarus | `CHU-500` |
| **S1** | [`CHU-6A2`](./chu-6a2.md) | Multi-Agent CRS Architecture | `5` | `2.5` | `2-3-0` | Tier 1 | Prometheus, Tartarus | `CHU-500` |
| **S2** | [`CHU-6A3`](./chu-6a3.md) | Runtime Policy & ACS/AgBOM Enforcement | `5` | `2.5` | `2-2-1` | Tier 1 | Prometheus, Aegis Commons | `CHU-503`, `CHU-6A2` |
| **S2** | [`CHU-6A4`](./chu-6a4.md) | Benchmark Design & Anti-Contamination | `5` | `2.5` | `2-2-1` | Tier 1 | Prometheus | `CHU-503`, `CHU-504` |
| **S2** | [`CHU-6A5`](./chu-6a5.md) | Mechanistic Interpretability for Attack Detection | `5` | `2.5` | `2-3-0` | Tier 1 | Prometheus | `CHU-503`, `CHU-6A2` |
| **S2** | [`CHU-6A6`](./chu-6a6.md) | Autonomous Patch Verification | `5` | `2.5` | `2-3-0` | Tier 1 | Prometheus, Foundry | `CHU-502`, `CHU-6A1`, `CHU-6A2` |

---

## Track Dependency & Capstone Trajectory Graph

```mermaid
flowchart TB
    subgraph PRE["Pre-Term & M.Sc. Universal Core (S0–S1)"]
        C500["CHU-500<br/>Diagnostic Bridge (0 ECTS)"]
        C502["CHU-502<br/>Formal Assurance (5 ECTS)"]
        C503["CHU-503<br/>Autonomous Cyber Systems (5 ECTS)"]
        C504["CHU-504<br/>Research Methods & Dual-Use (5 ECTS)"]
    end

    subgraph S1["Track A — Semester 1 (10 ECTS)"]
        A1["CHU-6A1<br/>Advanced Fuzzing &<br/>Symbolic Execution"]
        A2["CHU-6A2<br/>Multi-Agent CRS<br/>Architecture"]
    end

    subgraph S2["Track A — Semester 2 (20 ECTS)"]
        A3["CHU-6A3<br/>Runtime Policy &<br/>ACS/AgBOM Enforcement"]
        A4["CHU-6A4<br/>Benchmark Design &<br/>Anti-Contamination"]
        A5["CHU-6A5<br/>Mechanistic Interpretability<br/>for Attack Detection"]
        A6["CHU-6A6<br/>Autonomous Patch<br/>Verification"]
    end

    subgraph CAP["Semesters 3–4 Capstone & Modalities (50 ECTS)"]
        C701["CHU-701<br/>Graduate Residency / Lab Rotation (20 ECTS)"]
        C702["CHU-702<br/>M.Sc. Thesis / Landmark Artifact (30 ECTS)"]
        RES["Research Modality<br/>IEEE S&P / USENIX / CCS / NeurIPS Paper<br/>+ Reproducible Nix Artifact"]
        ENG["Principal Engineer Modality<br/>Open-Source CRS Subsystem or<br/>Production ACS/AgBOM Agent Firewall"]
    end

    C500 --> A1
    C500 --> A2
    C503 --> A3
    A2 --> A3
    C503 --> A4
    C504 --> A4
    C503 --> A5
    A2 --> A5
    C502 --> A6
    A1 --> A6
    A2 --> A6

    A3 --> C701
    A4 --> C701
    A5 --> C701
    A6 --> C701
    C701 --> C702
    C702 --> RES
    C702 --> ENG
```

---

## HeavenForge Infrastructure & Bimodal AI Governance

Track A executes across four physically isolated HeavenForge facilities:

- **Prometheus Sovereign AI & Fuzzing Cluster:** Local Intel TDX / AMD SEV-SNP hosts paired with Nvidia H200/B200 confidential-computing nodes running open-weights models, Sparse Autoencoder (SAE) activation probes, high-throughput `LibAFL`/`SymCC` fuzzing farms, and sealed anti-contamination evaluation suites without leaking proprietary targets to third-party APIs.
- **Tartarus Tier-4 Cyber Range:** Air-gapped bare-metal target clusters (`>2,000` cores) with hardware kill-switches and rapid snapshot rollback where CRSs execute synthetic Proof-of-Vulnerability (PoV) reproduction and regression stress tests.
- **Formal Verification & Reproducible Build Foundry:** Parallel proof-checking servers (`Rocq 9.3.0`, `Lean 4`, `Verus`, `Alive2`) and air-gapped signing runners enforcing **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** on autonomously synthesized patches and signed `AgBOM` manifests.
- **Aegis Commons Live Enterprise SOC:** Controlled telemetry streams and simulated **EU CRA Art. 14** (`24h/72h/14d` via ENISA SRP / NL MijnNCSC) and **NL Cbw (NIS2)** escalation workflows validating runtime ACS agent-firewall alerts under realistic latency budgets.

Every Track A module operates under **Tier 1 (Audited Force-Multiplier)** orchestration: students are explicitly required to build and orchestrate multi-agent systems, while maintaining cryptographically signed Git provenance, complete prompt/tool-call audit logs, and personal human accountability during **Tier 0** air-gapped oral defenses. All assessments and runtime AI auditing comply with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** Art. 5 (banning emotion recognition), Art. 50 (mandatory AI disclosure), and Annex III conformity timelines (**2 December 2027**).

---

## Capstone Modalities & ENISA ECSF Alignment

Track A graduates map primarily to the ENISA European Cybersecurity Skills Framework (**ECSF**) profiles of **Cybersecurity Researcher**, **Cybersecurity Architect**, and **Cybersecurity Implementer**:

- **Research Modality (`CHU-701` + `CHU-702`):** Produces a top-tier publication submission (IEEE S&P, USENIX Security, ACM CCS, NDSS, ICML/NeurIPS) paired with a contamination-audited Nix/container evaluation artifact—such as a novel hybrid symbolic-fuzzer scheduler, an SAE-based representation-rerouting probe against adaptive prompt injections, or a formally verified patch-equivalence checker.
- **Principal Engineer Modality (`CHU-701` + `CHU-702`):** Ships a hardened, open-source CRS component or production `ACS`/`AgBOM` runtime agent firewall integrated with Aegis Commons or a critical-infrastructure partner, audited against **SLSA v1.2 Build L3 / Source L4** and **EU CRA Art. 14 & Art. 24(3)** open-source steward readiness criteria.

See the full M.Sc. degree architecture in [M.Sc. FCAD Program Specification](../../../programs/msc.md) and the complete 49-unit registry in the [M.Sc. FCAD Course Catalog](../../../catalog/msc-catalog.md).
