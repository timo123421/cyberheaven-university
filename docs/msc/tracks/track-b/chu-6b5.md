---
code: "CHU-6B5"
title: "Differential Privacy for LLMs"
program: "msc"
semester: 2
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "2-2-1"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
prerequisites:
  - "CHU-503"
  - "CHU-6B1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Privacy-Accounting & DP Theory Exam": 30
  "DP-LLM Fine-Tuning & Canary Privacy Auditing Lab": 40
  "Chalkboard Accounting & Auditing Oral Defence": 20
  "Weekly Accounting Proofs & Prometheus Auditing Studios": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6b5.webp"
last_verified: "2026-12-29"
---

# `CHU-6B5`: Differential Privacy for LLMs

![CHU-6B5 Differential Privacy for Large Language Models](../../../assets/images/courses/chu-6b5.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 2 (Year 1) | `MSC-B` | `5` | `2.5` | `2-2-1` | **Tier 1** (Audited Force-Multiplier) | Prometheus | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Large Language Models (LLMs) memorize verbatim training records at a scale that defeats classical anonymization, heuristic PII scrubbing, and post-hoc output filtering. As Carlini et al. demonstrated in *The Secret Sharer* (USENIX Security 2019) and *Extracting Training Data from Large Language Models* (USENIX Security 2021)—and as Kucharavy et al.'s peer-reviewed cybersecurity synthesis (*Large Language Models in Cybersecurity*, Springer 2024) documents across verbatim memorization versus contextual association—scaling model capacity and context-prefix richness monotonically elevates the extraction rate of sensitive medical records, credentials, proprietary code, and personal identifiers. Simultaneously, enterprise and ethical AI privacy governance has matured into what Alan Tang terms *Privacy 3.0*—embedding mathematically provable privacy-by-design directly into engineering pipelines—while European AI ethics scholarship (Stahl, Schroeder, and Rodrigues, 2023) demonstrates through contextual integrity (Nissenbaum), Finn et al.'s seven dimensions of privacy, and relational/group spillover risks why formal Data Protection Impact Assessments (DPIAs) must be paired with technical Privacy-Enhancing Technologies and layered AI Impact Assessments (AI-IAs) rather than relying on fragile contractual promises or post-hoc redaction checklists.

Between 2026 and 2031, deploying foundation models trained or fine-tuned on regulated European healthcare, financial, telecommunications, or public-sector data requires airtight mathematical guarantees paired with adversarial empirical validation. Under the **EU AI Act (Reg. (EU) 2024/1689)** as amended by the **Digital Omnibus on AI (Reg. (EU) 2026/1744)**, transparency obligations (**Art. 50**) have been active since August 2, 2026 (with the Art. 50(2) synthetic-watermarking transition ending December 2, 2026), while full **Annex III** high-risk conformity deadlines arrive on **December 2, 2027** and **Annex I** embedded-product conformity arrives on **August 2, 2028**—alongside binding **GDPR** data-protection enforcement and European Data Protection Board scrutiny over model memorization and unlearning. Claiming that a fine-tuned LLM "preserves privacy" without an explicit, tight $(\varepsilon, \delta)$-Differential Privacy (DP) budget—and without empirically auditing the training implementation for silent accounting or clipping bugs—is neither scientifically defensible nor legally tenable.

Yet engineering differentially private LLMs is fraught with subtle mathematical and systems pitfalls. Loose basic composition bounds yield meaningless $\varepsilon > 100$ budgets; naive per-example gradient clipping exhausts GPU VRAM on multi-billion-parameter Transformers unless ghost-clipping and Parameter-Efficient Fine-Tuning (**LoRA** / adapter DP-SGD, following Li et al. and Yu et al., ICLR 2022) are engineered cleanly; subsampling-without-replacement versus Poisson-subsampling mismatches silently invalidate theoretical accounting theorems; Batch Normalization or non-private tokenizer/vocabulary construction leaks cross-example information outside the DP-SGD gradient boundary; and a single bug in gradient clipping norms or PRNG seeding can collapse claimed $\varepsilon = 2$ privacy to effective $\varepsilon = \infty$ while training loss looks completely normal. Modern tight numerical privacy accounting via **Privacy Loss Distributions (PLDs)** and **Fast Fourier Transform (`FFT`) convolution** (Sommer et al. 2019; Koskela et al. 2020; Gopi, Lee, and Wutschitz 2021) paired with **empirical canary privacy auditing**—achieving tight privacy lower bounds in just two training runs (Nasr et al., USENIX Security 2023) or even a **single training run** (Steinke, Nasr, and Jagielski, NeurIPS 2023 Outstanding Paper)—now enables engineers to both prove and verify real-world LLM privacy.

`CHU-6B5` trains graduate privacy researchers and principal ML security engineers inside the **Prometheus Sovereign AI & Fuzzing Cluster** (local Intel TDX / AMD SEV-SNP hosts with Nvidia H200/B200 confidential-computing GPUs). Building on autonomous system evaluation (`CHU-503`) and lattice/noise mathematics (`CHU-6B1`), students master exact $(\varepsilon, \delta)$-DP, **Rényi Differential Privacy (RDP)**, **Gaussian Differential Privacy ($f$-DP)**, and **PLD numerical composition**, engineer memory-efficient DP-SGD and DP-LoRA fine-tuning pipelines for open-weights LLMs, study post-quantum lattice privacy primitives (including LWE reusable fuzzy extractors from CSCML 2017 and private federated aggregation), and execute rigorous single-run canary privacy audits that expose hidden implementation bugs before certifying sovereign LLM deployments under the EU AI Act and GDPR.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B5` (`>= 85%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Foundational Differential Privacy & Adjacency Semantics):** Formulate exact $(\varepsilon, \delta)$-DP under add/remove versus swap neighborhood definitions, distinguish token-level, example-level, and **user-level** privacy units in language corpora, prove post-processing invariance and group-privacy degradation, and analyze Laplace, Gaussian, and Exponential mechanisms rigorously.
2. **ILO-2 (Modern Privacy Accounting — RDP, $f$-DP & PLD Convolution):** Derive composition theorems across Basic Composition, Advanced Composition, **Rényi Differential Privacy (`RDP`)** (Mironov 2017), **Gaussian Differential Privacy (`f-DP`)**, and exact numerical **Privacy Loss Distribution (`PLD` / `PRV`)** accounting via FFT convolution (Sommer et al. 2019; Koskela et al. 2020; Gopi et al. 2021), quantifying exact subsampling amplification under Poisson versus fixed-batch shuffling.
3. **ILO-3 (Scalable Differentially Private LLM Engineering):** Architect and optimize **DP-SGD** (Abadi et al. 2016) for large Transformer language models using ghost clipping, micro-batching / virtual large batches, DP-AdamW, and parameter-efficient fine-tuning (**DP-LoRA** / adapters, Li et al. & Yu et al., ICLR 2022), systematically eliminating cross-example leakage sources (BatchNorm, shared vocabulary updates, non-private deduplication/hyperparameter tuning).
4. **ILO-4 (Empirical Memorization & Tight Canary Privacy Auditing):** Design and execute adversarial memorization extractions (`The Secret Sharer` exposure metric, Carlini et al.) and mathematically valid empirical **DP lower-bound audits**—computing Clopper-Pearson / hypothesis-testing lower bounds $\hat{\varepsilon}_{\text{emp}}$ via two-run white-box/black-box auditing (Nasr et al., USENIX Security 2023) and **single-run parallel canary auditing** (Steinke, Nasr, and Jagielski, NeurIPS 2023)—to detect silent DP implementation bugs.
5. **ILO-5 (Federated Privacy, Byzantine Robustness & Post-Quantum PET Synergies):** Analyze cross-silo private federated LLM fine-tuning under **Byzantine-robust aggregation** (Kucharavy et al. Ch. 21), contrast cryptographic PETs (`CHU-6B1`/`CHU-6B3` LWE reusable fuzzy extractors and secure aggregation) with statistical differential privacy, and evaluate stylometric de-anonymization limits against synthetic data generation.
6. **ILO-6 (Regulatory Privacy Assurance & Sovereign Deployment):** Translate mathematical $(\varepsilon, \delta)$ budgets, canary audit reports, and sovereign on-premise Prometheus TCO/confidentiality trade-offs into verifiable compliance dossiers satisfying **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**, **GDPR**, and enterprise **Privacy 3.0** governance (`Privacy Balanced Scorecard`).

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Privacy-Accounting Exam + Chalkboard Oral Defence | Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | DP-LLM Fine-Tuning & Canary Auditing Lab (`Build`, `Prove`, `Break`, `Defend`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5`, `ILO-6` | Weekly Prometheus Studios + Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Supplies Transformer architecture mechanics, statistical evaluation methodology, contamination-aware benchmarking, and GPU experiment instrumentation on **Prometheus**, preparing students to run controlled LLM fine-tuning and membership-inference audits.
- **`CHU-6B1` (Advanced Lattice & Code-Based Cryptography, Semester 1):** Supplies discrete Gaussian and sub-Gaussian tail probability bounds, exact convolution analysis (analogous to `ML-KEM` DFR convolutions vs. DP PLD convolutions), and post-quantum lattice foundations (enabling analysis of LWE reusable fuzzy extractors and lattice-backed secure aggregation alongside DP).

### Math-to-Metal Traceability Chain

`CHU-6B5` connects measure-theoretic privacy divergences directly to GPU kernel memory layouts, FP16/BF16 numerical precision, and statutory European compliance:

1. **Rényi Divergence & PLD Convolutions $\to$ Exact Budget Accountants (`prv_accountant`):** Computing exact privacy loss over $T = 10,000$ subsampled Gaussian steps translates into discretizing the Privacy Loss Random Variable (PLRV) onto a bounded grid and applying `FFT` convolution (`Gopi et al.` $\tilde{O}(\sqrt{T})$ complexity) with provable truncation error bounds—avoiding both over-conservative RDP slack and dangerous optimistic under-accounting.
2. **Per-Example Gradient Norms $\to$ GPU VRAM & Ghost Clipping (`Prometheus`):** Naively computing per-sample gradients $\nabla_\theta \ell(\theta, x_i)$ for batch size $B = 2,048$ on a 7B-parameter Transformer blows up GPU memory by $B\times$. Exploiting the rank-1 structure of linear-layer backprop gradients ($\nabla_W \ell_i = g_i a_i^T \implies \|\nabla_W \ell_i\|_F = \|g_i\|_2 \|a_i\|_2$) lets **ghost clipping** compute exact per-example norms in two lightweight passes without ever materializing per-example gradient tensors on Prometheus H200/B200 GPUs.
3. **Hypothesis-Testing Trade-Off Curves $\to$ Single-Run Canary Auditing:** The equivalence between $(\varepsilon, \delta)$-DP and the Type-I/Type-II error region of a membership-inference distinguisher (Kairouz-Oh-Viswanath / Dong-Roth-Su $f$-DP) maps directly into injecting $m$ independent randomized synthetic canaries in **one** training run (`Steinke et al.`), scoring their loss/gradient dot-products, and turning empirical accuracy into a statistically sound lower bound $\hat{\varepsilon}_{\text{emp}}$ that instantly flags clipping or subsampling bugs.
4. **Floating-Point & PRNG Precision $\to$ Cryptographic Randomness Discipline:** Just as `CHU-6B2` guards against weak PRNGs and IEEE-754 rounding leaks, `CHU-6B5` reproduces **Mironov's (CCS 2012) floating-point attack on the textbook Laplace mechanism**, implements his **snapping mechanism** mitigation, and mandates cryptographically seeded discrete-Gaussian or secure CSPRNG noise injection inside sovereign Prometheus enclaves.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B5` integrates two hours of formal privacy mathematics with two hours of Prometheus GPU engineering and a one-hour research/regulatory seminar:

| Week | Module Topic & Privacy Theory | Prometheus GPU Engineering & Auditing Studio | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Why Anonymization Fails on LLMs: Verbatim vs. Contextual Memorization (`Carlini et al.`, `Kucharavy et al.`), Exposure Metrics & `Privacy 3.0` | Fine-tune a synthetic open-weights 1B–3B LLM without DP on a synthetic clinical/financial corpus with injected benign canaries; measure verbatim extraction | Studio Check 1 (Unprotected Memorization Baseline) |
| 2 | Exact $(\varepsilon, \delta)$-Differential Privacy: Adjacency Models (Add/Remove vs. Swap), Privacy Units (Token/Example/User), Post-Processing & Group Privacy | Implement Laplace, Gaussian, and Exponential mechanisms with exact sensitivity checks; reproduce Mironov's (CCS 2012) floating-point attack on textbook Laplace sampling and implement his snapping-mechanism mitigation | Problem Set 1 (DP Axioms & Sensitivity Proofs) |
| 3 | Composition Theory I: Basic Composition, Advanced Composition, Moments Accountant (`Abadi et al.`) & **Rényi Differential Privacy (`RDP`, Mironov 2017)** | Implement a clean-room `RDP` accountant for subsampled Gaussian mechanisms and compare its $\varepsilon(\delta)$ curve against basic/advanced bounds | Studio Check 2 (Clean-Room RDP Accountant) |
| 4 | Composition Theory II: Hypothesis-Testing Interpretation (`f-DP` / `GDP`) & Numerical **Privacy Loss Distribution (`PLD`/`PRV`)** FFT Accounting | Implement an FFT-based `PLD` accountant (`Koskela et al.` / `Gopi et al.`) with rigorous upper/lower discretization bounds; verify against `prv_accountant` | Lab Milestone 1 (Verified PLD/RDP Accountant) |
| 5 | Subsampling Amplification Pitfalls: Poisson Subsampling vs. Fixed-Size Shuffling, Epoch Accounting & Hyperparameter-Tuning Privacy Leakage | Empirically compare Poisson-subsampled batch statistics against standard PyTorch `DataLoader` shuffling; audit Papernot-Steinke hyperparameter leakage | Problem Set 2 (Subsampling & PLD Error Proofs) |
| 6 | **DP-SGD** Mechanics (`Abadi et al.`): Per-Example Clipping, Noise Multiplier $\sigma$, Effective Batch Size Scaling & Privacy-Utility Frontiers | Implement DP-SGD from scratch over a small Transformer; profile exact perplexity versus $(\varepsilon, \delta)$ curves across $\varepsilon \in \{1, 3, 8\}$ | Studio Check 3 (Baseline DP-SGD Frontier) |
| 7 | Scaling DP to Large Language Models (`Li et al.`, `Yu et al.` ICLR 2022): **Ghost Clipping**, Virtual Batching, **DP-LoRA** & Public Pre-Training Alignment | Upgrade Prometheus pipeline to ghost-clipped **DP-LoRA** on an open-weights 7B–8B model over synthetic enterprise text; profile VRAM & step throughput | Lab Milestone 2 (Scalable DP-LoRA Engine) |
| 8 | Structural Leakage Outside Gradient Updates: Tokenizers, Vocabulary Construction, BatchNorm vs. LayerNorm, Deduplication & Context/RAG Leakage | Audit a multi-stage LLM ingestion pipeline for non-private vocabulary frequency leaks, unclipped residual stats, and RAG prompt-memory leakage | Mid-Term Air-Gapped Accounting Exam (Formative) |
| 9 | Empirical Memorization & Membership Inference Attacks (MIAs): Likelihood-Ratio (`LiRA`), Canary Exposure (`The Secret Sharer`) & Extraction Attacks | Run `LiRA` and canary-exposure measurements on both non-private and DP-LoRA checkpoints inside isolated Prometheus nodes | Research Critique 1 (Memorization vs. DP Guarantees) |
| 10 | **Tight Empirical DP Auditing (`Nasr et al.` USENIX 2023):** Worst-Case Gradient Canaries, Input-Space Canaries & Clopper-Pearson $\hat{\varepsilon}_{\text{emp}}$ Bounds | Implement a white-box gradient-canary and black-box input-canary privacy auditor computing statistically valid 95% confidence lower bounds $\hat{\varepsilon}_{\text{emp}}$ | Studio Check 4 (Two-Run Tight DP Auditor) |
| 11 | **Single-Run Privacy Auditing (`Steinke, Nasr & Jagielski`, NeurIPS 2023):** Parallel Randomized Canaries & Generalization-Based Auditing at LLM Scale | Implement the **single-run** parallel canary auditing algorithm on Prometheus and verify tight lower bounds on synthetic 7B DP-LoRA runs | Lab Milestone 3 (Single-Run Canary Auditor) |
| 12 | User-Level Differential Privacy, Hierarchical Document Chunking, DP Synthetic Text Generation & Machine Unlearning Limitations | Implement user-level bounded-contribution clipping across multi-document synthetic users; evaluate why approximate unlearning lacks DP guarantees | Problem Set 3 (User-Level & Single-Run Audit Bounds) |
| 13 | Federated & Byzantine-Robust Private LLM Training (`Kucharavy et al.` Ch. 21), Secure Aggregation & Post-Quantum PET Synergies (`CSCML 2017` LWE Extractors) | Simulate 8-client cross-silo federated DP-LoRA with simulated Byzantine gradient poisoning; analyze LWE reusable fuzzy extractors & stylometric limits | Research Critique 2 (Federated DP & Stylometry) |
| 14 | Sovereign Confidential Deployment (`Prometheus` TDX/SEV-SNP + GPU-CC): Combining TEEs with DP-LLM Training & Inference Privacy Boundaries | Deploy audited DP-LoRA training/inference workflow inside a Prometheus TDX + GPU-CC enclave; document exact CPU/GPU attestation + DP threat model | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **DP-LLM Privacy Auditing Crucible (`Break` & `Defend`):** 72-Hour Bug-Hunting Marathon on Four Broken "Claimed $\varepsilon = 2$" LLM Trainers | Audit 4 faulted synthetic DP-LLM trainers (unclipped LoRA bias, wrong subsampling rate, batch-norm leak, reused PRNG noise); expose $\hat{\varepsilon}_{\text{emp}} \gg 2$ via canaries & ship verified fixes | Crucible Privacy-Audit & Remediation Dossier |
| 16 | **EU AI Act Omnibus (`Reg. (EU) 2026/1744`)**, GDPR Enforcement, Enterprise `Privacy Balanced Scorecard` & Mock Accounting Oral Defenses | Produce EU AI Act Annex III + GDPR DP-assurance filing for a European clinical/financial LLM; conduct timed chalkboard mock vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Privacy-Accounting & DP Theory Exam and 25-minute individual Chalkboard Accounting & Auditing Oral Defence.)*

---

## Five-Phase Signature Lab

The capstone studio of `CHU-6B5` is the **DP-LLM Fine-Tuning & Canary Privacy Auditing Lab**, executed exclusively inside the air-gapped **Prometheus Sovereign AI & Fuzzing Cluster** using synthetic clinical/financial text corpora (zero real human PII) and **SLSA v1.2 Build L3 / Source L4** artifact provenance.

### Build

Students construct a sovereign, end-to-end differentially private LLM fine-tuning and empirical auditing platform on Prometheus GPU nodes:

1. **Exact Dual-Engine Privacy Accountant (`RDP` + `PLD`):** Clean-room Python/Rust implementation computing tight $(\varepsilon, \delta)$ curves for Poisson-subsampled Gaussian mechanisms using both analytical Rényi DP conversion and FFT-based **Privacy Loss Distribution (`PLD`/`PRV`)** numerical composition with provable upper- and lower-bound discretization error tracking, cross-checked against reference `prv_accountant` outputs.
2. **Memory-Efficient Ghost-Clipped DP-LoRA Trainer:** Scalable PyTorch/Triton fine-tuning harness running on Prometheus H200/B200 nodes over an open-weights Transformer (1B–8B parameters) using exact Poisson subsampling, virtual large-batch gradient accumulation, rank-$r$ LoRA adapters with LayerNorm-only architecture (zero cross-example BatchNorm), and cryptographically seeded PRNG noise injection targeting $\varepsilon \in \{1.0, 3.0, 8.0\}$ at $\delta = 10^{-6}$ on synthetic multi-user corpora.
3. **Single-Run Parallel Canary Auditor (`Steinke et al.`):** An automated empirical privacy auditing framework injecting $m \ge 1,000$ independent randomized synthetic canary sequences (each included with probability $1/2$ independently per run), scoring canary loss/likelihood ratios on the trained checkpoint, and computing statistically valid 95%-confidence empirical privacy lower bounds $\hat{\varepsilon}_{\text{emp}}$ in **one single LLM fine-tuning run**.

### Prove

Before auditing broken systems, students submit rigorous analytical proofs (handwritten/LaTeX under Tier 0 honor rules; core numerical PLD error bounds cross-verified programmatically):

1. **RDP-to-$(\varepsilon, \delta)$ Tight Conversion & Composition Proof:** Derive the exact Rényi divergence $D_\alpha(\mathcal{N}(0, \sigma^2) \| \mathcal{N}(\Delta, \sigma^2)) = \frac{\alpha \Delta^2}{2\sigma^2}$, prove additive composition across $T$ adaptive mechanisms ($D_\alpha \le \sum_{t=1}^T \rho_t$), and derive the tighter Balle et al. conversion from $(\alpha, \rho)$-RDP to $(\varepsilon, \delta)$-DP, quantifying the gap relative to exact PLD accounting.
2. **Ghost-Clipping Exactness Proof:** Prove algebraically that for any linear projection $Y = X W^T$ with per-example activations $A_i \in \mathbb{R}^{L \times d_{\text{in}}}$ and output gradients $G_i \in \mathbb{R}^{L \times d_{\text{out}}}$ (so $\nabla_W \ell_i = G_i^T A_i \in \mathbb{R}^{d_{\text{out}} \times d_{\text{in}}}$), the squared Frobenius norm of the per-example weight gradient satisfies $\|\nabla_W \ell_i\|_F^2 = \mathrm{Tr}((A_i A_i^T)(G_i G_i^T))$ using $L \times L$ Gram matrices over sequence positions (Li et al., ICLR 2022), enabling exact $L_2$-norm clipping without allocating $O(B \cdot d_{\text{in}} \cdot d_{\text{out}})$ tensor buffers.
3. **Single-Run Auditing Statistical Validity Proof (`Steinke et al.`):** Derive the concentration inequality bounding the probability that an $(\varepsilon, \delta)$-DP training algorithm produces $k$ correct inclusion/exclusion guesses across $m$ independent randomized canaries, proving that the resulting confidence-interval estimator $\hat{\varepsilon}_{\text{emp}}$ never overstates true leakage above the nominal significance level $\alpha_{\text{sig}} = 0.05$.
4. **User-Level vs. Example-Level Sensitivity Bound:** Prove how $k$-record user contributions degrade naive example-level $\varepsilon$ via group privacy (and blow up $\delta$ by a factor of $k e^{(k-1)\varepsilon}$), deriving the exact clipping-sensitivity adjustment needed to achieve formal **user-level** $(\varepsilon, \delta)$-DP.

### Break

During the **72-hour DP-LLM Privacy Auditing Crucible** (Week 15), faculty deploy four isolated, seeded synthetic DP-LLM training scripts on Prometheus—each advertising a clean theoretical budget of **`(ε = 2.0, δ = 10^-6)`**—containing four realistic silent privacy-engineering bugs:

1. **Defect 1 — Unclipped Bias / Embedding Gradients:** The synthetic DP-LoRA trainer clips LoRA `A`/`B` adapter weight matrices cleanly to norm $C$, but inadvertently leaves a trainable LayerNorm bias or task-head projection unclipped before adding noise. Students deploy their single-run and gradient-canary auditors on Prometheus, measure $\hat{\varepsilon}_{\text{emp}} \gg 2.0$, isolate the leaking parameter tensor, and extract injected synthetic secrets.
2. **Defect 2 — Subsampling Rate Accounting Mismatch:** The trainer uses standard fixed-batch epoch shuffling with `drop_last=True` and micro-batch accumulation where the accountant plugs in micro-batch size $b$ instead of logical batch size $B = k \cdot b$ (understating subsampling probability $q = B/N$ by $k\times$). Students prove both analytically and empirically via canary auditing that actual privacy loss wildly violates the claimed $\varepsilon = 2.0$ bound.
3. **Defect 3 — Cross-Example Normalization / Shared Statistics Leak:** A synthetic fine-tuning wrapper introduces a batch-normalized classification head (or running-mean input standardization computed across the private batch without noise). Students craft targeted outlier canary batches that shift shared running statistics, proving measurable cross-example leakage via black-box membership inference well above the $\varepsilon = 2.0$ ceiling.
4. **Defect 4 — Deterministic & Identical PRNG Noise Seeding Across Distributed GPU Ranks:** A multi-GPU Distributed Data Parallel (`DDP`) DP-SGD script initializes PyTorch Gaussian noise generators with a fixed, identical public seed across all GPU ranks (`seed = 42` instead of independent cryptographic seeds per rank and step). Because the noise tensors are perfectly correlated across ranks and deterministically reconstructable from the public seed, an attacker can subtract the known noise entirely (while all-reduce averaging also distorts the intended independent-rank noise scaling). Students expose the broken privacy guarantee via white-box canary auditing ($\hat{\varepsilon}_{\text{emp}} \gg 2.0$) and verify identical noise realizations across ranks via telemetry checks.

### Defend

Teams patch all four training pipelines and verify mathematically and empirically clean DP guarantees on Prometheus:

- **End-to-End Parameter Audit & Strict Clipping:** Enforce automated parameter-hook registration asserting that 100% of trainable tensors (`requires_grad=True`) pass through verified per-example $L_2$ norm clipping (or remain frozen); replace any BatchNorm layers with per-example LayerNorm/RMSNorm and sanitize preprocessing statistics using public data or explicit DP budgets.
- **Exact Poisson Subsampling & Cryptographic Per-Rank Seeding:** Enforce genuine Poisson sampling (or audited shuffling-accounting upper bounds) with exact logical batch-size linkage into the `PLD` accountant, plus cryptographically independent per-rank CSPRNG noise streams (`os.urandom`-seeded per rank/step) verified by automated noise-variance telemetry.
- **CI-Gated Canary Auditing & Provenance:** Integrate a fast single-run canary audit check into the Prometheus CI harness verifying $\hat{\varepsilon}_{\text{emp}} \le \varepsilon_{\text{claimed}}$ across every model release, packaging the model checkpoint metadata, `PLD` budget certificate, and audit logs under **SLSA v1.2 Build L3** and **SLSA v1.2 Source L4 (Two-party review)**.

### Litigate

Differentially private LLMs sit directly at the intersection of European AI regulation, data-protection law, and board-level risk governance. Each student authors a **Sovereign DP-LLM Regulatory & Privacy Assurance Filing**:

- **EU AI Act Omnibus (`Reg. (EU) 2026/1744`) Technical Documentation:** Map the audited DP-LoRA pipeline, `PLD` privacy budget certificate, and single-run canary audit report directly onto **EU AI Act Art. 10** (data governance), **Art. 15** (accuracy, robustness, and cybersecurity), **Art. 50** (transparency active August 2, 2026; Art. 50(2) watermarking active December 2, 2026), and **Annex III** high-risk conformity readiness ahead of **December 2, 2027** (noting Annex I embedded products by **August 2, 2028**).
- **GDPR, Layered DPIA + AI-IA & Privacy 3.0 Executive Governance (`Tang`; `Stahl et al.`):** Construct a concise **Privacy Balanced Scorecard** paired with a layered **GDPR DPIA + AI Impact Assessment (AI-IA)** (incorporating Finn et al.'s seven dimensions of privacy, Nissenbaum's contextual integrity, and relational/group-privacy spillover risks per Stahl, Schroeder, and Rodrigues, 2023) comparing DP-LLM privacy-utility trade-offs, GDPR memorization/erasure risk reduction, and sovereign on-premise Prometheus TDX/GPU-CC deployment against public cloud API exposure (citing `Kucharavy et al.` Ch. 23 on sovereign on-site deployment), transparently documenting what DP does and does **not** guarantee (e.g., population-level inference and group-level harms vs. individual record memorization).
- **Responsible Disclosure of Silent DP Accounting Bugs:** Draft a **Linux Foundation CVD** / **EU CRA Art. 14** advisory explaining why a silent DP accounting or DDP noise-seeding bug in an open-source ML privacy framework constitutes a high-severity confidentiality vulnerability requiring immediate remediation and affected-model retraction analysis.

---

## Assessment & Rubric

Grading balances air-gapped mathematical privacy theory (`Tier 0`) with GPU-scale audited `Tier 1` LLM engineering and empirical auditing on Prometheus. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Privacy-Accounting & DP Theory Exam** | `30%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (exact DP definitions, RDP/PLD composition, subsampling, canary-audit confidence bounds) | `>= 60%` |
| **DP-LLM Fine-Tuning & Canary Privacy Auditing Lab** | `40%` | Verified PLD/RDP accountant + ghost-clipped DP-LoRA on Prometheus + single-run canary auditor + 72h Crucible bug hunting + SLSA v1.2 hardened pipeline + AI Act/GDPR filing | `>= 65%` |
| **Chalkboard Accounting & Auditing Oral Defence** | `20%` | 25-minute individual Tier 0 blackboard interrogation deriving accounting bounds and diagnosing a hidden DP-SGD bug in a 20-line PyTorch training loop (2 examiners on borderlines; within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly Accounting Proofs & Prometheus Auditing Studios** | `10%` | Weekly verified Prometheus experimental logs, RDP/PLD checks, and paper critiques | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **DP & Accounting Mathematical Rigor** | Airtight $(\varepsilon, \delta)$, RDP, $f$-DP, and PLD convolution derivations with exact handling of adjacency, privacy units, and discretization error bounds | Sound accounting math with minor edge-case imprecision in subsampling or truncation bounds | Applies library accountants correctly but struggles to derive RDP-to-DP conversion or group-privacy scaling | Conflates $\varepsilon$ across different adjacency definitions or misapplies basic composition linearly |
| **Scalable DP-LLM & Canary Auditing Engineering** | Ghost-clipped DP-LoRA trains cleanly on Prometheus with exact Poisson/PLD accounting; single-run canary auditor reproduces tight $\hat{\varepsilon}_{\text{emp}}$ matching theory | Functional DP-LoRA and canary auditing with minor throughput or confidence-interval tuning gaps | Basic DP-SGD works on toy models but fails to scale or miscalibrates canary statistical tests | Leaks batch stats, skips clipping on active parameters, or reports uncalibrated empirical guesses |
| **Crucible Bug Discovery (`Break`)** | Exposes all 4 silent DP trainer bugs via empirical canary auditing ($\hat{\varepsilon}_{\text{emp}} > \varepsilon_{\text{claimed}}$) and root-cause proofs within 72h | Exposes 3–4 bugs cleanly with clear mathematical explanation | Exposes 2 bugs; confuses normal training noise with genuine DP accounting violations | Exposes `< 2` bugs or relies on code inspection alone without empirical auditing verification |
| **Chalkboard Oral Defence** | Spots hidden clipping/subsampling/DDP-seed bug in `< 3 min`, derives RDP/PLD formulas live, and frames EU AI Act / GDPR boundaries accurately | Explains own Prometheus trainer and auditing proofs accurately with minor prompting | Hesitates on ghost clipping math, user-level sensitivity, or single-run canary validity | Cannot explain submitted trainer/accountant code or core DP definitions (integrity escalation) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Chalkboard Oral Defence**, examiners interrogate each student using 10 structured graduate prompts (no notes, no devices):

1. **Add/Remove vs. Swap Adjacency & Privacy Units:** *Write the formal definition of $(\varepsilon, \delta)$-Differential Privacy and show how switching from **add/remove** adjacency to **swap** (replace-one) adjacency alters the $L_2$ sensitivity of a clipped sum of gradients $\sum_{i \in B} \mathrm{clip}_C(g_i)$ by a factor of $2$. Why does example-level DP fail to protect a user who contributes 50 emails to an LLM fine-tuning dataset?*
   - *Expected Mastery:* Exact probability inequality $\Pr[M(D) \in S] \le e^\varepsilon \Pr[M(D') \in S] + \delta$; proves sensitivity $C$ (add/remove) vs. $2C$ (swap); derives group-privacy blowup $k\varepsilon$ and $k e^{(k-1)\varepsilon} \delta$ motivating explicit user-level clipping.
2. **Why `PLD` / `PRV` Accounting Beats `RDP` for DP-SGD:** *Derive the Rényi divergence of order $\alpha$ between two isotropic Gaussians $\mathcal{N}(0, \sigma^2 I)$ and $\mathcal{N}(\mu, \sigma^2 I)$ with $\|\mu\|_2 = \Delta$. Then explain intuitively and mathematically why numerical **Privacy Loss Distribution (`PLD`)** FFT convolution (`Koskela et al.`, `Gopi et al.`) produces strictly tighter $\varepsilon(\delta)$ budgets than converting composed RDP back to $(\varepsilon, \delta)$-DP.*
   - *Expected Mastery:* Computes $D_\alpha = \alpha \Delta^2 / (2\sigma^2)$; explains that RDP compresses the entire privacy loss random variable into moment-generating-function upper bounds (losing tightness during conversion to $(\varepsilon, \delta)$), whereas PLD convolves the exact distribution directly via FFT with bounded truncation error.
3. **Ghost Clipping Algebra on Linear Transformer Layers:** *Suppose a Transformer linear layer has weight matrix $W \in \mathbb{R}^{4096 \times 4096}$ and batch size $B = 512$. Compute the naive VRAM needed to store per-example weight gradients in `FP32`, then derive on the board the exact ghost-clipping norm identity $\|\nabla_W \ell_i\|_F^2 = \mathrm{Tr}((A_i A_i^T)(G_i G_i^T))$ (for sequence activations $A_i \in \mathbb{R}^{L \times d_{\text{in}}}$ and gradients $G_i \in \mathbb{R}^{L \times d_{\text{out}}}$) that avoids materializing those tensors.*
   - *Expected Mastery:* Computes $512 \times 4096^2 \times 4 \approx 34.4\text{ GB}$ for a single layer alone; derives the Frobenius trace identity cleanly using $\nabla_W \ell_i = G_i^T A_i$ and cyclic trace invariance $\mathrm{Tr}((G_i^T A_i)^T (G_i^T A_i)) = \mathrm{Tr}(A_i^T G_i G_i^T A_i) = \mathrm{Tr}((A_i A_i^T)(G_i G_i^T))$ over $L \times L$ Gram matrices, and explains the two-pass re-weighted backward step.
4. **Why Batch Normalization Breaks DP-SGD While LayerNorm Preserves It:** *Trace how a single BatchNorm layer inside a fine-tuned network invalidates the DP-SGD sensitivity proof even when every weight gradient is clipped to norm $C$ and Gaussian noise is added.*
   - *Expected Mastery:* BatchNorm computes batch mean $\mu_B$ and variance $\sigma_B^2$ across all examples in the minibatch, making each individual example's forward activation and gradient depend on every other record in the batch (unbounded cross-example sensitivity), whereas LayerNorm normalizes strictly per individual example.
5. **Poisoning the Subsampling Assumption (Poisson vs. Shuffling):** *Standard DP-SGD accountants (`Abadi et al.`, `prv_accountant`) assume independent **Poisson subsampling** where each record enters a batch independently with probability $q$. What breaks mathematically if an engineer uses standard fixed-size epoch shuffling (`DataLoader(shuffle=True)`) and plugs $q = B/N$ into a Poisson accountant?*
   - *Expected Mastery:* Explains that fixed-size shuffling induces negative correlation across batches within an epoch (each record appears *exactly* once per epoch, never zero or twice), altering the privacy loss distribution; cites modern shuffling-aware accounting bounds and the danger of mismatched `drop_last` or micro-batch rate bugs.
6. **How Single-Run Privacy Auditing (`Steinke et al.`) Works:** *Explain why traditional empirical DP auditing required training hundreds or thousands of models from scratch—completely infeasible for a 7B LLM—and trace how **Steinke, Nasr, and Jagielski (NeurIPS 2023)** obtain a statistically sound empirical lower bound $\hat{\varepsilon}_{\text{emp}}$ from **one single training run**.*
   - *Expected Mastery:* Injects $m$ independent randomized canaries (each included with coin-flip probability $1/2$), uses a single trained model to rank/guess inclusion for the top-$k_+$ and bottom-$k_-$ scoring canaries, and connects accuracy to $(\varepsilon, \delta)$-DP generalization bounds via a binomial/exchangeability tail bound.
7. **Distinguishing White-Box vs. Black-Box Auditing Lower Bounds:** *In `Nasr et al.` (USENIX Security 2023), why does a white-box auditor injecting adversarial gradient canaries achieve tight $\hat{\varepsilon}_{\text{emp}} \approx \varepsilon_{\text{theory}}$, whereas a black-box input-space auditor observing only final model losses often measures $\hat{\varepsilon}_{\text{emp}} \ll \varepsilon_{\text{theory}}$? Does a low black-box $\hat{\varepsilon}_{\text{emp}}$ prove the training code has no bugs?*
   - *Expected Mastery:* DP-SGD accounting assumes the worst-case adversary sees every intermediate step and can craft orthogonal worst-case gradients; final-iterate black-box loss auditing only tests a weaker threat model, so low black-box $\hat{\varepsilon}_{\text{emp}}$ is a *lower bound* only and never proves absence of bugs or tight privacy under stronger adversaries.
8. **DP-SGD vs. Cryptographic PETs & LWE Fuzzy Extractors:** *Contrast what **Differential Privacy** protects against versus what **Multi-Party Computation (`CHU-6B3`)**, **Confidential Computing (TDX/GPU-CC)**, and **LWE Reusable Fuzzy Extractors (`CSCML 2017`)** protect against. Why can a model trained inside a cryptographically attested Confidential GPU still leak training PII through its inference API?*
   - *Expected Mastery:* TEEs/MPC protect confidentiality *during computation* against host/peer observers, whereas DP protects the *output artifact* (weights and predictions) against inference/extraction attacks by authorized output consumers; LWE fuzzy extractors protect reusable noisy biometric enrollments cryptographically rather than bounding aggregate statistical disclosure.
9. **EU AI Act Omnibus (`Reg. (EU) 2026/1744`) & GDPR Scope of DP:** *An enterprise fine-tunes a medical triage LLM with $(\varepsilon = 12, \delta = 10^{-5})$ example-level DP and claims this automatically satisfies GDPR anonymization and EU AI Act Annex III compliance. Give three precise technical and legal rebuttals.*
   - *Expected Mastery:* (1) $\varepsilon = 12$ yields $e^{12} \approx 162,755$ likelihood ratio—providing weak practical protection; (2) example-level DP ignores multi-record patient histories (user-level leakage); (3) DP does not address Annex III Art. 9–15 clinical safety, bias, transparency (Art. 50), or human oversight obligations active December 2, 2027.
10. **Live PyTorch DP-SGD Bug Audit:** *Examiner hands over a 15-line PyTorch DDP DP-SGD training loop on the board: "Find the exact bug that silently destroys the claimed $\varepsilon = 2.0$ guarantee, calculate the effective factor by which $\sigma$ or $q$ is misstated, and write the 2-line patch."*
    - *Expected Mastery:* Immediately flags missing `torch.manual_seed(base + rank)` divergence, clipping *averaged* gradients instead of *per-example* gradients, or dividing noise by world size twice, confirming hands-on authorship of the Prometheus training harness.

---

## AI Policy

`CHU-6B5` is designated **Tier 1 (Audited Force-Multiplier Orchestration)** for all Prometheus GPU labs and auditing pipelines, paired with strict **Tier 0** human verification for theoretical exams and oral defenses:

- **Tier 1 Labs (Mandatory Audit Trail):** Students actively build, orchestrate, and audit modern open-weights LLMs on Prometheus and may leverage coding assistants for PyTorch/Triton boilerplate, plotting privacy-utility Pareto frontiers, and formatting synthetic benchmark corpora. Every Tier 1 lab submission MUST include cryptographically signed Git provenance, a complete prompt/agent audit log, and independent human verification of every accounting equation, clipping norm, and statistical confidence interval—honoring ISC2 2026 findings that `64%` of practitioners remain personally accountable for AI-assisted errors.
- **Tier 0 Summative Core:** The Privacy-Accounting & DP Theory Exam (in RF-shielded Tier 0 halls), the Mid-Term Checkpoint, and the 25-minute Chalkboard Accounting & Auditing Oral Defence execute strictly air-gapped with zero AI assistance—ensuring personal mastery where **VeriContest** v2 (John Berberian, Zichen Xie et al., `arXiv:2605.08553`, `1,006` problems) showed the strongest evaluated model dropping to `13.82%` `pass@1` on formal `ProofGen` (`6.76%` end-to-end).
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). All experimental LLM pipelines and any optional formative evaluation dashboards display explicit **Art. 50** AI-disclosure notices (active August 2, 2026; Art. 50(2) watermarking active December 2, 2026) and conform to **Digital Omnibus Reg. (EU) 2026/1744** **Annex III** milestones (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B5` teaches memorization extraction and empirical privacy auditing strictly to engineer verifiably private AI systems:

- **100% Synthetic Data & Sovereign Prometheus Scope:** Every memorization test, canary injection, and membership-inference audit runs exclusively on **synthetically generated corpora** and benign synthetic canary strings inside the air-gapped **Prometheus Sovereign AI & Fuzzing Cluster**. Zero real human PII, real patient records, real credentials, or external commercial LLM APIs are ever probed or targeted.
- **Defender-Framed Privacy Assurance:** All extraction and auditing tooling serves exclusively to falsify broken privacy implementations and verify legitimate $(\varepsilon, \delta)$-DP claims before deployment. Any real-world DP-accounting or ML-framework vulnerability discovered in open-source libraries follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** and the **CHU Adversarial Covenant**.
- **Dual-Use & Data-Governance Compliance:** All labs uphold **GDPR** ethical-research principles and CHU's **EU Dual-Use Regulation (EU) 2021/821** Internal Compliance Programme (Annex I replaced November 20, 2026), keeping raw synthetic experiment artifacts within authorized campus compute boundaries.

---

## Readings & Resources

### Primary Textbooks & Peer-Reviewed Collections
1. **Cynthia Dwork and Aaron Roth**, *The Algorithmic Foundations of Differential Privacy*, Foundations and Trends in Theoretical Computer Science, Vol. 9, Nos. 3–4 (2014), pp. 211–407 — Authoritative open monograph at [https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf](https://www.cis.upenn.edu/~aaroth/Papers/privacybook.pdf).
2. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (Eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation*, Springer Nature Switzerland (2024), ISBN 978-3-031-54827-7, DOI `10.1007/978-3-031-54827-7` — Chapters 7 (PII memorization leakage), 19 (DP-SGD training for LLMs), 21 (Byzantine-robust private federated learning), and 23 (on-site sovereign LLM deployment).
3. **Alan Tang**, *Privacy in Practice: Establish and Operationalize a Holistic Data Privacy Program*, CRC Press / Taylor & Francis Group, Boca Raton, FL (2023), DOI `10.1201/9781003225089` — Chapters 1, 2, 5, and 10 (*Privacy 3.0* architectural privacy-by-design, comparative EU/U.S./China legal models, and the *Privacy Balanced Scorecard*).
4. **Shlomi Dolev and Sachin Lodha (Eds.)**, *Cyber Security Cryptography and Machine Learning: First International Conference, CSCML 2017, Beer-Sheva, Israel, June 29–30, 2017, Proceedings*, Lecture Notes in Computer Science, Vol. 10332, Springer International Publishing, Cham (2017), ISBN 978-3-319-60079-6, DOI `10.1007/978-3-319-60080-2` — Including **Daniel Apon, Chongwon Cho, Karim Eldefrawy, and Jonathan Katz**, *Efficient, Reusable Fuzzy Extractors from LWE* (pp. 1–18), synthetic biometric evaluation (`GenFace`), and authorship stylometry versus anonymity.
5. **Bernd Carsten Stahl, Doris Schroeder, and Rowena Rodrigues**, *Chapter 3: Privacy*, in *Ethics of Artificial Intelligence: Case Studies and Options for Addressing Ethical Challenges*, SpringerBriefs in Research and Innovation Governance, Springer Nature, Cham (2023), pp. 25–37, DOI `10.1007/978-3-031-17040-9_3` — AI memorization/model-inversion harms, Finn et al.'s seven dimensions of privacy, Nissenbaum's contextual integrity, relational/group privacy spillover, and layered DPIA + AI Impact Assessment (AI-IA) governance.

### Seminal Peer-Reviewed Research Papers & Statutory Frameworks
6. **Cynthia Dwork, Frank McSherry, Kobbi Nissim, and Adam Smith**, *Calibrating Noise to Sensitivity in Private Data Analysis*, Theory of Cryptography Conference (TCC 2006), LNCS 3876, pp. 265–284, DOI `10.1007/11681878_14`.
7. **Ilya Mironov**, *On Significance of the Least Significant Bits for Differential Privacy*, Proceedings of the 2012 ACM Conference on Computer and Communications Security (CCS '12), pp. 650–661 (floating-point attack on textbook Laplace sampling and the snapping-mechanism mitigation).
8. **Martín Abadi, Andy Chu, Ian Goodfellow, H. Brendan McMahan, Ilya Mironov, Kunal Talwar, and Li Zhang**, *Deep Learning with Differential Privacy*, Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS '16), pp. 308–318, DOI `10.1145/2976749.2978318`.
9. **Ilya Mironov**, *Rényi Differential Privacy*, Proceedings of the IEEE 30th Computer Security Foundations Symposium (CSF 2017), pp. 263–275, DOI `10.1109/CSF.2017.11`.
10. **David M. Sommer, Sebastian Meiser, and Esfandiar Mohammadi**, *Privacy Loss Classes: The Central Limit Theorem in Differential Privacy*, Proceedings on Privacy Enhancing Technologies (PoPETs), Vol. 2019, Issue 2 (2019), pp. 245–269.
11. **Antti Koskela, Joonas Jälkö, and Antti Honkela**, *Computing Tight Differential Privacy Guarantees Using FFT*, Proceedings of the 23rd International Conference on Artificial Intelligence and Statistics (AISTATS 2020), PMLR Vol. 108, pp. 2560–2569 — [http://proceedings.mlr.press/v108/koskela20b.html](http://proceedings.mlr.press/v108/koskela20b.html).
12. **Sivakanth Gopi, Yin Tat Lee, and Lukas Wutschitz**, *Numerical Composition of Differential Privacy*, Advances in Neural Information Processing Systems 34 (NeurIPS 2021; Spotlight) — [https://arxiv.org/abs/2106.02848](https://arxiv.org/abs/2106.02848).
13. **Xuechen Li, Florian Tramèr, Percy Liang, and Tatsunori Hashimoto**, *Large Language Models Can Be Strong Differentially Private Learners*, International Conference on Learning Representations (ICLR 2022) — [https://arxiv.org/abs/2110.05679](https://arxiv.org/abs/2110.05679).
14. **Da Yu, Saurabh Naik, Arturs Backurs, Sivakanth Gopi, Huseyin A. Inan, Gautam Kamath, Janardhan Kulkarni, Yin Tat Lee, Andre Manoel, Lukas Wutschitz, Sergey Yekhanin, and Huishuai Zhang**, *Differentially Private Fine-Tuning of Language Models*, International Conference on Learning Representations (ICLR 2022) — [https://arxiv.org/abs/2110.06500](https://arxiv.org/abs/2110.06500).
15. **Nicholas Carlini, Chang Liu, Úlfar Erlingsson, Jernej Kos, and Dawn Song**, *The Secret Sharer: Evaluating and Testing Unintended Memorization in Neural Networks*, Proceedings of the 28th USENIX Security Symposium (USENIX Security 2019), pp. 267–284, `arXiv:1802.08232`, DOI `10.48550/arXiv.1802.08232`.
16. **Nicholas Carlini, Florian Tramèr, Eric Wallace, Matthew Jagielski, Ariel Herbert-Voss, Katherine Lee, Adam Roberts, Tom Brown, Dawn Song, Úlfar Erlingsson, Alina Oprea, and Colin Raffel**, *Extracting Training Data from Large Language Models*, Proceedings of the 30th USENIX Security Symposium (USENIX Security 2021), pp. 2633–2650 — [https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting](https://www.usenix.org/conference/usenixsecurity21/presentation/carlini-extracting).
17. **Milad Nasr, Jamie Hayes, Thomas Steinke, Borja Balle, Florian Tramèr, Matthew Jagielski, Nicholas Carlini, and Andreas Terzis**, *Tight Auditing of Differentially Private Machine Learning*, Proceedings of the 32nd USENIX Security Symposium (USENIX Security 2023; Distinguished Paper Award), pp. 1631–1648, `arXiv:2302.07956`, DOI `10.48550/arXiv.2302.07956`.
18. **Thomas Steinke, Milad Nasr, and Matthew Jagielski**, *Privacy Auditing with One (1) Training Run*, Advances in Neural Information Processing Systems 36 (NeurIPS 2023; Outstanding Paper Award), pp. 49268–49280, DOI `10.52202/075280-2143`.
19. **European Parliament and Council**, *Regulation (EU) 2024/1689 (EU Artificial Intelligence Act)* as amended by *Digital Omnibus on AI Regulation (EU) 2026/1744* — Active Art. 50 (August 2, 2026), Art. 50(2) watermarking transition end (December 2, 2026), Annex III conformity (December 2, 2027), and Annex I conformity (August 2, 2028).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6B5` (`volatile_pct: 15`, strictly `<= 18%`, verified `2026-12-29`) comprises active LLM privacy algorithms, empirical auditing benchmarks, and EU statutory deadlines refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked stable ILOs:

- **DP-LLM Scaling & Auditing Frontier (`2026-12-29`):** Updates Prometheus benchmarks to current open-weights Transformer architectures (`Llama`/`Qwen`/`Mistral`-class synthetic weights), correlated-noise matrix-factorization mechanisms (`DP-MF` / `DP-FTRL` for single-pass streaming without Poisson subsampling), and tightened single-run canary auditing estimators extending Steinke et al. (NeurIPS 2023).
- **Confidential AI + DP Co-Design:** Tracks empirical overhead and attestation boundaries of training audited DP-LoRA models inside **Nvidia H200/B200 GPU-CC** and **Intel TDX / AMD SEV-SNP** hosts on Prometheus (accounting for absence of MIG/MPS/GPUDirect RDMA in documented CC-VM configurations and inside-out vs. outside-in enclave threat models).
- **EU Regulatory Horizon:** Anchors the `Litigate` compliance filing directly to **EU AI Act Digital Omnibus Reg. (EU) 2026/1744** (Art. 50 active August 2, 2026; Art. 50(2) watermarking active December 2, 2026; **Annex III high-risk conformity December 2, 2027**; **Annex I August 2, 2028**) alongside active **EU CRA Art. 14** vulnerability reporting (**September 11, 2026**) and full **CE conformity / Art. 24(3)** open-source steward obligations (**December 11, 2027**).

---

## Diagrams

### Sovereign DP-LLM Training, Exact PLD Accounting & Single-Run Canary Auditing Pipeline

```mermaid
flowchart TB
    DATA["Synthetic Multi-User Corpus<br/>+ m Independent Randomized Canaries<br/>(Each Included w/ Prob 1/2)"] --> SUB["Verified Poisson Subsampling<br/>(Logical Batch Size B, Rate q = B/N)"]
    SUB --> FWD["Open-Weights Transformer + LoRA<br/>(LayerNorm Only — Zero BatchNorm)"]
    FWD --> CLIP["Exact Ghost Per-Example L2 Clipping<br/>||g_i||_2 <= C (100% Trainable Tensors)"]
    CLIP --> NOISE["Per-Rank CSPRNG Gaussian Noise<br/>N(0, sigma^2 C^2 I) on Prometheus GPU-CC"]
    NOISE --> UPD["DP-AdamW Adapter Update"]

    SUB & NOISE --> ACCT["Exact FFT PLD / RDP Accountant<br/>Claimed Budget (eps_claimed, delta)"]
    UPD --> CKPT["Audited DP-LoRA Checkpoint"]
    CKPT --> AUDIT["Single-Run Canary Privacy Auditor<br/>(Steinke et al. Exchangeability Bound)<br/>Empirical Lower Bound eps_emp (95% CI)"]
    ACCT & AUDIT --> GATE{"Verification Gate:<br/>eps_emp <= eps_claimed ?"}
    GATE -->|"Pass"| REL["Release + EU AI Act Annex III Dossier<br/>(SLSA v1.2 Build L3 / Source L4)"]
    GATE -->|"Violation Detected!"| BUG["Silent DP Bug Flagged!<br/>(Clipping / Subsampling / Seed / Norm Fault)"]
```

### Privacy Accounting Tightness Hierarchy & Auditing Directionality

```mermaid
flowchart LR
    subgraph UPPER["Theoretical Upper Bounds on Privacy Loss (Proof Side)"]
        BASIC["Basic Composition<br/>(Loose Linear Growth)"] --> ADV["Advanced Composition<br/>(O(sqrt(T)) Loose Constants)"]
        ADV --> RDP["Renyi DP (Mironov 2017)<br/>(Tight Moments, Slight Conversion Slack)"]
        RDP --> PLD["Exact FFT PLD / PRV (Gopi et al. 2021)<br/>(Tightest Provable Upper Bound eps_upper)"]
    end

    subgraph LOWER["Empirical Lower Bounds on Privacy Loss (Audit Side)"]
        BB["Black-Box Loss / LiRA Audit<br/>(Weaker Threat Model: eps_bb)"] --> WB["White-Box / Single-Run Canary Audit<br/>(Tight Empirical Floor: eps_emp)"]
    end

    WB -. "Bug-Free Implementation:<br/>eps_emp <= eps_upper" .- PLD
    WB -. "Broken Implementation:<br/>eps_emp > eps_upper (Falsified!)" .- PLD
```

### `CHU-6B5` Five-Phase DP-LLM Auditing Crucible

```mermaid
flowchart LR
    B["1. BUILD (Prometheus)<br/>Exact FFT PLD/RDP Accountant,<br/>Ghost-Clipped DP-LoRA &<br/>Single-Run Canary Auditor"] --> P["2. PROVE<br/>RDP-to-DP Conversion,<br/>Ghost-Clipping Trace Identity,<br/>Single-Run Validity & User-Level Bound"]
    P --> BR["3. BREAK (72h Crucible)<br/>4 Broken 'eps=2' Trainers:<br/>Unclipped Bias · Wrong Rate q<br/>BatchNorm Leak · Identical DDP Seed"]
    BR --> D["4. DEFEND<br/>100% Tensor Hook Audit,<br/>True Poisson + Per-Rank CSPRNG,<br/>CI Canary Gate + SLSA v1.2"]
    D --> L["5. LITIGATE & VIVA<br/>EU AI Act Reg. (EU) 2026/1744<br/>Annex III + GDPR Scorecard,<br/>25-Min Chalkboard Viva"]
```
