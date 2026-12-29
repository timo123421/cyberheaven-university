---
title: "DRAFT — NVAO verzwaarde TNO & LEO ho Initial Accreditation Dossier Outline"
section: "institution"
status: "DRAFT"
last_verified: "2026-12-29"
---

# DRAFT — NVAO `verzwaarde TNO` & `LEO ho` Initial Accreditation Dossier Outline

> [!CAUTION]
> **STATUS: PRE-SUBMISSION INSTITUTIONAL DRAFT (NOT YET FILED WITH NVAO / `LEO ho`).**
> This document is an illustrative `15–20` page structural outline and statutory readiness dossier prepared ahead of Phase 0 (`Q1 2027`) incorporation under the Dutch Higher Education and Research Act (*Wet op het hoger onderwijs en wetenschappelijk onderzoek*, **WHW**). All figures for Cohort 1 intake, staffing ramp, and budgets remain subject to formal Board of Trustees funding commitment, Dutch legal-counsel review, and digital submission via **`LEO ho`**.

---

## 1. Regulatory Baseline & Dutch Statutory Pathway (Verified `2026-12-29`)

| Statutory Parameter | Verified Dutch / NVAO Requirement | CHU Implementation |
| :--- | :--- | :--- |
| **Governing Assessment Framework** | **NVAO Assessment Framework** effective **1 April 2024**; **NVAO `Uitvoeringsregels 2026`** effective **1 September 2026** | Full alignment with NVAO *Toets Nieuwe Opleiding* (**TNO**) standards and Bologna ESG (2015) |
| **Submission Portal & Format** | Digital submission via **`LEO ho`** (mandatory portal live since **3 December 2024**) | Main narrative strictly bounded to **`15–20` pages** plus structured statutory appendices |
| **Institution Category** | Newly established higher-education legal entity **without** prior Institutional Quality Assurance Assessment (**ITK**) | Subject to **`verzwaarde TNO`** (enhanced initial accreditation evaluating institutional quality-assurance governance alongside program standards) |
| **Mandatory Core Dossier Appendices** | (1) Detailed curriculum specification of the **first `60 EC`**, (2) **Final-level capstone/thesis specifications & rubrics**, (3) **Language policy** (*Taalbeleid*), (4) **Draft Teaching & Examination Regulations (`OER`)** | All four appendices authored directly from version-controlled Curriculum-as-Code (`registry/courses.yaml`) |
| **Post-Approval Registration & Review** | Enrollment in **RIO** (*Registratie Instellingen en Opleidingen*) -> mandatory **3-Year Review (`Standards 10 & 11`: Student Assessment & Achieved Learning Outcomes)** -> 6-year existing-program renewal toward indefinite accreditation | Internal mock visitation scheduled in **2029** ahead of statutory **2030 NVAO 3-Year Review** |
| **Turnaround Reality Check & Contingency** | Consulted NVAO documentation specifies **no fixed statutory turnaround clock for domestic Dutch `verzwaarde TNO`** (3–6 months is cited only for foreign transnational filings) | Immediate **Q1 2027 `LEO ho` filing** + pre-signed **Joint Degree / Fellowship Pilot MOU** with an already-accredited Dutch/EU partner university holding active `RIO` degree-awarding authority |

---

## 2. Draft `15–20` Page `LEO ho` Core Dossier Outline (B.Sc. ASCE `240 EC` & M.Sc. FCAD `120 EC`)

The main `LEO ho` narrative is budgeted precisely to **18 pages** (squarely inside NVAO's `15–20` page envelope) across six structured sections:

### Section A — Institutional Profile, Governance & Financial Viability (`Pages 1–3`, `verzwaarde TNO` Enhanced Scope)
- **Legal Entity & Mission:** Independent non-profit European research and engineering university (Netherlands reference jurisdiction) dedicated to adversarial systems, formal verification, sovereign infrastructure, and European cyber-regulatory engineering.
- **Five-Body Separation of Powers:** Board of Trustees (strict academic-freedom firewall), Academic Senate, Adversarial Advisory Board, Ethics & Dual-Use Export Compliance Committee (**binding veto** under `Reg. (EU) 2021/821`), and voting Student Co-Governance (*Opleidingscommissie*). See [Governance Architecture](../governance.md).
- **Financial & CapEx Sustainability:** Two-tranche launch equipment CapEx (`$10–$12M` Phase 0 + `$8–$10M` Phase 2 = `$20.6M` launch base for `200–400` students; scaling to `$39.1M–$39.3M` at `800–1,200` students), **explicitly separated** from real-estate/MEP (`~$40M–$120M`), backed by scholarship endowment and firewalled sponsored chairs.
- **Dutch Benchmark Alignment:** Structural governance and academic-quality conventions calibrated against established Dutch WHW/NVAO specialized degrees (including TU Delft/4TU and the Netherlands Defence Academy *Master Military Strategic Studies* credit/thesis supervision model).

### Section B — Standard 1: Intended Learning Outcomes (ILOs / ELOs, `Pages 4–6`)
- **Dublin Descriptors & EQF Alignment:** B.Sc. ASCE anchored at **EQF Level 6** (`240 ECTS`, `47` units, `120.0 US CH` at `2:1`); M.Sc. FCAD anchored at **EQF Level 7** (`120 ECTS`, `60.0 US CH` at `2:1`); Integrated Honors `4+1` anchored across `300 distinct ECTS` (`180` excl. B.Sc. + `60` dual Y4 + `60` excl. M.Sc.).
- **International Workforce Portability:** Explicit mapping of all `115` units to **ENISA ECSF** (12 profiles) / **EN 16234-1 e-CF**, **NIST NICE `v2.2.0`**, **ACM/IEEE CS2023**, and **EUCC** (see [`ecsf-nice-cs2023-eucc.json`](ecsf-nice-cs2023-eucc.json)).
- **The 18% Living Syllabus Boundary:** Explicit contractual guarantee to NVAO that stable Intended Learning Outcomes (`>= 82%` core) remain locked throughout the 6-year accreditation cycle while only volatile instantiations (CVEs, MITRE ATLAS/OWASP IDs, tooling) rotate within a `<= 18%` CI-enforced ceiling.

### Section C — Standard 2: Teaching-Learning Environment & First `60 EC` (`Pages 7–11`)
- **WHW Workload & Calendar Proof (`1 EC = 28 h`):** `18–20` week semesters (`16` teaching + `1` recovery + `2–3` exam/defense; `~42` active weeks/year) delivering exact **`40.0 h/wk`** four-year Dutch WO average (`42–44 h/wk` in-term peak; `21–28 h/wk` during 6–8 week Summer Forges `FRG-251`/`FRG-351`).
- **Four-Tier Faculty Staffing Proof (`35 / 30 / 20 / 15`):** Pioneer intake strictly capped at **max `80 B.Sc. + 40 M.Sc.`** (`120` students) supervised by **Founding Dean + `12` anchor professors/PoPs** (`~8.6:1` launch ratio), scaling to `67` examiners at `800` students (`11.94:1`).
- **Eight HeavenForge Laboratories:** Physical air-gapped infrastructure supporting the **Five-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`)** under Ethics & Dual-Use Export Committee oversight.

#### Mandatory Appendix 1 Summary — Detailed First `60 EC` Specification (B.Sc. Year 1)

| Sem | Code | Course Title | Disc. | EC | Effort (`h`) | AI-Tier | Primary Labs | Verification Milestone |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :--- | :--- |
| S1 | `MTH-111` | Discrete Structures, Proof & Symbolic Logic | MTH | 5 | 140 | Tier 0 | Foundry | Air-gapped Lean 4 / proof board |
| S1 | `MTH-112` | Linear Algebra for Crypto, ML & Signals | MTH | 5 | 140 | Tier 0 | Prometheus | Analytic exam + linear cryptanalysis lab |
| S1 | `PRG-111` | Algorithmic Thinking & Memory-Centric Data Structures | PRG | 6 | 168 | Tier 0 | Foundry | Custom allocator + complexity-DoS test |
| S1 | `SYS-111` | From Transistors to Processes: Computer Systems & OS Foundations | SYS | 6 | 168 | Tier 0 | Silicon / Tartarus | Mini-shell + syscall tracer + RTL/ISA exam |
| S1 | `SEC-111` | Adversarial Foundations & Threat Modeling | SEC | 5 | 140 | Tier 0 | Tartarus | Hardened Linux node + attack-tree audit |
| S1 | `GLP-111` | Cyber Law, Ethics, Epistemology & Technical Writing | GLP | 3 | 84 | Tier 0 | Moot Court | Statutory brief + practice oral defense |
| S2 | `MTH-121` | Number Theory, Abstract Algebra & Applied Crypto Math | MTH | 5 | 140 | Tier 0 | Foundry / Tartarus | *Algebraic Broken-Glass Lab* + chalkboard viva |
| S2 | `STA-121` | Probability, Information Entropy & Adversarial Decision Theory | STA | 5 | 140 | Tier 0 | Prometheus | Bayesian/entropy exam + RNG fault audit |
| S2 | `PRG-121` | C, Assembly, Linkers & Compiler Internals | PRG | 6 | 168 | Tier 0 | Foundry | Mini-compiler + sanitizer bypass/patch |
| S2 | `PRG-122` | Memory-Safe Systems Programming in Rust | PRG | 5 | 140 | Tier 0 | Foundry | Safe Rust parser + `unsafe` FFI audit |
| S2 | `NET-121` | Packet-to-Backbone Networking & Modern Protocols | NET | 6 | 168 | Tier 0/1 | Tartarus | Async Rust proxy + live BGP hijack defense |
| S2 | `GLP-122` | Economics of Security, Risk Quantification & Incentives | GLP | 3 | 84 | Tier 0 | Moot Court | Quantitative FAIR/Gordon-Loeb CFO defense |
| End Y1 | `GATE-I` | Qualifying Gate I: Bare-Metal, Algorithms & Proof Crucible | GATE | 0 | — | Tier 0 | Air-Gapped | `>= 70%` across 4h practical + math board + 20-min Rust viva |
| **Sum** | **12 Units + Gate I** | **Complete First-Year Foundation (`Propedeuse`-equivalent bar)** | — | **`60`** | **`1,680`** | — | — | **Verified `100%` Tier 0 foundational mastery** |

### Section D — Standard 3: Student Assessment & Anti-LLM Safeguards (`Pages 12–14`)
- **Four-Layer Integrity Model:** Signed Git provenance + SLSA `v1.2` Build L3/Source L4 logs, RF-shielded `Tier 0` air-gapped examination rooms, structured human vivas (**`62.7 examiner-hours/year`** verified steady-state model across `67` examiners), and uniform Examination Board rubrics.
- **EU AI Act Statutory Compliance:** Zero emotion recognition (`Art. 5`), mandatory AI transparency (`Art. 50`), human-only sanctions, and `2 Dec 2027` Annex III conformity (with 100% human viva operational fallback).
- **Dual Verifiable Credentials:** Formal statutory WHW diploma + **ELM / European Digital Credentials (EDC)** Diploma Supplement alongside **1EdTech Open Badges 3.0 / CLR 2.0** (`W3C VCDM 2.0`).

### Section E — Standard 4 & Final-Level Specimens (`Pages 15–16`)
- **B.Sc. Final-Level Specimen (`FRG-412` 7 EC + `FRG-421` 14 EC = `21 EC` Project Phoenix + `GATE-IV`):** Publicly defensible production security artifact accompanied by formal proofs (`Rocq`/`Lean 4`/`Verus`), SLSA `v1.2` provenance, EU CRA conformity dossier, 10-day independent red-team stress audit, 60-minute public defense, and 20-minute closed `Tier 0` deep interrogation.
- **M.Sc. Final-Level Specimen (`CHU-702`, `30 EC`):** Aligned with ETH/EPFL and Saarland `30-EC` thesis standards—requiring either a top-venue peer-reviewed manuscript + reproducible artifact (*Research Modality*) or a production-merged landmark security system + EUCC/CRA audit (*Principal Engineer Modality*), examined by a three-member board including an independent external international expert.

### Section F — Language Policy (*Taalbeleid*), `RIO` & 3-Year Review Plan (`Pages 17–18`)
- **English-Taught Justification (*Taalbeleid* under Dutch WHW Art. 7.2):** English is the primary lingua franca of international cryptographic standards (`NIST`, `IETF`, `ISO/IEC`), Linux/Rust/LLVM kernel engineering, European Union cybersecurity agencies (`ENISA`, `CERT-EU`), and multinational SOC/CSIRT incident coordination. Conducting instruction in English enables recruitment of frontier global faculty and multinational cohorts while Dutch-jurisdiction statutory modules (`GLP-221`, `GLP-411`, `CHU-6F1`) explicitly incorporate primary Dutch legislation (*Cyberbeveiligingswet* / `Cbw`, *Wet Computercriminaliteit III*, `MijnNCSC` reporting, Dutch *OER* terminology).
- **Mandatory 3-Year NVAO Review Roadmap (`2030`, Standards 10 & 11):**
  - *2028:* Archive all Cohort 1 `GATE-I` exams, rubrics, and examiner inter-rater calibration statistics.
  - *2029:* Graduate first M.Sc. FCAD cohort (`CHU-702` artifacts + external-examiner reports); convene full independent mock visitation panel.
  - *2030:* Submit formal 3-Year Review dossier demonstrating **Standard 10 (Student Assessment validity, reliability & transparency)** and **Standard 11 (Achieved Learning Outcomes verified via completed M.Sc. theses and Year 3 `GATE-III` artifacts)**.

---

## 3. NVAO `verzwaarde TNO` Lifecycle & Joint Degree Fallback

```mermaid
flowchart TD
    Q1["Q1 2027: Legal Entity + LEO ho Filing<br/>(18-pp Dossier + 60 EC + Final Specs +<br/>Language Policy + Draft OER)"] --> PAR["Parallel Q1-Q2 2027 Action:<br/>Sign Joint Degree / Fellowship Pilot MOU<br/>with Accredited Partner University"]
    Q1 --> EVAL["NVAO Panel Site Visit &<br/>verzwaarde TNO Review"]
    EVAL --> DEC{"Independent RIO Granted<br/>by Q3 2027?"}
    DEC -- "Yes" --> IND["Fall 2027: Launch as Independent<br/>RIO-Registered CHU Degree"]
    DEC -- "Pending Beyond Q3 2027" --> JDP["Fall 2027: Activate Joint Degree /<br/>Fellowship Pilot Fallback<br/>(Partner Confers Accredited EC)"]
    JDP -. "Upon RIO Approval" .-> IND
    IND --> M29["2029: First M.Sc. Graduates<br/>+ Internal Mock Visitation"]
    M29 --> R30["2030: Mandatory NVAO 3-Year Review<br/>(Standards 10 & 11)"]
    R30 --> R31["2031+: First B.Sc. Graduates<br/>-> 6-Year Existing-Program Cycle<br/>Toward Indefinite Accreditation"]
```
