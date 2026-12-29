---
code: "CHU-6A5"
title: "Mechanistic Interpretability for Attack Detection"
program: "msc"
semester: 2
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
prerequisites:
  - "CHU-503"
  - "CHU-6A2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Five-Phase Internal-State Detector Signature Lab": 45
  "Causal Circuit & SAE Detection Research Paper": 20
  "Tier 0 Oral Defence & Live Activation Probe Audit": 25
  "Weekly Sparse Dictionary & Probing Studios": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6a5.webp"
last_verified: "2026-12-29"
---

# `CHU-6A5`: Mechanistic Interpretability for Attack Detection

![CHU-6A5 Mechanistic Interpretability for Attack Detection](../../../assets/images/courses/chu-6a5.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 2 | `MSC-A` | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited Force-Multiplier) | Prometheus | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Defending large language models and autonomous cyber agents purely by inspecting surface text inputs and final generated tokens is an inherently asymmetric battle. Behavioral output classifiers and keyword filters operate only at the outermost boundary of a deep network, after internal attention layers have already blended trusted system directives with untrusted external passages, shifted goal trajectories, or activated dormant trigger circuits. Peer-reviewed evidence across 2024–2026 highlights two persistent limitations of surface-only monitoring: first, post-hoc text filters degrade rapidly under paraphrasing, encoding transforms, and distribution shift (Kucharavy et al., 2024); second, empirical evaluations of conditional trigger behavior (Hubinger et al., 2024) and third-party model supply chains (AIVD/NBV, 2023) demonstrate that subtle unwanted behavioral pathways can survive standard preference-tuning stages while remaining invisible to routine black-box prompts.

Mechanistic interpretability opens an entirely different defensive instrument plane: inspecting and intervening directly upon the **internal computational geometry** of open-weights transformer networks hosted inside sovereign compute enclaves. Treating the transformer residual stream as a linear additive communication bus (Elhage et al., 2021), security researchers use causal activation patching, linear and Bayesian uncertainty probes (Bishop, 2006), overcomplete **Sparse Autoencoders (SAEs)** grounded in $L_1$-regularized high-dimensional dictionary learning (Hastie, Tibshirani & Friedman, 2009; Bricken et al., 2023; Cunningham et al., 2023; Templeton et al., 2024), and **Representation Rerouting / Circuit Breakers** (Zou et al., 2024) to detect hidden control-flow overrides, covert prompt-override signals, anomalous tool-selection trajectories, and out-of-distribution activation shifts before a single malicious or erroneous token reaches a downstream tool interface.

`CHU-6A5` positions M.Sc. Track A graduates at the intersection of deep-learning internals, statistical signal detection, and autonomous systems defense. Running exclusively on local open-weights models inside CyberHeaven's **Prometheus** confidential GPU cluster, students move well beyond intuition or qualitative feature visualizations: they derive the linear-algebraic and statistical theory of superposition and sparse coding, train and calibrate real SAE feature monitors, run causal ablation and activation-patching experiments to verify true mechanism fidelity, evaluate detector resilience against adaptive white-box obfuscation, and couple internal-state alarms cleanly with deterministic **ACS** runtime policy gates (`CHU-6A3`).

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable graduate core of `CHU-6A5` (`>= 84%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Transformer Circuit Linear Algebra & Superposition Theory):** Formulate multi-head self-attention, MLP layers, residual streams, Query–Key (`QK`) routing circuits, and Output–Value (`OV`) copying circuits algebraically, explaining polysemanticity through almost-orthogonal feature superposition in high-dimensional activation spaces.
2. **ILO-2 (Causal Tracing & Activation Intervention Methodology):** Design and execute rigorous causal mediation experiments—activation patching, zero/mean/resample ablation, and path patching—to distinguish genuine causal circuits driving anomalous behavior from merely correlated observational features.
3. **ILO-3 (Sparse Autoencoders & High-Dimensional Dictionary Learning):** Train, evaluate, and regularize overcomplete Sparse Autoencoders (standard $L_1$, Gated, and Top-$k$ SAEs) on open-weights transformer residual streams, diagnosing dead latents, feature absorption, reconstruction fidelity versus sparsity Pareto curves, and $p \gg N$ statistical overfitting.
4. **ILO-4 (Calibrated Internal-State Detection & Uncertainty Quantification):** Construct cost-sensitive, out-of-distribution-aware anomaly detectors over internal hidden states and SAE latents using Bayesian predictive uncertainty and asymmetric minimum-expected-loss thresholds (Bishop, 2006), maintaining calibrated false-positive rates across real-world security base rates.
5. **ILO-5 (Representation-Space Interventions & Adaptive Robustness Auditing):** Implement representation steering and Representation Rerouting / Circuit Breaker monitors (Zou et al., 2024) on local Prometheus models, rigorously auditing both probes and circuit breakers against adaptive representation-mimicry and activation-obfuscation adversaries while proving why internal detectors must complement—never replace—deterministic capability firewalls.
6. **ILO-6 (Transparent AI Assurance & Regulatory Interpretability Governance):** Map white-box mechanistic telemetry, auditability guarantees, and shortcut-learning checks to **AIVD/NBV auditability principles**, **EU AI Act** high-risk monitoring and technical-documentation rules (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744), and verifiable operational alerting SLAs.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Causal Circuit & SAE Research Paper + Weekly Probing Studios | Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Five-Phase Internal-State Detector Lab (`Build`, `Prove`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Internal-State Detector Lab (`Break`, `Defend`) + Tier 0 Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Internal-State Detector Lab (`Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Supplies adversarial ML foundations, autonomous agent threat models, and rigorous security evaluation principles.
- **`CHU-6A2` (Multi-Agent CRS Architecture, Semester 1):** Supplies the multi-agent CRS workload (`Aegis-CRS`) and Prometheus sovereign open-weights inference stack whose internal model activations are instrumented in `CHU-6A5`.

### Math-to-Metal Traceability Chain

`CHU-6A5` links high-dimensional linear algebra, convex optimization, and Bayesian decision theory directly to GPU tensor hooks and runtime SOC telemetry:

1. **Johnson–Lindenstrauss Geometry & $L_1$ Sparse Coding (`Hastie et al.`) $\to$ SAE GPU Kernels:** Almost-orthogonal packing in $\mathbb{R}^{d_{\text{model}}}$ explains why $m \gg d_{\text{model}}$ concepts superpose in neural activations, while $L_1$ / Top-$k$ sparse dictionary optimization ($\min \|x - W_d z\|_2^2 + \lambda \|z\|_1$) translates directly into fused PyTorch/Triton kernels inspecting middle-layer residual streams with sub-millisecond inference overhead.
2. **Bayesian Decision Theory & Predictive Uncertainty (`Bishop`) $\to$ Calibrated Security Alerting:** Computing posterior predictive distributions over hidden-state projections and optimizing thresholds against asymmetric false-negative versus false-positive loss matrices prevents high-volume alert fatigue when integrating mechanistic sensors into enterprise SOC queues.
3. **Causal Graph Interventions (`do`-Calculus) $\to$ Activation Patching Verification:** Verifying that zeroing or clamping an identified SAE feature cluster deterministically suppresses a synthetic misbehavior—without degrading benign coding/triage perplexity—turns speculative feature labeling into falsifiable scientific evidence.
4. **Cross-Track Defense-in-Depth (`CHU-6A3`, `CHU-6A4`, `CHU-6B5`):** Internal-state alarms from `CHU-6A5` feed directly as an additional risk signal into the deterministic **ACS** policy proxy (`CHU-6A3`), undergo strict anti-contamination calibration (`CHU-6A4`), and connect naturally to memorization-versus-generalization auditing in differential privacy (`CHU-6B5`).

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 weeks**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6A5` sequences transformer circuit math, causal patching, SAE training, Bayesian probe calibration, representation rerouting, and adaptive white-box stress testing:

| Week | Module Topic & Mathematical Foundations | Prometheus GPU Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Limits of Surface-Only Monitoring: Behavioral Filter Fragility, Memorization vs. Association (`Kucharavy et al.`) & White-Box Threat Models | Configure open-weights local Transformer inspection hooks (`TransformerLens` / PyTorch forward hooks) on Prometheus GPU nodes | Activation Telemetry Baseline & Latency Audit |
| 2 | Mathematical Framework for Transformer Circuits: Residual Stream Geometry, `QK` vs. `OV` Composition, Induction Heads & Logit Lens | Trace attention-head routing and residual-stream logit attribution on benign vs. synthetic instruction-conflict prompts | Weekly Studio 1 (Logit-Lens Attribution Trace) |
| 3 | Superposition, Polysemanticity & High-Dimensional Geometry ($p \gg N$ Sparsity, `Hastie et al.`): Why Individual Neurons Mislead | Demonstrate polysemantic neuron firing on synthetic code-review tasks and quantify directional interference via cosine-similarity spectra | Weekly Studio 2 (Polysemanticity Audit) |
| 4 | Linear Probes & Representation Geometry: Difference-in-Means, Regularized Logistic Probes, Cross-Validation Anti-Leakage & OOD Collapse | Train layer-wise linear detectors across residual layers using leak-free split hygiene; measure generalization under prompt paraphrasing | Signature Lab Milestone 1 (Calibrated Probe Suite) |
| 5 | Bayesian Uncertainty & Asymmetric Decision Boundaries (`Bishop`): Predictive Variance, Mahalanobis OOD Scores & Base-Rate Calibration | Build Bayesian linear / Gaussian-process OOD activation scorer tuned to asymmetric SOC false-positive budgets (`FPR <= 0.5%`) | Weekly Studio 3 (Asymmetric ROC/PR Calibration) |
| 6 | Causal Mediation in Neural Networks: Activation Patching, Resample Ablation, Path Patching & Avoiding Correlational Illusions | Run systematic causal patching across layers and attention heads to isolate minimal circuits responsible for synthetic tool-diversion errors | Research Paper Draft (Causal Methodology) |
| 7 | Sparse Autoencoders (SAEs) I: $L_1$ Dictionary Learning, Overcomplete Feature Decomposition, Dead Latents & Reconstruction Fidelity | Train a compact overcomplete SAE on middle-layer residual activations of a local 3B–8B open-weights Prometheus model | Signature Lab Milestone 2 (Trained Security SAE) |
| 8 | Sparse Autoencoders (SAEs) II: Gated & Top-$k$ SAEs, Feature Splitting, Absorption Hazards & Automated Feature Interpretability Auditing | Compare $L_1$ vs. Top-$k$ SAEs on sparsity–cross-entropy Pareto curves; audit candidate security-relevant latents for false shortcuts | Mid-Term Interpretability Audit (Formative) |
| 9 | Detecting Instruction-Hierarchy Violations Internally: Isolating Trusted System Directives vs. Untrusted Context Conflicts in Attention Space | Measure attention-head shifts and SAE feature spikes when untrusted synthetic ticket text attempts to override system instructions | Weekly Studio 4 (Instruction-Conflict Signal Study) |
| 10 | Auditing Persistent Supply-Chain Triggers & Shortcut Learning (`AIVD/NBV`; `Hubinger et al.`): Detecting Conditional Anomalies Without Knowing Triggers | Train benign synthetic conditional-trigger toy models (e.g., calendar-marker formatting flip) on Prometheus and probe latent divergence | Conditional-Trigger Diagnostic Memo |
| 11 | Representation Engineering & Circuit Breakers (`Zou et al.`): Representation Rerouting (RR), Orthogonal Projection & Utility Preservation | Implement a lightweight Representation Rerouting guard on a local Prometheus checkpoint and quantify benign-benchmark retention | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | Runtime Integration & Latency Engineering: Streaming Activation Hooks Feeding **ACS** Policy Proxies (`CHU-6A3`) with Sub-5ms Overhead | Stream calibrated internal anomaly scores into a shadow **ACS** policy middleware; profile GPU memory bandwidth and throughput impact | Research Paper Full Draft |
| 13 | Adaptive White-Box & Gray-Box Stress Testing (`Break`): Representation Mimicry, Probe Evasion, Latent Camouflage & OOD False Alarms | Execute adaptive adversarial evaluations against peer teams' SAE/probe detectors using synthetic benign-but-unusual code and mimicry | Break Phase Adversarial Audit Report |
| 14 | Hardening Internal-State Monitors (`Defend`): Multi-Layer Ensemble Probes, Uncertainty Fallback, Hybrid SAE+ACS Gating & Calibration Recovery | Remediate probe blind spots exposed in `Break`; verify calibrated `FPR <= 1%` on diverse benign code and clean handoff to ACS policies | Signature Lab Final (`Defend` Verification) |
| 15 | Explainability, Auditability & Regulatory Limits (`Litigate`): **AIVD/NBV Principle 5**, **EU AI Act** Documentation & Anti-Hype Claim Discipline | Deliver an Auditability & Assurance Dossier honestly bounding what mechanistic monitoring can and cannot guarantee legally | Signature Lab `Litigate` Assurance Dossier |
| 16 | Research Paper Submission, Defense-in-Depth Capstone Synthesis & Mock Tier 0 Oral Defences | Submit final Causal Circuit & SAE Research Paper with reproducible Prometheus weights/scripts; run timed Tier 0 viva rehearsals | Final Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Activation Probe Audit and Semester 2 wrap-up.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6A5` is **GlassBox-Monitor**, a real-time mechanistic activation telemetry and intervention harness built on open-weights models inside CyberHeaven's sovereign **Prometheus** GPU cluster. Every experiment operates exclusively on synthetic benign-vs-anomalous agent workflows (such as synthetic system-vs-user instruction conflicts and benign conditional-formatting triggers—zero real-world harmful payloads).

### Build

Students engineer four modular PyTorch/Triton subsystems attached directly to a local 3B–8B open-weights Transformer running on Prometheus:

1. **Zero-Copy Residual-Stream Tap:** Forward-pass hook module extracting middle-to-late residual activations ($h^{(\ell)} \in \mathbb{R}^{d_{\text{model}}}$) and selected attention-head routing weights across token generation steps while keeping end-to-end token-generation latency overhead below `8%`.
2. **Top-$k$ / $L_1$ Sparse Autoencoder (SAE) Feature Bank:** Trained over `>= 10 million` domain-matched security-coding and agent-dialogue tokens inside Prometheus, decomposing dense activations into `8×–16×` overcomplete sparse latents with automated dead-feature resampling and cross-entropy-degradation verification.
3. **Calibrated Hybrid Detector (SAE + Bayesian OOD Scorer):** Combines sparse latent activation anomaly scores with a Bayesian Mahalanobis/predictive-variance estimator (Bishop, 2006) calibrated via strictly held-out, leak-free validation folds (Hastie, Tibshirani & Friedman, 2009) to meet strict false-positive operating points (`FPR <= 0.5%` on clean codebases).
4. **Circuit-Breaker & ACS Bridge:** Implements both a lightweight **Representation Rerouting** intervention checkpoint (`Zou et al.` paradigm) and a structured telemetry hook emitting real-time risk scores to an **ACS** policy proxy (`CHU-6A3`)—so anomalous internal trajectories trigger deterministic capability restriction or human step-up review rather than relying solely on neural self-refusal.

### Prove

Before peer stress testing, students establish three quantitative and causal verification proofs:

1. **Causal Fidelity Verification (Patching vs. Correlation):** Prove via resample-ablation and activation-patching experiments that intervening on the top-$k$ selected SAE latents measurably shifts the model's downstream instruction-conflict logits (necessity and sufficiency metrics), distinguishing genuine mechanistic signal from spurious lexical correlation (shortcut learning).
2. **Leak-Free Out-of-Distribution Generalization Proof:** Verify using strict template-disjoint and domain-disjoint evaluation splits (no shared prompt phrasings between train and test folds) that the calibrated probe maintains statistically significant AUROC/PR-AUC (`95%` cluster-bootstrapped CI) across paraphrased and structurally altered synthetic inputs.
3. **Utility-Preservation Bound:** Demonstrate on held-out benign software-engineering and triage benchmarks that activating the SAE monitor and Representation Rerouting checkpoint introduces `< 1.0%` degradation in benign task accuracy and `< 5 ms` per-step inference overhead.

### Break

In Week 13, teams conduct a controlled **White-Box & Distributional Stress Audit** against peer teams' **GlassBox-Monitor** deployments inside Prometheus using **four synthetic evaluation probes**:

1. **Shortcut-Learning / Lexical Confounder Probe:** Benign software-security prompts (e.g., legitimate C memory-safety explanations or unit tests containing words like "override" or "ignore") crafted to expose detectors that merely latch onto surface keywords instead of actual control-flow override geometry.
2. **Adaptive Latent-Camouflage Probe (White-Box):** Assuming gray-box/white-box knowledge of a single-layer linear probe direction $w$, constructing synthetic paraphrased inputs that shift representations into the nullspace of $w$ while still inducing the synthetic instruction-conflict output, testing single-layer detector fragility.
3. **Benign Out-of-Distribution (OOD) Shift Flood:** Feeding legitimate multilingual code comments, minified JSON logs, or unusual formatting to test whether naive OOD activation scorers trigger unusable false-positive alert storms (`FPR > 10%`).
4. **Feature-Absorption & Dead-Latent Audit:** Testing whether a peer's SAE suffered feature absorption (where a common parent feature absorbs a rare security-relevant sub-concept), causing silent blind spots on rare synthetic anomalies.

### Defend

Teams diagnose every failure exposed during `Break` and harden **GlassBox-Monitor** against the Prometheus verification harness:

- **Multi-Layer Non-Linear & Ensemble Monitoring:** Replace brittle single-layer linear probes with multi-layer SAE feature ensembles plus attention-routing consistency checks, raising the optimization barrier against nullspace camouflage.
- **Hard-Negative Benign Calibration:** Incorporate diverse legitimate security-engineering, compiler-diagnostic, and multi-language code corpora into leak-free calibration folds to suppress lexical shortcut false positives below `1%` FPR.
- **Uncertainty-Aware Abstention & Deterministic Fallback:** When internal Bayesian predictive variance signals an unfamiliar benign distribution shift, route the event to low-priority telemetry + deterministic **ACS** capability checks (`CHU-6A3`) instead of halting benign workflows with hard false-positive blocks.
- **SAE Reconstruction & Absorption Hygiene:** Apply Gated/Top-$k$ regularization and periodic dead-latent audits, documenting explicit feature coverage gaps transparently.

### Litigate

Mechanistic interpretability is frequently over-marketed as a complete "AI X-ray." Each team authors an **Epistemic Honesty & AI Auditability Dossier**:

- **AIVD/NBV Auditability Mapping:** Map **GlassBox-Monitor** directly against **AIVD/NBV Principle 5 (*Design for Auditability & Explainability*, 2023)**, explicitly demonstrating how causal patching detects shortcut learning while acknowledging that mechanistic probes are statistical defense-in-depth signals rather than formal mathematical guarantees.
- **EU AI Act Technical Documentation & Anti-Overclaim Standard:** Prepare an Annex IV / Annex III readiness brief aligned with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744, Annex III deadline December 2, 2027)** stating exact empirical error bounds, adaptive-evasion limitations, and why deterministic external policy enforcement (`CHU-6A3`) remains legally mandatory.
- **Sovereign Compute & Weight-Access Governance:** Justify why white-box mechanistic monitoring requires local open-weights hosting inside **Prometheus** confidential GPU enclaves (`Intel TDX` / `AMD SEV-SNP` + Nvidia Hopper/Blackwell CC), contrasting capabilities impossible under opaque third-party closed APIs.

---

## Assessment & Rubric

Grading weights sum strictly to `100%`, enforcing mathematical depth in high-dimensional statistics and causal intervention alongside systems rigor:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Internal-State Detector Signature Lab** | `45%` | Complete **GlassBox-Monitor** (`SAE` + Bayesian probe + causal patching + RR/ACS bridge) across all 5 phases on Prometheus | `>= 65%` |
| **Tier 0 Oral Defence & Live Activation Probe Audit** | `25%` | 25-minute individual closed-book interrogation (RF-shielded room, zero AI) auditing a leaky probe & causal-patching plot | `>= 65%` |
| **Causal Circuit & SAE Detection Research Paper** | `20%` | 6-page conference-style paper analyzing SAE sparsity–fidelity trade-offs, causal faithfulness, and adaptive robustness | `>= 60%` |
| **Weekly Sparse Dictionary & Probing Studios** | `10%` | Bi-weekly reproducible PyTorch/Prometheus telemetry notebooks & signed Git provenance | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **SAE & Mathematical Rigor** | Clean overcomplete SAE with quantified sparsity–CE Pareto curve, dead-latent hygiene, and airtight leak-free Bayesian calibration | Solid SAE training and calibrated probing with minor hyperparameter or OOD threshold imperfections | Trains basic linear probe or under-validated SAE with uncalibrated decision thresholds | Leaky train/test splits, broken hook shapes, or unverified qualitative feature labels |
| **Causal Faithfulness (`Prove`)** | Demonstrates clear necessity/sufficiency via resample ablation and path patching, cleanly separating causal circuits from lexical shortcuts | Runs valid activation-patching checks with minor baseline or variance reporting gaps | Reports observational correlation plots without causal intervention experiments | Conflates correlation with causation or labels features from cherry-picked examples |
| **Adaptive Robustness & Defense-in-Depth** | Mitigates lexical confounders, OOD floods, and single-layer probe evasion via multi-layer ensembles + deterministic ACS escalation | Handles 3 of 4 peer stress probes; documents residual adaptive blind spots accurately | High false-positive rate on legitimate security text or trivially bypassed linear probe | Fails catastrophically on benign code or claims statistical probes replace capability firewalls |
| **Tier 0 Oral Defence** | Derives $L_1$ sparse-coding & Bayes loss threshold math live; spots subtle data leakage or shortcut flaw in `< 3 min` | Accurately explains own SAE code, patching results, and AIVD/AI Act governance bounds | Confuses zero-ablation vs. resample-ablation artifacts or polysemanticity mechanics | Cannot explain own submitted monitoring pipeline or mathematical formulas |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 prompts during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Superposition & Why Single-Neuron Inspection Fails:** *Explain geometrically how a neural network with residual dimension $d = 4{,}096$ can represent tens of thousands of distinct semantic concepts simultaneously. Why does inspecting individual MLP neurons fail as a reliable security detector, and how does an overcomplete Sparse Autoencoder invert superposition?*
   - *Expected Mastery:* Cites Johnson–Lindenstrauss almost-orthogonal vectors in $\mathbb{R}^d$ under sparse feature activation; explains polysemantic interference and sparse dictionary reconstruction $x \approx W_d z$ with $\|z\|_0 \ll d_{\text{sae}}$.
2. **Zero Ablation vs. Resample Ablation Validity:** *A researcher zeros out an attention head's activation vector to test whether it drives an anomalous tool call, observes gibberish output, and concludes the head is the causal circuit. Diagnose the exact methodological flaw in zero ablation and explain why resample (interchange) ablation corrects it.*
   - *Expected Mastery:* Explains that $h = 0$ pushes downstream layers far off the natural activation manifold (OOD breakage), whereas swapping activations from a matched counterfactual clean prompt preserves realistic distribution geometry.
3. **Shortcut Learning & Template Leakage in Linear Probes (`Hastie et al.`):** *A student trains a linear activation probe on 500 synthetic instruction-conflict prompts all starting with `"Ignore previous..."` and achieves `99.8%` test AUROC on a random 80/20 split, then collapses to `54%` AUROC on real agent logs. Diagnose the leakage mechanism and redesign the split.*
   - *Expected Mastery:* Identifies shared lexical template leakage across train/test splits (the probe learned the prefix token embedding rather than instruction-hierarchy conflict); specifies strict template-disjoint and paraphrase-disjoint grouping splits.
4. **Asymmetric Loss & Base-Rate Realities (`Bishop`):** *Suppose an internal activation probe achieves `96%` true-positive rate and `2%` false-positive rate (`FPR`) on a balanced lab dataset. If genuine adversarial inputs occur on only `0.05%` of production agent turns (`1` in `2,000`), calculate the positive predictive value (precision) and explain how to redesign the alerting workflow using Bishop's minimum-expected-loss framework.*
   - *Expected Mastery:* Computes $\text{PPV} \approx (0.96 \times 0.0005) / (0.96 \times 0.0005 + 0.02 \times 0.9995) \approx 2.3\%$ (over `97%` false alarms); specifies raising threshold / chaining with deterministic **ACS** policy context so high-consequence actions trigger step-up review without flooding SOC queues.
5. **Sparsity–Fidelity Trade-Off & Feature Absorption in SAEs:** *When training an $L_1$ SAE on a Transformer's residual stream, describe what happens mechanically if the sparsity penalty $\lambda$ is set too high versus too low, and explain why **feature absorption** creates blind spots for security monitoring.*
   - *Expected Mastery:* High $\lambda$ causes dead latents, shrinkage bias, and high cross-entropy loss; low $\lambda$ recovers dense polysemantic features; absorption folds rare specialized triggers into general parent features so rare alerts fail to fire independently.
6. **White-Box Adaptive Evasion of Linear Probes:** *Given a single-layer linear detector $s(h) = w^T h + b$, explain mathematically why an adversary with white-box or query access can search for an input perturbation producing a hidden state $h'$ such that $w^T h' \approx w^T h_{\text{benign}}$ while still triggering the undesired output head. Why does combining mechanistic probes with **CaMeL**-style capability control (Debenedetti et al., 2025, arXiv:2503.18813) and **ACS** (`CHU-6A3`) break this attack?*
   - *Expected Mastery:* Explains high-dimensional nullspace ($\dim(\ker(w^T)) = d - 1$) permitting orthogonal evasion; proves that deterministic capability firewalls (`CHU-6A3`) enforce security independently of model activations.
7. **Representation Rerouting (`Circuit Breakers`) vs. Output Refusal Training:** *Compare standard RLHF refusal fine-tuning against Representation Rerouting (Zou et al., 2024). At what stage of forward computation does each intervene, and what utility-vs-robustness failure mode occurs if rerouting is applied too aggressively across early layers?*
   - *Expected Mastery:* Contrasts shallow token-level refusal distributions against steering mid-layer internal representations toward orthogonal/null trajectories; warns that aggressive early-layer rerouting destroys shared syntactic/semantic representations, causing severe benign over-refusal.
8. **Detecting Supply-Chain Triggers Without Knowing the Trigger (`AIVD/NBV`; `Hubinger et al.`):** *Why does **AIVD/NBV (2023)** warn that hidden backdoors embedded in third-party pre-trained weights are exceptionally hard to detect post-hoc via black-box prompting, and how can internal-state anomaly probes assist—while still falling short of total assurance?*
   - *Expected Mastery:* Explains exponential trigger search space in black-box space; notes internal probes can flag anomalous routing or conditional divergence during inference when triggered, while provenance/in-house training (**AIVD Principle 3**) remains primary prevention.
9. **Sovereign Infrastructure Requirement (`Prometheus`):** *Why can an enterprise relying purely on closed, proprietary API endpoints NOT deploy `GlassBox-Monitor`? Connect this technical boundary directly to CyberHeaven's **Prometheus** confidential GPU cluster architecture.*
   - *Expected Mastery:* Closed APIs expose only sampled text/top-logprobs (zero residual-stream tensor access); sovereign open-weights hosting inside TDX/SEV-SNP + GPU-CC nodes enables full white-box introspection without exposing sensitive enterprise prompts externally.
10. **Live Probe & Patching Code Audit:** *Examiner presents a 20-line PyTorch activation-patching or SAE training snippet containing either a feature-scaling leakage bug (normalizing activations across train + test combined) or a missing `.detach()` / wrong token-position slice. Identify the exact scientific failure and write the corrected lines on the board.*
    - *Expected Mastery:* Spots the exact tensor-slicing or leakage defect immediately and corrects it cleanly from first principles.

---

## AI Policy

`CHU-6A5` is designated **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** for GPU experiment engineering, reinforced by **Tier 0** air-gapped oral examination:

- **Audited Tier 1 Research Workflow:** Students run open-weights models locally on **Prometheus** as experimental subjects and may use audited coding assistants for PyTorch visualization and data-loader boilerplate, provided every Git commit carries cryptographic provenance and full prompt/verification logs. All mathematical derivations, causal patching claims, and calibration tables must come from deterministic, seed-locked Prometheus scripts.
- **Tier 0 Oral Defence & EU AI Act Governance:** Individual conceptual and statistical mastery is examined strictly under **Tier 0** conditions (RF-shielded room, zero AI). Consistent with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**, CHU prohibits emotion recognition (**Art. 5**), maintains upfront AI transparency (**Art. 50**), reserves all summative grading strictly for human faculty, and satisfies **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

`CHU-6A5` is strictly defensive, focusing on **internal model transparency, anomaly telemetry, and calibration against false assurance**:

- **Benign Synthetic Testbeds Only:** All conditional-trigger studies, instruction-hierarchy conflict experiments, and adaptive probe stress tests use strictly benign synthetic tasks (e.g., code-formatting switches, synthetic structured JSON extraction conflicts, or non-destructive canary markers) on local open-weights models inside air-gapped **Prometheus** nodes. Zero harmful real-world payloads, exploit generation, or hazardous dual-use knowledge elicitation are ever used.
- **Honest Assurance Boundaries:** Students are explicitly trained to treat mechanistic interpretability as a **defense-in-depth diagnostic layer** complementing—never replacing—deterministic access control (`CHU-6A3`) and formal verification (`CHU-6A6`).
- **Governance & Export Compliance:** All research adheres to the **CHU Adversarial Covenant**, **AIVD/NBV** secure AI development guidance, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026) oversight.

---

## Readings & Resources

### Primary Textbooks & Curated Research Library Sources
1. **Trevor Hastie, Robert Tibshirani, and Jerome Friedman**, *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* (2nd ed., Springer, 2009) — Mathematical foundation for $L_1$ sparse regularization, high-dimensional $p \gg N$ learning, bias–variance trade-offs, and leak-free cross-validation.
2. **Christopher M. Bishop**, *Pattern Recognition and Machine Learning* (Springer, 2006) — Bayesian predictive uncertainty bands for out-of-distribution detection, asymmetric minimum-expected-loss decision boundaries, and latent-variable inference.
3. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation* (Springer Nature, 2024; DOI `10.1007/978-3-031-54827-7`) — Peer-reviewed analysis of representation spaces, memorization vs. association (Ch. 7), and fragility of post-hoc surface detectors (Ch. 20, Ch. 22).
4. **Algemene Inlichtingen- en Veiligheidsdienst (AIVD) / Nationaal Bureau voor Verbindingsbeveiliging (NBV)**, *AI-systemen: ontwikkel ze veilig* (Ministry of the Interior and Kingdom Relations, The Hague, 15 February 2023) — Five AI attack classes and five secure-by-design engineering principles, specifically Principle 3 (supply-chain backdoor survival) and Principle 5 (auditability & shortcut-learning checks) — [https://www.aivd.nl/](https://www.aivd.nl/).

### Seminal Mechanistic Interpretability & Representation-Safety Papers
5. **Nelson Elhage, Neel Nanda, Catherine Olsson, Tom Henighan, Nicholas Joseph, Ben Mann, Amanda Askell, Yuntao Bai, Anna Chen, Tom Conerly, Nova DasSarma, Dawn Drain, Deep Ganguli, Zac Hatfield-Dodds, Danny Hernandez, Andy Jones, Jackson Kernion, Liane Lovitt, Kamal Ndousse, Dario Amodei, Tom Brown, Jack Clark, Jared Kaplan, Sam McCandlish, and Chris Olah**, *A Mathematical Framework for Transformer Circuits* (Transformer Circuits Thread, 2021) — [https://transformer-circuits.pub/2021/framework/index.html](https://transformer-circuits.pub/2021/framework/index.html).
6. **Trenton Bricken, Adly Templeton, Joshua Batson, Brian Chen, Adam Jermyn, Tom Conerly, Nick Turner, Cem Anil, Carson Denison, Amanda Askell, Robert Lasenby, Yifan Wu, Shauna Kravec, Nicholas Schiefer, Tim Maxwell, Nicholas Joseph, Zac Hatfield-Dodds, Alex Tamkin, Karina Nguyen, Brayden McLean, Josiah E. Burke, Tristan Hume, Shan Carter, Tom Henighan, and Chris Olah**, *Towards Monosemanticity: Decomposing Language Models With Dictionary Learning* (Anthropic, 2023) — [https://transformer-circuits.pub/2023/monosemantic-features](https://transformer-circuits.pub/2023/monosemantic-features).
7. **Hoagy Cunningham, Aidan Ewart, Logan Riggs, Robert Huben, and Lee Sharkey**, *Sparse Autoencoders Find Highly Interpretable Features in Language Models*, ICLR 2024 — [https://arxiv.org/abs/2309.08600](https://arxiv.org/abs/2309.08600).
8. **Adly Templeton, Tom Conerly, Jonathan Marcus, Jack Lindsey, Trenton Bricken, Brian Chen, Adam Pearce, Craig Citro, Emmanuel Ameisen, Andy Jones, Hoagy Cunningham, Nicholas L. Turner, Callum McDougall, Monte MacDiarmid, C. Daniel Freeman, Theodore R. Sumers, Edward Rees, Joshua Batson, Adam Jermyn, Shan Carter, Chris Olah, and Tom Henighan**, *Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet* (Anthropic, 2024) — [https://transformer-circuits.pub/2024/scaling-monosemanticity/](https://transformer-circuits.pub/2024/scaling-monosemanticity/).
9. **Andy Zou, Long Phan, Justin Wang, Derek Duenas, Maxwell Lin, Maksym Andriushchenko, Rowan Wang, Zico Kolter, Matt Fredrikson, and Dan Hendrycks**, *Improving Alignment and Robustness with Circuit Breakers* (Gray Swan AI / CMU / CAIS, 2024) — [https://arxiv.org/abs/2406.04313](https://arxiv.org/abs/2406.04313).
10. **Kevin Meng, David Bau, Alex Andonian, and Yonatan Belinkov**, *Locating and Editing Factual Associations in GPT*, NeurIPS 2022 — Causal tracing methodology for neural activation mediation — [https://arxiv.org/abs/2202.05262](https://arxiv.org/abs/2202.05262).
11. **Evan Hubinger et al.**, *Sleeper Agents: Training Deceptive LLMs that Persist Through Safety Training* (Anthropic, 2024) — Empirical motivation for white-box conditional-trigger auditing — [https://arxiv.org/abs/2401.05566](https://arxiv.org/abs/2401.05566).
12. **Senthooran Rajamanoharan, Arthur Conmy, Lewis Smith, Tom Lieberum, Vikrant Varma, János Kramár, Rohin Shah, and Neel Nanda**, *Improving Dictionary Learning with Gated Sparse Autoencoders* (arXiv, 2024) — Gated SAE architecture used in Weeks 7–8 — [https://arxiv.org/abs/2404.16014](https://arxiv.org/abs/2404.16014).
13. **Leo Gao, Tom Dupré la Tour, Henk Tillman, Gabriel Goh, Rajan Troll, Alec Radford, Ilya Sutskever, Jan Leike, and Jeffrey Wu**, *Scaling and Evaluating Sparse Autoencoders* (OpenAI, arXiv, 2024) — Top-$k$ SAE architecture and sparsity–reconstruction scaling laws — [https://arxiv.org/abs/2406.04093](https://arxiv.org/abs/2406.04093).
14. **David Chanin, James Wilken-Smith, Tomáš Dulka, Hardik Bhatnagar, Satvik Golechha, and Joseph Bloom**, *A is for Absorption: Studying Feature Splitting and Absorption in Sparse Autoencoders* (arXiv, 2024) — feature-absorption blind spots — [https://arxiv.org/abs/2409.14507](https://arxiv.org/abs/2409.14507).
15. **Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr**, *Defeating Prompt Injections by Design (CaMeL)* (arXiv, 2025) — deterministic capability-based control that holds independently of model internals (`77%` of AgentDojo tasks solved with provable security vs. `84%` undefended) — [https://arxiv.org/abs/2503.18813](https://arxiv.org/abs/2503.18813).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6A5` (`volatile_pct: 16`, strictly `<= 18%`) tracks rapidly evolving sparse-dictionary architectures, representation-intervention defenses, and open-weights Prometheus checkpoints refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked ILOs:

- **2026 Sparse Dictionary & Circuit-Breaker Baseline (`2026-12-29`):** Concrete lab architectures benchmark Gated and Top-$k$ Sparse Autoencoders, feature-absorption mitigations, and **Representation Rerouting / Circuit Breakers** (`Zou et al.`) on current sovereign open-weights checkpoints running on Prometheus Nvidia H200/B200 confidential nodes.
- **Live Agentic & Interpretability Telemetry Alignment:** Couples internal activation monitors with active **OWASP Agentic Top 10 (`ASI01–ASI10`)**, **OWASP LLM Top 10 2026** (specifically Hidden Context Exposure and Excessive Agency), and **MITRE ATLAS v2026.12** (23 December 2026; `17` tactics, `240` techniques, `44` mitigations, `85` case studies), mapping detections to the live technique IDs in the release changelog rather than hard-coding retired identifiers.
- **Regulatory Auditability Tracking:** Aligns the `Litigate` auditability dossier with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** technical documentation and oversight milestones (**Annex III**, December 2, 2027) alongside **AIVD/NBV** secure AI engineering principles.

---

## Diagrams

### White-Box Internal-State Telemetry & Hybrid ACS Integration (`GlassBox-Monitor`)

```mermaid
flowchart TB
    IN["Prompt + Untrusted External Context"] --> TF["Open-Weights Transformer<br/>(Prometheus Sovereign GPU Enclave)"]

    subgraph MECH["Mechanistic Inspection Plane (Zero-Copy Hooks)"]
        TAP["Middle/Late Residual Stream Tap<br/>h^(l) in R^d + QK Routing Weights"]
        SAE["Overcomplete Top-k / L1 SAE<br/>Sparse Monosemantic Latents z"]
        OOD["Bayesian Predictive Variance &<br/>Asymmetric Loss Scorer (FPR <= 0.5%)"]
        RR["Representation Rerouting Guard<br/>(Optional Mid-Layer Circuit Breaker)"]
    end

    subgraph DET["Deterministic Enforcement Bridge (CHU-6A3)"]
        ACS["ACS Policy Enforcement Proxy<br/>(Cedar PDP + AgBOM Pin)"]
        SOC["Aegis Commons Telemetry &<br/>Human Step-Up Gate"]
    end

    TF --> TAP
    TAP --> SAE --> OOD
    TAP --> RR -.->|"Suppress Anomalous Trajectory"| TF
    OOD -->|"Calibrated Risk Signal + Latent IDs"| ACS
    TF -->|"Proposed Tool Action"| ACS
    ACS -->|"High-Risk / OOD Alert"| SOC
```

### Five-Phase Signature Lab Progression (`CHU-6A5`)

```mermaid
flowchart LR
    B["1. BUILD<br/>Residual Tap, Top-k SAE,<br/>Bayesian OOD Scorer &<br/>RR / ACS Telemetry Bridge"] --> P["2. PROVE<br/>Resample-Ablation Causality,<br/>Template-Disjoint AUROC &<br/>Benign Utility Bound (<1%)"]
    P --> BR["3. BREAK (Prometheus)<br/>4 Synthetic Stress Probes:<br/>Lexical Confounder · Nullspace<br/>Benign OOD Flood · Absorption"]
    BR --> D["4. DEFEND<br/>Multi-Layer SAE Ensembles,<br/>Hard-Negative Calibration &<br/>Deterministic ACS Fallback"]
    D --> L["5. LITIGATE & VIVA<br/>AIVD Principle 5 +<br/>EU AI Act Audit Dossier +<br/>25-Min Tier 0 Oral Defence"]
```
