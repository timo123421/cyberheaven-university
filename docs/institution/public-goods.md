---
title: "Open-Source Public Goods Commitment (HeavenCommons)"
section: "institution"
last_verified: "2026-12-29"
---

# Open-Source Public Goods Commitment (*HeavenCommons*)

A specialized engineering university educating `800–1,200` on-campus students cannot close a global cybersecurity skills deficit—where `95%` of organizations report team skill gaps (ISC2, Dec 2026) and `65%` of large enterprises struggle with supply-chain resilience (WEF, Jan 2026)—by locking its knowledge behind tuition walls. CyberHeaven University (**CHU**) therefore operates as an **open-source public-goods multiplier**, publishing **four structural public goods** starting in Year 1 under permissive open licenses (`CC-BY-SA 4.0` for educational texts; `Apache-2.0` / `MIT` for software, proof skeletons, and infrastructure blueprints).

Every single public-goods release passes mandatory **Ethics & Dual-Use Export Compliance Committee** pre-screening under **Regulation (EU) 2021/821** (and **Commission Delegated Regulation (EU) 2026/2288**, Nov 20, 2026 Annex I) and **SLSA `v1.2` Build L3 + Source L4 (Two-party review)** signing prior to publication.

---

## 1. The Four Structural Public Goods

### Public Good 1 — Open Curriculum-as-Code (`cyberheaven-university/`)
- **What Is Published:** All `115` unit specifications (`47` B.Sc., `4` Gates, `12` Electives, `3` EAC Physics, `49` M.Sc.), mathematical problem sets, **Lean 4 / Rocq `9.3.0` / Verus / TLA+** proof skeletons (verified `0 sorry`, `0 admit`), canonical reading lists, deterministic repository validators (`scripts/validate.py`), and quarterly **Taxonomy-Drift CI** workflows aligned to **MITRE ATLAS `v2026.12`** (catching silent upstream removals such as the historical `v2026.10` drop of `AML.T0019`, `AML.T0024.002`).
- **Institutional Value:** Allows any university worldwide—including under-resourced public institutions across Europe, Africa, Latin America, and Asia—to fork CHU's complete curriculum, adopt the `18%` Living Syllabus engine, and verify accreditation mappings (`ENISA ECSF`, `NIST NICE v2.2.0`, `ACM/IEEE CS2023`, `EUCC`) free of charge.
- **License:** `CC-BY-SA 4.0` (course texts & diagrams) + `Apache-2.0` (scripts, schemas, proof harnesses).

### Public Good 2 — Defensive *Tartarus* Scenarios & EU CRA / NIS2 Playbooks
- **What Is Published:** Reusable, air-gapped **Terraform / OpenTofu**, **Kubernetes**, **NixOS**, and **Aegis Commons** defensive range blueprints paired with operational incident-response playbooks for **EU CRA Article 14** (`24h/72h/14d` via ENISA SRP / `MijnNCSC`, active since 11 Sep 2026), **CRA Article 24(3)** OSS Stewardship (effective 11 Dec 2027), **Dutch *Cyberbeveiligingswet* / NIS2** (`15 Aug 2026`), and **DORA** (initial notification within `4h` from classification as major and no later than `24h` from becoming aware under `Del. Reg. (EU) 2025/301` Art. 5(1)(a), plus `TIBER-EU`).
- **Target Beneficiaries:** European SMEs, municipal governments, hospitals, public libraries, and volunteer open-source maintainers facing legally binding reporting clocks without Fortune-500 SOC budgets.
- **Safety Boundary:** Strictly defensive—containing blue-team telemetry pipelines, hardening templates, synthetic replay logs, and tabletop crisis scripts. Zero weaponized exploits or external-target offensive tooling are ever published.

### Public Good 3 — Open Verifiable-Credential Schemas (`OB 3.0 / CLR 2.0` + `ELM / EDC`)
- **What Is Published:** Reference cryptographic libraries, JSON-LD contexts, CLI signers/verifiers, and test vectors implementing CHU's **dual Shadow Transcript architecture**:
  1. **1EdTech Open Badges 3.0 / CLR 2.0** assertions on **W3C Verifiable Credentials Data Model 2.0** (W3C Recommendation, 15 May 2025) with compressed `BitstringStatusListEntry` revocation;
  2. Companion **European Learning Model (ELM) / European Digital Credentials (EDC)** metadata envelopes encoding EQF level (6/7), ECTS credits, assessment modality, and NVAO QA links—bridging the gap noted in **Implementing Regulation (EU) 2026/1731** (15 Jul 2026) while W3C VCDM educational EUDI Wallet profiles mature.
- **Institutional Value:** Gives European universities a turnkey, vendor-neutral open-source reference stack to counter LLM-era diploma skepticism without surrendering student credentials to proprietary SaaS lock-in.

### Public Good 4 — Annual *Summer Forge* Public Reports & Hardened OSS Artifacts
- **What Is Published:** Following each summer's `FRG-251` (Year 2->3), `FRG-351` (Year 3->4), and `CHU-701` (M.Sc. Residency) cohorts, CHU publishes an audited public engineering report and artifact bundle containing:
  - Continuous fuzzing harnesses (`LibAFL`, `libFuzzer`, `Jazzer`) contributed upstream to critical public-interest open-source software;
  - Incremental memory-safety migrations (`C -> safe Rust` with audited FFI shims and `CHERIoT` compartmentalization studies);
  - Responsibly disclosed vulnerabilities and regression-tested patches cleared through **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**—extending the open-source public-interest model pioneered by DARPA AIxCC (*Atlantis* / *Buttercup*).

---

## 2. Public-Goods Release, Dual-Use Screening & SLSA `v1.2` Signing Pipeline

```mermaid
flowchart LR
    DEV["Student / Faculty Contribution<br/>(Syllabi · Tartarus Defensive IaC ·<br/>VC Schemas · Summer Forge Patches)"] --> CI["Automated CI Checks<br/>validate.py · pytest · Proof Check<br/>(0 sorry / 0 admit / 0 v1.0 codes)"]
    CI --> REV["SLSA v1.2 Source L4 Gate<br/>(Enforced Two-Party Peer Review<br/>on Protected Branch)"]
    REV --> EED{"Ethics & Dual-Use<br/>Pre-Screening<br/>(EU 2021/821 Annex I<br/>+ LF CVD Embargo)"}
    EED -- "VETO / Hold" --> REM["Redesign or Hold Until<br/>Vendor Patch & Embargo Clear"]
    EED -- "Cleared" --> BLD["Foundry Isolated Builder (CHU Hermetic Nix)<br/>SLSA v1.2 Build L3 Provenance<br/>+ CycloneDX SBOM + Sigstore Sign"]
    BLD --> PUB["Public Release on HeavenCommons<br/>(CC-BY-SA 4.0 / Apache-2.0 / MIT)<br/>+ CRA Art. 24(3) Steward Metadata"]
```

---

## 3. CRA Article 24(3) Open-Source Software Steward Compliance

Under **Regulation (EU) 2024/2847 (Cyber Resilience Act)**, organizations systematically supporting open-source software intended for commercial activities incur lightweight **Open-Source Software Steward** duties (`Article 24`, with full applicability **11 December 2027**). CHU proactively models exemplary European OSS Stewardship across all four public goods by:

1. Publishing a clear, machine-readable `SECURITY.md` vulnerability-handling policy aligned with **Linux Foundation CVD**;
2. Emitting **SLSA `v1.2` Build L3** provenance attestations, **Source L4** two-party review metadata, and **CycloneDX/SPDX SBOMs** for every released artifact;
3. Cooperating transparently with national CSIRTs (`NCSC-NL` / `MijnNCSC`) and ENISA SRP when active exploitation impacts any CHU-stewarded software package;
4. Documenting explicitly that public goods are provided under open-source licenses with zero hidden commercial paywalls or telemetry tracking.
