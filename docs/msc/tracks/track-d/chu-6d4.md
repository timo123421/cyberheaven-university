---
code: "CHU-6D4"
title: "Verified Compilers & LLVM Soundness"
program: "msc"
semester: 2
discipline: "MSC-D"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
prerequisites:
  - "CHU-502"
  - "CHU-6D2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Tier 0 Air-Gapped Semantics & Compiler Soundness Exam": 30
  "Five-Phase Verified Compiler & Constant-Time Crucible": 40
  "Live Chalkboard & Compiler-Verification Oral Defence": 20
  "Weekly CompCert, Alive2 & Constant-Time Proof Sets": 10
volatile_pct: 14
image: "../../../assets/images/courses/chu-6d4.webp"
last_verified: "2026-12-29"
---

# `CHU-6D4`: Verified Compilers & LLVM Soundness

![CHU-6D4 Verified Compilers, CompCert Simulation Diagrams, and LLVM Soundness](../../../assets/images/courses/chu-6d4.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track D) | Semester 2 | `MSC-D` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

Every source-level security proof—whether an Isabelle/HOL refinement of a C99 kernel (`CHU-6D1`), a RefinedRust or Verus proof over memory-safe Rust (`CHU-6D2`), or a cryptographic constant-time discipline designed to satisfy NIST FIPS 203–205 post-quantum standards—rests silently on a single treacherous assumption: that the compiler faithfully preserves both functional behavior and side-channel security down to emitted machine instructions. In production toolchains, that assumption routinely fails. Optimizing compilers such as LLVM and GCC contain millions of lines of C++ transformations whose subtle interactions with undefined behavior (`UB`), `undef`, and `poison` values have repeatedly introduced silent miscompilations—erasing bounds checks, deleting zeroization calls (`memset` dead-store elimination), or inverting constant-time bitmask selections back into secret-dependent branches and variable-time integer division instructions (`udiv`/`idiv`), as vividly demonstrated by the **KyberSlash** timing vulnerabilities across post-quantum ML-KEM/Kyber implementations.

Between 2029 and 2035, as European product-security mandates (**EU CRA**, **EUCC**) and post-quantum transition schedules (**NIST IR 8547** deprecating quantum-vulnerable public-key algorithms after 2030 and disallowing them after 2035) converge, principal security architects must know how to eliminate the compiler as an unverified weak link. `CHU-6D4` trains Track D graduates across the full scientific spectrum of compiler assurance—starting from clean end-to-end compiler-pipeline engineering (lexing, parsing, semantic type checking, intermediate representation lowering, and runtime execution, grounded in structured compiler construction architecture) and scaling rapidly into four industrial-grade verification paradigms:

1. **Formally Verified Optimizing Compilers (`CompCert` & `CakeML`):** Mastering Xavier Leroy's Rocq-verified C compiler (**CompCert**)—small-step operational semantics, memory-model injections, forward-to-backward simulation diagrams, and validated register allocation—alongside **CakeML**'s end-to-end verified functional compiler and runtime in HOL4.
2. **Automated LLVM Soundness & Translation Validation (`Alive2` & `Vellvm`/`VIR`):** Dissecting LLVM IR's subtle three-valued undefined-behavior semantics (`well-defined`, `undef`, `poison`, `freeze`), verifying real LLVM InstCombine and loop optimizations via **Alive2** SMT refinement checking, and formalizing modular, executable LLVM IR semantics via **Vellvm / VIR** interaction trees in Rocq.
3. **Security-Preserving & Constant-Time Compilation (`Jasmin`, `FaCT`, Constant-Time `CompCert`, `Spectector`):** Proving why standard functional semantic preservation does *not* imply cryptographic constant-time preservation, and mastering languages and verifiers (**Jasmin**, **FaCT**, constant-time **CompCert**, and speculative-execution verifier **Spectector**) that formally preserve non-secret-dependent control flow, memory access patterns, and speculative leakage contracts through machine-code generation.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6D4` (`>= 86%` of course content) and remain invariant across annual Living Syllabus refreshes:

1. **ILO-1 (Compiler Pipeline Semantics & Simulation Theorems):** Architect a multi-pass compiler pipeline (frontend AST, typed intermediate representation, optimization passes, instruction selection) and prove pass-by-pass semantic preservation via lock-step, plus, and star forward-simulation diagrams—deriving backward simulation from target determinism.
2. **ILO-2 (CompCert & CakeML Verification Architecture):** Analyze and extend CompCert's memory model (block-offset provenance, permissions, memory injections) and multi-IR verification stack (`CompCert C -> Clight -> Cminor -> RTL -> LTL -> Asm`) in Rocq (Foundry pins upstream `CompCert v3.18` on `Rocq 9.0–9.2` since `9.3.0` is unsupported by upstream `configure`, while student mini-IR exercises target `Rocq 9.3.0`), contrasting CompCert's imperative C verification against CakeML's bootstrapped functional compiler and garbage-collected runtime proofs.
3. **ILO-3 (LLVM IR Undefined Behavior, `undef`, `poison` & `Alive2` Validation):** Formalize refinement relations over LLVM IR values containing `undef` and `poison`, diagnose classic optimization unsoundnesses (hoisting division, `select`-to-branch folding, provenance-violating pointer comparison), and run/author **Alive2** SMT translation-validation checks for custom IR transformations.
4. **ILO-4 (Executable IR Semantics with Vellvm / Interaction Trees):** Construct compositional, executable operational semantics for an SSA intermediate representation using interaction trees (`Vellvm`/`VIR` methodology) in Rocq, proving equivalence of algebraic and dead-code optimization passes.
5. **ILO-5 (Constant-Time & Speculative-Execution Preservation):** Prove why functional refinement permits compilers to introduce timing side channels (KyberSlash-class `udiv` synthesis, branch re-introduction, speculative leaks), and engineer verified constant-time cryptographic kernels using **Jasmin**, **FaCT**, and **Spectector** speculative noninterference analysis.
6. **ILO-6 (Adversarial Miscompilation Auditing & Supply-Chain Governance):** Construct minimal synthetic miscompilation and constant-time-breaking compiler passes in Foundry, catch them automatically via Alive2 / CompCert simulation checks / timing audits, patch them with machine-checked proofs, and produce EU CRA / SLSA v1.2 Build L3 toolchain-assurance dossiers.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Semantics & Soundness Exam + Weekly Proof Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Five-Phase Verified Compiler Crucible (`Build`, `Prove`) + Weekly Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Tier 0 Exam + Live Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Five-Phase Crucible (`Break`, `Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Establishes structural operational semantics, coinduction, simulation relations, and formal proof architecture.
- **`CHU-6D2` (RefinedRust 2, Verus & Lean 4 Backends, Semester 1):** Supplies source-level memory-provenance reasoning (Stacked/Tree Borrows, `noalias`, safe vs. `unsafe` Rust) that directly motivates why LLVM's downstream IR semantics must preserve pointer provenance and aliasing contracts.

### Math-to-Metal Traceability Chain

`CHU-6D4` closes the notorious "trusting trust" and "verified source, buggy binary" gap in CyberHeaven's Math-to-Metal doctrine:

1. **Simulation Diagrams (`L1 <= L2`) $\to$ Zero-Miscompilation Machine Code:** Composing forward-simulation lemmas across intermediate languages guarantees that every observable I/O event trace emitted by the final assembly binary is a valid trace of the source program—eliminating entire classes of silent optimizer bugs.
2. **Three-Valued Lattice Refinement (`poison <= undef <= v`) $\to$ LLVM IR Pass Soundness:** Precision over `poison` propagation and `freeze` semantics explains mathematically why seemingly obvious algebraic identities (`x * 2 / 2 == x`, hoisting a branch condition across `sdiv`) are unsound in LLVM IR unless guarded by exact `nsw`/`nuw` and definedness preconditions.
3. **Leakage-Trace Equivalence $\to$ Constant-Time Cryptography (`CHU-6B2`, `MTH-121`):** Extending observable compiler semantics with a *leakage trace* (program counters, memory addresses, variable-time opcode operands) converts constant-time preservation into a formal hyperproperty theorem—directly preventing optimizing backends from resurrecting KyberSlash timing leaks inside verified PQC implementations.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 calendar (**16 teaching weeks** + 1 buffer week + 2–3 exam/viva weeks; `5 ECTS = 140 h`), `CHU-6D4` sequences compiler-pipeline fundamentals, CompCert/CakeML proofs, LLVM/`Alive2`/`Vellvm` soundness, and constant-time compilation across 16 structured weeks:

| Week | Module Topic & Formal Compiler Theory | Foundry Verification Studio & Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | End-to-End Compiler Architecture & Miscompilation Threat Model: Lexing, Parsing, Type Checking, IR Lowering & Runtime Execution | Provision hermetic Foundry Nix workspace (`Rocq 9.3.0` for student passes; isolated Nix pins for `CompCert v3.18` on `Rocq 9.0–9.2` & `Vellvm` on `Rocq 9.1.1`, LLVM, Alive2, Jasmin); build didactic mini-compiler pipeline | Weekly Set 1 (Frontend & IR Pipeline Spec) |
| 2 | Small-Step Operational Semantics, Observable Event Traces, Forward vs. Backward Simulation & Target Determinism | Formalize small-step semantics for a didactic SSA IR in Rocq; prove forward-to-backward simulation lemma | Weekly Set 2 (Simulation Commutation Proof) |
| 3 | **CompCert** Architecture & Memory Model: Blocks, Offsets, Permissions, Memory Extensions & Memory Injections | Study CompCert's `Memory.v` and `Clight -> Cminor` lowering; prove a pointer-provenance preservation lemma | Studio Checkpoint 1 (CompCert Memory Proof) |
| 4 | Proving Verified Optimizations in **CompCert**: Constant Propagation, Common Subexpression Elimination & Validated Register Allocation | Implement and prove a new algebraic/peephole optimization pass on CompCert RTL (or didactic RTL mirror) in Rocq | Weekly Set 3 (Verified RTL Optimization Pass) |
| 5 | Translation Validation vs. End-to-End Compiler Proof: Graph-Coloring Validators & **CakeML** Bootstrapped Verification | Contrast CompCert's validated register allocator (untrusted oracle + verified checker) with CakeML's HOL4 self-hosting pipeline | Studio Checkpoint 2 (Verified Pass Checker) |
| 6 | **LLVM IR** Semantics & Undefined Behavior: Instant UB, `undef`, `poison`, `freeze` & Bitwise vs. Value-Level Propagation | Audit real LLVM IR transformation counterexamples demonstrating `undef`/`poison` duplication and illegal hoisting | Weekly Set 4 (`poison`/`undef` Refinement Drills) |
| 7 | **Alive2** Bounded Translation Validation: SMT Encoding of LLVM Memory, Pointer Provenance & Refinement Checking | Run `alive-tv` on custom LLVM IR passes; author Alive2 specifications to verify and falsify InstCombine patterns | Studio Checkpoint 3 (Alive2 Pass Validation) |
| 8 | Mid-Term Integration: Detecting Soundness Bugs in Real-World LLVM Optimization Passes (`InstCombine`, `GVN`, `LICM`) | Reproduce classic historical LLVM miscompilation patterns in isolated Foundry LLVM test harnesses via Alive2 | Mid-Term Tier 0 Semantics Checkpoint (Formative) |
| 9 | **Vellvm / VIR** & Interaction Trees: Modular Coinductive Semantics for SSA IR in Rocq (upstream `Vellvm` pinned on `Rocq 9.1.1`; mini-IR labs on `Rocq 9.3.0`) | Define an interaction-tree handler for a mini-LLVM memory/register slice in Rocq; prove dead-store equivalence | Weekly Set 5 (Vellvm/ITree Equivalence Proof) |
| 10 | Pointer Provenance, Strict Aliasing & `noalias`: Bridging Rust MIR / C17 Semantics to LLVM IR Soundly | Analyze pointer-to-integer round-trip (`ptrtoint`/`inttoptr`) miscompilations and LLVM `capture`/`provenance` proposals | Lab Milestone 1 (Provenance Audit Report) |
| 11 | Compiler-Induced Side Channels: Why Functional Refinement Breaks Constant-Time (**KyberSlash** & Dead-Store Secret Scrubbing) | Inspect LLVM assembly output where `clang`/`rustc` converts branchless masks to branches or emits variable-time `udiv` | Weekly Set 6 (Constant-Time Disassembly Audit) |
| 12 | Constant-Time Compilers & Languages: **Jasmin**, **FaCT** & Constant-Time-Preserving **CompCert** | Implement a constant-time modular reduction / NTT butterfly primitive in Jasmin and verify `jasmin-ct` leakage preservation | Lab Milestone 2 (`Build` + `Prove` Freeze) |
| 13 | Speculative Constant-Time & Microarchitectural Contracts: **Spectector**, Speculative Noninterference & Fence Insertion | Analyze Spectre-v1 compiler-reordered bounds checks with Spectector-style symbolic leakage semantics; verify LFENCE placement | Lab Milestone 3 (Speculative Leakage Proof) |
| 14 | **Compiler Soundness Crucible (`Break` Start):** Hunting Injected Miscompilation, `poison` & Constant-Time Regressions | Receive Break-team faulted synthetic compiler pass & LLVM/Jasmin crypto pipeline in Foundry; hunt Alive2 & timing witnesses | Lab `Break` Investigation |
| 15 | **Crucible Resolution (`Break` & `Defend`):** Proving Miscompilations, Patching Passes & Passing Full Machine-Checked Replay | Deliver concrete Alive2/timing counterexamples, patch the compiler pass with Rocq simulation + constant-time proofs | Lab `Break` + `Defend` Submission |
| 16 | Toolchain Assurance Litigation (`Litigate`): **SLSA v1.2** Provenance & Hermetic Foundry Compilers, **EU CRA**, **NIST IR 8547** & Mock Oral Defences | Draft a toolchain-qualification & CRA disclosure memo covering compiler-introduced cryptographic regressions; mock vivas | Final Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = buffer/recovery and proof review; Weeks 18–20 = Tier 0 Air-Gapped Semantics & Compiler Soundness Exam and 25-minute Live Oral Defence.)*

---

## Five-Phase Signature Lab

The Signature Lab of `CHU-6D4`—**The Verified Compiler Pass & Constant-Time Cryptography Crucible**—runs hermetically inside the **HeavenForge Foundry** with pinned Rocq `9.3.0`, CompCert, LLVM, Alive2, and Jasmin toolchains.

### Build

Students construct a two-part synthetic compiler and verification testbed grounded in standard multi-stage compiler pipeline design (AST -> typed SSA IR -> optimization -> machine lowering):

1. **Verified Optimizing Pass (`Rocq 9.3.0` / CompCert-Style IR):** Implement an optimization pass (combining algebraic strength reduction, dead-code elimination, and constant-time-safe division replacement $\lfloor x / q \rfloor \mapsto \lfloor (x \cdot M) / 2^k \rfloor$ for FIPS 203 modulus $q = 3329$) operating over a formalized RTL/SSA intermediate representation, paired with a companion LLVM IR pass harness.
2. **Cryptographic Kernel Benchmark (`C` / `Jasmin`):** Build a constant-time modular-reduction and conditional-swap (`cswap`) kernel targeted by both the LLVM optimization pipeline (validated by `Alive2`) and a **Jasmin** reference implementation (checked by `jasmin-ct`), producing hermetic disassembly and leakage-trace telemetry.

### Prove

Foundry CI checks all formal artifacts automatically with **zero unproved holes**:

1. **Functional Forward-Simulation Proof (`Rocq 9.3.0`):** Prove a machine-checked forward-simulation diagram for the student's optimizing pass showing every step of the source IR is matched by zero or more steps of the transformed IR with identical observable event traces and preserved memory injections.
2. **LLVM Pass Refinement Proof (`Alive2`):** Encode the companion LLVM IR transformation in `Alive2` and verify that for all defined inputs—respecting `undef`, `poison`, and `nsw`/`nuw` flags—the target IR refines the source IR with zero SMT counterexamples.
3. **Constant-Time Preservation Theorem (`Jasmin` / Leakage Semantics):** Prove that the cryptographic reduction and `cswap` kernel exhibits identical control-flow and memory-address leakage traces across all secret-valued inputs, and confirm zero variable-time hardware division instructions (`div`/`udiv`/`idiv`) survive in emitted assembly.

### Break

In Weeks 14–15, an assigned **Break-team** injects **three classic compiler-soundness failures** into each team's synthetic Foundry challenge workspace (isolated pedagogical IR/LLVM/Jasmin binaries only):

1. **Defect 1 — Unsound `poison` Hoisting / Algebraic Rewrite in LLVM IR:** A seemingly benign optimization pass rewrites `sdiv`/`udiv` or folds `(a + b) - b` into `a` while dropping `nsw` / `poison` guards or hoisting a potentially trapping/poison-producing expression out of a guarded branch, causing subtle miscompilation on boundary inputs.
2. **Defect 2 — Dead-Store Secret-Scrubbing Elimination or Branch Re-Introduction (KyberSlash Class):** An aggressive optimization pass strips a volatile-lacking key-zeroization write (`memset`) as a "dead store" or replaces a source-level constant-time mask/multiply-shift with a conditional branch or variable-time `udiv` instruction—preserving functional equivalence while breaking timing confidentiality.
3. **Defect 3 — Missing Memory-Injection / Provenance Guard in Verified Pass:** A subtly flawed IR rewrite merges two pointer comparisons (`ptr1 == ptr2`) across distinct allocation blocks without preserving CompCert-style block-offset provenance, breaking the memory-injection invariant despite passing naive concrete unit tests.

Teams must expose all three flaws using `Alive2` SMT counterexamples, Foundry disassembly/timing harnesses, and Rocq counter-models, pinpointing the exact semantic axiom violated by each defect.

### Defend

Students close every vulnerability across both formal semantics and emitted code:

- **Sound `poison`/`freeze` Handling:** Repair the LLVM pass with explicit `freeze` barriers or exact definedness preconditions (`willreturn`, non-zero divisor, `noundef`), verifying `0` failures in `Alive2`.
- **Constant-Time & Zeroization Preservation:** Enforce compiler-opaque secret zeroization barriers, eliminate variable-time division via verified Barrett/multiply-shift lowering, and verify both leakage-trace preservation (`jasmin-ct` / constant-time semantics) and clean `objdump` / timing invariance.
- **Complete Rocq Simulation Replay:** Restore provenance-preserving block-offset invariants in the Rocq pass so the full simulation theorem compiles cleanly in Foundry CI with zero unproved proof holes.

### Litigate

Compiler-induced vulnerabilities create acute legal ambiguity: when an optimizing compiler silently introduces a timing leak or strips a security check from audited source code, who bears statutory liability? Teams submit a **Toolchain Qualification & Liability Dossier**:

- **EU CRA & NIST IR 8547 Cryptographic Compiler Brief:** Explain how **KyberSlash**-class compiler regressions undermine post-quantum compliance during the 2027–2035 migration window, specifying contractual and technical controls (verified compilers like CompCert/Jasmin, `Alive2` CI gates, deterministic assembly diffing) to satisfy **EU CRA** essential cybersecurity requirements prior to December 11, 2027.
- **SLSA v1.2 Build L3 & Reproducible Toolchain Provenance:** Design a Foundry build policy (tightened to hermetic builds) pinning compiler versions, optimization flags, and validation digests under **SLSA v1.2 Build L3** (isolated build platform + unforgeable provenance; SLSA does not mandate hermeticity) and **Source L4 (Two-party review)** for any compiler-flag or toolchain-upgrade change.

---

## Assessment & Rubric

Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Tier 0 Air-Gapped Semantics & Compiler Soundness Exam** | `30%` | 3-hour closed-book written & air-gapped Rocq/IR exam in RF-shielded Tier 0 hall (zero AI, zero internet) | `>= 65%` |
| **Five-Phase Verified Compiler & Constant-Time Crucible** | `40%` | Verified Rocq pass + Alive2 + Jasmin (`Build`/`Prove`), 3 miscompilation witnesses (`Break`), verified repairs (`Defend`), toolchain dossier (`Litigate`) | `>= 70%` |
| **Live Chalkboard & Compiler-Verification Oral Defence** | `20%` | 25-minute individual live viva: draw CompCert simulation diagram & `poison` refinement live + diagnose live Alive2/Rocq failure | `>= 70%` |
| **Weekly CompCert, Alive2 & Constant-Time Proof Sets** | `10%` | Six bi-weekly graded Rocq, Alive2, and Jasmin verification sets in Foundry CI | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` with mandatory passing floors on Exam, Lab, and Oral Defence | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Operational Semantics & Simulation Proofs** | Complete, well-founded simulation proofs in Rocq (`0` unproved holes); handles stuttering, non-termination, and memory injections cleanly | Valid forward simulation with minor proof verbosity or restricted edge-case handling | Proves termination-only equivalence or relies on flawed stuttering measure | Simulation fails Foundry CI, contains unproved holes, or permits silent divergence |
| **LLVM UB & `Alive2` Mastery** | Diagnoses subtle `undef`/`poison`/provenance bugs instantly; writes crisp `Alive2` refinement checks and fixes with `freeze`/guards | Uses `Alive2` effectively to validate standard passes; minor gaps on pointer provenance | Confuses `undef` with `poison` or misses conditional UB hoisting flaws | Misinterprets `Alive2` counterexamples or approves unsound rewrites |
| **Constant-Time Compilation Rigor** | Proves leakage-trace preservation cleanly in Jasmin/CompCert-CT; eliminates `udiv`/branches and explains speculative leakage precisely | Eliminates timing leaks in disassembly and passes `jasmin-ct` with minor analysis gaps | Relies solely on source-level `-O0` workarounds rather than formal preservation | Emits secret-dependent branches/divisions or fails to catch secret-scrub elimination |
| **Live Oral Defence** | Derives forward-to-backward simulation and `poison` counterexamples live; debugs injected pass bug in `< 4 min` | Accurately explains own Rocq lemmas and `Alive2` proofs with light prompting | Struggles to distinguish functional refinement from hyperproperty preservation | Cannot explain own submitted compiler pass or proofs (triggers integrity review) |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 questions during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Forward Simulation to Backward Simulation:** *Draw the CompCert forward-simulation diagram on the board and write the exact extra property (target determinism) needed to flip it into a backward simulation. Why does a security engineer actually care about backward simulation rather than forward simulation?*
   - *Expected Mastery:* Explains that backward simulation guarantees every behavior of the *compiled binary* is allowed by the *source specification* (ruling out bad compiled behaviors); forward simulation is easier to prove pass-by-pass and implies backward simulation when the target machine is deterministic and receptive.
2. **Stuttering Steps & Infinite-Loop Miscompilation:** *If a compiler optimization replaces an empty loop with zero steps, why can a naive "star simulation" (allowing zero target steps per source step) become unsound? Show how a well-founded measure `M` restores soundness.*
   - *Expected Mastery:* Demonstrates that zero-step matching allows transforming a diverging (infinite-loop) source program into a terminating or arbitrary target program; introducing a well-founded decreasing measure `M(s2) < M(s1)` bounds consecutive stuttering steps strictly finitely.
3. **`undef` vs. `poison` in LLVM IR:** *Why did LLVM introduce `poison` in addition to `undef`? Construct a concrete 3-line LLVM IR example where replacing `x + x` with `2 * x` is sound under `poison` (or fails under `undef`), and show how `freeze` resolves the hazard.*
   - *Expected Mastery:* Explains that `undef` yields an independent arbitrary bit-pattern on each read (`x + x` can be odd while `2 * x` is always even), whereas `poison` represents deferred UB propagating through operations and frozen into a single consistent arbitrary value by `freeze`.
4. **Why Functional Refinement Breaks Constant-Time Security:** *Prove conceptually why CompCert's standard functional correctness theorem does NOT prevent a compiler from introducing a KyberSlash timing vulnerability. What must change in the semantic model to state a constant-time preservation theorem?*
   - *Expected Mastery:* Shows that functional semantics records only external I/O events, ignoring execution time, branch directions, and memory addresses; constant-time preservation requires augmenting transitions with an explicit leakage observation trace (`pc`, `addr`, variable-time opcode operands) and proving lock-step/trace-preserving simulation over both I/O and leakage.
5. **Translation Validation vs. Compiler Verification:** *Compare verifying an optimization pass once for all programs (CompCert pass proof) versus running an untrusted pass followed by a verified checker (`CompCert` register allocation, `Alive2`). When is translation validation strictly superior in production LLVM pipelines?*
   - *Expected Mastery:* Contrasts up-front proof cost and maintainability of heuristic algorithms (like graph-coloring register allocation or complex LLVM peepholes) against per-compilation validation runtime and bounded-loop limitations of SMT validators like `Alive2`.
6. **CompCert Memory Injections & Pointer Provenance:** *Why does CompCert model memory as `(block_id, offset)` pairs rather than a flat array of bytes? Give a concrete C/LLVM example where casting a pointer to `uintptr_t`, performing arithmetic, and casting back violates provenance-based alias analysis.*
   - *Expected Mastery:* Explains how block-offset representation isolates stack frames and separate allocations, enabling sound dead-store and alias optimizations; traces how pointer-integer round-trips across adjacent object boundaries allow LLVM to assume non-aliasing and miscompile valid-looking byte arithmetic.
7. **Dead-Store Elimination of Secret Zeroization:** *A cryptographic library calls `memset(secret_key, 0, 32)` right before returning from a stack frame. Why is an optimizing compiler legally allowed under standard C semantics to delete that call entirely, and how do formal languages like FaCT or explicit memory-barrier semantics prevent it?*
   - *Expected Mastery:* Explains that dead stack memory has no subsequent observable reads in the standard C abstract machine, making `memset` semantically invisible; specifies observable volatile/explicit-scrub semantics (`explicit_bzero`) or first-class secret-erasure primitives in leakage-aware IRs.
8. **CakeML vs. CompCert Trusted Computing Base:** *How does CakeML's bootstrapped compiler in HOL4 further shrink the TCB compared to CompCert's OCaml-extracted compiler binary?*
   - *Expected Mastery:* Explains that CompCert trusts Rocq's extraction mechanism to OCaml plus the OCaml compiler/runtime (unless using verified erasure/MetaRocq), whereas CakeML verifies its own compiler down to machine code and bootstraps the binary inside HOL4.
9. **Speculative Constant-Time (`Spectector`):** *Explain how a binary that satisfies classical constant-time security (no secret-dependent branches or memory accesses under sequential execution) can still leak secrets under speculative execution (`Spectre v1`), and how Spectector formalizes speculative noninterference.*
   - *Expected Mastery:* Traces mispredicted bounds-check bypass loading secret-indexed cache lines transiently; explains modeling a speculative semantics with rollback and proving that speculative leakage traces reveal no more than non-speculative traces (or inserting verified `LFENCE`/masking mitigations).
10. **Live Counterexample Diagnosis:** *Examiner modifies one precondition in the student's Alive2 check or introduces a subtle flag omission (`nsw`) into an LLVM IR optimization on an air-gapped terminal. Run `alive-tv`, decode the SMT counterexample (`%a = poison`, bitvector valuation), and repair the optimization live.*
    - *Expected Mastery:* Reads Alive2's concrete source-vs-target counterexample output fluently and applies the exact minimal guard or `freeze` needed without over-restricting valid optimizations.

---

## AI Policy

`CHU-6D4` operates under CyberHeaven University's **Tier 0/1 (Bimodal)** policy:

- **Tier 0 (Air-Gapped — Zero AI Assistance):** Mandatory for the `30%` Semantics & Compiler Soundness Exam, the `20%` Live Oral Defence, and Weeks 1–4 foundational operational semantics and simulation proof sets. Executed inside **RF-shielded Tier 0 halls** on air-gapped Foundry workstations to prevent superficial memorization of `undef`/`poison` rules without deep semantic mastery.
- **Tier 1 (Audited Orchestration — Weeks 5–16 Crucible):** Permitted during Weeks 5–16 for drafting boilerplate Rocq case analyses, exploring LLVM IR test vectors, or refactoring Alive2 test suites, strictly governed by signed **Git Provenance & Prompt Audit Logs**, deterministic Foundry CI checking (`Rocq 9.3.0`, `Alive2`, `jasmin-ct`), and unaided defense in the Tier 0 Oral Defence.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). Any formative self-study viva assistant complies with **Art. 50** transparency (active August 2, 2026), human-only final grading, and **Annex III** conformity prior to **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`).

---

## Safety & Dual-Use Scope

`CHU-6D4` trains defensive compiler-verification and cryptographic-implementation engineers:

- **Isolated Synthetic Foundry Scope Only:** All miscompilation witnesses, `Alive2` counterexamples, and constant-time disassembly timing audits run strictly inside air-gapped **Foundry** containers against pedagogical compiler passes and synthetic cryptographic kernels. No production infrastructure or external services are ever targeted.
- **Defender-Framed Cryptographic & Toolchain Assurance:** Studying KyberSlash-class compiler timing regressions and Spectre-v1 speculative leaks serves strictly to build mathematically verified constant-time compilers and defense-in-depth CI gates. Zero weaponized microarchitectural exploits or malicious compiler backdoors targeting real software ecosystems are authored.
- **Ethical Covenant & Disclosure:** Any genuine upstream miscompilation or constant-time bug discovered in open-source compilers (LLVM, GCC, `rustc`) during research follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** guidelines, the **CHU Adversarial Covenant**, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026 via **Commission Delegated Regulation (EU) 2026/2288**).

---

## Readings & Resources

### Seminal Papers, Compilers & Books
1. **Xavier Leroy**, *Formal Verification of a Realistic Compiler* (`CompCert`), Communications of the ACM (CACM), Vol. 52, No. 7 (July 2009), pp. 107–115 — [https://compcert.org/](https://compcert.org/) and [https://xavierleroy.org/publi/compcert-CACM.pdf](https://xavierleroy.org/publi/compcert-CACM.pdf).
2. **Ramana Kumar, Magnus O. Myreen, Michael Norrish, and Scott Owens**, *CakeML: A Verified Implementation of ML*, Proceedings of the 41st ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL 2014), pp. 179–191 (DOI `10.1145/2535838.2535841`) — [https://cakeml.org/](https://cakeml.org/).
3. **Nuno P. Lopes, Juneyoung Lee, Chung-Kil Hur, Zhengyang Liu, and John Regehr**, *Alive2: Bounded Translation Validation for LLVM*, Proceedings of the 42nd ACM SIGPLAN International Conference on Programming Language Design and Implementation (PLDI 2021, Distinguished Paper), pp. 65–79 — [https://github.com/AliveToolkit/alive2](https://github.com/AliveToolkit/alive2).
4. **Yannick Zakowski, Calvin Beck, Irene Yoon, Ilia Zaichuk, Vadim Zaliva, and Steve Zdancewic**, *Modular, Compositional, and Executable Formal Semantics for LLVM IR* (`Vellvm` / `VIR`), Proceedings of the ACM on Programming Languages (ICFP 2021), Vol. 5 — [https://github.com/vellvm/vellvm](https://github.com/vellvm/vellvm).
5. **José Bacelar Almeida, Manuel Barbosa, Gilles Barthe, Arthur Blot, Benjamin Grégoire, Vincent Laporte, Tiago Oliveira, Hugo Pacheco, Benedikt Schmidt, and Pierre-Yves Strub**, *Jasmin: High-Assurance and High-Speed Cryptography*, Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security (CCS 2017) & IEEE S&P 2020 — [https://github.com/jasmin-lang/jasmin](https://github.com/jasmin-lang/jasmin).
6. **Gilles Barthe, Sandrine Blazy, Benjamin Grégoire, Rémi Hutin, Vincent Laporte, David Pichardie, and Alix Trieu**, *Formal Verification of a Constant-Time Preserving C Compiler* (CompCert-CT), Proceedings of the ACM on Programming Languages (POPL 2020), Vol. 4.
7. **Sunjay Cauligi, Gary Soeller, Brian Johannesmeyer, Fraser Brown, Riad S. Wahby, John Renner, Benjamin Grégoire, Gilles Barthe, Ranjit Jhala, and Deian Stefan**, *FaCT: A DSL for Timing-Sensitive Computation*, PLDI 2019 — [https://github.com/PLSysSec/fact](https://github.com/PLSysSec/fact).
8. **Marco Guarnieri, Boris Köpf, José F. Morales, Jan Reineke, and Andrés Sánchez**, *Spectector: Principled Detection of Speculative Information Flows*, Proceedings of the 2020 IEEE Symposium on Security and Privacy (IEEE S&P 2020; DOI `10.1109/SP40000.2020.000111`).
9. **Daniel J. Bernstein, Karthikeyan Bhargavan, Matthias J. Kannwischer et al.**, *KyberSlash: Exploiting Secret-Dependent Division Timings in Kyber Implementations* — [https://kyberslash.cr.yp.to/](https://kyberslash.cr.yp.to/).
10. **Clinton L. Jeffery**, *Build Your Own Programming Language*, Packt Publishing (2021) (structured end-to-end compiler pipeline architecture from lexing, parsing, and type checking through intermediate representation generation and runtime execution).

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6D4` (`volatile_pct: 14`, strictly `<= 18%`) tracks live LLVM soundness regressions, constant-time compiler hardening, and post-quantum compilation watchlists refreshed annually via Curriculum-CI without altering the NVAO-locked ILOs:

- **Compiler-Induced PQC Side-Channel Watchlist (`2026-12-29`):** Refreshes Weeks 11–13 against active compiler-induced constant-time regressions (anchored by **KyberSlash**) in `clang`/`LLVM` and `rustc` codegen for **NIST FIPS 203 (ML-KEM)**, **FIPS 204 (ML-DSA)**, **FIPS 205 (SLH-DSA)**, and emerging code-based **HQC** (selected March 11, 2025, `NIST IR 8545`).
- **LLVM Provenance & Translation-Validation Evolution:** Tracks upstream LLVM pointer-provenance semantics (`ptrtoint`/`inttoptr`, `freeze` placement) and newly reported `Alive2` optimization counterexamples. *(Underlying SMT solver versions backing Alive2, such as Z3, are pinned strictly inside Foundry Nix lockfiles rather than claiming unverified 2026 release numbers.)*
- **Regulatory & Provenance Anchor:** Aligns the `Litigate` phase with **EU CRA** CE conformity (December 11, 2027), **NIST IR 8547** (Final, October 2026: [https://csrc.nist.gov/pubs/ir/8547/final](https://csrc.nist.gov/pubs/ir/8547/final)) PQC migration timelines (post-2030 deprecation / post-2035 disallowance), **Rocq** upstream pinning caveats (`CompCert v3.18` on `Rocq 9.0–9.2`; `Vellvm` on `Rocq 9.1.1`; student mini-IR exercises on `Rocq 9.3.0`), and **SLSA v1.2 Build L3 / Source L4 (Two-party review)** compiler-toolchain provenance.

---

## Diagrams

### CompCert Simulation vs. LLVM Translation Validation & Constant-Time Preservation

```mermaid
flowchart TB
    SRC["Source Code (C / Rust / Jasmin)<br/>Verified Functional + Constant-Time Spec"]

    subgraph VER["Path A: Verified Compilation (CompCert / CakeML / Jasmin)"]
        V1["Multi-Pass Lowering<br/>Clight -> Cminor -> RTL -> Asm"]
        V2["Machine-Checked Forward Simulation<br/>+ Leakage-Trace Preservation (Rocq 9.3)"]
        V3["Verified Machine Binary<br/>(Zero Compiler in TCB)"]
    end

    subgraph TV["Path B: Optimizing LLVM Pipeline + Translation Validation"]
        L1["LLVM IR Optimization Passes<br/>(InstCombine, GVN, LICM, Vectorizer)"]
        L2["Alive2 SMT Refinement Check<br/>(UB / undef / poison / Provenance)"]
        L3["Constant-Time & Spectector Audit<br/>(Zero udiv, Zero Secret Branches)"]
    end

    SRC --> V1
    V1 --> V2
    V2 --> V3

    SRC --> L1
    L1 --> L2
    L2 --> L3
```

### `CHU-6D4` Five-Phase Compiler Soundness Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>Verified RTL/SSA Opt Pass +<br/>LLVM Pass + Jasmin Crypto Kernel"] --> P["2. PROVE<br/>Rocq Simulation Diagram +<br/>Alive2 Refinement Check +<br/>jasmin-ct Leakage Proof"]
    P --> BR["3. BREAK<br/>Expose 3 Compiler Faults:<br/>poison Hoisting · KyberSlash udiv<br/>Pointer-Provenance Collapse"]
    BR --> D["4. DEFEND<br/>freeze Guards · Barrett Lowering<br/>Block-Offset Invariants +<br/>Clean Foundry CI Replay"]
    D --> L["5. LITIGATE & VIVA<br/>CRA & NIST IR 8547 Toolchain Brief<br/>SLSA v1.2 Build L3 Policy<br/>+ 25-Min Tier 0 Live Viva"]
```
