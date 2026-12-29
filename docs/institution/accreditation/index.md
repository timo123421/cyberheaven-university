---
title: "Accreditation, Statutory Quality Assurance & Qualification Frameworks"
section: "institution"
last_verified: "2026-12-29"
---

# Accreditation, Statutory Quality Assurance & Qualification Frameworks

![CyberHeaven University Accreditation & Quality Assurance Portal](../../assets/images/institution/portal-accreditation.webp)

CyberHeaven University (**CHU**) operates under a Netherlands/European Union reference jurisdiction while engineering full transatlantic degree portability and machine-readable workforce-framework transparency. Rather than treating accreditation as a retrospective paperwork hurdle, CHU designs every credit bucket (`240 ECTS` B.Sc. / `120 ECTS` M.Sc. / `300 ECTS` 4+1 / `+16 ECTS` EAC Physics), workload calendar (`18–20` weeks, `40.0 h/wk` WO norm), and examination gate (`GATE-I..IV`) directly against **eight international accreditation and qualification standards**.

> [!NOTE]
> **Pre-Submission Draft Notice:** All regulatory dossiers and statutory examination regulations under `docs/institution/accreditation/`—specifically the [NVAO `LEO ho` Dossier Outline](nvao-leo-ho-dossier.md) and the [Draft Teaching & Examination Regulations (`OER`)](oer-draft.md)—are **pre-submission institutional drafts** prepared for Phase 0 (`Q1 2027`) legal review and formal Academic Senate ratification. CHU is a founding institutional blueprint and does not claim granted NVAO, RIO, or ABET accreditation prior to formal statutory decisions.

---

## 1. Multi-Framework Accreditation Alignment Summary (Verified `2026-12-29`)

| Framework / Authority | Scope & Statutory / Standard Status (2026) | CHU Alignment & Operational Pathway | Detailed Dossier |
| :--- | :--- | :--- | :--- |
| **NVAO / Bologna (Netherlands)** | Revised Assessment Framework effective **1 April 2024**; `Uitvoeringsregels 2026` effective **1 September 2026**; digital **`LEO ho`** filing live since **3 Dec 2024** (`15–20 pp` dossier + first `60 EC` + final specimens + language policy + draft `OER`) | New institution without `ITK`: **`verzwaarde TNO`** + **`RIO`** registration + mandatory **3-year review (`Standards 10 & 11`)** -> 6-year renewal toward indefinite accreditation. **Joint Degree / Fellowship Pilot fallback** ready if domestic `verzwaarde TNO` runs past Q3 2027. | [NVAO `LEO ho` Dossier (DRAFT)](nvao-leo-ho-dossier.md) · [Draft `OER`](oer-draft.md) |
| **ABET CAC** (*Cybersecurity*) | Computing Accreditation Commission criteria: computing core, privacy/security, local/global impact, `>= 6` US CH advanced math (discrete + statistics) | **Strong direct compliance** across CHU's `240-ECTS` (`120.0 US CH` at `2:1`) B.Sc. ASCE; formal `~18-month` cycle launches once Cohort 1 graduates (`2031`: Jan 31 request / Jul 1 SSR / Oct–Nov site visit). | [ABET CAC & EAC Analysis](abet-cac-eac.md) |
| **ABET EAC** (*Cybersecurity Engineering*) | Engineering Accreditation Commission criteria: `>= 30 US CH` (`60 ECTS` at `2:1`) math + basic sciences (incl. experimental natural science) and `>= 45 US CH` engineering | Audited **`21-ECTS` dedicated shortfall** (`39` `MTH+STA` ECTS = `19.5 US CH`, or `15–17 ECTS` net after `~4–6` embedded physics). Resolved via optional **`+16 ECTS` EAC Physics Dual-Track** (`PHY-131/231/331` -> `55 + 5 = 60 ECTS` / `30.0 US CH`). | [ABET CAC & EAC Analysis](abet-cac-eac.md) |
| **ENISA ECSF & e-CF (`EN 16234-1`)** | `12` European cybersecurity role profiles mapped to `41` e-CF competences (`A.1–E.9`, levels `1–5`; XLSX/JSON Dec 2024); skills-level revision planned late 2026 | Complete machine-readable mapping of all **`115` CHU units** in `ecsf-nice-cs2023-eucc.json`, wired to Git-CI for automated ingestion of the late-2026 ECSF update. | [Frameworks Crosswalk](frameworks-crosswalk.md) · [`ecsf-nice-cs2023-eucc.json`](ecsf-nice-cs2023-eucc.json) |
| **NIST NICE Framework `v2.2.0`** | Machine-readable US workforce standard (`NIST SP 800-181r1`, components `v2.2.0`, 2025): `5` Work Role Categories (`DD`, `IO`, `PD`, `OG`, `IN`) incl. `OG-WRL-017` C-SCRM & `DD-WRL-009` OT | Mapped beneath the 12 European ECSF profiles across all `115` units for seamless EU–US employer and academic transfer recognition. | [Frameworks Crosswalk](frameworks-crosswalk.md) |
| **ACM/IEEE CS2023** (& CSEC2017+) | `17` Knowledge Areas; Security KA (`SEC`) spans `43` core hours (Gamma; May 2023 draft `33 + 28` shared hours). *(Post-CS2023 CSEC2017+ extensions unverified in 2026 sources.)* | Vastly exceeded by `46 ECTS` dedicated `SEC` (`1,288` hours) plus integrated `PRG`/`SYS`/`AIS`/`GLP` security hours. | [Frameworks Crosswalk](frameworks-crosswalk.md) |
| **EUCC** (*Common Criteria*) | Commission Implementing Regulation `(EU) 2024/482` (adopted **31 Jan 2024**, applicable **27 Feb 2025**) under EU Cybersecurity Act (`Basic`, `Substantial`, `High`; EUCC certificates at `Substantial` `AVA_VAN.1–2` and `High` `AVA_VAN.3–5`) | Evaluation methodology embedded directly in `SEC-322`, `GLP-321`, `CHU-502`, Track C/D/F, and mapped across all `115` units. | [Frameworks Crosswalk](frameworks-crosswalk.md) |
| **NSA/DHS NCAE-C** | US federal designations (`CD`, `R`, `CO`, e.g., CMU INI) | **Design reference only** for US academic exchanges; formal NCAE-C designation is restricted exclusively to US institutions. | [Frameworks Crosswalk](frameworks-crosswalk.md) |

---

## 2. Accreditation & Quality Assurance Architecture

```mermaid
flowchart TB
    REG["Authoritative 115-Unit Registry<br/>registry/courses.yaml<br/>(240 B.Sc. · 120 M.Sc. · 300 4+1 · +16 EAC)"]
    REG --> NL["Dutch Statutory Accreditation<br/>NVAO verzwaarde TNO via LEO ho<br/>+ RIO + OER + 3-Yr Review (Std 10-11)"]
    REG --> US["Transatlantic Accreditation<br/>ABET CAC (Primary 240 ECTS)<br/>+ Optional ABET EAC (+16 ECTS PHY)"]
    REG --> WF["Machine-Readable Workforce & Standards<br/>ecsf-nice-cs2023-eucc.json (All 115 Units)<br/>ENISA ECSF/e-CF · NIST NICE v2.2.0 · CS2023 · EUCC"]
    NL --> CRED["Dual Verifiable Credentials<br/>1. Statutory ELM / EDC Diploma Supplement<br/>2. Open Badges 3.0 / CLR 2.0 (W3C VCDM 2.0)"]
    US --> CRED
    WF --> CRED
    CI["18% Living Syllabus & Taxonomy-Drift CI<br/>(Protects NVAO-Locked ELOs; Refreshes <=18% Frontier)"] -. "Continuous Audit" .-> REG
```

---

## 3. Accreditation Suite Navigation

1. **[NVAO `LEO ho` `verzwaarde TNO` Dossier Outline (DRAFT)](nvao-leo-ho-dossier.md)** — Draft `15–20` page accreditation dossier structure, First `60 EC` detail, final-level specimens, English language policy, RIO registration, 3-year review plan (Standards 10 & 11), and Joint Degree fallback protocol.
2. **[Draft Teaching & Examination Regulations (`OER` — DRAFT)](oer-draft.md)** — Dutch WHW Article 7.13-structured regulations governing enrollment, `18–20` week calendar, Qualifying Gates `I–IV`, Examination Board, Bimodal AI / EU AI Act guardrails, dual-use ethics, and appeals (*CBE*).
3. **[ABET CAC & Optional EAC Physics Dual-Track Analysis](abet-cac-eac.md)** — Exact `21-ECTS` EAC shortfall proof, `+16 ECTS` `PHY-131/231/331` resolution, CAC/EAC Student Outcomes mapping, and `~18-month` 2031 formal accreditation schedule.
4. **[International Qualification Frameworks Crosswalk](frameworks-crosswalk.md)** — Narrative synthesis, coverage matrices, and automated CI governance across **ENISA ECSF / e-CF**, **NIST NICE `v2.2.0`**, **ACM/IEEE CS2023**, **EUCC**, and **NCAE-C**, backed by the validated machine-readable JSON file [`ecsf-nice-cs2023-eucc.json`](ecsf-nice-cs2023-eucc.json).
