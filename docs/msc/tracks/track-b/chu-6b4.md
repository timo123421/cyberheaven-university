---
code: "CHU-6B4"
title: "Zero-Knowledge Proofs & Verifiable Compute"
program: "msc"
semester: 2
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "3-2-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Prometheus"
prerequisites:
  - "CHU-502"
  - "CHU-6B1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Soundness & Proof-System Exam": 35
  "Verifiable Compute & Under-Constrained Circuit Audit Lab": 35
  "Chalkboard Soundness & Circuit-Bug Oral Defence": 20
  "Weekly Prover Benchmarks & Constraint-Audit Studios": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6b4.webp"
last_verified: "2026-12-29"
---

# `CHU-6B4`: Zero-Knowledge Proofs & Verifiable Compute

![CHU-6B4 Zero-Knowledge Proofs and Verifiable Compute](../../../assets/images/courses/chu-6b4.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 2 (Year 1) | `MSC-B` | `5` | `2.5` | `3-2-0` | **Tier 0/1** (Bimodal) | Foundry, Prometheus | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Zero-Knowledge Proofs (ZKPs) and Succinct Non-Interactive Arguments of Knowledge (SNARKs / STARKs) have evolved from theoretical complexity-theory milestones into critical verification engines for sovereign digital identity (European Digital Identity Wallet selective disclosure built on W3C VCDM 2.0), verifiable cloud and AI inference provenance, privacy-preserving regulatory compliance, and scalable decentralized settlement. Rather than trusting an opaque cloud operator, an untrusted prover executes an arbitrary computation—ranging from an identity-attribute check to a full RISC-V program inside a zero-knowledge virtual machine (**zkVM**)—and emits a compact cryptographic proof verifiable in milliseconds without revealing private witnesses.

Yet the operational reality of zero-knowledge engineering between 2026 and 2031 exposes a severe security asymmetry documented systematically in **Chaliasos et al.'s** *SoK: What Don't We Know? Understanding Security Vulnerabilities in SNARKs* (USENIX Security 2024) and across real-world smart-contract and rollup security audits: the overwhelming majority of catastrophic production ZKP failures do **not** stem from breaking elliptic-curve pairings or collision-resistant hashes, but from **under-constrained arithmetic circuits**, missing range checks, non-deterministic witness assignments, Fiat-Shamir transcript omissions ("frozen heart" bugs), and soundness mismatches across custom lookup arguments. Just as on-chain contract audits cataloged subtle invariant violations (forced balance injection, unchecked return values, and manipulable randomness), a single missing polynomial constraint inside a Circom, Halo2, Noir, or zkVM gadget allows a malicious prover to forge a valid proof for a false statement—silently passing every positive unit test because honest witness generators never exercise the missing constraint.

At the same time, proof-system design itself is undergoing rapid architectural convergence. Pairing-based **Groth16** remains unbeatable for minimal proof size (`~128–192 bytes`) and constant verification cost at the expense of circuit-specific trusted setups; **PLONK** (Gabizon, Williamson, and Ciobotaru) generalized arithmetization via universal updatable setups, custom gates, and permutation/lookup arguments; hash-based **FRI** and **STARKs** (Ben-Sasson et al.) eliminate trusted setups and achieve post-quantum plausibility through Reed-Solomon proximity testing; **folding schemes**—**Nova** (Kothapalli, Setty, and Tzialla, CRYPTO 2022) and **HyperNova** (Kothapalli and Setty, 2023) for Customizable Constraint Systems (`CCS`)—replace expensive SNARK-inside-SNARK recursion with algebraic instance folding for Incrementally Verifiable Computation (`IVC`); and lookup-centric zkVMs such as **Jolt** (Arun, Setty, and Thaler, EUROCRYPT 2024) alongside STARK-based RISC-V zkVMs (`SP1`, `RISC Zero`) compress full general-purpose ISA verification into verifiable lookup tables and sum-check protocols.

`CHU-6B4` delivers an end-to-end graduate synthesis of zero-knowledge mathematics, high-performance proving architectures, and formal circuit verification across the **Formal Verification & Reproducible Build Foundry** and the **Prometheus Sovereign AI & Fuzzing Cluster**. Students prove soundness and zero-knowledge for polynomial Interactive Oracle Proofs (`PIOPs`), build working Groth16/PLONK, FRI/STARK, and Nova folding provers, benchmark GPU-accelerated multi-scalar multiplication (MSM) and NTT/FRI proving on Prometheus nodes, and master automated SMT/formal auditing of under-constrained circuits (`Picus`, symbolic constraint uniqueness checking, and Fiat-Shamir transcript verification).

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B4` (`>= 85%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Interactive Proofs, Sum-Check & Polynomial IOP Paradigm):** Prove completeness, knowledge soundness (via polynomial-time extractors), and zero-knowledge for $\Sigma$-protocols, the **sum-check protocol**, **GKR**, and the modular **Polynomial IOP (`PIOP`) + Polynomial Commitment Scheme (`PCS`)** paradigm (KZG, IPA/Bulletproofs, and hash-based FRI/Brakedown), including exact Fiat-Shamir soundness pitfalls (`Frozen Heart`).
2. **ILO-2 (Arithmetization & Modern SNARK Constructions):** Translate deterministic computations into Rank-1 Constraint Systems (**`R1CS`**), **PLONKish** custom-gate grids with copy-constraint permutations and **lookup arguments** (`Plookup`, `Lasso`), Algebraic Intermediate Representations (**`AIR`**), and **Customizable Constraint Systems (`CCS`)**; derive the full proving and verification equations of **Groth16** and **PLONK**.
3. **ILO-3 (Transparent Post-Quantum Proofs — FRI & STARKs):** Derive the **Fast Reed-Solomon Interactive Oracle Proof of Proximity (`FRI`)** folding rounds, blowup-factor soundness bounds (Johnson bound vs. proximity-gap conjectures), Merkle-commitment query complexity, and **STARK** composition polynomials, contrasting pairing-based SNARKs against hash-based STARKs under post-quantum threat models (`CHU-6B1`).
4. **ILO-4 (Folding Schemes, IVC & zkVM Architectures):** Formalize Incrementally Verifiable Computation (**`IVC`**), derive the relaxed-R1CS folding verifier of **Nova** and the multi-folding `CCS` sum-check reduction of **HyperNova**, and analyze how modern **zkVMs** (`Jolt` Lasso/sum-check lookups vs. `AIR`/STARK RISC-V provers) enforce CPU fetch-decode-execute integrity, memory consistency (offline permutation checking), and precompile soundness.
5. **ILO-5 (Under-Constrained Circuit Auditing & Formal Uniqueness Verification):** Systematically classify SNARK vulnerability classes (under-constrained signals, missing bit-length/field-wraparound range checks, non-deterministic witness computation, unassigned intermediate wires, verifier-key/SRS mismatch, and weak Fiat-Shamir transcripts) and prove functional determinism/uniqueness of arithmetic circuits using SMT-backed automated verifiers (**`Picus`**), static constraint-graph analyzers, and adversarial witness-synthesis testing.
6. **ILO-6 (GPU-Accelerated Proving Engineering & Verifiable-Compute Governance):** Profile and optimize MSM/NTT/FRI prover bottlenecks on isolated **Prometheus** GPU nodes, package verified circuits and provers under **SLSA v1.2 Build L3 / Source L4**, and evaluate verifiable-compute assurance claims under **EUDI Wallet (`Impl. Reg. (EU) 2026/1731`)**, **EU CRA**, and **EU AI Act** provenance regimes.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2`, `ILO-3` | Air-Gapped Soundness Exam + Chalkboard Oral Defence | Cybersecurity Researcher |
| `ILO-4`, `ILO-5` | Verifiable Compute & Circuit Audit Signature Lab (`Build`, `Prove`, `Break`, `Defend`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-6` | Prometheus Prover Benchmarks + Signature Lab (`Litigate`) | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies SMT solving (`Z3`/`CVC5`), relational uniqueness proofs, symbolic execution, and formal invariant verification directly applied in `CHU-6B4` to prove that arithmetic constraint systems admit no unintended malicious witness assignments (`Picus`-class uniqueness verification).
- **`CHU-6B1` (Advanced Lattice & Code-Based Cryptography, Semester 1):** Supplies finite-field polynomial algebra, Reed-Solomon coding theory, Number Theoretic Transforms (NTTs), and post-quantum hardness models needed to analyze hash-based `FRI`/STARK soundness, compare pairing-based vs. post-quantum proof systems, and assess quantum vulnerability of KZG/Groth16 versus STARKs.

### Math-to-Metal Traceability Chain

`CHU-6B4` connects algebraic geometry and coding-theory proximity theorems directly to SMT constraint solvers and GPU proving silicon:

1. **Schwartz-Zippel & Lagrange Bases $\to$ Circuit Gates (`Groth16` / `PLONK`):** The polynomial identity check $P(X) \equiv 0 \pmod{Z_H(X)}$ over a multiplicative subgroup $H \subset \mathbb{F}_p^\times$ maps directly to witness traces serialized as finite-field arrays and transformed via radix-2 NTTs—meaning a single missing constraint turns a vanishing polynomial identity into an exploitable degree of freedom.
2. **Reed-Solomon Proximity $\to$ Hash-Based Transparency (`FRI` / `STARK`):** Coding-theory minimum distance from `CHU-6B1` translates directly into recursive even-odd polynomial folding $f_{i+1}(x^2) = f_{i,\text{even}}(x^2) + \alpha_i f_{i,\text{odd}}(x^2)$ committed via SHA-3/Poseidon/Blake3 Merkle trees, trading proof size (`40–150 KB`) for zero trusted setup and Shor-algorithm resistance.
3. **Satisfiability vs. Uniqueness $\to$ Formal Circuit Auditing (`Picus` + SMT):** A standard test suite checks *completeness* ($\exists w: C(x, w) = 0$), whereas security against proof forgery requires *deterministic soundness* ($\forall w_1, w_2: C(x, w_1) = 0 \land C(x, w_2) = 0 \implies \text{out}(w_1) = \text{out}(w_2)$). Translating R1CS/PLONKish polynomial constraints into finite-field SMT queries catches under-constrained signals before deployment.
4. **MSM & FRI Arithmetic $\to$ Sovereign GPU Compute (`Prometheus`):** Multi-scalar multiplication (Pippenger's bucket algorithm over `BN254`/`BLS12-381`) and parallel Blake3/Poseidon Merkle hashing inside `STARK`/`Jolt` provers expose raw memory-bandwidth and GPU warp-divergence limits measured directly on isolated Prometheus H200/B200 nodes.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B4` pairs three hours of proof-system theory with two hours of Foundry auditing and Prometheus proving studios each week:

| Week | Module Topic & Proof-System Theory | Foundry Verification & Prometheus Prover Studio | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Interactive Proofs, Completeness, Knowledge Soundness (Extractors), Zero-Knowledge Simulators & Fiat-Shamir Heuristic | Implement interactive and Fiat-Shamir Schnorr/Chaum-Pedersen $\Sigma$-protocols in Rust; demonstrate `Frozen Heart` transcript forgery | Studio Check 1 (Transcript Binding Audit) |
| 2 | **Sum-Check Protocol**, Schwartz-Zippel Lemma, Multilinear Extensions (MLEs) & the GKR Layered-Circuit Protocol | Build a clean-room multilinear sum-check prover/verifier over a 64-bit Goldilocks or 31-bit BabyBear field; verify exact soundness error $d\ell / |\mathbb{F}|$ | Problem Set 1 (Sum-Check & MLE Proofs) |
| 3 | Arithmetization I: **`R1CS`**, Quadratic Arithmetic Programs (`QAPs`), Pairing-Based SNARKs & **Groth16** (Trusted Setup & Malleability) | Compile a didactic Merkle-inclusion circuit to `R1CS` and Groth16; inspect trusted-setup toxic-waste parameters and proof re-randomization | Lab Milestone 1 (`R1CS` + Groth16 Pipeline) |
| 4 | Polynomial Commitment Schemes (`PCS`): **KZG** (Bilinear Pairings & Powers-of-Tau), **IPA/Bulletproofs** & Evaluation Proofs | Implement KZG commitment, single-point opening, and batched multi-point opening over `BLS12-381` in Rust | Studio Check 2 (KZG Batched Opening) |
| 5 | Arithmetization II: **PLONK** (Universal SRS, Permutation Grand-Product Arguments, Custom Gates & Zero-Knowledge Blinding) | Implement a clean-room didactic **PLONK** prover/verifier (selector polynomials + copy-constraint grand product $Z(X)$) | Lab Milestone 2 (Clean-Room PLONK Engine) |
| 6 | Lookup Arguments (`Plookup`, `Halo2` Lookups, `LogUp` & **`Lasso`**) for Non-Native Arithmetic, SHA-256 & Range Checks | Compare R1CS constraint counts versus `Plookup`/`LogUp` table lookups for bitwise XOR and 32-bit range-check gadgets | Problem Set 2 (Grand-Product & Lookup Soundness) |
| 7 | Transparent Post-Quantum Proofs: Reed-Solomon Codes, **FRI** Folding, Proximity Gaps & **STARK** (`AIR`) Arithmetization | Implement a clean-room **FRI** commit/query/verify engine over 31-bit BabyBear and 64-bit Goldilocks fields and test blowup factors $\rho \in \{1/2, 1/4, 1/8\}$ | Lab Milestone 3 (Clean-Room FRI/STARK Core) |
| 8 | Algebraic Hash Functions (`Poseidon2`, `Rescue-Prime`) vs. Bitwise Hashes (`BLAKE3`/`SHA-256`) & Post-Quantum SNARK Trade-Offs | Benchmark arithmetization cost of `Poseidon2` vs. `SHA-256` inside PLONK and STARK provers on Foundry CPU nodes | Mid-Term Air-Gapped Proof Checkpoint (Formative) |
| 9 | Incrementally Verifiable Computation (`IVC`) & Folding Schemes: **Nova** (Relaxed R1CS, Cross-Term Error Vector $E$, Cycle of Curves) | Implement didactic **Nova** single-step folding prover/verifier over Pasta (`Pallas`/`Vesta`) cycle of curves; trace cross-term accumulation | Studio Check 3 (Nova Relaxed-R1CS Folding) |
| 10 | Generalized Folding: **HyperNova** (Customizable Constraint Systems `CCS`, Sum-Check Multi-Folding) & Sangria/ProtoStar | Derive the `CCS` reduction subsuming R1CS, PLONK, and AIR; compare prover work of HyperNova vs. recursive SNARK composition | Problem Set 3 (Folding Soundness & IVC Extraction) |
| 11 | **zkVM Architectures**: RISC-V Execution Traces, Offline Memory Checking (Permutation Arguments), Precompiles & **`Jolt`** (Lookup-Singularity) | Execute and profile synthetic RISC-V guest programs (ECDSA/ML-KEM verification, selective-disclosure credential) inside an open-source zkVM | Prometheus Studio 1 (zkVM Trace & Memory Audit) |
| 12 | Hardware Acceleration of Provers: Pippenger MSM, Multi-Threaded/GPU NTT, FRI Merkle Parallelism & Memory-Bandwidth Bottlenecks | Benchmark CPU vs. **Prometheus** GPU-accelerated MSM and FRI STARK proving latency, VRAM footprint, and proof-generation cost | Prometheus Studio 2 (GPU Prover Profiling) |
| 13 | **SNARK Vulnerability Taxonomy (`Chaliasos et al.`):** Under-Constrained Circuits, Field Wraparound, Unassigned Signals & Spec-Code Gaps | Audit real-world sanitized historical circuit bug patterns (Circom `IsZero`/range/division bugs, Tornado/semaphore-analog patterns, on-chain verifier flaws) | Research Critique 1 (SoK SNARK Bug Taxonomy) |
| 14 | Automated Formal Circuit Auditing: Uniqueness Verification, Finite-Field SMT Solving (**`Picus`**), Static Constraint Graphs & Fuzzing | Run `Picus`-style finite-field SMT uniqueness checks and static witness-taint analysis over student and benchmark circuits in Foundry | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **Verifiable Compute & Under-Constrained Circuit Crucible (`Break` & `Defend`):** 72-Hour Proof-Forgery & Auditing Marathon | Forge valid proofs for false statements across 4 faulted synthetic circuits (missing range check, weak Fiat-Shamir, broken zkVM memory check, under-constrained lookup); patch & prove uniqueness | Crucible Forgery & Formal-Patch Dossier |
| 16 | Verifiable Compute in Practice: EUDI Wallet Selective Disclosure, zkML Inference Provenance, CRA/AI Act Auditability & Mock Vivas | Deliver verifiable-compute assurance brief (EUDI Wallet VCDM 2.0 + CRA/AI Act limits of ZK); execute timed chalkboard mock vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Soundness & Proof-System Exam and 25-minute individual Chalkboard Soundness & Circuit-Bug Oral Defence.)*

---

## Five-Phase Signature Lab

The capstone studio of `CHU-6B4` is the **Verifiable Compute & Under-Constrained Circuit Audit Lab**, spanning the **Foundry** (formal SMT circuit verifiers and clean-room Rust provers) and **Prometheus** (sovereign GPU proving benchmarks).

### Build

Students engineer a dual-paradigm verifiable-compute stack and an automated circuit-auditing harness:

1. **Clean-Room Modular Proof Engines (`Foundry`):** Implement in Rust both (a) a didactic **PLONK** prover/verifier (KZG commitments over `BLS12-381`, permutation grand-product argument, and `Plookup` 8-bit range-check table) and (b) a transparent **FRI** low-degree commitment and verification engine over a 64-bit prime field, paired with a **Nova**-style relaxed-R1CS folding step demonstrating IVC accumulation.
2. **Verifiable Credential / Guest Program Workload (`Prometheus`):** Compile a realistic selective-disclosure credential verification and signed-telemetry aggregation program into both a custom arithmetic circuit (Circom/Halo2/Noir) and a **RISC-V zkVM** guest binary, profiling CPU-versus-GPU proving latency, peak memory, and proof size on isolated Prometheus nodes.
3. **Finite-Field Circuit Uniqueness Auditor (`Foundry`):** Implement a static constraint-graph analyzer coupled with a finite-field SMT backend (inspired by **`Picus`**) that ingests R1CS/PLONKish circuit representations, separates witness-generation hints (`<--`) from algebraic constraints (`===`), and tests whether two distinct outputs can satisfy the exact same public inputs.

### Prove

Students submit formal mathematical and machine-checked proofs (handwritten/LaTeX under Tier 0 honor rules; circuit uniqueness proofs discharged automatically via SMT / Lean 4 with zero proof placeholders):

1. **PLONK Permutation & Vanishing Identity Soundness:** Prove that the grand-product polynomial $Z(X)$ evaluated over multiplicative subgroup $H = \{1, \omega, \dots, \omega^{n-1}\}$ enforces the exact wire copy-constraint permutation $\sigma$ with soundness error bounded by $O(n / |\mathbb{F}|)$ via the Schwartz-Zippel lemma.
2. **FRI Folding & Soundness Bound:** Derive the folding map $f^{(i+1)}(y)$ from two evaluations $f^{(i)}(\pm \sqrt{y})$ and prove that any word at relative Hamming distance $\delta$ from the Reed-Solomon code $\mathrm{RS}[\mathbb{F}, D, \rho]$ survives $t$ independent query rounds with probability bounded by $(1 - \min(\delta, 1 - \sqrt{\rho}))^t$ under the Johnson bound.
3. **Relaxed-R1CS Folding Completeness & Knowledge Extraction (`Nova`):** Prove that folding two relaxed-R1CS instances $(u_1, x_1, E_1, W_1)$ and $(u_2, x_2, E_2, W_2)$ with full assignment vectors $Z_i = (W_i, x_i, u_i)$ via cross-term $T = A Z_1 \circ B Z_2 + A Z_2 \circ B Z_1 - u_1 \cdot C Z_2 - u_2 \cdot C Z_1$ yields a valid folded instance $(u', x', E', W')$ satisfying $(A Z') \circ (B Z') = u' (C Z') + E'$ with zero prover blowup, and construct the **three-transcript rewinding knowledge extractor** (required because the folded error $E' = E_1 + r T + r^2 E_2$ is degree 2 in the verifier challenge $r$).
4. **Formal Circuit Uniqueness Certificate:** Discharge an automated SMT uniqueness proof confirming that every output wire of the student's selective-disclosure and arithmetic-comparison gadgets is uniquely determined by the public inputs and enforced algebraic constraints across the entire prime field $\mathbb{F}_p$.

### Break

During the **72-hour Verifiable Compute Crucible** (Week 15), faculty release four isolated, seeded synthetic Foundry verification challenges mirroring real-world high-severity SNARK vulnerabilities:

1. **Defect 1 — Under-Constrained Field-Wraparound Range Check:** A synthetic private-balance / threshold-comparison circuit compares two field elements `a < b` using bit decomposition but omits the canonical `a < p` / `n`-bit range constraint on one witness limb (mirroring real-world wraparound bugs documented in Chaliasos et al.). Students synthesize a malicious witness exploiting modular wraparound mod $p$ and generate a **cryptographically valid proof** attesting to an impossible balance transfer.
2. **Defect 2 — Weak Fiat-Shamir (`Frozen Heart`) Transcript Omission:** A synthetic PLONK / $\Sigma$-protocol verifier hashes prover round commitments into the Fiat-Shamir sponge but forgets to absorb the public inputs (or an earlier wire commitment) before squeezing challenge $\beta, \gamma, \alpha$. Students construct an adaptive last-message forgery passing the production verifier check without knowing any valid witness.
3. **Defect 3 — Under-Constrained Witness Assignment (`<--` vs. `===`) in Quotient/Inverse Gadget:** A synthetic circuit computes an intermediate modular inverse or division quotient in the witness generator without asserting the non-zero divisor guard (`b * inv === 1` vs. unconstrained `0 * inv === 0` edge case). Students run their SMT uniqueness auditor to automatically discover the counterexample witness pair $(w_1, w_2)$ yielding two contradictory outputs for identical public inputs and produce a forged proof.
4. **Defect 4 — Broken zkVM Offline Memory-Checking Multiset Argument:** A synthetic didactic RISC-V zkVM toy prover implements a read/write memory log using a naive running sum instead of a randomized multiset-hash permutation argument (omitting timestamp monotonicity or challenge randomization). Students craft a synthetic malicious execution trace that tampers with a memory load value while preserving the naive sum check, forging a valid execution proof for a corrupted program output.

### Defend

Teams patch all four failure classes and pass the automated Foundry adversarial verifier and Prometheus benchmark gate:

- **Deterministic Constraint Hardening:** Add tight canonical bit-decomposition / `Plookup` range constraints, enforce explicit non-zero divisor guards, and verify 100% uniqueness pass across every gadget using the **`Picus`-class SMT uniqueness checker** inside CI (failing builds on any unconstrained witness signal).
- **Domain-Separated Transcript Construction:** Replace ad-hoc hashing with a structured Merlin/Sponge transcript absorbing the circuit verifying key hash, protocol version tag, every public input, and every prover commitment in strict chronological order before squeezing any verifier challenge.
- **Sound zkVM Memory Consistency:** Upgrade the didactic zkVM memory argument to a full randomized grand-product permutation check over `(address, value, timestamp)` tuples coupled with strict timestamp-increment range checks verified by lookup tables.
- **Reproducible Provenance & Release Hygiene:** Publish the audited circuits, prover binaries, SMT certificates, and verifier contracts inside a hermetic Foundry Nix build (hermeticity provided by Nix, not required by SLSA Build L3) attested under **SLSA v1.2 Build L3** isolated build provenance and **SLSA v1.2 Source L4 (Two-party review)**.

### Litigate

Zero-knowledge proofs sit at the heart of European digital identity and verifiable AI claims—and carry steep liability if a soundness flaw permits silent credential forgery. Each student produces a **Verifiable-Compute Regulatory & Assurance Brief**:

- **EUDI Wallet & Shadow Transcript Selective-Disclosure Audit:** Evaluate how selective-disclosure ZKPs integrate with **W3C VCDM 2.0** (`BitstringStatusListEntry` revocation) and **EUDI Wallet (`Impl. Reg. (EU) 2026/1731`)**, explicitly separating cryptographic unlinkability from verifier-side metadata correlation and revocability risks.
- **EU CRA Art. 14 Silent-Soundness-Flaw Disclosure:** Draft an Art. 14 (`24h/72h/14d` ENISA SRP / NL MijnNCSC) notification and emergency verifier-upgrade memo for an under-constrained circuit vulnerability that allows silent forgery without crashing nodes—contrasting traditional software crashes against invisible mathematical soundness breaks ahead of **December 11, 2027** CE conformity.
- **Honest Limits of Verifiable AI (`zkML` vs. EU AI Act):** Write a concise technical rebuttal for an executive board explaining what `zkML` actually proves (that output $y$ came from committed weights $W$ and input $x$) versus what it **cannot** prove (training-data legality, fairness, absence of backdoors, or EU AI Act Annex III safety compliance active **December 2, 2027**).

---

## Assessment & Rubric

Grading pairs air-gapped soundness theory (`Tier 0`) with clean-room prover engineering and formal circuit auditing (`Tier 0/1`). Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Soundness & Proof-System Exam** | `35%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (sum-check, PLONK/Groth16, FRI soundness, Nova folding, under-constrained bug proofs) | `>= 60%` |
| **Verifiable Compute & Under-Constrained Circuit Audit Lab** | `35%` | Clean-room PLONK/FRI/Nova engines + SMT uniqueness auditor + Prometheus GPU profiling + 72h Crucible forgeries + SLSA v1.2 hardened release + Litigate brief | `>= 65%` |
| **Chalkboard Soundness & Circuit-Bug Oral Defence** | `20%` | 25-minute individual Tier 0 blackboard interrogation deriving soundness bounds and finding an injected constraint bug in an unseen 15-line circuit (2 examiners on borderlines; within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly Prover Benchmarks & Constraint-Audit Studios** | `10%` | Weekly Foundry constraint audits and Prometheus GPU throughput reports | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Soundness & Cryptographic Theory** | Exact Schwartz-Zippel, FRI Johnson-bound, and Nova extractor proofs with crystal-clear distinction between completeness, soundness, and zero-knowledge | Sound proof mechanics with minor parameter-bound or blinding omissions | Understands high-level SNARK/STARK trade-offs but struggles with polynomial identities or extractor rewinding | Conflates soundness with zero-knowledge or misunderstands Fiat-Shamir transcript dependencies |
| **Prover & Formal Auditor Engineering** | Clean-room PLONK, FRI, and Nova engines pass strict test vectors; SMT uniqueness auditor automatically detects all synthetic under-constrained gadgets; Prometheus GPU profiles reproducible | Core engines and SMT checker functional with minor edge-case performance or range-check gaps | Builds functional honest-prover circuits but lacks rigorous uniqueness checking or GPU benchmark rigor | Prover rejects valid witnesses, accepts forged proofs, or skips SMT auditing |
| **Crucible Proof Forgery (`Break`)** | Synthesizes valid forged proofs across all 4 faulted Foundry challenges within 72h with airtight mathematical write-ups | Forges 3–4 targets cleanly with sound root-cause explanation | Forges 2 targets; struggles with Fiat-Shamir adaptive challenge control or zkVM memory traces | Forges `< 2` targets or cannot diagnose why an under-constrained circuit passes honest unit tests |
| **Chalkboard Oral Defence** | Spots hidden under-constrained bug in an unseen circuit in `< 3 min`, derives FRI/Nova equations live, and traces own Rust prover smoothly | Accurately explains submitted prover/auditor code and core theorems with minor prompting | Hesitates on `CCS` vs. `R1CS`, misses field-wraparound hazard, or confuses KZG vs. FRI trust assumptions | Cannot explain own submitted prover or circuit constraints (integrity escalation) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Chalkboard Oral Defence**, faculty examine each student using 10 structured prompts (and an unseen short circuit snippet):

1. **Completeness, Knowledge Soundness & Zero-Knowledge Separation:** *Define knowledge soundness (via an explicit polynomial-time extractor $\mathcal{E}$) and zero-knowledge (via a simulator $\mathcal{S}$). Give a concrete example of a broken protocol that is complete and zero-knowledge yet NOT sound, and one that is complete and sound yet NOT zero-knowledge.*
   - *Expected Mastery:* Formal definitions; example 1: verifier always accepts (trivially complete & ZK, totally unsound); example 2: prover sends witness $w$ in the clear (complete & sound, zero privacy); explains why an under-constrained circuit specifically destroys *soundness* while preserving *completeness*.
2. **The Sum-Check Soundness Proof:** *For an $\ell$-variate polynomial $g(X_1, \dots, X_\ell)$ of individual degree at most $d$ over field $\mathbb{F}$, write one round of the sum-check protocol and prove by induction on $\ell$ that a cheating prover claiming a false sum $H \neq \sum_{b \in \{0,1\}^\ell} g(b)$ convinces the verifier with probability at most $d\ell / |\mathbb{F}|$.*
   - *Expected Mastery:* Exact univariate message $g_i(X_i)$, check $g_i(0) + g_i(1) = c_{i-1}$, random challenge $r_i \in \mathbb{F}$, and Schwartz-Zippel degree-$d$ root bound summed over $\ell$ rounds via union bound.
3. **Groth16 vs. PLONK vs. STARK Architectural Trade-Offs:** *Construct a comparison table on the board contrasting Groth16, PLONK (KZG), and FRI-STARKs across trusted setup (circuit-specific vs. universal vs. transparent), proof size, verifier time, and post-quantum resistance. Why does Groth16 break under Shor's algorithm while a hash-based STARK remains post-quantum plausible?*
   - *Expected Mastery:* Exact entries; explains that Groth16/KZG rely on pairing-friendly elliptic-curve discrete log/q-SDH broken in polynomial time by Shor's algorithm, whereas FRI-STARKs rely solely on collision-resistant hashing (Grover quadratic speedup only, mitigated by 256-bit digests).
4. **PLONK Copy-Constraint Grand Product:** *Write the PLONK grand-product recurrence $Z(\omega X) / Z(X)$ enforcing wire permutation $\sigma$ across columns $(a, b, c)$ using verifier challenges $(\beta, \gamma)$. Why must two independent challenges $\beta$ and $\gamma$ be used rather than just $\gamma$, and what breaks if the prover learns $(\beta, \gamma)$ before committing to wire polynomials?*
   - *Expected Mastery:* Exact rational-function product encoding `(wire_id, value)` pairs via $f_i + \beta \cdot \text{id}_i + \gamma$; $\beta$ binds column/row index tags to prevent cross-column swapping, while $\gamma$ blinds multiset equality; knowing challenges early lets a cheating prover craft colliding polynomial values passing the product check.
5. **FRI Folding & Blowup Factor Trade-Off:** *Given a polynomial $f(x)$ evaluated on multiplicative coset $D$ of size $|D| = d / \rho$, write the FRI folding step reducing degree by half using verifier challenge $\alpha$. How does decreasing rate $\rho$ (increasing blowup factor $1/\rho$) trade prover FFT/hashing work against verifier query count for 128-bit conjectured soundness?*
   - *Expected Mastery:* Exact decomposition $f(x) = f_E(x^2) + x f_O(x^2)$ and folded evaluation $\frac{f(x)+f(-x)}{2} + \alpha \frac{f(x)-f(-x)}{2x}$; higher blowup ($1/\rho = 8$ or $16$) increases prover LDE/Merkle work linearly while cutting required Merkle query paths roughly proportionally to $1/\log_2(1/\rho)$.
6. **Nova Relaxed-R1CS Folding vs. Naive SNARK Recursion:** *Why is recursive SNARK-in-SNARK verification (`IVC`) expensive when verifying pairing checks inside an arithmetic circuit? Write the **relaxed R1CS** equation $(AZ) \circ (BZ) = u(CZ) + E$ and prove how **Nova** folds two instances with recursion overhead dominated by only **two** group scalar multiplications inside the verification circuit.*
   - *Expected Mastery:* Explains non-native field arithmetic blowup for pairing/Merkle checks inside circuits; derives exact error cross-term $T$ and shows folding requires only homomorphic commitment addition ($E' = E_1 + r T + r^2 E_2$, $W' = W_1 + r W_2$) over a cycle of curves (`Pallas`/`Vesta`).
7. **Lookup Singularity (`Jolt` / `Lasso`) in Modern zkVMs:** *How does **Jolt** (Arun, Setty, and Thaler, EUROCRYPT 2024) eliminate hand-crafted arithmetic circuits for every RISC-V instruction? Explain how decomposing a giant $2^{64}$-entry instruction table into small subtables via **Lasso** + sum-check achieves fast proving.*
   - *Expected Mastery:* Explains decomposable instruction semantics (splitting 64-bit operands into 8/16-bit chunks indexed into tiny $2^{16}$ subtables) proved via sparse multilinear sum-check (`Lasso`) so prover work scales only with executed VM steps rather than full table size.
8. **Under-Constrained Circuits & Field Wraparound:** *Examine this 6-line arithmetic snippet asserting `out <-- (a < b) ? 1 : 0` with `out * (1 - out) === 0` and `(b - a) === diff` (where `diff` is decomposed into 64 bits when `a, b` are un-range-checked elements of a 254-bit prime field $\mathbb{F}_p$). Construct an explicit malicious witness `(a, b, out)` proving `out = 1` when `a > b`.*
   - *Expected Mastery:* Picks $a = p - 1$, $b = 1$, so $b - a \equiv 2 \pmod p$ fits comfortably in 64 bits even though $a > b$ as integers; explains exact remediation via strict 64-bit range checks on both inputs $a$ and $b$ before subtraction.
9. **Frozen Heart (Weak Fiat-Shamir) Exploitation:** *In a non-interactive zero-knowledge proof generated via Fiat-Shamir, suppose the prover omits the public statement $x$ (or commitment $A$) from the hash computing challenge $e = H(\dots)$. Trace step-by-step how a malicious prover with zero knowledge of the witness $w$ constructs a valid accepting transcript for any false statement $x^*$.*
   - *Expected Mastery:* Demonstrates reverse simulation: pick response $z$ and challenge $e$ first (or adjust $x^*$ after fixing $e$), compute commitment $A$ satisfying verification equation, and verify that omitting $A$ or $x$ from the hash lets the prover match the verification check trivially.
10. **Live Uniqueness Audit on Student Circuit:** *Examiner inspects one gadget in the student's submitted selective-disclosure or Merkle circuit: "If I delete this single equality constraint `is_zero * in === 0`, write down the exact SMT query your `Picus`-style auditor emits, and give a concrete counterexample witness violating functional determinism."*
    - *Expected Mastery:* Formulates the exact relational SMT formula $C(x, w_1) \land C(x, w_2) \land \text{out}_1 \neq \text{out}_2$ and exhibits the counterexample immediately, demonstrating genuine authorship and mastery of formal circuit verification.

---

## AI Policy

`CHU-6B4` enforces CyberHeaven University's **Tier 0/1 Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Mandatory for the Soundness & Proof-System Exam (held in RF-shielded Tier 0 halls), the Mid-Term Checkpoint, the 25-minute Chalkboard Oral Defence, and the manual mathematical soundness derivations in the `Prove` phase. Given **VeriContest** v2 (John Berberian, Zichen Xie et al., `arXiv:2605.08553`, `1,006` problems) evidence that the strongest evaluated model drops from `97.51%` on `CodeGen` to `57.16%` on `SpecGen`, `13.82%` on `ProofGen`, and `6.76%` end-to-end, relying on unverified AI-generated ZK circuits is an acute soundness hazard—AI assistants routinely emit plausible witness-generation code while silently omitting critical algebraic range constraints.
- **Tier 1 (Audited Force-Multiplier):** Permitted during the `Build`, `Break`, and `Defend` Foundry and Prometheus lab phases for generating GPU benchmark harnesses, parsing R1CS/Halo2 IR into SMT-LIB2 queries, and plotting MSM/FRI scaling curves. Every Tier 1 artifact requires cryptographically signed Git provenance, complete prompt/tool audit logs, and mandatory passage through the deterministic SMT uniqueness verifier before human review.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring is used (**EU AI Act Art. 5**). Any optional formative SMT-debugging helper complies with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** **Art. 50** upfront AI disclosure (active August 2, 2026), human-only grading, and **Annex III** conformity timelines (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B4` teaches zero-knowledge proof forgery and circuit auditing strictly to prevent soundness failures in high-assurance identity, privacy, and verifiable-compute systems:

- **Isolated Synthetic Foundry & Prometheus Scope Only:** Every `Break` forgery challenge executes exclusively against synthetic, intentionally under-constrained circuits and toy zkVMs hosted inside air-gapped Foundry containers. No live blockchain protocols, production rollup verifiers, or third-party identity infrastructures are ever targeted.
- **Responsible Soundness Disclosure:** Soundness bugs in production ZKP verifiers carry immediate financial and identity-forgery risk. Any vulnerability discovered by CHU researchers in upstream open-source circuits, zkVMs, or proving libraries follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** and the **CHU Adversarial Covenant**.
- **Dual-Use Export Governance:** Cryptographic proof systems and verification tools operate strictly under CHU's **EU Dual-Use Regulation (EU) 2021/821** Internal Compliance Programme (Annex I replaced November 20, 2026), adhering to public-domain and fundamental scientific research boundaries with mandatory export review for any non-public external technology transfer.

---

## Readings & Resources

### Primary Textbooks & Auditing References
1. **Justin Thaler**, *Proofs, Arguments, and Zero-Knowledge*, Foundations and Trends in Privacy and Security, Vol. 4, Nos. 2–4 (2022), pp. 117–660 — Freely available authoritative textbook at [https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.html](https://people.cs.georgetown.edu/jthaler/ProofsArgsAndZK.html).
2. **Dan Boneh and Victor Shoup**, *A Graduate Course in Applied Cryptography* (Open Textbook, v0.6) — Chapters 19–20 (Zero-Knowledge Proofs and $\Sigma$-protocols) at [https://toc.cryptobook.us/](https://toc.cryptobook.us/).
3. **HADESS Security Research**, *Smart Contract Security Audit* [Technical Security Auditing Guide], HADESS (c. 2022) — Used in `CHU-6B4` alongside peer-reviewed SNARK auditing papers to contrast classical EVM state-invariant bugs (bad randomness/VRF motivation, balance-invariant breaks, symbolic vs. property fuzzing pipelines) against off-chain verifiable-compute circuit invariants.

### Seminal Peer-Reviewed Research Papers
4. **Jens Groth**, *On the Size of Pairing-Based Non-interactive Arguments* (`Groth16`), Advances in Cryptology – EUROCRYPT 2016, LNCS 9666, pp. 305–326.
5. **Ariel Gabizon, Zachary J. Williamson, and Oana Ciobotaru**, *PLONK: Permutations over Lagrange-bases for Oecumenical Noninteractive arguments of Knowledge*, IACR Cryptology ePrint Archive, Paper 2019/953 (2019) — [https://eprint.iacr.org/2019/953](https://eprint.iacr.org/2019/953).
6. **Eli Ben-Sasson, Iddo Bentov, Yinon Horesh, and Michael Riabzev**, *Fast Reed-Solomon Interactive Oracle Proofs of Proximity* (`FRI`), Proceedings of the 45th International Colloquium on Automata, Languages, and Programming (ICALP 2018), LIPIcs Vol. 107, pp. 14:1–14:17.
7. **Eli Ben-Sasson, Iddo Bentov, Yinon Horesh, and Michael Riabzev**, *Scalable Zero Knowledge with No Trusted Setup* (`STARKs`), Advances in Cryptology – CRYPTO 2019, LNCS 11694, pp. 701–732.
8. **Aniket Kate, Gregory M. Zaverucha, and Ian Goldberg**, *Constant-Size Commitments to Polynomials and Their Applications* (`KZG`), Advances in Cryptology – ASIACRYPT 2010, LNCS 6477, pp. 177–194.
9. **Abhiram Kothapalli, Srinath Setty, and Ioanna Tzialla**, *Nova: Recursive Zero-Knowledge Arguments from Folding Schemes*, Advances in Cryptology – CRYPTO 2022, LNCS 13510, pp. 359–388.
10. **Abhiram Kothapalli and Srinath T. V. Setty**, *HyperNova: Recursive Arguments for Customizable Constraint Systems*, IACR Cryptology ePrint Archive, Paper 2023/573 (2023) — [https://eprint.iacr.org/2023/573](https://eprint.iacr.org/2023/573).
11. **Arasu Arun, Srinath T. V. Setty, and Justin Thaler**, *Jolt: SNARKs for Virtual Machines via Lookups*, Advances in Cryptology – EUROCRYPT 2024, Part VI, LNCS 14656, pp. 3–33.
12. **Shankara Pailoor, Yanju Chen, Franklyn Wang, Clara Rodríguez-Núñez, Jacob Van Geffen, Jason Morton, Michael Chu, Brian Gu, Yu Feng, and Işıl Dillig**, *Automated Detection of Under-Constrained Circuits in Zero-Knowledge Proofs* (`Picus`), Proceedings of the ACM on Programming Languages (PLDI 2023), Vol. 7, Article 168, pp. 1510–1532.
13. **Stefanos Chaliasos, Jens Ernstberger, David Theodore, David Wong, Mohammad Jahanara, and Benjamin Livshits**, *SoK: What Don't We Know? Understanding Security Vulnerabilities in SNARKs*, Proceedings of the 33rd USENIX Security Symposium (USENIX Security 2024), pp. 3855–3872.
14. **Jim Miller (Trail of Bits)**, *Part 1: Coordinated disclosure of vulnerabilities affecting Girault, Bulletproofs, and PlonK* (`Frozen Heart` Fiat-Shamir vulnerability analysis, April 13, 2022) — [https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/](https://blog.trailofbits.com/2022/04/13/part-1-coordinated-disclosure-of-vulnerabilities-affecting-girault-bulletproofs-and-plonk/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6B4` (`volatile_pct: 15`, strictly `<= 18%`, verified `2026-12-29`) tracks rapidly evolving zkVM architectures, folding optimizations, and formal verification tooling refreshed annually via Git-versioned Curriculum-CI without altering the NVAO-locked stable ILOs:

- **zkVM & Folding Frontier (`2026-12-29`):** Tracks production lookup-based and STARK-based RISC-V zkVMs (`Jolt`, `SP1`, `RISC Zero`), lattice-based post-quantum folding schemes (`LatticeFold`), binary-field/tower-field PCS constructions (`Binius`), and GPU proving throughput on Prometheus H200/B200 hardware.
- **Formal Circuit Verification Tooling:** Tracks advances in automated under-constrained circuit detectors (`Picus`, `Ecne`, `ZKAP`, Lean 4 / Rocq 9.3.0 verified `AIR` extractors) and newly published CVE/audit taxonomies extending Chaliasos et al. (USENIX Security 2024).
- **European Digital Credentials & Verifiable AI Alignment:** Tracks selective-disclosure ZKP profiles for **W3C VCDM 2.0** (Recommendation, May 15, 2025) and **EUDI Wallet (`Impl. Reg. (EU) 2026/1731`)**, alongside realistic boundary assessments of `zkML` relative to **EU AI Act Omnibus (`Reg. (EU) 2026/1744`)** Annex III compliance (**December 2, 2027**).

---

## Diagrams

### Modular Proof-System Stack: Arithmetization + Polynomial IOP + Commitment Scheme

```mermaid
flowchart TB
    PROG["Computation / Guest Program<br/>(Selective Disclosure, zkVM RISC-V, Signature Check)"] --> ARITH

    subgraph ARITH["Arithmetization Layer"]
        R1CS["R1CS / Relaxed R1CS<br/>(Groth16, Nova)"]
        PLK["PLONKish + Lookups<br/>(PLONK, Halo2, Lasso/Jolt)"]
        AIR["AIR / CCS<br/>(STARKs, HyperNova)"]
    end

    subgraph PIOP["Polynomial IOP & Recursion Layer"]
        GP["Permutation & Lookup<br/>Grand Products"]
        SC["Multilinear Sum-Check<br/>& CCS Multi-Folding"]
    end

    subgraph PCS["Polynomial Commitment Scheme (PCS)"]
        KZG["KZG Pairings (BN254/BLS12-381)<br/>Tiny Proofs · Trusted Setup · Shor-Vulnerable"]
        FRI["FRI Reed-Solomon + Hash Merkle<br/>Transparent · Post-Quantum Plausible"]
    end

    subgraph AUD["Formal Soundness Verification Gate (Foundry)"]
        SMT["Picus / Finite-Field SMT Uniqueness<br/>+ Fiat-Shamir Transcript Check"]
    end

    R1CS & PLK & AIR --> GP & SC
    GP & SC --> KZG & FRI
    ARITH --> SMT
    KZG & FRI --> PROOF["Verified Succinct Proof<br/>(SLSA v1.2 Build L3 / Src L4)"]
```

### Under-Constrained Circuit Failure: Honest Completeness vs. Malicious Soundness Break

```mermaid
flowchart LR
    PUB["Public Input x"] --> WGEN["Witness Generator (<--)<br/>Computes Honest Witness w_honest"]
    WGEN --> CON["Algebraic Constraints (===)<br/>Missing Range / Divisor Guard!"]
    CON -->|"Passes 100% Unit Tests"| HON["Honest Proof Valid<br/>(Completeness Holds)"]

    PUB --> ADV["Malicious Prover / SMT Auditor<br/>Bypasses Witness Generator Entirely"]
    ADV -->|"Crafts Wraparound Witness w_evil<br/>Satisfying Same Weak (===)"| CON
    CON -->|"Verifier Accepts False Output!"| FORGE["Silent Proof Forgery<br/>(Soundness Shattered —<br/>Caught by Picus SMT Uniqueness)"]
```

### `CHU-6B4` Five-Phase Verifiable Compute Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry + Prometheus)<br/>Clean-Room PLONK, FRI, Nova,<br/>zkVM Guest & Picus-Style<br/>SMT Uniqueness Auditor"] --> P["2. PROVE<br/>PLONK Permutation, FRI Bound,<br/>Nova Folding Extractor &<br/>SMT Uniqueness Certificates"]
    P --> BR["3. BREAK (72h Crucible)<br/>4 Soundness Forgeries:<br/>Field Wraparound · Frozen Heart<br/>Unconstrained Div · zkVM Memory"]
    BR --> D["4. DEFEND<br/>Range Lookups · Merlin Transcripts<br/>Permutation Memory Check<br/>SLSA v1.2 Build L3 / Src L4"]
    D --> L["5. LITIGATE & VIVA<br/>EUDI VCDM 2.0 & CRA Art. 14<br/>Silent-Forgery Brief + zkML Limits<br/>25-Min Chalkboard Viva"]
```
