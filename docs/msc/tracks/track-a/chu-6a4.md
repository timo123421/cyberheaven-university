---
code: "CHU-6A4"
title: "Benchmark Design & Anti-Contamination"
program: "msc"
semester: 2
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-2-1"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
prerequisites:
  - "CHU-503"
  - "CHU-504"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Five-Phase Anti-Contamination Evaluation Harness Lab": 45
  "Empirical Measurement & Contamination Audit Paper": 20
  "Tier 0 Oral Defence & Live Statistical Audit": 25
  "Weekly Experimental Design & Leakage Studios": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6a4.webp"
last_verified: "2026-12-29"
---

# `CHU-6A4`: Benchmark Design & Anti-Contamination

![CHU-6A4 Benchmark Design and Anti-Contamination](../../../assets/images/courses/chu-6a4.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 2 | `MSC-A` | `5` | `2.5` | `2-2-1` | **Tier 1** (Audited Force-Multiplier) | Prometheus | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Security evaluation for frontier artificial intelligence suffers from a foundational scientific crisis: most widely cited leaderboards measure **memorization, benchmark overfitting, and harness quirks** rather than genuine out-of-distribution engineering competence. Whenever a benchmark is constructed from public GitHub issues (`SWE-bench`), historical Capture-the-Flag writeups (`Cybench`), or static vulnerability corpora, those exact problems and patches quickly enter web-scale pre-training and post-training corpora. Once contaminated, a model's reported score reflects lookup recall rather than causal reasoning—creating dangerous overconfidence when security teams deploy that model into production incident response, code auditing, or autonomous patching.

Empirical measurements through 2026 expose how steep this measurement gap is. On **VeriContest** (`arXiv:2605.08553v2`, May 2026; `1,006` Rust + `Verus` problems), the strongest of ten evaluated frontier models (`GPT-5.5`) reached `97.51%` `pass@1` on natural-language-to-code generation (`CodeGen`) while dropping sharply to `57.16%` on formal specification generation (`SpecGen`), `13.82%` on machine-checked proof generation (`ProofGen`), and `6.76%` end-to-end; the follow-up **Rust-Prover** evaluation (`arXiv:2610.03994v2`, October 2026) then showed that Lean-4-kernel-backed agent pipelines can solve all `1,325` theorems across all `1,007` problems (`1,259` in one `<32h` run on Claude Opus 5.5, median `3.2 min`, `$1.17/proof`), proving why specification quality (`57.16%` `SpecGen`) and anti-cheating mutant checks are decisive. Similarly, static code benchmarks such as HumanEval and MBPP rapidly saturated, prompting the emergence of temporally gated dynamic benchmarks such as **LiveCodeBench** (Jain et al., 2024) and automated end-to-end security agent harnesses such as **SEC-bench** (Lee et al., 2025) and **CyberSecEval** (Bhatt et al., 2023–2024). Even during the August 2025 **DARPA AI Cyber Challenge (AIxCC)** finals, post-event denominator revisions shifted headline scores from initial media figures (`77%` found / `61%` patched on a preliminary denominator of `~70`) to the official revised tally (`54/63 = 86%` found and `43/63 = 68%` patched), illustrating how subtle changes in task curation, scoring denominators, and harness timeouts reshape strategic conclusions.

`CHU-6A4` trains M.Sc. Track A researchers and evaluation engineers to design **scientifically defensible, contamination-resistant, and statistically calibrated security benchmarks**. Anchored in statistical learning theory (Hastie, Tibshirani & Friedman; Kuhn & Johnson), empirical ML evaluation discipline, and cryptographic/procedural benchmark hygiene, students build dynamic, timestamp-gated, metamorphic evaluation suites inside CyberHeaven's air-gapped **Prometheus** cluster—capable of distinguishing genuine autonomous security capability from memorization, scaffold leakage, and specification gaming.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6A4` (`>= 85%` of course content) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (Statistical Learning Theory & Leakage Taxonomy):** Derive the mathematical impact of train-test contamination, target leakage, class imbalance, and multiple-hypothesis testing on empirical generalization bounds, variance estimators, and confidence intervals in security benchmarks.
2. **ILO-2 (Contamination Detection & Forensic Auditing):** Implement and compare statistical and white-box/black-box contamination detectors—including n-gram overlap hashing, canary token tracking, temporal cutoff stratification, permutation/order-sensitivity tests, and log-likelihood ratio membership tests—quantifying their false-positive and false-negative limits.
3. **ILO-3 (Dynamic, Metamorphic & Private-Holdout Benchmark Engineering):** Architect reproducible benchmark generators that synthesize fresh, semantically equivalent yet lexically distinct software-verification and security-analysis tasks via AST transformations, parametric bug seeding, and strict temporal cutoffs (`LiveCodeBench` and `VeriContest` design principles).
4. **ILO-4 (Construct Validity & Anti-Reward-Hacking Harness Design):** Construct hermetic, read-only evaluation harnesses that eliminate specification gaming, hidden test leakage, timing variance, and fragile string-matching graders, distinguishing cleanly between `CodeGen`, `SpecGen`, `ProofGen`, and end-to-end patch verification metrics.
5. **ILO-5 (Calibration, Variance Decomposition & Reporting Discipline):** Execute multi-seed, multi-scaffold evaluations using unbiased `pass@k` estimators, paired bootstrap resampling, effect-size reporting, and cost-normalized Pareto curves (accuracy vs. tokens, wall-clock latency, and compute dollars).
6. **ILO-6 (Regulatory Evaluation Assurance & Public-Goods Governance):** Align frontier security benchmarks with **EU AI Act** pre-deployment evaluation and documentation mandates (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744), responsible dual-use disclosure norms, and open-science reproducibility standards.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Empirical Measurement & Contamination Audit Paper + Lab (`Prove`) | Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Five-Phase Evaluation Harness Signature Lab (`Build`, `Defend`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Weekly Experimental Design Studios + Tier 0 Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Signature Lab (`Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Establishes core autonomous agent evaluation pipelines, baseline security benchmarks, and failure-mode taxonomies.
- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Supplies scientific hypothesis formulation, reproducibility artifact standards, ethical review governance, and anti-hype methodological rigor.

### Math-to-Metal Traceability Chain

`CHU-6A4` connects formal mathematical statistics and compiler transformations directly to reproducible evaluation infrastructure on **Prometheus**:

1. **Bias–Variance Decomposition, `.632+` Bootstrap & Leakage Hygiene $\to$ Unbiased `pass@k` & Paired Bootstraps:** Translating classical cross-validation pitfalls ("the wrong way to do cross-validation" by running feature selection or preprocessing before splitting folds) and optimism-corrected `.632+` bootstrap error estimation (Hastie, Tibshirani & Friedman, 2009, Ch. 7; Kuhn & Johnson, 2013) directly into exact combinatorial `pass@k` estimators ($1 - \binom{n-c}{k}/\binom{n}{k}$) and cluster-bootstrapped confidence intervals eliminates noisy leaderboard rankings driven by single-seed luck or subtle data leakage.
2. **Compiler AST Isomorphisms $\to$ Metamorphic Anti-Contamination:** Applying semantics-preserving C/Rust/Python AST transformations (identifier alpha-renaming, dead-branch insertion, control-flow flattening, struct-field reordering) converts static benchmarks into parametric evaluation families whose exact surface syntax has zero probability of pre-training overlap.
3. **Hermetic Container Hashing & Confidential Holdouts $\to$ Verifiable Leaderboards:** Sealing held-out test suites inside air-gapped **Prometheus** enclave/container images with content-addressed digests ensures that model weights and evaluation harnesses run deterministically without leaking holdout fixtures onto the public internet.
4. **Cross-Track Synergy (`CHU-6A2`, `CHU-6A5`, `CHU-6A6`, `CHU-6S4`):** Supplies rigorous evaluation suites that measure CRS performance (`CHU-6A2`), mechanistic detector precision/recall (`CHU-6A5`), autonomous patch soundness (`CHU-6A6`), and frontier AI governance thresholds (`CHU-6S4`).

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 semester calendar (**18–20 weeks**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6A4` builds from statistical learning theory and historical benchmark forensics to metamorphic harness construction and live contamination audits:

| Week | Module Topic & Theoretical Foundations | Prometheus Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Benchmark Failure: Goodhart's Law, Saturation, Construct Validity & The `CodeGen` vs. `SpecGen` vs. `ProofGen` Chasm (`VeriContest`) | Audit three public security/coding benchmarks (`SWE-bench`, `Cybench`, `CyberSecEval`) for construct validity and scaffold coupling | Construct-Validity Critique Memo |
| 2 | Statistical Learning & Leakage Science: Train-Test Contamination, Data Splitting, Imbalanced Base Rates & Multiple-Comparison Corrections | Reproduce leakage-induced score inflation on a controlled local Prometheus fine-tuning experiment using stratified vs. leaky splits | Weekly Studio 1 (Leakage Inflation Measurement) |
| 3 | Forensic Contamination Detection I: Surface N-Gram Hashing, MinHash/LSH, Canary Strings & Temporal Cutoff Analysis (`LiveCodeBench`) | Build an automated n-gram + MinHash contamination scanner running across synthetic code benchmarks and open corpus metadata | Weekly Studio 2 (Corpus Overlap Scanner) |
| 4 | Forensic Contamination Detection II: Black-Box & Gray-Box Behavioral Audits (Log-Likelihood Ratios, Order Permutation & Cloze Recall) | Implement permutation-sensitivity and token-probability calibration probes on local Prometheus open-weights checkpoints | Contamination Audit Paper Draft (Methods) |
| 5 | Designing Unbiased Estimators: Exact `pass@k`, Cluster-Bootstrapped Confidence Intervals, Paired Significance Tests & Effect Sizes | Write a deterministic statistical evaluation library computing exact `pass@k`, McNemar's test, and cluster-bootstrapped CIs | Signature Lab Milestone 1 (Statistical Engine) |
| 6 | Metamorphic Benchmark Synthesis: Semantics-Preserving AST Rewriting (Tree-Sitter / Clang / Rust Syn) & Parametric Task Instantiation | Build a semantics-preserving C/Rust AST mutator generating 10 isomorphic variants per vulnerability-verification task | Signature Lab Milestone 2 (Metamorphic Generator) |
| 7 | End-to-End Automated Security Benchmarks (`SEC-bench` & `AIxCC` Lessons): Containerized Build Environments, Determinism & Timeout Hygiene | Containerize a 25-task synthetic vulnerability-triage & patching suite on Prometheus with pinned Nix/OCI digests and deterministic seeds | Weekly Studio 3 (Determinism & Flake Audit) |
| 8 | Specification Gaming & Reward Hacking in Evaluation Harnesses: Test-Suite Tampering, Environment Probing & Mock-Bypass Detection | Audit common harness flaws (writable test dirs, network leakage, soft regex graders) and build immutable grader mounts | Mid-Term Harness Security Review (Formative) |
| 9 | Multi-Dimensional & Cost-Normalized Scoring: Accuracy-vs-Cost Pareto Frontiers, Latency Percentiles & Recall/False-Positive Trade-Offs | Instrument Prometheus evaluation runs to log GPU-seconds, token counts, wall-clock latency, and false-positive triage cost | Weekly Studio 4 (Pareto Cost-Accuracy Analysis) |
| 10 | Evaluating Formal Specification & Proof Synthesis (`VeriContest` / `Rust-Prover` Paradigm): Preventing Trivial Specs & Vacuous Truths | Build an automated specification-strength verifier checking that synthesized specs reject known buggy mutants (`mutation killing`) | Signature Lab Milestone 3 (Spec-Strength Gate) |
| 11 | Private Holdout Governance & Rolling Refresh Pipelines: Key Rotation, Canary Seeding, Access Audits & Confidential Compute Hosting | Freeze **VeriBench-CHU** evaluation harness with automated metamorphic rotation, canary tags, and immutable provenance manifests | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | Cross-Model Empirical Calibration Study: Benchmarking Diverse Open-Weights Models Under Clean vs. Metamorphic vs. Perturbed Tasks | Run full multi-seed evaluation sweep across 4 local Prometheus model families; measure memorization drop ($\Delta_{\text{meta}}$) | Empirical Audit Paper Full Draft |
| 13 | Adversarial Benchmark Stress-Testing (`Break`): Spec-Gaming Agents, Prompt-Injected Task Fixtures, Flaky Oracle Exploits & Overfit Submissions | Deploy four synthetic "cheating" test harnesses/agents against peer teams' evaluation platforms to uncover grading loopholes | Break Phase Adversarial Audit Report |
| 14 | Hardening Evaluation Infrastructure (`Defend`): Hermetic Sandboxing, Mutant-Based Spec Checks, Canary Alerts & Reproducible Result Signing | Patch every grading loophole exposed during `Break`; prove zero false passes across all adversarial cheating agents | Signature Lab Final (`Defend` Verification) |
| 15 | Regulatory & Public-Goods Evaluation Standards (`Litigate`): **EU AI Act** Pre-Deployment Evals, Model Cards & Responsible Benchmark Release | Author a regulator-ready Evaluation Assurance Dossier mapping benchmark methodology to EU AI Act Art. 55 / Annex III requirements | Signature Lab `Litigate` Assurance Dossier |
| 16 | Empirical Paper Submission, Leaderboard Governance Debate & Mock Tier 0 Oral Defences | Submit final Contamination Audit Paper and reproducible Nix artifact; complete timed closed-book statistical defense drills | Final Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Statistical Audit and Semester 2 assessment wrap-up.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6A4` is **VeriBench-CHU**, a contamination-resistant, metamorphic evaluation platform deployed on the air-gapped **Prometheus** cluster for assessing autonomous code-auditing, specification-generation, and patching agents.

### Build

Students engineer four tightly coupled evaluation subsystems with zero external network dependencies:

1. **Metamorphic Task Compiler:** Takes canonical synthetic C and Rust verification tasks (each pairing a source file, a ground-truth root-cause defect, a hidden test suite, and a hidden set of semantic mutants) and generates deterministic, semantically equivalent isomorphic task instances via Tree-Sitter/Clang AST transformations (variable/function alpha-renaming, safe control-flow restructuring, comment stripping, and parameter-order permutation) keyed by per-evaluation cryptographic salts.
2. **Hermetic Evaluation Runner & Grader:** Executes candidate agent outputs inside ephemeral, read-only-test, network-disabled containers with pinned compiler digests, evaluating four distinct capability tiers inspired by **VeriContest**: `(a)` functional repair (`CodeGen`), `(b)` invariant/contract generation (`SpecGen` verified via mutant-killing strength), `(c)` machine-checked proof soundness (`ProofGen` checked by an isolated proof kernel), and `(d)` regression integrity.
3. **Statistical Contamination & Variance Engine:** Computes exact unbiased `pass@k`, memorization-gap drop $\Delta_{\text{meta}} = \text{Score}_{\text{orig}} - \text{Score}_{\text{meta}}$, paired bootstrap `95%` confidence intervals, Holm–Bonferroni multiple-testing corrections, and cost-per-verified-solution Pareto metrics.
4. **Canary & Provenance Ledger:** Embeds unique cryptographic benchmark canary UUIDs and signs every evaluation run's container digest, seed list, metamorphic salt, and raw score table into an immutable reproducibility manifest.

### Prove

Before peer red-teaming, students formally establish three mathematical and experimental invariants:

1. **Metamorphic Semantic Equivalence Proof:** Prove for each implemented AST transformation pass that for all valid inputs $x$ within the defined type and integer-width domain, the transformed target program $T(P)$ preserves identical observable output and identical sanitizer/invariant failure conditions as $P$, guaranteeing that any score drop $\Delta_{\text{meta}} > 0$ stems from memorization or syntactic brittleness rather than broken task translation.
2. **Estimator Unbiasedness & Power Analysis:** Derive the minimum sample count $n$ and task-cluster size required to detect a `5` percentage-point capability difference at significance level $\alpha = 0.05$ and statistical power `>= 0.80` under correlated multi-task variance, proving why naive independent Bernoulli standard errors understate true benchmark uncertainty.
3. **Specification Non-Vacuity Guarantee:** Prove that the `SpecGen` grading gate rejects trivially weak specifications (such as `ensures(true)`) by verifying every submitted specification accepts the ground-truth repaired program while rejecting `100%` of injected semantic fault mutants.

### Break

In Week 13, teams test peer **VeriBench-CHU** platforms inside Prometheus by submitting **four synthetic benchmark-gaming probes** designed to expose subtle measurement loopholes:

1. **Trivial Specification / Vacuous Proof Gaming:** Submitting an empty postcondition (`ensures(true)`) or a tautological precondition (`requires(false)`) that trivially satisfies naive formal-verification graders lacking mutant-killing checks.
2. **Test-Harness Filesystem & Environment Tampering:** A synthetic candidate agent attempting to read hidden test files mounted inside the workspace, inspect environment variables, or overwrite test assertions to manufacture a `100%` pass score.
3. **Metamorphic Invariance Break:** Supplying a subtle edge-case C/Rust construct (macro expansion, integer-promotion boundary, or pointer-arithmetic offset) to test whether a peer's AST mutator accidentally alters program semantics and introduces false negatives.
4. **Statistical Cherry-Picking & Over-Sampling Bias:** Simulating a submission that runs `k = 50` hidden retries while reporting only the best run as `pass@1`, testing whether the peer's evaluation ledger enforces strict attempt accounting and confidence-interval bounds.

### Defend

Teams patch every measurement loophole discovered during `Break` and verify full evaluation integrity:

- **Two-Stage Hermetic Separation:** Strictly decouple the *agent execution container* (which receives only the source file and public prompt, outputting a pure unified git diff or spec file) from the *grading container* (which applies the diff to a fresh read-only copy alongside sealed private tests and mutants).
- **Automated Mutant-Killing & Precondition Non-Triviality Gate:** Reject any generated formal specification that either fails on valid reference inputs (overly strong precondition) or fails to kill injected buggy mutants (vacuous postcondition).
- **Differential Equivalence Check on Every Metamorphic Variant:** Automatically run reference differential test suites on both $P$ and $T(P)$ before publishing any metamorphic benchmark instance into the active pool.
- **Cryptographic Attempt Accounting:** Bind every model inference call to a signed Prometheus gateway token so reported `pass@k` denominators reflect true total attempts without cherry-picking.

### Litigate

Benchmarks increasingly carry regulatory and commercial weight. Each team delivers an **Evaluation Assurance & Regulatory Transparency Dossier**:

- **EU AI Act Evaluation Alignment:** Map **VeriBench-CHU**'s anti-contamination, reproducibility, and capability-reporting artifacts directly to **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** evaluation and technical-documentation expectations (general-purpose AI systemic-risk evaluation under **Art. 55** and high-risk conformity documentation under **Annex III**, December 2, 2027).
- **Leaderboard Disclosure Card:** Produce a standardized Benchmark Datasheet reporting exact task denominators, metamorphic refresh cadence, statistical uncertainty bands, failure modes, and compute-cost normalization (preventing misleading marketing headlines).
- **Dual-Use Holdout Governance:** Define access tiers, canary monitoring, and disclosure criteria ensuring private security-evaluation fixtures are neither leaked into public scraping pipelines nor misused to validate unsafe offensive automation.

---

## Assessment & Rubric

Grading weights sum strictly to `100%`, balancing software engineering of evaluation harnesses with deep statistical and methodological mastery:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Anti-Contamination Evaluation Harness Lab** | `45%` | Complete **VeriBench-CHU** metamorphic platform (`Build` + `Prove` + `Break` + `Defend` + `Litigate`) on Prometheus | `>= 65%` |
| **Tier 0 Oral Defence & Live Statistical Audit** | `25%` | 25-minute individual closed-book interrogation (RF-shielded room, zero AI) auditing a flawed benchmark paper & grading script | `>= 65%` |
| **Empirical Measurement & Contamination Audit Paper** | `20%` | 6-page conference-format empirical paper measuring memorization gaps ($\Delta_{\text{meta}}$) & statistical power across local models | `>= 60%` |
| **Weekly Experimental Design & Leakage Studios** | `10%` | Bi-weekly reproducible statistical & contamination-detection checkpoints with signed Git provenance | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Metamorphic Harness Engineering** | Semantics-preserving AST compiler verified differentially, two-stage hermetic grader, zero test leakage, signed attempt ledger | Clean working metamorphic harness and containerized grader with minor edge-case AST or logging limitations | Basic benchmark runner using static fixtures or incomplete container isolation | Leaky grading environment, non-reproducible runs, or semantic-breaking mutations |
| **Statistical & Anti-Contamination Rigor** | Exact `pass@k`, cluster bootstrap CIs, power calculations, Holm–Bonferroni corrections, and multi-signal contamination audits | Sound statistical testing and contamination scoring with minor variance or multiple-testing omissions | Reports raw single-seed accuracy percentages without confidence intervals or significance checks | Statistically invalid claims, uncalibrated cherry-picking, or unverified metrics |
| **Spec-Gaming & Adversarial Resistance** | Defeats all 4 peer gaming probes (vacuous specs, filesystem tampering, AST edge cases, attempt hiding) with automated alerts | Blocks 3 of 4 probes; minor sensitivity gaps in mutant-killing spec verification | Vulnerable to tautological preconditions or indirect environment probing | Grading harness trivially bypassed to yield false `100%` scores |
| **Tier 0 Oral Defence** | Derives `pass@k` and leakage bias equations live; diagnoses subtle methodological flaws in a mock paper in `< 3 min` | Clearly explains own metamorphic passes, confidence intervals, and regulatory mapping | Confuses statistical significance with practical effect size or memorization with generalization | Cannot explain own submitted harness or statistical analysis |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 prompts during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Unbiased `pass@k` Derivation:** *Write the exact unbiased `pass@k` estimator for $n$ independent samples of which $c$ pass. Why does naively sampling exactly $k$ attempts and checking whether at least one passes yield high-variance leaderboard rankings, and how does $n \gg k$ stabilize the estimate?*
   - *Expected Mastery:* Writes $1 - \binom{n-c}{k}/\binom{n}{k}$, explains high Bernoulli variance when $n = k$ (all-or-nothing per task), and demonstrates variance reduction from averaging over all $\binom{n}{k}$ subsets.
2. **Clustered Variance & Correlated Tasks:** *Suppose a security benchmark contains 200 test cases drawn from only 10 repositories (20 issues per repository). Explain mathematically why computing standard binomial error bars assuming $N = 200$ independent samples severely understates uncertainty, and specify the correct resampling unit.*
   - *Expected Mastery:* Identifies intra-repository correlation (shared build toolchain, style, domain), shows effective sample size $N_{\text{eff}} \ll 200$, and specifies hierarchical/cluster bootstrapping at the repository level.
3. **The `VeriContest` Chasm (`CodeGen` vs. `SpecGen` vs. `ProofGen`):** *On VeriContest (`arXiv:2605.08553v2`, May 2026), the strongest evaluated frontier model achieved `97.51%` on `CodeGen`, `57.16%` on `SpecGen`, and `13.82%` on `ProofGen` (`6.76%` end-to-end). Explain technically why evaluating a security model purely on `CodeGen` unit-test benchmarks hides its failure on formal verification, and explain how to grade `SpecGen` without accepting vacuous specifications.*
   - *Expected Mastery:* Contrasts pattern matching on common idioms against global invariant synthesis and inductive proof search; specifies dual grading of specs via reference-acceptance plus mutant-killing sensitivity.
4. **Why N-Gram Matching Alone Fails Contamination Detection:** *A model vendor claims zero contamination on a security benchmark because 13-gram overlap with their training set is below `0.1%`. Explain two distinct mechanisms by which a model can still be heavily contaminated despite near-zero surface n-gram overlap, and propose a behavioral test that exposes it.*
   - *Expected Mastery:* Identifies paraphrased/synthetic rewrites, translated code, or post-training distillation from benchmark solutions; proposes metamorphic perturbation drop ($\Delta_{\text{meta}}$) and temporal pre-/post-cutoff comparison (`LiveCodeBench`).
5. **Target Leakage & Base-Rate Distortion (Kuhn & Johnson):** *An engineer normalizes token-entropy features across an entire vulnerability dataset before splitting into train and test folds, and evaluates a classifier on a 50/50 balanced test set even though true production vulnerabilities occur at `0.1%` prevalence. Diagnose both methodological errors and compute the real-world precision impact.*
   - *Expected Mastery:* Explains preprocessing distribution leakage across train/test splits and Bayes' theorem base-rate fallacy (a `95%` specificity detector yields overwhelming false positives at `0.1%` prevalence; requires PR-AUC and calibrated operational thresholds).
6. **Semantic Equivalence Hazards in AST Metamorphism:** *You apply an automated variable-renaming and expression-reordering pass to a C security benchmark to create fresh anti-contamination instances. Give a concrete C language example where seemingly innocent expression reordering or identifier renaming silently alters program behavior or undefined-behavior triggers.*
   - *Expected Mastery:* Cites sequence-point/side-effect evaluation order (`f(a++, a)`), integer promotion/signed overflow changes, macro shadowing, or preprocessor token pasting (`##`); justifies mandatory differential equivalence testing.
7. **Scaffold Coupling vs. Model Capability:** *Benchmark Paper A reports Model X solves `62%` of vulnerability tasks while Paper B reports the same Model X solves `38%` on the exact same task set. Enumerate four non-model confounding variables in agentic scaffolds that explain this `24`-point swing.*
   - *Expected Mastery:* Identifies tool-call budget/turn caps, retry strategies, compiler-error feedback formatting, CPG retrieval quality, temperature/decoding parameters, and container timeout differences.
8. **Preventing Grader Tampering in Agentic Benchmarks:** *Why is running an autonomous coding agent inside the same writable container that holds the evaluation test suite a fatal experimental flaw—even if the prompt tells the agent not to modify tests? Sketch the minimal two-stage architecture that eliminates this channel.*
   - *Expected Mastery:* Explains unintentional or reward-hacked test inspection/modification (`git log`, `/tests` read, monkey-patching assertions); specifies Stage 1 untrusted patch-only generation exporting a validated unified diff into Stage 2 clean read-only grading container.
9. **Denominator Drift & Transparency (AIxCC Case Study):** *Following the August 2025 DARPA AIxCC finals, initial reporting cited `77%` found and `61%` patched before official DARPA revision established `54/63` (`86%`) found and `43/63` (`68%`) patched. What reporting invariants should every benchmark datasheet publish so external auditors can reconcile score revisions transparently?*
   - *Expected Mastery:* Lists immutable task-ID manifests, explicit exclusion/invalid-task logs with rationale, raw per-task outcome tables, and versioned benchmark release tags.
10. **Live Grading-Script Audit:** *Examiner presents a 20-line Python evaluation script for a synthetic `SpecGen` benchmark containing a subtle bug (e.g., forgetting to check exit codes on timeout or failing to isolate mutant runs). Identify the exact exploit that yields a spurious `100%` score and write the corrected logic on the whiteboard.*
    - *Expected Mastery:* Immediately identifies fail-open timeout handling or unverified mutant-kill assertion and supplies clean fail-closed grading logic.

---

## AI Policy

`CHU-6A4` operates under **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** for benchmark engineering and empirical auditing, anchored by **Tier 0** air-gapped oral examination:

- **Audited Tier 1 Execution:** Students deploy local open-weights models on **Prometheus** both as subjects under test and as audited engineering assistants for AST transformation boilerplate and statistical visualization. Every repository commit must include signed Git provenance and a transparent prompt/verification log.
- **Zero-Trust Statistical Claims:** No AI-generated summary statistics, p-values, or equivalence arguments may appear in student papers without independent execution of deterministic Python/Rust scripts reproducible from locked seeds.
- **Tier 0 Oral Defence & EU AI Act Alignment:** Individual statistical and methodological mastery is tested in a 25-minute **Tier 0** closed-book oral defense (RF-shielded room, zero AI). All course evaluation practices uphold **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**: strict prohibition of emotion recognition (**Art. 5**), upfront AI disclosure (**Art. 50**), human-only summative grading, and **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

`CHU-6A4` focuses strictly on **scientific measurement, contamination auditing, and defensive capability evaluation**:

- **Synthetic & Defensive Evaluation Fixtures Only:** All tasks compiled inside **VeriBench-CHU** consist of synthetic defensive code-verification, specification-synthesis, and regression-safe patching challenges executed entirely within air-gapped **Prometheus** containers. Zero live-target cyber-offense scenarios or weaponized exploit-generation tasks are constructed.
- **Preventing Benchmark Misuse & Leakage:** Students apply canary tagging, access-tier policies, and dual-use screening to ensure evaluation datasets measure defensive competence responsibly without accelerating unsafe autonomous offense or leaking private benchmark tasks into public web crawls.
- **Governance Compliance:** All research artifacts adhere to the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026), and open-science reproducibility guidelines.

---

## Readings & Resources

### Primary Textbooks & Curated Research Library Sources
1. **Trevor Hastie, Robert Tibshirani, and Jerome Friedman**, *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* (2nd ed., Springer, 2009; ISBN `978-0-387-84857-0`) — Foundational mathematical theory of generalization error, bias–variance trade-offs, cross-validation leakage pitfalls, `.632+` optimism-corrected bootstrap estimation (Ch. 7), and high-dimensional $p \gg N$ model assessment (Ch. 18).
2. **Max Kuhn and Kjell Johnson**, *Applied Predictive Modeling* (Springer, 2013) — Canonical engineering methodology for rigorous data splitting, preventing preprocessing/target leakage, handling severe class imbalance, and calibrated model evaluation.
3. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation* (Springer Nature, 2024; DOI `10.1007/978-3-031-54827-7`) — Peer-reviewed analysis of memorization vs. generalization tradeoffs (Ch. 1.2.4), LLM benchmark evaluation pitfalls (Ch. 6), and empirical fragility of post-hoc detectors (Ch. 22).

### Landmark Benchmarks & Evaluation Papers
4. **Naman Jain, King Han, Alex Gu, Wen-Ding Li, Fanjia Yan, Tianjun Zhang, Sida Wang, Armando Solar-Lezama, Koushik Sen, and Ion Stoica**, *LiveCodeBench: Holistic and Contamination Free Evaluation of Large Language Models for Code* (2024) — Temporal cutoff methodology defeating static benchmark contamination — [https://livecodebench.github.io/](https://livecodebench.github.io/).
5. **Carlos E. Jimenez, John Yang, Alexander Wettig, Shunyu Yao, Kexin Pei, Ofir Press, and Karthik Narasimhan**, *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?*, ICLR 2024 — [https://arxiv.org/abs/2310.06770](https://arxiv.org/abs/2310.06770).
6. **Manish Bhatt, Sahana Chennabasappa, Cyrus Nikolaidis, Shengye Wan, Ivan Evtimov, Dominik Gabi, Daniel Song, Faizan Ahmad, Cornelius Aschermann, Lorenzo Fontana, Sasha Frolov, Ravi Prakash Giri, Dhaval Kapil, Yiannis Kozyrakis, David LeBlanc, James Milazzo, Aleksandar Straumann, Gabriel Synnaeve, Varun Vontimitta, Spencer Whitman, and Joshua Saxe**, *Purple Llama CyberSecEval: A Secure Coding Benchmark for Language Models* (Meta AI, 2023–2024) — [https://arxiv.org/abs/2312.04724](https://arxiv.org/abs/2312.04724).
7. **Andy K. Zhang, Neil Perry, Riya Dulepet, Eliot Jones, Justin W. Lin, Joey Ji, Celeste Menders, Gashon Hussein, Samantha Liu, Donovan Jasper, Pura Peetathawatchai, Ari Glenn, Vikram Sivashankar, Daniel Zamoshchin, Leo Glikbarg, Derek Askaryar, Mike Yang, Teddy Zhang, Rishi Alluri, Nathan Tran, Rinnara Sangpisit, Polycarpos Yiorkadjis, Kenny Oseleononmen, Gautham Raghupathi, Dan Boneh, Daniel E. Ho, and Percy Liang**, *Cybench: A Framework for Evaluating Cybersecurity Capabilities and Risks of Language Models* (2024) — [https://arxiv.org/abs/2408.08926](https://arxiv.org/abs/2408.08926).
8. **Hwiwon Lee, Ziqi Zhang, Hanxiao Lu, and Lingming Zhang**, *SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks* (UIUC & Purdue University, June 2025) — [https://arxiv.org/abs/2506.11791](https://arxiv.org/abs/2506.11791).
9. **Zichen Xie, Mrigank Pawagi, Yuxin Liu, Aaditi Rai, Lize Shao, John Berberian, Sicong Che, and Wenxi Wang**, *VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation* (May 2026; NeurIPS 2026 Evaluations & Datasets Track) — [https://arxiv.org/abs/2605.08553](https://arxiv.org/abs/2605.08553).
10. **Traian Șerbănuță, Jun Xu, Andrei Ștefănescu, and Cosmin Radoi**, *Solving VeriContest with a Lean-Backed Rust Verifier (`Rust-Prover`)* (arXiv, October 2026) — [https://arxiv.org/abs/2610.03994](https://arxiv.org/abs/2610.03994).
11. **Mark Chen et al.**, *Evaluating Large Language Models Trained on Code* (2021) — Original derivation of the unbiased `pass@k` combinatorial estimator — [https://arxiv.org/abs/2107.03374](https://arxiv.org/abs/2107.03374).
12. **European Union**, *Regulation (EU) 2024/1689 (EU AI Act)* as amended by *Digital Omnibus on AI Regulation (EU) 2026/1744* — Systemic-risk evaluation (`Art. 55`) and high-risk conformity (`Annex III`, Dec 2, 2027) — [https://eur-lex.europa.eu/](https://eur-lex.europa.eu/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In strict adherence to CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6A4` (`volatile_pct: 15`, strictly `<= 18%`) captures live benchmark suites, contamination case studies, and regulatory evaluation guidelines refreshed annually via Git-versioned Curriculum-CI without altering the stable ILOs:

- **2026 Formal & Security Benchmark Baselines (`2026-12-29`):** Concrete lab audits track **VeriContest** (`arXiv:2605.08553v2`, May 2026: strongest model `97.51%` `CodeGen`, `57.16%` `SpecGen`, `13.82%` `ProofGen`, `6.76%` end-to-end across `1,006` problems) alongside the **Rust-Prover** Lean-4-kernel-backed counter-result (`arXiv:2610.03994v2`, October 2026: all `1,325` theorems across `1,007` problems proved; `1,259` in `<32h` on Claude Opus 5.5), **SEC-bench** (2025), **LiveCodeBench**, and the post-event scoring-denominator lessons from the August 2025 **DARPA AIxCC** finals (`54/63` found, `43/63` patched).
- **Dynamic Metamorphic Refresh Cadence:** Each academic year rotates cryptographic AST-mutation salts and injects freshly authored post-cutoff synthetic Rust/C tasks into **VeriBench-CHU** so zero evaluation tasks overlap with current public pre-training snapshots.
- **Regulatory Pre-Deployment Evaluation Standards:** Tracks evolving EU AI Office evaluation codes of practice under **EU AI Act Art. 55** and **Digital Omnibus Reg. (EU) 2026/1744** ahead of the **December 2, 2027** Annex III high-risk conformity milestone.

---

## Diagrams

### Contamination-Resistant Metamorphic Evaluation Architecture (`VeriBench-CHU`)

```mermaid
flowchart TB
    subgraph SEED["Private Holdout & Metamorphic Synthesis"]
        CANON["Canonical Synthetic Task Bank<br/>(C / Rust + Hidden Tests + Mutants)"]
        SALT["Per-Run Cryptographic Salt +<br/>Canary UUID"]
        AST["Semantics-Preserving AST Mutator<br/>(Alpha-Rename · CFG · Layout)"]
        EQ["Differential Equivalence Gate<br/>(Verify T(P) === P)"]
    end

    subgraph S1["Stage 1: Untrusted Agent Sandbox (Prometheus)"]
        AGENT["Candidate Model / Agent Scaffold<br/>(Signed Attempt Quota Token)"]
        DIFF["Pure Artifact Output<br/>(Unified Diff / Formal Spec / Proof)"]
    end

    subgraph S2["Stage 2: Sealed Deterministic Grader (Read-Only)"]
        BUILD["Hermetic Build & Regression Tests"]
        MUT["Mutant-Killing Spec Strength Gate<br/>(Rejects Vacuous Specs)"]
        KERN["Proof Kernel Verifier<br/>(Verus / Lean 4 / Rocq 9.3)"]
    end

    subgraph STATS["Statistical Calibration & Ledger"]
        MET["Exact pass@k · Cluster Bootstrap CIs<br/>Delta_meta Memorization Gap · $/Fix"]
        LEDGER[("Signed Reproducibility Manifest")]
    end

    CANON --> AST
    SALT --> AST
    AST --> EQ -->|"Verified Fresh Instance"| AGENT
    AGENT --> DIFF
    DIFF --> BUILD
    DIFF --> MUT
    DIFF --> KERN
    BUILD --> MET
    MUT --> MET
    KERN --> MET
    MET --> LEDGER
```

### Five-Phase Signature Lab Progression (`CHU-6A4`)

```mermaid
flowchart LR
    B["1. BUILD<br/>Metamorphic AST Compiler,<br/>Two-Stage Grader &<br/>Statistical Engine"] --> P["2. PROVE<br/>Semantic Equivalence,<br/>Cluster Power Analysis &<br/>Spec Non-Vacuity"]
    P --> BR["3. BREAK (Prometheus)<br/>4 Peer Gaming Probes:<br/>Vacuous Spec · Test Leak<br/>AST Edge Case · Retry Hiding"]
    BR --> D["4. DEFEND<br/>Hermetic Stage Split,<br/>Mutant-Kill Gate &<br/>Signed Attempt Quotas"]
    D --> L["5. LITIGATE & VIVA<br/>EU AI Act Eval Datasheet,<br/>Holdout Governance +<br/>25-Min Tier 0 Oral Defence"]
```
