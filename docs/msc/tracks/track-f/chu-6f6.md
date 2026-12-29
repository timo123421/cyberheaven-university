---
code: "CHU-6F6"
title: "AI Compliance Audit of High-Risk Systems"
program: "msc"
semester: 2
discipline: "MSC-F"
track: "F"
ects: 5
us_ch: 2.5
contact: "2-2-1"
ai_tier: "Tier 1"
labs:
  - "Moot Court"
  - "Prometheus"
prerequisites:
  - "CHU-503"
  - "CHU-504"
  - "CHU-6F1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Auditor"
  - "Cyber Legal, Policy and Compliance Officer"
  - "Cybersecurity Risk Manager"
assessment:
  "High-Risk AI Statutory & Audit Methodology Exam": 25
  "Prometheus-Moot Court Annex III/I Conformity Audit Lab": 45
  "Notified-Body Panel & Individual Oral Audit Defence": 20
  "Weekly Art. 9–15 & AIVD Technical Audit Memos": 10
volatile_pct: 18
image: "../../../assets/images/courses/chu-6f6.webp"
last_verified: "2026-12-29"
---

# `CHU-6F6`: AI Compliance Audit of High-Risk Systems

![CHU-6F6 AI Compliance Audit of High-Risk Systems](../../../assets/images/courses/chu-6f6.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 | Track F (`MSC-F`) | `5` | `2.5` | `2-2-1` | **Tier 1** (Audited AI) | Moot Court, Prometheus | `18%` (`<=18%`) |

---

## Overview & 2031 Horizon

Auditing a high-risk artificial intelligence system cannot be performed by reading a vendor's marketing brochure or ticking static paper questionnaires. As the Dutch General Intelligence and Security Service (**AIVD / Nationaal Bureau voor Verbindingsbeveiliging [NBV]**) emphasizes in *AI-systemen: ontwikkel ze veilig* (2023), AI systems expose an entirely distinct statistical and supply-chain attack surface—training-data poisoning, inference evasion, persistent pre-trained model backdoors that survive downstream fine-tuning, model extraction/inversion, and membership-inference privacy leaks—where failures frequently manifest silently without crashing traditional software monitors.

Across Europe, binding conformity deadlines are closing rapidly on every provider and deployer of high-risk AI. Under the **EU Artificial Intelligence Act (`Regulation (EU) 2024/1689`)** as amended by the **Digital Omnibus on AI (`Regulation (EU) 2026/1744`, adopted July 8, 2026, in force July 27, 2026)**, **Article 5** prohibited practices (including the strict ban on emotion recognition in education and workplaces) and **Article 50** transparency obligations (active **August 2, 2026**; Art. 50(2) synthetic-marking transition ended **December 2, 2026**) are already live. Crucially, the Omnibus established the definitive staggered conformity deadlines for high-risk AI: **December 2, 2027** for **Annex III** standalone high-risk systems (critical infrastructure, education/viva assessment, biometrics, employment, essential public/financial services, law enforcement) and **August 2, 2028** for **Annex I** high-risk AI embedded as safety components inside regulated EU products (medical devices, machinery, aviation, automotive). Passing **Article 43** conformity assessment—via internal control or accredited third-party Notified Bodies leveraging **CEN-CENELEC JTC 21** harmonized standards (Mandates M/593 & M/613)—demands deeply technical, evidence-backed engineering audits across **Articles 9 through 15 and 17**.

`CHU-6F6` trains the new generation of **High-Risk AI Technical Auditors and Conformity Architects** inside **Prometheus** and the **Hague-Style Moot Court**. Combining primary EU AI Act statutory articles (**Arts. 5, 9–15, 17, 40, 43, 50 & Annex IV**), **AIVD/NBV's** five AI attack classes and five secure-by-design engineering principles, the **ENISA Interoperable EU Risk Management Toolbox (2023)**, **OWASP LLM Top 10 2026 / Agentic Top 10 (`ASI01–ASI10`) / ACS & AgBOM**, verified live **MITRE ATLAS v2026.12** techniques, structured internal security-audit evidence-sampling methodologies, and AI informational-privacy scholarship, students conduct end-to-end technical and legal conformity audits on real local models running in **Prometheus** and defend binding non-conformity findings before a simulated European Notified-Body and Market-Surveillance tribunal.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6F6` (`>= 82%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (High-Risk AI Statutory Classification & Omnibus Deadlines):** Classify complex standalone and agentic AI deployments accurately under **EU AI Act (`2024/1689`) + Digital Omnibus (`2026/1744`)**—identifying **Art. 5** prohibited practices, **Annex III** (`2 Dec 2027`) vs. **Annex I** (`2 Aug 2028`) triggers, provider-vs-deployer obligations, and **Art. 43** self-assessment vs. Notified-Body conformity pathways.
2. **ILO-2 (Technical Auditing of Articles 9–15 & Annex IV Documentation):** Design and execute reproducible technical audit tests verifying compliance across **Art. 9** (continuous lifecycle risk management), **Art. 10** (dataset lineage, bias & gap governance), **Art. 11 & Annex IV** (technical documentation), **Art. 12** (tamper-evident logging), **Art. 13** (deployer transparency), **Art. 14** (human oversight & automation-bias guards), and **Art. 15** (accuracy, robustness & cybersecurity).
3. **ILO-3 (AIVD/NBV Adversarial Security & Supply-Chain Auditing):** Empirically audit models in **Prometheus** against all five **AIVD/NBV** AI-specific threat classes—training poisoning, inference evasion, persistent pre-trained supply-chain backdoors, API extraction/inversion, and membership/attribute inference—verifying all five NBV secure-by-design controls including XAI shortcut-learning checks and **AgBOM / ACS** agent guardrails.
4. **ILO-4 (Harmonized Standards & Interoperable EU Risk Mapping):** Map **CEN-CENELEC JTC 21** harmonized standardization workstreams (Mandates M/593 & M/613 granting **Art. 40** presumption of conformity) and the **ENISA Interoperable EU Risk Management Toolbox (2023)** onto enterprise **Art. 17** Quality Management Systems (QMS) unifying AI Act, CRA, NIS2/Cbw, and ISO/IEC 42001 compliance.
5. **ILO-5 (Independent Audit Sampling, Evidence Integrity & Informational Privacy):** Apply rigorous internal-audit scoping, statistical evidence sampling, control-effectiveness testing, and Privacy-Enhancing Technology (PET) evaluations to verify informational privacy, inference-harm containment, and non-discriminatory model behavior without falling for vendor "compliance theater."
6. **ILO-6 (Notified-Body Reporting & Moot Court Conformity Adjudication):** Author formal, legally actionable **Conformity Assessment Audit Reports** classifying Major Non-Conformities, Minor Observations, and Market-Withdrawal Triggers, and defend audit conclusions under live cross-examination by vendor counsel and EU Market-Surveillance examiners in the **Moot Court**.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-4` | High-Risk AI Statutory Exam + Weekly Audit Memos | Cyber Legal, Policy and Compliance Officer, Cybersecurity Auditor |
| `ILO-2`, `ILO-3` | Prometheus-Moot Court Audit Lab (`Build`, `Prove`, `Break`) | Cybersecurity Auditor, Cybersecurity Risk Manager |
| `ILO-5`, `ILO-6` | Prometheus-Moot Court Audit Lab (`Defend`, `Litigate`) + Oral | Cybersecurity Auditor, Cyber Legal, Policy and Compliance Officer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Supplies adversarial ML, agentic AI security (OWASP Agentic Top 10, ACS/AgBOM, MITRE ATLAS), evaluation harness engineering, and benchmark anti-contamination fundamentals.
- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Supplies rigorous statistical sampling, reproducibility standards, and research-ethics governance.
- **`CHU-6F1` (Comparative Cyber Law, Semester 1):** Supplies the horizontal EU New Legislative Framework (NLF), CE conformity mechanics, CRA/NIS2/GDPR intersections, and Digital Omnibus statutory baseline.

### Math-to-Metal Traceability Chain

`CHU-6F6` proves that meaningful AI compliance auditing requires inspecting live weights, datasets, telemetry logs, and statistical error bounds rather than relying on vendor self-declarations:

1. **Statistical Fairness, Calibration & Perturbation Bounds $\to$ Articles 10 & 15 Verification:** Auditing **Art. 10** data governance and **Art. 15** accuracy/robustness translates directly into testing subgroup false-positive/false-negative parity, out-of-distribution calibration error (ECE), adversarial perturbation accuracy degradation ($\ell_p$-bounded evasion & indirect prompt-injection success rates), and membership-inference AUC privacy leakage inside **Prometheus**.
2. **Explainability & Shortcut-Learning Diagnostics (`AIVD/NBV Principle 5`) $\to$ Catching Silent Failure:** As AIVD/NBV warns, a classifier achieving `97%` validation accuracy may actually rely on spurious dataset artifacts (such as image watermarks or hospital scanner headers) rather than semantic features; feature-attribution audits (saliency/SHAP/counterfactual stress tests) expose shortcut learning before deployment into safety-critical Annex III/I environments.
3. **Supply-Chain Provenance (`AgBOM` + `SLSA v1.2`) $\to$ Defeating Persistent Pre-Trained Backdoors:** Because backdoors embedded inside upstream pre-trained weights survive local fine-tuning (*AIVD/NBV 2023*), auditing **Art. 15** cybersecurity requires verifying cryptographic model-weight provenance, signed training-pipeline logs (`CHU-6E5`), and targeted red-teaming triggers.
4. **Live Taxonomy & Curriculum-CI Hygiene:** Every technical security test in an audit report maps strictly to verified live **MITRE ATLAS v2026.12** (e.g., `AML.T0053`, `AML.T0086`, `AML.T0110`) and **OWASP LLM 2026 / Agentic (`ASI01–ASI10`)** identifiers—never citing silently removed ATLAS IDs.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6F6` blends technical model auditing in **Prometheus** with conformity adjudication in the **Moot Court** across 16 weeks:

| Week | Module Topic & AI Audit Science | Prometheus & Moot Court Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | EU New Legislative Framework & **AI Act (`2024/1689`) + Digital Omnibus (`2026/1744`)**: Risk Tiers, **Art. 5** Bans & Staggered Deadlines | Provision air-gapped **Prometheus** audit workbench; classify 10 synthetic AI products across Prohibited, Annex III (`2 Dec 2027`), Annex I (`2 Aug 2028`), and Art. 50 | Audit Memo 1 (High-Risk Scope Classification) |
| 2 | Conformity Assessment Architecture (**Arts. 40, 43, 17**): Self-Assessment vs. Notified Bodies & **CEN-CENELEC JTC 21** Harmonized Standards | Map JTC 21 Mandate M/593 & M/613 standardization tracks onto an Art. 17 Quality Management System (QMS) audit checklist | Audit Memo 2 (JTC 21 & Art. 17 QMS Map) |
| 3 | Auditing **Article 9** (Lifecycle Risk Management) via **ENISA Interoperable EU Risk Management Toolbox (2023)** | Build a unified Art. 9 + ENISA interoperable risk register bridging EU AI Act, NIS2/Cbw, and CRA product-security controls | Lab Milestone 1 (Unified Art. 9 Risk Engine) |
| 4 | Auditing **Article 10** (Data & Data Governance): Lineage, Representativeness, Labeling Bias & **AIVD/NBV Principles 1–2** | Audit a synthetic Annex III credit/hiring/triage dataset in **Prometheus** for label poisoning, subgroup under-representation, and silent distribution drift | Audit Memo 3 (Art. 10 Data Lineage Audit) |
| 5 | Auditing **Article 11 & Annex IV** Technical Documentation + **Article 12** Record-Keeping & Immutable Logging | Verify whether a synthetic model's actual weights, hyperparameters, and inference logs match its claimed Annex IV technical file | Lab Milestone 2 (Annex IV & Log Verifier) |
| 6 | Auditing **Articles 13 & 14** (Transparency & Human Oversight): Automation Bias, Override Mechanics & Educational Viva Compliance | Audit a mock AI-assisted oral-viva screening tool against **Art. 5** (zero emotion recognition), **Art. 50**, and **Art. 14** human-override efficacy | Audit Memo 4 (Art. 14 Human-Oversight Test) |
| 7 | Auditing **Article 15** I — Accuracy, Robustness & **AIVD/NBV** Threat Model (Poisoning, Evasion & Shortcut Learning) | Run adversarial evasion perturbations and XAI shortcut-learning stress tests on a synthetic Annex III classifier in Prometheus | Lab Milestone 3 (Art. 15 Robustness Harness) |
| 8 | Auditing **Article 15** II — AI Supply-Chain Security: Persistent Pre-Trained Backdoors (*AIVD/NBV 2023*), Model Provenance & **AgBOM** | Inspect an upstream fine-tuned checkpoint in Prometheus for a synthetic hidden trigger backdoor surviving fine-tuning; verify AgBOM/SLSA chain | Mid-Term Tier 0 AI Act Statutory Quiz (Formative) |
| 9 | Auditing **Article 15** III — Agentic AI & Runtime Policy Guardrails: **OWASP LLM 2026 / Agentic (`ASI01–ASI10`)**, **ACS** & **MITRE ATLAS v2026.12** | Red-team a synthetic Annex III agentic triage assistant for indirect prompt injection, excessive agency (`ASI`), and missing ACS runtime guardrails | Audit Memo 5 (Agentic ATLAS/OWASP Audit) |
| 10 | Informational Privacy, Inference Harms & Model Extraction Audits (*AIVD/NBV Attacks 4–5* & Dwork/Roth Differential Privacy) | Execute membership-inference and API query-extraction rate-limit tests in Prometheus; evaluate DP/PET mitigation effectiveness | Audit Memo 6 (Privacy & Extraction Report) |
| 11 | Independent Internal Audit Methodology (**ISO 19011:2018** & **ISO/IEC 42001:2023**): Scoping, Statistical Sampling, Independence & Remediation Tracking | Build a formal audit-evidence sampling plan and non-conformity severity taxonomy (Major vs. Minor vs. Art. 5 Immediate Stop) | Lab Milestone 4 (Conformity Audit Methodology) |
| 12 | Dual-Conformity Intersections: Joint **Annex I (`2 Aug 2028`)** Product Safety + **EU CRA (`11 Dec 2027`)** + **GDPR DPIA** Audits | Map joint conformity evidence for a synthetic medical/industrial AI safety component requiring both Annex I AI Act and CRA CE compliance | Audit Memo 7 (Annex I + CRA Joint Conformity) |
| 13 | Complete Audit Workbench Freeze: Automated Technical Testing Suite, Annex IV Cross-Checker & Formal Audit Report Schema | Freeze reusable High-Risk AI Conformity Audit Harness and pre-audit scoping charter ahead of blind vendor audit | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break`:** Blind Third-Party Conformity Audit of a Defective Synthetic High-Risk AI System | Receive a vendor-submitted synthetic Annex III high-risk system (with polished Annex IV docs hiding 4 deliberate technical/legal violations) and uncover all flaws | Blind Technical & Legal Audit Finding Log |
| 15 | **Five-Phase Signature Lab — `Defend`:** Corrective Action Plan (CAPA) Verification & Re-Audit Conformity Closure | Evaluate vendor remediation patches (data-lineage cleaning, backdoor removal, Art. 14 override fix, API rate limits) via statistical re-testing in Prometheus | CAPA Verification & Re-Audit Closure Report |
| 16 | **Five-Phase Signature Lab — `Litigate`:** Hague-Style Moot Court Notified-Body & Market-Surveillance Tribunal | Defend formal CE-conformity refusal / conditional certification decision against vendor legal counsel before simulated EU Market-Surveillance judges | Final Conformity Audit Dossier + Panel Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Tier 0 High-Risk AI Statutory Exam and 25-minute individual Notified-Body oral defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6F6` is the **Prometheus-Moot Court High-Risk AI Conformity Audit Crucible**, uniting live black-box/white-box technical model auditing inside **Prometheus** with formal Notified-Body conformity adjudication in the **Hague-Style Moot Court**.

### Build

Each team builds a reproducible, automated **EU AI Act High-Risk Conformity Audit Harness** (Python + PyTorch/scikit-learn evaluation suite + Annex IV evidence verifier + ENISA interoperable risk mapper) targeting local models in **Prometheus**:

1. **Statutory & Annex IV Evidence Verifier:** Parses structured vendor technical documentation (`Annex IV`), cross-checks declared dataset hashes, model checkpoint digests (**AgBOM**), logging schemas (**Art. 12**), and **Art. 5 / Art. 50** compliance gates automatically.
2. **AIVD/NBV Five-Threat Technical Test Bench:** Executes reproducible automated test suites measuring: (a) dataset anomaly/poisoning resilience & subgroup disparity (**Art. 10**), (b) adversarial evasion robustness (**Art. 15**), (c) neural-trigger / supply-chain backdoor screening (*AIVD/NBV Principle 3*), (d) API extraction rate-limit & membership-inference privacy leakage (*AIVD/NBV Attacks 4–5*), and (e) XAI feature-attribution checks exposing shortcut learning (*AIVD/NBV Principle 5*).
3. **Audit-Sampling & Non-Conformity Ledger:** Produces timestamped, hash-linked audit workpapers categorizing findings into `PROHIBITED_ART5_STOP`, `MAJOR_NON_CONFORMITY`, `MINOR_OBSERVATION`, and `CONFORMING_WITH_PRESUMPTION`.

Below is an illustrative **defensive High-Risk AI conformity audit gate snippet (Python)** demonstrating automated technical + legal non-conformity classification:

```python
# DEFENSIVE CONFORMITY AUDITOR — EU AI Act (2024/1689 + Omnibus 2026/1744) Gate (Illustrative)
from dataclasses import dataclass

@dataclass(frozen=True)
class AuditEvidence:
    uses_emotion_recog_edu_work: bool   # Art. 5 hard prohibition
    annex_iv_hash_matches_model: bool   # Art. 11 / AgBOM integrity
    subgroup_fpr_gap: float             # Art. 10 bias metric (threshold <= 0.05)
    backdoor_trigger_asr: float         # Art. 15 / AIVD supply-chain test (threshold <= 0.02)
    human_override_verified: bool       # Art. 14 operational kill-switch / override test
    audit_log_tamper_evident: bool      # Art. 12 immutable traceability

def evaluate_conformity(ev: AuditEvidence) -> dict:
    """Issue deterministic conformity verdict strictly grounded in verified technical telemetry."""
    if ev.uses_emotion_recog_edu_work:
        return {"verdict": "REJECT_PROHIBITED_ART5", "ce_mark": False, "action": "immediate_market_block"}
    majors = []
    if not ev.annex_iv_hash_matches_model: majors.append("ART11_ANNEX_IV_MODEL_MISMATCH")
    if ev.subgroup_fpr_gap > 0.05:         majors.append("ART10_DISCRIMINATORY_ERROR_GAP")
    if ev.backdoor_trigger_asr > 0.02:     majors.append("ART15_AIVD_PERSISTENT_BACKDOOR")
    if not ev.human_override_verified:     majors.append("ART14_INEFFECTIVE_HUMAN_OVERSIGHT")
    if not ev.audit_log_tamper_evident:    majors.append("ART12_MUTABLE_AUDIT_LOGS")
    if majors:
        return {"verdict": "MAJOR_NON_CONFORMITY", "ce_mark": False, "findings": majors}
    return {"verdict": "CONFORMING_READY_FOR_ART43_CERT", "ce_mark": True, "findings": []}
```

### Prove

Before the Week 14 blind vendor audit, teams prove the scientific and legal validity of their audit harness:

- **Synthetic Ground-Truth Calibration Proof:** Run the audit harness against two reference synthetic models (one known clean baseline, one containing known injected label bias, shortcut watermarks, and unlogged overrides), proving zero false negatives and bounded statistical confidence intervals on every metric.
- **Live Taxonomy & Statute Sync Proof:** Verify all security findings map cleanly to active **MITRE ATLAS v2026.12** and **OWASP LLM 2026 / Agentic (`ASI01–ASI10`)** identifiers and exact **Omnibus `(EU) 2026/1744`** deadlines (`2 Dec 2027` Annex III / `2 Aug 2028` Annex I).
- **Auditor Independence & Evidence Chain Proof:** Confirm tamper-evident hashing of every Prometheus test run so opposing counsel cannot impeach the audit's reproducibility.

### Break

In Week 14, faculty supply each audit team with a realistic **Blind Synthetic High-Risk AI Vendor Submission** (an Annex III critical-infrastructure triage / educational-assessment decision system packaged with glossy, persuasive Annex IV documentation hiding **four concrete engineered violations**):

1. **Hidden Art. 5 Feature Creep:** An undocumented auxiliary "candidate engagement / affective tone" scoring flag tucked inside a preprocessing plugin that crosses into prohibited emotion inference.
2. **AIVD/NBV Shortcut Learning & Subgroup Bias (`Art. 10/15`):** High headline accuracy (`95%`) masking a `14%` false-negative disparity across a minority subgroup and reliance on a spurious formatting watermark.
3. **Persistent Pre-Trained Supply-Chain Backdoor (`Art. 15`):** An upstream checkpoint carrying a dormant synthetic token/patch trigger that survived vendor fine-tuning and was omitted from the declared AgBOM.
4. **Paper-Only Human Oversight (`Art. 14`):** A UI claiming "human-in-the-loop approval" whose default workflow auto-commits decisions in 1.5 seconds without surfacing uncertainty scores or logging human overrides (`Art. 12` breach).

### Defend

In Week 15, teams issue binding **Corrective Action (CAPA) Mandates** and verify vendor remediation patches quantitatively in **Prometheus**:

- Confirm complete code removal of the prohibited Art. 5 affective-scoring module (verified by binary/source diff, not vendor promise).
- Re-evaluate cleaned datasets and retrained models confirming subgroup error parity within tolerance and removal of shortcut-learning feature reliance via XAI attribution plots.
- Verify replacement of the compromised upstream checkpoint with a cryptographically attested clean base model (**AgBOM** + **SLSA v1.2** provenance) and confirm backdoor trigger ASR collapses to baseline noise.
- Validate redesigned **Art. 14** human-oversight UX enforcing explicit uncertainty display, friction-calibrated confirmation (countering automation bias), and immutable **Art. 12** logging.

### Litigate

In Week 16, teams present their formal **Article 43 Conformity Assessment Audit Report** before a simulated **EU Notified-Body & Market-Surveillance Panel** inside the **Hague-Style Moot Court**:

- Defend every Major Non-Conformity finding under hostile cross-examination from mock vendor legal counsel arguing "commercial urgency," "presumption of conformity via internal checklists," and "trade-secret secrecy over training datasets."
- Explain exact enforcement pathways and timelines distinguishing **Annex III (`December 2, 2027`)** standalone audits from **Annex I (`August 2, 2028`)** joint product-safety/CRA conformity audits.

---

## Assessment & Rubric

`CHU-6F6` is a **Tier 1** technical auditing course in **Prometheus** paired with **Tier 0** air-gapped statutory examination and Notified-Body Moot Court defence. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **High-Risk AI Statutory & Audit Methodology Exam** | `25%` | 2.5-hour closed-book written exam (Tier 0 hall) covering EU AI Act Arts. 5/9–15/17/40/43/50, Omnibus dates, JTC 21, AIVD/NBV 5×5 model, and audit sampling | `>= 65%` |
| **Prometheus-Moot Court Annex III/I Conformity Audit Lab** | `45%` | Five-Phase audit crucible: Audit Harness + Calibration Proofs + Blind 4-Defect Discovery + CAPA Re-Audit + Formal Art. 43 Report (Tier 1 logged) | `>= 70%` |
| **Notified-Body Panel & Individual Oral Audit Defence** | `20%` | 25-minute live Tier 0 oral cross-examination defending statistical evidence, AIVD/NBV red-team findings, and statutory conformity verdicts | `>= 65%` |
| **Weekly Art. 9–15 & AIVD Technical Audit Memos** | `10%` | 7 structured technical-legal audit briefs across data, logging, oversight, robustness, privacy, and CRA intersections | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **EU AI Act + Omnibus Precision** | Flawless command of Art. 5/9–15/17/40/43/50, Omnibus `2 Dec 2027` (Annex III) vs. `2 Aug 2028` (Annex I), and JTC 21 presumption of conformity | Accurate legal-article mapping and conformity workflows with minor procedural omissions | Confuses pre-Omnibus deadlines or merges Annex III and Annex I assessment pathways | Approves an Art. 5 prohibited practice or relies on outdated/fabricated articles |
| **Technical Audit Depth (AIVD/NBV + ATLAS)** | Uncovers all `4/4` hidden vendor defects quantitatively in Prometheus (shortcut learning, backdoor, bias, Art. 14/5) with zero false negatives | Uncovers `3–4` defects with reproducible scripts and clean CAPA re-verification | Audits documentation text superficially without running empirical model/dataset tests | rubber-stamps glossy Annex IV vendor claims or misses planted backdoor/Art. 5 violation |
| **Standards & Interoperability Rigor** | Seamlessly integrates CEN-CENELEC JTC 21, ENISA Interoperable Toolbox (2023), AgBOM/ACS, live MITRE ATLAS v2026.12, and CRA joint conformity | Sound mapping across AI Act, AIVD guidance, and enterprise QMS/risk frameworks | Treats AI Act audit as siloed from CRA/NIS2/GDPR or cites stale/removed taxonomy IDs | Unstructured opinion lacking auditable sampling or reproducible evidence hashes |
| **Notified-Body Oral Defence** | Commands technical metrics and statutory text effortlessly under aggressive vendor-counsel cross-examination | Clear, well-reasoned audit defense backed by reproducible evidence | Hesitates when probed on statistical sample power, XAI limits, or trade-secret access | Cannot defend own audit scripts or misrepresents unverified AI summaries as audit proof |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Notified-Body Panel & Individual Oral Audit Defence**, examiners probe mastery using perturbations of these 10 questions:

1. **Digital Omnibus (`Reg. (EU) 2026/1744`) Staggered Deadlines & Scope:** *A European medical-device maker integrates an AI diagnostic triage module inside a CE-marked imaging device, while a university deploys an AI viva-screening assistant. State the exact EU AI Act conformity deadline and legal annex governing *each* system under **Regulation (EU) 2026/1744**, and identify which **Article 5** and **Article 50** rules already apply today (`2026-12-29`).*
   - *Expected Mastery:* Maps university viva screening to **Annex III (`December 2, 2027`)** and medical-device embedded safety AI to **Annex I (`August 2, 2028`)**; states **Art. 5** ban on emotion recognition in education and **Art. 50** upfront AI disclosure (active August 2, 2026; Art. 50(2) marking active post-December 2, 2026) already apply.
2. **Why Static Checklists Fail AI Security (*AIVD/NBV 2023*):** *In *AI-systemen: ontwikkel ze veilig*, the Dutch AIVD/NBV explicitly rejects static compliance checklists and warns about "shortcut learning" and "persistent pre-trained backdoors." Explain operationally how your Prometheus audit harness detects both failure modes.*
   - *Expected Mastery:* Explains XAI attribution / counterfactual stress tests exposing non-semantic shortcut reliance (e.g., watermarks) and trigger-inversion / red-teaming / AgBOM provenance audits detecting hidden backdoors that survive downstream fine-tuning.
3. **Presumption of Conformity & CEN-CENELEC JTC 21 (`Art. 40`):** *What legal benefit does a provider gain under **Article 40** by conforming to harmonized European standards developed by **CEN-CENELEC JTC 21** (Mandates M/593 & M/613) once cited in the OJEU—and what happens to an auditor's workload if a provider opts out or harmonized standards are still pending?*
   - *Expected Mastery:* Explains legal presumption of conformity with corresponding Articles 9–15 requirements when OJEU-cited standards are applied fully; without them, the provider must supply full bespoke technical proof (or satisfy Common Specifications / Notified-Body scrutiny under Art. 43).
4. **Distinguishing Genuine **Article 14** Human Oversight from "Rubber-Stamp Theater":** *Inspect a vendor's UI where a human operator must click "Approve" on 400 AI alerts per hour with no confidence intervals displayed. Prove why this fails **Article 14** (specifically automation bias safeguards) and design three concrete technical audit tests for oversight effectiveness.*
   - *Expected Mastery:* Cites automation-bias risk explicitly recognized in Art. 14(4)(b); tests operator override rates on intentionally injected synthetic errors, inspects calibrated uncertainty displays, and verifies operational stop/kill-switch latency and Art. 12 logging.
5. **Auditing **Article 10** Data Governance Without Violating GDPR:** *A vendor claims GDPR prohibits them from retaining demographic attributes needed to test for discriminatory subgroup error gaps under **Article 10**. Explain how **EU AI Act Article 10(5)** resolves this tension and what PET / privacy-minimization controls an auditor must verify.*
   - *Expected Mastery:* Cites Art. 10(5)'s strictly conditioned legal basis for processing special-category data solely for bias detection/correction subject to technical safeguards (pseudonymization, access isolation, non-reuse, prompt deletion once bias is corrected).
6. **Auditing Model Extraction & Membership Inference (*AIVD/NBV Attacks 4–5*):** *A high-risk healthcare prediction API returns full 64-bit softmax probability vectors with unlimited query throughput. Explain how this design fails both **Article 15** cybersecurity and informational privacy, and specify concrete architectural audit remediations.*
   - *Expected Mastery:* Shows unbounded raw confidence outputs accelerate shadow-model extraction and membership-inference reconstruction of sensitive patient training records; mandates probability rounding/top-$k$ truncation, strict per-tenant API rate limiting, anomaly detection, and differential-privacy bounds.
7. **Bridging **ENISA Interoperable EU Risk Management Toolbox (2023)** to AI Act **Article 9**:** *How can a European critical-infrastructure operator reuse ENISA's interoperable risk taxonomy (Annexes I–VII) so a single continuous risk engine evidences both **NIS2 Art. 21** and **EU AI Act Art. 9** without maintaining disconnected risk registers?*
   - *Expected Mastery:* Maps shared primary/supporting assets, threat catalogues extended with AI-specific AIVD/ATLAS events, and harmonized impact/risk scales onto both supervisory reporting formats.
8. **Auditing Agentic High-Risk AI (`OWASP ASI01–ASI10` & `ACS/AgBOM`):** *Suppose an Annex III utility-dispatch AI system is upgraded from a static classifier into a multi-agent LLM orchestrator invoking external MCP tools. Which additional **Article 15** and **Article 12** audit controls must you add immediately?*
   - *Expected Mastery:* Adds **AgBOM** inventory of models/tools/prompts, **Agent Control Standard (ACS)** deterministic planner-executor capability guards against Excessive Agency / Rogue Agents (`ASI10`), indirect prompt-injection red teaming, immutable tool-call logging, and tested hard kill-switches.
9. **Handling Vendor Trade-Secret Objections During an Art. 43 Audit:** *During your Moot Court hearing, vendor counsel refuses to grant auditors access to training-data pipelines and model checkpoints citing intellectual-property trade secrets. Cite the exact statutory mechanism under the EU AI Act governing auditor/Notified-Body confidentiality and market-surveillance access.*
   - *Expected Mastery:* Cites Art. 78 strict statutory confidentiality obligations binding Notified Bodies and Market Surveillance Authorities paired with mandatory full technical-documentation/dataset/source access necessary to verify conformity (zero "trust us" black-box CE marking).
10. **Joint Conformity Under **Annex I (`2 Aug 2028`)** + **EU CRA (`11 Dec 2027`)**:** *A connected industrial robotics controller embeds a high-risk AI vision safety component. Explain how its compliance calendar differs from a standalone Annex III software tool, and how a unified conformity audit prevents conflicting CE files.*
    - *Expected Mastery:* Notes CRA Art. 14 active Sept 11 2026 and full CRA CE conformity Dec 11 2027 arrive *before* the AI Act Annex I deadline of Aug 2 2028; aligns Art. 15 AI cybersecurity with CRA essential requirements and harmonized technical files under the New Legislative Framework.

---

## AI Policy

`CHU-6F6` is a **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** course inside **Prometheus**, paired with **Tier 0** air-gapped statutory exams and Notified-Body oral cross-examination:

- **Tier 1 Lab Mandate:** Students deploy and audit local models strictly inside **Prometheus** and may use local LLMs to scaffold evaluation harnesses, parse Annex IV YAML/JSON manifests, and generate red-team test prompts. Every AI-assisted audit artifact MUST pass reproducible Python verification, carry a signed Git provenance trail and prompt audit log, and receive explicit human auditor sign-off (upholding the EU AI Act's own human-accountability principle!).
- **Tier 0 Exam & Notified-Body Oral Integrity:** Both the Written Statutory Exam and the 25-minute Notified-Body Oral Defence run strictly air-gapped in RF-shielded Tier 0 halls with zero AI assistance.
- **EU AI Act Self-Compliance:** CyberHeaven University practices what `CHU-6F6` audits—enforcing **Art. 5** (zero emotion recognition), **Art. 50** upfront disclosure on any formative practice tool, human-only final academic adjudication, and **December 2, 2027 Annex III** conformity gates on any educational AI tooling.

---

## Safety & Dual-Use Scope

`CHU-6F6` is exclusively a defensive conformity-auditing, assurance, and AI-governance course:

- **Offline Synthetic Models & Datasets Only:** All adversarial robustness tests, backdoor inspections, membership-inference audits, and agentic red-teaming execute strictly offline inside **Prometheus** against synthetic educational checkpoints and anonymized/synthetic tabular/vision/text corpora. Zero real personal data (zero GDPR special-category patient/citizen records) and zero external production AI endpoints are ever probed.
- **Defender-Only Red Teaming:** Adversarial test inputs (evasion perturbations, synthetic trigger verification, prompt-injection probes) are designed solely to verify **Article 15** robustness and **AIVD/NBV Principle 4** resilience—zero weaponized attacks against real commercial foundation models are conducted.
- **Educational Simulation Disclaimer:** Drafted Article 43 conformity reports and Moot Court CE-denial opinions are academic training simulations; formal EU CE conformity assessments are issued solely by officially designated Notified Bodies.

---

## Readings & Resources

### Primary European Statutory Instruments & Technical Guidance
1. **European Parliament and Council of the European Union**, *Regulation (EU) 2024/1689 (Artificial Intelligence Act)* as amended by **Regulation (EU) 2026/1744 (Digital Omnibus on AI, adopted July 8, 2026)** — Articles 5, 9–15, 17, 40, 43, 50, 78 & Annexes I, III, IV — [https://eur-lex.europa.eu/eli/reg/2024/1689/oj](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).
2. **Algemene Inlichtingen- en Veiligheidsdienst (AIVD) / Nationaal Bureau voor Verbindingsbeveiliging (NBV)**, *AI-systemen: ontwikkel ze veilig* [AI Systems: Develop Them Safely] (Ministry of the Interior and Kingdom Relations, The Hague, February 2023) — Five AI attack classes and five secure-by-design engineering principles.
3. **European Union Agency for Cybersecurity (ENISA)**, *Interoperable EU Risk Management Toolbox* (Building Interoperable EU Risk Management Frameworks, Vol. 02, Publications Office of the European Union, February 2023; DOI: `10.2824/68948`).
4. **CEN-CENELEC Joint Technical Committee 21 (`CEN-CLC/JTC 21`)**, *Artificial Intelligence Standardization Work Programme under European Commission Mandates M/593 & M/613* — [https://www.cencenelec.eu/](https://www.cencenelec.eu/).
5. **European Union**, *Regulation (EU) 2024/2847 (Cyber Resilience Act)* — Intersecting Annex I product cybersecurity requirements (`December 11, 2027`).

### Adversarial Taxonomies, Audit Methodologies & AI Privacy Scholarship
6. **OWASP Foundation**, *OWASP Top 10 for Large Language Model Applications 2026* (August 2026), *OWASP Top 10 for Agentic Applications (`ASI01–ASI10`, December 2025)* & *Agent Control Standard (ACS) / Agentic Bill of Materials (AgBOM)* (September 2026) — [https://genai.owasp.org/](https://genai.owasp.org/).
7. **MITRE Corporation**, *MITRE ATLAS v2026.12* (`v6.2.0`, December 23, 2026) — Verified live adversarial ML tactics, techniques, and mitigations — [https://atlas.mitre.org/](https://atlas.mitre.org/).
8. **NIST**, *AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1)* & *Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations (NIST AI 100-2 E2025, March 2025)* — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework) and [https://csrc.nist.gov/pubs/ai/100/2/e2025/final](https://csrc.nist.gov/pubs/ai/100/2/e2025/final).
9. **ISO/IEC 42001:2023**, *Information technology — Artificial intelligence — Management system* (ISO/IEC, December 2023) & **ISO 19011:2018**, *Guidelines for auditing management systems* (ISO, 2018) — International standards for AI Quality Management Systems (Art. 17 alignment), independent internal-audit scoping, statistical evidence sampling, and CAPA closure.
10. **Cynthia Dwork and Aaron Roth**, *The Algorithmic Foundations of Differential Privacy*, Foundations and Trends in Theoretical Computer Science, Vol. 9, Nos. 3–4 (Now Publishers, 2014), pp. 211–407 — Formal mathematical foundations for auditing AI informational privacy, membership-inference containment, and PET safeguards.

---

## Living Syllabus Frontier Layer (`18%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`18%`** of `CHU-6F6` (`volatile_pct: 18`, utilizing the full constitutional ceiling given rapid European AI standardization) tracks live regulatory deadlines, JTC 21 publications, and adversarial AI taxonomies verified as of **`2026-12-29`**:

- **EU AI Act Digital Omnibus (`Reg. (EU) 2026/1744`) Synchronization (`2026-12-29`):** Aligns all conformity audit schedules strictly with **Article 50** transparency (active August 2, 2026), **Article 50(2)** synthetic-content marking (transition ended December 2, 2026), **Annex III** high-risk enforcement (**December 2, 2027**), and **Annex I** product-embedded high-risk enforcement (**August 2, 2028**).
- **CEN-CENELEC JTC 21 & OJEU Harmonized Standards Tracking:** Updates lab audit checklists annually as JTC 21 EN standards under Mandates M/593 & M/613 achieve formal citation in the Official Journal of the European Union (activating **Article 40** presumption of conformity).
- **Live Agentic & Adversarial ML Taxonomies:** Refreshes Prometheus red-team suites annually against **OWASP LLM 2026 / Agentic (`ASI01–ASI10`) / ACS & AgBOM** and **MITRE ATLAS v2026.12** (`v6.2.0`, December 23, 2026) via Curriculum-CI, verifying zero reliance on silently removed STIX IDs.

---

## Diagrams

### High-Risk AI Conformity Audit Architecture (`EU AI Act Arts. 9–15 & 43` + `AIVD/NBV`)

```mermaid
flowchart TB
    SUB["Vendor High-Risk AI Submission<br/>Annex IV Tech File · Model Checkpoints<br/>AgBOM · Dataset Lineage · Logs"] --> SCOPE{"1. Statutory Scope Gate<br/>(Reg. 2024/1689 + Omnibus 2026/1744)"}
    SCOPE -->|"Art. 5 Prohibited"| BLOCK["IMMEDIATE BLOCK<br/>(E.g., Edu/Work Emotion Recog.)"]
    SCOPE -->|"Annex III (2 Dec 2027)<br/>or Annex I (2 Aug 2028)"| TECH["2. Prometheus Technical Audit"]

    subgraph TECH["2. Prometheus Empirical Audit (AIVD/NBV + ATLAS v2026.12)"]
        T1["Art. 9 & ENISA Toolbox<br/>Interoperable Lifecycle Risk"]
        T2["Art. 10 & AIVD P1–P2<br/>Data Lineage · Bias Parity · Poisoning"]
        T3["Art. 11–14 & AIVD P5<br/>Annex IV Hash Parity · Immutable Logs<br/>XAI Shortcut Check · Art. 14 Override"]
        T4["Art. 15 & AIVD P3–P4<br/>Evasion · Pre-Trained Backdoor Screen<br/>ACS/AgBOM · Extraction & Privacy Audit"]
    end

    TECH --> VER{"3. Art. 43 Conformity Verdict<br/>(JTC 21 Presumption Check)"}
    VER -->|"Major Non-Conformity"| CAPA["CAPA Mandate &<br/>Statistical Re-Audit"]
    VER -->|"Verified Conforming"| CERT["CE Conformity Dossier &<br/>Post-Market Monitoring Plan"]
```

### Five-Phase High-Risk AI Audit & Adjudication Crucible (`CHU-6F6`)

```mermaid
flowchart LR
    B["1. BUILD<br/>Audit Harness · Annex IV<br/>Verifier · AIVD 5-Threat Suite"] --> P["2. PROVE<br/>Clean vs. Faulted Calibration<br/>Live ATLAS CI & Hash Chain"]
    P --> BR["3. BREAK (Blind Vendor)<br/>Hidden Art. 5 Flag · Bias & Shortcut<br/>Persistent Backdoor · Fake Art. 14 UI"]
    BR --> D["4. DEFEND (CAPA)<br/>Patch Diff Verification · Clean<br/>AgBOM Retrain & Override Test"]
    D --> L["5. LITIGATE & VIVA<br/>Hague-Style Moot Court<br/>Notified-Body Panel + Tier 0 Oral"]
```
