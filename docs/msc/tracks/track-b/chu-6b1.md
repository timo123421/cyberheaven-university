---
code: "CHU-6B1"
title: "Advanced Lattice & Code-Based Cryptography"
program: "msc"
semester: 1
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "3-1-1"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Analytic Proof & Cryptanalysis Exam": 35
  "Post-Quantum Dual-Family Signature Lab": 35
  "Chalkboard Security Reduction Oral Defence": 20
  "Weekly Research Critiques & Estimator Studios": 10
volatile_pct: 14
image: "../../../assets/images/courses/chu-6b1.webp"
last_verified: "2026-12-29"
---

# `CHU-6B1`: Advanced Lattice & Code-Based Cryptography

![CHU-6B1 Advanced Lattice and Code-Based Cryptography](../../../assets/images/courses/chu-6b1.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 1 (Year 1) | `MSC-B` | `5` | `2.5` | `3-1-1` | **Tier 0/1** (Bimodal) | Foundry | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

Post-quantum cryptography has crossed the threshold from theoretical contingency to mandatory global engineering infrastructure. On August 13, 2024, the National Institute of Standards and Technology (NIST) published three foundational Federal Information Processing Standards: **FIPS 203** (*Module-Lattice-Based Key-Encapsulation Mechanism Standard*, `ML-KEM`), **FIPS 204** (*Module-Lattice-Based Digital Signature Standard*, `ML-DSA`), and **FIPS 205** (*Stateless Hash-Based Digital Signature Standard*, `SLH-DSA`). Recognizing that relying exclusively on structured Euclidean lattices creates a monoculture risk should an unexpected algebraic breakthrough hit Module-LWE or Module-SIS, NIST selected the error-correcting-code-based KEM **HQC** (*Hamming Quasi-Cyclic*) on March 11, 2025 in **NIST IR 8545** (*Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process*), with draft standardization underway and final publication projected for 2027 in secondary transition benchmarks, while forthcoming **FIPS 206** (*FFT Over NTRU-Lattice-Based Digital Signature Algorithm*, `FN-DSA` / FALCON) remains in development. Meanwhile, **NIST IR 8547** (*Transition to Post-Quantum Cryptography Standards*, Final, October 2026) establishes timelines deprecating quantum-vulnerable 112-bit public-key algorithms after 2030 and disallowing classical RSA, finite-field Diffie-Hellman, and elliptic-curve public-key schemes after 2035.

As Roger Grimes's pre-standardization migration analyses and Jean-Philippe Aumasson's failure-mode taxonomies underscore, cryptographic security is not a binary label attached to an acronym; it is a dynamic equilibrium between mathematical hardness assumptions, concrete cryptanalytic algorithms, proof-model subtleties, and bandwidth-versus-latency engineering constraints. No single post-quantum family dominates across public-key size, ciphertext or signature length, signing latency, verification throughput, and implementation simplicity. Module lattices (`ML-KEM`, `ML-DSA`) offer balanced key sizes and fast Number Theoretic Transform (NTT) arithmetic; NTRU trapdoor lattices (`FN-DSA`) minimize signature-plus-public-key bandwidth at the price of delicate floating-point Gaussian sampling; quasi-cyclic codes (`HQC`) hedge mathematical diversity with decodable noise structures whose decryption-failure rate (DFR) must be bounded below $2^{-128}$ to defeat adaptive key-recovery attacks; and stateless hash trees (`SLH-DSA`) eliminate algebraic assumptions altogether in exchange for multi-kilobyte signatures and high signing cost.

`CHU-6B1` is the mathematical anchor of **M.Sc. Track B (Post-Quantum Cryptography & Privacy-Enhancing Technologies)**. Positioned in Semester 1 immediately following the pre-term Diagnostic Bridge (`CHU-500`), it elevates students from undergraduate applied algebra into graduate-level provable security and concrete cryptanalysis. Students prove worst-case-to-average-case reductions for Learning With Errors (LWE), Module-LWE, and Module-SIS, dissect the Fujisaki-Okamoto (FO) transform in the Quantum Random Oracle Model (QROM), analyze Fiat-Shamir with Aborts (`ML-DSA`) and GPV hash-and-sign trapdoors (`FN-DSA`), prove syndrome-decoding hardness and concatenated Reed-Muller/Reed-Solomon decryption failure bounds for `HQC`, and benchmark real-world cryptanalytic solvers—BKZ with progressive lattice sieving (`G6K`), primal/dual attacks, algebraic-hybrid solvers, and Information Set Decoding (ISD) from Prange through Stern and BJMM—inside the **Formal Verification & Reproducible Build Foundry**.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B1` (`>= 86%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Lattice Geometry & Hard Problems):** Formulate and prove foundational theorems in the geometry of numbers—Minkowski's convex body theorem, successive minima, dual lattices, Gaussian heuristic volume bounds, and Gram-Schmidt orthogonalization—and construct reductions linking $\mathrm{GapSVP}_\gamma$, $\mathrm{SIVP}_\gamma$, $\mathrm{LWE}$, $\mathrm{Ring\text{-}LWE}$, $\mathrm{Module\text{-}LWE}$, and $\mathrm{Module\text{-}SIS}$.
2. **ILO-2 (Standardized Lattice KEM & Signature Architectures):** Analyze the complete mathematical specifications, parameter rationales, rejection-sampling distributions, and security proofs (ROM and QROM) of **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, **FIPS 205 (`SLH-DSA`)**, and forthcoming **FIPS 206 (`FN-DSA`)**, including explicit Fujisaki-Okamoto implicit-rejection invariants and Fiat-Shamir-with-Aborts transcript zero-knowledge.
3. **ILO-3 (Code-Based Cryptography & Quasi-Cyclic Decoders):** Derive the hardness of Syndrome Decoding (SD) and Quasi-Cyclic Syndrome Decoding (QCSD), construct the **HQC** encryption and KEM specifications over $\mathbb{F}_2[X]/(X^n - 1)$, evaluate concatenated Reed-Solomon and duplicated Reed-Muller decoding error probabilities, and explain why bounded decryption-failure rates (DFR $< 2^{-\lambda}$) are strictly mandatory for IND-CCA2 security.
4. **ILO-4 (Concrete Lattice Cryptanalysis — BKZ & Sieving):** Implement, parameterize, and critically audit modern lattice-reduction attacks—LLL, BKZ-$\beta$, progressive BKZ, primal uSVP embedding, dual distinguishing attacks, hybrid meet-in-the-middle/BKZ attacks, and lattice sieving cost models (`BDGL`, `G6K`)—to derive defensible Core-SVP and RAM-bounded concrete bit-security estimates.
5. **ILO-5 (Concrete Code-Based Cryptanalysis — ISD):** Derive and evaluate classical and quantum Information Set Decoding (ISD) algorithms (Prange, Lee-Brickell, Stern/Dumer, May-Meurer-Thomae, Becker-Joux-May-Meurer, and Grover-accelerated ISD), quantifying quasi-cyclic speedup factors and decoding-failure reaction attacks on weakened code parameters.
6. **ILO-6 (Rigorous Parameter Engineering & Cryptographic Risk Synthesis):** Construct an audited, reproducible dual-family post-quantum parameter and implementation evaluation inside the Foundry, formally justify algorithm selection trade-offs across lattice, code, and hash families, and communicate failure-rate or cryptanalytic-margin regressions in regulatory and standards-body disclosure formats.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Analytic Proof Exam + Chalkboard Oral Defence | Cybersecurity Researcher |
| `ILO-3`, `ILO-4`, `ILO-5` | Post-Quantum Dual-Family Signature Lab + Estimator Studios | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Signature Lab (`Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, Semester 0):** Confirms graduate-entry fluency in linear algebra over finite rings and $\mathbb{R}^n$, discrete probability and tail inequalities (Chernoff/Hoeffding/sub-Gaussian bounds), cyclotomic quotient rings $R_q = \mathbb{Z}_q[x]/(x^n + 1)$, Rust/C bare-metal systems programming, and foundational theorem-proving syntax. External M.Sc. entrants who did not complete CyberHeaven's B.Sc. `MTH-221` and `SEC-221` clear any lattice or coding-theory gaps during the intensive August bridge before Semester 1 begins.

### Math-to-Metal Traceability Chain

`CHU-6B1` supplies the mathematical foundation consumed by every downstream Track B module and links abstract reductions directly to machine-level implementation realities:

1. **Polynomial Rings & Trapdoor Geometry $\to$ Constant-Time Silicon (`CHU-6B2`):** Every mathematical structure introduced in `CHU-6B1`—incomplete NTT splitting in `ML-KEM` ($q = 3329$), bit-packing and rejection loops in `ML-DSA` ($q = 8380417$), fast Fourier orthogonalization and discrete Gaussian sampling in `FN-DSA`, and constant-time Reed-Muller decoding in `HQC`—defines the exact arithmetic kernels hardened against timing, power, and fault leakage in `CHU-6B2`.
2. **Module-SIS & Fiat-Shamir with Aborts $\to$ Threshold & Verifiable Compute (`CHU-6B3`, `CHU-6B4`):** Understanding why `ML-DSA` rejection sampling aborts when $\|z\|_\infty \ge \gamma_1 - \beta$ directly explains why naive distributed lattice signing leaks secret shares across aborting transcripts in `CHU-6B3`, while lattice commitment schemes and Reed-Solomon proximity tests connect directly to post-quantum transparent proofs in `CHU-6B4`.
3. **LWE Hardness & Noise Distributions $\to$ Private Learning & Reusable Extractors (`CHU-6B5`):** Centered binomial and discrete Gaussian noise calibration in `CHU-6B1` parallels privacy-noise budget calibration in `CHU-6B5`, where lattice hardness also underpins post-quantum reusable fuzzy extractors and private inference protocols.
4. **Concrete Security Estimators $\to$ Global Standardization & Migration (`CHU-6B6`):** The Core-SVP, memory-bandwidth, and ISD cost curves derived in `CHU-6B1` provide the quantitative evidence base used in `CHU-6B6` to evaluate NIST security categories 1/3/5, ETSI/IETF hybrid combiners, and `NIST IR 8547` 2030/2035 migration deadlines.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B1` pairs three hours of mathematical lectures with a weekly Cryptanalysis Studio and Research Seminar:

| Week | Module Topic & Mathematical Theory | Foundry Studio & Cryptanalysis Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Cryptographic Function Taxonomy, Shor/Grover Threat Complexity & Quantum Random Oracle Model (QROM) Foundations | Calibrate Foundry reproducible Nix environment; model Shor vs. Grover resource scaling and Mosca HNDL urgency curves | Studio Memo 1 (Quantum Threat & Proof-Model Taxonomy) |
| 2 | Geometry of Numbers: Lattices, Determinants, Minkowski's Theorems, Successive Minima, Dual Lattices & Gaussian Heuristic | Implement Gram-Schmidt orthogonalization and Lovász condition verifier in Rust; empirically inspect orthogonality defect | Problem Set 1 (Minkowski & Dual Lattice Proofs) |
| 3 | LWE, Ring-LWE & Module-LWE: Worst-Case-to-Average-Case Reductions, Discrete Gaussians & Centered Binomial Distributions | Audit noise tail bounds for `ML-KEM` ($q=3329$, $\eta_1, \eta_2$) via exact convolution distributions vs. sub-Gaussian approximations | Estimator Studio 1 (Exact DFR Convolution) |
| 4 | Fujisaki-Okamoto (FO) Transform, Implicit Rejection & **FIPS 203 (`ML-KEM`)** End-to-End Architecture | Implement reference-exact `ML-KEM-768` (`K-PKE` + `FO` implicit rejection) in Rust `no_std` against NIST ACVP KAT vectors | Lab Milestone 1 (`ML-KEM-768` KAT-Verified Build) |
| 5 | Lattice Basis Reduction: LLL Polynomial-Time Proof, BKZ-$\beta$ Block Reduction, Geometric Series Assumption (GSA) & Z-Shape | Run LLL and progressive BKZ experiments on synthetic low-dimension LWE challenges in isolated Foundry containers | Estimator Studio 2 (GSA Slope & Root-Hermite Factor) |
| 6 | Modern Lattice Sieving: Nguyen-Vidick, NV/GaussSieve, Locality-Sensitive Filtering (`BDGL`), `G6K` Dimensions-for-Free & Memory Costs | Reproduce concrete bit-security estimates using the `lattice-estimator` across `ML-KEM-{512,768,1024}` under Core-SVP and RAM constraints | Problem Set 2 (Primal uSVP & Dual Attack Costing) |
| 7 | Short Integer Solution (`SIS` / `Module-SIS`), Lyubashevsky Fiat-Shamir with Aborts & **FIPS 204 (`ML-DSA`)** | Implement `ML-DSA-65` signing/verification pipeline including `HighBits`/`LowBits` hints and rejection-sampling bounds | Lab Milestone 2 (`ML-DSA` Rejection & Hint Audit) |
| 8 | NTRU Lattices, GPV Hash-and-Sign Trapdoors, Fast Fourier Orthogonalization (FFO) & Forthcoming **FIPS 206 (`FN-DSA` / FALCON)** | Analyze Gram-Schmidt norm bounds of NTRU trapdoor bases and IEEE-754 floating-point precision sensitivity in `FN-DSA` samplers | Mid-Term Air-Gapped Proof Checkpoint (Formative) |
| 9 | Stateless Hash-Based Signatures (**FIPS 205 `SLH-DSA`**): WOTS+, XMSS, FORS & Hypertree Security Beyond Algebraic Assumptions | Benchmark `SLH-DSA-SHAKE-128s/f` vs. `ML-DSA` and `FN-DSA` across signature size, verification cycles, and Merkle authentication paths | Research Critique 1 (Hash-Only Hedging Trade-Offs) |
| 10 | Algebraic Coding Theory for Cryptography: Linear Codes, Parity-Check Matrices, Gilbert-Varshamov Bound & Syndrome Decoding (SD) | Construct synthetic binary Goppa and quasi-cyclic parity-check matrices; verify MacWilliams weight-distribution bounds | Problem Set 3 (Syndrome Decoding Reductions) |
| 11 | **HQC (`NIST IR 8545`)** Specification: Quasi-Cyclic Ring $\mathbb{F}_2[X]/(X^n-1)$, Concatenated RM/RS Decoding & DFR Analysis | Implement didactic & full-parameter `HQC-128` PKE + FO KEM in Rust; verify concatenated Reed-Muller/Reed-Solomon error correction | Lab Milestone 3 (`HQC-128` Build & DFR Analysis) |
| 12 | Classic McEliece vs. HQC & Information Set Decoding (ISD): Prange, Stern/Dumer, MMT, BJMM & Quantum Grover-ISD Speedups | Build ISD cost-model calculator comparing classical and quantum syndrome decoding complexity on HQC and McEliece parameters | Estimator Studio 3 (ISD Complexity & QC Speedup) |
| 13 | Decryption-Failure Attacks (DFAs) & Reaction Cryptanalysis on Lattice and Code-Based KEMs | Analyze Guo-Johansson-Stankovski and D'Anvers-Vercauteren-Verbauwhede failure-boosting attacks; measure noise-correlation leakage | Research Critique 2 (Failure Boosting vs. FO Security) |
| 14 | Advanced & Emerging Attacks: Algebraic Subfield Attacks on NTRU, Hints-in-LWE (`DBDD`), Dual-Hybrid Refinements & Side-Channel Intersections | Integrate external hints (short-vector / modular hints) into Distorted Bounded Distance Decoding (`DBDD`) estimators | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **Dual-Family Post-Quantum Cryptanalysis Crucible (`Break` & `Defend`):** 72-Hour Synthetic Parameter Audit & Hardening | Break four intentionally weakened synthetic Foundry targets (sub-parameter LWE, biased-abort ML-DSA, high-DFR HQC, NTRU-overstretched); ship hardened parameters & proofs | Crucible Cryptanalysis & Hardening Dossier |
| 16 | Portfolio Hedging, Standards Critique (`NIST IR 8545` / `8547`) & Chalkboard Security-Reduction Mock Defenses | Deliver cross-family selection memo (`ML-KEM` + `HQC` + `ML-DSA`/`SLH-DSA`) with CRA/standards risk framing; run timed mock vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Analytic Proof & Cryptanalysis Exam and 25-minute individual Chalkboard Security-Reduction Oral Defence.)*

---

## Five-Phase Signature Lab

The capstone studio of `CHU-6B1` is the **Post-Quantum Dual-Family Cryptanalysis & Engineering Lab**, executed inside air-gapped **Formal Verification & Reproducible Build Foundry** containers with hermetic Nix toolchains, **SLSA v1.2 Build L3** isolated unforgeable provenance, and **Source L4 (Two-party review)** logging.

### Build

Students build a clean-room, deterministic Rust (`no_std`-compatible core with explicit integer arithmetic) dual-family cryptographic evaluation suite containing two complete KEM implementations and a concrete cryptanalytic estimator harness:

1. **FIPS 203 `ML-KEM-768` Engine:** Exact implementation of `K-PKE` and `ML-KEM` encapsulation/decapsulation over $R_q = \mathbb{Z}_{3329}[x]/(x^{256} + 1)$ at module rank $k = 3$, including `SHAKE128` matrix expansion (`XOF`), centered binomial sampling (`CBD_2`), compression/decompression, and **implicit-rejection Fujisaki-Okamoto** (`FO^\perp`) validation passing 100% of official NIST ACVP Known Answer Test (KAT) vectors.
2. **`HQC-128` Code-Based KEM Engine:** Complete implementation of quasi-cyclic binary polynomial multiplication in $\mathbb{F}_2[X]/(X^n - 1)$, fixed-weight vector sampling, concatenated shortened Reed-Solomon outer code plus duplicated Reed-Muller inner soft/hard-decision decoder, and FO-transformed CCA2 encapsulation/decapsulation following the `NIST IR 8545` HQC Round 4 specification.
3. **Dual-Family Concrete Security Estimator:** A reproducible Python/SageMath + Rust harness reproducing both **lattice primal/dual/hybrid BKZ-sieving** security bounds (cross-checked against the Albrecht-Player-Scott `lattice-estimator` and `G6K` dimensions-for-free models) and **Information Set Decoding (Prange/Stern/BJMM + Grover-ISD)** security bounds for HQC and Classic McEliece parameterizations.

### Prove

Before entering the Break phase, each student submits a rigorous mathematical proof portfolio (core lemmas handwritten/LaTeX under Tier 0 honor rules; key arithmetic bounds machine-checked in Lean 4 or Rocq 9.3.0 with zero proof placeholders):

1. **Module-LWE Noise Convolution & DFR Bound:** Derive the exact probability distribution of the decryption noise term $e_{\text{tot}} = \mathbf{e}^T \mathbf{r} + e_2 - \mathbf{s}^T \mathbf{e}_1 + \Delta_{\text{comp}}$ for `ML-KEM-768` (accounting for ciphertext compression rounding error $\Delta_{\text{comp}}$), prove via numerical convolution that $\Pr[\|e_{\text{tot}}\|_\infty \ge \lfloor q/4 \rfloor] < 2^{-164}$, and demonstrate why replacing exact convolution with loose Hoeffding bounds dramatically misestimates parameter margins.
2. **Fujisaki-Okamoto Implicit Rejection Reduction:** Write the complete game-hopping sequence transforming an IND-CPA public-key encryption scheme with decryption-failure rate $\delta$ into an IND-CCA2 KEM (`FO^\perp`), proving precisely where the additive failure term $q_H \cdot \delta$ enters the adversary's advantage bound and why implicit rejection (returning pseudorandom key $\bar{K} = H(z \| c)$ instead of $\bot$) prevents chosen-ciphertext validity oracles.
3. **Fiat-Shamir with Aborts Zero-Knowledge Proof (`ML-DSA`):** Prove that rejecting candidate signatures whenever $\|z\|_\infty \ge \gamma_1 - \beta$ or $\|\text{LowBits}(w - cs_2)\|_\infty \ge \gamma_2 - \beta$ renders the output distribution of $(z, c)$ statistically independent of the secret key $(\mathbf{s}_1, \mathbf{s}_2)$, deriving the exact expected repetition count $M = \exp(\cdot)$ as a function of $\gamma_1, \beta, \tau$.
4. **HQC Decoding-Error Tail Proof:** Derive the upper bound on the concatenated Reed-Muller + Reed-Solomon decoding failure probability under fixed-weight binary error vectors $(e, r_1, r_2, x, y)$, demonstrating why the `HQC-128` parameter set achieves $\mathrm{DFR} < 2^{-128}$ under independence assumptions and identifying the exact correlation edge cases audited during NIST Round 4.

### Break

During a controlled **72-hour Foundry Cryptanalysis Crucible** (Week 15), faculty release four isolated, uniquely seeded synthetic challenges representing realistic mathematical misconfigurations of post-quantum designs (strictly reduced-security synthetic parameters inside air-gapped Foundry instances):

1. **Challenge 1 — Under-Parameterized Module-LWE / Primal uSVP Recovery:** A synthetic Module-LWE public key uses an undersized modulus-to-noise ratio and reduced module rank (`n=64, k=2`). Students formulate Kannan's primal uSVP embedding lattice, run progressive BKZ with exact block-size selection inside the Foundry, and recover the exact short secret vector $(\mathbf{s}, \mathbf{e})$.
2. **Challenge 2 — Missing Rejection Sampling in Didactic `ML-DSA`:** A faulted signature oracle omits the $\|z\|_\infty < \gamma_1 - \beta$ rejection check (mirroring classic Fiat-Shamir transcript leakage). Students collect synthetic transcripts $(c_i, z_i)$, prove mathematically that $\mathbb{E}[z_i \cdot \bar{c}_i]$ correlates linearly with secret polynomial $\mathbf{s}_1$, and recover the full signing key via statistical aggregation and linear least-squares estimation.
3. **Challenge 3 — High-DFR Code-Based Reaction Attack on Weakened HQC:** A synthetic `HQC` instance employs an improperly tightened weight bound producing an elevated decryption-failure rate ($\mathrm{DFR} \approx 2^{-14}$). Students construct a failure-boosting ciphertext generator targeting high-weight coordinates, query the isolated synthetic decapsulation oracle to observe failure correlations, reconstruct the weight-spectrum of secret vector $(x, y)$, and recover the secret key using a sparse-syndrome linear solver.
4. **Challenge 4 — Overstretched NTRU & Side-Hint `DBDD` Attack:** Given a synthetic NTRU-like key with an overstretched modulus $q \gg n^2$ plus three leaked modular linear hints on the secret polynomial, students integrate the hints into a Distorted Bounded Distance Decoding (`DBDD`) lattice instance, quantify the exact BKZ block-size drop, and extract the trapdoor basis.

### Defend

Students remediate all four structural classes in their own Foundry implementations and produce a hardened dual-family parameter specification:

- **Cryptanalytic Margin Hardening:** Re-parameterize the weakened LWE and HQC schemes using the verified dual-family estimator to enforce $\ge 128$-bit Core-SVP and ISD classical security margins alongside $\mathrm{DFR} < 2^{-128}$, documenting exact memory-bandwidth versus gate-count trade-offs under `NIST` Categories 1, 3, and 5.
- **Strict Abort & Implicit-Rejection Enforcement:** Enforce complete `ML-DSA` rejection predicates (`||z||_\infty`, `LowBits`, `ct0`, and hint-weight bounds) plus deterministic hedged signing (FIPS 204 §5.2) and `ML-KEM` implicit rejection with constant-time ciphertext re-encryption comparison (`FO^\perp`), verified by automated property tests across 10,000 adversarial malformed ciphertexts.
- **Reproducible Artifact Attestation:** Package the verified Rust engines, exact convolution scripts, and Lean 4/Rocq proof artifacts inside a hermetic Nix flake (providing build hermeticity orthogonal to SLSA Build) attested with **SLSA v1.2 Build L3** isolated build provenance and peer-approved under **SLSA v1.2 Source L4 (Two-party review)** inside the Foundry repository.

### Litigate

Mathematical margin erosion creates immediate regulatory and architectural risk across European critical infrastructure. Each student authors a **Post-Quantum Cryptanalytic Risk & Standards Advisory** covering:

- **Algorithmic Monoculture Defense (`NIST IR 8545` & `8547`):** Write a structured executive-technical justification advising a European payment-clearing operator on why deploying both lattice-based `ML-KEM` (FIPS 203) and code-based `HQC` (`NIST IR 8545`) as crypto-agile options hedges systemic lattice-cryptanalysis shock ahead of the proposed 2030/2035 deprecation milestones.
- **EU CRA Art. 14 Vulnerability Triage for Cryptographic Flaws:** Map a newly discovered decryption-failure boosting oracle or missing `ML-DSA` rejection check to the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** Art. 14 mandatory reporting timeline (24h early warning / 72h notification via ENISA SRP / NL MijnNCSC, active since September 11, 2026; full CE conformity December 11, 2027), articulating why cryptanalytic weaknesses that enable practical key recovery constitute reportable security vulnerabilities even with zero memory corruption.
- **Linux Foundation CVD Disclosure Protocol:** Draft a sanitized coordinated-disclosure brief specifying minimal synthetic proof-of-concept parameters, exact mathematical patch guidance, and responsible embargo sequencing.

---

## Assessment & Rubric

Grading in `CHU-6B1` enforces independent mathematical mastery via Tier 0 exams and oral defenses paired with reproducible Tier 1 cryptanalytic tooling. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Analytic Proof & Cryptanalysis Exam** | `35%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (lattice reductions, FO/Fiat-Shamir proofs, ISD complexity) | `>= 60%` |
| **Post-Quantum Dual-Family Signature Lab** | `35%` | KAT-verified `ML-KEM`/`HQC` builds + formal DFR/FO/abort proofs + 72h Crucible breaks + SLSA v1.2 hardened release + Litigate memo | `>= 65%` |
| **Chalkboard Security Reduction Oral Defence** | `20%` | 25-minute individual Tier 0 blackboard interrogation on reductions, parameter margins, and submitted Rust/estimator code (2 examiners on borderlines; budgeted within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly Research Critiques & Estimator Studios** | `10%` | Structured weekly critiques of primary IACR/NIST papers and verified Foundry estimator scripts | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Provable Security & Algebraic Rigor** | Complete, tight reductions (LWE/SIS, FO QROM, Fiat-Shamir aborts, exact DFR convolution) with zero hand-waved probability bounds | Sound overall reduction structure with minor asymptotic or tail-bound imprecision | Correct high-level security intuition but gaps in hybrid game hops or abort distribution proofs | Circular reductions, invalid norm inequalities, or confusion between CPA and CCA2 models |
| **Dual-Family Engineering & Estimator Accuracy** | Both `ML-KEM-768` and `HQC-128` pass 100% KAT vectors; estimator matches `lattice-estimator` and ISD benchmarks within `< 1` bit | Both engines pass functional round-trips and core KATs; estimator aligns within `2–3` bits | One engine incomplete or relies on loose Gaussian approximations instead of exact DFR convolution | Fails KAT vectors, imports external PQC crates, or miscomputes core ring arithmetic |
| **Crucible Cryptanalysis (`Break`)** | Recovers keys across all 4 synthetic challenges with mathematically sound BKZ/abort/DFR/DBDD analyses within 72h | Recovers 3–4 synthetic keys with clear root-cause explanations | Recovers 2 keys; struggles to calibrate BKZ block size or failure-boosting bias | Recovers `< 2` keys or relies on ad-hoc brute force without mathematical modeling |
| **Chalkboard Oral Defence** | Derives reductions live on board, defends parameter choices across lattice/code/hash trade-offs, and traces own code instantaneously | Explains own proofs and implementations clearly with minor examiner prompting | Confuses primal vs. dual attacks, misses implicit-rejection rationale, or hesitates on own code | Cannot derive core inequalities or explain submitted Foundry code (integrity escalation) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Chalkboard Oral Defence**, faculty draw from and perturb the following 10 questions (zero notes, zero devices):

1. **Minkowski's Theorem & Root-Hermite Factor Scaling:** *State Minkowski's first theorem for a full-rank lattice $\Lambda \subset \mathbb{R}^n$ and relate $\lambda_1(\Lambda)$ to the Gaussian heuristic. Then explain why BKZ-$\beta$ achieves a root-Hermite factor $\delta_\beta \approx \left(\frac{\beta}{2\pi e}(\pi \beta)^{1/\beta}\right)^{1/(2(\beta-1))}$ and how changing $\beta$ trades polynomial-time overhead against exponential SVP-oracle cost.*
   - *Expected Mastery:* Exact volume bound $\lambda_1(\Lambda) \le \sqrt{n} \det(\Lambda)^{1/n}$, Gaussian heuristic $\sqrt{n/(2\pi e)} \det(\Lambda)^{1/n}$, GSA slope interpretation, and asymptotic BKZ/sieving trade-off (`0.292 \beta` classical BDGL / `0.265 \beta` quantum heuristic).
2. **Primal uSVP vs. Dual Distinguishing Attacks on Module-LWE:** *Write down Kannan's embedding matrix for turning an LWE instance $(\mathbf{A}, \mathbf{b} = \mathbf{A}\mathbf{s} + \mathbf{e} \bmod q)$ into a unique-SVP instance, and write down the primal success condition linking $\sigma \sqrt{\beta}$ to the projected Gram-Schmidt norm $\|b^*_{d-\beta+1}\|$. How does a dual attack differ structurally?*
   - *Expected Mastery:* Exact embedding basis construction, projection condition $\sigma\sqrt{\beta} \le \delta_\beta^{2\beta - d - 1} q^{m/d}$, and explanation that dual attacks search for short vectors $\mathbf{v}$ in the dual lattice $\Lambda_q^\perp(\mathbf{A})$ so $\langle \mathbf{v}, \mathbf{e} \rangle$ distinguishes from uniform.
3. **Fujisaki-Okamoto Implicit vs. Explicit Rejection in FIPS 203:** *In `ML-KEM`, why does decapsulation return a pseudorandom key derived from a secret seed $z$ and the malformed ciphertext $c$ (`K_bar = J(z || c)`) rather than returning an explicit error symbol $\bot$? Trace how an adversary exploits explicit rejection if decapsulation also leaks timing differences.*
   - *Expected Mastery:* Explains QROM IND-CCA2 tightening (`FO^\perp` vs. `FO^\bot`), avoidance of plaintext-checking/validity-oracle leakage at protocol boundaries, and the necessity of constant-time selection between $K$ and $\bar{K}$.
4. **Why `ML-DSA` Must Abort:** *Write the signing equation $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ in FIPS 204. Prove geometrically on the board why releasing $\mathbf{z}$ without rejecting samples where $\|\mathbf{z}\|_\infty \ge \gamma_1 - \beta$ leaks the secret vector $\mathbf{s}_1$ across multiple signatures.*
   - *Expected Mastery:* Shows $\mathbf{z}$ lies in the shifted box $[-\gamma_1, \gamma_1]^m + c\mathbf{s}_1$; restricting output to the interior box $[-\gamma_1 + \beta, \gamma_1 - \beta]^m$ ensures every released $\mathbf{z}$ has uniform conditional density independent of $c\mathbf{s}_1$.
5. **Why `ML-KEM` Uses Incomplete NTT Splitting:** *FIPS 203 sets $n = 256$ and $q = 3329$. Check $q - 1 \bmod 512$ and prove why `ML-KEM` splits $x^{256} + 1$ into 128 quadratic factors rather than 256 linear factors, whereas `ML-DSA` ($q = 8380417$) splits completely into 256 linear factors.*
   - *Expected Mastery:* Computes $3328 = 256 \times 13$ (divisible by $256$, not $512$), yielding $\prod_{i=0}^{127} (x^2 - \zeta^{2\text{br}_7(i)+1})$ requiring base-case degree-2 schoolbook multiplications; checks $8380416 = 2^{13} \times 1023$, divisible by $512$.
6. **GPV Trapdoors & Floating-Point Fragility in Forthcoming FIPS 206 (`FN-DSA`):** *Contrast the signing paradigm of `ML-DSA` (Fiat-Shamir with Aborts) against `FN-DSA` / FALCON (GPV hash-and-sign over NTRU lattices). Why does `FN-DSA` produce dramatically smaller signatures yet demand 53-bit IEEE-754 floating-point precision during Fast Fourier Sampling?*
   - *Expected Mastery:* Explains Gram-Schmidt orthogonalization tree over NTRU trapdoor basis $(f, g, F, G)$ and discrete Gaussian sampling around arbitrary rational centers; explains why integer rounding errors distort the Gaussian tail and leak trapdoor orientation (parallelepiped leakage).
7. **Concatenated Decoding & DFR in `HQC` (`NIST IR 8545`):** *Write down the noisy codeword equation decrypted by an `HQC` recipient and explain why `HQC` concatenates a shortened Reed-Solomon outer code with a duplicated Reed-Muller inner code. Why must its DFR sit below $2^{-128}$?*
   - *Expected Mastery:* Derives $v - u \cdot y = mG + (x \cdot r_2 - r_1 \cdot y + e)$; explains that Reed-Muller handles high-rate localized bit errors while Reed-Solomon absorbs residual block erasures/errors; explains how any non-negligible DFR lets an attacker craft failure-boosting ciphertexts correlating failures with secret support coordinates.
8. **Information Set Decoding (Prange vs. Stern/BJMM):** *Explain Prange's 1962 ISD algorithm for solving $\mathbf{H}\mathbf{e}^T = \mathbf{s}^T$ over $\mathbb{F}_2$ and compute its success probability for code length $n$, dimension $k$, and error weight $w$. How does Stern's algorithm improve the exponent using birthday collisions?*
   - *Expected Mastery:* Prange requires all $w$ error bits to fall outside a chosen $k$-bit information set, probability $\binom{n-k}{w}/\binom{n}{w}$; Stern splits the $k$-set (plus $\ell$ extra zero-syndrome bits) into two halves of weight $p$ each and matches partial syndromes in a hash table, trading memory for exponential speedup.
9. **Stateless Hash-Based Hedging (`FIPS 205 SLH-DSA`):** *Suppose a breakthrough tomorrow reduces Module-LWE and QCSD security by 40 bits. Why does `SLH-DSA` remain unbroken, what minimal cryptographic assumptions does it actually require, and why is it impractical as a drop-in replacement for every TLS leaf signature?*
   - *Expected Mastery:* Relies solely on tweakable hash-function properties (second-preimage resistance, PRF/DM-SPR) with zero algebraic structure; explains `7.8–49.8 KB` signature sizes and slow signing times making it ideal for firmware/root-CA anchors rather than high-frequency ephemeral handshakes.
10. **Live Estimator & Code Perturbation:** *Examiner inspects the student's `ML-KEM` or `HQC` code and asks: "If I change the `ML-KEM` compression bit-width $d_v$ from 4 to 3, or reduce the `HQC` Reed-Muller repetition multiplicity by one, trace step-by-step how the exact decryption-failure probability and IND-CCA2 bound change."*
    - *Expected Mastery:* Recomputes rounding error variance / decoding error radius on the board and updates the failure probability order of magnitude cleanly, confirming personal ownership of the submitted artifacts.

---

## AI Policy

`CHU-6B1` enforces CyberHeaven University's **Tier 0/1 Bimodal AI Doctrine** to guarantee deep mathematical autonomy while preparing graduate researchers for modern computational cryptanalysis:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly enforced for the Analytic Proof & Cryptanalysis Exam, the Mid-Term Proof Checkpoint, the 25-minute Chalkboard Security Reduction Oral Defence, and the initial mathematical derivations in the `Prove` phase. Both written exams run inside physically isolated, **RF-shielded Tier 0 halls** on air-gapped workstations, directly countering hidden wearable-AI evasion and the **VeriContest** v2 empirical gap (John Berberian, Zichen Xie et al., `arXiv:2605.08553`, `1,006` problems, where the strongest evaluated model achieved `97.51%` `pass@1` on `CodeGen` but only `57.16%` on `SpecGen`, `13.82%` on `ProofGen`, and `6.76%` end-to-end; analyzed alongside `Rust-Prover`, Traian Șerbănuță et al., `arXiv:2610.03994`, October 2026, `1,325` theorems across `1,007` problems).
- **Tier 1 (Audited Force-Multiplier):** Permitted during the `Build`, `Break`, and `Defend` Foundry studio phases for generating test-vector parsers, visualizing high-dimensional BKZ GSA profiles, or automating repetitive `lattice-estimator` parameter sweeps. Every Tier 1 usage requires a cryptographically signed Git commit trail, a complete prompt/tool-call audit log, and independent human verification of every equation, constant, and proof step—reflecting ISC2 2026 empirical evidence that `64%` of security professionals remain personally accountable when AI outputs fail.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring is used (**EU AI Act Art. 5**). Any optional formative literature-triage or proof-hint tool deployed in later cohorts obeys **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** **Art. 50** upfront AI-disclosure mandates (active August 2, 2026), maintains human-only summative grading, and adheres to **Annex III** conformity timelines (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B1` teaches advanced lattice and code-based cryptanalysis exclusively to build, validate, and standardize resilient post-quantum cryptography:

- **Synthetic Foundry Scope Only:** Every `Break` challenge in the 72-hour Cryptanalysis Crucible targets synthetic, intentionally weakened parameter sets (`n=64` LWE, faulted didactic `ML-DSA`, elevated-DFR synthetic `HQC`, overstretched toy NTRU) hosted inside air-gapped Foundry containers. No production cryptographic endpoints, commercial HSMs, or live networks are ever targeted.
- **Defender-First Remediation & CVD:** All cryptanalytic scripts are paired immediately with provably hardened parameterizations and defensive checks. Should graduate research uncover a real-world flaw in an upstream open-source PQC library or draft specification, disclosure follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** and the **CHU Adversarial Covenant**.
- **Dual-Use Export Governance:** Cryptographic software and cryptanalytic research intersect **EU Dual-Use Regulation (EU) 2021/821** Category 5 Part 2 (Information Security) under the fully replaced Annex I active from November 20, 2026. All `CHU-6B1` code operates strictly within the fundamental scientific research and public-domain open-source cryptographic exclusions governed by CHU's Internal Compliance Programme, with mandatory export review prior to any non-public Intangible Technology Transfer (ITT) outside the EU.

---

## Readings & Resources

### Primary Textbooks & Monographs
1. **Chris Peikert**, *A Decade of Lattice Cryptography*, Foundations and Trends in Theoretical Computer Science, Vol. 10, No. 4 (2016), pp. 283–424 — Open-access survey at [https://eprint.iacr.org/2015/939](https://eprint.iacr.org/2015/939).
2. **Daniele Micciancio and Shafi Goldwasser**, *Complexity of Lattice Problems: A Cryptographic Perspective*, Springer International Series in Engineering and Computer Science, Vol. 671 (2002), ISBN `978-0-7923-7688-0`.
3. **Roger A. Grimes**, *Cryptography Apocalypse: Preparing for the Day When Quantum Computing Breaks Today's Crypto*, John Wiley & Sons, Hoboken, NJ (2020), ISBN 978-1-119-61819-5 — Part I–II (physical qubit error-correction constraints, Shor/Grover complexity matrix, cross-family PQC key/ciphertext/bandwidth trade-offs, and historical Round 2 baseline updated to 2024–2026 NIST finals).
4. **Jean-Philippe Aumasson**, *Serious Cryptography: A Practical Introduction to Modern Encryption*, No Starch Press, San Francisco, CA (2018), ISBN 978-1-59327-826-7 — Chapters 1, 3, 9, and 14 (security models, real-world oracle gaps, hard problems, and post-quantum family contrasts).
5. **Marius Iulian Mihailescu and Stefania Loredana Nita**, *Pro Cryptography and Cryptanalysis: Creating Advanced Algorithms with C# and .NET*, Apress / Springer Nature, New York, NY (2021), ISBN 978-1-4842-6366-2, DOI `10.1007/978-1-4842-6367-9` — Chapters 1–2 (formal trapdoor, one-way, permutation, and entropy foundations supporting security reductions).

### NIST Standards & Official Specifications
6. **NIST FIPS 203**, *Module-Lattice-Based Key-Encapsulation Mechanism Standard* (August 13, 2024) — [https://csrc.nist.gov/pubs/fips/203/final](https://csrc.nist.gov/pubs/fips/203/final).
7. **NIST FIPS 204**, *Module-Lattice-Based Digital Signature Standard* (August 13, 2024) — [https://csrc.nist.gov/pubs/fips/204/final](https://csrc.nist.gov/pubs/fips/204/final).
8. **NIST FIPS 205**, *Stateless Hash-Based Digital Signature Standard* (August 13, 2024) — [https://csrc.nist.gov/pubs/fips/205/final](https://csrc.nist.gov/pubs/fips/205/final).
9. **Gorjan Alagic, Maxime Bros, Pierre Ciadoux, David Cooper, Quynh Dang, Thinh Dang, John Kelsey, Jacob Lichtinger, Yi-Kai Liu, Carl Miller, Dustin Moody, Rene Peralta, Ray Perlner, Angela Robinson, Hamilton Silberg, Daniel Smith-Tone, and Noah Waller**, *NIST IR 8545: Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process* (March 11, 2025) — [https://csrc.nist.gov/pubs/ir/8545/final](https://csrc.nist.gov/pubs/ir/8545/final).
10. **NIST IR 8547**, *Transition to Post-Quantum Cryptography Standards* (Final, October 2026; establishing 2030 deprecation and 2035 disallowance timelines) — [https://csrc.nist.gov/pubs/ir/8547/final](https://csrc.nist.gov/pubs/ir/8547/final).
11. **Carlos Aguilar Melchor, Nicolas Aragon, Slim Bettaieb, Loïc Bidoux, Olivier Blazy, Jean-Christophe Deneuville, Philippe Gaborit, Edoardo Persichetti, Gilles Zémor, et al.**, *HQC (Hamming Quasi-Cyclic) Specification* — [https://pqc-hqc.org/](https://pqc-hqc.org/).

### Seminal Peer-Reviewed Research Papers
12. **Oded Regev**, *On Lattices, Learning with Errors, Random Linear Codes, and Cryptography*, Journal of the ACM, Vol. 56, No. 6 (2009), Article 34 (preliminary version STOC 2005).
13. **Martin R. Albrecht, Rachel Player, and Sam Scott**, *On the Concrete Hardness of Learning with Errors*, Journal of Mathematical Cryptology, Vol. 9, No. 3 (2015), pp. 169–203, DOI `10.1515/jmc-2015-0016` (with live `lattice-estimator` repository).
14. **Martin R. Albrecht, Léo Ducas, Gottfried Herold, Elena Kirshanova, Eamonn W. Postlethwaite, and Marc Stevens**, *The General Sieve Kernel and New Records in Lattice Reduction* (`G6K`), Advances in Cryptology – EUROCRYPT 2019, LNCS 11477, pp. 717–746.
15. **Anja Becker, Léo Ducas, Nicolas Gama, and Thijs Laarhoven**, *New Directions in Nearest Neighbor Searching with Applications to Lattice Sieving* (`BDGL`), SODA 2016, pp. 10–24.
16. **Vadim Lyubashevsky**, *Fiat-Shamir with Aborts: Applications to Lattice and Factoring-Based Signatures*, ASIACRYPT 2009, LNCS 5912, pp. 598–616.
17. **Craig Gentry, Chris Peikert, and Vinod Vaikuntanathan**, *Trapdoors for Hard Lattices and New Cryptographic Constructions* (GPV framework), STOC 2008, pp. 197–206.
18. **Dennis Hofheinz, Kathrin Hövelmanns, and Eike Kiltz**, *A Modular Analysis of the Fujisaki-Okamoto Transformation*, TCC 2017, LNCS 10677, pp. 341–371, DOI `10.1007/978-3-319-70500-2_12`.
19. **Anja Becker, Antoine Joux, Alexander May, and Alexander Meurer**, *Decoding Random Binary Linear Codes in $2^{n/20}$: How $1 + 1 = 0$ Improves Information Set Decoding* (`BJMM`), EUROCRYPT 2012, LNCS 7237, pp. 520–536, DOI `10.1007/978-3-642-29011-4_31`.
20. **Jan-Pieter D'Anvers, Frederik Vercauteren, and Ingrid Verbauwhede**, *The Impact of Error Dependencies on Ring/Mod-LWE/LWR Based Schemes*, PQCrypto 2019, LNCS 11505, pp. 103–115.

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6B1` (`volatile_pct: 14`, strictly `<= 18%`, verified `2026-12-29`) comprises the dated standardization and cryptanalytic frontier refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked stable ILOs:

- **NIST PQC Portfolio State (`2026-12-29`):** Tracks finalized **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, and **FIPS 205 (`SLH-DSA`)** (published August 13, 2024), the March 11, 2025 Round 4 selection of **HQC** (`NIST IR 8545`, draft standard in progress with 2027 finalization projected in secondary trackers), and forthcoming **FIPS 206 (`FN-DSA` / FALCON)** status, plus NIST's on-ramp additional digital signature candidates (structured/unstructured code, multivariate, MPC-in-the-head, and isogeny signatures).
- **Concrete Lattice & ISD Cost-Model Frontier:** Tracks updates to the `lattice-estimator`, GPU-accelerated `G6K` sieving records, dual-attack independence debates, and memory-bandwidth-adjusted classical/quantum ISD bounds affecting Category 1/3/5 margins.
- **Regulatory Transition Alignment:** Anchors the `Litigate` phase to **NIST IR 8547** (Final, October 2026) transition dates (post-2030 deprecation of 112-bit / quantum-vulnerable keys; post-2035 disallowance) and active **EU CRA Art. 14** vulnerability reporting (effective September 11, 2026; full CE conformity December 11, 2027).

---

## Diagrams

### Post-Quantum Cryptographic Family Architecture & Hardness Hedging

```mermaid
flowchart TB
    QUANTUM["Quantum Threat Model<br/>Shor (Poly-Time Breaks RSA/ECC/DH)<br/>Grover (Quadratic Speedup on Search)"]

    subgraph LAT["Structured Lattice Family"]
        MLWE["Module-LWE / Module-SIS<br/>R_q = Z_q[x]/(x^256+1)"]
        NTRU["NTRU Trapdoor Lattices<br/>Fast Fourier Sampling"]
        F203["FIPS 203: ML-KEM<br/>(FO Implicit Rejection)"]
        F204["FIPS 204: ML-DSA<br/>(Fiat-Shamir w/ Aborts)"]
        F206["Forthcoming FIPS 206: FN-DSA<br/>(Compact GPV Trapdoor)"]
    end

    subgraph CODE["Code-Based Family (Lattice Hedge)"]
        QCSD["Quasi-Cyclic Syndrome Decoding<br/>F_2[X]/(X^n-1)"]
        HQC["HQC (NIST IR 8545, Mar 2025)<br/>Concatenated RM + RS Decoder<br/>DFR < 2^-128"]
    end

    subgraph HASH["Hash-Based Family (Algebra-Free Hedge)"]
        TWH["Tweakable Hash Security<br/>(WOTS+ / XMSS / FORS)"]
        F205["FIPS 205: SLH-DSA<br/>(Stateless Hypertree)"]
    end

    subgraph CRYPT["Concrete Cryptanalysis Solvers"]
        BKZ["BKZ-beta + G6K Sieving<br/>Primal uSVP / Dual / DBDD"]
        ISD["ISD (Prange -> Stern -> BJMM)<br/>+ Reaction Failure-Boosting"]
    end

    QUANTUM --> LAT & CODE & HASH
    MLWE --> F203 & F204
    NTRU --> F206
    QCSD --> HQC
    TWH --> F205
    F203 & F204 & F206 -. "Concrete Bit-Security" .- BKZ
    HQC -. "Decoding & DFR Audit" .- ISD
```

### Fujisaki-Okamoto Implicit Rejection (`ML-KEM` / `HQC`) vs. Failure-Boosting Oracle Risk

```mermaid
flowchart LR
    CT["Incoming Ciphertext c"] --> DEC["PKE.Dec(sk, c)<br/>Recover Candidate m'"]
    DEC --> REENC["Deterministic Re-Encryption<br/>(K', r') = G(m' || H(pk))<br/>c' = PKE.Enc(pk, m'; r')"]
    REENC --> CMP{"Constant-Time<br/>Check: c == c' ?"}
    CMP -->|"Match (Valid)"| OK["Output Shared Key<br/>K = K'"]
    CMP -->|"Mismatch (Invalid)"| REJ["Implicit Rejection<br/>Output K_bar = J(z || c)<br/>(No Explicit Error Oracle)"]

    DEC -. "If DFR > 2^-128" .-> FAIL["Genuine Valid Ciphertext Fails<br/>c != c' Leaks Noise Correlation<br/>with Secret Key (Reaction Attack)"]
```

### `CHU-6B1` Five-Phase Dual-Family Crucible Flow

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>Clean-Room ML-KEM-768,<br/>HQC-128 & BKZ/ISD<br/>Concrete Estimator"] --> P["2. PROVE<br/>Exact DFR Convolution,<br/>FO QROM Reduction,<br/>ML-DSA Abort ZK"]
    P --> BR["3. BREAK (72h Crucible)<br/>4 Weakened Targets:<br/>Primal uSVP · No-Abort DSA<br/>High-DFR HQC · Hint DBDD"]
    BR --> D["4. DEFEND<br/>Category 1/3/5 Re-Param,<br/>Strict Aborts & FO^perp,<br/>SLSA v1.2 Build L3 / Src L4"]
    D --> L["5. LITIGATE & VIVA<br/>Monoculture Hedge Brief,<br/>CRA Art. 14 / CVD Filing,<br/>25-Min Chalkboard Viva"]
```
