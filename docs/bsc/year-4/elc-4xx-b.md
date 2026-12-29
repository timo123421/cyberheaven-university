---
code: "ELC-4xx-B"
title: "Technical Concentration Elective Slot II"
program: "bsc"
semester: 8
discipline: "ELC"
ects: 3
us_ch: 1.5
contact: "1-2-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Tartarus"
prerequisites:
  - "GATE-III"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Selected Elective Core Studio & Five-Phase Lab": 45
  "Cross-Domain Synthesis or 4+1 Graduate Bridge Deliverable": 25
  "Individual Elective Oral Defence": 20
  "Weekly Research Seminars & Artifact Critiques": 10
volatile_pct: 16
image: "../../assets/images/courses/elc-4xx-b.webp"
last_verified: "2026-12-29"
---

# `ELC-4xx-B`: Technical Concentration Elective Slot II

![ELC-4xx-B Technical Concentration Elective Slot II](../../assets/images/courses/elc-4xx-b.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| B.Sc. ASCE | Semester 8 (Year 4) | `ELC` | `3` | `1.5` | `1-2-0` | **Tier 0/1** (Elective-Scoped) | Foundry, Tartarus *(+ Track Lab)* | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

**`ELC-4xx-B` (Technical Concentration Elective Slot II, `3 ECTS` / `1.5 US CH` at `2:1`)** completes the `6 ECTS` Year 4 technical concentration block (`ELC-4xx-A` in Semester 7 + `ELC-4xx-B` in Semester 8) during the final semester of the B.Sc. ASCE. While [`ELC-4xx-A`](elc-4xx-a.md) establishes primary specialty depth aligned to Project Phoenix I (`FRG-412`), **`ELC-4xx-B` serves a dual strategic role**:
1. **Standard B.Sc. ASCE Pathway (240 ECTS):** Students select a **second, strictly distinct `3 ECTS` elective** from the canonical 12-course bank (`ELC-401`–`ELC-412`), either deepening their vertical concentration alongside Project Phoenix II (`FRG-421`) hardening or deliberately pairing an orthogonal cross-domain elective (e.g., combining `ELC-403` Formal Verification in S7 with `ELC-411` Usable Privacy or `ELC-404` GPU Security in S8) to widen adversarial resilience before entering the 2031 engineering workforce.
2. **5-Year Integrated Honors Fast-Track (4+1) Bridging Pathway (300 Distinct ECTS):** Top-performing students who earned **`>= 85%` cumulative mastery on Qualifying Gate II** (end of Year 2) use Year 4—explicitly articulated through the `ELC-4xx-A/B` honors bridging rules and the [5-Year Integrated Honors Fast-Track](../../programs/honors-4plus1.md) curriculum—to transition seamlessly into graduate M.Sc. FCAD coursework (`CHU-501`–`CHU-504` Universal Core and `CHU-6x1`–`6x4` Track Core), completing both the **B.Sc. ASCE (`240 ECTS`)** and **M.Sc. FCAD (`120 ECTS`)** in exactly **`300` distinct ECTS (`150.0 US CH` at `2:1`)** rather than `360 ECTS`.

### Canonical 12-Elective Bank (`ELC-401`–`ELC-412`)

Standard B.Sc. students fulfill `ELC-4xx-B` by enrolling in any **one** of the 12 registered `3 ECTS` electives below that was **not** previously taken in `ELC-4xx-A`:

| Code | Canonical Elective Title (Linked Syllabus) | AI Tier | Primary Labs | Formal Prerequisites | Recommended Complementary Pairing |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **`ELC-401`** | [Quantum Networking, QKD & Post-Quantum Embedded Constraints](../electives/elc-401.md) | `Tier 0/1` | Silicon, RF & Orbital | `MTH-221`, `SEC-221`, `NET-211` | Pairs with `ELC-412` (Silicon) or `ELC-408` (Mixnets) |
| **`ELC-402`** | [Kernel & Hypervisor Vulnerability Research & Mitigation](../electives/elc-402.md) | `Tier 0/1` | Tartarus, Foundry | `SYS-211`, `SEC-211`, `PRG-321` | Pairs with `ELC-403` (Verus) or `ELC-410` (Malware) |
| **`ELC-403`** | [Advanced Rust Formal Verification (Verus, Aeneas & Charon)](../electives/elc-403.md) | `Tier 0/1` | Foundry | `PRG-122`, `PRG-221` | Pairs with `ELC-402` (Kernel) or `ELC-405` (DeFi/ZK) |
| **`ELC-404`** | [GPU, TPU & AI-Accelerator Architecture Security](../electives/elc-404.md) | `Tier 1` | Prometheus, Silicon | `SYS-311`, `SYS-321`, `AIS-221` | Pairs with `ELC-412` (Silicon) or `ELC-402` (Hypervisor) |
| **`ELC-405`** | [Smart-Contract, DeFi, MEV & Cryptoeconomic Security](../electives/elc-405.md) | `Tier 1` | Foundry, Tartarus | `SYS-221`, `PRG-221`, `SEC-221` | Pairs with `ELC-403` (Verus) or `ELC-408` (Anonymity) |
| **`ELC-406`** | [Bio-Cybersecurity, Genomic Privacy & Medical Device Engineering](../electives/elc-406.md) | `Tier 0/1` | OT/ICS, Prometheus | `SYS-322`, `SEC-322`, `GLP-221` | Pairs with `ELC-411` (Usable Privacy) or `ELC-407` (CPS) |
| **`ELC-407`** | [Maritime, Aviation & Rail Cyber-Physical Defense](../electives/elc-407.md) | `Tier 0/1` | OT/ICS, RF & Orbital | `NET-211`, `SYS-322` | Pairs with `ELC-409` (Subsea/ISP) or `ELC-401` (RF/QKD) |
| **`ELC-408`** | [Anonymity Networks, Mixnets & Anti-Censorship Systems](../electives/elc-408.md) | `Tier 0/1` | Tartarus, Foundry | `NET-121`, `SEC-221`, `SEC-322` | Pairs with `ELC-411` (UX Privacy) or `ELC-409` (ISP Core) |
| **`ELC-409`** | [Subsea Cables, ISP Core Defense & Anycast DDoS Engineering](../electives/elc-409.md) | `Tier 1` | Tartarus, Aegis Commons | `NET-121`, `SYS-221`, `SEC-311` | Pairs with `ELC-407` (Maritime) or `ELC-408` (Mixnets) |
| **`ELC-410`** | [Malware Research, Threat Actor Reversing & Emulation](../electives/elc-410.md) | `Tier 0/1` | Tartarus, Aegis Commons | `PRG-121`, `SEC-211`, `SEC-312` | Pairs with `ELC-402` (Kernel) or `ELC-404` (AI Sec) |
| **`ELC-411`** | [Usable Privacy, UX Engineering & Human-Subjects Research](../electives/elc-411.md) | `Tier 0/1` | Moot Court | `STA-211`, `SEC-322`, `GLP-321` | Pairs with `ELC-406` (Bio/Med) or `ELC-408` (Anonymity) |
| **`ELC-412`** | [Open-Source Silicon Tape-Out Studio](../electives/elc-412.md) | `Tier 0/1` | Silicon | `SYS-111`, `SYS-321` | Pairs with `ELC-404` (GPU/TPU) or `ELC-401` (Embedded PQC) |

### 4+1 Integrated Honors Fast-Track Bridging to `CHU-5xx` / `CHU-6xx`

Edition v1.1 corrected an early accounting discrepancy by verifying that earning both degrees in **`300` distinct ECTS** (`150.0 US CH` at primary `2:1`; `160.0 US CH` solely as a historical `1.875:1` footnote) strictly requires **`60 ECTS` of dual-qualified graduate-rigor coursework in Year 4** (`180` exclusive B.Sc. Y1–Y3 + `60` dual-qualified Y4 + `60` exclusive M.Sc. Y5 = `300` distinct ECTS; `180 + 60 = 240` B.Sc.; `60 + 60 = 120` M.Sc.; saving `60 ECTS` vs. `360`).

For admitted **4+1 Honors candidates (`Gate II >= 85%`)**, Semester 7–8 `ELC-4xx-A/B` slots are subsumed inside the **60-ECTS Dual-Qualified Year 4 Bridge**:
- **Universal M.Sc. Core (`20 ECTS`, `4 × 5`):** [`CHU-501` Frontier Threat Calculus & Geopolitics](../../msc/core/chu-501.md), [`CHU-502` Formal Assurance & Specification Science](../../msc/core/chu-502.md), [`CHU-503` Autonomous Cyber Systems & Evaluation](../../msc/core/chu-503.md), and [`CHU-504` Research Methods, Ethics & Dual-Use Governance](../../msc/core/chu-504.md) (distributed `10 ECTS` in S7 + `10 ECTS` in S8, satisfying Year 4 `SEC-411`, `AIS-411`, `GLP-411`, `GLP-421`, and `ELC-4xx-A/B` equivalence at M.Sc. rubric standards).
- **M.Sc. Track Core I–IV (`20 ECTS`, `4 × 5`):** First four modules (`CHU-6x1`–`6x4`) of the student's selected M.Sc. specialization Track A–F (`10 ECTS` in S7 + `10 ECTS` in S8), satisfying `FRG-351`, `SEC-421`, `SYS-421`, and deep elective specialization.
- **Upgraded Honors Project Phoenix (`20 ECTS`):** Elevated `FRG-412`/`FRG-421` capstone + `GATE-IV` defense incorporating a graduate paper-replication / artifact-evaluation component (`1 ECTS` dual-use screening integrated into `CHU-504`), fulfilling M.Sc. Cross-Track Seminar equivalence (`20 ECTS`) so Year 5 focuses exclusively on the remaining `10 ECTS` Track Core (`CHU-6x5`–`6x6`), `20 ECTS` Graduate Residency (`CHU-701`), and `30 ECTS` Thesis / Landmark Artifact (`CHU-702`).
- **Non-4+1 Early Graduate Audit Option:** Standard B.Sc. students maintaining a cumulative Year 3–4 average `>= 82%` who do *not* join the full 4+1 fast-track may petition the Exam Board to substitute one `5 ECTS` `CHU-501..504` graduate module into `ELC-4xx-B` (with `2 ECTS` recorded as extracurricular Honors Supplement on the Dual Shadow Transcript).

---

## Intended Learning Outcomes (stable)

The following six NVAO-locked Intended Learning Outcomes (`>= 84%` stable core) govern `ELC-4xx-B` across all 12 electives and the 4+1 graduate bridge:

1. **ILO-1 (Secondary Frontier Concentration or Graduate-Level Mastery):** Achieve independent engineering and analytical mastery in a second specialized domain (`ELC-401`–`ELC-412`, strictly distinct from `ELC-4xx-A`) or in an approved `CHU-5xx` graduate-level bridge module evaluated against M.Sc. FCAD rubrics.
2. **ILO-2 (Production-Hardening & Cross-Domain Transfer):** Synthesize methodologies across both Year 4 electives (`ELC-4xx-A` + `ELC-4xx-B`) to resolve a concrete production-hardening, assurance, or adversarial-defense challenge inside **Project Phoenix II (`FRG-421`)** prior to `GATE-IV`.
3. **ILO-3 (Independent Artifact Engineering & Reproducibility):** Build, verify, and hermetically package a complete domain-specific deliverable inside HeavenForge meeting ACM Artifact Review and Badging v1.1 and SLSA v1.2 provenance norms.
4. **ILO-4 (Adversarial Stress-Testing & Failure Boundary Characterization):** Execute controlled adversarial evaluations inside isolated HeavenForge sandboxes, quantifying exact security, performance, or usability boundaries under realistic 2031 threat models.
5. **ILO-5 (Research-Grade Critique & Open-Problem Formulation):** Author a critical synthesis comparing current peer-reviewed literature and international standards in the specialty, articulating a falsifiable open research problem suitable for graduate thesis work (`CHU-702`) or principal engineering roadmaps.
6. **ILO-6 (Professional Governance, Ethics & Dual-Use Stewardship):** Demonstrate mature professional accountability covering statutory compliance (CRA, NIS2/Cbw, AI Act Omnibus, GDPR, EU Dual-Use Reg. (EU) 2021/821), coordinated disclosure, and ethical engineering stewardship ahead of taking the CHU Sovereign Engineer's Oath at `GATE-IV`.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-3` | Selected Elective Core Studio & Five-Phase Lab | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-2`, `ILO-4` | Cross-Domain Synthesis / 4+1 Bridge Deliverable | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-5`, `ILO-6` | Individual Elective Oral Defence + Weekly Seminars | Cybersecurity Researcher, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`GATE-III` (Qualifying Gate III: 48-Hour Full-Stack Tartarus Crisis Crucible, Semester 6):** Guarantees mastery of the full Years 1–3 core (`180 ECTS`), satisfying all prerequisite paths into `ELC-401`–`ELC-412`.
- **Distinctness Rule (Advising Enforcement):** Enrollment in `ELC-4xx-B` is programmatically checked by CHU's student-information registrar to confirm the selected course code is strictly distinct from the code completed in `ELC-4xx-A` (zero duplicate credit).
- **4+1 Honors Eligibility Gate:** Entry into the dual-qualified `CHU-501..504` / `CHU-6x1..6x4` Honors Bridge requires `>= 85%` on **`GATE-II`** plus continued good academic standing through **`GATE-III`** (and successful completion of `CHU-500` diagnostic waivers automatically granted to CHU B.Sc. Honors entrants).

### Math-to-Metal Traceability Chain

`ELC-4xx-B` completes the student's specialized B.Sc. portfolio and links directly to both graduation and graduate-school continuity:
1. **Orthogonal Vulnerability Blind-Spot Elimination:** Pairing two distinct specialties—for example, `ELC-403` (formal verification of memory safety) with `ELC-404` (GPU microarchitectural side channels), or `ELC-409` (ISP/BGP core) with `ELC-408` (mixnets)—trains graduates to spot cross-layer failures that single-domain specialists routinely miss.
2. **Project Phoenix II Production Polish (`FRG-421`):** Techniques mastered in `ELC-4xx-B` directly harden the final open-source release of Project Phoenix (e.g., applying `ELC-411` usable-security error messaging to a `FRG-421` cryptographic CLI, or adding `ELC-402` hypervisor isolation tests to a cloud runtime).
3. **4+1 Continuity (`CHU-501..504` $\to$ `CHU-701/702`):** Honors students bridging into `CHU-5xx` carry their validated Year 4 research artifacts straight into Year 5 Graduate Residency (`CHU-701`) and M.Sc. Thesis (`CHU-702`), compressing time-to-publication without diluting formal or empirical standards.

---

## 16-Week Schedule

`ELC-4xx-B` (`3 ECTS = 84 hours` across the 18–20 week Semester 8 calendar; `1-2-0` weekly contact hours) runs on a synchronized **16-week operational schedule** aligned with `FRG-421` (Project Phoenix II) and `GATE-IV` preparation (for 4+1 Honors candidates taking `5 ECTS` `CHU-5xx` equivalents, corresponding expanded graduate studio hours follow the target `CHU-5xx` syllabus):

| Week | Slot-Wide Pedagogical Milestone | Elective Studio & 4+1 Bridge Execution (`ELC-401..412` / `CHU-5xx`) | Deliverable / Verification Gate |
| :---: | :--- | :--- | :--- |
| 1 | Elective II Lock & Non-Duplication / 4+1 Bridge Audit | Verify distinct `ELC-401..412` selection (or `CHU-5xx` 4+1 registration); confirm lab bench & EU 2021/821 / IRB clearance | Signed S8 Concentration / 4+1 Bridge Plan |
| 2 | Domain Foundations & Cross-Elective Problem Framing | Establish formal/systems/empirical foundations of the second specialty; map explicit interfaces to `ELC-4xx-A` and `FRG-421` | Reading Critique 1 (Foundational Paper) |
| 3 | Adversarial Threat Calculus & Failure Taxonomy | Model domain-specific adversaries and cross-layer interaction threats connecting Specialty I and Specialty II | Cross-Layer Threat-Model Brief |
| 4 | Specialized Lab Environment & Reproducible Setup | Provision isolated Foundry/Tartarus/Silicon/OT/Prometheus/Moot-Court workspace with pinned declarative build locks | Studio Checkpoint 1 (Pinned Lab Harness) |
| 5 | Published Artifact / Benchmark Replication | Reproduce a primary peer-reviewed evaluation or attack-defense benchmark and log any replication variance | Replication Verification Report |
| 6 | Signature Studio Charter (`Build` Phase Kickoff) | Lock scope of the Five-Phase deliverable (or graduate seminar replication project for 4+1 bridge students) | S8 Studio Charter & Non-Duplication Proof |
| 7 | Core Engineering Sprint I (`Build`) | Construct the domain artifact (verified subsystem, hardware/CPS module, protocol defense, or empirical instrument) | Signed Prototype Commit |
| 8 | Mid-Semester Technical Review & Peer Audit | Present work-in-progress to elective cohort and resident faculty; undergo structured design critique | Mid-Term Critique & Action Plan |
| 9 | Formal Proof & Empirical Rigor (`Prove` Phase) | Complete machine-checked invariants, statistical hypothesis bounds, side-channel leakage proofs, or STPA-Sec matrices | Verification Evidence Bundle |
| 10 | Controlled Adversarial Validation (`Break` Phase) | Execute authorized Break-phase stress testing inside isolated HeavenForge ranges; document minimal failing inputs | Adversarial Test & Failure Dossier |
| 11 | Production Hardening & Regression Gating (`Defend` Phase) | Remediate all discovered defects, attach automated Foundry regression gates, and harden operational defaults | Hardened Release Candidate + Diff |
| 12 | Cross-Elective Synthesis & `FRG-421` Hardening Transfer | Integrate complementary insights from `ELC-4xx-A` + `ELC-4xx-B` into Project Phoenix II release hardening (or M.Sc. Track proposal) | Cross-Domain Synthesis / 4+1 Bridge Paper |
| 13 | Frontier Literature & Open-Problem Roadmap | Synthesize 2025–2026 top-venue developments and formulate a falsifiable 2027–2031 research or engineering problem statement | Open-Problem Position Brief |
| 14 | Regulatory, Disclosure & Dual-Use Sign-Off (`Litigate` Phase) | Complete sector statutory mapping (CRA, AI Act Omnibus, NIS2/Cbw, EU 2021/821, CVD, or IRB compliance) | Legal & Ethical Sign-Off Memo |
| 15 | Clean-Room Artifact Freeze & Shadow Transcript Metadata | Freeze final Foundry package with SLSA v1.2 attestations and ECSF/NICE competency tags for Dual Shadow Transcript issuance | Final Verified Artifact Package |
| 16 | Year 4 Graduation Colloquium & Final Viva Readiness | Deliver final synthesis talk alongside `FRG-421` showcase prep; conduct mock viva interrogation prior to `GATE-IV` | Colloquium Talk & Viva Clearance |

*(Weeks 17–20: Week 17 = recovery/review buffer; Weeks 18–20 = 20-minute Individual Elective Oral Defence and final Year 4 `GATE-IV` public defense.)*

---

## Five-Phase Signature Lab

Every elective executed in `ELC-4xx-B` implements CyberHeaven University's **Five-Phase Signature Lab** within its specialized HeavenForge facility, augmented by a **Cross-Domain Synthesis / 4+1 Graduate Bridge verification contract**:

### Build

Students construct a distinct, self-contained technical deliverable in their second elective domain (`ELC-401`–`ELC-412`)—strictly non-overlapping with `ELC-4xx-A` and `FRG-421` deliverables—or complete the primary engineering/research studio of their bridged `CHU-5xx` M.Sc. module. All code, RTL, formal scripts, or empirical analysis pipelines are versioned in signed Git commits and reproducibly built inside **Foundry**.

### Prove

Students verify core domain claims using discipline-appropriate formal or quantitative rigor:
- Formal proof scripts (Verus/Lean 4/Rocq 9.3.0/SMT) with zero unproved placeholders for verification, protocol, and cryptoeconomic electives.
- Calibrated statistical inference, reproducible timing/side-channel bounds, or formal STPA-Sec safety-security traceability for hardware, CPS, telecom, and human-factors electives.
- For 4+1 Honors candidates bridging to `CHU-502`/`CHU-503`/`CHU-504`: graduate-rubric artifact evaluation confirming independent replication of a published frontier claim or formal theorem.

### Break

Inside air-gapped HeavenForge testbeds (`Tartarus`, `Silicon`, `OT/ICS`, `RF & Orbital`, or `Prometheus`), students deliberately probe cross-layer failure boundaries—specifically testing how flaws in their `ELC-4xx-B` domain could undermine security assumptions built in `ELC-4xx-A` or `FRG-421` (e.g., how usable-security friction breaks cryptographic hygiene, or how microarchitectural contention undermines formal functional correctness).

### Defend

Students engineer durable mitigations closing every Break-phase vulnerability, enforce automated regression verification inside Foundry, and document deployment invariants and monitoring hooks required to operate the hardened subsystem safely in 2031 production environments.

### Litigate

Students produce a concise **Capstone Ethics, Governance & Post-Graduation Trajectory Dossier** covering:
- Applicable European and international regulatory requirements (EU CRA CE conformity Dec 11, 2027; EU AI Act Omnibus Annex III Dec 2, 2027 / Annex I Aug 2, 2028; NIS2/Cbw; EU 2021/821 Dual-Use ICP).
- Verification of zero credit double-counting between `ELC-4xx-A`, `ELC-4xx-B`, and `FRG-421`.
- For 4+1 Honors students: formal Year 4 $\to$ Year 5 M.Sc. Progression Audit verifying all `60` dual-qualified ECTS (`CHU-501..504`, `CHU-6x1..6x4`, Honors Phoenix) against the `300`-ECTS registrar invariant.

---

## Assessment & Rubric

`ELC-4xx-B` enforces harmonized institutional grading across all 12 electives (while 4+1 Honors students taking `CHU-5xx` bridge units are evaluated under the respective graduate syllabus rubric mapped onto their Year 4 transcript). Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Selected Elective Core Studio & Five-Phase Lab** | `45%` | Domain-specific Five-Phase lab in assigned HeavenForge laboratory + Foundry clean-room verification | `>= 65%` |
| **Cross-Domain Synthesis or 4+1 Graduate Bridge Deliverable** | `25%` | Written cross-specialty architectural synthesis (`ELC-4xx-A` + `ELC-4xx-B` $\to$ `FRG-421`) OR graduate bridge replication paper | `>= 65%` |
| **Individual Elective Oral Defence** | `20%` | 20-minute individual live viva with elective faculty lead (incl. 8-min Tier 0 air-gapped domain & code/proof probe) | `>= 65%` |
| **Weekly Research Seminars & Artifact Critiques** | `10%` | Literature critiques, mid-term peer review & Year 4 graduation colloquium contribution | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; completes `6/6` `ELC` ECTS (`240 ECTS` B.Sc. total) | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Domain Depth & Lab Artifact** | Publication- or production-grade artifact with clean formal/empirical verification and zero unaddressed edge cases | Solid implementation and sound verification covering primary domain risks | Working baseline prototype with partial proof/testing coverage | Failing build, missing provenance, or superficial survey artifact |
| **Cross-Domain Synthesis / 4+1 Rigor** | Reveals non-obvious cross-layer security interactions between both electives and `FRG-421` (or passes M.Sc. bridge bar seamlessly) | Clear, distinct cross-domain architectural integration with sound engineering justification | Surface-level comparison between electives; weak transfer into capstone hardening | Duplicate credit submission or incoherent bridge rationale |
| **Research Frontier & Governance** | Sharp, falsifiable open-problem framing paired with spotless statutory/dual-use/ethical compliance | Accurate literature synthesis and reliable compliance mapping | Descriptive literature summary with generic regulatory boilerplate | Fabricated citations, IRB/ICP omission, or dual-use scope violation |
| **Individual Oral Defence** | Answers Tier 0 technical perturbations cold and articulates coherent 2031 engineering or Year 5 M.Sc. trajectory | Defends own work accurately with minor examiner prompting | Struggles to trace low-level mechanisms across domain boundaries | Cannot explain own submitted artifact or core course concepts |

---

## Oral Defence Question Bank

During the 20-minute **Individual Elective Oral Defence**, examiners probe both domain mastery and cross-specialty/4+1 synthesis using the following 8 canonical prompts:

1. **Cross-Layer Failure Discovery:** *Demonstrate one concrete security or reliability interaction between your Semester 7 elective (`ELC-4xx-A`) and your Semester 8 elective (`ELC-4xx-B`) that neither specialty catches when audited in isolation.*
   - *Expected Mastery:* Traces a real cross-layer tension (e.g., constant-time hardware masking vs. compiler optimization, or formal contract correctness vs. MEV/human-UX failure).
2. **4+1 Honors Arithmetic & Academic Integrity Audit:** *Explain why CHU's 5-Year Integrated Honors Fast-Track requires exactly `60` dual-qualified Year 4 ECTS (`180 + 60 + 60 = 300 distinct ECTS`, `150.0 US CH` at `2:1`) rather than `30` overlapping ECTS—and explain how graduate-rubric assessment preserves NVAO academic integrity without diluting either degree.*
   - *Expected Mastery:* Reproduces exact arithmetic (`240 + 120 - 60 = 300`, whereas `30` overlap yields `330`) and explains how dual-qualified `CHU-501..504`, `CHU-6x1..6x4`, and Honors Phoenix are examined strictly at M.Sc. level.
3. **Production-Hardening Impact on `FRG-421`:** *Identify one concrete engineering defect, threat surface, or usability/deployment weakness in your Project Phoenix II system that your `ELC-4xx-B` study enabled you to diagnose and permanently eliminate.*
   - *Expected Mastery:* Gives a specific, verifiable architectural or implementation improvement cleanly separated from double-counted lab grading.
4. **Limits of Formal vs. Empirical Assurance:** *Examiner challenges the primary verification method used in your `ELC-4xx-B` lab: "Which real-world adversary behavior sits completely outside your proof assumptions or testbed model?"*
   - *Expected Mastery:* Demonstrates intellectual honesty by precisely stating TCB assumptions, physical/human escape hatches, and compensating operational controls.
5. **Primary Paper Critique & Methodological Validity:** *Pick one influential 2024–2026 paper from your `ELC-4xx-B` seminar whose headline benchmark you would NOT trust in production without re-testing. Diagnose its exact evaluation flaw (data contamination, unrealistic threat model, synthetic bias, or missing baseline).*
   - *Expected Mastery:* Applies rigorous scientific skepticism echoing Shannon's anti-hype discipline and VeriContest/anti-contamination insights.
6. **Sector Regulatory & Ethical Collision:** *Describe a realistic scenario in your `ELC-4xx-B` domain where two legitimate legal or ethical duties collide (e.g., CRA 24-hour active-exploitation reporting vs. coordinated embargo safety, or medical-device patching vs. MDR safety recertification). How should a principal engineer navigate it?*
   - *Expected Mastery:* Reasons methodically across statutory text, safety primacy, documented risk trade-offs, and counsel escalation.
7. **Live Tier 0 Technical Perturbation (Air-Gapped):** *Examiner selects a 20-line module, equation, RTL block, or protocol sequence from the student's `ELC-4xx-B` deliverable on an unmarked printout and flips a key invariant. "Trace the exact security consequence without notes or AI."*
   - *Expected Mastery:* Traces mechanics accurately from first principles, validating personal authorship.
8. **Post-Graduation 2031 Frontier Problem:** *Articulate one unsolved problem at the boundary of your `ELC-4xx-B` domain that you expect to define cybersecurity engineering between 2027 and 2035, and sketch the first empirical or formal experiment you would run to attack it.*
   - *Expected Mastery:* Formulates a falsifiable, technically grounded research or principal-engineering problem statement.

---

## AI Policy

`ELC-4xx-B` inherits the exact **`Tier 0/1` or `Tier 1`** policy defined in the student's selected `ELC-401..412` syllabus (or target `CHU-5xx` graduate syllabus for 4+1 Honors candidates):

- **Mandatory Audit Trail for Tier 1 Work:** Every AI-assisted proof tactic search, code scaffold, fuzzing harness, or data-analysis script MUST be logged in a signed prompt/agent ledger bound to Git commits, with 100% independent human verification of correctness and safety.
- **Non-Negotiable Tier 0 Viva Segment:** Every student undergoes at least `8 minutes` of strictly air-gapped **Tier 0** questioning inside the Individual Elective Oral Defence to verify authentic personal authorship prior to graduation certification.
- **EU AI Act Safeguards:** Zero emotion-recognition or automated punitive proctoring is permitted (**EU AI Act Art. 5**); any formative assistant obeys **Art. 50** upfront disclosure (active August 2, 2026) and preserves 100% human examiner judgment ahead of **Annex III** conformity (December 2, 2027).

---

## Safety & Dual-Use Scope

`ELC-4xx-B` enforces the identical institutional safety boundary as `ELC-4xx-A`, scaled to graduation-readiness and open-release scrutiny:

- **Synthetic HeavenForge Containment Only:** All vulnerability research (`ELC-402`), malware analysis (`ELC-410`), CPS/medical device testing (`ELC-406`, `ELC-407`), and backbone/mixnet experiments (`ELC-408`, `ELC-409`) execute exclusively inside isolated air-gapped HeavenForge environments. Zero weaponized exploits, live malware propagation, or unauthorized external testing are permitted.
- **Dual-Use, CVD & Pre-Graduation Covenant:** Any artifact slated for public release alongside Project Phoenix II (`FRG-421`) or Year 5 M.Sc. research undergoes mandatory **EU Dual-Use Regulation (EU) 2021/821** ICP screening (November 20, 2026 Annex I baseline), **Linux Foundation CVD** verification if upstream OSS bugs were discovered, and full adherence to the **CHU Adversarial Covenant**.

---

## Readings & Resources

Individual technical bibliographies reside inside each linked elective syllabus (`ELC-401`–`ELC-412`) and M.Sc. core pack (`CHU-501`–`CHU-504`). Slot-wide graduation, synthesis, and 4+1 graduate-transition governance draws on:

1. **CyberHeaven University Curriculum Specifications**, *5-Year Integrated Honors Fast-Track (4+1, 300 Distinct ECTS)* ([`honors-4plus1.md`](../../programs/honors-4plus1.md)), *B.Sc. ASCE Program Spec* ([`bsc.md`](../../programs/bsc.md)), and *M.Sc. FCAD Universal Core* ([`CHU-501`](../../msc/core/chu-501.md), [`CHU-502`](../../msc/core/chu-502.md), [`CHU-503`](../../msc/core/chu-503.md), [`CHU-504`](../../msc/core/chu-504.md)).
2. **Association for Computing Machinery (ACM)**, *Artifact Review and Badging — Current Version 1.1* (ACM Publications Board, August 2020) — [https://www.acm.org/publications/policies/artifact-review-and-badging-current](https://www.acm.org/publications/policies/artifact-review-and-badging-current).
3. **OpenSSF / SLSA Community**, *Supply-chain Levels for Software Artifacts (SLSA) v1.2 — Build Track (L0–L3) & Source Track (L1–L4)* (November 2025) — [https://slsa.dev/spec/v1.2/build-requirements](https://slsa.dev/spec/v1.2/build-requirements) and [https://slsa.dev/spec/v1.2/source-requirements](https://slsa.dev/spec/v1.2/source-requirements).
4. **W3C Verifiable Credentials Working Group**, *Verifiable Credentials Data Model v2.0* (W3C Recommendation, May 15, 2025) and *Bitstring Status List v1.0* — [https://www.w3.org/TR/vc-data-model-2.0/](https://www.w3.org/TR/vc-data-model-2.0/).
5. **1EdTech Consortium**, *Open Badges 3.0 & Comprehensive Learner Record (CLR) Standard 2.0* (1EdTech, 2024–2026) — [https://www.1edtech.org/standards/open-badges](https://www.1edtech.org/standards/open-badges).
6. **ACM Council**, *ACM Code of Ethics and Professional Conduct* (ACM, 2018) — [https://www.acm.org/code-of-ethics](https://www.acm.org/code-of-ethics).
7. **European Union**, *Regulation (EU) 2021/821 on Dual-Use Export Controls* (Annex I replaced November 20, 2026) and *Commission Implementing Regulation (EU) 2026/1731* (July 15, 2026, EUDI Wallet educational-attestation reference alignment).
8. **All 12 Canonical Elective Syllabi:** [`ELC-401`](../electives/elc-401.md), [`ELC-402`](../electives/elc-402.md), [`ELC-403`](../electives/elc-403.md), [`ELC-404`](../electives/elc-404.md), [`ELC-405`](../electives/elc-405.md), [`ELC-406`](../electives/elc-406.md), [`ELC-407`](../electives/elc-407.md), [`ELC-408`](../electives/elc-408.md), [`ELC-409`](../electives/elc-409.md), [`ELC-410`](../electives/elc-410.md), [`ELC-411`](../electives/elc-411.md), and [`ELC-412`](../electives/elc-412.md).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `ELC-4xx-B` (`volatile_pct: 16`, strictly `<= 18%`) governs annual updates to the 12-elective offering schedule, 4+1 graduate bridge equivalence tables, and Shadow Transcript ECSF/NICE credential schemas refreshed via Curriculum-CI without altering the six NVAO-locked slot ILOs:

- **4+1 Honors Fast-Track Audit Alignment (`2026-12-29`):** Year 4 bridging logic enforces the verified Edition v1.1 `300`-ECTS arithmetic (`180` exclusive B.Sc. + `60` dual-qualified Year 4 + `60` exclusive M.Sc. = `300` distinct ECTS; `150.0 US CH` at `2:1`; `Gate II >= 85%`), continuously checked by `scripts/validate.py`.
- **Credential & Standards Synchronization:** Final elective skill assertions align to **W3C VCDM 2.0** (May 15, 2025), **Open Badges 3.0 / CLR 2.0** (`BitstringStatusListEntry` revocation), **ELM / European Digital Credentials (EDC)**, and **Impl. Reg. (EU) 2026/1731** (July 15, 2026).
- **Dynamic Elective Rotation:** Annual research seminar lists inside `ELC-401`–`ELC-412` and `CHU-501`–`CHU-504` refresh up to `<= 18%` each August prior to Semester 7/8 enrollment to track live 2027–2031 security breakthroughs.

---

## Diagrams

### Standard B.Sc. Concentration II vs. 4+1 Honors Graduate Bridging Pathway

```mermaid
flowchart TB
    G2{"GATE-II >= 85% &<br/>Admitted to 4+1 Honors?"}

    G2 -- "No: Standard B.Sc. (240 ECTS)" --> E_A["S7: ELC-4xx-A (3 ECTS)<br/>First Choice from ELC-401..412"]
    E_A --> E_B["S8: ELC-4xx-B (3 ECTS)<br/>Strictly Distinct Second Choice<br/>from ELC-401..412"]
    E_B --> PHX_S["Hardens FRG-421 (14 ECTS) &<br/>GATE-IV Defense -> B.Sc. ASCE (240 ECTS)"]

    G2 -- "Yes: 4+1 Honors (300 Distinct ECTS)" --> H_CORE["Year 4 Dual-Qualified Core (20 ECTS)<br/>CHU-501, CHU-502, CHU-503, CHU-504<br/>(Subsumes ELC-4xx-A/B & Y4 Policy/Arch)"]
    H_CORE --> H_TRK["Year 4 Dual-Qualified Track I-IV (20 ECTS)<br/>CHU-6x1..6x4 in Chosen Track A-F"]
    H_TRK --> H_PHX["Upgraded Honors Project Phoenix (20 ECTS)<br/>+ GATE-IV -> B.Sc. Conferred (180+60=240)"]
    H_PHX --> Y5["Year 5 Exclusive M.Sc. (60 ECTS)<br/>CHU-6x5..6 (10) + CHU-701 (20) + CHU-702 (30)<br/>-> M.Sc. FCAD Conferred (60+60=120 | 300 Total)"]
```

### Cross-Domain Elective Portfolio & Shadow Transcript Issuance

```mermaid
flowchart LR
    EA["ELC-4xx-A (S7)<br/>Primary Specialty"] --> SYN["Cross-Domain Synthesis<br/>Eliminates Single-Layer<br/>Security Blind Spots"]
    EB["ELC-4xx-B (S8)<br/>Complementary Specialty"] --> SYN
    SYN --> P2["Project Phoenix II<br/>FRG-421 Hardening"]
    P2 --> G4["GATE-IV Public Defense"]
    G4 --> ST["Dual Shadow Transcript<br/>ELM/EDC + Open Badges 3.0 / CLR 2.0<br/>(W3C VCDM 2.0 + BitstringStatusListEntry)"]
```
