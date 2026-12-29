---
code: "CHU-6S3"
title: "Usable Security & Human Factors Research"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "1-2-2"
ai_tier: "Tier 0/1"
labs:
  - "Moot Court"
prerequisites:
  - "CHU-504"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Educator"
assessment:
  "Preregistered Human-Factors Study & Decision-Support Prototype": 40
  "Cognitive Threat-Model & ACH Usability Audit": 25
  "Individual Tier 0 Oral Defence": 20
  "Weekly Empirical Critiques & Menlo/IRB Ethics Dossier": 15
volatile_pct: 14
image: "../../assets/images/courses/chu-6s3.webp"
last_verified: "2026-12-29"
---

# `CHU-6S3`: Usable Security & Human Factors Research

![CHU-6S3 Usable Security and Human Factors Research](../../assets/images/courses/chu-6s3.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `1-2-2` | **Tier 0/1** (Hybrid) | Moot Court | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

When a cryptographic tool, a cloud IAM console, or a Security Operations Center (SOC) dashboard fails in production, engineering post-mortems still reflexively blame "human error." Three decades of rigorous human-factors and usable-security science prove that diagnosis wrong. Alma Whitten and J. D. Tygar demonstrated at USENIX Security 1999 that even technically literate users failed to encrypt email with PGP 5.0 because its interface exported opaque cryptographic mental models onto non-experts. Cormac Herley proved at NSPW 2009 that users who ignore security warnings or reuse credentials are not irrational—they are rationally rejecting massive, misallocated cognitive externalities imposed by poor system design. Yasemin Acar and colleagues at IEEE S&P 2016 extended this evidence to software engineers themselves, showing that developer security outcomes depend heavily on API ergonomics and information ecosystems rather than abstract intent.

Toward the 2031 horizon, the human-factors crisis in cybersecurity has intensified rather than disappeared—driven paradoxically by high-capability AI automation. Lisanne Bainbridge warned in her landmark 1983 paper *Ironies of Automation* that automating routine tasks leaves human operators passively supervising rare, high-stakes edge cases for which their manual skills have quietly atrophied. Empirical workforce data from ISC2 2026 confirms this exact trajectory: `58%` of cybersecurity professionals identify AI-driven social engineering as their top emerging challenge, `51%` report that AI tools are eroding on-the-job learning opportunities for junior analysts while forcing senior staff to spend more time auditing AI outputs, and `64%` state practitioners remain personally liable when AI advice fails. Simultaneously, WEF Global Cybersecurity Outlook 2026 reports that `73%` of respondents were affected personally or within their network by cyber-enabled fraud. Designing security architectures for 2029–2035 therefore demands rigorous experimental human-factors engineering across four distinct populations: end-users, software developers, SOC/crisis analysts, and human-on-the-loop supervisors of autonomous agents.

`CHU-6S3` anchors human-centered systems science inside the M.Sc. FCAD **Cross-Track Seminar Pool**. Under CyberHeaven University's constitutional credit framework, every M.Sc. FCAD student completes **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, selecting **at least one seminar strictly outside their primary specialization Track (`A–F`)** to break disciplinary silos ahead of `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). Hosted in HeavenForge's **Hague-Style Moot Court** (and leveraging synthetic usability-testing booths), `CHU-6S3` trains engineers from all six tracks to design preregistered human-subjects experiments under Menlo Report and GDPR/EU AI Act ethics, evaluate cognitive bias and automation-induced vigilance decay, engineer misuse-resistant developer and analyst interfaces, and defend socio-technical design choices under legal cross-examination.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable core of `CHU-6S3` (`>= 86%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Foundational Usable-Security & Cognitive-Engineering Theory):** Synthesize and formally apply foundational models of human-system interaction—including Whitten & Tygar's security usability criteria, Herley's cost-benefit externality model, Lorrie Faith Cranor's Human-in-the-Loop (HITL) framework, Bainbridge's Ironies of Automation, and Mica Endsley's three-level Situation Awareness (SA) model (*Perception*, *Comprehension*, *Projection*).
2. **ILO-2 (Structured Analytic Debiasing & Intelligence Epistemology):** Diagnose systematic cognitive biases in incident triage and threat attribution—expectation-driven perception, working-memory bottlenecks, overconfidence from excess telemetry, confirmation bias, and hindsight bias—and embed Richards Heuer's 8-step Analysis of Competing Hypotheses (ACH) into operational security workflows.
3. **ILO-3 (Developer-Centered Security & Misuse-Resistant Ergonomics):** Audit cryptographic APIs, memory-safety boundaries, authentication flows, and AI-agent policy editors for developer cognitive load and information-source traps (Acar et al. 2016), redesigning secure-by-default interfaces that eliminate unsafe choices rather than issuing unenforced warnings.
4. **ILO-4 (Socio-Technical Insider Threat, Social Engineering & Epistemic Defense):** Evaluate empirical socio-technical failure modes—drawing on CMU SEI/CERT insider-threat system dynamics, cognitive-bias elicitation threat models, behavioral habit engineering, and psychological inoculation (prebunking)—to specify combined architectural and human controls (including SLSA v1.2 Source L4 two-party review).
5. **ILO-5 (Rigorous Human-Subjects Experimental Design & Ethical Governance):** Design, preregister, statistically power, and execute ethically compliant usability and human-factors evaluations—combining mixed-methods protocols (within/between-subject randomized trials, NASA-TLX cognitive load, think-aloud coding, and non-parametric inference) under the Belmont Report, Menlo Report, GDPR, and **EU AI Act Art. 5(1)(f)** (prohibiting emotion-recognition systems in workplace and educational settings, save narrow medical or safety exceptions).
6. **ILO-6 (Anti-Hindsight Post-Mortems & Legal Accountability):** Defend socio-technical security architectures in Moot Court proceedings, distinguishing human-factors engineering failures from individual negligence while satisfying EU AI Act Art. 50 transparency, NIS2 governance, and CRA secure-by-default usability duties.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Cognitive Threat-Model & ACH Audit + Weekly Critiques | Cybersecurity Researcher, Cybersecurity Educator |
| `ILO-3`, `ILO-4` | Decision-Support Prototype (`Build`, `Break`, `Defend`) | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-5` | Preregistered Human-Factors Study + Menlo/IRB Ethics Dossier | Cybersecurity Researcher |
| `ILO-6` | `Litigate` Moot Court Hearing + Individual Tier 0 Viva | Cybersecurity Educator, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisite (Strictly Earlier Semester)

- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Establishes research ethics, falsificationist methodology, experimental validity, and dual-use oversight. `CHU-6S3` extends `CHU-504` directly into empirical human-subjects research, cognitive engineering, and socio-technical systems design.

### Math-to-Metal & Cross-Track Links

`CHU-6S3` demonstrates that **Math-to-Metal Traceability** is incomplete without **Metal-to-Mind Traceability**: a formally verified cryptographic kernel or deterministic AI firewall fails catastrophically if its human operator misunderstands an attestation warning or rubber-stamps an anomalous override:

1. **Statistical Power & Cognitive Psychometrics $\to$ Executable UI Telemetry:** Working-memory limits ($7 \pm 2$ chunks, Miller 1956 as discussed in Heuer 1999), signal-detection sensitivity ($d'$), false-alarm fatigue, and Endsley SA probe accuracy are instrumented quantitatively inside synthetic SOC triage and developer-API prototypes rather than evaluated through vague post-hoc satisfaction surveys.
2. **Socio-Technical Insider Dynamics $\to$ Cryptographic & Build Controls (`SLSA v1.2 Source L4`):** Empirical system-dynamics findings from *The CERT Guide to Insider Threats* (Cappelli, Moore & Trzeciak 2012) and *Liars and Outliers* (Schneier 2012) provide the human-factors mathematical justification for enforcing **SLSA v1.2 Source L4 (Two-party review)** and **Source L3 (Continuous technical controls)** over security-critical repositories—replacing misplaced trust in unmonitored single administrators with architectural separation of duty.
3. **Vigilance & Epistemic Decay Proposals $\to$ Critical Cross-Examination (`Bainbridge` / `Endsley` / `Wolffenbuttel 2026`):** Students critically examine frontier research proposals such as *Operationalizing Epistemic Bifurcation* (Wolffenbuttel 2026, unpublished technical monograph) — specifically its concepts of the *Paradox of Silence*, KL-divergence epistemic decoupling, and Pareto-scheduled synthetic vigilance drills (*SIRA*) — testing their mathematical and psychological assumptions rigorously against peer-reviewed baselines (`Bainbridge 1983`, `Endsley 1995`, `Heuer 1999`) rather than accepting any proposal uncritically.
4. **Cross-Track Anti-Silo Bridge (`Tracks A–F`):** Track A/D/B engineers learn to evaluate whether their autonomous agents, theorem-prover diagnostics, or PQC key-management tools are actually usable by real engineers under stress; Track E/F specialists gain hard experimental-psychology and statistical methodology for evaluating analyst workflows and crisis communications.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S3` sequences human-factors theory, experimental design workshops, and Moot Court usability trials across 16 weeks:

| Week | Seminar Topic & Human-Factors Theory | Studio Workshop & Experimental Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Foundations of Usable Security: Whitten & Tygar (1999), Herley (2009) Rational Externalities & CHU Cross-Track Pool Mandate | Conduct a structured heuristic usability tear-down of a real security warning, FIDO2 enrollment flow, or PQC CLI tool | Critique Memo 1 (Externality Cost Audit) |
| 2 | Human-in-the-Loop Security Models: Lorrie Faith Cranor (2008) Human-in-the-Loop (HITL) Framework (adapted from Wogalter's C-HIP model) & Communication-Delivery Breakdown Taxonomy | Map every failure point (attention switch, comprehension, attitude, capabilities) across a TLS/C2PA provenance warning UI | Studio Checkpoint 1 (Cranor HITL Map) |
| 3 | Cognitive Psychology of Analysts: Heuer (*Psychology of Intelligence Analysis*, 1999) Perception Inertia, Working Memory & Accuracy-vs-Confidence Curve | Replicate Heuer's evidence-volume experiment in class; demonstrate how excess low-diagnosticity SIEM alerts inflate confidence without accuracy | Critique Memo 2 (Cognitive Bias Audit) |
| 4 | Analysis of Competing Hypotheses (ACH): Heuer's 8-Step Falsification Matrix, Diagnosticity & Absent-Evidence Blindness | Design an interactive ACH triage scaffold for a synthetic incident dossier containing deliberate false-flag indicators and missing logs | ACH Triage Matrix Deliverable |
| 5 | Situation Awareness & Automation Ironies: Bainbridge (1983) & Endsley (1995) Three-Level SA (*Perception*, *Comprehension*, *Projection*) | Instrument a synthetic SOC / AI-agent supervisor interface with SAGAT-style Situation Awareness freeze-probe metrics | Studio Checkpoint 2 (SA Measurement Plan) |
| 6 | Automation Bias, Quiet-Dashboard Atrophy & Vigilance Proposals: Critical Audit of *Epistemic Bifurcation* (Wolffenbuttel 2026) vs. Peer-Reviewed Human Factors | Critically evaluate the *Paradox of Silence* and Pareto-scheduled synthetic drill hypotheses against workload-overload and false-alarm literature | Critique Memo 3 (Vigilance Synthesis) |
| 7 | Developer-Centered Security: Acar et al. (IEEE S&P 2016) Information Sources, API Misuse Resistance & AI Coding-Assistant Over-Trust | Audit a cryptographic or Rust FFI library API for developer error traps; draft misuse-resistant wrapper specs and error diagnostics | Developer Ergonomics Audit |
| 8 | Socio-Technical Insider Risk & Societal Trust: Cappelli, Moore & Trzeciak (*CERT Guide to Insider Threats*, 2012) & Schneier (*Liars and Outliers*, 2012) | Model an insider-sabotage system-dynamics loop and map architectural mitigations including SLSA v1.2 Source L4 two-party review | Mid-Term Cognitive Threat-Model Dossier |
| 9 | Behavioral Security & Social-Engineering Defense: Carpenter (2019), Conceptual Cognitive Threat Models (`Hadnagy 2018`, defender-framed) & Prebunking (`van der Linden 2023`) | Design a cognitive-inoculation (prebunking) intervention against AI-amplified voice/media social engineering paired with C2PA + out-of-band verification | Studio Checkpoint 3 (Inoculation Protocol) |
| 10 | Human-Subjects Research Ethics & Legal Guardrails: Belmont Report, Menlo Report (`Dittrich & Kenneally 2012`), GDPR & EU AI Act Art. 5 Ban on Emotion Recognition | Draft a complete Institutional Review Board (IRB) / Menlo ethics dossier, informed-consent script, debriefing sheet & data-minimization plan | **Menlo / IRB Ethics & Preregistration Dossier** |
| 11 | Experimental Design & Statistical Power: Within vs. Between Subjects, Counterbalancing, Qualitative Coding (Inter-Rater Reliability $\kappa$) & Pre-Registration | Compute a priori power curves ($1 - \beta \ge 0.80$), finalize randomization code & freeze Open Science Framework-style preregistration lock | Preregistered Protocol Lock (`Build` + `Prove`) |
| 12 | **Signature Lab Build & Pilot:** Prototyping the Decision-Support / Developer-Security Interface & Running Controlled Synthetic Pilot Trials | Execute controlled pilot trials (peer/volunteer synthetic tasks, zero deception without IRB approval) logging task accuracy, time & NASA-TLX load | Pilot Telemetry & Reliability Report |
| 13 | **Signature Lab Break Phase:** Cognitive Stress-Testing — Alert-Flood Saturation, Automation-Bias Priming, Deceptive Context & Quiet-Monitoring Decay | Stress-test a peer team's prototype under adversarial cognitive load (subtle AI-copilot hallucination injection & noisy-alert fatigue) to break decision accuracy | Cognitive Break & Error-Mode Report |
| 14 | **Signature Lab Defend Phase:** Ergonomic Redesign — Secure-by-Default Flows, Herley Alert-Budget Caps, ACH Disconfirmation Prompts & Source L4 Gates | Ship redesigned UI/API eliminating broken warning paths; re-run controlled A/B comparison verifying statistically significant error reduction | Hardened Prototype & A/B Validation Study |
| 15 | **Signature Lab Litigate Phase:** Anti-Hindsight Post-Mortem & Regulatory Hearing in Hague-Style Moot Court | Defend socio-technical design against "operator error" blame in Moot Court; prove EU AI Act Art. 5 / Art. 50, GDPR & CRA secure-by-default compliance | **Moot Court Socio-Technical Brief** |
| 16 | Human-Factors Research Symposium & Mock Oral Defences: Reproducible Empirical Reporting & Constructive Peer Review | Present preregistered study results with effect sizes and null findings; undergo timed Tier 0 practice interrogation | Final Empirical Study Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = individual 25–30 minute Tier 0 Oral Defence interrogating experimental design, statistical inference, and socio-technical redesign.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6S3` is **The Socio-Technical Decision-Support & Human-Factors Experimental Crucible**, anchored in HeavenForge's **Hague-Style Moot Court** and human-factors testing rooms. Students execute statistical proofs and ethics defenses under **Tier 0** conditions while optionally leveraging **Tier 1** audited AI tooling for prototype UI scaffolding and non-sensitive synthetic text generation.

### Build

Students design and build two tightly coupled artifacts:

1. **A Preregistered Human-Factors Experimental Protocol:** Complete with formal research questions, directional hypotheses, a priori statistical power analysis, counterbalanced Latin-square task ordering, validated cognitive-workload instruments (NASA-TLX, Endsley SAGAT-style SA probes), and a Menlo Report / GDPR ethics & informed-consent packet strictly excluding prohibited biometric emotion-recognition sensing (**EU AI Act Art. 5**).
2. **An Interactive Security Decision-Support or Developer-Ergonomics Prototype:** Students choose one high-stakes 2031 interface—such as (a) an **ACH-Assisted SOC Triage Dashboard** displaying AI-copilot recommendations alongside diagnosticity and absent-evidence indicators, (b) a **Misuse-Resistant Cryptographic / PQC API Workbench** with compiler-like ergonomic diagnostics, or (c) a **C2PA Media Provenance & Out-of-Band Verification Workflow** designed to counter AI-enabled social engineering. All telemetry (decision accuracy, latency, override rate, confidence calibration) is logged deterministically in anonymized JSON.

### Prove

Prior to running adversarial cognitive stress trials, students verify four methodological and design invariants:

1. **Cranor HITL Path Completeness:** Map every critical security decision in their prototype onto Cranor's (2008) Human-in-the-Loop model, proving that attention switch, comprehension, capability alignment, and feedback loops are explicitly engineered rather than assumed.
2. **Statistical Power & Construct Validity:** Prove via simulation or analytical power calculation that the sample plan and within-subject counterbalancing achieve $\ge 80\%$ power for the minimum practically meaningful effect size without learning-order carryover bias, and verify inter-rater reliability (Cohen's / Fleiss's $\kappa \ge 0.75$) on qualitative coding rubrics.
3. **Herley Externality Budget Bound:** Quantify the aggregate user/analyst cognitive cost (clicks, reading time, false-alarm interruption rate) and prove it remains strictly below the rational-rejection threshold where operators historically bypass warnings.
4. **Ethics & Privacy Data-Minimization Verification:** Prove that participant telemetry contains zero personally identifiable data, zero covert deception beyond approved debriefed educational scenarios, and zero emotional/affective inference prohibited under EU AI Act Art. 5.

### Break

In Week 13, teams swap prototypes and subject each other's interfaces to controlled, IRB-approved **Cognitive Adversarial Stress Trials** using synthetic operational tasks:

1. **Automation-Bias & Silent-Hallucination Trap:** Present a plausible, high-confidence but subtly wrong AI-assistant recommendation (e.g., misclassifying a poisoned dependency or misreading a log timestamp) after a prolonged sequence of accurate AI outputs, measuring whether operators rubber-stamp the defect without checking raw ground truth.
2. **Heuer Excess-Data Overconfidence Injection:** Inject `20` redundant, low-diagnosticity telemetry artifacts alongside `3` critical disconfirming cues to test whether the interface triggers working-memory overload and unjustified analyst confidence.
3. **Developer Information-Source & Copy-Paste Trap:** Mirroring Acar et al. (2016), place a convenient but subtly insecure code snippet alongside a dense security manual to measure whether the API ergonomics steer stressed developers into unsafe defaults.
4. **Social-Engineering Framing & Urgency Pressure:** Introduce synthetic high-urgency authority framing and manipulated provenance metadata (strictly conceptual, ethical lab tasks) to test whether the verification UI breaks down under time pressure.

### Defend

Teams diagnose every human-factors failure observed during `Break` and execute an evidence-driven architectural redesign:

- **Eliminate Rather Than Warn:** Wherever users or developers repeatedly bypassed a dialog, remove the unsafe execution path at the architectural layer (secure-by-default APIs, capability-scoped tokens, deterministic policy blocks) instead of adding stronger warning text.
- **Cognitive Scaffolding & Disconfirmation Prompts:** Embed Heuer's ACH disconfirmation matrix, explicit "missing expected telemetry" callouts, and mandatory friction only on irreversible high-impact actions—preventing blind AI rubber-stamping while respecting Herley's cost budget.
- **Socio-Technical Separation of Duty (`SLSA v1.2 Source L4`):** Pair interface usability with institutional two-party review (**SLSA v1.2 Source L4**) and continuous technical controls (**Source L3**) for high-consequence releases, neutralizing single-operator fatigue and insider-sabotage paths documented by CMU SEI/CERT (2012).
- **Controlled A/B Re-Verification:** Re-run the preregistered evaluation on the redesigned prototype and report exact pre/post accuracy, latency, SA score, and NASA-TLX workload deltas with honest confidence intervals—including null results where redesigns failed to move the needle.

### Litigate

In Week 15, teams argue a post-incident **Socio-Technical Accountability & Regulatory Compliance Hearing** inside HeavenForge's **Hague-Style Moot Court**:

- **Rebutting Hindsight Bias (`Heuer Ch. 13`):** Present preserved contemporaneous ACH matrices, alert-fatigue telemetry, and Cranor HITL audit logs to challenge an opposing counsel's post-breach claim of "gross operator negligence," demonstrating how systemic UI/alert design induced predictable human failure.
- **EU AI Act Art. 5 & Art. 50 Compliance Proof:** Prove that human-oversight interfaces satisfy **EU AI Act (Reg. (EU) 2024/1689 + Omnibus Reg. (EU) 2026/1744)** **Art. 50** transparency (active August 2, 2026), **Art. 50(2)** synthetic-content marking (active December 2, 2026), **Art. 14** human-oversight design for Annex III systems (conformity December 2, 2027), and **Art. 5** zero-emotion-recognition rules.
- **EU CRA Secure-by-Default Usability Standard:** Connect API and consumer interface redesigns directly to **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** essential security-by-default requirements (CE conformity December 11, 2027).

---

## Assessment & Rubric

`CHU-6S3` grades methodological rigor, honest empirical reporting (null results receive full credit when rigorously designed and analyzed), and socio-technical engineering clarity. Consistent with CHU's viva capacity baseline (`62.7 examiner-hours/year` across `67` examiners at steady state for `800` students), every candidate defends their study individually. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Preregistered Human-Factors Study & Decision-Support Prototype** | `40%` | Preregistered protocol, working UI/API prototype (`Build`, `Prove`, `Break`, `Defend`), anonymized A/B telemetry & statistical write-up | `>= 70%` |
| **Cognitive Threat-Model & ACH Usability Audit** | `25%` | Mid-term Cranor HITL + Heuer ACH + CERT insider-threat system-dynamics audit + `Litigate` Moot Court brief | `>= 65%` |
| **Individual Tier 0 Oral Defence** | `20%` | 25-minute air-gapped viva interrogating study validity, statistical tests, ethics boundaries & redesign tradeoffs | `>= 70%` |
| **Weekly Empirical Critiques & Menlo/IRB Ethics Dossier** | `15%` | Weekly pre-seminar critiques + complete Menlo Report / GDPR / EU AI Act Art. 5 ethics submission | Formative + `15%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; satisfies Cross-Track Seminar Pool credit | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Experimental Design & Ethics Rigor** | Airtight preregistered mixed-methods protocol, verified power analysis, counterbalancing, exemplary Menlo/GDPR/AI Act Art. 5 compliance & transparent reporting | Sound experimental protocol and ethics packet with minor limitations in counterbalancing or qualitative coding reliability | Basic usability walkthrough lacking preregistration, power justification, or clear control conditions | Unethical/unapproved human testing, privacy violations, p-hacking, or emotion-recognition tracking |
| **Cognitive & Socio-Technical Analysis** | Deep synthesis of Cranor HITL, Endsley SA, Heuer ACH, Bainbridge automation ironies & CERT insider dynamics; critically evaluates frontier vigilance claims | Accurately applies usable-security frameworks and ACH matrices to diagnose concrete interface and workflow traps | Lists cognitive biases superficially without connecting them to concrete UI mechanisms or architectural controls | Blames "stupid/careless users" or relies solely on punitive phishing-click awareness metrics |
| **Prototype Engineering & Defend Redesign** | Eliminates root-cause failure paths via secure-by-default ergonomics, Herley-calibrated alert budgets & SLSA Source L4 gates; statistically verified A/B gain (or rigorously analyzed null) | Working prototype and evidence-backed redesign addressing key Break-phase failure modes | Patchwork warning banners added on top of unchanged confusing mental models | Prototype non-functional or redesign ignores Break-phase empirical evidence |
| **Moot Court & Tier 0 Oral Defence** | Commands experimental stats, legal frameworks (AI Act Art. 5/50, CRA, Menlo) & anti-hindsight arguments under sharp questioning | Explains experimental methodology, key threats to validity, and ethical guardrails with minor prompting | Hesitates on statistical power, internal vs. external validity, or ACH diagnosticity | Cannot explain own statistical analysis or misstates participant-protection rules |

---

## Oral Defence Question Bank

During the **Tier 0 Individual Oral Defence**, examiners draw from and perturb the following 10 questions:

1. **Whitten & Tygar vs. Herley Paradigm Shift:** *How does Cormac Herley's 2009 externalities thesis complement—and in some cases challenge—Whitten and Tygar's 1999 PGP usability findings? Give a concrete 2031 example where improving UI clarity alone still fails to change user behavior.*
   - *Expected Mastery:* Distinguishes mental-model incomprehension (Whitten & Tygar) from rational rejection of high-friction, low-expected-benefit security advice (Herley); explains why even a crystal-clear frequent permission prompt is rationally clicked through unless aggregate cognitive cost is reduced via secure defaults.
2. **Bainbridge's Ironies of Automation in AI-Assisted SOCs:** *Explain Lisanne Bainbridge's (1983) two central ironies of automation and apply them directly to a SOC deploying an autonomous AI triage agent that handles `95%` of alerts accurately.*
   - *Expected Mastery:* Articulates (1) designers automate the easy tasks leaving humans an arbitrary, complex residue, and (2) passive monitoring erodes manual diagnostic skill needed precisely during the rare `5%` novel/adversarial failures where the AI breaks down.
3. **Endsley's Three Levels of Situation Awareness:** *Define Endsley's (1995) Level 1 (Perception), Level 2 (Comprehension), and Level 3 (Projection) Situation Awareness. Which level collapses first during a quiet-dashboard alert flood, and how do you measure each empirically without relying on self-reported confidence?*
   - *Expected Mastery:* Maps telemetry visibility (L1), cross-event synthesis (L2), and next-stage attack anticipation (L3); cites objective freeze-probe (SAGAT) or task-performance tests rather than subjective ratings confounded by overconfidence.
4. **Heuer's ACH Diagnosticity & Absent Evidence:** *In Heuer's 8-step Analysis of Competing Hypotheses (1999), why is an evidence row that is consistent with ALL hypotheses strictly non-diagnostic, and why must analysts explicitly include rows for expected-but-absent evidence?*
   - *Expected Mastery:* Proves that Popperian refutation separates hypotheses only via inconsistencies; demonstrates how missing forensic logs (e.g., disabled auditd or wiped Windows Event Logs) can strongly falsify benign-accident hypotheses while confirming deliberate tampering.
5. **Critical Evaluation of Synthetic Vigilance Injection:** *Frontier proposals such as Wolffenbuttel (2026) advocate injecting unpredictable, Pareto-scheduled synthetic threat drills ("Hollow Ghosts") to counter cognitive atrophy. Critique both the theoretical promise and two concrete human-factors risks of deploying unannounced synthetic alerts in a live operational SOC.*
   - *Expected Mastery:* Weighs vigilance maintenance and skill retention against alert fatigue, "cry-wolf" trust erosion (degrading response to real incidents), operator burnout, and SIEM baseline poisoning—highlighting why empirical validation and workload circuit breakers are essential before operational adoption.
6. **Developer Security Ergonomics (Acar et al. 2016):** *Why did Acar et al. (IEEE S&P 2016) find that developers using Stack Overflow produced more functional but significantly less secure code than those using official documentation (who in turn wrote more secure but less functional code)—and how does that finding generalize to 2026–2031 LLM coding assistants?*
   - *Expected Mastery:* Connects copy-paste availability bias, functional-over-secure snippet selection, and cognitive offloading directly to LLM code-generation over-trust (where models produce plausible, compiling code that silently omits constant-time or authorization checks).
7. **CERT Insider Threat Dynamics & SLSA v1.2 Source L4:** *Synthesize the empirical socio-technical patterns documented in* The CERT Guide to Insider Threats *(2012) to explain why awareness posters fail against motivated insiders, and connect that directly to SLSA v1.2 Source L3 and Source L4.*
   - *Expected Mastery:* Cites disgruntlement/precipitating events, technical circumvention, and unmonitored single-point privilege; explains why technical controls (`Source L3`) plus mandatory two-party code review (`Source L4`) raise collusion costs structurally.
8. **Menlo Report Principles & Ethical Deception Limits:** *Name the four ethical principles of the Menlo Report (2012). Suppose a student proposes sending unannounced, realistic spear-phishing simulations to unsuspecting university employees to measure click rates. Explain why an ethics board should reject or heavily constrain that design.*
   - *Expected Mastery:* Lists Respect for Persons, Beneficence, Justice, and Respect for Law and Public Interest; identifies lack of informed consent, psychological/reputational harm, institutional liability, and superior non-deceptive laboratory or opt-in prebunking designs.
9. **EU AI Act Art. 5 Prohibition & Experimental Instrumentation:** *Why does EU AI Act Art. 5 prohibit deploying webcam-based facial emotion recognition to measure "operator stress" or "student engagement" during a cybersecurity usability experiment, and what compliant physiological or cognitive instruments should replace it?*
   - *Expected Mastery:* Explains the Art. 5(1)(f) statutory prohibition on emotion-recognition systems in workplace/education contexts (save narrow medical/safety exceptions), alongside the scientific invalidity of facial-affect inference; proposes validated, non-biometric instruments such as NASA-TLX, objective task accuracy/latency, and SAGAT SA probes.
10. **Null Results, Internal vs. External Validity & Perturbation:** *Examiner points to the student's A/B evaluation table: "Your redesigned prototype reduced errors by `12%` with $p = 0.08$ on $N = 18$ M.Sc. students. Can you claim your redesign works for enterprise SOC analysts? What exact threats to validity limit that inference?"*
    - *Expected Mastery:* Identifies underpowered sample size ($p = 0.08$ fails $\alpha = 0.05$; reports confidence interval and effect size instead of spinning "marginally significant"), student-vs-practitioner external validity gap, and short-term laboratory vs. longitudinal habituation effects.

---

## AI Policy

`CHU-6S3` operates under **Tier 0/1 Hybrid Bimodal AI Governance**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly enforced for the **Individual Oral Defence**, Hague-Style Moot Court oral arguments, and core statistical/ethical design proofs—ensuring every graduate personally masters experimental design, cognitive theory, and statistical inference without cognitive offloading.
- **Tier 1 (Force-Multiplier Orchestration with Audit Log):** Permitted during UI prototype construction (`Build`), synthetic non-sensitive task-prompt generation, and visualization scripting (`Defend`), provided students maintain a signed Git provenance history, complete prompt/agent audit log, and manual verification of all statistical code and qualitative themes.
- **Strictly Prohibited AI Uses:** Using LLMs to simulate, fabricate, or augment human-subjects experimental responses ("synthetic participants" presented as real human data) is strictly prohibited and treated as research-data fabrication.
- **EU AI Act Statutory Safeguards:** All lab prototypes and classroom assessments strictly honor **EU AI Act Art. 5** (zero emotion recognition in education or workplace evaluation), **Art. 50** upfront AI disclosure (active August 2, 2026), **Art. 50(2)** synthetic-content provenance marking (active December 2, 2026), human-only final grading, and **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

Human-factors security research involves studying deception, cognitive vulnerabilities, and organizational breakdowns. `CHU-6S3` enforces uncompromising ethical and safety boundaries:

- **Zero Live Phishing or Unconsented Human Manipulation:** Students NEVER conduct live social-engineering campaigns, pretext calls, or unconsented phishing tests against external organizations, campus staff, or non-enrolled individuals. All human-factors studies require pre-execution Menlo Report / IRB approval, informed consent, opt-out rights without academic penalty, and immediate debriefing.
- **Conceptual, Defender-Framed Cognitive Threat Modeling:** When examining social-engineering elicitation mechanics (e.g., conceptual frameworks from Hadnagy 2018 or disinformation susceptibility from van der Linden 2023), instruction remains strictly at the level of cognitive-bias taxonomy, defensive prebunking (inoculation), and interface/architectural hardening—never operational manipulation scripts or coercive pretexting guides.
- **Data Privacy & Dual-Use Governance:** All participant data adheres to strict GDPR minimization and anonymization, the **CHU Adversarial Covenant**, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026; fundamental academic research compliance).

---

## Readings & Resources

### Foundational Usable Security & Cognitive Engineering
1. **Alma Whitten and J. D. Tygar**, *Why Johnny Can't Encrypt: A Usability Evaluation of PGP 5.0*, Proceedings of the 8th USENIX Security Symposium (1999) — [https://www.usenix.org/conference/8th-usenix-security-symposium/why-johnny-cant-encrypt-usability-evaluation-pgp-50](https://www.usenix.org/conference/8th-usenix-security-symposium/why-johnny-cant-encrypt-usability-evaluation-pgp-50).
2. **Cormac Herley**, *So Long, and No Thanks for the Externalities: The Rational Rejection of Security Advice by Users*, Proceedings of the New Security Paradigms Workshop (NSPW 2009), pp. 133–144.
3. **Lorrie Faith Cranor**, *A Framework for Reasoning About the Human in the Loop*, Proceedings of the 1st Conference on Usability, Psychology, and Security (UPSEC 2008, USENIX) — [https://www.usenix.org/conference/upsec-08/framework-reasoning-about-human-loop](https://www.usenix.org/conference/upsec-08/framework-reasoning-about-human-loop).
4. **Yasemin Acar, Michael Backes, Sascha Fahl, Doowon Kim, Michelle L. Mazurek, and Christian Stransky**, *You Get Where You're Looking For: The Impact of Information Sources on Code Security*, Proceedings of the 37th IEEE Symposium on Security and Privacy (IEEE S&P 2016), pp. 289–305.
5. **Lisanne Bainbridge**, *Ironies of Automation*, Automatica, Vol. 19, No. 6 (November 1983), pp. 775–779.
6. **Mica R. Endsley**, *Toward a Theory of Situation Awareness in Dynamic Systems*, Human Factors, Vol. 37, No. 1 (March 1995), pp. 32–64.

### Cognitive Epistemology, Insider Threats & Behavioral Science
7. **Richards J. Heuer, Jr.**, *Psychology of Intelligence Analysis*, Center for the Study of Intelligence, Central Intelligence Agency (1999) — Expectation-driven perception, working-memory limits, accuracy-vs-confidence plateau, 8-step Analysis of Competing Hypotheses (ACH), and hindsight bias.
8. **Dawn M. Cappelli, Andrew P. Moore, and Randall F. Trzeciak**, *The CERT Guide to Insider Threats: How to Prevent, Detect, and Respond to Information Technology Crimes (Theft, Sabotage, Fraud)*, Addison-Wesley Professional (2012) — Empirical socio-technical system-dynamics models of insider sabotage, fraud, and IP theft motivating architectural controls and two-party review.
9. **Bruce Schneier**, *Liars and Outliers: Enabling the Trust that Society Needs to Thrive*, John Wiley & Sons (2012) — Societal trust pressures and human-system incentive limits.
10. **Perry Carpenter**, *Transformational Security Awareness: What Neuroscientists, Storytellers, and Marketers Can Teach Us About Driving Secure Behaviors*, John Wiley & Sons (2019) — Behavioral heuristics, habit formation, and security-culture measurement beyond raw phishing-click rates.
11. **Christopher Hadnagy**, *Social Engineering: The Science of Human Hacking* (2nd ed.), John Wiley & Sons (2018) — Integrated strictly at the conceptual, defender-framed cognitive-bias threat-modeling level.
12. **Sander van der Linden**, *Foolproof: Why Misinformation Infects Our Minds and How to Build Immunity*, W. W. Norton (US) / HarperCollins 4th Estate (UK) (2023) — Empirical behavioral science of disinformation susceptibility and cognitive inoculation (prebunking).
13. **T. Wolffenbuttel**, *Operationalizing Epistemic Bifurcation: The Mathematical, Physical, and Psychological Synthesis of the Universal Sovereign Standard for Safety-Critical Cyber-Kinetic Systems* (Unpublished technical monograph, 2026) — Assigned strictly as a frontier research proposal on the Paradox of Silence, automation bias, and synthetic vigilance injection, critically cross-examined against Bainbridge (1983) and Endsley (1995).

### Human-Subjects Ethics & Regulatory Frameworks
14. **David Dittrich and Erin Kenneally**, *The Menlo Report: Ethical Principles Guiding Information and Communication Technology Research*, U.S. Department of Homeland Security (August 2012) — [https://www.caida.org/publications/papers/2012/menlo_report_actual_formatted/](https://www.caida.org/publications/papers/2012/menlo_report_actual_formatted/).
15. **European Parliament and Council**, *Regulation (EU) 2024/1689 (EU AI Act)* as amended by *Regulation (EU) 2026/1744 (Digital Omnibus on AI)* (Art. 5 emotion-recognition ban, Art. 14 human oversight, Art. 50 transparency), and *Regulation (EU) 2024/2847 (Cyber Resilience Act)*.

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6S3` (`volatile_pct: 14`, strictly `<= 18%`) tracks contemporary human-AI interaction hazards, synthetic-media provenance interfaces, and statutory human-oversight obligations verified as of **`2026-12-29`**:

- **AI-Era Cognitive & Workforce Risk Baselines (`2026-12-29`):** Seminar case studies incorporate **ISC2 2026** workforce telemetry (`58%` citing AI-driven social engineering as the top emerging risk; `51%` observing eroded junior learning pathways and heightened AI-verification load; `64%` facing personal accountability for AI errors) alongside **WEF 2026** cyber-enabled fraud exposure (`73%`).
- **Provenance & Disclosure UX (`C2PA` & `AI Act Art. 50`):** Prototype usability studies evaluate real-world user comprehension of **C2PA 2.2/2.3/2.5** cryptographic provenance badges (emphasizing that C2PA attests origin rather than truth) and **EU AI Act Art. 50 / Art. 50(2)** AI-disclosure and watermark notifications (active August 2 and December 2, 2026).
- **Human-Oversight Conformity & Two-Party Controls:** Experimental governance aligns with **EU AI Act Digital Omnibus (Reg. (EU) 2026/1744)** Annex III high-risk human-oversight conformity (**December 2, 2027**), **Art. 5** prohibition on workplace/educational emotion recognition, and **SLSA v1.2 Source L4 (Two-party review)** socio-technical safeguards.

---

## Diagrams

### Cranor HITL + Endsley Situation Awareness + Heuer ACH Socio-Technical Pipeline

```mermaid
flowchart LR
    ENV["Operational Environment<br/>(Telemetry, API Docs, AI Advice)"] --> ATT["Cranor HITL Gate<br/>Attention Switch & Delivery"]
    ATT --> SA1["Endsley SA Level 1<br/>Perception of Raw Cues"]
    SA1 --> ACH["Heuer 8-Step ACH Scaffold<br/>Diagnosticity & Absent Evidence"]
    ACH --> SA2["Endsley SA Level 2<br/>Comprehension (Refutation)"]
    SA2 --> SA3["Endsley SA Level 3<br/>Near-Future Threat Projection"]
    SA3 --> ACT{"Action Impact<br/>Irreversible / High-Risk?"}
    ACT -- "Low-Risk Routine" --> DEF["Frictionless Secure Default<br/>(Herley Cost Budget Met)"]
    ACT -- "High-Risk / Release" --> L4["SLSA v1.2 Source L4<br/>Two-Party Review + Audit Log"]
```

### Automation-Bias Paradox of Silence vs. Vigilance-Preserving Feedback Architecture

```mermaid
flowchart TB
    subgraph SILENCE["Unmitigated Quiet-Automation Decay"]
        AUTO["95%+ Automated Triage<br/>Prolonged Quiet Dashboard"] --> BIAS["Automation Bias &<br/>Cognitive Skill Atrophy"]
        BIAS --> BLIND["Failure on Rare 5%<br/>Adversarial / Novel Incident"]
    end

    subgraph DESIGN["CHU-6S3 Evidence-Based Human-Factors Architecture"]
        CAL["Calibrated AI Confidence +<br/>Mandatory Ground-Truth Links"] --> SCAFF["ACH Disconfirmation Prompts<br/>& Missing-Log Visibility"]
        SCAFF --> WORK["Workload-Capped Practice<br/>(Validated SA Probes, Zero Art. 5 Affect Tracking)"]
        WORK --> VER["Controlled A/B Telemetry<br/>& Anti-Hindsight Moot Court Audit"]
    end
```
