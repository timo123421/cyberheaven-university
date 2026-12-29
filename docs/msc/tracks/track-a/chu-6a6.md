---
code: "CHU-6A6"
title: "Autonomous Patch Verification"
program: "msc"
semester: 2
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Foundry"
prerequisites:
  - "CHU-502"
  - "CHU-6A1"
  - "CHU-6A2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Five-Phase Formal Patch Verification Pipeline Lab": 45
  "Differential Equivalence & Proof-Carrying Patch Paper": 20
  "Tier 0 Oral Defence & Live Soundness Audit": 25
  "Weekly SMT, Alive2 & Verus Verification Studios": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6a6.webp"
last_verified: "2026-12-29"
---

# `CHU-6A6`: Autonomous Patch Verification

![CHU-6A6 Autonomous Patch Verification](../../../assets/images/courses/chu-6a6.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 2 | `MSC-A` | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited Force-Multiplier) | Prometheus, Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Finding a vulnerability automatically is only half the engineering problem; **proving that an autonomously synthesized patch genuinely eliminates the entire vulnerability class without breaking valid functionality or introducing a secondary regression** is the decisive bottleneck of 2026–2035 cybersecurity. Empirical data from the August 2025 **DARPA AI Cyber Challenge (AIxCC)** finals makes this bottleneck unmistakable: autonomous CRSs discovered `54 of 63` synthetic vulnerabilities (`86%`) but produced accepted, regression-free patches for only `43 of 63` (`68%`), and patched `11` of the `18` real-world vulnerabilities discovered. Even more starkly, **VeriContest** (Xie et al., arXiv:2605.08553v2, May 2026; `1,006` Rust + `Verus` problems) demonstrated that the strongest of ten evaluated frontier models reaches `97.51%` `pass@1` on natural-language-to-code generation (`CodeGen`) yet plunges to `57.16%` on formal specification generation (`SpecGen`), `13.82%` on machine-checked proof generation (`ProofGen`), and just `6.76%` end-to-end.

In production engineering, an unverified AI-generated patch is a high-velocity reliability and liability hazard. Plausible-but-incorrect patches frequently overfit to a single Proof-of-Vulnerability (PoV) input (blocking one crash byte pattern while leaving adjacent inputs vulnerable), silently truncate legitimate protocol traffic, introduce integer sign bugs or race conditions (echoing the first mainline Linux Rust concurrency vulnerability, `CVE-2025-68260`, in `rust_binder`), or rely on undefined behavior that an optimizing compiler silently discards. Meanwhile, `64%` of cybersecurity practitioners in the **ISC2 2026 Workforce Study** report being held personally accountable when AI recommendations fail, and **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** security-update obligations place strict legal scrutiny on defective patches shipped to European infrastructure.

`CHU-6A6` closes the Track A autonomous defense loop by uniting **autonomous CRS patch synthesis** (`CHU-6A2`) and **hybrid symbolic exploration** (`CHU-6A1`) with **zero-trust formal verification** (`CHU-502`). Operating across **Prometheus** and the **Formal Verification & Reproducible Build Foundry**, graduate students architect **proof-carrying autonomous patch verification pipelines** combining differential symbolic execution, bounded LLVM IR translation validation (`Alive2`), Rust SMT verification (`Verus`), interactive proof kernels (`Rocq 9.3.0` / `Lean 4`), differential fuzzing, and **SLSA v1.2 Build L3 / Source L4 (Two-party review)** release gates.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6A6` (`>= 85%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Semantic Patch Correctness & Equivalence Formalization):** Define formal patch soundness criteria separating `(a)` vulnerability-class elimination (all inputs in the fault domain become safe), `(b)` non-regression / semantic preservation on the legitimate input domain ($P'(x) \equiv P(x)$ for all $x \notin \mathcal{D}_{\text{vuln}}$), and `(c)` absence of newly introduced undefined behavior or resource exhaustion.
2. **ILO-2 (Differential Symbolic Execution & Bounded Equivalence Checking):** Implement relational verification and differential symbolic execution comparing pre-patch ($P$) and post-patch ($P'$) control-flow graphs to automatically localize semantic divergence, detect PoV overfitting, and prove behavioral equivalence on unaffected execution paths.
3. **ILO-3 (Compiler-Aware & Undefined-Behavior Soundness (`Alive2` / LLVM IR)):** Verify that C/C++ security patches survive aggressive compiler optimization passes (`-O2`/`-O3`) without being eliminated as dead code via signed-overflow or pointer-aliasing undefined behavior, applying bounded LLVM IR translation validation (`Alive2` methodology).
4. **ILO-4 (SMT-Automated & Machine-Checked Proof-Carrying Patches (`Verus`, `Lean 4`, `Rocq 9.3.0`)):** Construct hybrid Tier 1 agentic synthesis loops that pair LLM patch/invariant generation with zero-trust deterministic verification backends (`Verus` for systems Rust, `Rocq 9.3.0` / `Lean 4` for critical protocol parsers), guaranteeing that every accepted patch carries a machine-checkable proof certificate with zero unchecked proof stubs.
5. **ILO-5 (Differential Neighborhood Fuzzing & Concurrency Regression Validation):** Complement formal bounded proofs with targeted differential fuzzing (`LibAFL`), mutation testing around patched basic blocks, and thread-sanitizer / concurrency stress validation to catch subtle functional, performance, and liveness regressions.
6. **ILO-6 (Cryptographic Release Assurance & Statutory Update Governance):** Package verified patches into reproducible Nix/Foundry bundles carrying **SLSA v1.2 Build L3** build provenance, machine-checked proof logs, concise human-reviewable diff rationales supporting **SLSA v1.2 Source L4 (Two-party review)**, and **EU CRA Art. 14 / Art. 24(3)** security-update disclosures.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Differential Equivalence Paper + Signature Lab (`Build`, `Prove`) | Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Five-Phase Patch Verification Lab (`Build`, `Prove`, `Defend`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Signature Lab (`Break`, `Defend`) + Weekly Verification Studios | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-6` | Signature Lab (`Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies Hoare logic, separation logic, weakest preconditions, SMT solver semantics, and foundational interactive proof skills (`Verus`, `Lean 4`, `Rocq 9.3.0`).
- **`CHU-6A1` (Advanced Fuzzing & Symbolic Execution, Semester 1):** Supplies `LibAFL`, sanitizer instrumentation, LLVM IR passes, and symbolic/concolic path constraints used in differential patch testing and equivalence checking.
- **`CHU-6A2` (Multi-Agent CRS Architecture, Semester 1):** Supplies the multi-agent CRS patch-synthesis producer (`Aegis-CRS`) whose untrusted candidate diffs are formally gated in `CHU-6A6`.

### Math-to-Metal Traceability Chain

`CHU-6A6` connects relational program logic and compiler semantics directly to machine-checked release pipelines in the **Foundry**:

1. **Relational Hoare Logic & Simulation Diagrams $\to$ Differential Patch Verification:** Expressing patch non-regression as a relational triple $\{ \phi_{\text{safe}}(x) \}\; P(x) \sim P'(x) \;\{ \text{out}_P = \text{out}_{P'} \}$ directly maps abstract refinement theory (CompCert / simulation proofs) to automated SMT product-program equivalence checks over pre- and post-patch functions.
2. **LLVM Poison/Undef Semantics (`Alive2`) $\to$ Compiler-Preserved Security Checks:** Reasoning rigorously about LLVM `nsw`/`nuw` flags and undefined behavior ensures that a bounds check added by an autonomous agent is mathematically preserved down to emitted x86-64/ARM64 assembly rather than optimized away under `-O2`.
3. **Linear Ghost Types (`Verus`) & Small Trusted Proof Kernels (`Rocq 9.3.0`/`Lean 4`) $\to$ Zero-Trust Agentic Assurance:** Even when a stochastic Prometheus LLM synthesizes both the Rust patch and candidate loop invariants, soundness depends *strictly* on the small deterministic verification kernel—turning untrusted AI search into mathematically certified artifacts.
4. **Four-Signal Triage, Assume-Breach Re-Testing & `SLSA v1.2` (`Wolffenbuttel`, 2026) $\to$ Production Deployment Integrity:** Prioritizing patch verification workloads using four-signal triage (`CVSS v4.0 + EPSS + CISA KEV + SSVC`), validating merged fixes via post-patch assume-breach re-testing loops in CI/CD, and binding verified source revisions and proof-checker digests under **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** guarantees that the artifact deployed in production matches the exact code verified in the Foundry.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 semester calendar (**18–20 weeks**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6A6` moves from formal patch-correctness definitions through differential symbolic equivalence, LLVM soundness, `Verus`/`Rocq 9.3.0` proof-carrying loops, and adversarial patch-gate stress testing:

| Week | Module Topic & Theoretical Foundations | Prometheus / Foundry Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Broken Automated Patches: AIxCC `54/63` vs. `43/63` Gap, PoV Overfitting, Functional Regressions & Incomplete Fixes | Analyze 12 real-world and synthetic defective security patches (C/Rust/Java); categorize failure modes against formal soundness criteria | Patch Failure Taxonomy Report |
| 2 | Formal Patch Soundness & Relational Verification: Safety Domain vs. Benign Domain, Refinement & Product Programs | Formulate relational safety and non-regression specifications for a synthetic binary frame parser in C and Rust | Weekly Studio 1 (Relational Spec Encoding) |
| 3 | Differential Symbolic Execution (DiSE): Impacted-Path Slicing, Symbolic Delta Computation & Counterexample Synthesis | Implement differential symbolic equivalence checker comparing pre-patch $P$ and post-patch $P'$ on small C functions using SMT (`QF_ABV`) | Signature Lab Milestone 1 (Differential SMT Checker) |
| 4 | Detecting PoV Overfitting Automatically: Generalizing Crash Predicates, Neighborhood Symbolic Exploration & Input-Domain Coverage | Build automated overfitting detector that synthesizes sibling crash inputs bypassing naive constant-equality patches | Weekly Studio 2 (Overfitting Counterexample Generator) |
| 5 | Compiler Soundness & Undefined Behavior in C/C++ Patches: Signed Overflow, Pointer Provenance, Strict Aliasing & Dead-Check Elimination | Demonstrate how `-O2` silently removes a naive signed-integer overflow check; inspect LLVM IR before and after `instcombine` | Weekly Studio 3 (UB Check-Elimination Case Study) |
| 6 | Bounded LLVM IR Translation Validation (`Alive2` Paradigm): `poison`/`undef` Refinement & Automated Pass Verification | Integrate `Alive2`-style LLVM IR refinement checking into the Foundry patch pipeline to confirm optimization preserves security checks | Signature Lab Milestone 2 (LLVM Soundness Gate) |
| 7 | Verified Systems Rust with `Verus`: Linear Ghost Types, Pre-/Post-Conditions, Ownership Invariants & SMT Automation | Write and verify memory-safe, panic-free bounds and parser invariants for a synthetic Rust protocol module using `Verus` | Weekly Studio 4 (`Verus` Invariant Verification) |
| 8 | Interactive Proof Kernels (`Rocq 9.3.0` & `Lean 4`) as Zero-Trust Oracles: Small TCBs, Proof Certificates & Zero Stub Tolerance | Encode and verify a critical state-machine transition invariant in `Rocq 9.3.0` / `Lean 4` inside the air-gapped Foundry proof server | Mid-Term Verification Audit (Formative) |
| 9 | Agentic Proof-Carrying Patch Loops (`VeriContest` / `Rust-Prover` Insights): Error-Guided Invariant Repair & Counterexample Feedback | Connect Prometheus local LLM patch/spec synthesizer to deterministic `Verus` and SMT checkers in a bounded feedback loop | Signature Lab Milestone 3 (Agentic Proof Loop) |
| 10 | Concurrency, Memory-Ordering & Race-Condition Patch Verification: Lessons from Linux Rust `CVE-2025-68260` (`rust_binder`) | Verify lock-ordering and atomic-state invariants on a synthetic concurrent Rust/C queue using bounded model checking + `TSan` stress | Concurrency Verification Lab Memo |
| 11 | Differential Neighborhood Fuzzing & Performance-Regression Bounds: Combining Formal Proofs with High-Throughput `LibAFL` Oracles | Build differential fuzzing gate comparing pre- and post-patch execution time, memory footprint, and benign-input outputs | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | End-to-End Foundry Verification Pipeline & `SLSA v1.2` Release Attestation: Hermetic Nix Builds + `Build L3` (Isolated Unforgeable Provenance) & Diff-Evidence Packets (`Source L4`) | Package complete **ProofGate-CHU** verification service outputting signed provenance, proof transcripts, and reviewer digests | Equivalence Paper Full Draft |
| 13 | Adversarial Patch-Gate Red-Teaming (`Break`): Subtle Off-by-One Regressions, UB-Masked Checks, Vacuous Specs & Resource-Amplification Fixes | Submit four crafted deceptive/buggy patch candidates against peer teams' **ProofGate-CHU** verifiers in Prometheus/Foundry | Break Phase Adversarial Audit Report |
| 14 | Hardening Verification Soundness (`Defend`): Closing Soundness Gaps, Strengthening Mutant & Differential Gates & Bounding Solver Timeouts | Remediate all gate bypasses discovered during `Break`; prove `100%` rejection of deceptive patches and `>= 90%` acceptance of valid fixes | Signature Lab Final (`Defend` Verification) |
| 15 | Statutory Security-Update Assurance & Human Accountability (`Litigate`): **EU CRA** Security Updates, **SLSA v1.2 Source L4** & Maintainer Ergonomics | Assemble a complete CRA-compliant update dossier with formal proof evidence and human two-party review checklists | Signature Lab `Litigate` Governance Dossier |
| 16 | Equivalence Paper Submission, Verification Capstone Showcase & Mock Tier 0 Oral Defences | Submit final Differential Equivalence Paper and reproducible Foundry artifact; conduct timed Tier 0 live soundness audits | Final Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Soundness Audit and Semester 2 assessment wrap-up.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6A6` is **ProofGate-CHU**, an automated, zero-trust **Autonomous Patch Verification Pipeline** deployed across **Prometheus** (Tier 1 LLM candidate patch & invariant search) and the **Formal Verification Foundry** (deterministic `Alive2`/LLVM, `Verus`, SMT, `LibAFL` differential fuzzing, and `SLSA v1.2` attestation runners).

### Build

Students architect **ProofGate-CHU** as a multi-tier deterministic verification funnel filtering candidate patches produced by **Aegis-CRS** (`CHU-6A2`) across synthetic C17 and Rust systems targets:

1. **Tier-1 Fast Rejection & Differential Fuzzing Gate:** Replays the original PoV under sanitizers (`ASan`/`UBSan`/`TSan`), executes 100% of functional unit tests, and runs a 5-minute targeted **differential `LibAFL` neighborhood campaign** around the modified function comparing $P(x)$ vs. $P'(x)$ to catch immediate functional divergence, performance spikes (`>20%` p99 latency), or sibling crash inputs.
2. **Tier-2 Differential Symbolic & LLVM Soundness Gate:** Constructs a bounded relational product program of $P$ and $P'$ at LLVM IR level (`QF_ABV` SMT encoding) to verify `(a)` the target vulnerability predicate (buffer bounds, integer wraparound, null dereference) is unsatisfiable across *all* inputs within bounded depth, `(b)` benign inputs preserve identical return semantics, and `(c)` **`Alive2`-style translation validation** confirms `-O2` optimization does not erase the security guard via undefined behavior.
3. **Tier-3 Proof-Carrying Rust & Proof-Kernel Gate (`Verus` / `Rocq 9.3.0`):** For Rust target modules, runs an audited Tier 1 local Prometheus invariant-synthesis loop coupled directly to the deterministic **`Verus`** verifier (with strict rejection of `assume`, `admit`, or unchecked `unsafe` escapes), generating a reproducible, machine-checked proof transcript verified inside the Foundry.
4. **Tier-4 Provenance & Human-Review Bundle (`SLSA v1.2`):** Emits an immutable Nix/Foundry attestation (**SLSA v1.2 Build L3**) plus a compact, evidence-linked review packet (minimal diff, proof status, differential divergence summary, PoV proof-of-fix) engineered for efficient **SLSA v1.2 Source L4 (Two-party review)** human approval.

### Prove

Before peer stress-testing, students provide three formal soundness artifacts:

1. **Relational Non-Regression Proof:** Prove for the core synthetic Rust/C target parser that for every well-formed input $x \in \mathcal{D}_{\text{valid}}$, the patched implementation $P'(x)$ returns the exact byte-identical parsed AST as $P(x)$, while for every malformed input $x \in \mathcal{D}_{\text{malformed}}$, $P'(x)$ terminates cleanly with a bounded error code and zero out-of-bounds memory accesses.
2. **Compiler-Preservation Certificate:** Demonstrate using LLVM IR refinement semantics (`Alive2` model) that the patched bounds check avoids signed-overflow undefined behavior (replacing `if (a + b < a)` signed UB with checked unsigned/intrinsic arithmetic), proving preservation from unoptimized IR to `-O2` IR.
3. **Soundness-Boundary Threat Analysis:** Explicitly document the exact Trusted Computing Base (TCB) of `ProofGate-CHU` (SMT solver, `Verus`/Rust frontend, LLVM lowering, hardware) and distinguish *bounded* guarantees (loop unrolling depth $K$) from *unbounded* inductive proofs (`Verus`/`Rocq 9.3.0`).

### Break

In Week 13, teams submit **four crafted defective candidate patches** against peer teams' **ProofGate-CHU** verifiers inside the air-gapped Foundry/Prometheus testbed:

1. **PoV-Overfitting Magic-Guard Patch:** A diff that rejects only the exact PoV length/byte signature while leaving the underlying buffer-offset bug exploitable by inputs differing by `+1` byte.
2. **UB-Erased C Security Check:** A C patch implementing a superficially plausible signed-integer overflow check (`if (len + 16 < len)`) that triggers C undefined behavior and is silently optimized away by `clang -O2`, testing whether the peer verifies optimized IR/machine code rather than unoptimized `-O0` builds.
3. **Silent Semantic Regression (Over-Restrictive Fix):** A patch that fixes an integer edge case by unconditionally rejecting valid boundary inputs (`len == MAX_FRAME_LEN`) not covered by the small unit-test suite, testing the peer's differential symbolic equivalence and differential fuzzing gates.
4. **Proof-Cheat / Specification Weakening Attempt:** A candidate Rust patch that inserts an unjustified precondition (`requires(len < 64)`) or an unverified `external_body` / `unsafe` bypass to make `Verus` report "verified" while leaving real callers exposed.

### Defend

Teams close every verification soundness gap uncovered in `Break` and validate against the automated Foundry verifier suite:

- **Optimized-IR Verification Enforcement:** Run differential symbolic checks and sanitizer PoV replay strictly against the *exact* production optimization flags (`-O2` / release profile) and enforce `-fwrapv`/checked-arithmetic idioms alongside `Alive2` IR checks.
- **Unmodified Public-Contract Lock:** Pin immutable function signatures and caller-facing precondition contracts in a read-only Foundry manifest so candidate patches cannot silently strengthen preconditions to cheat formal verification.
- **AST-Level Escape-Hatch Linter:** Statically ban unapproved `unsafe`, `assume`, `external_body`, and unchecked proof placeholders across candidate patches prior to invoking the proof verifier.
- **Bounded-to-Differential Fallthrough:** Whenever SMT solving hits timeout bounds on complex loops, downgrade the verdict to `INCONCLUSIVE — REQUIRES EXTENDED FUZZ + HUMAN AUDIT` rather than failing open to `VERIFIED`.

### Litigate

Automated patching reshapes legal responsibility for software maintenance. Each team prepares a **Verified Security-Update & Liability Dossier**:

- **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Security-Update Evidence:** Draft a complete vulnerability-remediation advisory aligned with **EU CRA Art. 14** (`14-day` / `1-month` final report with verified fix details, active September 11, 2026) and **Art. 24(3)** open-source steward responsibilities (December 11, 2027), attaching reproducible Foundry verification certificates demonstrating due diligence against regression liability.
- **SLSA v1.2 Two-Party Governance Protocol:** Specify the formal release policy binding hermetic Foundry Nix builds carrying **SLSA v1.2 Build L3** (isolated builds + unforgeable provenance) with **Source L4 (Two-party review)** human sign-off, addressing the cognitive bottleneck of reviewing AI-authored patches without automation bias.
- **Formal vs. Empirical Claim Honesty:** Draft an executive and customer-facing security attestation that accurately states exact verification scope (e.g., *"unbounded memory safety verified in Verus for module X; concurrency bounded to N=4 threads"*), forbidding overstated "100% bug-free" marketing claims.

---

## Assessment & Rubric

Grading weights sum strictly to `100%`, integrating formal verification rigor, systems engineering, and unassisted Tier 0 oral mastery:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Formal Patch Verification Pipeline Lab** | `45%` | Complete **ProofGate-CHU** funnel (`LibAFL` diff-fuzz + differential SMT + `Alive2` + `Verus` + `SLSA v1.2`) across all 5 phases | `>= 65%` |
| **Tier 0 Oral Defence & Live Soundness Audit** | `25%` | 25-minute individual closed-book interrogation (RF-shielded room, zero AI) diagnosing an unsound C/Rust patch & proof attempt | `>= 65%` |
| **Differential Equivalence & Proof-Carrying Patch Paper** | `20%` | 6-page conference-style paper analyzing acceptance/rejection precision, SMT latency, and `VeriContest`-style proof loops | `>= 60%` |
| **Weekly SMT, `Alive2` & `Verus` Verification Studios** | `10%` | Bi-weekly machine-checked verification artifacts (`0` proof stubs) & signed Git provenance | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Formal Soundness & Verification Pipeline** | Zero-trust multi-tier verifier combining differential SMT, `-O2` `Alive2` checks, `Verus` proofs (zero escape hatches), and fail-closed timeouts | Working differential + formal pipeline with clean `Verus` proofs; minor coverage or timeout-handling gaps | Relies primarily on PoV replay and unit tests with weak symbolic or formal verification | Fails open on solver timeouts, accepts UB-erased checks, or contains unchecked proof stubs |
| **Adversarial Patch Rejection (`Break`/`Defend`)** | Rejects `100%` of all 4 peer deceptive patch classes while accepting valid fixes with crisp counterexample diagnostics | Rejects 3 of 4 deceptive patch classes cleanly; catches remaining class via differential fuzzing | Misses UB check elimination or precondition-strengthening proof cheats | Accepts PoV-overfitting or vacuous-spec patches as verified |
| **Provenance & Release Engineering** | Hermetic Nix Foundry bundle paired with **SLSA v1.2 Build L3** (isolated/unforgeable provenance) attestation, concise **Source L4** review packet, and honest scope claims | Clean reproducible bundle and CRA/SLSA dossier with minor evidence-packaging gaps | Incomplete provenance links or inflated verification scope statements | Non-reproducible build or missing human review gate |
| **Tier 0 Oral Defence** | Writes relational equivalence obligations and diagnoses UB/`Verus` soundness bugs live in `< 3 min`; articulates exact TCB boundaries | Accurately explains own SMT encodings, `Alive2` checks, and `Verus` specs with minimal prompting | Confuses bounded checking with unbounded proofs or misses signed-overflow UB semantics | Cannot explain own submitted verifier or formal specifications |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 prompts during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Formal Patch Correctness Decomposition:** *A candidate patch eliminates the reported PoV crash and passes all 40 existing unit tests. Formalize mathematically the two distinct failure classes that can still invalidate this patch—(a) incomplete fix / PoV overfitting and (b) silent semantic regression—using pre-patch $P$, post-patch $P'$, fault domain $\mathcal{D}_{\text{vuln}}$, and valid domain $\mathcal{D}_{\text{valid}}$.*
   - *Expected Mastery:* Writes $\exists x \in \mathcal{D}_{\text{vuln}}: \text{Unsafe}(P'(x))$ for incomplete fix and $\exists x \in \mathcal{D}_{\text{valid}}: P'(x) \neq P(x)$ for semantic regression; explains why unit tests sample only a tiny finite subset of both domains.
2. **Compiler Optimization Erasing a Security Check (UB Hazard):** *Inspect the C patch `if (offset + len < offset) return -EINVAL;` where `offset` and `len` are signed `int`. Explain step-by-step why `clang -O2` is legally permitted by the C standard to delete this entire `if` statement, how `Alive2` models this via `nsw`/`poison`, and write the UB-free replacement.*
   - *Expected Mastery:* Explains signed integer overflow is UB (`add nsw` produces `poison`), allowing the optimizer to assume `offset + len >= offset` for positive `len`; replaces with unsigned bounds check (`len > INT_MAX - offset`) or `__builtin_add_overflow`.
3. **Differential Symbolic Execution (DiSE) Product Program:** *Given pre-patch function `parse_v1` and post-patch `parse_v2` differing in only 4 lines inside a 300-line parser, explain how relational product-program construction avoids symbolically re-exploring the identical 296 lines twice.*
   - *Expected Mastery:* Explains locking shared unchanged prefixes/suffixes, aligning matching control-flow merge points, abstracting identical pure helper calls with uninterpreted functions, and focusing SMT queries strictly on the impacted semantic delta.
4. **Precondition-Strengthening Proof Cheat:** *An autonomous LLM agent asked to verify a Rust slice-indexing patch in `Verus` modifies the function header by adding `requires(idx < buf.len())` so the proof passes immediately without adding a runtime bounds check. Why is this a critical soundness breach at the API boundary, and how does `ProofGate-CHU` block it mechanically?*
   - *Expected Mastery:* Explains shifting safety obligations onto unverified external callers violates behavioral subtyping (Liskov contravariance); specifies locking public API specifications in an immutable Foundry contract file outside the patch agent's diff scope.
5. **Bounded Model Checking vs. Inductive Proofs:** *Your pipeline verifies a patched loop with bounded SMT unrolling up to $K = 16$ iterations and passes. An adversary later triggers an integer overflow on iteration $17$. Contrast bounded symbolic verification against inductive loop-invariant proofs (`Verus`/`Rocq 9.3.0`), and explain how to combine them practically.*
   - *Expected Mastery:* Explains bounded checks guarantee absence of bugs only for length $\le K$ (great for fast bug-hunting), whereas inductive invariants establish safety for all $n \in \mathbb{N}$ (base case + inductive step); advocates tiered verification with explicit scope reporting.
6. **Bridging the `VeriContest` ProofGen Gap (`13.82%`):** *Why can an iterative agentic loop that feeds compiler and `Verus` counterexample errors back into an LLM succeed far more often than single-shot `ProofGen` (`13.82%` pass@1 for the strongest model in VeriContest v2), and why does the soundness of the final proof NOT depend on trusting the LLM?*
   - *Expected Mastery:* Explains search-vs-verification asymmetry (NP-like structure: finding invariants/tactics is hard, checking them in a small deterministic kernel is mechanical and trustworthy); proof kernel TCB isolates soundness from LLM hallucinations.
7. **Concurrency Regressions in Memory-Safe Languages (`CVE-2025-68260`):** *Referring to the first mainline Linux kernel Rust CVE (`CVE-2025-68260` in `rust_binder`, December 2025), explain why Rust's borrow checker alone does not verify every autonomous patch against concurrency bugs, and specify what additional verification layer is required.*
   - *Expected Mastery:* Notes that `unsafe` blocks, raw-pointer linked lists, lock-ordering inversions, and logic races sit outside safe Rust's borrow checker; specifies `Verus` ownership/ghost-lock invariants, Loom/TSan concurrency schedules, and strict `unsafe` confinement.
8. **Fail-Closed Solver Timeouts:** *During an automated patch run, the SMT solver times out after 30 seconds on a nonlinear multiplication inside a patched function. Why must `ProofGate-CHU` never treat "no counterexample found within timeout" as "verified safe", and what exact pipeline state transition should occur?*
   - *Expected Mastery:* Distinguishes `UNSAT` (proven absence within model) from `UNKNOWN`/timeout; requires transitioning to `INCONCLUSIVE` triggering extended differential fuzzing and mandatory human security-engineer escalation.
9. **SLSA v1.2 Build L3 + Source L4 Alignment:** *How does CyberHeaven's Foundry release workflow align **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** with autonomous patch verification so that neither a compromised CI runner nor an unreviewed LLM patch can silently ship?*
   - *Expected Mastery:* Accurately cites SLSA v1.2 Build L3 (hardened, isolated build + unforgeable provenance) and Source L4 (changes on protected branches must be agreed to by two or more trusted persons—either uploader plus a different reviewer, or two different reviewers), explaining how compact proof certificates make human two-party review tractable and non-rubber-stamped.
10. **Live `Verus` / C Patch Soundness Audit:** *Examiner presents a 15-line C or `Verus` patched function containing either a subtle off-by-one allocation size or an unjustified `assume(...)` inside a loop. Identify the defect live on the board and write the sound, verifiable replacement.*
    - *Expected Mastery:* Spots the exact boundary error or soundness escape hatch immediately and writes a clean inductive invariant or checked arithmetic guard.

---

## AI Policy

`CHU-6A6` is designated **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** for building agentic verification pipelines, anchored by **Tier 0** air-gapped oral examination:

- **Zero-Trust Proof-Kernel Paradigm:** Students actively orchestrate local open-weights models on **Prometheus** to propose candidate patches, loop invariants, and `Verus`/`Lean 4`/`Rocq 9.3.0` proof scripts—mirroring `Rust-Prover` and `VeriContest` research workflows. Every Tier 1 session emits signed Git provenance and complete prompt/counterexample logs, while final acceptance is determined *exclusively* by deterministic Foundry proof kernels and compilers (zero unchecked proof stubs permitted).
- **Tier 0 Oral Defence & EU AI Act Alignment:** Individual mastery of relational semantics, UB soundness, and formal invariants is audited in a 25-minute **Tier 0** closed-book oral defense (RF-shielded room, zero AI). All assessment workflows strictly comply with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**: banning emotion recognition (**Art. 5**), enforcing upfront AI disclosure (**Art. 50**), retaining human-only summative grading, and meeting **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

`CHU-6A6` is purely defensive in mission, concentrating on **eliminating vulnerabilities safely and preventing defective autonomous software updates**:

- **Isolated Synthetic Benchmarks Only:** All candidate patches, differential fuzzing runs, `Alive2` IR checks, and `Verus`/`Rocq 9.3.0` proof loops execute strictly inside air-gapped **Prometheus** and **Foundry** environments on synthetic C17 and Rust protocol/library codebases. Zero production repositories or live external endpoints are mutated.
- **No Offensive Exploit Generation:** Sibling crash inputs generated during the PoV-overfitting detector (`Break` phase) are strictly minimal sanitizer-triggering test vectors validating patch completeness—never weaponized exploit chains.
- **Regulatory & Governance Anchors:** Course artifacts enforce **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**, the **CHU Adversarial Covenant**, **SLSA v1.2** release assurance, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026) compliance.

---

## Readings & Resources

### Primary Books & Curated Research Library Sources
1. **T. Wolffenbuttel**, *Defending Against Agent-Based Cyber-Attacks: Hands-On Purple Teaming, Identity Defense, Detection-as-Code, and Securing AI Agents in the Real World* (1st ed., 2026–2027 Technical Reference Edition, Cyberheaven Press, Netherlands, 2026) — Four-signal patch triage combining `CVSS v4.0`, `EPSS`, `CISA KEV`, and `SSVC` (Ch. 2), post-fix assume-breach continuous validation loops (Ch. 1.5), and CI/CD regression hardening (Ch. 23).
2. **Aaron R. Bradley and Zohar Manna**, *The Calculus of Computation: Decision Procedures with Applications to Verification* (Springer, 2007) — Core mathematical foundations of decision procedures, SMT theories, and inductive loop invariants.

### Landmark Verification Papers & Standards
3. **Andrea Lattuada, Travis Hance, Chanhee Cho, Matthias Brun, Isitha Subasinghe, Yi Zhou, Jon Howell, Bryan Parno, and Chris Hawblitzel**, *Verus: Verifying Rust Programs using Linear Ghost Types*, ACM OOPSLA 2023 — [https://doi.org/10.1145/3586037](https://doi.org/10.1145/3586037).
4. **Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, and John Regehr**, *Alive2: Bounded Translation Validation for LLVM*, ACM PLDI 2021 — [https://doi.org/10.1145/3453483.3454030](https://doi.org/10.1145/3453483.3454030).
5. **Xavier Leroy**, *Formal Verification of a Realistic Compiler (`CompCert`)*, Communications of the ACM, Vol. 52, No. 7 (2009), pp. 107–115 — [https://xavierleroy.org/publi/compcert-CACM.pdf](https://xavierleroy.org/publi/compcert-CACM.pdf).
6. **Suzette Person, Matthew B. Dwyer, Sebastian Elbaum, and Corina S. Păsăreanu**, *Differential Symbolic Execution*, ACM SIGSOFT FSE 2008 — [https://doi.org/10.1145/1453101.1453131](https://doi.org/10.1145/1453101.1453131).
7. **Rocq Prover Team**, *The Rocq Prover Reference Manual (Release 9.3.0)* (2025–2026; renamed from Coq in v9.0.0 on March 12, 2025) — [https://rocq-prover.org/](https://rocq-prover.org/).
8. **Zichen Xie, Mrigank Pawagi, Yuxin Liu, Aaditi Rai, Lize Shao, John Berberian, Sicong Che, and Wenxi Wang**, *VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation* (May 2026; NeurIPS 2026 Evaluations & Datasets Track) — [https://arxiv.org/abs/2605.08553](https://arxiv.org/abs/2605.08553).
9. **Traian Șerbănuță, Jun Xu, Andrei Ștefănescu, and Cosmin Radoi**, *Solving VeriContest with a Lean-Backed Rust Verifier (`Rust-Prover`)* (arXiv, October 2026) — [https://arxiv.org/abs/2610.03994](https://arxiv.org/abs/2610.03994).
10. **DARPA**, *AI Cyber Challenge marks pivotal inflection point for cyber defense* (press release, 8 August 2025, with DARPA's corrected totals of `63` synthetic vulnerabilities) — Empirical discovery-to-patch gap (`54/63` found vs. `43/63` patched; `18` real-world bugs, `11` patched) — [https://www.darpa.mil/news/2025/aixcc-results](https://www.darpa.mil/news/2025/aixcc-results) and [https://aicyberchallenge.com/](https://aicyberchallenge.com/).
11. **SLSA Community (OpenSSF)**, *SLSA Specification v1.2 — Build Track (`L0–L3`) & Source Track (`L1–L4`)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/](https://slsa.dev/spec/v1.2/).
12. **European Union**, *Regulation (EU) 2024/2847 (Cyber Resilience Act)* — Art. 14 security-update reporting (`11 Sep 2026`) and Art. 24(3) OSS steward duties (`11 Dec 2027`) — [https://eur-lex.europa.eu/](https://eur-lex.europa.eu/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6A6` (`volatile_pct: 15`, strictly `<= 18%`) tracks rapidly evolving automated proof backends, CRS patch-validation benchmarks, and release-governance standards refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked ILOs:

- **2026 Formal Verification Toolchain Anchor (`2026-12-29`):** Concrete Foundry lab runners target **Rocq 9.3.0** (following the March 12, 2025 v9.0.0 rename from Coq), **Lean 4**, **Verus**, and **Alive2**-style LLVM IR validation, grounded in empirical **VeriContest** (May 2026) and **Rust-Prover** (October 2026) benchmarks. *(Exact minor point-releases of auxiliary SMT solvers such as Z3/CVC5/Bitwuzla are pinned per semester in Foundry Nix lockfiles rather than hardcoded in static prose.)*
- **Post-Memory-Safety Concurrency Verification:** Incorporates lessons from mainline Linux kernel Rust exiting experimental status (December 2025) and the first mainline kernel Rust concurrency defect (`CVE-2025-68260`, `rust_binder`), emphasizing concurrent invariant verification alongside bounds safety.
- **Supply-Chain & Statutory Update Standards:** Synchronizes the `Litigate` attestation pipeline with **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** (approved November 2025) alongside **EU CRA Art. 14** (`11 Sep 2026`) and **Art. 24(3)** (`11 Dec 2027`).

---

## Diagrams

### Multi-Tier Zero-Trust Autonomous Patch Verification Funnel (`ProofGate-CHU`)

```mermaid
flowchart TB
    IN["Untrusted Candidate Patch Diff<br/>(from Aegis-CRS / Tier 1 Agent)"] --> LINT["Static Escape-Hatch & Contract Gate<br/>(Lock Public Spec · Ban unsafe/assume)"]
    LINT --> T1["Tier 1: Fast Sanitizer & Diff-Fuzz Gate<br/>(PoV Replay + Unit Tests + 5m LibAFL Diff)"]
    T1 --> T2["Tier 2: Differential SMT & LLVM Gate<br/>(Product Program QF_ABV + Alive2 -O2 Check)"]
    T2 --> T3["Tier 3: Zero-Trust Proof Kernel Gate<br/>(Verus / Rocq 9.3.0 / Lean 4 Certificate)"]

    T1 -->|"Crash / Regression"| REJ["REJECT + Counterexample Feedback<br/>to Prometheus Repair Loop"]
    T2 -->|"Overfit / UB Erased"| REJ
    T3 -->|"Proof Failed"| REJ
    T2 -->|"Solver Timeout"| INC["INCONCLUSIVE<br/>Extended Fuzz + Human Escalation"]

    T3 -->|"Machine-Checked Proof OK"| T4["Tier 4: Foundry Release Attestation<br/>SLSA v1.2 Build L3 + Source L4 Human Review"]
```

### Five-Phase Signature Lab Workflow (`CHU-6A6`)

```mermaid
flowchart LR
    B["1. BUILD<br/>ProofGate-CHU Funnel:<br/>Diff-Fuzz · Diff-SMT ·<br/>Alive2 · Verus · SLSA"] --> P["2. PROVE<br/>Relational Non-Regression,<br/>-O2 UB Preservation &<br/>TCB Scope Analysis"]
    P --> BR["3. BREAK (Foundry)<br/>4 Deceptive Patch Probes:<br/>PoV Overfit · UB Check<br/>Silent Regress · Spec Cheat"]
    BR --> D["4. DEFEND<br/>-O2 IR Enforcement,<br/>Locked Public Contracts &<br/>Fail-Closed Timeouts"]
    D --> L["5. LITIGATE & VIVA<br/>CRA Security-Update Dossier,<br/>SLSA v1.2 Source L4 +<br/>25-Min Tier 0 Oral Defence"]
```
