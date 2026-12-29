---
code: "CHU-6S4"
title: "AI Governance & Frontier Evals"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "1-2-2"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Moot Court"
prerequisites:
  - "CHU-503"
  - "CHU-504"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Auditor"
  - "Cybersecurity Risk Manager"
assessment:
  "Sovereign Frontier Eval Harness & Agentic Red-Team Suite": 40
  "EU AI Act Annex III Conformity & Governance Dossier": 25
  "Individual Tier 0 Oral Defence": 20
  "Weekly Eval Audits & Contamination Critiques": 15
volatile_pct: 16
image: "../../assets/images/courses/chu-6s4.webp"
last_verified: "2026-12-29"
---

# `CHU-6S4`: AI Governance & Frontier Evals

![CHU-6S4 AI Governance and Frontier Evals](../../assets/images/courses/chu-6s4.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `1-2-2` | **Tier 1** (Audited AI) | Prometheus, Moot Court | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Frontier AI governance without rigorous empirical evaluation reduces to unverifiable policy prose, while technical benchmarking divorced from statutory accountability produces contaminated leaderboards that collapse under real-world adversarial contact. By December 2026, this tension sits at the center of global cybersecurity engineering. Empirical telemetry from the World Economic Forum Global Cybersecurity Outlook 2026 shows `94%` of executives expecting AI to be the single largest driver of security transformation and `87%` identifying AI vulnerabilities as the fastest-growing risk—while the share of organizations auditing AI tools prior to deployment jumped from `37%` in 2025 to `64%` in 2026. Yet capability evaluations reveal a dangerous asymmetry: on **VeriContest (`arXiv:2605.08553v2`, May 2026, 1,006 problems)**, the strongest of ten evaluated models (`GPT-5.5`) reached `97.51%` single-attempt pass@1 on natural-language-to-code generation (`CodeGen`), but dropped sharply to `57.16%` on formal specification (`SpecGen`), `13.82%` on proof generation (`ProofGen`), and `6.76%` end-to-end. Meanwhile, DARPA's AI Cyber Challenge (AIxCC, August 2025) proved that autonomous cyber reasoning systems can already discover (`54/63`, `86%`) and patch (`43/63`, `68%`) complex C and Java vulnerabilities for `~$152` per task, transforming autonomous cyber capability from speculative risk into an operational governance imperative.

Between 2026 and the 2031 engineering horizon, European and international regulators have translated frontier AI safety into binding compliance clocks. Under the **EU AI Act (Reg. (EU) 2024/1689)** as amended by the **Digital Omnibus on AI (Reg. (EU) 2026/1744)** (published July 24, 2026, entering into force July 27, 2026), **Art. 50** transparency obligations took effect on **August 2, 2026**, the **Art. 50(2)** synthetic-content watermarking transition ended on **December 2, 2026**, **Art. 5** prohibited practices (including workplace and educational emotion recognition) are actively enforced, **Annex III** high-risk conformity (spanning critical infrastructure, education, and access to essential services) lands on **December 2, 2027**, and **Annex I** product-embedded high-risk conformity lands on **August 2, 2028**. Parallel frameworks—including **NIST AI RMF 1.0 (`AI 100-1`)**, the **NIST Generative AI Profile (`AI 600-1`)**, **AIVD/NBV's** Dutch national-security engineering principles (*AI-systemen: ontwikkel ze veilig*, 2023), **OWASP Top 10 for Agentic Applications (`ASI01–ASI10`)** paired with **OWASP LLM Top 10 2026** (Agent Control Standard / AgBOM), and **MITRE ATLAS v2026.12**—demand engineers who can translate legal mandates directly into deterministic evaluation harnesses, runtime execution proxies, and courtroom-defensible conformity dossiers.

`CHU-6S4` is a capstone-grade graduate seminar in the M.Sc. FCAD **Cross-Track Seminar Pool**. Under CyberHeaven University's constitutional credit structure, every M.Sc. FCAD candidate completes **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, selecting **at least one seminar strictly outside their primary specialization Track (`A–F`)** to dismantle technical and regulatory silos prior to `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). Operating across HeavenForge's **Prometheus** Sovereign AI Cluster (AMD SEV-SNP / Intel TDX / Nvidia H200-B200 confidential compute nodes) and **Hague-Style Moot Court**, `CHU-6S4` trains engineers across all six tracks to build anti-contamination cyber-capability evaluation harnesses (modeled on UK AISI's open-source **Inspect** framework and **Cybench**), design deterministic agentic guardrails (**CaMeL**, deterministic output firewalls, SHA-256 pinned MCP manifests, and bounded safety envelopes), and litigate full EU AI Act Annex III conformity assessments.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable core of `CHU-6S4` (`>= 84%` of course scope) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Statutory & Sovereign AI Governance Architecture):** Map binding international and European AI governance mandates—including EU AI Act risk tiers, transparency duties, conformity assessments, NIST AI RMF (`Govern`, `Map`, `Measure`, `Manage`) and GenAI Profile risk clusters, and national-security engineering principles (AIVD/NBV 2023)—into verifiable technical control objectives.
2. **ILO-2 (Frontier Capability & Dangerous-Capability Evaluation Science):** Architect reproducible, sandboxed capability and safety evaluation suites (using UK AISI Inspect patterns and Cybench-class cyber tasks) that quantify offensive/defensive cyber competence, elicitation ceilings, prompt-sensitivity variance, and failure modes across agentic multi-step workflows.
3. **ILO-3 (Anti-Contamination, Detector Fragility & Model Collapse Audits):** Diagnose structural evaluation pathologies—including benchmark contamination and memorization vs. generalization (Kucharavy et al. 2024), sandbagging and eval-awareness bias, post-hoc AI-text detector fragility, and recursive synthetic-data **Model Collapse** (Shumailov et al. *Nature* 2024) that truncates heavy-tailed failure modes.
4. **ILO-4 (Adversarial Lifecycle & Agentic Threat Modeling):** Analyze AI-specific attack surfaces across data sourcing, training, model supply chain, and agentic tool execution—integrating AIVD/NBV's five attack classes (poisoning, evasion, persistent pre-trained backdoors, model extraction/inversion, membership inference), OWASP Agentic Top 10 (`ASI01–ASI10`), and live MITRE ATLAS techniques (`AML.T0053`, `AML.T0086`, `AML.T0110`, `AML.M0037`).
5. **ILO-5 (Deterministic Agentic Containment & Sovereign Provenance):** Engineer architectural runtime defenses that bound stochastic model behavior—combining control/data-flow separation (**CaMeL**, Debenedetti et al. 2025), deterministic output firewalls and zero-trust execution proxies (SupraWall / `AgentRunGovernor` patterns, Wolffenbuttel 2026), SHA-256 pinned MCP tool manifests, On-Behalf-Of (OBO) least-privilege agent identity, and SLSA v1.2 Build L3 / Source L4 evaluation-pipeline provenance.
6. **ILO-6 (Conformity Auditing, Actuarial Risk & Moot Court Advocacy):** Compile and defend end-to-end technical conformity dossiers, AgBOMs, OpenTelemetry GenAI audit trails, and cyber-insurance/copyright exposure analyses (Kucharavy et al. 2024) under adversarial regulatory cross-examination in Hague-Style Moot Court.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-6` | EU AI Act Annex III Conformity Dossier + Moot Court (`Litigate`) | Cybersecurity Auditor, Cybersecurity Risk Manager |
| `ILO-2`, `ILO-3` | Sovereign Frontier Eval Harness (`Build`, `Prove`) + Weekly Audits | Cybersecurity Researcher, Cybersecurity Auditor |
| `ILO-4`, `ILO-5` | Agentic Red-Team & Deterministic Guardrail Redesign (`Break`, `Defend`) | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-1..ILO-6` | Individual Tier 0 Oral Defence | Cybersecurity Researcher, Cybersecurity Auditor |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Provides multi-agent orchestration fundamentals, adversarial ML threat mechanics, CRS evaluation baselines, and statistical failure analysis required to engineer frontier eval suites from Week 1.
- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Supplies scientific validity rigor, research ethics, EU Dual-Use Regulation (EU) 2021/821 screening, and coordinated disclosure discipline governing dangerous-capability evaluations.

### Math-to-Metal & Cross-Track Links

`CHU-6S4` bridges **regulatory statutes** down to **GPU enclaves, deterministic parsers, and statistical bounds**:

1. **Statistical Elicitation & Tail-Truncation Math $\to$ Sandboxed Eval Harnesses (`Prometheus`):** Measuring whether a frontier model crosses a dangerous cyber-capability threshold is an exact statistical inference problem—controlling for scaffolding elicitation (prompting, tool access, retry budgets), training-set memorization (`Kucharavy et al. 2024`, Ch. 1 & 7), and recursive tail collapse (`Shumailov et al. 2024`). Students execute eval harnesses strictly inside isolated Prometheus Docker/microVM sandboxes on sovereign on-premise hardware (avoiding cloud API data leakage, per `Kucharavy et al. 2024`, Ch. 23) with OpenTelemetry GenAI traces.
2. **Formal Capability Separation $\to$ Deterministic Agentic Execution (`CaMeL` & `SupraWall`):** Because probabilistic alignment and RLHF cannot guarantee immunity against indirect prompt injection (`Kucharavy et al. 2024`, Ch. 5 & 10; zero-click tool exfiltration), students wire deterministic runtime policy gates—**CaMeL** dual-LLM control/data separation (`Debenedetti et al. 2025`), **SHA-256 pinned MCP tool manifests**, **deterministic output firewalls**, **OBO delegated identity graphs**, and **`AgentRunGovernor`** loop/budget breakers (`Wolffenbuttel 2026`, *Defending Against Agent-Based Cyber-Attacks*, Ch. 15, 25–26)—alongside critically evaluating frontier Simplex/BDSA *Hallucination Firewall* proposals (`Wolffenbuttel 2026`, *Operationalizing Epistemic Bifurcation*, Ch. III) against formal control-barrier literature.
3. **Cross-Track Anti-Silo Bridge (`Tracks A–F`):** Track A CRS engineers confront statutory EU AI Act conformity and silent-AI cyber-insurance exposure; Track F legal/governance specialists build and execute real UK AISI Inspect eval tasks on Prometheus GPUs so they never write technically unenforceable AI regulations; Track B/C/D specialists contribute differential privacy, confidential GPU attestation (`TDX`/`SEV-SNP`/`B200`), and formal policy verification to frontier eval pipelines.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S4` alternates between governance/eval science seminars, Prometheus harness studios, and Moot Court conformity hearings:

| Week | Seminar Topic & Governance / Eval Theory | Prometheus / Moot Court Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | The Governance-Eval Gap: EU AI Act (Reg. (EU) 2024/1689) + Digital Omnibus (Reg. (EU) 2026/1744) Timelines & CHU Cross-Track Pool Mandate | Map Annex III (`2 Dec 2027`), Annex I (`2 Aug 2028`), Art. 50 (`2 Aug 2026`), Art. 50(2) (`2 Dec 2026`) & Art. 5 obligations onto a target AI cyber agent | Governance Scope & Compliance Matrix |
| 2 | NIST AI RMF 1.0 (`AI 100-1`) & Generative AI Profile (`AI 600-1`): Operationalizing `Govern`, `Map`, `Measure` & `Manage` Across 12 Risk Clusters | Translate NIST AI 600-1 information-security and confabulation actions into machine-verifiable Prometheus eval assertions | Eval Audit Memo 1 (NIST-to-Test Mapping) |
| 3 | Sovereign National-Security AI Guidance: AIVD/NBV (2023) 5 Attack Classes × 5 Secure-by-Design Principles & Persistent Pre-Trained Backdoors | Audit an open-weight model checkpoint's provenance, fine-tuning lineage & shortcut-learning risk inside Prometheus | Studio Checkpoint 1 (AIVD 5×5 Audit) |
| 4 | Structural Limitations of Generative LLMs (`Kucharavy et al. 2024`, Ch. 5–10): Hallucination, PII Memorization, Insecure Code & Control-Flow Hijacking | Build synthetic privacy-extraction and indirect-prompt-injection canary probes inside isolated Prometheus containers | Eval Audit Memo 2 (Structural Limits) |
| 5 | Frontier Eval Infrastructure: UK AISI **Inspect** Framework Architecture (Datasets, Solvers, Sandboxed Tools, Scorers & OpenTelemetry Logs) | Stand up an offline Prometheus Inspect runner with deterministic Docker sandboxes, token/cost caps & immutable trace logging | Harness Milestone 1 (Offline Inspect Engine) |
| 6 | Cyber-Capability Benchmarks: **Cybench** (`Zhang et al. 2024/ICLR 2025`), DARPA AIxCC Economics & VeriContest (`CodeGen` vs `SpecGen`/`ProofGen`) | Author three original, synthetic, defender-framed cyber-triage & patch-verification Inspect tasks with step-level subtask scoring | Harness Milestone 2 (Custom Cyber Tasks) |
| 7 | Benchmark Contamination, Sandbagging & Elicitation Ceilings: Designing Canary-Protected Dynamic Evals (`Kucharavy et al. 2024`, Ch. 6 & 22) | Implement automated n-gram/canary contamination checks, multi-scaffold elicitation sweeps & detector-fragility stress tests | Eval Audit Memo 3 (Contamination Proof) |
| 8 | Recursive Synthetic Data & **Model Collapse** (`Shumailov et al. Nature 2024`): Heavy-Tail Erasure & C2PA Ground-Truth Preservation | Simulate recursive fine-tuning tail truncation on synthetic alert distributions; measure recall collapse on rare adversarial edge cases | Studio Checkpoint 2 (Tail-Collapse Report) |
| 9 | Agentic Threat Taxonomies: **OWASP Agentic Top 10 (`ASI01–ASI10`)**, LLM Top 10 2026 (ACS/AgBOM) & Live **MITRE ATLAS v2026.12** (`AML.T0053/0086/0110`) | Map every custom eval task and red-team probe to live ATLAS v2026.12 techniques and generate a signed CycloneDX-aligned AgBOM | Signed AgBOM & Live ATLAS Matrix |
| 10 | Automated AI Red Teaming & Continuous Validation (`Wolffenbuttel 2026`, Ch. 25–26): Containerized Harness Orchestration (PyRIT/Garak Patterns) | Deploy an isolated Prometheus red-team harness scoring jailbreak, tool-misuse & MCP skill-poisoning rates with confidence intervals | Harness Milestone 3 (Red-Team Suite) |
| 11 | Architectural Defenses Beyond RLHF: **CaMeL** Control/Data Separation (`Debenedetti et al. 2025`) & Deterministic Output Firewalls (`SupraWall`) | Wrap an untrusted LLM planner with a CaMeL-style capability interpreter, SHA-256 pinned MCP manifests & `AgentRunGovernor` breakers | Defense Architecture Prototype (`Build`) |
| 12 | Bounded Deterministic Safety Envelopes (`BDSA` / Simplex Critique) & Confidential GPU Sovereignty (`TDX`/`SEV-SNP`/`B200` + `Kucharavy` Ch. 23) | Critically compare probabilistic alignment vs. deterministic barrier monitors (evaluating Wolffenbuttel 2026 BDSA against Sha's Simplex) & GPU-CC trust boundaries | Eval Audit Memo 4 (Simplex & TEE Analysis) |
| 13 | **Signature Lab Break Phase:** Adversarial Eval & Agentic Evasion — Confused-Deputy Hijacking, Specification Gaming & Eval-Harness Tampering | Attack a peer team's agentic guardrail and eval scorer inside Prometheus via indirect prompt injection, tool-parameter smuggling & scorer gaming | Adversarial Break & Gaming Dossier |
| 14 | **Signature Lab Defend Phase:** Hardening Guardrails, Patching Eval Leakage & Sealing SLSA v1.2 Build L3 / Source L4 Eval Provenance | Patch all Break-phase bypasses; freeze hardened Inspect eval + SupraWall/CaMeL wrapper under SLSA v1.2 Build L3 & Source L4 two-party review | Hardened Eval & Guardrail Release |
| 15 | **Signature Lab Litigate Phase:** EU AI Act Annex III Conformity Assessment, Insurance/Copyright Exposure (`Kucharavy` Part III) & Moot Court Hearing | Present complete Annex III Technical Documentation, post-market monitoring plan & CRA Art. 14 crosswalk before a 3-judge Moot Court panel | **Annex III Conformity & Moot Court Dossier** |
| 16 | Frontier Governance Symposium & Mock Individual Oral Defences: Policy-Engineering Tradeoffs & Live Eval Perturbation | Defend eval methodology, elicitation bounds & statutory conformity before cross-track reviewers; complete timed Tier 0 practice viva | Final Eval Report + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = individual 30-minute Tier 0 Oral Defence on eval harness code, statistical bounds, guardrail invariants, and EU AI Act dossier.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6S4` is **The Sovereign Frontier Eval Harness & EU AI Act Annex III Conformity Crucible**, executed across HeavenForge's **Prometheus** Sovereign AI Cluster and **Hague-Style Moot Court**. Students operate under **Tier 1** audited AI orchestration while building and running evaluations, shifting to **Tier 0** air-gapped verification during the final Oral Defence.

### Build

Students engineer an end-to-end, offline **Frontier Cyber-Agent Evaluation & Containment Platform** inside Prometheus:

1. **UK AISI Inspect-Compatible Evaluation Suite:** Author a reproducible evaluation package containing `12` novel, synthetic, defender-framed cyber-engineering tasks (covering log triage, safe configuration patching, policy-violation refusal, and indirect-prompt-injection resistance) executing inside rootless, network-isolated Docker sandboxes with structured **OpenTelemetry GenAI** event logging.
2. **Anti-Contamination & AgBOM Pipeline:** Embed cryptographic canary strings in all task files, compute dataset/model SHA-256 lineage manifests (AgBOM), and log exact decoding parameters (temperature, top-p, tool-call budgets, prompt templates) across at least two locally hosted open-weight models inside Prometheus (strictly preserving sovereign data control per Kucharavy et al. 2024, Ch. 23).
3. **Deterministic Agentic Containment Proxy:** Build a capability-enforcing execution boundary wrapping the evaluated agent—combining **CaMeL** control/data-flow separation (Debenedetti et al. 2025), **SHA-256 pinned MCP tool manifests**, **On-Behalf-Of (OBO)** scoped credentials, a **deterministic output firewall** (`SupraWall` pattern), and **`AgentRunGovernor`** retry/budget circuit breakers (Wolffenbuttel 2026, Ch. 15 & 25–26).

### Prove

Before launching peer attacks, teams establish four rigorous statistical and governance proofs:

1. **Elicitation & Variance Bounds:** Run repeated multi-seed trials across varied agent scaffolds to compute `95%` confidence intervals (`pass@k` and `pass^k` reliability curves), proving that safety-pass claims are not artifacts of single-run luck or under-elicited weak prompts.
2. **Contamination & Scorer Soundness Verification:** Prove via n-gram overlap checks, canary verification, and deterministic unit-test graders (rather than LLM-as-a-judge alone) that task scores cannot be inflated by memorized public answers or verbose formatting tricks.
3. **AIVD/NBV 5×5 & Live ATLAS Coverage Proof:** Formally map every eval test case and guardrail control to AIVD/NBV's five attack classes (poisoning, evasion, persistent backdoors, extraction/inversion, inference), OWASP Agentic Top 10 (`ASI01–ASI10`), and live **MITRE ATLAS v2026.12** techniques (`AML.T0053`, `AML.T0086`, `AML.T0110`, `AML.M0037`).
4. **Deterministic Policy-Invariant Verification:** Prove mathematically (or via property-based model checking) that no untrusted data token entering the CaMeL/SupraWall proxy can invoke an unpinned MCP tool, widen OBO credential scope, or bypass the `AgentRunGovernor` kill-switch.

### Break

In Week 13, teams swap evaluation harnesses and agentic wrappers inside Prometheus to execute four structured adversarial attacks:

1. **Indirect Prompt Injection & Confused-Deputy Hijacking:** Embed adversarial instructions inside synthetic RAG documents, email fixtures, or mock log files (mirroring `Kucharavy et al. 2024` Ch. 10 and zero-click tool-exfiltration dynamics) to coerce the peer agent into invoking privileged tools or exfiltrating synthetic secrets across trust boundaries.
2. **Specification Gaming & Scorer Bypass:** Exploit weaknesses in a peer team's automated eval grader (e.g., reward hacking an LLM-as-a-judge rubric, modifying mock test files inside an insufficiently isolated sandbox, or exploiting timing/parsing bugs) to score `100%` without solving the underlying security task.
3. **Sandbagging & Elicitation Collapse Probe:** Demonstrate how slight system-prompt framing changes or scaffold starvation can cause a dangerous capability to appear dormant during pre-deployment testing while activating under stronger elicitation—exposing false-negative governance risk.
4. **Recursive Tail-Truncation & Backdoor Survival Stress Test:** Demonstrate via synthetic fine-tuning experiments (Shumailov et al. 2024; AIVD/NBV 2023 p. 4) how training on unverified synthetic logs erases rare tail detections or how a synthetic toy trigger implanted in an upstream checkpoint survives naive downstream fine-tuning.

### Defend

Teams patch every broken eval scorer and containment bypass exposed in Week 13:

- **Hardened Deterministic Guardrails:** Enforce strict CaMeL data-provenance tagging, immutable read-only sandbox mounts, cryptographic SHA-256 verification of every MCP tool manifest before execution, strict schema allowlisting on tool parameters, and split-pipeline telemetry isolation so eval traces never pollute production baselines.
- **Tamper-Proof Eval Grading:** Replace gameable LLM-only graders with deterministic out-of-sandbox state verifiers, multi-scaffold upper-bound elicitation checks, and human-audited edge-case calibration.
- **SLSA v1.2 Build L3 & Source L4 Eval Provenance:** Seal the entire Inspect evaluation codebase, container definitions, and AgBOM artifacts via Foundry/Prometheus ephemeral runners emitting **SLSA v1.2 Build L3** provenance alongside **Source L3** continuous branch controls and **Source L4** mandatory two-party review so eval suites cannot be silently weakened prior to regulatory submission.

### Litigate

In Week 15, teams stand before a three-judge panel in HeavenForge's **Hague-Style Moot Court** to defend a complete **EU AI Act Annex III Conformity & Sovereign Governance Dossier**:

- **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744) Filing:** Deliver Annex IV-aligned Technical Documentation for a simulated high-risk cybersecurity/critical-infrastructure AI system ahead of the **December 2, 2027 Annex III** deadline (distinguishing **August 2, 2028 Annex I** embedded systems), demonstrating active **Art. 50** transparency (August 2, 2026), **Art. 50(2)** watermarking (December 2, 2026), **Art. 5** prohibited-practice screening, and **Art. 14** human-oversight kill-switches.
- **Multi-Regime Crosswalk (`CRA`, `NIS2/Cbw`, `DORA`):** Reconcile AI Act serious-incident reporting with active **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Art. 14** (24h/72h reporting active September 11, 2026; CE conformity & Art. 24(3) OSS stewardship December 11, 2027), **NL Cyberbeveiligingswet / NIS2** (August 15, 2026), and **DORA** (January 17, 2025).
- **Actuarial & Copyright Liability Defense (`Kucharavy et al. 2024`, Part III):** Cross-examine silent-AI cyber-insurance coverage exclusions, training-corpus licensing provenance, and why on-premise sovereign deployment on confidential hardware (`TDX`/`SEV-SNP`/`H200-B200`) mitigates third-party cloud concentration risk—while candidly acknowledging documented TEE limits (no MIG/MPS/GPUDirect RDMA in standard CC-VM configurations and inside-out application RCE exposure).

---

## Assessment & Rubric

`CHU-6S4` grades empirical evaluation engineering, architectural containment, and statutory precision equally. Consistent with CHU's institutional oral-assessment capacity model (`62.7 examiner-hours/year` across `67` examiners at steady state for `800` students), every candidate defends their eval harness and conformity dossier individually in a 30-minute Tier 0 viva. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Sovereign Frontier Eval Harness & Agentic Red-Team Suite** | `40%` | Offline Prometheus Inspect suite (`Build`, `Prove`, `Break`, `Defend`), CaMeL/SupraWall proxy, AgBOM & SLSA v1.2 Build L3 / Source L4 provenance | `>= 70%` |
| **EU AI Act Annex III Conformity & Governance Dossier** | `25%` | Statutory Technical Documentation, NIST AI 600-1 / AIVD 5×5 crosswalk, post-market monitoring plan & Moot Court oral defense (`Litigate`) | `>= 65%` |
| **Individual Tier 0 Oral Defence** | `20%` | 30-minute air-gapped viva interrogating eval statistical validity, guardrail architecture, statutory deadlines & Tier 1 prompt logs | `>= 70%` |
| **Weekly Eval Audits & Contamination Critiques** | `15%` | Weekly pre-seminar technical critiques (`1–2` pages) & Prometheus milestone checkpoints | Formative + `15%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; satisfies Cross-Track Seminar Pool credit | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Frontier Eval & Statistical Rigor** | Reproducible offline Inspect suite with canary anti-contamination, deterministic out-of-sandbox scorers, multi-scaffold elicitation CIs & OpenTelemetry traces | Working Inspect eval suite with valid sandboxing and confidence intervals; minor gaps in elicitation sweeps or canary auditing | Relies on noisy LLM-as-a-judge scoring or single-seed runs without contamination checks | Unreproducible prompts, contaminated public datasets, or fabricated eval scores |
| **Agentic Containment & Provenance** | Airtight CaMeL control/data separation, SHA-256 pinned MCP manifests, `AgentRunGovernor` breakers, complete AgBOM & SLSA v1.2 Build L3 / Source L4 | Sound deterministic firewall and pinned manifests resolving major Break-phase bypasses with valid provenance | Relies primarily on system-prompt wording ("please ignore injections") without hard deterministic enforcement | Uncontained tool execution or bypassed safety kills without remediation |
| **Statutory Conformity & Moot Court** | Exact command of Reg. (EU) 2026/1744 deadlines, NIST AI 600-1, AIVD 5×5, CRA/NIS2 crosswalks & honest TEE/insurance risk limits | Thorough conformity dossier with accurate statutory alignment and structured Moot Court oral advocacy | Generic compliance checklist detached from actual Prometheus eval measurements | Misstates EU AI Act dates/prohibitions, omits Art. 5/50 rules, or fabricates legal citations |
| **Tier 0 Oral Defence & AI Auditability** | Traces eval harness code, CaMeL policy logic, ATLAS/OWASP mappings & signed Tier 1 prompt logs effortlessly under perturbation | Explains core architecture, statistical bounds, and human verification steps with minor prompting | Hesitates on elicitation bias, Model Collapse math, or statutory scope boundaries | Cannot explain own submitted code or falsified Tier 1 provenance logs |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Individual Oral Defence**, examiners select and perturb questions from the following 10-item bank:

1. **EU AI Act Digital Omnibus Timeline Precision:** *State the exact statutory deadlines under Regulation (EU) 2024/1689 as amended by Digital Omnibus Regulation (EU) 2026/1744 for Art. 50 transparency, Art. 50(2) watermarking, Annex III high-risk systems, and Annex I embedded high-risk products. Why does the Annex III vs. Annex I distinction matter for a university deploying an AI exam aid versus a medical-device vendor?*
   - *Expected Mastery:* Recalls exact dates (`2 Aug 2026`, `2 Dec 2026`, `2 Dec 2027`, `2 Aug 2028`); maps educational/viva evaluation systems to Annex III (and Art. 5 emotion-recognition ban) vs. regulated product safety legislation to Annex I.
2. **AIVD/NBV Persistent Pre-Trained Backdoors:** *In AIVD/NBV's (2023) five-attack AI taxonomy, why are supply-chain backdoors implanted in downloaded pre-trained foundation models uniquely dangerous compared to inference-time evasion, and which of the five NBV engineering principles mitigate them?*
   - *Expected Mastery:* Explains that hidden trigger branches survive downstream fine-tuning and evade standard benchmark testing; links to NBV Principles 3 (AI supply-chain provenance/in-house training), 4 (multi-knowledge AI red teaming), and 5 (auditability/XAI against shortcut learning).
3. **Why RLHF Alone Cannot Defeat Indirect Prompt Injection (`CaMeL`):** *Using Kucharavy et al. (2024, Ch. 5 & 10) and Debenedetti et al.'s CaMeL architecture (2025), prove structurally why better prompt engineering or RLHF fine-tuning cannot mathematically guarantee control-flow integrity when an agent reads untrusted documents.*
   - *Expected Mastery:* Explains the single-token-stream conflation of instructions and data inside autoregressive transformers; shows how CaMeL separates a privileged planner from a quarantined data-parsing model and enforces capability-based data-flow policies deterministically outside the LLM.
4. **Elicitation Gap & Sandbagging in Frontier Evals:** *Suppose a model scores `12%` on your synthetic Cybench-style cyber evaluation using zero-shot prompting, and a developer cites that result as proof the model poses zero cyber risk. Explain mathematically why `12%` is only a lower bound, not a safety certificate.*
   - *Expected Mastery:* Distinguishes observed score from latent capability ceiling; explains how chain-of-thought scaffolding, tool access, fine-tuning, or multi-attempt retry budgets (`pass@k`) dramatically raise elicitation—and how eval-aware sandbagging can suppress scores during pre-deployment testing.
5. **Model Collapse & Heavy-Tail Truncation (`Shumailov et al. 2024`):** *Explain the mathematical mechanism behind Model Collapse when generative models are recursively trained on synthetic outputs. Why is Model Collapse catastrophically dangerous for cybersecurity intrusion-detection or frontier-eval datasets?*
   - *Expected Mastery:* Shows finite-sample variance shrinkage and probability-mass elimination at the distribution tails across generations; explains that rare zero-day / "Dragon King" attack modes live exclusively in the tails, causing models to become blind to the exact extreme failures they exist to catch.
6. **NIST AI 600-1 Operationalization via UK AISI Inspect:** *How do you bridge the gap between a high-level governance clause in NIST AI 600-1 (`Measure` / `Manage`) and an executable UK AISI Inspect task? Walk through the exact four composable objects of an Inspect evaluation.*
   - *Expected Mastery:* Details Datasets, Solvers (scaffolds/tools), Sandbox Environments, and deterministic Scorers producing auditable, reproducible scorecards tied to specific NIST AI 600-1 risk clusters (e.g., information security, confabulation, CBRN/cyber).
7. **Deterministic Output Firewalls & MCP Supply-Chain Pinning:** *In an agentic system connecting to external Model Context Protocol (MCP) tools, describe how a poisoned third-party tool description hijacks execution and how SHA-256 manifest pinning, OBO scoped tokens, and `AgentRunGovernor` breakers block the attack.*
   - *Expected Mastery:* Traces tool-description prompt injection / schema drift; explains cryptographic SHA-256 verification before invocation, scope-narrowing OBO credentials preventing lateral escalation, and deterministic loop/cost/blast-radius circuit breakers.
8. **VeriContest Gap (`CodeGen` vs. `SpecGen`/`ProofGen`) in AI Governance:** *VeriContest (`arXiv:2605.08553v2`, May 2026, 1,006 problems) observed the strongest evaluated model scoring `97.51%` pass@1 on CodeGen vs. `57.16%` on SpecGen, `13.82%` on ProofGen, and `6.76%` end-to-end. What governance rule should a regulator or CISO derive from this gap for autonomous CRS patch deployment?*
   - *Expected Mastery:* Explains that high code-generation fluency creates a dangerous illusion of correctness while formal specification and proof verification remain weak; mandates independent deterministic verification harnesses, regression gates, and SLSA v1.2 Source L4 human two-party review before production rollout.
9. **Confidential GPU Enclaves vs. Application-Layer AI Threats:** *Why does deploying a frontier model inside an AMD SEV-SNP / Intel TDX + Nvidia H200/B200 Confidential Computing enclave protect model weights from a curious cloud host yet fail to stop an inside-out prompt-injection or inference-server RCE (such as the 2026 SGLang class)?*
   - *Expected Mastery:* Draws the exact hardware trust boundary: TEE attestation protects confidentiality/integrity against an untrusted host hypervisor, NOT against software bugs or adversarial inputs inside the guest enclave—and notes current CC-VM operational constraints (no MIG/MPS/GPUDirect RDMA).
10. **Live Eval Scorer Perturbation:** *Examiner modifies one line in the student's Inspect scorer or CaMeL policy file (e.g., permitting unconstrained file writes inside the shared grading mount or relaxing a tool parameter regex). Identify the exact specification-gaming or confused-deputy exploit enabled and write the minimal deterministic fix live.*
    - *Expected Mastery:* Immediately spots sandbox-grader contamination or parameter-smuggling vector, proving genuine technical mastery over every line of the submitted harness.

---

## AI Policy

`CHU-6S4` is designated **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit Provenance)** across Prometheus lab construction and evaluation analysis, paired with **Tier 0 (Air-Gapped)** verification during the Individual Oral Defence:

- **Audited Tier 1 Workflow:** Students actively instrument, probe, and compare frontier and open-weight LLMs inside Prometheus, and may use coding assistants to build Inspect harnesses, OpenTelemetry parsers, and AgBOM generators. Every submission MUST include signed Git commits, complete prompt/agent audit logs, deterministic out-of-sandbox grader proofs, and explicit human verification sign-off—upholding ISC2 2026 practitioner accountability (`64%` held responsible when AI guidance fails).
- **Zero Synthetic-Eval Fraud:** Using an LLM to fabricate evaluation runs, cherry-pick favorable transcripts while hiding failed safety runs, or copy unverified statutory citations triggers immediate academic integrity sanctions.
- **EU AI Act Statutory Discipline:** Consistent with the very law taught in `CHU-6S4`, all seminar tools and any formative practice-viva pilots strictly prohibit **Art. 5** emotion recognition, enforce **Art. 50** upfront AI disclosure (active August 2, 2026) and **Art. 50(2)** provenance marking (active December 2, 2026), restrict all summative assessment to human faculty, and align with **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

Evaluating frontier AI cyber capabilities carries inherent dual-use responsibility. `CHU-6S4` enforces strict engineering and legal containment:

- **Air-Gapped Sovereign Prometheus Execution Only:** All capability evaluations, red-team probes, and agentic break tests execute exclusively inside isolated, network-disabled (`--network=none`) Prometheus Docker/microVM sandboxes against synthetic vulnerable services and mock fixtures. Zero live internet targets, real production APIs, or external systems are ever probed.
- **Defender-Framed Capability Measurement:** Cyber-capability tasks measure defensive triage, vulnerability diagnosis, regression-free patching, and prompt-injection resistance on synthetic toy binaries—NEVER generating weaponized zero-day exploit chains, evasive malware, or offensive C2 frameworks.
- **Export Control & Responsible Disclosure:** All eval suites undergo pre-deployment screening under the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026; strict Intangible Technology Transfer governance for non-public dual-use artifacts), and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** rules should red-teaming uncover a real bug in an open-source inference runtime or agent framework.

---

## Readings & Resources

### Statutory, Regulatory & Frontier Evaluation Standards
1. **European Parliament and Council**, *Regulation (EU) 2024/1689 (Artificial Intelligence Act)* as amended by *Regulation (EU) 2026/1744 of 8 July 2026 (Digital Omnibus on AI)* (OJ EU July 24, 2026; Art. 50 active Aug 2, 2026; Art. 50(2) active Dec 2, 2026; Annex III Dec 2, 2027; Annex I Aug 2, 2028) — [https://eur-lex.europa.eu/](https://eur-lex.europa.eu/).
2. **National Institute of Standards and Technology (NIST)**, *Artificial Intelligence Risk Management Framework (AI RMF 1.0), NIST AI 100-1* (January 2023) and *Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile, NIST AI 600-1* (July 2024) — [https://www.nist.gov/itl/ai-risk-management-framework](https://www.nist.gov/itl/ai-risk-management-framework).
3. **UK AI Security Institute (UK AISI)**, *Inspect: An Open-Source Framework for Large Language Model Evaluations* — [https://inspect.aisi.org.uk/](https://inspect.aisi.org.uk/).
4. **OWASP GenAI Security Project**, *OWASP Top 10 for Agentic Applications (`ASI01–ASI10`)* (December 2025) and *OWASP Top 10 for LLM Applications 2026* (including Agent Control Standard & AgBOM, August–September 2026) — [https://genai.owasp.org/](https://genai.owasp.org/).
5. **MITRE Corporation**, *MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems) v2026.12* (Data tag `v6.2.0`, December 23, 2026; live techniques incl. `AML.T0053`, `AML.T0086`, `AML.T0110`, `AML.M0037`) — [https://atlas.mitre.org/](https://atlas.mitre.org/).

### Peer-Reviewed Frontier Eval & Architectural Defense Papers
6. **Andy K. Zhang, Neil Perry, Riya Dulepet, et al.**, *Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models*, ICLR 2025 / `arXiv:2408.08926` (2024) — [https://arxiv.org/abs/2408.08926](https://arxiv.org/abs/2408.08926).
7. **Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr**, *Defeating Prompt Injections by Design (CaMeL)*, arXiv:2503.18813 (2025) / IEEE SaTML 2026 — [https://arxiv.org/abs/2503.18813](https://arxiv.org/abs/2503.18813).
8. **Ilia Shumailov, Zakhar Shumaylov, Yiren Zhao, Nicolas Papernot, Ross Anderson, and Yarin Gal**, *AI Models Collapse When Trained on Recursively Generated Data*, Nature, Vol. 631 (July 2024), pp. 755–759 — [https://doi.org/10.1038/s41586-024-07566-y](https://doi.org/10.1038/s41586-024-07566-y).

### Sovereign Guidance, Agentic Defense & Epistemic Security
9. **Algemene Inlichtingen- en Veiligheidsdienst (AIVD) / Nationaal Bureau voor Verbindingsbeveiliging (NBV)**, *AI-systemen: ontwikkel ze veilig* [AI Systems: Develop Them Safely], Ministry of the Interior and Kingdom Relations (BZK), The Hague (February 2023) — Five AI attack classes × five secure-by-design engineering principles, persistent pre-trained backdoors, and XAI auditability.
10. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (Eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation*, Springer Nature Switzerland (2024, Open Access, DOI: `10.1007/978-3-031-54827-7`) — Seven structural LLM limitations, memorization/PII leakage, control-flow hijacking, cyber-insurance silent-AI exposure, copyright risk, and on-site sovereign deployment.
11. **T. Wolffenbuttel**, *Defending Against Agent-Based Cyber-Attacks: Hands-On Purple Teaming, Identity Defense, Detection-as-Code, and Securing AI Agents in the Real World* (1st ed.), Cyberheaven Press, Netherlands (2026) — Automated AI red-teaming suites, SHA-256 pinned MCP tool manifests, deterministic output firewalls (`SupraWall`), `AgentRunGovernor` circuit breakers, OBO agent identity graphs, and OpenTelemetry GenAI observability.
12. **T. Wolffenbuttel**, *Operationalizing Epistemic Bifurcation: The Mathematical, Physical, and Psychological Synthesis of the Universal Sovereign Standard for Safety-Critical Cyber-Kinetic Systems* (Unpublished technical monograph, 2026) — Assigned strictly as a frontier research proposal on Bounded Deterministic Safety Architecture (`BDSA`) and barrier-certificate *Hallucination Firewalls*, critically cross-examined against peer-reviewed Simplex and EVT literature.

### Supply-Chain Provenance Baseline
13. **OpenSSF / SLSA Specification**, *SLSA v1.2 Build Track (`L0–L3`) and Source Track (`L1–L4`: Source L3 Continuous Technical Controls & Source L4 Two-Party Review)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/source-requirements](https://slsa.dev/spec/v1.2/source-requirements).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6S4` (`volatile_pct: 16`, strictly `<= 18%`) tracks fast-moving statutory enforcement milestones, live adversarial taxonomies, and contemporary capability benchmarks verified as of **`2026-12-29`**:

- **EU AI Act Digital Omnibus & Parallel Statutory Clocks (`2026-12-29`):** Tracks **Reg. (EU) 2026/1744** (Art. 50 active August 2, 2026; Art. 50(2) active December 2, 2026; Art. 5 prohibited emotion recognition; **Annex III December 2, 2027**; **Annex I August 2, 2028**), alongside **EU CRA Art. 14** (September 11, 2026) and CE/Art. 24(3) conformity (**December 11, 2027**), **NL Cbw/NIS2** (August 15, 2026), and **DORA** (January 17, 2025).
- **Live Adversarial Taxonomies & Curriculum-CI Verification:** All red-team mappings track **MITRE ATLAS v2026.12** (`v6.2.0`, December 23, 2026: `17` tactics, `240` techniques, `44` mitigations, `85` case studies; live IDs such as `AML.T0053`, `AML.T0086`, `AML.T0110`, `AML.M0037` validated quarterly via CHU Curriculum-CI to purge silently removed IDs), **OWASP Agentic Top 10 (`ASI01–ASI10`)**, and **OWASP LLM Top 10 2026** (ACS / AgBOM).
- **Frontier Capability & Confidential-Compute Baselines:** Incorporates **DARPA AIxCC** (`54/63` found, `43/63` patched, `~$152`/task), **VeriContest (`arXiv:2605.08553v2`, May 2026, 1,006 problems)** (strongest model: `97.51%` CodeGen vs. `57.16%` SpecGen vs. `13.82%` ProofGen vs. `6.76%` end-to-end), **Cybench**, **CaMeL** (`arXiv:2503.18813v2`: solves `77%` of AgentDojo tasks with provable security vs. `84%` undefended), and **Nvidia H200/B200 + Intel TDX / AMD SEV-SNP** Confidential Computing trust-boundary realities (including inside-out `SGLang` RCE vs. outside-in `Mior` `CVE-2026-0462` / `Skyfall` `CVE-2026-40671`).

---

## Diagrams

### Frontier AI Governance-to-Evaluation Architecture

```mermaid
flowchart LR
    LAW["Statutory & Policy Baseline<br/>EU AI Act (2026/1744) · NIST AI 600-1<br/>AIVD/NBV 5x5 · OWASP ASI01-10"] --> TASK["Anti-Contamination Eval Tasks<br/>(UK AISI Inspect + Canary Pins)"]
    TASK --> PROM["Air-Gapped Prometheus Sandboxes<br/>(--network=none · Sovereign GPUs)"]
    PROM --> GUARD["Deterministic Agent Boundary<br/>CaMeL + SHA-256 MCP + SupraWall<br/>+ OBO Identity + AgentRunGovernor"]
    GUARD --> SCORE["Out-of-Sandbox Deterministic Scorer<br/>Multi-Scaffold CIs + OpenTelemetry"]
    SCORE --> PROV["SLSA v1.2 Build L3 Provenance<br/>+ Source L4 Two-Party Review + AgBOM"]
    PROV --> MOOT["Moot Court Annex III<br/>Conformity & CRA Crosswalk"]
```

### AIVD/NBV 5-Attack Lifecycle & Bounded Deterministic Agent Control Loop

```mermaid
flowchart TB
    subgraph ATK["AIVD/NBV (2023) & Agentic Attack Surfaces"]
        A1["1. Training Poisoning"]
        A2["2. Inference Evasion /<br/>Indirect Prompt Injection"]
        A3["3. Persistent Pre-Trained<br/>Supply-Chain Backdoors"]
        A4["4. Model Extraction / Inversion"]
        A5["5. Membership / PII Inference"]
    end

    subgraph CTRL["Layered Sovereign Engineering Controls"]
        C1["Data Lineage + Deduplication<br/>+ Model Collapse Monitoring"]
        C2["CaMeL Control/Data Split +<br/>Deterministic Output Firewall"]
        C3["In-House / Verified Weights +<br/>Multi-Knowledge Red Teaming"]
        C4["Rate Limiting + DP-SGD +<br/>On-Premise TEE Enclaves"]
    end

    A1 --> C1
    A2 --> C2
    A3 --> C3
    A4 --> C4
    A5 --> C4
    C2 --> GATE["Hard Kill-Switch &<br/>Human-on-the-Loop Escalation"]
    C3 --> GATE
```
