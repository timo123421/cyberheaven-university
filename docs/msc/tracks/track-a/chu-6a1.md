---
code: "CHU-6A1"
title: "Advanced Fuzzing & Symbolic Execution"
program: "msc"
semester: 1
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Tartarus"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Five-Phase Hybrid Engine Signature Lab": 45
  "Directed Reachability & SMT Research Report": 20
  "Tier 0 Oral Defence & Live Harness Audit": 25
  "Weekly Instrumentation & Solver Benchmarks": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6a1.webp"
last_verified: "2026-12-29"
---

# `CHU-6A1`: Advanced Fuzzing & Symbolic Execution

![CHU-6A1 Advanced Fuzzing and Symbolic Execution](../../../assets/images/courses/chu-6a1.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 1 | `MSC-A` | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited Force-Multiplier) | Prometheus, Tartarus | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Automated program exploration is the deterministic engine underneath every credible Cyber Reasoning System (CRS). While large language models excel at semantic code comprehension, harness scaffolding, and root-cause summarization, stochastic token generation alone cannot reliably exhaust deep state machines, satisfy multi-byte cryptographic checksums, or systematically explore thousands of execution paths per second across multi-million-line C, C++, Rust `unsafe`, and JVM codebases. The **DARPA AI Cyber Challenge (AIxCC)** finals in August 2025 proved this synthesis empirically: top-performing autonomous CRSs—including Team Atlanta's `Atlantis` and Trail of Bits' `Buttercup`—achieved their `86%` synthetic discovery rate (`54/63` vulnerabilities across `>54M` lines of code) and uncovered `18` real-world bugs (`6` C, `12` Java) precisely by fusing high-throughput coverage-guided fuzzers (`libFuzzer`, `LibAFL`, `Jazzer`), sanitizers, and selective symbolic execution with LLM-driven harness synthesis and target prioritization.

Graduates entering security engineering and frontier research between 2029 and 2035 will operate in an environment where naive greybox fuzzing against public OSS-Fuzz harnesses yields rapidly diminishing returns. Memory-safe migrations—illustrated by Linux kernel Rust exiting experimental status in December 2025, Cloudflare FL2 replacing Nginx/LuaJIT, and Google reducing Android memory-safety bugs below `20%`—shift high-impact vulnerability discovery toward **logical invariant violations, FFI boundary errors, concurrency races** (exemplified by the first mainline Linux Rust CVE, `CVE-2025-68260`, in `rust_binder`), **stateful network and storage protocols**, and **deep parser bugs hidden behind tight branch predicates**. Reaching those states requires engineers who understand fuzzing and symbolic execution down to LLVM IR passes, dynamic binary instrumentation trampolines, SMT bit-vector encodings, and attack-graph distance metrics.

`CHU-6A1` establishes the first foundational pillar of **M.Sc. Track A**. Rather than treating fuzzers and symbolic engines as opaque command-line tools, graduate students construct a modular hybrid exploration engine in Rust using **LibAFL**, compile concolic instrumentation directly into target binaries via **SymCC**-style LLVM passes, model memory and path predicates for SMT solvers (`Z3`, `CVC5`, `Bitwuzla`), apply topological attack-graph distance guidance to direct exploration toward high-value sinks, and integrate audited LLM harness-generation loops inside the air-gapped **Prometheus** and **Tartarus** ranges.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6A1` (`>= 85%` of course content) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (Modular Greybox & Grammar-Aware Fuzzing Architecture):** Design, implement, and benchmark high-throughput coverage-guided fuzzers by composing custom observers, edge/value-profile feedbacks, power schedules, structure-aware grammar mutators, and snapshot/in-process executors in a modular Rust architecture (`LibAFL`).
2. **ILO-2 (Compiler Instrumentation, Binary Lifting & Dynamic Taint Analysis):** Construct custom LLVM compiler passes and dynamic binary instrumentation (DBI) pipelines for C, C++, Rust `unsafe`, and stripped binary targets, combining compile-time sanitizer checks (`ASan`, `UBSan`, `MSan`, `TSan`) with byte-level dynamic taint propagation to isolate input bytes governing critical sinks.
3. **ILO-3 (Symbolic & Concolic Execution Semantics):** Formalize symbolic execution over control-flow graphs and SSA intermediate representations, implementing path-condition collection, flat versus segmented symbolic memory models, loop-bounding heuristics, and compiled concolic execution (`SymCC` paradigm) to eliminate interpreter overhead.
4. **ILO-4 (SMT Bit-Vector & Array Constraint Solving):** Translate machine-level arithmetic, overflow semantics, pointer aliasing, and floating-point predicates into quantifier-free SMT-LIB2 theories (`QF_ABV`, `QF_AUFBV`), optimizing solver latency through constraint slicing, counterexample caching, and incremental solving.
5. **ILO-5 (Hybrid Directed Exploration & Reachability Modeling):** Synthesize selective hybrid fuzzers (`Driller` paradigm) guided by interprocedural call-graph distance metrics and topological attack-graph reachability analysis, preventing path explosion while systematically solving magic-byte guards and nested state transitions.
6. **ILO-6 (LLM-Augmented Harness Engineering & Rigorous Empirical Evaluation):** Orchestrate Tier 1 LLM agents to synthesize valid fuzzing harnesses, protocol dictionaries, and seed corpora for complex multi-file libraries, rigorously evaluating coverage and bug-finding gains with statistical significance tests while enforcing isolated synthetic lab safety and coordinated disclosure duties.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Five-Phase Hybrid Engine Signature Lab (`Build`, `Defend`) | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-3`, `ILO-4` | Weekly Solver Benchmarks + Directed Research Report (`Prove`) | Cybersecurity Researcher |
| `ILO-5` | Hybrid Engine Lab (`Build`, `Break`) + Tier 0 Oral Defence | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-6` | Hybrid Engine Lab (`Break`, `Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, Semester 0):** Confirms graduate-level proficiency in C/Rust memory layouts, x86-64/ARM64 assembly and ELF internals, discrete logic, probability theory, and foundational theorem-proving/SAT reasoning required to construct compiler passes and SMT encodings from Week 1.

### Math-to-Metal Traceability Chain

`CHU-6A1` links mathematical logic and statistical decision theory directly to machine instructions, compiler IR, and downstream Track A modules:

1. **Propositional & First-Order Theories (`QF_ABV`) $\to$ LLVM IR & CPU Semantics:** Bit-vector width matching, signed vs. unsigned two's-complement wraparound, and read-over-write McCarthy array axioms translate directly into whether an SMT solver produces a valid byte sequence triggering a real integer truncation in compiled x86-64 code.
2. **Graph Theory & Markov Power Schedules $\to$ Edge-Coverage Entropy:** Viewing greybox fuzzing as a stochastic exploration over a program's control-flow graph links multi-armed bandit scheduling (e.g., `AFLFast` / `Entropic` information-theoretic energy allocation) directly to CPU execution throughput (`execs/sec`) on Prometheus nodes.
3. **Topological Vulnerability Analysis (TVA) & MDL Reachability Graphs $\to$ Directed Concolic Triage:** Adapting formal topological attack-graph modeling and linear-time Minimum Description Length (MDL) adjacency-matrix clustering (Noel, Jajodia et al., AFRL-RI-RS-TR-2010-078) from multi-hop network reachability down to interprocedural program call graphs enables directed fuzzers to prioritize reachable, security-critical sinks over unreachable dead code.
4. **Binary Structure & Disassembly Fidelity (`Andriesse`) $\to$ Stripped-Target Instrumentation:** Understanding ELF64 section-versus-segment views, lazy `.plt`/`.got.plt` dynamic binding, and linear-sweep versus recursive-traversal disassembly failure modes ensures dynamic binary instrumentation (Intel Pin / QEMU / `libdft` taint propagation) never desynchronizes across inline jump tables or indirect branches.
5. **Downstream Track A Integration (`CHU-6A2`, `CHU-6A6`):** Every Proof-of-Vulnerability (PoV) input, coverage bitmap, and path constraint generated in `CHU-6A1` serves as the deterministic evidence substrate consumed by multi-agent CRS orchestrators in `CHU-6A2` and formal autonomous patch verifiers in `CHU-6A6`.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours), `CHU-6A1` advances systematically from greybox internals through compiled concolic execution, directed hybrid synthesis, and adversarial benchmark hardening:

| Week | Module Topic & Theoretical Foundations | Prometheus / Tartarus Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Program Analysis Landscape: Static vs. Dynamic vs. Symbolic; Soundness, Completeness & DARPA AIxCC Lessons | Configure isolated Prometheus Rust/LLVM toolchain and Tartarus synthetic target suite (C17, Rust `unsafe`, Java/JVM) | Lab Environment Attestation & Baseline Coverage Audit |
| 2 | Greybox Fuzzing Internals: Edge Bitmaps, Collision Mitigation, Forkserver, Persistent Mode & In-Process Execution | Build minimal coverage-guided fuzzer using `LibAFL` components (MapObserver, MaxMapFeedback, StdScheduledMutator) | Weekly Benchmark 1 (Throughput & Map Collision Study) |
| 3 | Power Schedules & Corpus Distillation: Exponential Schedules, Information-Theoretic Energy Allocation (`Entropic`) & Minimization | Implement custom information-theoretic corpus scheduler in `LibAFL` and benchmark edge discovery across 10 randomized seeds | Weekly Benchmark 2 (Mann-Whitney U Coverage Analysis) |
| 4 | Structure-Aware, Grammar & Stateful Protocol Fuzzing: AST/Protobuf Mutators, Snapshot Restoration & Differential Oracles | Build grammar-aware mutator and state-snapshot harness for a synthetic TLV/ASN.1 binary network parser in Tartarus | Signature Lab Milestone 1 (Modular Fuzzer Core) |
| 5 | Sanitizers & Custom Bug Oracles: `ASan`, `UBSan`, `MSan`, `TSan`, `Jazzer` & Differential Semantic Invariants | Write custom LLVM sanitizer pass detecting synthetic allocator/logic invariant violations beyond classical crashes | Weekly Benchmark 3 (Oracle Overhead vs. Sensitivity) |
| 6 | Binary Lifting, Disassembly & Dynamic Binary Instrumentation (DBI): ELF Internals, CFG Recovery & QEMU/Frida Instrumentation | Instrument stripped synthetic x86-64 binaries without source access; compare DBI overhead against compile-time instrumentation | Lab Deliverable (Stripped Binary Fuzzing Harness) |
| 7 | Dynamic Taint Analysis (DTA): Shadow Memory, Implicit Flows, Over-/Under-Tainting & Input-to-State (`RedQueen`) Bypass | Implement byte-level taint tracking and input-to-state comparison logging to bypass multi-byte magic headers and CRC checks | Signature Lab Milestone 2 (I2S & Taint Integration) |
| 8 | Foundations of Symbolic Execution: Symbolic State, Path Conditions, Search Strategies & Interpreter Bottlenecks (`KLEE`, `angr`) | Analyze classic symbolic execution scaling limits (path explosion, solver stalls) on synthetic branch-dense C/binary targets | Mid-Term Diagnostic Audit (Formative Technical Review) |
| 9 | SMT Theories for Systems Code: Bit-Vectors (`QF_BV`), Arrays (`QF_ABV`), Symbolic Pointer Models & Constraint Slicing | Encode pointer aliasing, heap-offset bounds, and modular arithmetic in SMT-LIB2; profile solver caching and slicing speedups | Weekly Benchmark 4 (SMT Memory Model Comparison) |
| 10 | Compiled Concolic Execution (`SymCC` Paradigm): Eliminating Interpreter Overhead via LLVM IR Symbolic Calls | Implement a lightweight LLVM IR pass emitting symbolic expression hooks alongside native execution for concolic tracing | Signature Lab Milestone 3 (Compiled Concolic Backend) |
| 11 | Hybrid Fuzzing (`Driller` Paradigm) & Compartmentalization: Stall Detection, Selective Concolic Handoff & Seed Synchronization | Wire `LibAFL` fuzzer to concolic solver worker via shared corpus queue; trigger solver strictly on stalled coverage frontiers | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | Directed Fuzzing & Topological Reachability: Interprocedural Call Graphs, Distance Metrics & Attack-Graph Prioritization | Compute harmonic distance weights from entry points to annotated security sinks; measure time-to-exposure reduction | Directed Reachability Research Report Draft |
| 13 | LLM-Assisted Harness Synthesis & Seed Bootstrapping: Extracting API Preconditions, Fixing Build Failures & Guarding Against Hallucinations | Orchestrate Tier 1 local Prometheus LLM agent to synthesize harnesses for multi-file synthetic C/Java libraries with signed prompt logs | Harness Synthesis Audit & Rejection Log |
| 14 | Adversarial Anti-Fuzzing & Solver Traps (`Break`): Path-Explosion Bombs, Hash/Crypto Barriers, Environment Fingerprinting & Coverage Pollution | Execute `Break` phase against peer hybrid engines in Tartarus using synthetic anti-analysis constructs and malformed grammars | Break Phase Adversarial Evaluation Report |
| 15 | Hardening Exploration Pipelines (`Defend`) & Crash Deduplication: Stack-Hash Pitfalls, Root-Cause Clustering & Reproducible PoV Containers | Harden hybrid engine against peer solver traps, timeout bombs, and noisy deduplication; pass automated Tartarus stress battery | Signature Lab Final (`Defend` + `Litigate` Dossier) |
| 16 | Coordinated Disclosure, Dual-Use Controls & Empirical Statistical Hygiene (`Litigate`): Klees et al. Standards, CRA Art. 14 & Mock Vivas | Deliver final Directed Research Report, synthetic CVD advisory, and conduct timed Tier 0 live oral defense rehearsals | Final Research Report + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Harness Audit and M.Sc. Semester 1 synthesis.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6A1` is the **Hybrid Exploration Crucible**, executed across isolated **Prometheus** compute nodes and **Tartarus** bare-metal sandboxes. Students build an end-to-end modular hybrid fuzzer and concolic engine targeting a synthetic multi-language benchmark corpus (`C17` binary protocol parser, `Rust unsafe` FFI wrapper, and `JVM` bytecode deserializer) with zero external internet access.

### Build

Students engineer **Cerberus-Lite**, a production-structured hybrid vulnerability discovery engine in Rust and C++/LLVM consisting of four tightly integrated subsystems:

1. **Modular `LibAFL` Greybox Engine:** Implements persistent in-process execution, `64 KB` hit-count edge maps, comparison-operand logging (`CmpLog` / input-to-state replacement), a grammar-aware structured mutator for nested TLV/frame formats, and an entropy-weighted corpus power schedule.
2. **Compiled Concolic Tracer (`SymCC`-Style Pass):** An LLVM instrumentation pass that lowers arithmetic, bitwise, and branch instructions into parallel runtime calls constructing an SMT expression DAG (`QF_ABV`), writing negated branch constraints to an asynchronous work queue while running the target at near-native speed.
3. **Selective Hybrid Coordinator (`Driller` Logic):** Monitors rolling coverage velocity and branch-stall counters; only when the greybox fuzzer plateaus across a configurable mutation budget does the coordinator dispatch the highest-reachability frontier seed (ranked via static interprocedural call-graph distance) to the SMT worker pool (`Z3`/`Bitwuzla` with strict per-query memory and wall-clock budgets).
4. **Tier 1 Audited Harness Synthesizer:** A constrained local Prometheus LLM workflow that inspects synthetic header files and unit tests to draft `LLVMFuzzerTestOneInput` harnesses, automatically verifying compilation, sanitizer linkage, non-trivial edge coverage (`>15%` basic-block reachability), and zero harness-induced false positives before accepting a harness into the fuzzing farm.

### Prove

Before adversarial evaluation, students formally verify three core mathematical and soundness invariants of their engine:

1. **Concolic Path-Condition Soundness Lemma:** Prove for the supported integer, shift, and load/store subset of LLVM IR that every concrete execution trace $\tau$ satisfying path predicate $\Phi(\tau)$ maps to an SMT formula whose model $m \models \Phi(\tau)$ reproduces identical concrete branch outcomes up to the negated pivot branch (assuming deterministic single-threaded execution and absence of unmodeled external I/O).
2. **Constraint-Slicing Equivalence:** Prove that backward data-dependency slicing on the symbolic expression DAG removes only constraints disjoint from the transitive cone of influence of the negated branch predicate, preserving satisfiability equivalence while bounding solver formula size.
3. **Statistical Rigor Proof (Anti-Anecdotal Evaluation):** Demonstrate via `>= 20` independent randomized trials per configuration (following the empirical methodology of Klees et al., CCS 2018) using the **Mann-Whitney $U$ test** ($p < 0.01$) and **Vargha-Delaney $\hat{A}_{12}$ effect size** that hybrid concolic-plus-directed scheduling strictly outperforms unguided greybox baselines on deep-branch synthetic targets.

### Break

During Weeks 14–15, teams enter a structured **Tartarus Cross-Evaluation**. Each team receives a peer team's hybrid engine and deploys **four defender-framed adversarial evaluation targets** (strictly synthetic, intentionally constructed stress benchmarks) designed to expose hidden architectural weaknesses:

1. **Symbolic Path-Explosion & Nonlinear Solver Trap:** A synthetic parser embedding a bounded loop with data-dependent symbolic array indices and a multiplicative mixing step that stalls naive concolic workers lacking solver timeouts, slicing, or concrete fallback.
2. **State-Space & Coverage-Map Saturation Target:** A synthetic multi-step protocol state machine where naive edge-bitmap hashing suffers hash collisions and where missing snapshot reset leaks heap state across fuzz iterations, causing non-reproducible "phantom" crashes.
3. **Harness False-Positive Injection:** A synthetic library API with strict caller preconditions (pointer alignment, length bounds, initialization order) designed to test whether a peer's Tier 1 LLM harness generator invents invalid caller states that produce spurious `ASan` crashes rather than genuine library vulnerabilities.
4. **Crash Deduplication Collapse:** A target triggering two distinct root-cause vulnerabilities through a shared utility allocator wrapper, testing whether naive top-3 stack-frame hashing silently merges distinct bugs into one bucket.

### Defend

Teams diagnose every failure uncovered by the `Break` phase and harden **Cerberus-Lite** until it passes the automated Tartarus verification gauntlet:

- **Bounded Concolic Resilience:** Enforce strict per-branch solver budgets (`<= 500 ms`), expression-depth caps, concrete array-index fallback (concretization with soundness logging), and constraint-cache memoization so solver traps never starve the greybox core.
- **Deterministic Isolation & Hermetic Replay:** Enforce clean per-iteration state reset, deterministic seed/RNG pinning, and reproducible minimal Proof-of-Vulnerability (PoV) reproducer bundles with exact sanitizer traces and container digests.
- **Precondition-Verified Harness Gating:** Reject any LLM-generated harness that fails static contract validation, crashes on valid seed corpora, or fails to cover genuine library entry points; maintain complete signed prompt/rejection audit trails.
- **Semantic Root-Cause Deduplication:** Replace fragile top-$k$ stack hashing with sanitizer-origin plus dynamic backward-slice root-cause clustering, verified against ground-truth synthetic bug IDs.

### Litigate

Automated discovery tools sit at the center of European product-liability and dual-use governance. Each student submits a concise **Vulnerability Discovery Governance & Disclosure Dossier**:

- **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Notification Simulation:** Given a synthetic critical memory-safety finding discovered by `Cerberus-Lite` in a mock EU-shipped embedded library, prepare a structured **Art. 14** 24-hour early warning and 72-hour vulnerability notification aligned with ENISA Single Reporting Platform (NL MijnNCSC) schemas, alongside open-source software steward documentation relevant to **Art. 24(3)** (active December 11, 2027).
- **Linux Foundation CVD Advisory:** Produce a complete coordinated vulnerability disclosure package (reproducible minimal PoV input, root-cause invariant violation, sanitized trace, and recommended patch sketch) adhering to standard 90-day embargo norms.
- **Export-Control & Dual-Use Memo:** Analyze the exact legal boundary separating defensive fuzzing/symbolic verification engines from controlled "intrusion software" under **EU Dual-Use Regulation (EU) 2021/821** (noting the November 20, 2026 Annex I replacement and explicitly flagging the requirement for formal export-counsel review regarding Wassenaar intrusion-software exemptions prior to external release).

---

## Assessment & Rubric

Grading balances systems-engineering execution, mathematical rigor in program analysis, and unassisted Tier 0 oral mastery. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Hybrid Engine Signature Lab** | `45%` | `Build` + `Prove` + `Break` + `Defend` + `Litigate` across Prometheus/Tartarus (`LibAFL` + LLVM concolic pass + audited harness loop) | `>= 65%` |
| **Tier 0 Oral Defence & Live Harness Audit** | `25%` | 25-minute individual closed-book interrogation (RF-shielded room, zero AI) on own LLVM pass, SMT formulas, and live code perturbation | `>= 65%` |
| **Directed Reachability & SMT Research Report** | `20%` | 6-page publication-style empirical paper (IEEE S&P / USENIX format) with `>= 20`-trial statistical significance proofs & artifact package | `>= 60%` |
| **Weekly Instrumentation & Solver Benchmarks** | `10%` | Bi-weekly reproducible profiling benchmarks & signed Git provenance checks | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; prerequisite for `CHU-6A6` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Hybrid Engine Systems Engineering** | High-throughput `LibAFL` + compiled concolic backend runs cleanly across C/Rust/JVM targets with zero state leaks and verified PoVs | Functional hybrid pipeline discovers majority of synthetic bugs; minor solver-budget or scheduler inefficiencies | Greybox fuzzer works, but concolic integration stalls or lacks selective handoff heuristics | Engine fails to compile, relies on unverified external scripts, or cannot reproduce crashes |
| **Formal SMT & Statistical Rigor** | Airtight path-condition soundness lemma, clean `QF_ABV` encoding, `>=20`-trial Mann-Whitney $U$ + $\hat{A}_{12}$ statistical analysis | Sound core SMT encoding and multi-trial evaluation with minor edge-case omissions (e.g., signed overflow or memory aliasing) | Single-run coverage charts without significance testing or imprecise bit-vector semantics | Anecdotal claims, invalid SMT constraints, or unverified LLM-generated code |
| **Adversarial Resilience & Harness Hygiene** | Defeats all 4 peer stress traps; automated precondition gate catches 100% of synthetic invalid harnesses with signed audit log | Mitigates 3 of 4 traps; solid harness review with minor deduplication noise | Vulnerable to solver timeout starvation or non-deterministic corpus replay | Fails under peer stress targets or ships false-positive crashes as genuine findings |
| **Tier 0 Oral Defence** | Derives `QF_ABV` array/bit-vector rules and LLVM instrumentation semantics live; diagnoses injected pass bug in `< 3 min` | Accurately explains own Rust/LLVM code and statistical tests with brief prompting | Confuses symbolic memory concretization trade-offs or cannot trace taint propagation | Cannot explain own submitted engine or LLM audit log (triggers integrity inquiry) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners probe understanding without AI or notes using questions drawn from and perturbed around the following 10 prompts:

1. **Compiled vs. Interpreted Symbolic Execution (`SymCC` vs. `KLEE`):** *Explain mechanically why compiling symbolic expression tracking directly into LLVM IR (`SymCC`) outperforms bitcode interpretation (`KLEE`) by orders of magnitude. What exact price do you pay in path-forking flexibility, and how does hybrid fuzzing compensate for that trade-off?*
   - *Expected Mastery:* Explains native CPU execution without interpreter dispatch loop, single-path concolic tracing vs. multi-state interpreter forking, and how `LibAFL` handles broad exploration while concolic tracing resolves narrow branch predicates.
2. **Symbolic Memory Models & Pointer Aliasing:** *Suppose a synthetic C target executes `buf[i] = x; if (buf[j] == 0x42)` where both `i` and `j` are symbolic input bytes. Compare how a flat McCarthy `QF_ABV` array model encodes this versus eager address concretization, explaining both soundness and solver complexity.*
   - *Expected Mastery:* Writes `select(store(M, i, x), j) == 0x42`, explains exponential case-splitting if concrete pointers are forked vs. array-theory overhead, and identifies when partial concretization introduces false negatives (unsoundness).
3. **Bit-Vector Overflow & Sign-Extension Hazards:** *Inspect a 4-line C length check `if (len + hdr_sz < MAX)` compiled on x86-64. Write the exact `QF_BV` constraint that reveals integer wraparound for 32-bit unsigned operands, and explain what happens if a buggy translator models integer addition over unbounded mathematical integers (`QF_LIA`) instead.*
   - *Expected Mastery:* Shows `bvadd` modulo $2^{32}$ wraparound allows `len = 0xFFFFFFFC`, whereas unbounded `QF_LIA` proves the branch unreachable and misses the real memory corruption.
4. **Edge-Bitmap Collisions & Coverage Feedback:** *In AFL-style edge instrumentation (`cur = hash(loc); map[cur ^ prev]++; prev = cur >> 1`), why is the right shift `prev >> 1` essential, and how do hash collisions degrade fuzzing on million-line targets? How does `LibAFL` or LLVM `SanitizerCoverage` (`trace-pc-guard`) eliminate collisions?*
   - *Expected Mastery:* Explains preserving directionality (`A->B` vs. `B->A`) and self-loops (`A->A`), birthday-paradox collisions on fixed 64 KB maps, and compiler-assigned unique sequential guard IDs (`__sanitizer_cov_trace_pc_guard`).
5. **Input-to-State (`CmpLog` / `RedQueen`) vs. SMT Solving:** *When facing a 64-bit magic header check `memcmp(hdr, "CHU_V11!", 8) == 0` versus a 32-bit CRC checksum versus an algebraic linear constraint `a * 3 + b == 0x1337`, rank which checks are best solved by `CmpLog` dictionary mutation versus concolic SMT solving, and justify why.*
   - *Expected Mastery:* Explains `CmpLog` solves direct equality/comparison checks in microseconds with zero SMT overhead, SMT excels at algebraic/coupled constraints, and cryptographic hashes resist both (requiring patch-out/symbolic modeling in test harnesses).
6. **Dynamic Taint Analysis Implicit-Flow Blind Spot:** *Construct a 3-line C snippet where a tainted input byte fully controls an output byte, yet standard data-flow taint propagation marks the output untainted. Explain why propagating control-dependency taint globally causes catastrophic over-tainting.*
   - *Expected Mastery:* Provides `if (in == 'A') out = 1; else out = 0;` (control-flow/implicit flow), explains why tainting everything inside tainted branches floods all downstream variables, and discusses selective taint policies.
7. **Statistical Evaluation Hygiene (Klees et al.):** *A student reports that their new hybrid scheduler found 4 bugs in a single 24-hour run compared to 2 bugs for baseline `LibAFL`, claiming a 2× speedup. Diagnose three distinct statistical and experimental errors in this claim and design a valid evaluation protocol.*
   - *Expected Mastery:* Identifies stochastic seed variance, single-trial invalidity, arbitrary short timeouts, and seed-corpus sensitivity; specifies `>= 20` trials, fixed common seeds, Mann-Whitney $U$ significance testing, and Vargha-Delaney $\hat{A}_{12}$ effect size.
8. **LLM Harness Hallucination & Precondition Violations:** *During `CHU-6A1`, an LLM generates a fuzzing harness that passes a raw unvalidated `uint8_t*` buffer directly into an internal helper function `parse_trusted_node(Node* n)` that assumes caller-enforced non-null invariants. Why is the resulting `ASan` segfault not a valid vulnerability, and what automated checks reject such harnesses?*
   - *Expected Mastery:* Distinguishes genuine API-boundary bugs from harness precondition violations; proposes header/visibility scoping (`public` API surface only), corpus smoke validation, and static contract checks before accepting crashes.
9. **Directed Fuzzing Distance Metrics:** *Explain how harmonic-mean basic-block distance to a target sink differs from arithmetic-mean distance when a function has both a short direct path and a long fallback path to the sink. Why does directed fuzzing still require exploring non-zero-distance branches?*
   - *Expected Mastery:* Explains harmonic mean preserves proximity to the shortest path rather than being diluted by distant branches, while some off-path setup branches are necessary to satisfy preconditions (state setup) before entering the target call chain.
10. **Live LLVM Pass Perturbation:** *Examiner opens the student's submitted LLVM instrumentation pass and comments out the basic-block phi-node handling or swaps signed `sdiv` with unsigned `udiv` in the symbolic hook emission. Trace the exact failure mode on a synthetic loop target and prove whether your unit tests detect it.*
    - *Expected Mastery:* Demonstrates authentic personal authorship by tracing SSA dominance/phi breakage or incorrect signed-division SMT models immediately on the whiteboard.

---

## AI Policy

`CHU-6A1` operates under **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** for studio engineering and research, paired with **Tier 0 (Air-Gapped)** verification for summative oral mastery:

- **Permitted & Required Tier 1 Orchestration:** Students are explicitly encouraged to deploy local open-weights models on the **Prometheus** cluster to generate fuzzing harnesses, protocol grammars, SMT debugging scripts, and corpus seeds—mirroring real CRS architectures (`Atlantis` and `Buttercup`). Every Tier 1 session MUST emit a cryptographically signed Git provenance commit and structured prompt/agent audit log documenting accepted, edited, and rejected AI outputs.
- **Zero-Trust Verification Rule:** Consistent with ISC2 2026 findings (`64%` of practitioners are held accountable when AI outputs fail) and DARPA AIxCC engineering discipline, no LLM-generated harness, solver translation, or bug report is trusted until verified deterministically by compilers, sanitizers, and reproducible PoV replay.
- **Tier 0 Assessment & EU AI Act Compliance:** The 25-minute Individual Oral Defence runs strictly in **Tier 0** (RF-shielded room, zero AI assistance). No automated emotion-recognition or opaque AI grading is used (**EU AI Act Art. 5** prohibition); any formative practice-viva tool adheres strictly to **Art. 50** upfront AI disclosure (active August 2, 2026) and **Annex III** conformity prior to December 2, 2027, with human faculty holding exclusive authority over all summative grades.

---

## Safety & Dual-Use Scope

Automated vulnerability discovery sits directly on a dual-use boundary; `CHU-6A1` enforces strict defensive framing and containment:

- **Synthetic Isolated Targets Only:** All fuzzing campaigns, dynamic binary instrumentation, symbolic solvers, and crash reproductions execute exclusively against instructor-curated synthetic benchmarks or approved offline open-source snapshots inside air-gapped **Tartarus** and **Prometheus** sandboxes with hardware kill-switches. Scanning, fuzzing, or probing live external networks or production services is strictly prohibited under the **CHU Adversarial Covenant**.
- **No Weaponized Exploitation:** `CHU-6A1` focuses strictly on **vulnerability discovery, root-cause invariant localization, reproducible crash PoVs, and defensive oracle design**. Weaponized exploit chains, ROP payload generators, evasion loaders, and post-exploitation implants are completely out of scope.
- **Dual-Use Export Governance:** All course materials and student artifacts comply with **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026), including Intangible Technology Transfer (ITT) screening for visiting non-EU researchers and mandatory legal-counsel review before any public release touching Wassenaar "intrusion software" boundaries. Any real vulnerability accidentally uncovered during authorized open-source evaluation follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** norms.

---

## Readings & Resources

### Primary Books & Monographs (Incl. Curated Research Library)
1. **Dennis Andriesse**, *Practical Binary Analysis: Build Your Own Linux Tools for Binary Instrumentation, Analysis, and Disassembly* (No Starch Press, 2019; ISBN `978-1-59327-912-7`) — Core reference for ELF64/PE32+ internals, `.plt`/`.got.plt` lazy binding, linear-sweep vs. recursive-traversal disassembly, `libbfd` loaders, Intel Pin DBI (including PathArmor CFI context), `libdft` dynamic taint analysis, and `Triton`/Z3 symbolic execution.
2. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation* (Springer Nature, 2024; DOI `10.1007/978-3-031-54827-7`) — Peer-reviewed open-access analysis of vulnerable AI-generated code (Ch. 9), fuzzing/harness exposure trade-offs, and dual-role autonomous security dynamics (Ch. 26).
3. **George Mason University (Steven Noel, Sushil Jajodia, et al.)**, *Advanced Cyber Attack Modeling, Analysis, and Visualization* (Final Technical Report `AFRL-RI-RS-TR-2010-078`, Air Force Research Laboratory, Information Directorate, March 2010) — Formal Topological Vulnerability Analysis (TVA), transitive-closure reachability matrices, and parameter-free MDL adjacency-matrix clustering adapted in `CHU-6A1` to interprocedural sink prioritization.
4. **Allen Harper, Ryan Linn, Stephen Sims, Michael Baucom, Huáscar Tejeda, Daniel Fernandez, and Moses Frost**, *Gray Hat Hacking: The Ethical Hacker's Handbook* (6th ed., McGraw-Hill, 2022) — Conceptual defender-framed taxonomy of memory-corruption root causes and fuzzing harness engineering (used strictly for defensive root-cause analysis).
5. **Andreas Zeller, Rahul Gopinath, Marcel Böhme, Gordon Fraser, and Christian Holler**, *The Fuzzing Book* (CISPA Helmholtz Center for Information Security, Open Textbook) — Freely available at [https://www.fuzzingbook.org/](https://www.fuzzingbook.org/).

### Seminal Peer-Reviewed Papers & Benchmarks
6. **Andrea Fioraldi, Dominik Maier, Dongjia Zhang, and Davide Balzarotti**, *LibAFL: A Framework to Build Modular and Reusable Fuzzers*, ACM CCS 2022 — [https://doi.org/10.1145/3548606.3560602](https://doi.org/10.1145/3548606.3560602).
7. **Sebastian Poeplau and Aurélien Francillon**, *Symbolic Execution with SymCC: Don't Interpret, Compile!*, USENIX Security 2020 (pp. 181–198, ISBN `978-1-939133-17-5`) — [https://www.usenix.org/conference/usenixsecurity20/presentation/poeplau](https://www.usenix.org/conference/usenixsecurity20/presentation/poeplau).
8. **Nick Stephens, John Grosen, Christopher Salls, Andrew Dutcher, Ruoyu Wang, Jacopo Corbetta, Yan Shoshitaishvili, Christopher Kruegel, and Giovanni Vigna**, *Driller: Augmenting Fuzzing Through Selective Symbolic Execution*, NDSS 2016 — [https://www.ndss-symposium.org/ndss2016/ndss-2016-programme/driller-augmenting-fuzzing-through-selective-symbolic-execution/](https://www.ndss-symposium.org/ndss2016/ndss-2016-programme/driller-augmenting-fuzzing-through-selective-symbolic-execution/).
9. **Cristian Cadar, Daniel Dunbar, and Dawson Engler**, *KLEE: Unassisted and Automatic Generation of High-Coverage Tests for Complex Systems Programs*, USENIX OSDI 2008 — [https://www.usenix.org/legacy/events/osdi08/tech/full_papers/cadar/cadar.pdf](https://www.usenix.org/legacy/events/osdi08/tech/full_papers/cadar/cadar.pdf).
10. **Yan Shoshitaishvili, Ruoyu Wang, Christopher Salls, Nick Stephens, Mario Polino, Andrew Dutcher, John Grosen, Siji Feng, Christophe Hauser, Christopher Kruegel, and Giovanni Vigna**, *SoK: (State of) The Art of War: Offensive Techniques in Binary Analysis (`angr`)*, IEEE S&P 2016.
11. **Sang Kil Cha, Thanassis Avgerinos, Alexandre Rebert, and David Brumley**, *Unleashing Mayhem on Binary Code*, IEEE S&P 2012 (DOI `10.1109/SP.2012.31`).
12. **George Klees, Andrew Ruef, Benji Cooper, Shiyi Wei, and Michael Hicks**, *Evaluating Fuzz Testing*, ACM CCS 2018 — [https://doi.org/10.1145/3243734.3243804](https://doi.org/10.1145/3243734.3243804).
13. **Taesoo Kim, HyungSeok Han, Soyeon Park, Dae R. Jeong, Dohyeok Kim, et al. (Team Atlanta)**, *ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System* (2025) — [https://arxiv.org/abs/2509.14589](https://arxiv.org/abs/2509.14589); **Trail of Bits**, *Buttercup Open-Source CRS* (August 2025) — [https://blog.trailofbits.com/2025/08/08/buttercup-is-now-open-source/](https://blog.trailofbits.com/2025/08/08/buttercup-is-now-open-source/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6A1` (`volatile_pct: 15`, strictly `<= 18%`) consists of dated frontier toolchains, empirical CRS baselines, and regulatory case studies refreshed annually via Git-versioned Curriculum-CI without altering the NVAO-locked ILOs above:

- **AIxCC Post-Mortem Fuzzing Baselines (`2026-12-29`):** Concrete lab configurations track the open-source fuzzing and harness-synthesis components released after the August 2025 DARPA AIxCC finals (`Atlantis` multi-language C/Java orchestration and `Buttercup`'s cost-effective `libFuzzer` + non-reasoning LLM harness loop, which achieved `>90%` patch/triage accuracy at `$181/point`).
- **Memory-Safe Target Evolution:** Tracks concurrency and `unsafe`-FFI bug classes emerging as critical infrastructure migrates to Rust (anchored in mainline Linux kernel Rust leaving experimental status in December 2025 and the first kernel Rust concurrency flaw, `CVE-2025-68260` in `rust_binder`), motivating custom `TSan`/concurrency fuzzing oracles alongside classical `ASan`.
- **LLM-Generated Harness Benchmarking:** Tracks current open-weights code models deployed locally on Prometheus nodes for harness synthesis against synthetic C/Rust/JVM targets, paired with active **EU CRA Art. 14** (`11 September 2026`) and **Art. 24(3)** (`11 December 2027`) open-source vulnerability reporting workflows. *(Note: Specific 2026 minor release numbers of `Z3`, `CVC5`, and `Bitwuzla` are pinned per-semester inside reproducible Foundry Nix lockfiles rather than hardcoded in charter prose.)*

---

## Diagrams

### Hybrid Exploration Engine Architecture (`Cerberus-Lite`)

```mermaid
flowchart TB
    subgraph INPUT["Target & Audited Tier 1 Bootstrapping"]
        SRC["Synthetic C / Rust / JVM Target"]
        LLM["Local Prometheus LLM<br/>Harness & Grammar Synthesizer<br/>(Signed Prompt Audit Log)"]
        GATE["Deterministic Harness Gate<br/>(Compile + Coverage + Contract Check)"]
    end

    subgraph FUZZ["High-Throughput Greybox Core (LibAFL)"]
        EXEC["In-Process / Persistent Executor<br/>+ ASan / UBSan / TSan Oracles"]
        OBS["Edge Map + CmpLog Observers"]
        SCHED["Directed Entropy Power Schedule<br/>(Call-Graph Distance Weights)"]
        CORP[("Shared Synchronized Corpus")]
    end

    subgraph CONC["Selective Compiled Concolic Worker (SymCC-Style)"]
        STALL["Frontier Stall Detector"]
        TRACE["LLVM IR Symbolic Expression Tracer"]
        SLICE["Backward Dependency Slicer"]
        SMT["Bounded SMT Solver Pool<br/>(QF_ABV, <=500ms/branch)"]
    end

    subgraph OUT["Verified Evidence & Governance"]
        POV["Minimized Reproducible PoV<br/>+ Root-Cause Cluster ID"]
        NEXT["Handoff to CHU-6A2 CRS &<br/>CHU-6A6 Patch Verification"]
    end

    SRC --> LLM --> GATE --> EXEC
    CORP --> SCHED --> EXEC --> OBS --> CORP
    OBS --> STALL
    STALL -->|"Plateau on Deep Branch"| TRACE --> SLICE --> SMT
    SMT -->|"Solved New Seed"| CORP
    EXEC -->|"Sanitizer / Oracle Trigger"| POV --> NEXT
```

### Five-Phase Signature Lab Workflow (`CHU-6A1`)

```mermaid
flowchart LR
    B["1. BUILD<br/>LibAFL Fuzzer + LLVM<br/>Concolic Pass +<br/>Tier 1 Harness Gate"] --> P["2. PROVE<br/>Path-Condition Soundness,<br/>Slicing Equivalence &<br/>20-Trial Mann-Whitney U"]
    P --> BR["3. BREAK (Tartarus)<br/>4 Peer Stress Traps:<br/>Solver Bomb · Map Collision<br/>Invalid Harness · Stack Collapse"]
    BR --> D["4. DEFEND<br/>500ms Solver Caps,<br/>Hermetic Reset &<br/>Semantic Deduplication"]
    D --> L["5. LITIGATE & VIVA<br/>CRA Art. 14 + CVD Dossier<br/>EU 2021/821 Export Memo +<br/>25-Min Tier 0 Oral Defence"]
```
