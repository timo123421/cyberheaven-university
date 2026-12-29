---
code: "CHU-6E6"
title: "Dual-Use & Responsible Disclosure Architecture"
program: "msc"
semester: 2
discipline: "MSC-E"
track: "E"
ects: 5
us_ch: 2.5
contact: "2-1-2"
ai_tier: "Tier 0/1"
labs:
  - "Moot Court"
prerequisites:
  - "CHU-504"
  - "CHU-6E1"
  - "CHU-6E2"
corequisites: []
ecsf_profiles:
  - "Cyber Legal, Policy and Compliance Officer"
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
assessment:
  "Export Control, CVD & Statutory Disclosure Exam": 30
  "Moot Court Dual-Use ICP & Multi-Party CVD Lab": 40
  "Moot Court Panel & Individual Oral Defence": 20
  "Weekly Disclosure Jurisprudence & Export Case Briefs": 10
volatile_pct: 17
image: "../../../assets/images/courses/chu-6e6.webp"
last_verified: "2026-12-29"
---

# `CHU-6E6`: Dual-Use & Responsible Disclosure Architecture

![CHU-6E6 Dual-Use and Responsible Disclosure Architecture](../../../assets/images/courses/chu-6e6.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 | Track E (`MSC-E`) | `5` | `2.5` | `2-1-2` | **Tier 0/1** (Hybrid) | Moot Court | `17%` (`<=18%`) |

---

## Overview & 2031 Horizon

Every vulnerability researcher, PSIRT architect, and security laboratory director eventually confronts the hardest non-technical problem in offensive-defensive science: **what happens *after* a critical zero-day vulnerability is discovered?** Publishing prematurely leaves millions of downstream operators exposed; withholding indefinitely preserves systemic risk; sharing unscreened technical artifacts across borders can violate statutory export controls; and reporting without clear legal safe harbor exposes good-faith researchers to criminal prosecution or civil injunctions. Between 2026 and 2031, these dilemmas have shifted from voluntary community norms into binding, overlapping legal regimes across the European Union, the Netherlands, and transatlantic jurisdictions.

Three concrete statutory realities anchor `CHU-6E6` as of December 29, 2026. First, **EU Dual-Use Regulation (EU) 2021/821**—with Annex I completely replaced on **November 20, 2026** by **Commission Delegated Regulation (EU) 2026/2288**—governs both physical items and electronic **Intangible Technology Transfers (ITT)** of controlled cybersecurity and semiconductor technologies, forcing universities and research labs to operate formal Internal Compliance Programmes (ICPs) while navigating public-domain and basic-scientific-research exclusions. Second, the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** activated mandatory 24-hour/72-hour active-exploit reporting under **Article 14** on **September 11, 2026** (via the ENISA Single Reporting Platform and the Dutch MijnNCSC portal) and mandates coordinated vulnerability handling and Open-Source Software Steward duties (**Article 24(3)**) by **December 11, 2027**. Third, at the national level in CHU's Dutch jurisdiction, the empirical evaluation of statutory law-enforcement hacking powers (**WODC Cahier 2022-8**, *De hackbevoegdheid in de praktijk*, evaluating Art. 126nba/126uba/126zpa Sv) exposes acute governance tensions between investigative zero-day retention, Vulnerabilities Equities Processes (VEP), and public defensive disclosure.

`CHU-6E6` serves as the capstone governance and architectural synthesis of Track E. Students design end-to-end **Coordinated Vulnerability Disclosure (CVD)** architectures rooted in **Linux Foundation CVD** guidelines (modeled directly on DARPA AIxCC's disclosure mandate), **ISO/IEC 29147** (external disclosure), **ISO/IEC 30111** (internal handling), and the **CMU SEI *CERT Guide to Coordinated Vulnerability Disclosure***; engineer an auditable **EU 2021/821 Internal Compliance Programme (ICP)** for a university or enterprise security lab; evaluate VEP and lawful-hacking oversight frameworks; and litigate live multi-party embargo disputes, export-licensing borderline cases, and CRA Art. 14 reporting conflicts inside the **Hague-Style Moot Court**.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6E6` (`>= 83%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (EU Dual-Use Export Control & ITT Compliance Engineering):** Classify cybersecurity research outputs, cryptographic hardware/software, and cross-border electronic transfers under **EU Dual-Use Regulation (EU) 2021/821** (and its updated Annex I control list), distinguishing controlled Intangible Technology Transfers (ITT) from public-domain and basic scientific research exclusions, and identifying where dedicated export-counsel review is mandatory.
2. **ILO-2 (Coordinated Vulnerability Disclosure Architecture — ISO/IEC & Linux Foundation):** Architect complete external and internal CVD pipelines compliant with **ISO/IEC 29147**, **ISO/IEC 30111**, **Linux Foundation CVD** best practices, and **CMU SEI CERT CVD** lifecycle models—covering intake safe harbor, cryptographic reporting (`security.txt` / PGP), multi-party embargo choreography, CVE Numbering Authority (CNA) coordination, and synchronized patch release.
3. **ILO-3 (Statutory Vulnerability Reporting & OSS Stewardship Integration):** Integrate CVD workflows seamlessly with **EU CRA Art. 14** (24h early warning, 72h notification, 14d/1-month final report via ENISA SRP / MijnNCSC), **EU CRA Art. 24(3)** OSS-steward obligations, and **EU NIS2 Art. 12** European Vulnerability Database (EUVD) / national CSIRT coordinator roles without breaking confidential patch embargoes.
4. **ILO-4 (Lawful Hacking, VEP & Jurisdictional Safe-Harbor Analysis):** Critically evaluate national lawful-hacking authorities and Vulnerabilities Equities Processes—anchored in the Dutch **WODC Cahier 2022-8** evaluation of *Wet computercriminaliteit III* (Art. 126nba/126uba/126zpa Sv) and Dutch NCSC/OM CVD prosecutorial guidelines—alongside comparative EU/US computer-misuse safe-harbor rules.
5. **ILO-5 (Empirical Root-Cause Reporting & Triage Governance):** Author legally defensible, non-weaponized vulnerability advisories and PSIRT remediation workflows (synthesizing empirical disclosure patterns from *Real-World Bug Hunting* and *Bug Bounty Bootcamp* alongside `CHU-6E1`/`CHU-6E2` PoV standards) that minimize maintainer friction and eliminate extortion or gray-market ambiguity.
6. **ILO-6 (Institutional Ethics Veto & Moot Court Advocacy):** Design and operate an institutional **Ethics & Dual-Use Export Compliance Committee** (mirroring CHU's binding veto governance and Adversarial Covenant) and defend high-stakes disclosure, embargo-extension, and export-classification decisions under live cross-examination in the **Moot Court**.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-4` | Export Control & CVD Exam + Weekly Case Briefs | Cyber Legal, Policy and Compliance Officer, Cybersecurity Researcher |
| `ILO-2`, `ILO-3` | Moot Court Lab (`Build`, `Prove`, `Defend`) | Cybersecurity Architect, Cyber Legal, Policy and Compliance Officer |
| `ILO-5`, `ILO-6` | Moot Court Lab (`Break`, `Litigate`) + Panel Oral Defence | Cybersecurity Researcher, Cyber Legal, Policy and Compliance Officer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Supplies foundational research ethics, dual-use risk awareness, and governance principles expanded in `CHU-6E6` into enforceable institutional architecture.
- **`CHU-6E1` (Kernel, Browser & Baseband Vulnerability Research, Semester 1):** Supplies deep technical fluency in multi-domain vulnerability root causes needed to evaluate embargo feasibility and upstream/downstream patch complexity accurately.
- **`CHU-6E2` (Zero-Day Triage & Automated PoV Validation, Semester 1):** Supplies SARIF 2.1.0, SSVC prioritization, OpenVEX, and minimal PoV validation harnesses that serve as the technical payload inside `CHU-6E6`'s CVD and CRA pipelines.

### Math-to-Metal Traceability Chain

`CHU-6E6` turns legal statutes and ethical principles into concrete, verifiable state machines and decision trees:

1. **Multi-Party Coordination State Machines (`CVD`):** Multi-vendor vulnerabilities (such as a flaw in an embedded library shared by 40 router and cloud vendors) fail when embargoes leak or diverge. Modeling CVD as a finite-state protocol (CERT/CC VINCE-style states: *Received -> Validated -> Coordinated -> Embargoed -> Disclosed -> Deployed*) with cryptographic message sealing, deterministic embargo timers (`45`/`90` days with explicit active-exploitation short-circuit rules), and role-scoped visibility prevents chaotic disclosure.
2. **Decision-Theoretic VEP Scoring & Statutory Lawful-Hacking Safeguards:** Analyzing government retention vs. defensive disclosure through the empirical findings of **WODC Cahier 2022-8** (van Uden & van den Eeden, 2022 — documenting Dutch *Digit-Politie*/*Digit-OM* operations, cascading ex-ante sign-offs across CTC, the Board of Procurators General, and the Examining Magistrate [*Rechter-commissaris*], **`Keuringsdienst`** technical-tool certification vs. trial secrecy, *Inspectie Justitie en Veiligheid* audits, the *known / known-unknown / unknown-unknown* vulnerability disclosure dilemma, and unregulated inbound foreign interventions) exposes how asymmetric utility functions—short-term investigative gain vs. long-term systemic exposure across millions of civilian systems—must be bounded by independent statutory oversight and mandatory expiration horizons.
3. **Export Classification Decision Trees (`EU 2021/821`):** Mapping a research artifact's technical attributes (is it weaponized command-and-control / evasion code or a minimal sanitizer crash trigger? Is it already in the public domain or pure basic scientific research? Does it cross EU customs borders electronically via an international visiting researcher?) produces auditable **Internal Compliance Programme (ICP)** clearance logs rather than ad-hoc guesswork.
4. **Track E-to-Track F Bridge:** `CHU-6E6` serves as Track E's structural handoff to Track F (`CHU-6F1` Comparative Cyber Law, `CHU-6F5` Director Liability) and to `CHU-701`/`CHU-702` thesis clearance.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6E6` weaves export-control law, CVD engineering, Dutch/EU regulatory mechanics, and Moot Court simulations across 16 weeks:

| Week | Module Topic & Legal-Architectural Doctrine | Moot Court Studio & Governance Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Foundations of Dual-Use Ethics & Vulnerability Economics: White, Gray & Zero-Day Markets vs. CHU Adversarial Covenant | Convene mock Ethics & Dual-Use Committee; review historical disclosure failures (Heartbleed, Log4Shell, `xz-utils` coordination) | Case Brief 1 (Disclosure Failure Post-Mortem) |
| 2 | **EU Dual-Use Regulation (EU) 2021/821** Architecture: Export Authorizations, Catch-All Clauses & **Nov 20, 2026 Annex I** (`(EU) 2026/2288`) | Classify 12 synthetic HeavenForge lab artifacts (FPGAs, firmware dumpers, PoV scripts, PQC libraries) against updated Annex I categories | Case Brief 2 (Annex I Classification Matrix) |
| 3 | Intangible Technology Transfers (ITT), Basic Scientific Research Exclusions, Public Domain & Wassenaar Intrusion-Software Nuances | Draft an ITT pre-screening workflow for non-EU visiting researchers and cloud-hosted collaboration repositories (flagging external counsel triggers) | Lab Milestone 1 (EU 2021/821 ICP Charter) |
| 4 | **ISO/IEC 29147** (Vulnerability Disclosure) & **ISO/IEC 30111** (Vulnerability Handling): External Intake & Internal PSIRT Pipelines | Design a compliant Vulnerability Disclosure Policy (VDP), RFC 9116 `security.txt`, encrypted intake channel, and internal SLA routing table | Lab Milestone 2 (ISO 29147/30111 Blueprint) |
| 5 | **Linux Foundation CVD** & **CMU SEI CERT Guide to CVD:** Multi-Party Coordination, Embargo Timers & CVE/CNA Workflows | Model a 12-vendor downstream embargo timeline for a synthetic open-source TLS/parser flaw; specify escalation rules for unresponsive vendors | Case Brief 3 (Multi-Party Embargo Protocol) |
| 6 | Empirical Bug-Report & Remediation Engineering: Root-Cause Precision, Non-Weaponized PoVs & Maintainer Empathy (*Bug Bounty Bootcamp* / *Real-World Bug Hunting*) | Transform raw `CHU-6E1`/`CHU-6E2` crash artifacts into clean, minimal, reproducible CVD reports paired with verified patches and OpenVEX | Case Brief 4 (Gold-Standard CVD Advisory) |
| 7 | **EU Cyber Resilience Act (2024/2847) Art. 14 & Art. 24(3):** 24h/72h/14d ENISA SRP / MijnNCSC Clocks vs. Embargo Confidentiality | Reconcile statutory 24-hour active-exploitation reporting with ongoing multi-party patch embargoes; map OSS Steward duties (Dec 11, 2027) | Lab Milestone 3 (CRA-Synchronized CVD Engine) |
| 8 | **EU NIS2 Art. 12** National CSIRT Coordinators, European Vulnerability Database (EUVD) & Cross-Border Coordination | Design a coordination workflow involving the Dutch NCSC (as designated NIS2 CVD coordinator) when an upstream vendor refuses to patch | Mid-Term Tier 0 Export & CVD Law Quiz (Formative) |
| 9 | Dutch Lawful-Hacking Powers & VEP Oversight: **WODC Cahier 2022-8** (*Art. 126nba/126uba/126zpa Sv*) & Police Inspection Tensions | Analyze empirical operational and oversight bottlenecks from WODC Cahier 2022-8; debate judicial vs. technical VEP governance criteria | Case Brief 5 (WODC 2022-8 & VEP Critique) |
| 10 | Criminal Safe Harbor & Good-Faith Research Protection: Dutch OM CVD Guidelines, EU Budapest Convention & Comparative US CFAA Policy | Draft safe-harbor legal-scope agreements separating authorized security research from criminal unauthorized access across NL, EU, and US law | Case Brief 6 (Safe-Harbor Comparative Memo) |
| 11 | Autonomous CRS & AI-Generated Disclosure Governance: DARPA AIxCC LF-CVD Mandate, Human Accountability & Anti-Spam Intake Gates | Draft governance policy requiring human verification, signed Git provenance, and PoV validation before submitting any AI-assisted vulnerability report | Case Brief 7 (Autonomous CRS Disclosure Policy) |
| 12 | Institutional Ethics & Export Veto Governance: Structuring Independent Review Boards & Conflict-of-Interest Firewalls | Author operational bylaws and binding-veto escalation procedures for a university **Ethics & Dual-Use Export Compliance Committee** | Lab Milestone 4 (Ethics Committee Operating Rules) |
| 13 | Full-System Governance Integration: Linking ICP Screening, ISO 29147/30111, CRA Art. 14 & VEP Escalation into One Auditable Architecture | Freeze complete Dual-Use ICP + Multi-Party CVD Architecture Dossier ahead of live Moot Court stress-testing | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break`:** Live Moot Court Adversarial Disclosure & Export Crisis Simulation | Opposing Moot Court teams inject 3 cascading shocks: embargo leak, unresponsive critical-infrastructure vendor, and non-EU visiting-fellow ITT transfer | Crisis Decision Log & Escalation Audit |
| 15 | **Five-Phase Signature Lab — `Defend`:** Architectural Remediation, Safe-Harbor Hardening & Export Re-Classification | Patch protocol gaps in ICP screening, embargo leak containment, and CRA/CSIRT notification triggers; pass committee compliance re-audit | Hardened ICP & CVD Architecture v2 |
| 16 | **Five-Phase Signature Lab — `Litigate`:** Hague-Style Moot Court Tribunal & Final Policy Defence | Argue live before a panel of faculty lawyers, CISO fellows, and PSIRT leads on disclosure legality, CRA Art. 14 timing, and export clearance | Final Governance Dossier + Moot Court Defence |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Tier 0 Written Export/CVD Exam and 25-minute individual oral defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6E6` is the **Moot Court Dual-Use ICP & Multi-Party CVD Governance Crucible**, hosted inside the **Hague-Style Moot Court & Crisis War Room**.

### Build

Each team designs and implements a complete, auditable **Dual-Use & Responsible Disclosure Governance Suite** for a hypothetical European security-research institute operating an open-source CRS pipeline (`CHU-6E2`) and a vulnerability-research lab (`CHU-6E1`/`CHU-6E3`):

1. **EU 2021/821 Internal Compliance Programme (ICP) & Screening Engine:** Machine-readable decision-tree checklist and audit ledger implementing pre-publication and pre-transfer export screening against **EU Dual-Use Regulation (EU) 2021/821** (incorporating the **November 20, 2026** Annex I update under Delegated Regulation `(EU) 2026/2288`), ITT visitor-access controls, public-domain / basic-research verification records, and mandatory external export-counsel escalation flags (including for ambiguous Wassenaar "intrusion software" boundaries).
2. **ISO/IEC 29147 + 30111 & Linux Foundation CVD Workflow Engine:** Complete Vulnerability Disclosure Policy (`security.txt`, cryptographic reporting keys, good-faith safe-harbor covenant), structured multi-party coordination state machine (embargo clock rules, CNA assignment, downstream distro staging), and automated **CRA Art. 14** / **MijnNCSC** escalation triggers.
3. **Ethics & Export Veto Committee Charter:** Operational charter defining membership firewalls, binding veto thresholds, conflict-of-interest recusal, and human-accountability attestation for AI-assisted CRS discoveries.

Below is an illustrative **defensive CVD & Export Pre-Screening state-machine policy (YAML/JSON schema snippet)** implemented in the lab:

```yaml
# DEFENSIVE GOVERNANCE POLICY — Multi-Party CVD & EU 2021/821 Pre-Screening Gate (Illustrative)
disclosure_gate:
  finding_id: "CHU-SYN-2026-0042"
  artifact_classification:
    contains_weaponized_payload: false       # MUST be false (Hard CHU Covenant invariant)
    minimal_sanitizer_pov_only: true
    eu_2021_821_annex_i_screened: true
    annex_i_baseline_date: "2026-11-20"      # Delegated Reg. (EU) 2026/2288
    cross_border_non_eu_itt: false
    external_export_counsel_required: false  # Auto-true if non-public tooling touches controlled Annex I scope
  cvd_coordination:
    standard: "Linux Foundation CVD + ISO/IEC 29147 & 30111"
    default_embargo_days: 90
    active_exploitation_detected: true
    cra_art14_24h_early_warning_triggered: true
    designated_csirt_coordinator: "NL-NCSC (MijnNCSC / ENISA SRP)"
  human_accountability:
    crs_assisted_discovery: true
    human_verifier_signed_off: true
    ethics_committee_clearance: "APPROVED_FOR_COORDINATED_DISCLOSURE"
```

### Prove

Before entering the Week 14 live crisis simulation, teams formally validate their governance architecture against four deterministic compliance invariants:

- **Zero-Unscreened-Transfer Invariant:** Prove via test cases across 15 synthetic research scenarios (ranging from pure basic math papers to non-public hardware fault-injection firmware tools shared with non-EU partners) that the ICP decision tree correctly separates exempt basic research/public-domain publication from mandatory export-counsel / licensing escalation.
- **Embargo-Clock & CRA Art. 14 Consistency:** Verify that every active-exploitation state transition automatically fires the 24-hour early-warning and 72-hour notification paths while preserving downstream embargo confidentiality (`TLP:AMBER+STRICT`) until patches are ready.
- **Safe-Harbor Symmetry:** Cross-check the drafted VDP safe-harbor clauses against Dutch criminal-law CVD guidelines (OM/NCSC) and ISO/IEC 29147 requirements, proving zero contradictory NDA gag clauses or retaliatory litigation loopholes.

### Break

In Week 14, opposing student teams and Moot Court faculty fellows inject **three simultaneous high-pressure governance shocks** into the team's live workflow:

1. **Unresponsive Vendor & Active-Exploitation Collision:** A synthetic open-source library flaw discovered by the lab's autonomous CRS is suddenly observed under active exploitation at Day 18 of a 90-day embargo, while one major commercial downstream vendor demands a 180-day silent delay to avoid regulatory embarrassment.
2. **Mid-Embargo Leak & Gray-Market Solicitation:** A third-party broker offers a substantial bounty for exclusive early access to the unpatched PoV, while partial crash details leak onto an unmoderated public forum.
3. **Borderline Cross-Border ITT Request:** A visiting researcher from outside the EU requests remote SSH access to a non-public Tartarus firmware-analysis toolset and unreleased vulnerability notes before the embargo lifts.

Teams must execute live decisions under timed War Room clocks, exposing every hidden ambiguity in their Week 13 ICP charter and CVD state machine.

### Defend

In Week 15, teams revise and harden their governance architecture to close every failure revealed during the Week 14 simulation:

- **Explicit Short-Circuit & Coordinator Escalation Rules:** Codify deterministic embargo-acceleration criteria for confirmed active exploitation (e.g., 7-day emergency coordination window with mandatory **NL NCSC / ENISA SRP** involvement under CRA Art. 14 and NIS2 Art. 12), rejecting indefinite vendor stalling.
- **Zero-Broker Covenant & Leak Response Playbook:** Hardcode absolute prohibition against non-vendor exclusive exploit brokerage, paired with an immediate defensive mitigation/detection advisory playbook when third-party leaks occur mid-embargo.
- **Strict ITT Air-Gap & Role Segregation:** Restrict non-public pre-disclosure vulnerability artifacts to cleared project personnel under verified EU 2021/821 ICP controls, documenting explicit external export-counsel escalation gates before any non-EU electronic access is granted.

### Litigate

In Week 16, teams step into the **Hague-Style Moot Court** before an interdisciplinary panel (legal counsel, CISO fellow, and open-source PSIRT maintainer) to litigate two formal motions:

1. **Export Compliance Audit Hearing:** Defend the lab's EU 2021/821 classification log and ITT containment record against a simulated Dutch Customs / Central Import and Export Office (*CDIU*) audit inquiry.
2. **Disputed Disclosure Injunction Hearing:** Defend the lab's decision to publish defensive detection indicators and a vendor-neutral patch advisory after an unresponsive vendor ignored a 90-day Linux Foundation CVD window and attempted to obtain a civil injunction silencing the researchers.

---

## Assessment & Rubric

`CHU-6E6` enforces **Tier 0** air-gapped legal/statutory mastery paired with **Tier 1** audited drafting and schema automation in the Moot Court studio. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Export Control, CVD & Statutory Disclosure Exam** | `30%` | 3-hour closed-book written exam (Tier 0 hall) covering EU 2021/821, Nov 2026 Annex I, ISO 29147/30111, LF CVD, CRA Art. 14/24(3), and WODC 2022-8 | `>= 65%` |
| **Moot Court Dual-Use ICP & Multi-Party CVD Lab** | `40%` | Five-Phase governance suite: ICP Engine + ISO/LF CVD State Machine + Proofs + 3-Shock Break Crisis + Hardened v2 + Legal Motions (Tier 1 logged) | `>= 70%` |
| **Moot Court Panel & Individual Oral Defence** | `20%` | 25-minute live Tier 0 oral advocacy and cross-examination before legal/technical examiners | `>= 65%` |
| **Weekly Disclosure Jurisprudence & Export Case Briefs** | `10%` | 7 structured statutory, VEP, and empirical disclosure case briefs | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **EU 2021/821 & ITT Precision** | Accurately applies Nov 20 2026 Annex I updates, ITT boundaries, basic-research exclusions, and flags external counsel triggers cleanly | Sound EU 2021/821 classification and ICP controls with minor edge-case gaps | Confuses physical export with electronic ITT or overstates academic exemptions | Unscreened cross-border transfer or ignores statutory export-control duties |
| **CVD & CRA Architectural Rigor** | Airtight ISO 29147/30111 + LF CVD state machine cleanly synchronized with CRA Art. 14/24(3) & NIS2 Art. 12 coordinators | Functional CVD workflow and valid CRA escalation rules; minor embargo edge cases | Treats CVD as informal email exchange or confuses Art. 14 with Art. 24(3) | Breaks embargo confidentiality unnecessarily or facilitates stalling/extortion |
| **VEP & Safe-Harbor Legal Analysis** | Deep synthesis of WODC Cahier 2022-8, Dutch Sv 126nba oversight, OM safe harbor, and comparative EU/US legal risk | Accurate summary of Dutch/EU safe harbor and VEP tensions | Generic ethics discussion detached from concrete statutory provisions | Misstates legal safe harbor or encourages unauthorized third-party testing |
| **Moot Court Advocacy & Viva** | Persuasive, legally grounded oral defense citing exact articles, standards, and ethical limits calmly under cross-examination | Clear oral defense with accurate answers on ICP and CVD architecture | Hesitates when challenged on vendor injunction or ITT edge cases | Cannot justify own compliance architecture or submits unverified AI legal citations |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Moot Court Panel & Individual Oral Defence**, examiners test legal-technical mastery using perturbations of these 10 questions:

1. **Intangible Technology Transfers (ITT) in Academic Security Labs:** *Why can giving a non-EU visiting researcher remote SSH access to a university's unreleased vulnerability-analysis repository inside the Netherlands legally constitute an "export" under **Regulation (EU) 2021/821**, and when do the "basic scientific research" and "in the public domain" exclusions NOT apply?*
   - *Expected Mastery:* Explains electronic transmission/making available outside the EU customs territory as ITT; clarifies that pre-disclosure non-public tooling or applied/weaponized intrusion capability fails both public-domain and basic-research exclusions, triggering ICP / export-counsel review.
2. **November 20, 2026 Annex I Update & Wassenaar Caveat:** *How does **Commission Delegated Regulation (EU) 2026/2288** (effective November 20, 2026) affect Annex I of Regulation `(EU) 2021/821`, and why does CyberHeaven University explicitly require separate external export-legal counsel regarding Wassenaar "intrusion software" exemptions post-December 2025?*
   - *Expected Mastery:* Identifies the annual Annex I update tightening semiconductor, HPC, and dual-use listings on Nov 20, 2026; accurately reflects CHU's constitutional caveat that exact post-29th-Plenary Wassenaar "intrusion software" exemption interpretations require qualified export counsel rather than informal researcher assumptions.
3. **ISO/IEC 29147 vs. ISO/IEC 30111 Separation of Concerns:** *What distinct organizational interfaces do **ISO/IEC 29147** and **ISO/IEC 30111** govern, and why does a mature PSIRT fail if it implements only 29147 without 30111?*
   - *Expected Mastery:* Distinguishes 29147 (external finder interface: VDP, intake channels, advisories) from 30111 (internal handling: triage, root-cause validation, patch engineering, remediation tracking); explains that an intake inbox without disciplined internal handling creates silent black holes and broken embargoes.
4. **Linux Foundation CVD & DARPA AIxCC Precedent:** *Why did DARPA AIxCC mandate that autonomous Cyber Reasoning Systems handle all discovered real-world open-source zero-days under **Linux Foundation CVD** guidelines, and what specific operational risks arise when AI systems file vulnerabilities directly against volunteer maintainers?*
   - *Expected Mastery:* Explains prioritizing verified remediation over raw discovery and enforcing structured maintainer coordination; identifies AI slop flooding, unvalidated claims, and the need for human verification plus PoV/patch bundling (`CHU-6E2`).
5. **Reconciling CRA Art. 14 (24h/72h) with Multi-Party Embargoes:** *Under **EU CRA Art. 14** (active September 11, 2026), a manufacturer discovers an actively exploited vulnerability in an upstream open-source library shared by 30 competitors. How do you satisfy the mandatory 24-hour early warning via ENISA SRP / MijnNCSC without prematurely leaking unpatched details publicly?*
   - *Expected Mastery:* Explains confidential CSIRT-to-ENISA early-warning channels (non-public statutory filing), delaying public user notification until mitigation/coordinated release where permitted, and engaging the designated NIS2 Art. 12 national CSIRT coordinator.
6. **CRA Art. 24(3) Open-Source Software Stewards (`December 11, 2027`):** *How does the Cyber Resilience Act differentiate an individual unpaid open-source hobbyist, an Open-Source Software Steward (e.g., a foundation supporting commercialized OSS), and a commercial product manufacturer?*
   - *Expected Mastery:* Explains exclusion of non-commercial hobbyist OSS development; details Art. 24(3) lighter-touch cybersecurity policy, CVD facilitation, and active-exploit reporting duties for OSS stewards vs. full CE conformity and fines for commercial manufacturers.
7. **WODC Cahier 2022-8 & Dutch Lawful-Hacking Oversight:** *Based on the Dutch Ministry of Justice's **WODC Cahier 2022-8** evaluation of *Wet computercriminaliteit III* (Art. 126nba/126uba/126zpa Sv), what structural governance tensions emerged between the police digital-investigation unit (DIGIT) and technical inspection bodies regarding tool approval and zero-day disclosure?*
   - *Expected Mastery:* Recalls empirical findings that hacking powers were used primarily against serious organized crime (encrypted comms), creating procedural friction around technical-tool vetting, duration limits, and balancing investigative secrecy against mandatory vulnerability disclosure to protect civilian infrastructure.
8. **Vulnerabilities Equities Process (VEP) Trade-Offs:** *Construct an analytical argument for why an open-source cryptographic library vulnerability used across European healthcare and banking systems should fail a VEP retention test and be disclosed immediately for patching.*
   - *Expected Mastery:* Weighs systemic exposure breadth, rediscovery probability (especially under post-AIxCC automated CRS discovery!), collateral civilian harm, and inability to contain third-party exploitation against narrow temporary investigative value.
9. **Handling an Unresponsive Vendor Without Reckless Full Disclosure:** *It is Day 85 of a 90-day Linux Foundation CVD embargo for a high-severity flaw in a widely deployed enterprise parser. The vendor has ignored four reminders and shipped no patch. Walk through your exact escalation sequence between Day 85 and Day 95.*
   - *Expected Mastery:* Escalates via designated national CSIRT coordinator (e.g., NL NCSC / CERT/CC), confirms whether an additional short grace period is warranted *if* active engineering is evidenced, and if completely abandoned, publishes defensive mitigation/detection guidance and vendor-neutral patching advice rather than weaponized exploit code.
10. **Good-Faith Safe Harbor & Prohibition of Extortion:** *A researcher discovers a serious flaw in a commercial SaaS platform without prior authorization and emails the CEO demanding €50,000 before sharing technical details. Why does this forfeit Dutch/EU CVD safe harbor and expose the finder to criminal liability, and how should authorized scope be established instead?*
    - *Expected Mastery:* Distinguishes good-faith proportional reporting (minimal proof, no data exfiltration, no financial demand, following published VDP/`security.txt`) from extortion and unauthorized intrusion; underscores the CHU Adversarial Covenant's zero-tolerance boundary.

---

## AI Policy

`CHU-6E6` operates under a **Tier 0/1 Hybrid AI Policy**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly enforced for the Export Control, CVD & Statutory Disclosure Written Exam, the Week 8 Mid-Term Law Quiz, and the 25-minute Moot Court Panel & Individual Oral Defence inside RF-shielded halls. Legal-technical leaders must never rely on unverified AI recitals of statutory clauses during live hearings or regulatory filings.
- **Tier 1 (Audited Force-Multiplier Orchestration):** Permitted during Moot Court Lab preparation and Weekly Case Briefs for organizing regulatory crosswalk tables, drafting YAML/JSON policy schemas, and testing ICP decision trees—strictly subject to signed Git provenance, prompt audit logs, and **100% primary-source legal verification** (any hallucinated statute number, case citation, or Annex I code triggers immediate rubric penalty!).
- **EU AI Act Safeguards:** Obeys **EU AI Act Art. 5** (zero emotion recognition), **Art. 50** upfront AI disclosure for formative practice tools, human-only adjudication, and **December 2, 2027 Annex III** conformity boundaries.

---

## Safety & Dual-Use Scope

`CHU-6E6` is the flagship governance and ethical-restraint anchor of M.Sc. Track E:

- **Zero Live Unauthorized Testing:** All CVD intake, embargo crisis simulations, and export-classification exercises use synthetic scenarios, anonymized historical public disclosures, and mock Moot Court dockets. Students never probe third-party systems or file unapproved real-world vulnerability reports as class assignments.
- **Statutory Compliance Primacy:** Every lab workflow embeds the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (with **November 20, 2026** Annex I replacement), **Linux Foundation CVD**, **ISO/IEC 29147 & 30111**, and **EU CRA Art. 14 / 24(3)**.
- **Legal-Advice Disclaimer:** Classroom Moot Court motions, ICP templates, and export classification memos are strictly educational simulations; real institutional export filings and cross-border ITT determinations at CHU are executed exclusively through qualified export-control counsel and the **Ethics & Dual-Use Export Compliance Committee**.

---

## Readings & Resources

### Statutory Instruments & Official Standards
1. **European Union**, *Regulation (EU) 2021/821 Setting Up a Union Regime for the Control of Exports, Brokering, Technical Assistance, Transit and Transfer of Dual-Use Items* & **Commission Delegated Regulation (EU) 2026/2288** (Annex I replacement entering into force November 20, 2026) — [https://eur-lex.europa.eu/eli/reg/2021/821/oj](https://eur-lex.europa.eu/eli/reg/2021/821/oj).
2. **European Union**, *Cyber Resilience Act — Regulation (EU) 2024/2847* (Art. 14 active September 11, 2026; Art. 24(3) OSS Stewardship & full CE conformity December 11, 2027) — [https://eur-lex.europa.eu/eli/reg/2024/2847/oj](https://eur-lex.europa.eu/eli/reg/2024/2847/oj).
3. **European Union**, *Directive (EU) 2022/2555 (NIS2 Directive)* — Art. 12 (Coordinated Vulnerability Disclosure & European Vulnerability Database) — [https://eur-lex.europa.eu/eli/dir/2022/2555/oj](https://eur-lex.europa.eu/eli/dir/2022/2555/oj).
4. **ISO/IEC 29147:2018** (*Vulnerability Disclosure*) and **ISO/IEC 30111:2019** (*Vulnerability Handling Processes*) (International Organization for Standardization / IEC).
5. **OpenSSF / Linux Foundation**, *Guide to Coordinated Vulnerability Disclosure for Open Source Software Projects* (Referenced directly in DARPA AIxCC disclosure rules) — [https://github.com/ossf/oss-vulnerability-guide](https://github.com/ossf/oss-vulnerability-guide).
6. **Allen D. Householder, Garret Wassermann, Art Manion, and Christopher King**, *The CERT Guide to Coordinated Vulnerability Disclosure* (CMU Software Engineering Institute, CMU/SEI-2017-SR-022) — [https://insights.sei.cmu.edu/library/the-cert-guide-to-coordinated-vulnerability-disclosure/](https://insights.sei.cmu.edu/library/the-cert-guide-to-coordinated-vulnerability-disclosure/).
7. **E. Foudil and Y. Shafranovich**, *RFC 9116: A File Format to Aid in Security Vulnerability Disclosure (`security.txt`)* (IETF, April 2022) — [https://www.rfc-editor.org/rfc/rfc9116](https://www.rfc-editor.org/rfc/rfc9116).

### National Empirical Evaluations & Practitioner Disclosure Texts
8. **A. van Uden and C. A. J. van den Eeden (with J. J. van Berkel)**, *De hackbevoegdheid in de praktijk: Een empirisch onderzoek naar de uitvoering van de hackbevoegdheid (artikelen 126nba, 126uba, 126zpa Sv)* (WODC Cahier 2022-8, Wetenschappelijk Onderzoek- en Documentatiecentrum, Dutch Ministry of Justice and Security, The Hague, 2022) — Empirical evaluation of Dutch *Wet computercriminaliteit III* lawful-hacking powers, `Digit`/`Keuringsdienst` tool certification, *Rechter-commissaris* warrants, *known-unknown* zero-day disclosure tensions, and cross-border legal gaps.
9. **Vickie Li**, *Bug Bounty Bootcamp: The Guide to Finding and Reporting Web Vulnerabilities* (No Starch Press, 2021) — Structured scoping of authorized audits, reproducible root-cause reporting, and triage-remediation workflows.
10. **Peter Yaworski**, *Real-World Bug Hunting: A Field Guide to Web Hacking* (No Starch Press, 2019) — Empirical analysis of disclosed real-world vulnerability reports, severity evaluation, and maintainer remediation dynamics.
11. **Dutch National Cyber Security Centre (NCSC-NL)**, *Coordinated Vulnerability Disclosure: The Guideline* — [https://english.ncsc.nl/publications/publications/2019/juni/01/coordinated-vulnerability-disclosure-the-guideline](https://english.ncsc.nl/publications/publications/2019/juni/01/coordinated-vulnerability-disclosure-the-guideline).

---

## Living Syllabus Frontier Layer (`17%`, verified `2026-12-29`)

In compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`17%`** of `CHU-6E6` (`volatile_pct: 17`, strictly `<= 18%`) tracks live annual export-control amendments, statutory reporting portals, and CVD jurisprudence verified as of **`2026-12-29`**:

- **EU Dual-Use Annex I & Export-Control Updates (`2026-12-29`):** Incorporates **Commission Delegated Regulation (EU) 2026/2288** (which replaced Annex I of Regulation `(EU) 2021/821` on **November 20, 2026**, tightening advanced semiconductor, HPC, and dual-use technology controls) while maintaining CHU's explicit legal-counsel caveat on Wassenaar "intrusion software" exemptions following the December 2025 29th Plenary.
- **Active CRA Art. 14 & Upcoming Art. 24(3) Enforcement:** Tracks live operational feedback from **EU CRA Art. 14** vulnerability reporting via the ENISA Single Reporting Platform and Dutch MijnNCSC (active September 11, 2026) and prepares students for **December 11, 2027** Open-Source Software Steward duties and full CE conformity.
- **Dutch Cybercrime Act III & Autonomous CRS Disclosure Norms:** Monitors follow-on Dutch Ministry of Justice / WODC five-year evaluations of *Wet computercriminaliteit III* alongside post-AIxCC OpenSSF/Linux Foundation updates governing AI-assisted vulnerability disclosures.

---

## Diagrams

### Dual-Use Export Screening & CRA-Synchronized CVD Architecture

```mermaid
flowchart TB
    FIND["Verified Finding (CHU-6E1 / 6E2)<br/>Minimal Sanitizer PoV + Patch Diff<br/>(Zero Weaponized Payload)"] --> ICP["1. EU 2021/821 ICP Gate<br/>Nov 20 2026 Annex I Screen<br/>ITT & Basic-Research Check"]
    ICP -->|"Non-Public Controlled Scope or Non-EU ITT"| COUNSEL["Escalate to Ethics Veto Committee<br/>& External Export Counsel"]
    ICP -->|"Cleared for Defensive CVD"| T1["2. Active Exploitation Check"]
    T1 -->|"Yes: Active Exploitation"| CRA["CRA Art. 14 Statutory Clock<br/>24h Early Warning -> 72h Notice<br/>ENISA SRP / NL MijnNCSC (Confidential)"]
    T1 -->|"No: Coordinated Embargo"| CVD["ISO/IEC 29147 & 30111 + LF CVD<br/>Encrypted Vendor Intake · 90-Day Clock<br/>CNA Assignment & Patch Staging"]
    CRA --> CSIRT["NIS2 Art. 12 CSIRT Coordinator<br/>(NL NCSC / EUVD)"]
    CVD -->|"Unresponsive Vendor or Leak"| CSIRT
    CVD -->|"Patch Ready"| PUB["Synchronized Public Advisory<br/>Signed Patch + OpenVEX + CVE"]
    CSIRT --> PUB
```

### Five-Phase Moot Court Governance & Disclosure Crucible (`CHU-6E6`)

```mermaid
flowchart LR
    B["1. BUILD<br/>EU 2021/821 ICP Engine<br/>ISO 29147/30111 & LF CVD<br/>Ethics Veto Charter"] --> P["2. PROVE<br/>15-Scenario Export Matrix<br/>CRA-Embargo Parity &<br/>Safe-Harbor Audit"]
    P --> BR["3. BREAK (War Room)<br/>Unresponsive Vendor · Leak<br/>Gray-Market Bid & Non-EU ITT"]
    BR --> D["4. DEFEND<br/>Short-Circuit Rules · CSIRT<br/>Escalation & Strict ITT Air-Gap"]
    D --> L["5. LITIGATE & VIVA<br/>Hague-Style Moot Court Hearings<br/>(CDIU Audit + Injunction Defence)"]
```
