---
code: "CHU-6B3"
title: "Threshold & MPC Protocols"
program: "msc"
semester: 2
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "3-2-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
prerequisites:
  - "CHU-502"
  - "CHU-6B1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Simulation-Proof & Protocol Exam": 35
  "Threshold Signing & Malicious-MPC Signature Lab": 35
  "Chalkboard UC & Adversarial Protocol Oral Defence": 20
  "Weekly Proof Critiques & Foundry Protocol Studios": 10
volatile_pct: 14
image: "../../../assets/images/courses/chu-6b3.webp"
last_verified: "2026-12-29"
---

# `CHU-6B3`: Threshold & MPC Protocols

![CHU-6B3 Threshold and Multi-Party Computation Protocols](../../../assets/images/courses/chu-6b3.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 2 (Year 1) | `MSC-B` | `5` | `2.5` | `3-2-0` | **Tier 0/1** (Bimodal) | Foundry | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

Single-point cryptographic secrets are an architectural anachronism in high-value distributed systems. Whether protecting a sovereign European root Certificate Authority (CA), a cross-border central bank settlement custody vault, a federated software supply-chain signing service (`SLSA v1.2` / Sigstore roots), or a privacy-preserving threat-intelligence analytics consortium, concentrating an entire private signing key or raw customer dataset inside a single Hardware Security Module (HSM) or server converts one insider breach, firmware zero-day, or physical seizure into total institutional collapse. As Bruce Schneier highlighted decades ago in his canonical protocol hierarchy—and as modern institutional cryptocurrency custody systems built atop Bitcoin's `secp256k1` UTXO and public-key-hash architecture empirically demonstrated at multi-billion-euro scale—eliminating single points of key compromise requires moving from monolithic key storage to mathematically distributed trust.

Yet designing secure distributed cryptographic protocols is dramatically harder than writing single-party primitives. Naive secret sharing breaks under active cheating during key generation or reconstruction; naive distributed Schnorr signing falls instantaneously to concurrent-session **ROS** (*Random inhomogeneities in a Overdetermined Solvable system of linear equations*) attacks if signing commitments are not strictly bound to the signing set and message; naive threshold ECDSA exposes multiplicative share correlations or allows silent denial-of-service without identifiable aborts; and naive threshold lattice signing (`ML-DSA`) leaks secret shares across Fiat-Shamir rejection-sampling aborts unless trapdoor commitments and masked rejection checks are engineered with extreme precision.

Between 2026 and 2031, threshold cryptography and Secure Multi-Party Computation (MPC) are transitioning from specialist research curiosities into standardized critical infrastructure. The IETF standardized **FROST** (*The Flexible Round-Optimized Schnorr Threshold Protocol for Two-Round Schnorr Signatures*) as **RFC 9591** in June 2024 (Connolly, Komlo, Goldberg, and Wood), NIST's Multi-Party Threshold Cryptography (`MPTC`) standardization project (`NIST IR 8214A/B/C`) is codifying threshold schemes for both classical and post-quantum primitives, proactive UC-secure threshold ECDSA with identifiable aborts (Canetti et al., CCS 2020) underpins institutional custody networks, maliciously secure dishonest-majority MPC protocols (**SPDZ** and **MASCOT**) power privacy-preserving financial and genomic computation, and high-throughput single-server lattice **Private Information Retrieval (`SimplePIR`)** and **Oblivious RAM (`Path ORAM`)** enable practical access-pattern hiding over massive encrypted datasets.

`CHU-6B3` delivers a rigorous graduate treatment of threshold cryptography, maliciously secure MPC, and private data-access protocols inside the **Formal Verification & Reproducible Build Foundry**. Building directly on formal specification science (`CHU-502`) and post-quantum lattice algebra (`CHU-6B1`), students master simulation-based security proofs (standalone and Universal Composability `UC`), implement and audit **Shamir/Feldman VSS**, **Pedersen & Gennaro-Jarecki-Krawczyk-Rabin (GJKR) DKG**, **RFC 9591 FROST**, **UC proactive threshold ECDSA**, **two-round threshold lattice signatures (`ML-DSA`-class)**, **SPDZ/MASCOT authenticated Beaver triples**, and **Path ORAM / SimplePIR**—culminating in an adversarial multi-node Crucible where students break concurrent ROS, rogue-key, missing-MAC, and abort-leakage flaws before engineering provably accountable protocols.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B3` (`>= 86%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Secret Sharing, Verifiable Secret Sharing & Distributed Key Generation):** Construct and prove information-theoretic privacy and threshold reconstruction for **Shamir secret sharing**, extend it with algebraic verifiability (**Feldman VSS** and information-theoretically hiding **Pedersen VSS**), and formally prove why naive Pedersen Distributed Key Generation (DKG) allows rushing adversaries to bias the public key—remediating the bias via **GJKR** commit-then-reveal and zero-knowledge proofs of knowledge.
2. **ILO-2 (Threshold Schnorr, EdDSA & ECDSA Signing):** Derive the full protocol transcripts, Lagrange interpolation bindings, and unforgeability reductions of **RFC 9591 (`FROST`)** two-round Schnorr/EdDSA signing (defeating concurrent ROS and rogue-key attacks) alongside **Canetti-Gennaro-Goldfeder-Makriyannis-Peled (`CGGMP20`)** proactive, non-interactive-preprocessing threshold ECDSA with **identifiable aborts** and multiplicative-to-additive (`MtA`) share conversion.
3. **ILO-3 (Post-Quantum Threshold Lattice Signatures):** Analyze the structural obstacles to distributing **FIPS 204 (`ML-DSA`)**—specifically polynomial-ring secret sharing, noise-flooding versus exact Gaussian/uniform share bounds, trapdoor commitments against rushing adversaries, and rejection-sampling abort leakage—and evaluate modern two-round threshold lattice signature constructions (Damgård, Orlandi, Takahashi, and Tibouchi).
4. **ILO-4 (Maliciously Secure Multi-Party Computation — SPDZ & MASCOT):** Prove active security in the dishonest-majority setting (`t < n`) using information-theoretic global MAC tags ($\alpha \cdot x \bmod p$), Beaver multiplication triples, authenticated opening protocols (`MACCheck`), and **Oblivious Transfer (`OT`) extension** preprocessing (`MASCOT` consistency checks and privacy amplification), distinguishing semi-honest, covert, and malicious UC security guarantees.
5. **ILO-5 (Access-Pattern Privacy — ORAM & Single-Server PIR):** Formalize access-pattern obliviousness, prove logarithmic bandwidth and stash-overflow bounds for **`Path ORAM`** (Stefanov et al.), and derive the LWE matrix-vector preprocessing and online query complexity of single-server lattice **`SimplePIR`** (Henzinger et al.), contrasting computational PIR, multi-server IT-PIR, and ORAM deployment trade-offs.
6. **ILO-6 (Simulation-Based Proofs, Adversarial Protocol Auditing & Accountability):** Construct real-vs.-ideal simulation proofs (including Universal Composability `UC` ideal functionalities $\mathcal{F}_{\text{DKG}}$, $\mathcal{F}_{\text{ThreshSign}}$, $\mathcal{F}_{\text{MPC}}$), diagnose protocol-level cryptographic bugs (concurrent ROS, unauthenticated Beaver triples, share-refresh desynchronization, abort-oracle leakage) inside an isolated Foundry cluster, and articulate custody-governance and regulatory accountability implications under DORA and CRA.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Simulation-Proof Exam + Signature Lab (`Build`, `Prove`) | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-3`, `ILO-4` | Signature Lab (`Build`, `Break`, `Defend`) + Chalkboard Oral Defence | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5`, `ILO-6` | Air-Gapped Exam + Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies state-machine modeling, protocol refinement invariants, formal security game specifications, and machine-checked verification methodology needed to specify ideal functionalities ($\mathcal{F}$) and audit concurrent multi-party state transitions without race or replay flaws.
- **`CHU-6B1` (Advanced Lattice & Code-Based Cryptography, Semester 1):** Supplies Module-LWE, Module-SIS, Fiat-Shamir with Aborts (`ML-DSA` rejection bounds), and concrete lattice security estimation required to construct threshold lattice signatures (`Damgård et al.`) and lattice-based single-server `SimplePIR`.

### Math-to-Metal Traceability Chain

`CHU-6B3` translates abstract ideal-world simulators and polynomial-interpolation identities directly into asynchronous multi-node Rust network daemons inside the **Foundry**:

1. **Lagrange Interpolation $\to$ Wire-Format Threshold Signing (`RFC 9591`):** The algebraic identity $f(0) = \sum_{i \in S} \lambda_{i, S} f(i) \bmod \ell$ over prime-order elliptic-curve scalars maps directly to deterministic, domain-separated binding factors $\rho_i = H_1(i, m, B)$ serialized across authenticated P2P channels, defeating both Benhamouda et al.'s concurrent ROS attacks and rogue-key cancellation.
2. **Information-Theoretic MACs $\to$ Active Dishonest-Majority MPC (`SPDZ`/`MASCOT`):** Holding additive shares $\langle x \rangle = (x_1, \dots, x_n)$ paired with shares of the authenticated tag $\langle \alpha \cdot x \rangle$ under a hidden global key $\alpha \in \mathbb{F}_p$ guarantees that any active adversary corrupting $n-1$ nodes who injects even a single bit error $\Delta \neq 0$ into a gate output is caught during batched `MACCheck` with probability $1 - 1/p$.
3. **UTXO Custody & Root Signing $\to$ Sovereign Supply-Chain Infrastructure:** Moving from single-key `secp256k1` P2PKH scripts (as analyzed in Antonopoulos's Bitcoin protocol architecture) or single-HSM release signing to $(t, n)$ proactive threshold signatures directly hardens real-world financial clearing, sovereign PKI root anchors, and **SLSA v1.2** multi-party release attestation.
4. **Lattice Matrix-Vector Products $\to$ Near-Memory-Bandwidth PIR (`SimplePIR`):** Applying the Module-LWE hardness from `CHU-6B1` to database retrieval transforms a $1$-gigabyte database into an LWE hint matrix $\mathbf{H} = \mathbf{D}\mathbf{A} \bmod q$ allowing a server to answer encrypted single-server queries using plain integer matrix-vector multiplication at multi-GB/s throughput.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B3` pairs three hours of protocol theory and simulation-proof lectures with two hours of multi-node Foundry engineering studios each week:

| Week | Module Topic & Protocol Theory | Foundry Multi-Node Engineering Studio | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Real-vs.-Ideal Paradigm, Simulation-Based Security, Corruption Models (Static/Adaptive, Semi-Honest/Malicious) & Universal Composability (`UC`) | Bootstrap deterministic multi-node asynchronous message-bus simulator in Rust inside isolated Foundry containers | Studio Check 1 (Deterministic Network Harness) |
| 2 | Secret Sharing Foundations: Shamir Threshold Sharing, Lagrange Coefficients, Access Structures & Information-Theoretic Privacy Bounds | Implement exact finite-field Shamir $(t, n)$ sharing and secret reconstruction with constant-time polynomial evaluation | Problem Set 1 (Shamir & Access-Structure Proofs) |
| 3 | Verifiable Secret Sharing (**Feldman VSS** & **Pedersen VSS**) and Distributed Key Generation (**Pedersen DKG** Bias vs. **GJKR DKG**) | Demonstrate key-biasing attack by a rushing party against naive Pedersen DKG; implement complaint-handling GJKR DKG | Lab Milestone 1 (Bias-Resistant GJKR DKG) |
| 4 | Multi-Signatures & Threshold Schnorr: Rogue-Key Attacks, Concurrent **ROS** Attacks & **RFC 9591 (`FROST`)** Binding Factors | Implement complete two-round `FROST` (`Ed25519` / `ristretto255`) signing coordinator and participant state machines passing RFC 9591 test vectors | Lab Milestone 2 (`RFC 9591` FROST Engine) |
| 5 | Threshold ECDSA Challenge: Non-Linear Inversion $k^{-1}$, Multiplicative-to-Additive (`MtA`) Conversion via Paillier/OT & **CGGMP20** Architecture | Implement didactic 2-of-3 `MtA` share conversion and presigning pipeline; measure Paillier vs. OT-based preprocessing latency | Problem Set 2 (FROST Binding & `MtA` Reductions) |
| 6 | Proactive Secret Sharing (Share Refreshing), Adaptive Mobile Adversaries & **Identifiable Aborts** (Zero-Knowledge Blame Proofs) | Add periodic zero-polynomial share refresh and verifiable complaint transcripts identifying malicious ECDSA presigning peers | Studio Check 2 (Proactive Refresh & Blame Audit) |
| 7 | Post-Quantum Threshold Signatures: Distributing **FIPS 204 (`ML-DSA`)**, Rejection-Sampling Abort Leakage & Trapdoor Commitments (`Damgård et al.`) | Implement didactic two-round `n`-of-`n` lattice multi-signature in Foundry; empirically measure abort rates and norm growth across parties | Research Critique 1 (Threshold Lattice Bottlenecks) |
| 8 | Garbled Circuits (Yao, Free-XOR, Half-Gates) & Oblivious Transfer (Base OT, IKNP/Silent OT Extensions) | Implement IKNP correlated OT extension over synthetic Foundry sockets and benchmark symmetric-key throughput | Mid-Term Air-Gapped Proof Checkpoint (Formative) |
| 9 | Arithmetic MPC Foundations: BGW, GMW, Beaver Multiplication Triples & Online-vs.-Offline Preprocessing Separation | Implement semi-honest arithmetic circuit evaluator over $\mathbb{F}_p$ using precomputed Beaver triples for private threat-score aggregation | Studio Check 3 (Online Beaver-Triple Evaluator) |
| 10 | Malicious Dishonest-Majority MPC (**SPDZ**): Global Information-Theoretic MACs, Batched `MACCheck` & Active Cheating Detection | Upgrade arithmetic evaluator to full SPDZ authenticated shares (`<x>`, `<alpha*x>`) with commit-and-open batched MAC verification | Lab Milestone 3 (Authenticated SPDZ Online Engine) |
| 11 | Authenticated Triple Generation Without FHE: **MASCOT** (OT-Based Multiplication, Correlated-Product Checks & Sacrificing) | Implement `MASCOT` OT-based triple generation and sacrificing step; prove soundness error bound against selective-failure attacks | Problem Set 3 (SPDZ/MASCOT Simulation Proofs) |
| 12 | Mixed-Circuit MPC (Arithmetic-to-Binary `daBits`/`edaBits`), Private Set Intersection (PSI) & Privacy-Preserving Joint CTI Analytics | Execute a synthetic multi-bank private indicator-of-compromise (IoC) intersection protocol across 5 Foundry nodes using authenticated MPC | Research Critique 2 (MPC in Cross-Org CTI Sharing) |
| 13 | Access-Pattern Privacy: Oblivious RAM (**`Path ORAM`**), Tree-Based Stash Bounds, Eviction Invariants & Client-Storage Trade-Offs | Implement full `Path ORAM` client/server simulator; instrument tree eviction to verify exponential stash-overflow decay across $10^6$ accesses | Studio Check 4 (`Path ORAM` Stash Telemetry) |
| 14 | Private Information Retrieval: Multi-Server IT-PIR vs. Lattice Single-Server **`SimplePIR`** & Hint-Compression Trade-Offs | Build single-server LWE `SimplePIR` server/client over a synthetic 64 MB credential-breach database; profile hint size vs. throughput | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **Distributed Adversarial Protocol Crucible (`Break` & `Defend`):** 72-Hour Multi-Node Foundry Attack & Hardening Marathon | Break 4 faulted synthetic protocol deployments (ROS-vulnerable Schnorr, unverified DKG bias, unauthenticated SPDZ triple, leaky threshold lattice abort); ship UC-hardened fixes | Crucible Exploit & Remediation Dossier |
| 16 | Threshold Custody Governance, NIST MPTC Standardization, DORA Key-Resilience Compliance & Mock UC Oral Defenses | Draft DORA/CRA threshold-custody assurance memo for a European clearinghouse; conduct timed chalkboard UC mock vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Simulation-Proof & Protocol Exam and 25-minute individual Chalkboard UC & Adversarial Protocol Oral Defence.)*

---

## Five-Phase Signature Lab

The capstone studio of `CHU-6B3` is the **Threshold Signing & Malicious-MPC Signature Lab**, executed across a deterministic multi-node container cluster inside the **Formal Verification & Reproducible Build Foundry** with reproducible Nix environments and **SLSA v1.2 Build L3 / Source L4** release provenance.

### Build

Students engineer an end-to-end distributed cryptographic protocol suite in Rust comprising three production-patterned components running over authenticated TLS/Noise local Foundry sockets:

1. **Threshold Custody & Signing Engine (`RFC 9591` FROST + GJKR DKG + Proactive Refresh):** Full $(t, n)$ distributed key generation with verifiable Feldman/Pedersen commitments, complaint/exclusion broadcast, deterministic RFC 9591 binding factors $\rho_i$, two-round preprocessing-and-signing protocol matching official RFC 9591 test vectors, and periodic zero-polynomial proactive share refreshing without altering the group public key.
2. **Dishonest-Majority Authenticated MPC Engine (`SPDZ` / `MASCOT` Core):** An online/offline arithmetic MPC runtime over a 128-bit prime field supporting malicious security up to $n - 1$ corruptions, featuring OT-extension-based Beaver triple generation with sacrificing (`MASCOT`), global MAC authentication ($\langle x \rangle, \langle \alpha x \rangle$), commit-and-open batched `MACCheck`, and a concrete privacy-preserving multi-institution risk-aggregation workload.
3. **Access-Pattern-Hidden Retrieval Service (`Path ORAM` + `SimplePIR`):** A modular synthetic storage server supporting both `Path ORAM` (for read/write oblivious key-metadata storage with empirical stash monitoring) and single-server LWE `SimplePIR` (for read-only private query against a synthetic blocklist database).

### Prove

Before launching adversarial attacks, students submit rigorous formal security proofs (handwritten/LaTeX under Tier 0 honor rules, with core state-machine invariants checked in `CHU-502`-style formal specs or Lean 4/Rocq with zero proof stubs):

1. **Shamir & Pedersen VSS Privacy/Binding Proof:** Prove via Lagrange interpolation uniqueness that any coalition of $t - 1$ corrupt parties observes a distribution statistically identical to uniform randomness (perfect secrecy), and prove that Pedersen commitments $C_j = g^{a_j} h^{b_j}$ are simultaneously information-theoretically hiding and computationally binding under the Discrete Logarithm assumption.
2. **FROST Unforgeability & ROS Resistance Proof:** Formalize the security game against a malicious coalition of $t - 1$ signers invoking parallel concurrent signing sessions; prove how binding each signer's commitment pair $(D_i, E_i)$ via $\rho_i = H_1(i, m, B)$ collapses the adversary's linear degree of freedom needed to mount the $k$-sum / ROS forgery attack, reducing forgery to One-More Discrete Logarithm (`OMDL`).
3. **SPDZ Global-MAC Soundness Proof:** Prove that if an active adversary holding up to $n - 1$ shares injects non-zero additive errors $\Delta_1, \dots, \Delta_m$ into opened values during circuit evaluation, the probability of passing batched `MACCheck` with random linear combination coefficients $r_1, \dots, r_m \xleftarrow{\$} \mathbb{F}_p$ is strictly bounded by $1/p$ (or $2/p$ including selective-failure checking in `MASCOT`).
4. **`Path ORAM` Obliviousness & Stash Bound:** Prove that every logical access maps to an independent uniformly random leaf tag $L \in [0, 2^H - 1]$ revealed at most once before remapping, proving identical server access distributions for any two equal-length request sequences, and derive the exponential tail bound on client stash overflow.

### Break

During the **72-hour Distributed Protocol Crucible** (Week 15), faculty deploy four isolated, seeded synthetic multi-node Foundry services containing subtle real-world threshold/MPC protocol vulnerabilities:

1. **Defect 1 — Concurrent ROS Forgery Against Unbound Threshold Schnorr:** A synthetic 2-of-3 Schnorr signing coordinator omits the RFC 9591 binding factor $\rho_i$ (using naive single-commitment $R = \sum R_i$ across concurrent sessions). Students open $\ell$ parallel signing sessions against the isolated Foundry simulator, solve the resulting ROS linear system over the synthetic challenge space, and produce a valid forged signature on an unapproved message without ever learning the group secret key.
2. **Defect 2 — Missing `MACCheck` / Unauthenticated Triple Injection in Didactic SPDZ:** A faulted 3-party MPC risk-aggregation node executes Beaver-triple multiplication without validating the final MAC batch or skips the `MASCOT` sacrificing check. Acting as a malicious minority participant in the synthetic Foundry cluster, students inject a targeted additive offset $\Delta$ into an intermediate gate, observe whether the honest party's output changes or aborts, and extract a targeted secret input bit via selective-failure probing.
3. **Defect 3 — Rushing-Adversary Public-Key Bias in Naive Pedersen DKG:** A synthetic DKG deployment lacks the GJKR commit-then-reveal phase and allows the last broadcasting participant to choose its own polynomial after observing all honest commitments. Students implement a rushing-adversary node inside the isolated Foundry harness that deterministically biases the final group public key's least-significant bits (and demonstrates why unverified complaint handling can force dishonest-party exclusion failures).
4. **Defect 4 — Threshold Lattice Signing Abort Leakage:** A synthetic 2-of-2 didactic lattice multi-signature omits trapdoor commitment hiding during Round 1 and fails to mask per-party partial signature aborts. Students run repeated synthetic signing queries as a corrupt co-signer, record which local challenge hashes trigger the honest co-signer to abort, and apply linear inequality inference to shrink the honest signer's secret polynomial coefficients.

### Defend

Teams patch all four vulnerabilities in their distributed Rust codebase and pass the automated Foundry adversarial-network verifier (testing malicious rushing peers, dropped packets, equivocating broadcasts, and concurrent session flooding):

- **RFC 9591 Full Binding & Nonce Single-Use Enforcement:** Enforce strict `FROST` binding $\rho_i = H_1(i, m, B)$, single-use deletion of preprocessing commitment pairs `(d_i, e_i)` via explicit memory zeroization prior to network transmission (preventing catastrophic nonce reuse across retries), and verified Schnorr proofs of possession during GJKR DKG.
- **Complete Active-Security MPC Pipeline:** Enforce mandatory `MASCOT` triple sacrificing, commit-before-open batched `MACCheck` prior to revealing any protocol output, and broadcast-echo consistency checks to defeat equivocating malicious parties.
- **Identifiable Abort & Accountability Transcripts:** Equip both threshold signing and DKG engines with signed blame proofs so any malformed share or commitment triggers deterministic, publicly verifiable identification of the cheating participant without stalling honest fallback quorums.
- **Reproducible Foundry Provenance:** Build, test, and sign all multi-node container images and protocol verification suites inside a hermetic Nix environment (orthogonal to SLSA Build requirements) attested under **SLSA v1.2 Build L3** isolated unforgeable provenance and **SLSA v1.2 Source L4 (Two-party review)**.

### Litigate

Distributed key custody and multi-party data sharing carry acute statutory governance obligations in Europe. Each student delivers a **Threshold Custody & Privacy-Preserving Consortium Dossier**:

- **DORA ICT Key-Resilience & Incident Clock Alignment:** Map a $(t, n)$ proactive threshold HSM/MPC custody architecture to **EU DORA (Reg. (EU) 2022/2554)** operational resilience requirements, explicitly contrasting single-node compromise recovery against proactive share rotation, and drafting the synchronized **DORA RTS (`Del. Reg. (EU) 2025/301` Art. 5(1)(a))** initial notification workflow (**4 hours from major-incident classification, and no later than 24 hours from becoming aware**) should a threshold quorum experience an active identifiable-abort attack.
- **GDPR & Cross-Border MPC Data-Controller Analysis:** Analyze how dishonest-majority `SPDZ`/`MASCOT` joint threat-intelligence analytics and `SimplePIR` private queries support GDPR data-minimization and joint-controller risk allocation without claiming that cryptographic MPC eliminates statutory legal-basis obligations.
- **NIST MPTC & CRA Software-Steward Governance:** Author a concise technical compliance brief addressing how a threshold signing library shipped under **EU CRA (Reg. (EU) 2024/2847)** meets Art. 14 vulnerability disclosure and Art. 24(3) open-source steward duties ahead of **December 11, 2027**.

---

## Assessment & Rubric

Grading combines air-gapped simulation-proof exams (`Tier 0`) with multi-node distributed protocol engineering (`Tier 0/1`). Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Simulation-Proof & Protocol Exam** | `35%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (VSS/DKG security, FROST/ROS, SPDZ MAC soundness, ORAM/PIR bounds) | `>= 60%` |
| **Threshold Signing & Malicious-MPC Signature Lab** | `35%` | `RFC 9591` FROST + GJKR DKG + SPDZ/MASCOT + Path ORAM/SimplePIR + 72h Crucible breaks + SLSA v1.2 Defend release + Litigate dossier | `>= 65%` |
| **Chalkboard UC & Adversarial Protocol Oral Defence** | `20%` | 25-minute individual Tier 0 blackboard interrogation on simulators, ROS/identifiable-abort attacks, and submitted Rust protocol state machines (2 examiners on borderlines; within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly Proof Critiques & Foundry Protocol Studios** | `10%` | Bi-weekly primary-paper critiques and deterministic Foundry multi-node test checkpoints | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Simulation & UC Proof Rigor** | Airtight ideal functionalities, explicit simulator extraction/rewinding strategies, exact soundness/privacy probability bounds | Sound simulation structure with minor rewinding or abort-handling omissions | Confuses standalone simulation with UC composability or leaves selective-failure bounds imprecise | Broken simulator that accesses honest private inputs or invalid probability reasoning |
| **Distributed Protocol Engineering** | `FROST` passes 100% `RFC 9591` vectors; `SPDZ`/`MASCOT` passes active-adversary fuzz suite; `Path ORAM`/`SimplePIR` benchmarked cleanly | Core signing and MPC protocols work functionally with minor edge-case broadcast or retry gaps | Semi-honest flows work but active cheating checks (`MACCheck`/blame proofs) are incomplete | Fails inter-node synchronization, reuses nonces, or leaks shares across logs |
| **Crucible Adversarial Auditing (`Break`)** | Exploits all 4 faulted Foundry services cleanly within 72h with full mathematical derivations | Exploits 3–4 targets cleanly with solid root-cause analysis | Exploits 2 targets; struggles with ROS linear algebra or selective-failure MPC offsets | Exploits `< 2` targets or fails to connect attack mechanics to formal security violation |
| **Chalkboard Oral Defence** | Constructs simulators live on board, traces concurrent session attacks crisply, and spots subtle state-machine flaws in own code | Accurately explains own protocol state machines and proofs with modest prompting | Hesitates on Lagrange interpolation, `MtA` necessity in ECDSA, or `SimplePIR` hint matrices | Cannot explain submitted distributed Rust code or core protocol rounds (integrity escalation) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Chalkboard Oral Defence**, examiners probe understanding using 10 structured graduate prompts (no notes, no devices):

1. **Feldman VSS vs. Pedersen VSS Security Trade-Off:** *Compare Feldman VSS ($C_j = g^{a_j}$) against Pedersen VSS ($C_j = g^{a_j} h^{b_j}$). Which property—privacy or binding—is information-theoretic in each scheme, and why does Feldman VSS NOT leak the secret $a_0$ computationally yet fail information-theoretic secrecy?*
   - *Expected Mastery:* Feldman is computationally hiding (reveals $g^{a_0}$, breaks against unbounded adversary) and unconditionally binding; Pedersen is unconditionally hiding (every $C_j$ is uniform for any $a_j$) and computationally binding (opening to two values solves $\log_g h$).
2. **Why Naive Pedersen DKG Is Biased by Rushing Adversaries:** *Trace how a single rushing adversary in Pedersen DKG (running $n$ parallel Pedersen VSS instances) can bias the distribution of the final group public key $Y = \prod_{i \in Q} g^{a_{i,0}}$ even without breaking Discrete Log. How does GJKR DKG eliminate this bias?*
   - *Expected Mastery:* Last party inspects all honest $g^{a_{i,0}}$ values and selectively disqualifies itself (sending bad shares to trigger complaints) whenever the candidate product $Y$ lacks desired properties; GJKR splits commitment extraction into a separate phase where Feldman values $A_{i,0} = g^{a_{i,0}}$ are revealed only after the qualified set $Q$ is locked.
3. **Concurrent ROS Attacks vs. `RFC 9591` FROST Binding:** *Explain why naive two-round threshold Schnorr signing ($R = \sum_i R_i$, $c = H(R, Y, m)$) is forgeable in polynomial time when an adversary opens $\ell = \lceil \log_2 q \rceil + 1$ parallel signing sessions (Benhamouda et al. ROS attack). Show algebraically how FROST's binding factor $\rho_i = H_1(i, m, B)$ and effective nonce $R_i = D_i \cdot E_i^{\rho_i}$ neutralize the attack.*
   - *Expected Mastery:* Explains that without binding, the adversary controls linear combinations of session challenges $c_j$ after fixing $R_j$; binding $\rho_i$ to the full commitment list $B$ and message $m$ makes $R$ depend nonlinearly on all peer commitments and the target message, breaking the ROS linear system.
4. **Why Threshold ECDSA Is Harder Than Threshold Schnorr (`CGGMP20`):** *Write down the ECDSA signing equation $s = k^{-1}(H(m) + r \cdot x) \bmod q$ alongside Schnorr's $s = k + c \cdot x \bmod q$. Why does ECDSA require interactive `MtA` share conversion during preprocessing, and what exact property does **identifiable abort** guarantee when a signer sends a malformed share?*
   - *Expected Mastery:* Points to non-linear products $k^{-1} x$ and $k \cdot \gamma$ (where $k^{-1} = \gamma \cdot (k\gamma)^{-1}$); explains multiplicative-to-additive conversion via Paillier/OT plus ZK range proofs; explains that identifiable abort outputs a publicly verifiable transcript pinpointing the exact cheating party index $j$ so the remaining honest quorum can evict $j$ and recover liveness.
5. **The Rejection-Sampling Barrier in Threshold `ML-DSA`:** *In single-party FIPS 204 (`ML-DSA`), signing loops until $\|\mathbf{z}\|_\infty < \gamma_1 - \beta$. Explain why naively having each threshold signer locally check its partial signature—or publicly aborting whenever a combined partial sum exceeds a threshold—leaks secret shares, and explain how two-round lattice multi-signatures (`Damgård et al.`) use trapdoor commitments to achieve provable security.*
   - *Expected Mastery:* Explains correlation between abort events and local secret share norms $\mathbf{s}_{1,i}$, noise growth by $\sqrt{n}$ across $n$ parties, and why equivocable/trapdoor commitments in Round 1 allow the simulator to program commitments after observing the random-oracle challenge without rewinding failures.
6. **Dishonest-Majority SPDZ Global MAC Verification:** *In SPDZ over $\mathbb{F}_p$, each party $P_i$ holds additive share $x_i$ of $x$ and additive share $m_i$ of $\alpha \cdot x$, where $\alpha = \sum_i \alpha_i$ is never revealed. Derive the exact verification equation in `MACCheck` when opening $x$ and prove why a single corrupt coalition of $n - 1$ parties cannot forge a valid MAC on $x + \Delta$ ($\Delta \neq 0$) with probability greater than $1/p$.*
   - *Expected Mastery:* Shows parties commit to and open $\sigma_i = m_i - x \cdot \alpha_i$ and verify $\sum_i \sigma_i = 0$; forging for $x + \Delta$ requires guessing $\Delta \cdot \alpha \bmod p$ with zero prior leakage of the remaining honest party's share $\alpha_h$, probability exactly $1/p$.
7. **Why `MASCOT` Needs Sacrificing & Consistency Checks:** *Suppose parties generate Beaver triples $([a], [b], [c])$ via correlated Oblivious Transfer in `MASCOT`. What selective-failure attack can a malicious sender mount during OT multiplication, and how does sacrificing one authenticated triple $([a'], [b'], [c'])$ detect an additive error $c = ab + \Delta$ without leaking $a$ or $b$?*
   - *Expected Mastery:* Explains selective-failure guessing of receiver bits via inconsistent OT inputs; derives the random-linear-combination check $\rho = t \cdot a - a'$, $\sigma = b - b'$, verifying $t \cdot c - c' - \rho b' - \sigma a' - \rho\sigma = 0$ where any non-zero error fails with probability $1 - 1/p$.
8. **`Path ORAM` Tree Eviction & Stash Invariant:** *Draw a binary `Path ORAM` tree of height $L$ with bucket size $Z = 4$. State the exact **path invariant** linking every block's position map entry to its allowable buckets, trace one `Access(op, a, data*)` execution, and explain why the eviction loop pushes blocks as deep toward the leaves as possible.*
   - *Expected Mastery:* Path invariant: every block mapped to leaf $x$ resides either in the client stash or on the path from root to $x$; tracing read-path -> remap to fresh uniform leaf -> write-back greedily down shared ancestor intersections prevents root congestion and keeps stash size $O(\log N)$ with overwhelming probability.
9. **Single-Server Lattice `SimplePIR` Throughput Architecture:** *Why did classical FHE-based single-server PIR struggle with latency, and how does `SimplePIR` (Henzinger et al., USENIX Security 2023) achieve near-memory-bandwidth server throughput using plain LWE? What is the primary client-side bandwidth/storage cost of `SimplePIR`?*
   - *Expected Mastery:* Explains database represented as $\sqrt{N} \times \sqrt{N}$ matrix $\mathbf{D}$ with precomputed reusable hint $\mathbf{H} = \mathbf{D}\mathbf{A} \bmod q$; online query is a single LWE ciphertext vector $\mathbf{q} = \mathbf{A}\mathbf{s} + \mathbf{e} + \Delta \mathbf{u}_i$, answered via plain matrix-vector product $\mathbf{D}\mathbf{q}$ (no homomorphic rotations or bootstrapping); notes client must download and update the $O(\sqrt{N})$ hint matrix when the database changes.
10. **Live Protocol State-Machine Perturbation:** *Examiner opens the student's `FROST` or `SPDZ` Rust module: "Suppose a network retry delivers the same Round 2 signing request twice and your participant reuses its cached `(d_i, e_i)` nonce commitment pair with a slightly modified binding list $B'$. Derive algebraically on the board how the coordinator immediately recovers your long-term secret share $s_i$."*
    - *Expected Mastery:* Subtracts the two partial signature equations $z_i - z_i' = (e_i(\rho_i - \rho_i')) + (c - c')\lambda_i s_i$ (or directly $z_i - z_i' = (c - c')\lambda_i s_i$ under fixed $\rho_i$) to isolate $s_i$, proving immediate grasp of why pre-transmission nonce deletion is a hard state-machine invariant.

---

## AI Policy

`CHU-6B3` operates under CyberHeaven University's **Tier 0/1 Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Enforced for the Analytic Simulation-Proof & Protocol Exam (administered in physically isolated, RF-shielded Tier 0 halls), the Mid-Term Proof Checkpoint, the 25-minute Chalkboard UC Oral Defence, and the core security reductions in the `Prove` phase. Because frontier models frequently conflate standalone vs. UC security definitions and score only `13.82%` `pass@1` on formal `ProofGen` (`6.76%` end-to-end across `1,006` problems in **VeriContest** v2, John Berberian, Zichen Xie et al., `arXiv:2605.08553`), students must construct simulator strategies and soundness proofs independently.
- **Tier 1 (Audited Force-Multiplier):** Permitted during Foundry engineering studios and the `Build`/`Break`/`Defend` lab phases for scaffolding multi-node serialization boilerplate, network-fault injection harnesses, and `Path ORAM`/`SimplePIR` benchmarking plots. Every Tier 1 invocation requires cryptographically signed Git provenance, complete prompt/tool audit logs, and direct human verification of all cryptographic state transitions, nonce deletions, and MAC checks.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). Any optional formative protocol-linting assistant adheres to **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** **Art. 50** transparency disclosures (active August 2, 2026), human-only final grading, and **Annex III** conformity timelines (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B3` teaches adversarial protocol cryptanalysis solely to engineer resilient threshold custody, privacy-preserving analytics, and oblivious retrieval infrastructure:

- **Isolated Synthetic Foundry Network Only:** All `Break` exercises (ROS forgery, rushing DKG bias, unauthenticated SPDZ probing, threshold lattice abort leakage) execute exclusively against synthetic, locally containerized Foundry nodes seeded per student team. No live custody infrastructure, public blockchain validators, or external cryptographic networks are ever targeted.
- **No Weaponized Network Implants:** Lab code consists solely of educational threshold/MPC protocol implementations, adversarial state-machine verification harnesses, and provable defensive patches.
- **Legal, Regulatory & CVD Boundaries:** Multi-party cryptography research operates within public-domain and fundamental scientific research exclusions under **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026), governed by CHU's Internal Compliance Programme, the **CHU Adversarial Covenant**, and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** for any flaws discovered in open-source threshold or MPC libraries.

---

## Readings & Resources

### Primary Textbooks & Protocol References
1. **Bruce Schneier**, *Applied Cryptography: Protocols, Algorithms, and Source Code in C* (2nd ed.), John Wiley & Sons, New York, NY (1996) — Chapters 2–6 and 8 (foundational multi-party protocol building blocks and threshold secret-splitting intuition, contrasted in `CHU-6B3` with modern UC-secure active protocols).
2. **Andreas M. Antonopoulos**, *Mastering Bitcoin: Programming the Open Blockchain* (2nd ed.), O'Reilly Media, Sebastopol, CA (2017), ISBN 978-1-491-95438-6 — Chapters 2, 4, and 6 (UTXO ownership, `secp256k1` ECDSA key hierarchies, and P2PKH scripts motivating threshold custody and distributed key management).
3. **David Evans, Vladimir Kolesnikov, and Mike Rosulek**, *A Pragmatic Introduction to Secure Multi-Party Computation*, Foundations and Trends in Privacy and Security, Vol. 2, Nos. 2–3 (2018), pp. 70–246 — Open textbook at [https://securecomputation.org/](https://securecomputation.org/).
4. **Ronald Cramer, Ivan Bjerre Damgård, and Jesper Buus Nielsen**, *Secure Multiparty Computation and Secret Sharing*, Cambridge University Press (2015).

### Standards, RFCs & Seminal Peer-Reviewed Papers
5. **Deirdre Connolly, Chelsea Komlo, Ian Goldberg, and Christopher A. Wood**, *RFC 9591: The Flexible Round-Optimized Schnorr Threshold (FROST) Protocol for Two-Round Schnorr Signatures* (IETF / IRTF CFRG, June 2024) — [https://www.rfc-editor.org/rfc/rfc9591](https://www.rfc-editor.org/rfc/rfc9591).
6. **Chelsea Komlo and Ian Goldberg**, *FROST: Flexible Round-Optimized Schnorr Threshold Signatures*, Selected Areas in Cryptography (SAC 2020), LNCS 12804, pp. 34–65.
7. **Adi Shamir**, *How to Share a Secret*, Communications of the ACM, Vol. 22, No. 11 (1979), pp. 612–613.
8. **Paul Feldman**, *A Practical Scheme for Non-interactive Verifiable Secret Sharing*, Proceedings of the 28th Annual IEEE Symposium on Foundations of Computer Science (FOCS 1987), pp. 427–438.
9. **Torben Pryds Pedersen**, *Non-Interactive and Information-Theoretic Secure Verifiable Secret Sharing*, Advances in Cryptology – CRYPTO 1991, LNCS 576, pp. 129–140.
10. **Rosario Gennaro, Stanisław Jarecki, Hugo Krawczyk, and Tal Rabin**, *Secure Distributed Key Generation for Discrete-Log Based Cryptosystems*, Journal of Cryptology, Vol. 20, No. 1 (2007), pp. 51–83 (preliminary version EUROCRYPT 1999).
11. **Fabrice Benhamouda, Tancrède Lepoint, Julian Loss, Michele Orrù, and Mariana Raykova**, *On the (In)security of ROS*, Advances in Cryptology – EUROCRYPT 2021, LNCS 12696, pp. 33–53.
12. **Ran Canetti, Rosario Gennaro, Steven Goldfeder, Nikolaos Makriyannis, and Udi Peled**, *UC Non-Interactive, Proactive, Threshold ECDSA with Identifiable Aborts* (`CGGMP20`), Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security (CCS '20), pp. 1769–1787.
13. **Ivan Damgård, Claudio Orlandi, Akira Takahashi, and Mehdi Tibouchi**, *Two-Round $n$-out-of-$n$ and Multi-Signatures and Trapdoor Commitment from Lattices*, Journal of Cryptology, Vol. 35, No. 2 (2022), Article 14, DOI `10.1007/s00145-022-09425-3`.
14. **Ivan Damgård, Valerio Pastro, Nigel Smart, and Sarah Zakarias**, *Multiparty Computation from Somewhat Homomorphic Encryption* (`SPDZ`), Advances in Cryptology – CRYPTO 2012, LNCS 7417, pp. 643–662.
15. **Marcel Keller, Emmanuela Orsini, and Peter Scholl**, *MASCOT: Faster Malicious Arithmetic Secure Computation with Oblivious Transfer*, Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS '16), pp. 830–842.
16. **Emil Stefanov, Marten van Dijk, Elaine Shi, Christopher W. Fletcher, Ling Ren, Xiangyao Yu, and Srinivas Devadas**, *Path ORAM: An Extremely Simple Oblivious RAM Protocol*, Proceedings of the 2013 ACM SIGSAC Conference on Computer and Communications Security (CCS '13), pp. 299–310 (extended journal version with **T.-H. Hubert Chan**: *Journal of the ACM*, Vol. 65, No. 4, 2018, Article 18).
17. **Alexandra Henzinger, Matthew M. Hong, Henry Corrigan-Gibbs, Sarah Meiklejohn, and Vinod Vaikuntanathan**, *One Server for the Price of Two: Simple and Fast Single-Server Private Information Retrieval* (`SimplePIR`), Proceedings of the 32nd USENIX Security Symposium (USENIX Security 2023), pp. 3889–3905.
18. **NIST Multi-Party Threshold Cryptography (`MPTC`) Project** (`NIST IR 8214A/B/C`) — [https://csrc.nist.gov/projects/threshold-cryptography](https://csrc.nist.gov/projects/threshold-cryptography).

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6B3` (`volatile_pct: 14`, strictly `<= 18%`, verified `2026-12-29`) covers active standardization milestones, threshold post-quantum protocols, and high-throughput PIR advances refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked stable ILOs:

- **Threshold Standards Tracking (`2026-12-29`):** Tracks **RFC 9591 (`FROST`)** ecosystem adoption (June 2024), active **NIST Multi-Party Threshold Cryptography (`MPTC`)** standardization calls covering threshold `ML-DSA`, `ML-KEM` decapsulation, and `ECDSA`/`EdDSA`, and emerging post-quantum threshold signature candidates reducing round complexity and abort rates.
- **MPC & PIR Performance Frontier:** Incorporates state-of-the-art silent OT / Pseudorandom Correlation Generator (`PCG`) triple preprocessing benchmarks (`MP-SPDZ`) and post-`SimplePIR` single-server PIR hint-compression protocols (`DoublePIR`, `HintlessPIR`) evaluated on Foundry hardware.
- **European Operational Resilience Alignment:** Aligns the `Litigate` custody brief with **DORA (`Reg. (EU) 2022/2554`)** and **DORA RTS (`Del. Reg. (EU) 2025/301` Art. 5(1)(a))** incident notification timelines alongside **EU CRA** Art. 14 and Art. 24(3) obligations ahead of December 11, 2027.

---

## Diagrams

### RFC 9591 (`FROST`) Two-Round Threshold Signing vs. Concurrent ROS Mitigation

```mermaid
sequenceDiagram
    participant C as "Signing Coordinator"
    participant P1 as "Signer P_1 (Share s_1)"
    participant P2 as "Signer P_2 (Share s_2)"

    Note over P1,P2: "Round 1 (Preprocessing — Before Message m Is Known)"
    P1->>C: "Commitment Pair (D_1, E_1) [Single-Use Nonces d_1, e_1]"
    P2->>C: "Commitment Pair (D_2, E_2) [Single-Use Nonces d_2, e_2]"

    Note over C: "Round 2 (Signing — Message m & Ordered Commitment List B)"
    C->>P1: "(m, B = [(1,D_1,E_1), (2,D_2,E_2)])"
    C->>P2: "(m, B = [(1,D_1,E_1), (2,D_2,E_2)])"

    Note over P1,P2: "Compute Binding Factor rho_i = H_1(i, m, B) -> Defeats ROS!<br/>R = prod(D_j * E_j^rho_j), c = H_2(R, Y, m)<br/>Zeroize (d_i, e_i) Before Sending z_i"
    P1->>C: "Partial Signature z_1 = d_1 + e_1*rho_1 + lambda_1*s_1*c"
    P2->>C: "Partial Signature z_2 = d_2 + e_2*rho_2 + lambda_2*s_2*c"

    Note over C: "Verify Each Share Against Public Verification Shares Y_i<br/>Aggregate z = z_1 + z_2 -> Output Standard Schnorr (R, z)"
```

### Dishonest-Majority Malicious MPC Architecture (`MASCOT` Offline + `SPDZ` Online)

```mermaid
flowchart TB
    subgraph OFF["Offline Phase (Input-Independent Preprocessing — MASCOT)"]
        OT["Correlated Oblivious Transfer<br/>(IKNP / Silent OT Extension)"] --> MULT["OT-Based Share Multiplication<br/>+ Global MAC Key Shares alpha_i"]
        MULT --> SAC["Sacrificing & Consistency Check<br/>(Defeats Selective-Failure Cheating)"]
        SAC --> POOL["Authenticated Beaver Triple Pool<br/>(<a, alpha*a>, <b, alpha*b>, <c, alpha*c>)"]
    end

    subgraph ON["Online Phase (Input-Dependent Fast Evaluation — SPDZ)"]
        INP["Authenticated Secret Inputs<br/><x_i> with MAC <alpha*x_i>"] --> GATES["Linear Gates (Local Free)<br/>+ Multiplication Gates (1 Triple Open)"]
        POOL --> GATES
        GATES --> MCHK["Commit-Then-Open Batched MACCheck<br/>Verify sum(m_i - y*alpha_i) == 0<br/>Cheat Catch Prob = 1 - 1/p"]
        MCHK -->|"Valid MAC"| OUT["Release Verified Protocol Output"]
        MCHK -->|"Mismatch"| ABORT["Abort Immediately Before Output Release"]
    end
```

### `CHU-6B3` Five-Phase Distributed Protocol Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry Cluster)<br/>RFC 9591 FROST + GJKR DKG,<br/>MASCOT/SPDZ Authenticated MPC,<br/>Path ORAM + SimplePIR"] --> P["2. PROVE<br/>VSS Privacy/Binding,<br/>FROST OMDL/ROS Reduction,<br/>SPDZ 1/p MAC Soundness"]
    P --> BR["3. BREAK (72h Crucible)<br/>4 Faulted Multi-Node Targets:<br/>ROS Forgery · No-MAC SPDZ<br/>Rushing DKG · Lattice Abort"]
    BR --> D["4. DEFEND<br/>Full Binding + Zeroized Nonces,<br/>Sacrificing + Identifiable Aborts,<br/>SLSA v1.2 Build L3 / Src L4"]
    D --> L["5. LITIGATE & VIVA<br/>DORA RTS (<=4h Class./<=24h Aware) Brief,<br/>GDPR MPC Allocation Memo,<br/>25-Min Chalkboard UC Viva"]
```
