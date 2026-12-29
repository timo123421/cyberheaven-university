---
title: "M.Sc. Track E: Offensive Research, Threat Intelligence & Supply Chain"
program: "msc"
track: "E"
total_ects: 30
us_ch: 15.0
image: "../../../assets/images/institution/track-e-offensive-cti.webp"
last_verified: "2026-12-29"
---

# M.Sc. Track E: Offensive Research, Threat Intelligence & Supply Chain (`30 ECTS`)

![Track E Offensive Research, Threat Intelligence and Supply Chain](../../../assets/images/institution/track-e-offensive-cti.webp)

| Program | Track Code | Specialization Credits | US CH (2:1) | Semester Distribution | Governance Gate | Primary HeavenForge Labs |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| M.Sc. FCAD (`120 ECTS`) | **Track E** (`MSC-E`) | **`30 ECTS`** (`6 × 5`) | **`15.0`** | **S1:** `10 ECTS` (`6E1–6E2`) · **S2:** `20 ECTS` (`6E3–6E6`) | **Ethics & Dual-Use Export Veto Committee** | Tartarus, Prometheus, Silicon, Foundry, Aegis Commons, Moot Court |

---

## Mandatory Ethics, Safety & Dual-Use Export Covenant

> [!CAUTION]
> **Hard Defensive & Containment Boundary (Zero Exceptions):** Track E (`CHU-6E1..CHU-6E6`) trains graduate vulnerability researchers, cyber threat intelligence analysts, supply-chain architects, and coordinated-disclosure engineers strictly for **defensive scientific discovery, root-cause mitigation, ecosystem hardening, and lawful accountability**. Every technical module in Track E operates under three non-negotiable institutional controls:
>
> 1. **Isolated Synthetic Scope Only:** All vulnerability analysis, crash triage, Proof-of-Vulnerability (PoV) validation, and firmware rehosting labs execute exclusively inside physically air-gapped **Tartarus Tier-4** ranges, **Silicon** Faraday-shielded benches, or hermetic **Foundry** build nodes against synthetic or explicitly authorized open-source lab targets. Scanning, probing, or targeting external or production systems is grounds for immediate expulsion and statutory referral.
> 2. **Zero Weaponized Artifacts:** Track E produces *only* minimal root-cause triggers, sanitizer-verified PoV harnesses, memory/firmware forensic parsers, detection signatures, SLSA v1.2 attestations, and regression-tested patches. Weaponized exploit chains, functional malware, command-and-control implants, and security-control evasion recipes are strictly forbidden.
> 3. **Statutory Export & Disclosure Oversight:** Every Track E student executes the **CHU Adversarial Covenant** prior to Semester 1 lab provisioning. All curriculum modules, guest lectures, and thesis artifacts undergo pre-screening by the **Ethics & Dual-Use Export Compliance Committee** (holding binding institutional veto power) under **EU Dual-Use Regulation (EU) 2021/821** (including **Commission Delegated Regulation (EU) 2026/2288**, which replaced Annex I on **November 20, 2026**, and Intangible Technology Transfer rules), **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** guidelines, and **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Art. 14 & Art. 24(3)** reporting duties. *(Note: Specific Wassenaar Arrangement exemption boundaries for "intrusion software" following the December 2025 29th Plenary require dedicated external export-counsel verification prior to releasing any non-public tooling or conducting non-EU visiting-researcher transfers.)*

---

## Track Mission & 2031 Engineering Horizon

Between 2027 and 2035, the economics of vulnerability discovery and software supply-chain defense are undergoing a structural inversion. The **DARPA AI Cyber Challenge (AIxCC)** finals (August 2025) demonstrated that open-source autonomous Cyber Reasoning Systems—including Team Atlanta's *Atlantis* and Trail of Bits' *Buttercup*—can discover `86%` (`54/63`) and patch `68%` (`43/63`) of synthetic bugs plus `18` real-world open-source defects at roughly `45` minutes and `~$152` per task. Simultaneously, memory-safe systems languages have reshaped the vulnerability surface: Linux kernel Rust exited experimental status in December 2025, Cloudflare's Rust-based FL2 cut CPU and RAM consumption by more than half, and Android reported memory-safety bugs falling below `20%` alongside Rust parsers entering cellular baseband firmware. Yet logic bugs, race conditions (exemplified by Linux's first Rust CVE, `CVE-2025-68260` in `rust_binder`), unsafe FFI boundaries, closed-source embedded firmware, state-sponsored operational relay-box campaigns, and `xz-utils`-class build/source supply-chain attacks remain acute systemic hazards.

Track E prepares graduate researchers and principal engineers who bridge the entire adversarial-to-defensive lifecycle: diagnosing deep root causes across kernels, browsers, basebands, and embedded firmware (`CHU-6E1`, `CHU-6E3`), automating deterministic crash triage and PoV-to-patch validation (`CHU-6E2`), executing cognitively debiased nation-state attribution (`CHU-6E4`), hardening open-source and enterprise build/source ecosystems to **SLSA v1.2 Build L3** and **Source L3 / Source L4 (Two-Party Review)** (`CHU-6E5`), and architecting legally compliant coordinated disclosure and export-controlled research pipelines (`CHU-6E6`).

---

## Track E Curriculum Matrix (`30 ECTS` / `15.0 US CH`)

| Sem | Code | Course Title | ECTS | US CH | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Prerequisites | Core Focus |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- | :--- |
| **S1** | [`CHU-6E1`](chu-6e1.md) | Kernel, Browser & Baseband Vulnerability Research | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Tartarus | `CHU-500` | Defender-framed root-cause analysis across OS kernels, JIT/DOM sandboxes & cellular basebands; Rust/PAC/MTE/HVCI mitigations |
| **S1** | [`CHU-6E2`](chu-6e2.md) | Zero-Day Triage & Automated PoV Validation | `5` | `2.5` | `2-3-0` | `Tier 1` | Tartarus, Prometheus | `CHU-500` | Crash deduplication, SARIF 2.1.0 + deterministic PoV harnesses, sanitizer-backed triage (SSVC/EPSS) & patch non-regression |
| **S2** | [`CHU-6E3`](chu-6e3.md) | Firmware Reverse Engineering | `5` | `2.5` | `2-3-0` | `Tier 0/1` | Tartarus, Silicon | `CHU-504`, `CHU-6E1` | UEFI/SMM/RTOS/IoT unpacking, Ghidra P-Code headless automation, FirmAE/FirmWire rehosting & hardware root-of-trust hardening |
| **S2** | [`CHU-6E4`](chu-6e4.md) | State-Actor CTI & Campaign Attribution | `5` | `2.5` | `2-2-1` | `Tier 1` | Aegis Commons, Moot Court | `CHU-501`, `CHU-504` | Heuer ACH matrices, Diamond & Q Models, false-flag & ORB analysis, Berkeley Protocol OSINT & national CSIRT sharing |
| **S2** | [`CHU-6E5`](chu-6e5.md) | SLSA v1.2 Ecosystem Hardening | `5` | `2.5` | `2-3-0` | `Tier 1` | Foundry | `CHU-502`, `CHU-6E2` | Verified SLSA v1.2 Build L0–L3 + Source L1–L4 (Two-Party Review), Sigstore/in-toto, Nix hermeticity & CRA Art. 24(3) OSS stewardship |
| **S2** | [`CHU-6E6`](chu-6e6.md) | Dual-Use & Responsible Disclosure Architecture | `5` | `2.5` | `2-1-2` | `Tier 0/1` | Moot Court | `CHU-504`, `CHU-6E1`, `CHU-6E2` | EU 2021/821 + Nov 20 2026 Annex I, ITT ICPs, Linux Foundation CVD, ISO/IEC 29147 & 30111, WODC NL VEP & CRA Art. 14 |

*(Track E pairs with Universal Core `CHU-501..CHU-504` [`20 ECTS` in S1], `20 ECTS` of Cross-Track Seminars [`>= 1` outside Track E, e.g., Track D formal verification or Track F comparative cyber law], `CHU-701` Graduate Residency [`20 ECTS` in S3], and `CHU-702` Thesis / Landmark Artifact [`30 ECTS` in S4] for `120 ECTS` total.)*

---

## Track E Dependency & Synthesis Graph

```mermaid
flowchart TB
    subgraph PRE["Pre-Term & S1 Universal Core"]
        C500["CHU-500<br/>Diagnostic Bridge (0 ECTS)"]
        C501["CHU-501<br/>Frontier Threat Calculus"]
        C502["CHU-502<br/>Formal Assurance"]
        C504["CHU-504<br/>Research Methods & Dual-Use"]
    end

    subgraph S1["Track E — Semester 1 (10 ECTS)"]
        E1["CHU-6E1<br/>Kernel, Browser & Baseband VR<br/>(Tartarus · Tier 0/1)"]
        E2["CHU-6E2<br/>Zero-Day Triage & PoV Validation<br/>(Tartarus/Prometheus · Tier 1)"]
    end

    subgraph S2["Track E — Semester 2 (20 ECTS)"]
        E3["CHU-6E3<br/>Firmware Reverse Engineering<br/>(Tartarus/Silicon · Tier 0/1)"]
        E4["CHU-6E4<br/>State-Actor CTI & Attribution<br/>(Aegis/Moot Court · Tier 1)"]
        E5["CHU-6E5<br/>SLSA v1.2 Ecosystem Hardening<br/>(Foundry · Tier 1)"]
        E6["CHU-6E6<br/>Dual-Use & CVD Architecture<br/>(Moot Court · Tier 0/1)"]
    end

    subgraph CAP["S3–S4 Capstone Modalities"]
        C701["CHU-701 Graduate Residency (20 ECTS)"]
        C702["CHU-702 Thesis / Landmark Artifact (30 ECTS)<br/>Novel Mitigation/Detection + Audited CVD Dossier"]
    end

    C500 --> E1
    C500 --> E2
    C500 --> C501
    C500 --> C502
    C500 --> C504

    E1 --> E3
    C504 --> E3
    C501 --> E4
    C504 --> E4
    C502 --> E5
    E2 --> E5
    C504 --> E6
    E1 --> E6
    E2 --> E6

    E3 --> C701
    E4 --> C701
    E5 --> C701
    E6 --> C701
    C701 --> C702
```

---

## Signature Capstone Trajectories (`CHU-701` & `CHU-702`)

- **Research Modality:** Publication-grade vulnerability-class root-cause study, deterministic firmware-rehosting engine, cognitively debiased attribution benchmark, or supply-chain verification framework targeting IEEE S&P, USENIX Security, ACM CCS, or NDSS—accompanied by a reproducible Nix/container artifact and verified Linux Foundation CVD disclosure record where real open-source flaws are remediated.
- **Principal Engineer Modality:** Production hardening of a critical open-source ecosystem or partner organization—deploying end-to-end **SLSA v1.2 Build L3 + Source L4 (Two-Party Review)** signing pipelines, automated SARIF/PoV triage infrastructure, PSIRT workflows aligned with **ISO/IEC 29147 / 30111** and **CRA Art. 14 / 24(3)**, or memory-safe Rust boundary rewrites with measurable MTTR and defect-density improvements.
