---
title: "DRAFT — Teaching and Examination Regulations (Onderwijs- en Examenregeling / OER)"
section: "institution"
status: "DRAFT"
last_verified: "2026-12-29"
---

# DRAFT — Teaching and Examination Regulations (*Onderwijs- en Examenregeling* / `OER`)

> [!CAUTION]
> **STATUS: ILLUSTRATIVE PRE-SENATE STATUTORY DRAFT (NOT YET LEGALLY ENACTED).**
> This draft *Onderwijs- en Examenregeling* (**OER**) is structured in accordance with **Article 7.13 of the Dutch Higher Education and Research Act (*WHW*)** for attachment to CyberHeaven University's Phase 0 `LEO ho` `verzwaarde TNO` submission. Binding legal enactment requires formal adoption by the Founding Academic Senate, statutory consent/advice from Student Co-Governance (*Opleidingscommissie*), and legal review by Dutch higher-education counsel prior to Cohort 1 matriculation.

**Academic Programs Covered:**
- Bachelor of Science (**B.Sc.**) in *Adversarial Systems & Cybersecurity Engineering* (**ASCE**, `240 ECTS`)
- Master of Science (**M.Sc.**) in *Frontier Cybersecurity & Autonomous Defense* (**FCAD**, `120 ECTS`)
- Five-Year **Integrated Honors Fast-Track** (**4+1**, `300 distinct ECTS`)
- Optional **ABET EAC Physics Dual-Track** (`+16 ECTS` outside the `240 ECTS` B.Sc. core)

---

## Chapter 1 — General Provisions & Definitions

### Article 1.1 — Scope & Academic Calendar
1. These regulations govern teaching, workload calibration, examinations, Qualifying Gates, academic integrity, dual-use safety, and credential issuance across all degree programs offered by CyberHeaven University (**CHU**).
2. In compliance with the Dutch WHW and Bologna Process, **`1 ECTS`** equals **`28` hours** of total student study effort (`60 ECTS/year = 1,680 hours/year`).
3. Primary international US Credit Hour equivalency is standardized at **`2:1`** (`120.0 US CH` for B.Sc. ASCE; `60.0 US CH` for M.Sc. FCAD; `150.0 US CH` for 4+1 Integrated Honors).
4. Each academic year comprises **two semesters of `18–20` weeks** (`16` instructional weeks, `1` dedicated buffer/recovery week, and `2–3` examination and oral-defense weeks), yielding `~42` active weeks/year including Summer Forges and maintaining a four-year average student workload of **`40.0 h/wk`** (`42–44 h/wk` in-term peak; `21–28 h/wk` during 6–8 week Summer Forges).

### Article 1.2 — Language of Instruction (*Taalbeleid*)
1. The primary language of instruction, examination, and thesis defense is **English**, justified under WHW Art. 7.2 by the international technical, cryptographic, and European regulatory nature of frontier cybersecurity engineering.
2. Modules covering Dutch statutory compliance (`GLP-221`, `GLP-411`, `CHU-6F1`) incorporate authoritative Dutch statutory texts (*Cyberbeveiligingswet*, *Wetboek van Strafvordering* `Art. 126nba Sv`) alongside English legal translations.

---

## Chapter 2 — Admission, Diagnostic Bridge & Honors Selection

### Article 2.1 — B.Sc. ASCE Admission
1. Admission requires a Dutch VWO diploma (N&T or N&G profile with Mathematics B) or verified international equivalent demonstrating secondary-level fluency in algebra, calculus, and logical reasoning.
2. Cohort 1 intake is strictly capped at **maximum `80` B.Sc. students** to preserve the `<= 12:1` student-to-examiner laboratory and oral-examination invariant.

### Article 2.2 — M.Sc. FCAD Admission & Pre-Term Diagnostic Bridge (`CHU-500`)
1. CHU B.Sc. ASCE graduates are admitted directly without bridge prerequisites. Cohort 1 M.Sc. intake is capped at **maximum `40` students**.
2. External entrants holding an accredited B.Sc. in Computer Science, Electrical Engineering, Applied Mathematics, or Physics MUST complete the non-credit August **Diagnostic Bridge (`CHU-500`, `0 ECTS`, pass/fail)** assessing Rust/C memory models, discrete algebra/probability, networking, and introductory `Rocq`/`Verus`.
3. Candidates failing one or more diagnostic modules complete a mandatory 4-week intensive bootcamp and pass a re-check before enrolling in `CHU-501..504`.

### Article 2.3 — Integrated Honors Fast-Track (`4+1`, `300` Distinct ECTS)
1. B.Sc. students achieving **`>= 85.0%`** cumulative mastery on **Qualifying Gate II** (end of Year 2) with zero unresolved academic-integrity sanctions may elect the 5-year `4+1` honors pathway.
2. The `4+1` curriculum comprises exactly `180 ECTS` exclusive B.Sc. (Years 1–3) + `60 ECTS` dual-qualified graduate-level Year 4 coursework (`CHU-501..504` `20`, Track Core `6x1..6x4` `20`, upgraded Honors Project Phoenix `20`) + `60 ECTS` exclusive Year 5 M.Sc. completion (remaining Track Core `10`, `CHU-701` `20`, `CHU-702` `30`) = **`300 distinct ECTS`**.

### Article 2.4 — Optional ABET EAC Physics Dual-Track (`+16 ECTS`)
1. B.Sc. students seeking North American ABET EAC basic-science equivalence may opt into `PHY-131` (`6 ECTS`, S1), `PHY-231` (`5 ECTS`, S3), and `PHY-331` (`5 ECTS`, S5), bringing total degree credits to **`256 ECTS`** (`128.0 US CH` at `2:1`; `55` dedicated + `5` embedded = `60 ECTS` / `30.0 US CH` math & basic sciences).

---

## Chapter 3 — Program Architecture & the 18% Living Syllabus Rule

### Article 3.1 — Immutable Learning Outcomes vs. Volatile Frontier Layer
1. Every module separates **NVAO-locked stable Intended Learning Outcomes (ILOs)** (`>= 82%`) from its dated **Living Syllabus Frontier Layer** (`<= 18%` per academic year).
2. The Academic Senate freezes each semester's syllabus, grading rubric, and taxonomy list before Week 1; **no grading weight or ILO may be altered mid-semester**.

### Article 3.2 — Five-Phase Pedagogical Mandate
Every core technical course integrates the **Five-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`)** with explicit graded deliverables verified via `scripts/validate.py`.

---

## Chapter 4 — Examinations, Qualifying Gates & Retakes

### Article 4.1 — Grading Scale & Passing Thresholds
1. CHU employs the Dutch `1.0–10.0` numerical grading scale (paired with standardized percentage equivalents on technical rubrics): `>= 5.5` (`>= 55%` course pass; **`>= 70%`** required on every Qualifying Gate component).
2. In `Tier 0/1` hybrid courses, students MUST achieve the minimum passing floor on the air-gapped **`Tier 0`** component independently in order to earn course credit, regardless of `Tier 1` lab scores.

### Article 4.2 — Qualifying Gates `I–IV` Progression & Remediation
1. Advancement between B.Sc. program years requires passing the corresponding cumulative Qualifying Gate (`GATE-I` -> Year 2; `GATE-II` -> Year 3; `GATE-III` -> Year 4; `GATE-IV` -> B.Sc. conferral).
2. **Minimum Standard:** `>= 70%` on every enumerated component of the Gate (`>= 85%` cumulative on `GATE-II` for `4+1` honors selection).
3. **Retake Right:** A candidate failing one or more Gate components is entitled to **one formal retake within six (6) weeks** (scheduled in late August / early September for June Gates).
4. **Remediation Semester:** Failing a Gate twice does not result in arbitrary immediate expulsion without support; the candidate enters a structured one-semester **Remediation & Proof Clinic** prescribed by the Examination Board before a final binding third attempt.
5. **Humane Endurance Mandate (`GATE-III` & `Aegis Commons`):** During the 48-hour `GATE-III` crisis crucible, teams MUST enforce **7-hour protected sleep rotations**. Violating physiological rest safeguards incurs mandatory rubric penalties.

### Article 4.3 — Oral Examination (`Viva Voce`) Equity & Recording
1. Every course viva uses uniform Examination Board question skeletons; Year 1 includes mandatory ungraded practice vivas.
2. High-stakes Gate panels (`GATE-I..IV`) and M.Sc. thesis defenses (`CHU-702`) are conducted by at least **two** (Gates) or **three** (`CHU-702`, incl. `1` external expert) calibrated examiners, with structured rubric sheets archived for a minimum of `7` years for NVAO inspection.

---

## Chapter 5 — Bimodal AI Policy, EU AI Act Safeguards & Integrity

### Article 5.1 — Bimodal AI Doctrine (`Tier 0` vs. `Tier 1`)
1. **`Tier 0` Examinations & Assignments:** Conducted exclusively in supervised, air-gapped physical rooms—RF-shielded against AI wearables and covert wireless relay devices where designated—with zero access to external LLMs or networks.
2. **`Tier 1` Engineering Labs & Capstones:** AI orchestration is permitted and required to be documented via signed Git commit provenance, SLSA `v1.2` Build L3 logs, and a complete prompt/agent audit log specifying human verification and rejected outputs. Undeclared AI generation or fabricated provenance logs constitute severe academic fraud.

### Article 5.2 — Statutory EU AI Act Protections (`Reg. (EU) 2024/1689` + Omnibus `(EU) 2026/1744`)
1. **Absolute Prohibition on Emotion Recognition (`Art. 5`):** CHU strictly forbids any software inferring student emotions, stress, gaze sentiment, or psychological state during teaching or examination.
2. **Mandatory Transparency (`Art. 50`):** Any formative AI pre-screening viva pilot requires explicit prior written notice to students and transparent watermarking of synthetic outputs (`Art. 50(2)`).
3. **Human-Only Final Sanctions:** Automated tools may NEVER assign failing grades or impose disciplinary penalties; every sanction requires independent human review and hearing by the Examination Board.
4. **High-Risk Conformity Gate (`2 December 2027`):** No AI assessment system falling within EU AI Act Annex III may operate summatively past **2 December 2027** without verified conformity documentation; failing that, assessment reverts automatically to **100% human examiners**.

### Article 5.3 — Adversarial Covenant & Dual-Use Violations
1. Breach of the **CHU Adversarial Covenant**—specifically unauthorized scanning or intrusion outside scoped HeavenForge systems, unlawful zero-day brokering, or bypassing `EU 2021/821` Dual-Use pre-screening—constitutes grave misconduct triggering immediate lab suspension, Ethics Committee sanction, and statutory reporting where criminal law is implicated.

---

## Chapter 6 — Examination Board, Appeals & Dual Credential Issuance

### Article 6.1 — Independent Examination Board (*Examencommissie*)
1. Established independently of financial management under WHW Art. 7.12, the Examination Board appoints examiners, validates Gate rubrics, audits viva inter-rater reliability, adjudicates fraud/plagiarism cases, and awards degrees.

### Article 6.2 — Dual Credential Conferral
Upon satisfying all credit, Gate, and Ethical Covenant requirements, the Examination Board confers:
1. The statutory WHW academic degree certificate accompanied by the **European Learning Model (`ELM`) / European Digital Credentials (`EDC`)** Diploma Supplement (carrying EQF Level 6/7, exact ECTS, assessment modalities, and NVAO QA pointers); and
2. The cryptographically verifiable **CHU Shadow Transcript** issued as **1EdTech Open Badges 3.0 / CLR 2.0** assertions on **W3C VCDM 2.0** with `BitstringStatusListEntry` revocation.

### Article 6.3 — Student Legal Protection & Appeals (*College van Beroep voor de Examens* — CBE)
1. Students may lodge a formal administrative appeal against any Examination Board or examiner decision within **six (6) weeks** before CHU's independent **Board of Appeal for Examinations (*CBE*)**, in accordance with WHW Art. 7.60–7.61.
2. Student Co-Governance (*Opleidingscommissie*) holds statutory voting rights over annual *OER* revisions covering workload, evaluation quality, and assessment transparency.

```mermaid
flowchart TD
    STU["Student Assessment Submission<br/>(Tier 0 Air-Gapped / Tier 1 Provenance + Viva)"] --> EX["Appointed Faculty Examiners<br/>(Uniform Rubric · 2-Examiner Gate Panel)"]
    EX --> PASS{"Passes >= 55% Course<br/>or >= 70% Gate?"}
    PASS -- "Yes" --> EB["Independent Examination Board<br/>(Examencommissie Verification)"]
    PASS -- "No (First Sit)" --> RET["Statutory 6-Week Retake<br/>(Late Aug / Sep Window)"]
    RET -- "Pass" --> EB
    RET -- "Fail 2nd Sit" --> REM["Prescribed 1-Semester<br/>Remediation Clinic -> Final Attempt"]
    EX -. "Suspected Fraud / Covenant Breach" .-> EB
    EB -- "Human Hearing & Sanction<br/>(Zero Automated Penalties)" --> CBE["Independent Appeals Board<br/>(CBE — 6-Week Statutory Window)"]
    EB -- "Conferral" --> CRED["Dual Credential Issuance:<br/>1. Statutory WHW + ELM/EDC<br/>2. Open Badges 3.0 / CLR 2.0"]
```
