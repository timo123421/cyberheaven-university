---
code: "CHU-6S1"
title: "Paper Replication & Artifact Evaluation"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "1-2-2"
ai_tier: "Tier 1"
labs:
  - "Foundry"
  - "Prometheus"
prerequisites:
  - "CHU-504"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Independent Paper Replication & Artifact Package": 40
  "Shadow Artifact Evaluation Committee (AEC) Dossiers": 25
  "Oral Defence & Live Artifact Perturbation": 20
  "Weekly Critique Memos & Statistical Audits": 15
volatile_pct: 14
image: "../../assets/images/courses/chu-6s1.webp"
last_verified: "2026-12-29"
---

# `CHU-6S1`: Paper Replication & Artifact Evaluation

![CHU-6S1 Paper Replication and Artifact Evaluation](../../assets/images/courses/chu-6s1.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `1-2-2` | **Tier 1** (Audited AI) | Foundry, Prometheus | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

Empirical cybersecurity science lives or dies on whether independent engineers can re-execute a published claim on clean hardware and arrive at the same measurements, security bounds, and statistical conclusions. Yet over the past decade, systematic audits have repeatedly exposed a chronic reproducibility gap across computer systems and security research. When Christian Collberg and Todd Proebsting audited 601 systems papers in 2016, only 32.3% could be built and executed out of the box within thirty minutes; nearly half suffered from missing dependencies, unarchived repositories, or silent build rot. Seven years later, Daniel Olszewski and colleagues at ACM CCS 2023 demonstrated that machine-learning security papers published at Tier-1 security conferences still routinely fail independent reproduction due to undocumented preprocessing pipelines, unfixed random seeds, missing datasets, and non-hermetic GPU environments. Simultaneously, Daniel Arp and colleagues at USENIX Security 2022 cataloged ten subtle methodological pitfalls—including data snooping, temporal leakage, sampling bias, base-rate neglect, and inappropriate baselines—that invalidate empirical claims even when the published code compiles cleanly.

By the time CyberHeaven University's first M.Sc. FCAD cohorts graduate in Summer 2029 and advance toward the 2031 engineering horizon, reproducibility is no longer an optional academic courtesy: it is a hard scientific, regulatory, and supply-chain prerequisite. Large language models and autonomous cyber reasoning systems (CRS) now generate thousands of synthetic proofs, fuzzing harnesses, and experimental plots per week, while empirical evaluations such as **VeriContest (`arXiv:2605.08553v2`, May 2026, 1,006 problems)** demonstrate a sharp cliff for the strongest evaluated model (`GPT-5.5`) between natural-language-to-code generation (`97.51%`) and formal specification (`57.16%`), proof synthesis (`13.82%`), or end-to-end verified synthesis (`6.76%`). In parallel, European statutory regimes—including the EU Cyber Resilience Act (Reg. (EU) 2024/2847, with Art. 14 active September 11, 2026 and full CE conformity plus Art. 24(3) open-source steward duties active December 11, 2027) and the EU AI Act Digital Omnibus (Reg. (EU) 2026/1744, setting Annex III high-risk conformity for December 2, 2027 and Annex I for August 2, 2028)—require verifiable, repeatable technical evidence rather than irreproducible laboratory anecdotes.

`CHU-6S1` sits at the heart of the M.Sc. FCAD **Cross-Track Seminar Pool**. Every M.Sc. FCAD candidate completes **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, with a constitutional mandate to select **at least one seminar strictly outside their primary specialization Track (`A–F`)** to dismantle disciplinary silos before entering `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). In `CHU-6S1`, students from Tracks A through F operate as a live Shadow Artifact Evaluation Committee (AEC) modeled directly on ACM Artifact Review and Badging v1.1, USENIX Security, and IEEE S&P artifact evaluation workflows. Students package, audit, independently replicate, stress-test, and cryptographically attest real security research artifacts across empirical cloud measurement, malware/ransomware telemetry, cryptography-ML intersections, formal verification, and systems security inside HeavenForge's **Foundry** and **Prometheus** laboratories.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable core of `CHU-6S1` (`>= 86%` of seminar credit) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (Artifact Evaluation & Badging Governance):** Apply ACM Artifact Review and Badging v1.1 criteria (*Artifacts Available*, *Artifacts Evaluated — Functional / Reusable*, and *Results Validated — Reproduced / Replicated*) alongside USENIX Security and IEEE S&P AEC standards to deliver rigorous, fair, and actionable peer reviews of security research artifacts.
2. **ILO-2 (Hermetic Packaging & Bit-for-Bit Reproducibility):** Engineer purely functional, declarative build and execution environments using Nix flakes, pinned container digests, and deterministic toolchains (eliminating timestamps, locale drift, and unpinned network fetches) to achieve bit-for-bit reproducible research artifacts anchored in SLSA v1.2 Build L3 and Source L3/L4 controls.
3. **ILO-3 (Methodological & Statistical Validity Auditing):** Detect and quantify experimental threats to internal, external, and construct validity—including Arp et al.'s ten ML-security pitfalls (data snooping, temporal leakage, spurious correlations, base-rate fallacy), seed-cherry-picking, survivorship bias, and uncalibrated confidence intervals—across empirical cloud, malware, and cryptographic studies.
4. **ILO-4 (Independent Clean-Room Replication):** Reproduce published numerical claims using author-supplied artifacts and independently replicate core experimental findings via clean-room re-implementation on isolated Foundry/Prometheus hardware, rigorously diagnosing and reporting any statistically significant divergences.
5. **ILO-5 (Supply-Chain Provenance & Machine-Checked Artifact Hygiene):** Generate signed Software and AI Bills of Materials (SBOM/AgBOM), cryptographic archival bundles (DOI-ready manifests), and provenance attestations satisfying SLSA v1.2 Build L3 (isolated build platform with unforgeable provenance) and Source L4 (enforced two-party review over protected branches).
6. **ILO-6 (Scientific Communication, Stewardship & Regulatory Evidence):** Author publication-grade replication reports, constructive AEC rebuttal dialogues, and regulatory evidentiary briefs mapping scientific reproducibility directly to EU CRA open-source stewardship (Art. 24(3)), Linux Foundation Coordinated Vulnerability Disclosure (CVD), and EU AI Act technical documentation duties.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-3` | Shadow AEC Dossiers + Weekly Critique Memos | Cybersecurity Researcher |
| `ILO-2`, `ILO-5` | Independent Paper Replication & Artifact Package (`Build`, `Defend`) | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-4` | Independent Replication Package (`Prove`, `Break`) + Oral Defence | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-6` | Shadow AEC Dossiers + `Litigate` Regulatory Evidence Brief + Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisite (Strictly Earlier Semester)

- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Supplies scientific hypothesis formulation, Popperian falsification, experimental design, research-ethics governance, and dual-use screening rules. `CHU-6S1` translates `CHU-504`'s methodological principles directly into executable build graphs, statistical replication scripts, and formal Artifact Evaluation Committee adjudications.

### Math-to-Metal & Cross-Track Links

`CHU-6S1` operationalizes CyberHeaven University's **Math-to-Metal Traceability** doctrine by forcing statistical claims, cryptographic bounds, and formal proofs to compile and survive deterministic re-execution on real silicon:

1. **Purely Functional Deployment Theory $\to$ Deterministic Compilers (`Foundry`):** Grounded in Eelco Dolstra's purely functional software deployment model (2006) and Chris Lamb & Stefano Zacchiroli's reproducible-builds taxonomy (2022), every dependency graph is modeled as a cryptographic hash tree (`/nix/store`) rather than mutable OS state, directly connecting dependency mathematics to compiler flags (`SOURCE_DATE_EPOCH`, deterministic archive ordering, `-fdebug-prefix-map`).
2. **Statistical Power & Anti-Leakage Math $\to$ Empirical Security Datasets (`Prometheus`):** Empirical measurement studies—such as comparative cryptographic/performance evaluations of ransomware binaries (Davis / Splunk SURGe 2022), multi-tenant cloud misconfiguration measurements (Sood 2021/2023), and cryptography-ML proceedings (Dolev & Lodha / CSCML 2017)—are re-tested with bootstrap confidence intervals, non-parametric rank tests, and strict temporal train/test splits so subtle data leakage or hardware-jitter artifacts cannot masquerade as security gains.
3. **Cross-Track Anti-Silo Bridge (`Tracks A–F` $\to$ `CHU-701` / `CHU-702`):** A Track B cryptographer assigned to evaluate a Track A fuzzing artifact, or a Track F governance specialist auditing a Track D Lean 4/Rocq proof archive, learns the hard verification mechanics of another discipline. Every artifact surviving `CHU-6S1` serves as the structural template for the student's `CHU-702` M.Sc. Thesis or Landmark Artifact defense.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S1` pairs weekly seminar readings with hands-on Foundry/Prometheus replication studios:

| Week | Seminar Topic & Methodological Theory | Foundry / Prometheus Studio & Replication Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of the Reproducibility Crisis: Collberg & Proebsting (2016), Olszewski et al. (CCS 2023) & CHU Cross-Track Pool Rules | Select target Tier-1 security paper (IEEE S&P / USENIX Security / ACM CCS / NDSS) outside primary Track where feasible; inspect archival availability | Paper Selection Charter & Scope Memo |
| 2 | ACM Artifact Review & Badging v1.1 (*Available*, *Functional*, *Reusable*, *Reproduced*, *Replicated*) vs. USENIX/S&P AEC Rubrics | Deconstruct two published AEC appendices and artifact READMEs; audit dependency completeness and hardware claims | Critique Memo 1 (Badging Gap Analysis) |
| 3 | Purely Functional Deployment (`Dolstra 2006`) & Reproducible Builds (`Lamb & Zacchiroli 2022`): Eliminating Non-Determinism | Port a fragile open-source security tool into a pinned Nix flake; diff binary outputs across two clean Foundry build hosts | Studio Checkpoint 1 (Bit-for-Bit Build Proof) |
| 4 | SLSA v1.2 Build Track (`L0–L3`) & Source Track (`L1–L4`): Isolated Builders, Continuous Controls (`Source L3`) & Two-Party Review (`Source L4`) | Configure ephemeral Foundry CI runners emitting signed SLSA v1.2 Build L3 provenance + Source L4 two-party protected branch policy | Artifact Provenance Pipeline Commit |
| 5 | ML-Security Evaluation Pitfalls (`Arp et al. USENIX Security 2022`): Data Snooping, Sampling Bias & Temporal Leakage | Audit a published ML-for-security or cryptography-ML artifact (`CSCML` lineage) on Prometheus for temporal leakage and label contamination | Critique Memo 2 (10-Pitfall Audit Matrix) |
| 6 | Empirical Cloud & Systems Measurement Methodology (`Sood 2021/2023`): Confounders, Telemetry Drift & Multi-Tenant Noise | Reconstruct synthetic cloud-isolation benchmarks inside isolated Prometheus/Foundry pods; measure variance across 30 runs | Studio Checkpoint 2 (Measurement Variance Report) |
| 7 | Empirical Malware & Cryptographic Benchmarking (`Davis / Splunk SURGe 2022`): Safe Synthetic Corpus Design & Fair Baselines | Replicate cryptographic throughput and behavioral feature-extraction measurements strictly on synthetic benign/test corpora in Foundry | Critique Memo 3 (Baseline Fairness Audit) |
| 8 | Statistical Rigor in Security Experiments: Bootstrap CIs, Multiple-Hypothesis Corrections, Effect Sizes & Power Analysis | Re-compute all headline tables/figures of the chosen target paper with raw variance bars and Holm-Bonferroni corrections | Mid-Term Replication Status Brief |
| 9 | Formal-Proof Artifact Evaluation: Auditing Lean 4, Rocq 9.3.0 & Verus Archives for Zero Proof Stubs, Axioms & Trusted Computing Base | Run automated Foundry axiom/kernel-checker audits on a Track D proof artifact; inspect TCB trust assumptions | Studio Checkpoint 3 (Proof-Archive Audit) |
| 10 | Adversarial Ablation & Sensitivity Analysis: Breaking Fragile Seeds, Hyperparameter Overfitting & Hardware-Specific Timing Claims | Execute systematic `Break` perturbations against the target paper's artifact (seed sweeps, dataset shifts, thread/CPU throttling) | Adversarial Ablation Log (Prometheus) |
| 11 | Clean-Room Independent Replication (`Replicated` Badge Standard): Implementing Core Claims Without Author Code | Implement a minimal clean-room Rust/Python replica of the target paper's central experiment and compare statistical equivalence | Clean-Room Replication Diff Bundle |
| 12 | Shadow Artifact Evaluation Committee — Round 1 (Blind Review of Peer Artifacts): Functional & Reusable Scoring | Serve as primary and secondary AEC reviewer for two peer teams' packaged artifacts in Foundry; log reproducible failure tickets | Shadow AEC Review Dossier 1 |
| 13 | Author Rebuttal, Remediation & Artifact Hardening (`Defend`): Turning Functional Prototypes into Archival Reusable Artifacts | Resolve all Shadow AEC defect tickets; ship hardened Nix/OCI bundle, deterministic plots, SBOM/AgBOM & SLSA v1.2 Build L3 / Source L4 attestations | Hardened Reusable Artifact Release (v1.0) |
| 14 | Shadow Artifact Evaluation Committee — Round 2 (Final Badging Adjudication & Consensus Calibration) | Convene structured Shadow AEC program-committee meeting; reconcile inter-reviewer score variance and vote on ACM v1.1 badges | Final Shadow AEC Consensus Dossier |
| 15 | Regulatory & Legal Evidence (`Litigate`): CRA Art. 24(3) OSS Stewardship, EU AI Act Art. 50/Annex III Evidence & LF CVD Disclosure | Draft an evidentiary compliance memo and (where an upstream bug was uncovered) a Linux Foundation CVD advisory without public harm | Regulatory Evidence & CVD Brief |
| 16 | Replication Symposium & Mock Oral Defences: Presenting Divergences Constructively & Live Artifact Perturbation | Present 15-minute replication findings to cross-track faculty/peers; undergo timed practice interrogation on own build/stat code | Final Replication Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent archival check; Weeks 18–20 = individual 30-minute Oral Defence with live artifact/build-graph perturbation and final grade verification.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6S1` is **The Hermetic Artifact Evaluation & Independent Replication Crucible**, executed across HeavenForge's **Foundry** (reproducible build nodes, HSM signing, Nix runners) and **Prometheus** (isolated GPU/CPU evaluation cluster). Each student (or cross-track pair combining distinct Tracks `A–F`) selects a recent peer-reviewed security paper from IEEE S&P, USENIX Security, ACM CCS, or NDSS published within the preceding 36 months and drives it through all five phases under **Tier 1 audited AI rules**.

### Build

Students construct a completely hermetic, self-contained **Replication & Evaluation Harness** around their selected paper inside Foundry and Prometheus:

1. **Declarative Environment Lock:** Capture every compiler, library, Python/Rust/C toolchain, CUDA runtime, and evaluation script inside a pinned Nix flake (`flake.lock`) and reproducible OCI container image with zero live internet access during build or execution (`--network=none`).
2. **Data & Benchmark Sanitization:** Replace any unavailable, proprietary, or unsafe external datasets with verified archival snapshots (pinned by SHA-256) or explicitly parameterized synthetic benchmarks matching the published paper's distributional properties.
3. **One-Command Reproduction Pipeline:** Engineer a deterministic orchestration entry point (`make reproduce-all` / `nix run .#reproduce`) that builds all binaries, runs baseline and proposed experiments with logged random seeds, and regenerates every table and figure directly from raw JSON/CSV telemetry outputs—eliminating manual spreadsheet copying.
4. **Clean-Room Core Replica:** Independently implement the paper's central algorithmic or measurement claim (e.g., an empirical cloud-posture scanner, a cryptographic-ML classifier evaluation loop, or a binary-analysis feature pipeline) from the prose specification alone to test *Results Replicated* beyond *Results Reproduced*.

### Prove

Before attempting to falsify or break the paper's claims, students establish formal and statistical reproducibility invariants:

1. **Bit-for-Bit Build Equivalence:** Execute two independent builds on distinct Foundry worker nodes with differing hostnames, wall-clock dates, and CPU core counts, proving identical SHA-256 digests across compiled artifacts via `diffoscope` (`0` unexplained byte differences).
2. **Data-Split & Anti-Leakage Invariants:** Write automated verification assertions confirming zero train/test overlap, strict chronological ordering for time-evolving security datasets (defeating Arp et al.'s temporal-snooping pitfall), and deterministic seed propagation across CPU/GPU threads.
3. **Statistical Reproduction Bounds:** Prove whether the reproduced metrics fall within the published paper's stated margins using two-sided bootstrap confidence intervals (`95%` and `99%`), paired non-parametric Wilcoxon signed-rank tests, and explicit effect-size reporting rather than single-run point averages.
4. **TCB & Axiom Accounting (Formal Artifacts):** Where the target paper includes Lean 4, Rocq 9.3.0, or Verus proofs, invoke the kernel axiom checker (`#print axioms` / `Print Assumptions`) to verify zero unchecked axioms and zero proof stubs.

### Break

Students transition into adversarial methodological reviewers, systematically stress-testing the published claims and a peer team's artifact to uncover hidden fragility:

1. **Seed, Ordering & Hyperparameter Perturbation:** Sweep ten previously untested random seeds, shuffle input ingestion order, and vary non-default hyperparameters to detect cherry-picked runs or brittle convergence claims.
2. **Pitfall Injection & Baseline Challenge:** Audit the artifact against all ten pitfalls of Arp et al. (USENIX Security 2022) and empirical measurement confounders (e.g., unmeasured cloud-API throttling from Sood 2021/2023 or synthetic encryption-buffer artifacts in ransomware benchmarking from Davis / Splunk SURGe 2022). Construct a stronger, properly tuned classical baseline to test whether the paper's claimed advantage survives fair comparison.
3. **Environment & Supply-Chain Break Test:** Attempt to break a peer team's Nix/container build during Shadow AEC Round 1 by running it on an air-gapped node with a shifted system clock, non-UTF-8 locale, restricted `/tmp` quota, and read-only source mount—documenting every implicit host dependency or silent network callout.
4. **Divergence Triage:** When a published claim fails to replicate, isolate the exact root cause (undocumented preprocessing script, hardware-specific timing artifact, compiler optimization drift, or genuine mathematical error in the paper) with minimal reproducible counterexamples.

### Defend

Students remediate every failure exposed during adversarial ablation and Shadow AEC Round 1, hardening their artifact package to publication-ready **ACM Artifacts Evaluated — Reusable** and **SLSA v1.2** standards:

- **Zero-Drift Archival Packaging:** Patch all implicit host assumptions, eliminate non-deterministic timestamps and unordered filesystem globs, document exact hardware/RAM/runtime budgets, and bundle a 5-minute smoke-test target (`make smoke`) alongside the full reproduction suite.
- **SLSA v1.2 Build L3 & Source L4 Provenance:** Run the final artifact build inside Foundry's isolated ephemeral runners to emit unforgeable **SLSA v1.2 Build L3** provenance attestations signed via Sigstore/Foundry HSM, while enforcing **SLSA v1.2 Source L3** (continuous technical branch controls) and **Source L4** (mandatory two-party cryptographic review on all protected branch merges) on the replication repository.
- **Complete SBOM & AgBOM Disclosure:** Emit machine-readable CycloneDX/SPDX Software Bills of Materials plus an AI Bill of Materials (AgBOM) cataloging every pretrained checkpoint, evaluation dataset hash, and Tier 1 AI prompt-log digest used during packaging.
- **Constructive Reproducibility Patch:** Package clean upstream pull requests or artifact-errata patches that fix dependency rot without altering the original authors' scientific intent.

### Litigate

Reproducible artifacts carry direct academic, ethical, and statutory consequences. Each student delivers a formal **Artifact Adjudication & Stewardship Dossier**:

- **Shadow AEC Consensus Report:** Deliver a complete, double-blind-style Artifact Evaluation Committee review adhering to ACM v1.1 badge definitions, distinguishing clearly between engineering friction (solvable via author rebuttal) and fundamental scientific non-reproducibility.
- **EU CRA Open-Source Stewardship & Art. 14 Assessment:** Analyze how packaging and redistributing a third-party research artifact interacts with **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Art. 24(3)** open-source software steward obligations (active December 11, 2027) and **Art. 14** vulnerability reporting (active September 11, 2026) if the replication uncovers a live vulnerability in an upstream library.
- **EU AI Act Art. 50 & Annex III Evidentiary Brief:** Document how reproducible evaluation scripts and signed AgBOMs satisfy **EU AI Act (Reg. (EU) 2024/1689 + Omnibus Reg. (EU) 2026/1744)** technical-documentation and transparency duties (**Art. 50** active August 2, 2026; **Annex III** conformity December 2, 2027).
- **Linux Foundation CVD Communication Plan:** Where replication exposes an unpatched defect in active open-source software, draft a respectful, embargo-compliant Linux Foundation Coordinated Vulnerability Disclosure notice and author-notification email prior to any public release.

---

## Assessment & Rubric

Grading in `CHU-6S1` evaluates both technical packaging mastery and objective scientific judgment. Consistent with CHU's institutional oral-assessment capacity model (`62.7 examiner-hours/year` across `67` examiners at steady state for `800` students), every M.Sc. seminar concludes with a structured 30-minute individual viva. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Independent Paper Replication & Artifact Package** | `40%` | Hermetic Foundry/Prometheus build (`Build`, `Prove`, `Break`, `Defend`), clean-room replica, SLSA v1.2 Build L3 / Source L4 attestations & `Litigate` brief | `>= 70%` |
| **Shadow Artifact Evaluation Committee (AEC) Dossiers** | `25%` | Two structured peer artifact evaluations (Round 1 ticketed audit + Round 2 consensus badging adjudication) | `>= 65%` |
| **Oral Defence & Live Artifact Perturbation** | `20%` | 30-minute individual Tier 0 viva interrogating build graph, statistical code, divergence diagnosis & Tier 1 AI audit log | `>= 70%` |
| **Weekly Critique Memos & Statistical Audits** | `15%` | Weekly pre-seminar methodological audits (`1–2` pages) & Foundry studio checkpoints | Formative + `15%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; feeds `CHU-702` thesis artifact standards | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Hermetic Build & SLSA v1.2 Hygiene** | Zero-network Nix/OCI build passes `diffoscope` bit-for-bit across hosts; valid Build L3 provenance, Source L4 two-party review & complete SBOM/AgBOM | Builds cleanly offline with pinned hashes and valid provenance; minor non-determinism in secondary metadata or incomplete smoke test | Compiles only after manual environment tweaks; relies on floating tags or unverified network fetches | Fails to build offline, missing dependency lockfiles, or fabricated provenance logs |
| **Statistical & Methodological Rigor** | Full clean-room replication + bootstrap CIs + comprehensive Arp et al. 10-pitfall audit + isolated root-cause analysis of every divergence | Reproduces headline claims with valid statistical tests and identifies major experimental threats; minor gaps in sensitivity sweeps | Re-runs author scripts verbatim without independent verification or statistical error bars | Uncritically echoes paper numbers, commits data leakage, or misinterprets statistical tests |
| **Shadow AEC Reviewing & Stewardship** | Actionable, reproducible bug tickets; calibrated ACM v1.1 badge judgment; crisp CRA Art. 24(3) / AI Act / LF CVD evidentiary analysis | Thorough functional evaluation with fair, evidence-backed review comments and sound regulatory mapping | Superficial review ("runs fine" / "crashes") lacking concrete logs or constructive remediation steps | Unprofessional tone, unverified claims, or breach of confidential/CVD handling rules |
| **Oral Defence & Tier 1 Accountability** | Traces any Nix derivation, statistical test, and AI-assisted script line-by-line live without notes; defends divergence findings under sharp questioning | Explains own artifact architecture, key statistical checks, and prompt-log verification steps with minor prompting | Hesitates when tracing build non-determinism or cannot justify why an AI-generated harness script is sound | Cannot explain own submitted code or falsified Tier 1 prompt/agent audit log (triggers integrity sanction) |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Individual Oral Defence** (no devices, no live AI assistance), examiners draw from and perturb the following 10 questions:

1. **ACM v1.1 *Reproduced* vs. *Replicated*:** *Distinguish precisely between ACM v1.1's `Results Reproduced` and `Results Replicated` badges. Why can a paper pass `Artifacts Evaluated — Functional` and `Results Reproduced` yet still fail `Results Replicated` on clean-room re-implementation?*
   - *Expected Mastery:* Defines *Reproduced* (same team's artifact, independent execution) vs. *Replicated* (independently developed artifact achieving the same finding); explains shared implementation bugs, hard-coded dataset quirks, or undocumented preprocessing baked into the original artifact.
2. **Nix Purely Functional Closure vs. Traditional Containers:** *Why is a `Dockerfile` starting with `FROM ubuntu:24.04` and `apt-get update` fundamentally non-reproducible even when archived as a Dockerfile, and how does Dolstra's purely functional store model combined with `SOURCE_DATE_EPOCH` eliminate drift?*
   - *Expected Mastery:* Explains mutable upstream package mirrors, time-dependent metadata, and imperative layer state vs. content-addressed input closures where output hashes depend exclusively on pinned derivation inputs.
3. **SLSA v1.2 Build L3 vs. Source L3 & Source L4:** *Explain the exact boundary between SLSA v1.2 Build L3, Source L3, and Source L4 in your replication repository. Why does Build L3 alone fail to stop a malicious single maintainer from tampering with an evaluation script before build time?*
   - *Expected Mastery:* Accurately specifies Build L3 (isolated build platform + unforgeable build provenance), Source L3 (continuous organizational technical controls on named references), and Source L4 (enforced two-party review on protected branches); proves Build L3 faithfully builds whatever compromised source entered the pipeline unless Source L4 blocks unilateral commits.
4. **Diagnosing Arp et al.'s Temporal & Data Snooping Pitfalls:** *Suppose an empirical malware or cloud-anomaly classifier achieves 0.99 AUC in a published paper using random 80/20 k-fold cross-validation across three years of samples. Explain the exact mathematical bias introduced and how you would redesign the split.*
   - *Expected Mastery:* Identifies look-ahead temporal leakage (future malware families / cloud signatures leaking into training folds) and base-rate distortion; prescribes strict chronological train/validation/test partitioning and time-decay evaluation curves.
5. **Seed Cherry-Picking & Multiple Comparisons:** *A paper reports a `1.8%` detection improvement over a baseline using a single fixed random seed (`seed=42`) across 15 benchmark subsets without confidence intervals. How do you test whether this gain is statistically distinguishable from noise?*
   - *Expected Mastery:* Proposes multi-seed sweeps across independent seeds, paired non-parametric tests (Wilcoxon signed-rank) or bootstrap confidence intervals, effect-size reporting, and multiple-hypothesis correction (Holm-Bonferroni / Benjamini-Hochberg).
6. **Hardware & Microarchitectural Confounders in Systems Replication:** *Your target paper claims a `14%` throughput advantage on a specific server CPU, but your Foundry run shows a `-3%` regression. Enumerate four concrete hardware/OS confounders you must control before declaring the paper non-reproducible.*
   - *Expected Mastery:* Identifies CPU frequency scaling/turbo boost, NUMA topology and memory bandwidth, compiler version/flags (`LLVM`/`GCC` vectorization), kernel Spectre/Meltdown mitigations, and noisy-neighbor virtualization overhead.
7. **Formal Proof Artifact TCB Inspection:** *When serving on an AEC for a formally verified systems paper written in Lean 4 or Rocq 9.3.0, why is seeing `exit code 0` from `lake build` or `coqc` insufficient to award the `Functional` badge?*
   - *Expected Mastery:* Points to unchecked custom axioms, admitted lemmas, vacuous specification preconditions (`False -> P`), unverified extraction/FFI glue code, and trusted checker version mismatches.
8. **Constructive Divergence & Coordinated Vulnerability Disclosure:** *While replicating an empirical networking paper, you discover a genuine memory-safety crash in an actively maintained upstream open-source library bundled in the paper's artifact. Walk through your exact disclosure and legal workflow.*
   - *Expected Mastery:* Isolates the defect strictly in Foundry, follows Linux Foundation CVD (private notification to upstream maintainer, coordinated embargo, minimal synthetic reproducer), assesses EU CRA Art. 14 / Art. 24(3) steward implications, and withholds exploit details from public replication logs until patched.
9. **Tier 1 AI Provenance Audit:** *Examiner opens the student's signed Git log and points to a Nix derivation and Python statistical bootstrap module generated with Tier 1 LLM assistance: "Show how you independently verified that this bootstrap script resamples at the correct cluster level rather than inflating sample size $N$."*
   - *Expected Mastery:* Demonstrates genuine comprehension of cluster-level vs. observation-level resampling, walks through unit tests on synthetic null distributions, and distinguishes human verification from blind LLM acceptance.
10. **Live Build/Script Perturbation:** *Examiner modifies one environment variable or line in the student's replication harness (e.g., removing `LC_ALL=C`, changing `tar` sort order, or swapping a Bonferroni threshold). Predict the exact failure mode in `diffoscope` or statistical output on the spot.*
    - *Expected Mastery:* Accurately traces locale-dependent sorting, archive header non-determinism, or family-wise error rate inflation, confirming authentic ownership of the entire artifact pipeline.

---

## AI Policy

`CHU-6S1` operates under **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit Provenance)** for packaging, scripting, and diagnostic automation, paired with **Tier 0 (Air-Gapped)** verification during the individual Oral Defence:

- **Permitted Tier 1 Use:** Students are encouraged to use local Prometheus LLMs and coding agents to scaffold Nix flakes, translate legacy `Makefile` builds, draft `diffoscope` parsers, and automate multi-seed statistical plotting harnesses—mirroring modern research-engineering workflows.
- **Mandatory Verification & Provenance:** Every Tier 1 submission MUST include a signed Git commit history, an immutable prompt/agent audit log documenting accepted and rejected model outputs, and explicit human verification proofs (deterministic test harnesses and statistical sanity checks). Per ISC2 2026 workforce evidence (`64%` of practitioners held personally liable for faulty AI advice) and VeriContest (`arXiv:2605.08553v2`, May 2026, showing the strongest evaluated LLM scoring `97.51%` on CodeGen but only `57.16%` on SpecGen, `13.82%` on ProofGen, and `6.76%` end-to-end), students bear 100% personal accountability for any hallucinated metric, silently dropped outlier, or fabricated citation in a replication report.
- **Strictly Prohibited AI Uses:** Outsourcing Shadow AEC peer-review judgments or fabricating synthetic experimental outputs via an LLM constitutes severe academic misconduct and triggers immediate revocation of seminar credit.
- **EU AI Act Compliance:** No automated emotion-recognition proctoring or opaque AI grading is used (**EU AI Act Art. 5** prohibition). Any formative pre-viva practice dialogue piloted by CHU strictly obeys **Art. 50** upfront AI disclosure (active August 2, 2026), **Art. 50(2)** provenance marking (active December 2, 2026), human-only summative grading, and **Annex III** conformity prior to December 2, 2027 (with full human fallback).

---

## Safety & Dual-Use Scope

Replicating published cybersecurity research frequently intersects with sensitive datasets, vulnerability proof-of-concepts, and dual-use tooling. `CHU-6S1` enforces strict containment boundaries:

- **Air-Gapped Foundry & Prometheus Execution Only:** All artifact builds, binary instrumentation, and empirical benchmarks execute exclusively inside offline, network-isolated Foundry runners and Prometheus sandboxes with hardware kill-switches and immutable snapshots. Zero live external scanning, production endpoint probing, or external API scraping is permitted.
- **Synthetic & Defender-Framed Malware/Exploit Studies:** When replicating empirical malware or vulnerability studies (such as comparative cryptographic analyses of ransomware routines modeled after Davis / Splunk SURGe 2022), students analyze strictly benign synthetic test binaries, sanitized metadata corpora, or conceptual root-cause/detection invariants—never live weaponized ransomware, functional C2 implants, or active zero-day exploit chains targeting production systems.
- **Legal, Export & Disclosure Governance:** Every replication proposal undergoes pre-execution screening under the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I fully replaced November 20, 2026; ensuring compliance with public-domain and fundamental scientific research boundaries and preventing unlicensed Intangible Technology Transfers), and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** procedures.

---

## Readings & Resources

### Core Reproducibility, Artifact Evaluation & Build Integrity
1. **Christian Collberg and Todd A. Proebsting**, *Repeatability in Computer Systems Research*, Communications of the ACM, Vol. 59, No. 3 (March 2016), pp. 62–69 — [https://cacm.acm.org/research/repeatability-in-computer-systems-research/](https://cacm.acm.org/research/repeatability-in-computer-systems-research/).
2. **Association for Computing Machinery (ACM)**, *Artifact Review and Badging — Current (Version 1.1)* (August 24, 2020) — [https://www.acm.org/publications/policies/artifact-review-and-badging-current](https://www.acm.org/publications/policies/artifact-review-and-badging-current).
3. **Daniel Olszewski, Allison Lu, Carson Stillman, Kevin Warren, Cole Kitroser, Alejandro Pascual, Divyajyoti Ukirde, Kevin R. B. Butler, and Patrick Traynor**, *"Get in Researchers; We're Measuring Reproducibility": A Reproducibility Study of Machine Learning Papers in Tier 1 Security Conferences*, Proceedings of the 2023 ACM SIGSAC Conference on Computer and Communications Security (ACM CCS 2023; DOI: `10.1145/3576915.3623130`) — [https://doi.org/10.1145/3576915.3623130](https://doi.org/10.1145/3576915.3623130).
4. **Daniel Arp, Erwin Quiring, Feargus Pendlebury, Alexander Warnecke, Fabio Pierazzi, Christian Wressnegger, Lorenzo Cavallaro, and Konrad Rieck**, *Dos and Don'ts of Machine Learning in Computer Security*, Proceedings of the 31st USENIX Security Symposium (2022, Distinguished Paper Award) — [https://www.usenix.org/conference/usenixsecurity22/presentation/arp](https://www.usenix.org/conference/usenixsecurity22/presentation/arp).
5. **Eelco Dolstra**, *The Purely Functional Software Deployment Model*, Ph.D. Dissertation, Utrecht University (2006) — [https://edolstra.github.io/](https://edolstra.github.io/).
6. **Chris Lamb and Stefano Zacchiroli**, *Reproducible Builds: Increasing the Integrity of Software Supply Chains*, IEEE Software, Vol. 39, No. 2 (2022), pp. 62–70 — [https://arxiv.org/abs/2104.06020](https://arxiv.org/abs/2104.06020).
7. **OpenSSF / SLSA Specification**, *SLSA v1.2 Build Track Requirements (`L0–L3`) and Source Track Requirements (`L1–L4`)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/build-requirements](https://slsa.dev/spec/v1.2/build-requirements) and [https://slsa.dev/spec/v1.2/source-requirements](https://slsa.dev/spec/v1.2/source-requirements).

### Empirical Security Case-Study Sources & Conference Venues
8. **Shlomi Dolev and Sachin Lodha (Eds.)**, *Cyber Security Cryptography and Machine Learning: First International Conference, CSCML 2017, Proceedings*, Lecture Notes in Computer Science (LNCS Vol. 10339), Springer (2017) — Reference empirical intersection of cryptographic primitives and machine-learning security claims audited in Week 5.
9. **Aditya K. Sood**, *Empirical Cloud Security: Practical Intelligence to Evaluate Risks and Attacks* (1st ed. 2021; 2nd ed. 2023), Mercury Learning and Information — Data-driven empirical cloud measurement methodology and multi-tenant risk assessment framework examined in Week 6.
10. **Shannon Davis (Splunk SURGe Threat Research Team)**, *An Empirically Comparative Analysis of Ransomware Binaries*, Splunk Technical Research White Paper (2022) — Empirical cryptographic-performance and behavioral benchmarking study examined strictly through synthetic-corpus methodology in Week 7.
11. **USENIX Security & IEEE S&P Artifact Evaluation Committees**, *Security Artifact Evaluation Guidelines & Open-Science Policies* — [https://www.usenix.org/conference/usenixsecurity26/call-for-artifacts](https://www.usenix.org/conference/usenixsecurity26/call-for-artifacts) and [https://www.ieee-security.org/](https://www.ieee-security.org/).

### Regulatory & Disclosure Baselines
12. **European Parliament and Council**, *Regulation (EU) 2024/2847 (Cyber Resilience Act — CRA)* (Art. 14 active September 11, 2026; CE conformity & Art. 24(3) OSS stewardship active December 11, 2027) and *Regulation (EU) 2026/1744 (Digital Omnibus on AI)* (amending Reg. (EU) 2024/1689).
13. **Linux Foundation**, *Coordinated Vulnerability Disclosure (CVD) Guide* — Canonical embargo and upstream notification baseline for bugs discovered during replication.

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6S1` (`volatile_pct: 14`, strictly `<= 18%`) comprises the annually refreshed target-paper roster, active AEC venue policies, and live supply-chain tooling verified as of **`2026-12-29`**:

- **Target-Paper Pool Refresh (`2026-12-29`):** Each academic year refreshes the curated selection of IEEE S&P, USENIX Security, ACM CCS, and NDSS papers to track the rolling 36-month frontier, including DARPA AIxCC open-source CRS baselines (`Atlantis`, `Buttercup`), post-quantum cryptographic implementations (`FIPS 203–205`, `HQC`), confidential GPU benchmarks (`TDX`/`SEV-SNP`/`B200`), and formal-verification benchmarks (`VeriContest` May 2026, `Rocq 9.3.0`, `Lean 4`, `Verus`).
- **Provenance & AI Security Standards Tracking:** Build/source attestations align strictly with **SLSA v1.2** (Build Track `L0–L3`; Source Track `L1–L4`, retaining `Source L4 = Two-party review` above `Source L3 = Continuous technical controls`), **OWASP Agentic Top 10 (`ASI01–ASI10`)** + **AgBOM**, and live **MITRE ATLAS v2026.12** (`v6.2.0`, December 23, 2026: 17 tactics, 240 techniques, 44 mitigations) techniques verified via CHU's quarterly Curriculum-CI.
- **Regulatory & Archival Compliance:** The `Litigate` studio tracks live **EU CRA Art. 14** notifications (active September 11, 2026), upcoming **CRA Art. 24(3)** OSS-steward obligations (December 11, 2027), and **EU AI Act Digital Omnibus (Reg. (EU) 2026/1744)** conformity timelines (Annex III December 2, 2027; Annex I August 2, 2028).

---

## Diagrams

### ACM v1.1 Artifact Evaluation & SLSA v1.2 Reproducible Pipeline

```mermaid
flowchart LR
    P["Target Tier-1 Paper<br/>(S&P / USENIX / CCS / NDSS)"] --> NIX["Declarative Nix Flake<br/>Pinned Inputs + SHA-256 Data"]
    NIX --> BLD["Foundry Air-Gapped Runner<br/>(--network=none)"]
    BLD --> DIFF{"diffoscope<br/>Bit-for-Bit Match?"}
    DIFF -- "No (Drift Detected)" --> FIX["Eliminate Timestamps,<br/>Locale & Glob Variance"]
    FIX --> NIX
    DIFF -- "Yes (0 Byte Diff)" --> STAT["Prometheus Stat Suite<br/>Bootstrap CIs + 10-Pitfall Audit"]
    STAT --> CLEAN["Clean-Room Independent<br/>Replica Check"]
    CLEAN --> SLSA["SLSA v1.2 Build L3 Provenance<br/>+ Source L3/L4 Two-Party Review"]
    SLSA --> AEC["Shadow AEC Badging Vote<br/>(Available / Reusable / Replicated)"]
```

### Five-Phase Paper Replication & Anti-Pitfall Crucible

```mermaid
flowchart TB
    B["1. BUILD (Foundry / Prometheus)<br/>Hermetic Nix/OCI Harness,<br/>One-Command Pipeline &<br/>Clean-Room Core Replica"] --> PR["2. PROVE<br/>Bit-for-Bit Build Proof,<br/>Zero Temporal Leakage,<br/>95%/99% Bootstrap CIs & TCB Check"]
    PR --> BR["3. BREAK<br/>10-Seed Perturbation Sweep,<br/>Arp et al. 10-Pitfall Ablation,<br/>Offline Host-Drift Stress Test"]
    BR --> D["4. DEFEND<br/>Zero-Drift Patching, Smoke Suite,<br/>SLSA v1.2 Build L3 & Source L4,<br/>Signed SBOM / AgBOM Release"]
    D --> L["5. LITIGATE & VIVA<br/>Shadow AEC Consensus Dossier,<br/>CRA Art. 24(3) & AI Act Brief,<br/>LF CVD + 30-Min Tier 0 Viva"]
```
