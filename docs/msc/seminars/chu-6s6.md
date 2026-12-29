---
code: "CHU-6S6"
title: "Cryptographic Standardization Practicum"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "1-2-2"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
prerequisites:
  - "CHU-502"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "IETF Internet-Draft, Dual Reference Interop & KAT Suite": 40
  "Specification-Ambiguity Audit & Constant-Time Break Dossier": 25
  "Individual Tier 0 Oral Defence": 20
  "Working Group Last Call Briefs & Weekly RFC/FIPS Critiques": 15
volatile_pct: 15
image: "../../assets/images/courses/chu-6s6.webp"
last_verified: "2026-12-29"
---

# `CHU-6S6`: Cryptographic Standardization Practicum

![CHU-6S6 Cryptographic Standardization Practicum](../../assets/images/courses/chu-6s6.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `1-2-2` | **Tier 0/1** (Hybrid) | Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

A cryptographic primitive does not protect global infrastructure when its security reduction is accepted at CRYPTO or EUROCRYPT; it protects global infrastructure only when it survives the unforgiving multi-year gauntlet of international standardization—emerging as an unambiguous wire specification, verified by independent interoperable implementations, hardened against unmodeled side-channel oracles, and free of opaque trapdoors. History provides sobering proof of how high the stakes are. In 2014, Stephen Checkoway and colleagues proved at USENIX Security how the suspected NSA trapdoor in NIST's standardized **Dual_EC_DRBG** could practically decrypt live TLS sessions, compelling NIST to excise the algorithm in **SP 800-90A Revision 1** (June 2015) and institutionalizing "nothing-up-my-sleeve" parameter transparency across modern standards bodies. Even cleanly standardized post-quantum schemes suffer catastrophic wire- and implementation-level pitfalls: **KyberSlash** demonstrated how ordinary integer division in reference code compiled into variable-time CPU instructions leaking secret ML-KEM keys, while Jean-Philippe Aumasson (*Serious Cryptography*, 2018 / 2nd ed. 2024) repeatedly illustrates how formal IND-CPA/CCA proofs shatter the instant an implementation exposes a padding, canonical-encoding, or cache-timing oracle.

Graduates of CyberHeaven University's M.Sc. FCAD (first cohort graduating Summer 2029, advancing into the 2030–2035 decade) are entering the largest cryptographic transition in computing history. On August 13, 2024, NIST finalized its inaugural post-quantum standards—**FIPS 203 (ML-KEM)**, **FIPS 204 (ML-DSA)**, and **FIPS 205 (SLH-DSA)**. On March 11, 2025, **NIST IR 8545** selected **HQC** (Hamming Quasi-Cyclic) as a code-based backup KEM providing mathematical diversity beyond Euclidean lattices (draft standard in progress; secondary timelines anticipate finalization around 2027), while **FIPS 206 (FN-DSA / FALCON)** remained forthcoming / in development (no published IPD draft or final as of December 29, 2026). Simultaneously, **NIST IR 8547 (Final, October 2026)** established the transition roadmap to deprecate quantum-vulnerable 112-bit/classical public-key schemes after 2030 and disallow them after 2035, while IETF's PQUIP working group published **RFC 9794** (*Terminology for Post-Quantum Traditional Hybrid Schemes*) to prevent catastrophic vocabulary ambiguities across TLS 1.3 (**RFC 8446**, obsoleted by **RFC 9846**), HPKE (**RFC 9180**), SSH, and PKI hybrid drafts. As Roger Grimes (*Cryptography Apocalypse*, 2020) argued early in NIST's Round 2 competition, Harvest-Now-Decrypt-Later (HNDL) collection and future root-of-trust code-signing forgery mean that cryptographic inventory (modern CycloneDX CBOMs) and crypto-agile protocol standardization cannot wait for fault-tolerant quantum hardware.

`CHU-6S6` is the standards-engineering practicum of the M.Sc. FCAD **Cross-Track Seminar Pool**. Under CyberHeaven University's constitutional credit model, every M.Sc. FCAD candidate completes **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, selecting **at least one seminar strictly outside their primary specialization Track (`A–F`)** to break disciplinary silos before `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). Hosted in HeavenForge's **Foundry** (reproducible build nodes, HSM signing, formal verification runners), `CHU-6S6` trains students from all six tracks to draft genuine IETF-format Internet-Drafts (`xml2rfc` / RFC 2119 & 8174 normative language), engineer dual clean-room interoperable implementations with Wycheproof-style Known Answer Tests (KATs), audit peer specifications for canonical-encoding and downgrade flaws, and argue public-comment standardization hearings across NIST, IETF/IRTF CFRG, ETSI CYBER QSC, and ISO/IEC JTC 1/SC 27 governance models.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6S6` (`>= 85%` of practicum scope) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Standards-Body Governance & Institutional Mechanics):** Navigate the institutional processes, consensus rules, IPR/patent disclosure norms, and security-review lifecycles of IETF/IRTF CFRG (`RFC 2026`), NIST Cryptographic Technology Group (FIPS / SP / IR competitions), ETSI CYBER QSC, and ISO/IEC JTC 1/SC 27.
2. **ILO-2 (Normative Protocol & Primitive Specification Writing):** Author unambiguous, implementable cryptographic specifications in IETF Internet-Draft format using RFC 2119 / RFC 8174 normative requirements (`MUST`, `SHOULD`, `MUST NOT`), formal wire encodings (TLS presentation language / CDDL / ASN.1), explicit domain separation, and nothing-up-my-sleeve constant derivations.
3. **ILO-3 (Provable-Security vs. Real-World Oracle Auditing):** Bridge formal cryptographic security reductions (IND-CCA2, EUF-CMA, hybrid KEM combiner security) with Aumasson's model-vs-side-channel oracle gap—identifying canonical-encoding ambiguities, length-extension flaws, statistical-PRNG-test fallacies, downgrade traps, and KyberSlash-class constant-time division hazards.
4. **ILO-4 (Dual Clean-Room Interoperability & Adversarial KAT Engineering):** Build two independent clean-room reference implementations (e.g., constant-time Rust `no_std` and Python specification model) plus comprehensive positive and negative Known Answer Test (KAT) / Wycheproof-style edge-case vector suites proving zero behavioral divergence.
5. **ILO-5 (Post-Quantum Diversity, Hybrid Combiners & Crypto-Agility):** Analyze mathematical diversity and performance/bandwidth tradeoffs across lattice (`FIPS 203 ML-KEM`, `FIPS 204 ML-DSA`, `FIPS 206 FN-DSA`), code-based (`HQC` / `NIST IR 8545`), and stateless hash-based (`FIPS 205 SLH-DSA`) standards, designing crypto-agile hybrid protocol profiles aligned with `RFC 9794` and `NIST IR 8547`.
6. **ILO-6 (Public-Comment Advocacy, Export Compliance & Statutory Alignment):** Defend standardization proposals in simulated IETF Working Group Last Call and NIST Public Comment hearings while reconciling cryptographic standards with EU CRA essential requirements, NIS2 cryptographic baselines, and EU Dual-Use Reg. (EU) 2021/821 (Category 5 Part 2 public-domain / basic-research exclusions).

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-6` | Working Group Last Call Briefs + Weekly Critiques (`Litigate`) | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-2`, `ILO-4` | IETF Internet-Draft, Dual Reference Interop & KAT Suite (`Build`, `Defend`) | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-3`, `ILO-5` | Specification-Ambiguity Audit & Constant-Time Break (`Prove`, `Break`) + Viva | Cybersecurity Researcher, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisite (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies formal specification semantics, protocol state-machine analysis, and refinement verification required to write unambiguous cryptographic wire specs and formally check hybrid protocol invariants.

### Math-to-Metal & Cross-Track Links

`CHU-6S6` operationalizes **Math-to-Metal Traceability** across the most consequential boundary in applied cryptography—turning algebraic hardness proofs into globally interoperable bytes on the wire:

1. **Historical Competition Autopsies $\to$ Modern Parameter Hygiene (`NIST SP 800-90A Rev. 1` & `Aumasson 2024`):** Dissecting the Dual_EC_DRBG scandal (`Checkoway et al. 2014`), the SHA-3 Sponge competition (eliminating Merkle-Damgård length-extension vulnerabilities), and TLS 1.3's excision of RC4/CBC/SHA-1 (`RFC 8446`) proves why every constant, domain-separation string, and error-handling path in a student's Internet-Draft must be verifiably derived and resistant to unmodeled oracles.
2. **PQC Family Diversity $\to$ Bare-Metal Wire Budgets (`Grimes 2020`; `FIPS 203–205`; `NIST IR 8545`):** Comparing Roger Grimes's 2020 NIST Round 2 snapshot against the 2024–2026 finalized standards demonstrates why no single PQC family dominates across public-key size, ciphertext/signature size, RAM footprint, and CPU cycles—driving concrete engineering tradeoffs in hybrid `X25519+ML-KEM-768` TLS handshakes (middlebox MTU fragmentation) and code-based `HQC` / hash-based `SLH-DSA` fallbacks.
3. **Specification Precision $\to$ Constant-Time Disassembly (`Foundry`):** Every Internet-Draft written in `CHU-6S6` is paired with a Foundry constant-time verification harness (`objdump` division-instruction scan + Welch's $t$-test timing suite), ensuring that normative prose does not inadvertently force implementers into secret-dependent branches or `udiv`/`idiv` instructions (KyberSlash class).
4. **Cross-Track Anti-Silo Bridge (`Tracks A–F`):** Track B cryptographers gain real IETF/NIST drafting and consensus-building experience; Track C/D/E systems and formal-methods students audit wire encodings and constant-time execution; Track A/F specialists translate PQC transition milestones (`NIST IR 8547`), CycloneDX CBOMs, and EU CRA/Dual-Use legal boundaries into enforceable procurement and engineering standards.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S6` progresses from institutional governance and classic RFC autopsies through live Internet-Draft authoring, interop testing, and Working Group Last Call defense:

| Week | Seminar Topic & Standardization Theory | Foundry Drafting & Interop Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Global Crypto Standardization: IETF (`RFC 2026`), IRTF CFRG, NIST FIPS/SP/IR, ETSI QSC, ISO/IEC SC 27 & CHU Cross-Track Pool Rule | Configure `xml2rfc` / `kramdown-rfc` toolchain in Foundry; select semester Internet-Draft protocol profile & charter scope | Draft Charter & IPR Disclosure Note |
| 2 | When Standards Fail — Backdoors & Transparency: Dual_EC_DRBG (`Checkoway et al. 2014`), `NIST SP 800-90A Rev. 1` & Nothing-Up-My-Sleeve Derivations | Audit magic constants across NIST P-256, Curve25519 (`RFC 7748`), SHA-3/Keccak & ML-KEM; prove CSPRNG statistical-test fallacy (`Aumasson`) | Critique 1 (Transparency & PRNG Audit) |
| 3 | Classic Protocol Building Blocks vs. Modern Provable Security: Schneier (*Applied Cryptography*, 1996) Contrasted with `Aumasson` (2018/2024) | Trace how legacy unauthenticated modes and MAC-then-Encrypt failed in production, motivating misuse-resistant AEAD (`AES-GCM`, `ChaCha20-Poly1305`) | Critique 2 (Model-vs-Oracle Autopsy) |
| 4 | Modern IETF Gold Standards — `RFC 8446` (TLS 1.3) & `RFC 7748` (X25519/X448): Downgrade Defense, Cofactor Hygiene & State-Machine Rigor | Dissect TLS 1.3 downgrade sentinels and RFC 7748 contributory checks; draft normative wire grammar (Section 3–4 of student I-D) | Internet-Draft v0.1 (Wire Spec) |
| 5 | Composable Cryptography at IETF/CFRG: `RFC 9180` (HPKE) & `RFC 9380` (Hashing to Elliptic Curves) — Domain Separation & Cipher-Suite Agility | Specify formal domain-separation labels, KDF transcript bindings, and error-oracle-free rejection rules in student I-D | Internet-Draft v0.2 (Security Spec) |
| 6 | The 8-Year NIST PQC Gauntlet: Grimes (*Cryptography Apocalypse*, 2020 Round 2 Snapshot) $\to$ Finalized `FIPS 203` (ML-KEM), `FIPS 204` (ML-DSA) & `FIPS 205` (SLH-DSA) | Compare Round 2 candidates vs. finalized FIPS 203–205 encodings (including FIPS 203 input-validation / modulus checks) | Critique 3 (PQC Convergence Study) |
| 7 | Mathematical Diversity & Backup Standards: `NIST IR 8545` (`HQC` Code-Based KEM, March 2025) & forthcoming `FIPS 206` (`FN-DSA` / FALCON Constraints) | Analyze size, floating-point constant-time, and bandwidth tradeoffs across ML-KEM, HQC, ML-DSA, FN-DSA, and SLH-DSA; contrast PQC vs. QKD | Studio Checkpoint 1 (PQC Tradeoff Matrix) |
| 8 | Post-Quantum Traditional Hybrids: IETF PQUIP `RFC 9794` Terminology, Composite vs. Non-Composite Combiners & IND-CCA2 Preservation Proofs | Prove hybrid KEM combiner IND-CCA2 preservation (assuming either classical OR PQ KEM holds); finalize formal security considerations | Internet-Draft v0.3 + Combiner Proof (`Prove`) |
| 9 | Reference Implementations & Interop Engineering: Building Clean-Room Dual Implementations (Rust `no_std` + Python Spec Model) in Foundry | Implement the student I-D cleanly in two independent languages with zero shared code; cross-test bit-for-bit transcript agreement | Dual-Interop Milestone (`Build`) |
| 10 | Adversarial Known Answer Tests (KATs) & Wycheproof Design: Negative Test Vectors, Malformed Encodings & Boundary Edge Cases | Generate deterministic JSON/CBOR positive and negative KAT suites testing non-canonical encodings, invalid lengths, and zero-key inputs | Deterministic KAT Suite Release |
| 11 | Implementation Traps in Standards: Constant-Time Requirements, `KyberSlash` Division Leaks & Compiler Optimization Hazards | Run automated Foundry `objdump` `div`/`idiv` scans and `dudect`-style Welch's $t$-test (`|t| < 4.5`) across student Rust reference code | Studio Checkpoint 2 (Constant-Time Audit) |
| 12 | Migration, Crypto-Agility & CBOM Governance: `NIST IR 8547` (Post-2030 / Post-2035 Roadmap), CycloneDX CBOMs & Hybrid TLS Middlebox Hazards | Map enterprise HNDL migration urgency (Mosca's inequality) and emit a signed CycloneDX CBOM for the reference library | CBOM & Migration Profile Milestone |
| 13 | **Signature Lab Break Phase:** Specification-Ambiguity & Interop Break — Exploiting Ambiguous Prose, Missing Validation Checks & Timing Leaks | Audit a peer team's Internet-Draft and reference code; construct malformed inputs or alternative compliant readings that diverge or leak timing | Specification-Ambiguity & Break Dossier |
| 14 | **Signature Lab Defend Phase:** Issuing Normative Errata, Hardening Dual Interop & Sealing SLSA v1.2 Build L3 / Source L4 Vector Releases | Patch every specification ambiguity with RFC 2119/8174 MUST rules, achieve `100%` cross-implementation KAT parity & sign under SLSA v1.2 Build L3 / Source L4 | Hardened I-D v1.0 & Signed Interop Bundle |
| 15 | **Signature Lab Litigate Phase:** Simulated IETF Working Group Last Call (WGLC), NIST Public Comment Hearing & CRA / Dual-Use Compliance | Present I-D v1.0 before simulated CFRG/NIST chairs; resolve public-comment objections, IPR declarations, EU CRA CE alignment & EU 2021/821 screening | **WGLC & Public-Comment Hearing Dossier** |
| 16 | Standardization Practicum Symposium & Mock Individual Oral Defences: Live Spec Perturbation & Interop Debugging | Present finalized I-D and cross-team interop results; undergo timed Tier 0 chalkboard interrogation on security proofs and RFC semantics | Final Practicum Package + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = individual 30-minute Tier 0 Oral Defence on submitted Internet-Draft, security reductions, dual implementations, and WGLC hearing record.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6S6` is **The IETF Internet-Draft, Independent Interop & Specification Audit Crucible**, conducted entirely inside HeavenForge's **Foundry** (reproducible build nodes, HSM signing, formal verification and constant-time testing runners).

### Build

Each student (or cross-track pair) authors a complete, publication-structured **Cryptographic Specification & Interoperability Package** targeting a realistic 2027–2031 standardization gap—such as (a) a **Post-Quantum Traditional Hybrid HPKE Combiner Profile** (`X25519 + ML-KEM-768` or `X25519 + HQC-128` aligned with `RFC 9180` and `RFC 9794`), (b) a **Domain-Separated Hybrid Signature Envelope for CycloneDX CBOM / SLSA v1.2 Attestations** (`Ed25519 + ML-DSA-65` or `SLH-DSA`), or (c) a **Deterministic Key-Schedule & Downgrade-Resistant Handshake Profile** for constrained cyber-physical links:

1. **Normative IETF Internet-Draft (`xml2rfc` / RFC-style TXT & HTML):** Includes Abstract, RFC 2119/8174 Conventions, Formal Wire Grammar, Key Schedule & Domain-Separation Constants, Mandatory Input-Validation Rules, IANA Considerations, Security Considerations (covering side-channel, downgrade, and HNDL threats), and Test Vectors Appendix.
2. **Dual Clean-Room Reference Implementations:** One specification-clarity reference model in Python and one bare-metal constant-time implementation in Rust `no_std`, written cleanly against the normative draft without sharing internal helper libraries.
3. **Positive & Negative KAT Suite:** Deterministic JSON/CBOR test vectors covering valid handshakes, boundary inputs, non-canonical field/polynomial encodings, truncated ciphertexts, and malformed header lengths.

### Prove

Before submitting the Internet-Draft for adversarial peer review, teams deliver formal analytical and machine-checked verification artifacts:

1. **Hybrid Combiner & Transcript-Binding Proof:** Prove (in standard game-hopping reduction style, optionally aided by `ProVerif`/`Tamarin`/Lean lemmas from `CHU-502`) that the hybrid combiner preserves IND-CCA2 (for KEMs) or EUF-CMA (for signatures) so long as *at least one* constituent primitive (classical or post-quantum) remains unbroken, and that KDF transcript inclusion prevents cross-protocol key reuse.
2. **Nothing-Up-My-Sleeve Constant Derivation:** Provide a deterministic, auditable generation script showing how every domain separator, curve/matrix seed, or initial constant derives transparently from public hash inputs—ruling out Dual_EC_DRBG-class opaque parameter insertion.
3. **Specification-to-Code Conformance & Constant-Time Proof:** Verify `100%` byte-for-byte agreement between Python and Rust implementations across all KAT vectors, zero secret-dependent `div`/`idiv` instructions in Rust `objdump` disassembly (defeating KyberSlash), and statistical timing invariance (`|t| < 4.5` on Welch's $t$-test across 100k Foundry traces).

### Break

In Week 13, teams swap Internet-Drafts and reference implementations to act as adversarial cryptographers and hostile conformant implementers:

1. **Specification-Ambiguity Divergence Attack:** Read the peer team's Internet-Draft literally and construct a second implementation that strictly obeys every normative `MUST` sentence in the text yet fails to interoperate—or silently weakens security—due to underspecified byte ordering, padding, canonical modulus reduction, or ambiguous error-handling semantics.
2. **Oracle & Malformed-Input Fault Injection:** Feed non-canonical encodings (e.g., unreduced ML-KEM coefficients $\ge q = 3329$, non-canonical Curve25519 $u$-coordinates, low-order torsion points, or malleable hybrid signature components) into the peer's reference code to trigger crashes, silent acceptance, or distinguishable error messages (Aumasson's model-vs-oracle break).
3. **Downgrade & Combiner-Stripping Probe:** Attempt to strip or reorder constituent ciphertexts/signatures inside a hybrid envelope to verify whether the specification's KDF transcript binds algorithm identifiers strongly enough to prevent mix-and-match attacks.
4. **Constant-Time & Compiler-Regression Audit:** Compile the peer's Rust implementation under multiple optimization profiles and scan disassembly and timing histograms for variable-time division, secret-indexed lookup tables, or short-circuit tag comparisons.

### Defend

Teams resolve every ticket surfaced during Week 13 through disciplined standards-engineering remediation:

- **Normative Errata & Hardened Wire Grammar:** Tighten all ambiguous prose into explicit `RFC 2119`/`8174` `MUST`/`MUST NOT` invariants, specify exact constant-time rejection behavior (implicit rejection for KEMs where appropriate, uniform error codes), and enforce strict canonical-encoding checks on every input boundary.
- **Zero-Divergence Interop & Expanded Negative KATs:** Add every Break-phase adversarial payload to the negative KAT suite so future third-party implementers automatically test against those failure modes, achieving `100%` pass parity across both implementations and `|t| < 4.5` constant-time verification.
- **SLSA v1.2 Build L3 & Source L4 Archival Release:** Build and sign the finalized Internet-Draft bundle, dual reference crates, KAT JSON manifests, and CycloneDX CBOM inside Foundry's isolated runners with **SLSA v1.2 Build L3** provenance, **Source L3** continuous branch controls, and **Source L4** mandatory two-party cryptographic review.

### Litigate

In Week 15, teams defend their finalized Internet-Draft v1.0 in a simulated **IETF Working Group Last Call (WGLC) & NIST Public Comment Hearing** chaired by faculty acting as CFRG / NIST / ETSI reviewers:

- **Technical Consensus & Public-Comment Resolution:** Respond systematically on the record to formal written public comments—defending algorithm choice (`ML-KEM`/`HQC`/`SLH-DSA`), bandwidth/MTU impact on middleboxes, patent/IPR non-encumbrance declarations (IETF Note Well), and `NIST IR 8547` deprecation timelines.
- **European Statutory Alignment (`CRA`, `NIS2`, `EUCC`):** Demonstrate how adopting standardized, verified PQC/hybrid profiles satisfies **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** state-of-the-art cryptographic requirements (CE conformity December 11, 2027), **NIS2 / NL Cbw** (August 15, 2026) encryption baselines, and **EUCC** high-assurance evaluation criteria.
- **Export Control & Dual-Use Legal Screening (`EU 2021/821`):** Document compliance with **EU Dual-Use Regulation (EU) 2021/821** (Category 5 Part 2 Information Security controls, Annex I replaced November 20, 2026), explicitly establishing public-domain / open-source standardization publication criteria so international standards collaboration remains legally compliant.

---

## Assessment & Rubric

`CHU-6S6` grades specification precision, cryptographic proof soundness, clean-room engineering, and public-review professionalism. Consistent with CHU's institutional oral-assessment capacity model (`62.7 examiner-hours/year` across `67` examiners at steady state for `800` students), every candidate defends their Internet-Draft and implementations individually in a 30-minute Tier 0 viva. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **IETF Internet-Draft, Dual Reference Interop & KAT Suite** | `40%` | Normative I-D v1.0, Python + constant-time Rust `no_std` interop (`Build`, `Prove`, `Defend`), KATs, CBOM & SLSA v1.2 Build L3 / Source L4 release | `>= 70%` |
| **Specification-Ambiguity Audit & Constant-Time Break Dossier** | `25%` | Peer I-D divergence proof, malformed-input / oracle testing & disassembly/timing audit (`Break`) | `>= 65%` |
| **Individual Tier 0 Oral Defence** | `20%` | 30-minute air-gapped chalkboard & code viva interrogating security proofs, FIPS/RFC semantics & live spec perturbation | `>= 70%` |
| **Working Group Last Call Briefs & Weekly RFC/FIPS Critiques** | `15%` | Weekly pre-seminar standards critiques + simulated WGLC / NIST public-comment hearing defense (`Litigate`) | Formative + `15%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; satisfies Cross-Track Seminar Pool credit | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Normative Specification & Proof Rigor** | Unambiguous `RFC 2119/8174` I-D with airtight wire grammar, verifiable nothing-up-my-sleeve constants & sound hybrid IND-CCA2/EUF-CMA reduction | Clear, implementable draft with valid security considerations; minor editorial ambiguity or boundary edge-case omission | Prose-heavy draft leaving byte ordering, canonical validation, or error handling open to conflicting interpretations | Broken cryptographic composition, unverified custom primitives, or contradictory wire formats |
| **Dual Interop, KATs & Constant-Time Code** | `100%` Python/Rust bit-for-bit parity, rich negative KATs, zero `div`/secret branches in `objdump`, passes `|t| < 4.5` & SLSA v1.2 Build L3 / Source L4 | Both implementations pass positive/negative vectors and avoid obvious timing leaks; minor coverage gap in negative edge cases | Single working implementation or unverified timing behavior with thin test vectors | Non-interoperable builds, variable-time secret branches left unpatched, or failing KATs |
| **Adversarial Spec Audit & WGLC Defense** | Exposes genuine spec ambiguity or oracle bug in peer draft; resolves public comments crisply with accurate IPR, CRA & EU 2021/821 screening | Thorough peer spec review identifying concrete edge cases and structured WGLC responses | Surface-level typo editing missing cryptographic encoding, downgrade, or timing hazards | Unconstructive critique or inaccurate legal/standards governance statements |
| **Tier 0 Oral Defence & Authorship** | Derives hybrid combiner security, explains Dual_EC/KyberSlash/FIPS 203–205 nuances fluently & resolves live spec perturbations on the chalkboard | Accurately defends own draft, proofs, and Rust code with minor prompting | Confuses RFC 9794 hybrid terms, FIPS status, or canonical-validation requirements | Cannot explain own submitted wire spec or cryptographic code |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Individual Oral Defence**, examiners select and perturb questions from the following 10-item bank:

1. **Dual_EC_DRBG & Nothing-Up-My-Sleeve Standards Governance:** *Explain the exact mathematical mechanism of the Dual_EC_DRBG trapdoor analyzed by Checkoway et al. (USENIX Security 2014) and why NIST removed it in SP 800-90A Rev. 1 (2015). What verifiable property must every constant in your Internet-Draft satisfy to prevent an analogous suspicion?*
   - *Expected Mastery:* Derives $P = e Q$ discrete-log trapdoor allowing internal state recovery from raw output bytes; specifies verifiable hash-derived constants (e.g., SHAKE256/SHA-256 expansion of short public ASCII strings) with reproducible generation scripts.
2. **Why Statistical Test Suites Cannot Certify CSPRNGs (`Aumasson`):** *Suppose a vendor claims their custom random generator is standards-compliant because its output passes `100%` of NIST SP 800-22 and Dieharder statistical tests. Give a one-line cryptographic counterexample disproving that claim.*
   - *Expected Mastery:* Cites AES-CTR encrypted with an all-zero key (or fixed-seed SHA-256 counter): statistically indistinguishable from uniform randomness to every NIST SP 800-22 test yet completely predictable to any attacker knowing the fixed key/seed.
3. **FIPS 203–205, HQC (`NIST IR 8545`) & Mathematical Diversity:** *Summarize the exact standardization status as of December 2026 of FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), HQC (`NIST IR 8545`), and FIPS 206 (FN-DSA). Why did NIST select HQC in March 2025 despite already finalizing ML-KEM in August 2024?*
   - *Expected Mastery:* States finalized status of FIPS 203/204/205 (August 13, 2024), HQC selection (March 11, 2025; draft in progress), and FN-DSA forthcoming / in-development status; explains hedging against catastrophic lattice cryptanalysis via independent error-correcting code hardness assumptions (`HQC`) alongside hash-based signature diversity (`SLH-DSA`).
4. **RFC 9794 Hybrid Terminology & IND-CCA2 Combiner Proof:** *Why did IETF PQUIP publish RFC 9794? Sketch on the chalkboard a secure hybrid KEM combiner (combining X25519 and ML-KEM-768) and prove why simply XORing the two shared secrets without hashing the ciphertexts and public keys fails IND-CCA2.*
   - *Expected Mastery:* Explains standardization ambiguity prevention (`PQ/T hybrid`, composite vs. non-composite); demonstrates ciphertext-malleability attack against raw XOR and derives KDF binding $K = \mathrm{KDF}(k_1 \| k_2 \| ct_1 \| ct_2 \| pk_1 \| pk_2 \| \text{label})$.
5. **Canonical Encoding & Input-Validation Oracles:** *In FIPS 203 (ML-KEM), why does the standard mandate strict modulus validation checking that every 12-bit decoded encapsulation-key coefficient satisfies $c_i < 3329$? What breaks in interoperability or security if one implementation checks this and another silently reduces modulo `3329`?*
   - *Expected Mastery:* Explains cross-implementation divergence, malleable public keys, and invalid-input oracle risks; emphasizes normative `RFC 2119 MUST` rejection semantics and negative KAT vectors.
6. **KyberSlash & Normative Constant-Time Specifications:** *Explain how the KyberSlash vulnerability arose in reference post-quantum code even without secret-dependent `if` statements. How should a cryptographic standard (and its reference implementation) address constant-time execution without being tied to one CPU ISA?*
   - *Expected Mastery:* Traces compiler emission of variable-time `udiv`/`idiv` instructions on secret-derived operands during compression/decoding; prescribes Barrett multiply-shift formulas in normative pseudocode, explicit Security Considerations guidance, and automated `objdump`/Welch-$t$ CI checks.
7. **PQC vs. QKD Architectural Reality (`Grimes 2020`):** *A telecom executive proposes skipping FIPS 203/204 software migration in favor of purchasing Quantum Key Distribution (QKD) hardware links. Give three rigorous technical and standardization reasons why QKD cannot replace classical binary PQC across the global internet.*
   - *Expected Mastery:* Cites (1) QKD still requires classical authenticated channels (hence PQC signatures to stop MitM!), (2) dedicated optical/satellite distance and trusted-repeater physical constraints, and (3) inability to authenticate software updates, code signing, or general end-to-end internet TLS/PKI sessions.
8. **Merkle-Damgård vs. Sponge Construction Lessons:** *Explain how the SHA-3 (Keccak) competition eliminated length-extension attacks inherent to Merkle-Damgård hashes (`SHA-256`) via hidden sponge capacity $c$, and explain how `RFC 9180` (HPKE) uses explicit domain separation to prevent cross-context confusion.*
   - *Expected Mastery:* Contrasts exposed internal chaining state in Merkle-Damgård against absorbing/squeezing with hidden capacity $c$; details HPKE `LabeledExtract` / `LabeledExpand` suite-ID binding.
9. **EU Dual-Use Reg. (EU) 2021/821 & Open Cryptographic Standards:** *When a European research team publishes a new post-quantum Internet-Draft and open-source Rust reference implementation to IETF CFRG, why does Category 5 Part 2 of EU Dual-Use Regulation (EU) 2021/821 (Annex I replaced November 20, 2026) require careful legal review—and which statutory notes/exclusions protect open standardization?*
   - *Expected Mastery:* Identifies cryptography export controls under Cat. 5 Part 2 and Intangible Technology Transfers; explains the Public Domain / General Software Note and Basic Scientific Research exclusions while noting that private pre-publication non-public transfers to restricted destinations can trigger licensing duties.
10. **Live Specification & Code Perturbation:** *Examiner edits one line of the student's Internet-Draft KDF transcript (dropping the algorithm suite identifier) or alters one boundary check in the Rust reference crate: "Construct the exact cross-protocol downgrade or non-canonical input attack that breaks this modified draft."*
    - *Expected Mastery:* Immediately constructs concrete conflicting transcript or malformed byte sequence demonstrating break, confirming complete command of both the formal draft and bare-metal code.

---

## AI Policy

`CHU-6S6` enforces a **Tier 0/1 Hybrid Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly mandatory for all **cryptographic security reductions** (`Prove`), nothing-up-my-sleeve mathematical derivations, simulated WGLC oral arguments, and the **Individual Oral Defence** inside RF-shielded Tier 0 halls. Consistent with VeriContest v2 (`arXiv:2605.08553v2`, `1,006` problems: `97.51%` nl2code vs. `57.16%` SpecGen, `13.82%` ProofGen, and `6.76%` end-to-end), no student may outsource formal cryptographic reductions or normative `MUST` security invariants to an LLM.
- **Tier 1 (Force-Multiplier Orchestration with Audit Log):** Permitted for `xml2rfc` markup formatting, JSON/CBOR KAT test-harness scaffolding, and comparative benchmark plotting (`Build`/`Defend`), subject to signed Git commits, immutable prompt/agent audit logs, and deterministic dual-implementation + `objdump`/Welch-$t$ verification by the human author.
- **EU AI Act Safeguards:** Zero emotion-recognition monitoring is permitted (**EU AI Act Art. 5**). Any optional formative practice-viva tool adheres strictly to **EU AI Act (Reg. (EU) 2024/1689)** as amended by the **Digital Omnibus on AI (Reg. (EU) 2026/1744)**: **Art. 50** upfront disclosure (active August 2, 2026), **Art. 50(2)** provenance marking (active December 2, 2026), human-only final grading, and **Annex III** conformity prior to **December 2, 2027** (with **Annex I** product-embedded conformity due **August 2, 2028**).

---

## Safety & Dual-Use Scope

Cryptographic standardization is a foundational public good with well-defined export-control and disclosure dimensions:

- **Offline Foundry Verification & Synthetic Profiles Only:** All specification-ambiguity attacks, malformed-input fuzzing, and constant-time timing histograms execute strictly inside air-gapped **Foundry** runners against student-authored reference implementations—never against production TLS servers, live PKI CAs, or third-party commercial hardware security modules.
- **Defender-Framed Standards Hardening:** Any vulnerability class studied (Dual_EC_DRBG, KyberSlash, padding oracles, downgrade attacks) is analyzed solely to design backdoor-resistant, constant-time, interoperable standards and negative KAT test suites.
- **Export Control & Coordinated Disclosure:** All practicum artifacts comply with the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Category 5 Part 2 cryptography rules and Annex I replaced November 20, 2026; ensuring strict adherence to public-domain and basic-research boundaries), and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** if interop testing ever reveals a bug in an upstream open-source cryptographic library.

---

## Readings & Resources

### Authoritative NIST & IETF/IRTF Cryptographic Standards
1. **National Institute of Standards and Technology (NIST)**, *FIPS 203 (ML-KEM)*, *FIPS 204 (ML-DSA)*, and *FIPS 205 (SLH-DSA)* (Finalized August 13, 2024) — [https://csrc.nist.gov/projects/post-quantum-cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography).
2. **National Institute of Standards and Technology (NIST)**, *NIST IR 8545: Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process* (March 11, 2025; HQC selection) — [https://csrc.nist.gov/pubs/ir/8545/final](https://csrc.nist.gov/pubs/ir/8545/final).
3. **National Institute of Standards and Technology (NIST)**, *NIST IR 8547: Transition to Post-Quantum Cryptography Standards* (Final, October 2026; post-2030 deprecation and post-2035 disallowance roadmap) — [https://csrc.nist.gov/pubs/ir/8547/final](https://csrc.nist.gov/pubs/ir/8547/final).
4. **National Institute of Standards and Technology (NIST)**, *NIST SP 800-90A Revision 1: Recommendation for Random Number Generation Using Deterministic Random Bit Generators* (June 2015; formal removal of Dual_EC_DRBG) — [https://doi.org/10.6028/NIST.SP.800-90Ar1](https://doi.org/10.6028/NIST.SP.800-90Ar1).
5. **S. Bradner**, *RFC 2026: The Internet Standards Process — Revision 3* (IETF BCP 9, October 1996) — [https://www.rfc-editor.org/rfc/rfc2026](https://www.rfc-editor.org/rfc/rfc2026).
6. **A. Langley, M. Hamburg, and S. Turner**, *RFC 7748: Elliptic Curves for Security (X25519 and X448)* (IETF, January 2016) — [https://www.rfc-editor.org/rfc/rfc7748](https://www.rfc-editor.org/rfc/rfc7748).
7. **E. Rescorla**, *RFC 8446: The Transport Layer Security (TLS) Protocol Version 1.3* (IETF, August 2018; obsoleted by **RFC 9846**) — [https://www.rfc-editor.org/rfc/rfc8446](https://www.rfc-editor.org/rfc/rfc8446).
8. **R. Barnes, K. Bhargavan, B. Lipp, and C. Wood**, *RFC 9180: Hybrid Public Key Encryption (HPKE)* (IRTF CFRG, February 2022) — [https://www.rfc-editor.org/rfc/rfc9180](https://www.rfc-editor.org/rfc/rfc9180).
9. **A. Faz-Hernandez, S. Scott, N. Sullivan, R. S. Wahby, and C. A. Wood**, *RFC 9380: Hashing to Elliptic Curves* (IRTF CFRG, August 2023) — [https://www.rfc-editor.org/rfc/rfc9380](https://www.rfc-editor.org/rfc/rfc9380).
10. **F. Driscoll, M. Parsons, and B. Hale**, *RFC 9794: Terminology for Post-Quantum Traditional Hybrid Schemes* (IETF PQUIP Working Group, June 2025) — [https://www.rfc-editor.org/rfc/rfc9794](https://www.rfc-editor.org/rfc/rfc9794).

### Peer-Reviewed Standardization & Implementation Security Papers
11. **Stephen Checkoway, Ruben Niederhagen, Adam Everspaugh, Matthew Green, Tanja Lange, Thomas Ristenpart, Daniel J. Bernstein, Jake Maskiewicz, Hovav Shacham, and Matthew Fredrikson**, *On the Practical Exploitability of Dual EC in TLS Implementations*, Proceedings of the 23rd USENIX Security Symposium (2014), pp. 319–335 — [https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/checkoway](https://www.usenix.org/conference/usenixsecurity14/technical-sessions/presentation/checkoway).
12. **Daniel J. Bernstein, Karthikeyan Bhargavan, Matthias J. Kannwischer et al.**, *KyberSlash: Exploiting Secret-Dependent Division Timings in Kyber Implementations* — [https://kyberslash.cr.yp.to/](https://kyberslash.cr.yp.to/).

### Cryptographic Engineering & PQC Migration Monographs
13. **Jean-Philippe Aumasson**, *Serious Cryptography: A Practical Introduction to Modern Encryption* (1st ed. 2018; 2nd ed. 2024), No Starch Press — Model-vs-side-channel oracle failures, CSPRNG statistical-test fallacy, Merkle-Damgård vs. Sponge lessons, TLS deprecation history, and post-quantum/ZKP engineering invariants.
14. **Roger A. Grimes**, *Cryptography Apocalypse: Preparing for the Day When Quantum Computing Breaks Today's Crypto*, John Wiley & Sons (2020) — Harvest-Now-Decrypt-Later urgency, root code-signing forgery risk, Round 2 PQC historical baseline, PQC vs. QKD architectural distinction, and crypto-agility migration planning.
15. **Bruce Schneier**, *Applied Cryptography: Protocols, Algorithms, and Source Code in C* (2nd ed.), John Wiley & Sons (1996) — Historical protocol building blocks critically juxtaposed against modern provable-security and PQC standardization norms.

### Provenance & Regulatory Baselines
16. **OpenSSF / SLSA Specification**, *SLSA v1.2 Build Track (`L0–L3`) and Source Track (`L1–L4`: Source L3 Continuous Technical Controls & Source L4 Two-Party Review)* (Approved November 2025) and **European Parliament and Council**, *Regulation (EU) 2024/2847 (CRA)* & *Regulation (EU) 2021/821 (EU Dual-Use, Annex I replaced November 20, 2026)*.

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6S6` (`volatile_pct: 15`, strictly `<= 18%`) tracks live NIST, IETF/CFRG, ETSI, and ISO standardization milestones verified as of **`2026-12-29`**:

- **NIST PQC Pipeline Status (`2026-12-29`):** Finalized **FIPS 203 (ML-KEM)**, **FIPS 204 (ML-DSA)**, and **FIPS 205 (SLH-DSA)** (August 13, 2024); **HQC** selected as code-based backup KEM on March 11, 2025 (`NIST IR 8545`, draft standard in development, expected finalization 2027 per secondary tracking); **FIPS 206 (FN-DSA / FALCON)** forthcoming / in development (no published IPD draft or final as of December 29, 2026); **NIST IR 8547** (**Final, October 2026**) transition targets (deprecate 112-bit / quantum-vulnerable public-key cryptography post-2030, disallow post-2035; `ML-KEM-768` default parameter recommendation per **FIPS 203 §8**).
- **IETF Hybrid & Protocol-Integration Watchlist:** Tracks **RFC 9794** PQ/T hybrid terminology, active TLS 1.3 (`X25519MLKEM768` middlebox deployment hazards), HPKE (`RFC 9180`), and SSH/LAMPS PQC draft revisions, alongside **KyberSlash**-class compiler constant-time regression checks.
- **Provenance & European Compliance Alignment:** Seals student KAT releases and CycloneDX CBOMs under **SLSA v1.2 Build L3 + Source L3 / Source L4 (Two-party review)** and tracks **EU CRA** CE conformity (**December 11, 2027**), **NL Cbw/NIS2** (August 15, 2026), and **EU Dual-Use Reg. (EU) 2021/821** (Annex I replaced November 20, 2026).

---

## Diagrams

### Cryptographic Standardization Lifecycle & Governance Pipeline

```mermaid
flowchart LR
    ACAD["Academic Proposal<br/>(Hardness + Security Proof)"] --> OPEN["Public Vetting<br/>(NIST / IRTF CFRG / ETSI)<br/>Nothing-Up-My-Sleeve Audit"]
    OPEN --> SPEC["Normative Internet-Draft<br/>RFC 2119/8174 MUST Rules<br/>+ Formal Wire Grammar"]
    SPEC --> INTEROP["Dual Clean-Room Interop<br/>(Python + Constant-Time Rust)<br/>+ Positive / Negative KATs"]
    INTEROP --> AUDIT{"Zero Divergence &<br/>|t| < 4.5 Timing?"}
    AUDIT -- "Defect Found" --> SPEC
    AUDIT -- "Verified" --> PUB["WGLC / FIPS Publication<br/>+ SLSA v1.2 Build L3 / Source L4"]
    PUB --> MIG["CBOM Inventory &<br/>NIST IR 8547 Migration"]
```

### Dual-Implementation Interoperability & Specification-Ambiguity Breaking Pipeline

```mermaid
flowchart TB
    ID["Peer Internet-Draft<br/>(Wire Spec + KDF Transcript)"] --> IMPL1["Reference Impl A<br/>(Python Spec Model)"]
    ID --> IMPL2["Reference Impl B<br/>(Rust no_std Constant-Time)"]
    ID --> HOSTILE["Adversarial Conformant Impl C<br/>(Exploits Prose Ambiguity)"]

    IMPL1 --> DIFF["Foundry Differential Harness<br/>(Positive & Malformed KATs)"]
    IMPL2 --> DIFF
    HOSTILE --> DIFF

    IMPL2 --> CT["objdump div/idiv Scan<br/>+ 100k-Trace Welch t-Test"]

    DIFF --> ERR["Normative RFC 2119 Errata<br/>& Expanded Negative KATs"]
    CT --> ERR
    ERR --> WGLC["Simulated WGLC Hearing<br/>(IPR · CRA · EU 2021/821)"]
```
