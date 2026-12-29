---
code: "CHU-6D1"
title: "Machine-Checked OS Verification (seL4)"
program: "msc"
semester: 1
discipline: "MSC-D"
ects: 5
us_ch: 2.5
contact: "2-3-0"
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
  "Tier 0 Air-Gapped Proof & Refinement Exam": 30
  "Five-Phase seL4 Microkernel Verification Lab": 40
  "Live Chalkboard & Isabelle/HOL Oral Defence": 20
  "Weekly Refinement Proof Sets & TCB Audits": 10
volatile_pct: 12
image: "../../../assets/images/courses/chu-6d1.webp"
last_verified: "2026-12-29"
---

# `CHU-6D1`: Machine-Checked OS Verification (seL4)

![CHU-6D1 Machine-Checked Operating System Verification and seL4 Refinement](../../../assets/images/courses/chu-6d1.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track D) | Semester 1 | `MSC-D` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry | `12%` (`<=18%`) |

---

## Overview & 2031 Horizon

Operating system kernels occupy the most consequential position in the software Trusted Computing Base (TCB): a single dangling pointer, unchecked capability delegation, or subtle scheduler race inside Ring 0 or EL1 collapses every cryptographic, container, and policy boundary stacked above it. Yet across decades of monolithic kernel engineering, testing, fuzzing, and static analysis have proven structurally incapable of demonstrating the absence of privilege escalation or covert cross-domain information leakage. In 2009, the Trustworthy Systems group at NICTA and the University of New South Wales (UNSW) shattered the assumption that real-world kernels were beyond deductive verification by completing the first machine-checked proof of functional correctness for a general-purpose operating system microkernel, **seL4**, in Isabelle/HOL—subsequently extending the proof chain downward to compiled machine code via binary translation validation and upward to capability confinement, integrity, and information-flow noninterference, while the Mixed-Criticality Systems (MCS) temporal-isolation variant is verified incrementally (MCS functional correctness is completed on 64-bit RISC-V; AArch64 MCS proofs are still being ported).

Graduates entering senior security engineering and research roles between 2029 and 2035 will operate in an environment where European regulatory baselines—including the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** (Art. 14 reporting active September 11, 2026; full CE conformity December 11, 2027) and **EUCC (Common Criteria)** assurance levels up to *High*—create concrete economic and legal demand for mathematically verified isolation substrates across autonomous vehicles, aerospace controllers, defense gateways, and sovereign cloud roots of trust. At the same time, CyberHeaven University recognizes with institutional candor that teaching microkernels around seL4 is not unique in isolation: UNSW's flagship **COMP9242 (Advanced Operating Systems)** has long educated engineers in building operating systems atop seL4. `CHU-6D1` differentiates itself by embedding seL4 directly into a full-stack formal-assurance curriculum—moving rapidly from user-space capability architecture into the complete **Isabelle/HOL refinement stack** (`Abstract Spec -> Executable Haskell/Design Spec -> C99 via AutoCorres -> Binary Translation Validation`), auditing the exact axioms and hardware assumptions left in the TCB, and pairing every proof with adversarial fault injection and EUCC/CRA certification litigation.

By the end of Semester 1, Track D candidates do not treat "formally verified kernel" as a marketing label. They can read and extend Isabelle/HOL refinement invariants, diagnose precisely which hardware behaviors (MMU TLB flushes, DMA, cache timing channels, boot code, SMP lock coherence) sit *outside* a kernel proof boundary, and construct machine-checked proof extensions inside the **HeavenForge Foundry** with zero unproved proof holes.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6D1` (`>= 88%` of course content) and remain invariant across annual Living Syllabus updates:

1. **ILO-1 (Capability-Based Microkernel Architecture & Authority Confinement):** Analyze and engineer object-capability isolation architectures (untyped memory retyping, CSpace derivation trees, VSpace page-table hierarchies, synchronous IPC endpoints, notifications, and fault handlers), proving how explicit capability delegation eliminates ambient authority.
2. **ILO-2 (Multi-Layer State-Relation Refinement in Isabelle/HOL):** Formulate and machine-check forward-simulation refinement proofs linking an abstract operational specification to an executable deterministic design specification and down to a C99 implementation using monadic state relations and Hoare-logic verification condition generation (`wp` / `corres`).
3. **ILO-3 (Automated C Abstraction & Memory-Model Reasoning with AutoCorres):** Apply C-to-HOL translation and `AutoCorres` abstraction layers (heap lifting, word-arithmetic simplification, split-heap reasoning) to verify low-level pointer-manipulating C99 kernel primitives without violating C aliasing, alignment, or signed-overflow constraints.
4. **ILO-4 (Binary Translation Validation & Hardware ISA Soundness):** Evaluate and construct translation-validation obligations linking verified C99 semantics to compiled ARM/RISC-V machine code via SMT-backed control-flow and register-equivalence checking, articulating why binary validation removes the optimizing C compiler from the TCB.
5. **ILO-5 (Information-Flow Noninterference, Integrity & MCS/SMP Extensions):** Prove authority-confinement, write-integrity, and intransitive noninterference properties atop functional correctness, and analyze the formal verification challenges introduced by Mixed-Criticality Systems (MCS scheduling-context capabilities for temporal isolation) and Symmetric Multiprocessing (SMP) concurrency.
6. **ILO-6 (TCB Boundary Auditing & High-Assurance Certification Defense):** Systematically audit the residual assumptions of a verified microkernel (assembly entry/exit stubs, boot sequence, DMA/IOMMU, cache/speculative side channels), exploit deliberately injected assumption mismatches in an isolated synthetic Foundry target, and defend a formal assurance case under EUCC and CRA product-liability scrutiny.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Proof & Refinement Exam + Weekly Proof Sets | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-3`, `ILO-4` | Five-Phase Signature Lab (`Build`, `Prove`) + Proof Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Tier 0 Proof Exam + Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Five-Phase Signature Lab (`Break`, `Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-500` (Pre-Term Diagnostic Bridge, Pre-Term S0):** Verifies graduate readiness in C/Rust bare-metal memory models, hardware virtual memory and privilege rings, discrete mathematics and structural induction, and foundational interactive theorem proving prior to Semester 1 entry.

*(Note: `CHU-6D1` runs concurrently in Semester 1 alongside `CHU-502` Formal Assurance & Specification Science and `CHU-6D2` RefinedRust 2, Verus & Lean 4 Backends; all formal prerequisites sit strictly prior to Semester 1 in accordance with CyberHeaven's acyclic prerequisite DAG.)*

### Math-to-Metal Traceability Chain

`CHU-6D1` links higher-order logic directly to physical page tables, hardware interrupts, and machine instructions while feeding Semester 2 Track D modules:

1. **Higher-Order Logic & Nondeterministic Monads $\to$ Kernel System Calls:** Abstract seL4 specifications model kernel behavior as nondeterministic state monads (`'s => ('a * 's) set * bool`) capturing explicit failure flags; proving absence of failure (`no_fail`) mathematically guarantees that no reachable execution triggers undefined C behavior or unhandled kernel panics.
2. **State-Relation Forward Simulation $\to$ Compiled Silicon Execution:** Transitivity of refinement (`Binary <= C99 <= Design Spec <= Abstract Spec`) guarantees that any safety or confidentiality theorem proved over the concise abstract model holds for the actual machine-code instruction stream of those configurations whose proof chain reaches binary level (e.g., ARM and 64-bit RISC-V, per the upstream seL4 verification matrix)—subject strictly to the explicitly audited boot, assembly, and hardware-ISA assumptions.
3. **Downstream Track D Feeds (`CHU-6D3`, `CHU-6D6`):** `CHU-6D1` directly unlocks **`CHU-6D3` (Hypervisor & TEE Model Checking)**, where kernel isolation generalizes to Stage-2/EPT/NPT virtualization and confidential-computing threat models, and **`CHU-6D6` (Rocq 9.3 Metaprogramming)**, where students automate proof-engineering infrastructure of the scale encountered in seL4's Isabelle/HOL proof scripts.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours at `28 h/ECTS`), `CHU-6D1` pairs two weekly seminar hours with three intensive **Foundry** verification studio hours across 16 structured weeks:

| Week | Module Topic & Formal Theory | Foundry Verification Studio & Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Microkernel Verification Landscape: seL4 Philosophy, UNSW COMP9242 Context & TCB Minimization | Provision hermetic Foundry Nix workspace (Isabelle/HOL, seL4 `l4v` subset, QEMU RISC-V/ARM target); boot minimal seL4 root task | Proof Set 1 (Isabelle/HOL Isar & Induction Warm-Up) |
| 2 | Object-Capability Semantics: Untyped Memory, CNode/CSpace Derivation Trees, Revocation & Ambient Authority | Construct two-component isolated user-space system atop seL4 (`CAmkES`/Microkit pattern) with explicit IPC channel | Studio Checkpoint 1 (Capability Isolation Graph) |
| 3 | Nondeterministic State Monads, Failure Flags, Hoare Triples & Weakest-Precondition Calculus (`wp`) | Prove invariant preservation and `no_fail` lemmas for a didactic capability-lookup monadic specification in Isabelle/HOL | Proof Set 2 (Monadic `wp` Calculus) |
| 4 | Abstract Specification of seL4 (`ASpec`): Objects, Typed Heaps, CSpace Resolution & VSpace Mapping Invariants | Formalize and discharge global heap-well-formedness invariants (`valid_objs`, `pspace_aligned`, `distinct_zombies`) on a kernel slice | Studio Checkpoint 2 (`ASpec` Invariant Suite) |
| 5 | Executable Design Specification (`ExecSpec` / Haskell Prototype) & Deterministic State Refinement | Translate abstract kernel operation into deterministic executable model; define state relation `sr` and prove forward simulation | Proof Set 3 (Abstract-to-Executable Refinement) |
| 6 | C99 Semantics in Isabelle/HOL: Norrish C-Parser, Simpl Language, Byte-Level Heaps & Undefined Behavior Guards | Parse a C99 microkernel capability/IPC primitive through C-Parser into Simpl; inspect generated UB guard obligations | Studio Checkpoint 3 (C-Parser Guard Discharge) |
| 7 | Automated C Abstraction with `AutoCorres`: Heap Lifting, Word-to-Nat Abstraction & Split-Heap Separation | Apply `AutoCorres` to lift C99 capability-transfer and page-table-update routines; discharge C-to-`ExecSpec` correspondence | Proof Set 4 (`AutoCorres` Refinement Proof) |
| 8 | Mid-Term Integration: End-to-End Functional Correctness Transitivity (`C99 <= ExecSpec <= ASpec`) | Assemble complete 3-layer refinement theorem for the student's kernel extension in Foundry CI (`0` unproved holes) | Mid-Term Tier 0 Timed Proof Checkpoint (Formative) |
| 9 | Binary Translation Validation (Sewell et al.): Removing GCC/LLVM from the TCB via SMT Graph Equivalence | Inspect decompiled ARM/RISC-V binary control-flow graphs against C99 Simpl graphs; trace register-liveness & stack invariants | Lab Milestone 1 (Binary Validation Audit) |
| 10 | Access-Control Enforcement: Capability Confinement, Authority Graphs & `pas_refined` Integrity Proofs | Specify a two-domain access-control policy (`Policy`) and prove write-integrity preservation across IPC and retype calls | Proof Set 5 (Access-Control Integrity Theorem) |
| 11 | Information-Flow Confidentiality: Intransitive Noninterference, Domain Schedulers & Unwinding Conditions | Formalize domain separation (`domain_sep_inv`) and prove confidentiality unwinding for a static two-domain schedule | Lab Milestone 2 (Noninterference Proof) |
| 12 | Temporal Isolation & seL4 MCS (Mixed-Criticality Systems): Scheduling Contexts, Budgets, Periods & Replenishments | Model MCS budget exhaustion and passive server donation; verify spatial-temporal isolation invariants on a didactic scheduler | Proof Set 6 (MCS Budget-Exhaustion Invariant) |
| 13 | Multiprocessor Verification (SMP): Big Kernel Lock vs. Fine-Grained Concurrency, IPIs & Weak Memory Models | Analyze SMP TLB shootdown and cache-coherence assumptions; audit why single-core noninterference breaks under naive SMP | Lab Milestone 3 (`Build` + `Prove` Freeze) |
| 14 | **TCB Boundary & Assumption Auditing (`Break` Preparation):** Boot Code, Assembly Stubs, Hardware ISA & Timing Channels | Receive Break-team faulted synthetic seL4-derived kernel build in Foundry; locate assumption-boundary and specification defects | Lab `Break` Audit Begins |
| 15 | **Five-Phase Crucible (`Break` & `Defend`):** Exploiting Unverified Boundary Assumptions & Closing the Proof Chain | Demonstrate boundary violation on isolated QEMU target, patch C99/spec/policy, and re-verify complete refinement & integrity proofs | Lab `Break` + `Defend` Submission |
| 16 | Certification Litigation (`Litigate`): EUCC Assurance Cases, EU CRA Technical Documentation & Mock Oral Defences | Draft EUCC *High* / CRA assurance-boundary dossier distinguishing proved properties from residual hardware assumptions; mock vivas | Final Lab Dossier + Mock Oral Defence |

*(Naming note: Upstream `l4v` names the Haskell-derived executable design specification `ExecSpec` and reserves `DSpec` for the separate capDL-level capability-distribution specification. The mainline seL4 C refinement (`CRefine`) is stated over C-Parser's Simpl semantics via `ccorres`, whereas `AutoCorres`—evaluated on seL4 kernel code in Greenaway et al., PLDI 2014—is the proof-producing abstraction used in this course's lab.)*

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent proof review; Weeks 18–20 = Tier 0 Air-Gapped Proof & Refinement Exam and 25-minute individual Chalkboard & Isabelle/HOL Oral Defence.)*

---

## Five-Phase Signature Lab

The Signature Lab of `CHU-6D1`—**The Verified Microkernel Extension Crucible**—executes inside the **HeavenForge Foundry** on a pedagogical, seL4-derived microkernel slice and Isabelle/HOL proof repository pinned via Nix for deterministic replay (exceeding **SLSA v1.2 Build L3**'s isolated-build and unforgeable-provenance baseline).

### Build

Students design and implement a bounded kernel mechanism and matching two-partition user-space system on the synthetic QEMU RISC-V/ARM microkernel target:

1. **Kernel Capability & Resource Extension (C99):** Implement a quota-bounded capability-delegation or MCS-style scheduling-budget accounting primitive inside the strict verifiable C99 subset (no recursion, bounded loops, explicit pointer ownership, zero dynamic kernel allocation outside untyped memory retyping).
2. **User-Space Protection Architecture:** Construct a two-domain isolated system (High-Integrity Control Partition and Low-Integrity Untrusted Partition) communicating strictly through a typed, capability-gated synchronous IPC endpoint, verifying that no ambient file descriptor, shared physical frame, or unmediated interrupt vector exists across domains.
3. **Hermetic Build & Disassembly Pipeline:** Compile the C99 kernel extension with deterministic flags inside Foundry, generating ELF symbols, control-flow graph exports, and verifiable build provenance hashes.

### Prove

Before adversarial evaluation, students complete a machine-checked Isabelle/HOL proof chain checked automatically by Foundry CI with **strictly zero unproved proof holes and zero custom axioms**:

1. **Abstract Invariant & `no_fail` Proof:** Formalize the new kernel operation in the abstract nondeterministic state monad and prove that it preserves global kernel invariants (`invs`) and never sets the failure bit (`no_fail`).
2. **C99-to-Abstract Refinement (`AutoCorres`):** Lift the C99 implementation through C-Parser and `AutoCorres`, establish the concrete-to-abstract state relation `sr`, and prove forward simulation (`corres`) showing every C99 execution step is permitted by the abstract specification and triggers zero undefined behavior (null dereference, out-of-bounds array indexing, signed integer overflow, or misaligned access).
3. **Security Policy Theorem:** Prove a domain-integrity or authority-confinement theorem (`pas_refined`-style) guaranteeing that an untrusted domain lacking an explicit write or call capability cannot modify the high-integrity partition's state or exhaust its guaranteed MCS scheduling budget.
4. **Translation-Validation Audit:** Discharge SMT-based control-flow and data-equivalence checks for at least one critical compiled kernel function, verifying that compiler optimization passes preserved source semantics down to emitted assembly.

### Break

In Weeks 14–15, an assigned faculty/peer **Break-team** delivers a hardened-looking synthetic microkernel build containing **three realistic formal-assurance failure modes** (seeded per team inside isolated Foundry QEMU instances; never targeting external systems):

1. **Defect 1 — Specification Vacuity / Weak Precondition:** An abstract specification guards a capability-revocation or page-unmap transition with an overly strong invariant assumption that boot initialization fails to establish, leaving the refinement theorem mathematically true yet vacuous at runtime.
2. **Defect 2 — Unverified Boundary / Assembly-Stub Mismatch:** A subtle mismatch at the C-to-assembly trap entry boundary or missing TLB invalidation after page-table unmapping preserves C-level memory safety while permitting stale-translation cross-domain read access on the emulated hardware.
3. **Defect 3 — Covert Timing / Budget-Donation Channel:** Under a naive priority-inheritance or non-MCS scheduler configuration, an untrusted partition can starve a higher-criticality domain or observe shared-scheduler timing jitter outside the functional-correctness specification.

Students must diagnose all three failure modes, produce minimal reproducible QEMU demonstrations of the isolation or availability break, and formally identify the exact axiom, unmodeled hardware step, or specification weakness that allowed the flaw to pass the original proof check.

### Defend

Students close every identified breach at both the code and proof layers:

- **Eliminate Vacuity:** Prove a concrete boot-state establishment theorem showing the initial kernel state satisfies the full global invariant predicate, eliminating vacuous preconditions.
- **Harden Boundary & Hardware Invariants:** Insert explicit TLB/ASID flush obligations into the abstract hardware model and C99/assembly interface specification, re-running C-Parser, `AutoCorres`, and binary translation validation until Foundry CI reports `PASS` with zero unproved holes.
- **Temporal & Confidentiality Hardening:** Enforce explicit MCS budget/period accounting and static domain scheduling separation so cross-domain bandwidth satisfies the proved noninterference unwinding conditions, verified by both Isabelle/HOL proof replay and automated QEMU stress harnesses.

### Litigate

Formally verified kernels are frequently mischaracterized in procurement contracts and regulatory filings as "unhackable." Each team submits a rigorous **High-Assurance Certification & Liability Dossier**:

- **EUCC (*High* Assurance) & TCB Assumption Statement:** Write a formal assurance-boundary specification explicitly enumerating what Isabelle/HOL proved (functional correctness, absence of C UB, authority confinement, intransitive noninterference under the hardware model) versus what remains in the unverified TCB (boot loader, silicon correctness, DMA/IOMMU configuration, microarchitectural cache/speculative side channels).
- **EU CRA (Reg. (EU) 2024/2847) Conformity & Disclosure Brief:** Analyze how a verified microkernel reduces lifecycle vulnerability exposure ahead of the December 11, 2027 CE-conformity mandate, while drafting a legally accurate Art. 14 vulnerability advisory for Defect 2 (stale TLB boundary defect), demonstrating why assumption-boundary failures still trigger 24-hour/72-hour statutory reporting clocks.

---

## Assessment & Rubric

Assessment weights sum strictly to `100%` and pair air-gapped Tier 0 mathematical verification mastery with full-stack Foundry proof engineering:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Tier 0 Air-Gapped Proof & Refinement Exam** | `30%` | 3-hour closed-book written & air-gapped Isabelle/HOL exam in RF-shielded Tier 0 hall (zero AI, zero internet) | `>= 65%` |
| **Five-Phase seL4 Microkernel Verification Lab** | `40%` | C99 extension, Isabelle/HOL/`AutoCorres` proofs (`0` unproved holes), `Break` diagnosis, hardened `Defend` replay, EUCC/CRA `Litigate` dossier | `>= 70%` |
| **Live Chalkboard & Isabelle/HOL Oral Defence** | `20%` | 25-minute individual live viva: derive refinement diagram on board + live perturbation of student's own `.thy` file in air-gapped terminal | `>= 70%` |
| **Weekly Refinement Proof Sets & TCB Audits** | `10%` | Six bi-weekly graded Isabelle/HOL proof scripts checked via Foundry CI | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` with mandatory passing floors on Exam, Lab, and Oral Defence | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Refinement & Hoare Proof Rigor** | Clean, modular Isabelle/HOL proofs (`0` unproved holes, minimal axioms); tight state relations and crisp `wp` lemma decomposition | Sound, machine-checked proofs with minor redundancy or brittle tactic scripts | Core refinement compiles only with weakened specifications or missing edge cases | Proof fails Foundry CI, relies on unproved holes, or introduces unsound axioms |
| **TCB & Hardware-Boundary Analysis** | Pinpoints exact unmodeled hardware/assembly/compiler assumptions; proves non-vacuity from boot state | Identifies major TCB boundaries (boot, compiler, DMA, timing) with minor omissions in ISA detail | Conflates functional correctness with side-channel or hardware immunity | Cannot articulate what remains outside the verified proof boundary |
| **Break/Defend Engineering** | Reproduces all 3 injected defects cleanly on QEMU, traces exact formal root causes, and delivers zero-regression verified patches | Reproduces and patches 2–3 defects cleanly with minor gaps in temporal or binary validation | Fixes symptoms at C level without closing the corresponding formal invariant | Fails to diagnose injected defects or breaks existing kernel proofs |
| **Live Oral Defence** | Derives forward-simulation and unwinding equations live; repairs a live examiner-injected lemma mutation in `< 4 min` | Explains own `.thy` lemmas and C99 invariants accurately with minor prompting | Struggles to trace how `AutoCorres` lifted a specific pointer operation in own code | Unable to explain own submitted Isabelle/HOL proofs (triggers integrity review) |

---

## Oral Defence Question Bank

Examiners select and perturb questions from the following bank of 10 graduate-level prompts during the 25-minute **Tier 0 Individual Oral Defence** (conducted within CyberHeaven's calibrated viva load of `62.7 examiner-hours/year` per examiner):

1. **Transitivity of Multi-Layer Refinement:** *Draw the complete seL4 refinement stack from abstract specification down to compiled machine code on the board. Define forward simulation formally, explain why nondeterminism shrinks downward (`Binary <= C99 <= ExecSpec <= ASpec`), and explain what happens to refinement if the C99 kernel exhibits behavior not present in the abstract model.*
   - *Expected Mastery:* Writes exact commuting state-relation diagram; explains that every concrete trace must match an allowed abstract trace (trace inclusion), so extra concrete behavior violates simulation and invalidates upward security theorems.
2. **Why `no_fail` Matters Beyond Crash Prevention:** *In seL4's nondeterministic state monad, what does the boolean failure flag represent? If a student proves a Hoare triple `{P} f {Q}` under partial correctness without proving `no_fail P f`, what catastrophic bug could still survive in the C99 implementation?*
   - *Expected Mastery:* Explains that failure flags encode C undefined behavior, out-of-bounds memory access, or assertion failure; partial correctness ignores failing traces, meaning UB or kernel panics remain possible without `no_fail`.
3. **Removing the Compiler via Binary Translation Validation:** *Why did the seL4 project adopt post-hoc binary translation validation (Sewell et al.) instead of relying solely on GCC correctness or porting immediately to a verified compiler? What remains in the TCB after binary translation validation succeeds?*
   - *Expected Mastery:* Explains pragmatic GCC optimization performance and ARM target support; identifies the formal ISA model, SMT solver/proof checker, binary lifter, assembly entry/exit stubs, and hardware silicon as residual TCB components.
4. **C-Parser vs. `AutoCorres` Abstraction Soundness:** *Explain how `AutoCorres` transforms byte-level C heap reasoning into typed split-heap monads without enlarging the Trusted Computing Base. What happens if a C function casts an arbitrary integer to a struct pointer and violates strict aliasing?*
   - *Expected Mastery:* Explains that `AutoCorres` is *proof-producing* inside Isabelle/HOL (generating a machine-checked correspondence theorem checked by the Isabelle kernel); explains how strict-aliasing/alignment guards fail to discharge if unsafe casts violate the typed-heap invariant.
5. **Capability Derivation Trees & Untyped Memory Retyping:** *Why does seL4 prohibit dynamic kernel heap allocation (`kmalloc`) after boot, delegating memory management to user-space untyped capabilities? Trace the exact invariant broken if a faulty `revoke` fails to clear a child page-table capability before retyping its underlying frame.*
   - *Expected Mastery:* Explains elimination of kernel OOM DoS and bounded worst-case execution time; shows how a dangling mapping capability after retype creates a type-confusion / arbitrary kernel-object write vulnerability breaking `valid_objs`.
6. **From Functional Correctness to Intransitive Noninterference:** *Give a concrete example of an OS kernel that is 100% functionally correct with respect to its specification yet blatantly violates confidentiality. Why must practical seL4 systems use intransitive rather than strict transitive noninterference?*
   - *Expected Mastery:* Example: a spec that permits writing high-domain data into a shared readable status register or leaking state via global scheduling queues; explains that real systems require controlled downgraders/guards (`High -> Guard -> Low` allowed without implying `High -> Low` directly).
7. **Temporal Isolation and seL4 MCS:** *Why did original seL4 capability confinement fail to prevent denial-of-service across mixed-criticality partitions sharing one CPU? Explain how MCS scheduling-context capabilities and budget/period replenishments close this gap—and identify one new verification challenge MCS introduces.*
   - *Expected Mastery:* Explains starvation under naive priority scheduling and unbounded CPU consumption; details first-class scheduling-context capabilities, passive servers, and budget donation; discusses proving time-replenishment invariants and non-interference across budget handoffs.
8. **SMP Verification Barriers:** *Compare the formal verification complexity of a Big Kernel Lock (BKL) SMP seL4 design versus fine-grained lock-free kernel concurrency. Which hardware mechanisms (TLB shootdowns, inter-processor interrupts, weak memory ordering) complicate lifting single-core proofs to multicore?*
   - *Expected Mastery:* Contrasts sequentialized kernel execution under BKL with interleaved shared-state proofs requiring rely-guarantee or concurrent separation logic; accurately analyzes cross-core TLB staleness and store-buffer visibility.
9. **Specification Vacuity & Boot-State Assumptions:** *An examiner inspects a submitted theorem `assumes "invs s" shows "invs (exec_op s)"`. Why is this theorem completely useless by itself for assuring a running system, and what additional theorem must accompany it?*
   - *Expected Mastery:* Explains vacuous truth if `invs` is unsatisfiable or never established by boot code (`init_kernel`); requires constructive witness / boot-establishment proof plus audit of every top-level assumption.
10. **Live Proof Perturbation:** *Examiner opens the student's submitted `.thy` file on an air-gapped Foundry terminal, weakens a single alignment guard in the C99 file or deletes one conjunct from the state relation `sr`, and runs Isabelle. Diagnose the failing proof obligation live and explain whether the failure indicates a genuine C bug or an under-specified invariant.*
    - *Expected Mastery:* Reads the Isabelle subgoal output fluently, distinguishes genuine implementation unsoundness from inductive-invariant strengthening needs, and demonstrates authentic personal authorship.

---

## AI Policy

`CHU-6D1` operates under CyberHeaven University's **Tier 0/1 (Bimodal)** doctrine:

- **Tier 0 (Air-Gapped — Zero AI Assistance):** Mandatory for the `30%` Air-Gapped Proof & Refinement Exam, the `20%` Live Chalkboard & Isabelle/HOL Oral Defence, and Weeks 1–5 foundational monadic and refinement proof sets. Examinations occur in physically controlled, **RF-shielded Tier 0 halls** on clean Foundry workstations without external network access or AI completion. This guards against the empirical chasm highlighted by VeriContest (May 2026), where frontier models fail roughly `86%` of single-attempt `ProofGen` tasks (v1, May 2026: `13.95%` pass; latest v2, November 2026: strongest of ten evaluated models `13.82%`) and can emit plausible-looking but non-compiling proof scripts.
- **Tier 1 (Audited Force-Multiplier — Weeks 6–16 Lab Engineering):** Permitted strictly for exploratory proof search, boilerplate Isar lemma sketching, and tactic refactoring during the Five-Phase Lab (`Weeks 6–16`), provided students maintain a signed **Git Provenance & Prompt Audit Log** linking every AI-suggested proof tactic to independent machine checking inside the **Foundry Isabelle/HOL kernel** and full personal mastery during the Tier 0 Oral Defence.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring is deployed in `CHU-6D1` (**EU AI Act Art. 5** prohibition). Any formative practice-viva tool piloted for self-study must comply with **Art. 50** upfront disclosure (active August 2, 2026), **Annex III** high-risk conformity by **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`), and human-only summative adjudication.

---

## Safety & Dual-Use Scope

`CHU-6D1` trains defensive verification engineers to construct mathematically isolated operating system kernels and audit formal assurance boundaries:

- **Isolated Synthetic Foundry Targets Only:** All `Break` exercises execute strictly inside air-gapped **Foundry** QEMU instances running didactic, intentionally faulted microkernel builds seeded for the course. No production operating systems, commercial hypervisors, or external infrastructure are ever targeted.
- **Defender-Framed Proof Engineering:** Lab deliverables consist exclusively of formal Isabelle/HOL theories, verifiable C99 kernel primitives, minimal isolated fault reproductions, verified patches, and regulatory assurance dossiers. Zero weaponized kernel exploits, rootkits, or privilege-escalation payloads for production OSes are authored or permitted.
- **Export Control & Adversarial Covenant:** High-assurance operating systems sit adjacent to dual-use defense and critical-infrastructure domains; students operate under the **CHU Adversarial Covenant**, **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** norms for any upstream open-source findings, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced in its entirety by Delegated Regulation (EU) 2026/2288, in force November 20, 2026; noting public-domain and basic scientific research exemptions while governing Intangible Technology Transfers for restricted partner work).

---

## Readings & Resources

### Seminal Papers & Official Documentation
1. **Gerwin Klein, Kevin Elphinstone, Gernot Heiser, June Andronick, David Cock, Philip Derrin, Dhammika Elkaduwe, Kai Engelhardt, Rafal Kolanski, Michael Norrish, Thomas Sewell, Harvey Tuch, and Simon Winwood**, *seL4: Formal Verification of an OS Kernel*, Proceedings of the 22nd ACM Symposium on Operating Systems Principles (SOSP 2009), pp. 207–220 (DOI `10.1145/1629575.1629596`) — [https://trustworthy.systems/publications/nicta_full_text/1852.pdf](https://trustworthy.systems/publications/nicta_full_text/1852.pdf).
2. **Gerwin Klein, June Andronick, Kevin Elphinstone, Toby Murray, Thomas Sewell, Rafal Kolanski, and Gernot Heiser**, *Comprehensive Formal Verification of an OS Microkernel*, ACM Transactions on Computer Systems (TOCS), Vol. 32, No. 1 (February 2014), Article 2 — [https://doi.org/10.1145/2560537](https://doi.org/10.1145/2560537).
3. **Thomas Arthur Leck Sewell, Magnus O. Myreen, and Gerwin Klein**, *Translation Validation for a Verified OS Kernel*, Proceedings of the 34th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI 2013), pp. 471–482 — [https://trustworthy.systems/publications/nicta_full_text/6555.pdf](https://trustworthy.systems/publications/nicta_full_text/6555.pdf).
4. **Toby Murray, Daniel Matichuk, Matthew Brassil, Peter Gammie, Timothy Bourke, Sean Seefried, Corey Lewis, Xin Gao, and Gerwin Klein**, *seL4: From General Purpose to a Proof of Information Flow Enforcement*, Proceedings of the 2013 IEEE Symposium on Security and Privacy (IEEE S&P 2013), pp. 415–429 (DOI `10.1109/SP.2013.35`) — [https://trustworthy.systems/publications/nicta_full_text/6509.pdf](https://trustworthy.systems/publications/nicta_full_text/6509.pdf).
5. **David Greenaway, Japheth Lim, June Andronick, and Gerwin Klein**, *Don't Sweat the Small Stuff: Formal Verification of C Code Without the Pain* (`AutoCorres`), Proceedings of the 35th ACM SIGPLAN Conference on Programming Language Design and Implementation (PLDI 2014), pp. 429–439 — [https://trustworthy.systems/publications/nicta_full_text/7672.pdf](https://trustworthy.systems/publications/nicta_full_text/7672.pdf).
6. **Anna Lyons, Kent McLeod, Hesham Almatary, and Gernot Heiser**, *Scheduling-Context Capabilities: A Principled, Light-Weight OS Mechanism for Managing Time* (seL4 MCS), Proceedings of the 13th EuroSys Conference (EuroSys 2018) — [https://trustworthy.systems/publications/csiro_full_text/Lyons_MAH_18.pdf](https://trustworthy.systems/publications/csiro_full_text/Lyons_MAH_18.pdf).
7. **Tobias Nipkow and Gerwin Klein**, *Concrete Semantics: With Isabelle/HOL*, Springer (2014) — Openly available reference at [https://concrete-semantics.org/](https://concrete-semantics.org/).
8. **seL4 Foundation**, *seL4 Reference Manual & Verification Repository (`l4v`)* — [https://sel4.systems/](https://sel4.systems/) and [https://github.com/seL4/l4v](https://github.com/seL4/l4v).
9. **UNSW School of Computer Science and Engineering**, *COMP9242 Advanced Operating Systems* (curricula benchmark context for microkernel systems engineering atop seL4) — [https://www.cse.unsw.edu.au/~cs9242/](https://www.cse.unsw.edu.au/~cs9242/).

---

## Living Syllabus Frontier Layer (`12%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`12%`** of `CHU-6D1` (`volatile_pct: 12`, strictly `<= 18%`) tracks rapidly evolving verification status, target ISA extensions, and certification policy refreshed annually via Git-versioned Curriculum-CI without modifying the NVAO-locked ILOs:

- **seL4 Verification Matrix Status (`2026-12-29`):** Tracks active proof-completion status across architectures (AArch64, RISC-V 64-bit, x86-64), **seL4 MCS** functional-correctness and noninterference verification milestones, SMP verification roadmaps, and `AutoCorres2` maintenance in the upstream `seL4/l4v` repository.
- **Hardware Side-Channel & Speculative Assumptions:** Refreshes Week 14 TCB boundary audits against newly disclosed transient-execution and microarchitectural timing channels affecting ARM, RISC-V, and x86-64 cores, incorporating updated formal contract proposals between microkernel software and ISA hardware.
- **European High-Assurance Certification Alignment:** Tracks **EUCC** (EU Common Criteria scheme) protection-profile guidance for formally verified separation kernels alongside **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** technical-file expectations ahead of full CE conformity on **December 11, 2027** and **SLSA v1.2 Build L3 / Source L4 (Two-party review)** provenance for Foundry proof builds.

---

## Diagrams

### seL4 Multi-Layer Machine-Checked Refinement & Security Stack

```mermaid
flowchart TB
    subgraph SEC["High-Level Security Properties (Isabelle/HOL)"]
        NI["Intransitive Noninterference<br/>Confidentiality & Domain Separation"]
        INT["Access-Control Integrity<br/>Authority Confinement (pas_refined)"]
        MCS["Temporal Isolation (MCS)<br/>Scheduling-Context Budgets"]
    end

    subgraph REF["Machine-Checked Functional Refinement Chain"]
        ASPEC["Abstract Specification (ASpec)<br/>Nondeterministic State Monad + no_fail"]
        DSPEC["Executable Design Spec (ExecSpec)<br/>Deterministic Haskell-Derived Model"]
        C99["C99 Microkernel Implementation<br/>C-Parser + AutoCorres Split-Heap Lifting"]
        BIN["Compiled Machine Binary (ARM / RISC-V)<br/>SMT Binary Translation Validation"]
    end

    subgraph TCB["Audited Residual TCB (Explicitly Documented)"]
        HW["Hardware ISA, MMU/TLB, Boot Code,<br/>Assembly Entry Stubs, DMA & Cache Timing"]
    end

    NI --> ASPEC
    INT --> ASPEC
    MCS --> ASPEC
    ASPEC -->|"Forward Simulation (sr_abs)"| DSPEC
    DSPEC -->|"C Refinement via AutoCorres"| C99
    C99 -->|"Binary Translation Validation"| BIN
    BIN -->|"Hardware Assumptions"| HW
```

### `CHU-6D1` Five-Phase Signature Lab Workflow

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>Verifiable C99 Kernel Primitive<br/>+ Two-Domain Capability System"] --> P["2. PROVE<br/>Isabelle/HOL ASpec, no_fail,<br/>AutoCorres C Refinement &<br/>Integrity Theorem (0 holes)"]
    P --> BR["3. BREAK (QEMU Target)<br/>Audit 3 Injected Faults:<br/>Spec Vacuity · TLB/Stub Gap<br/>Scheduler Timing Channel"]
    BR --> D["4. DEFEND<br/>Prove Boot Establishment,<br/>Enforce TLB/MCS Invariants &<br/>Pass Foundry CI Replay"]
    D --> L["5. LITIGATE & VIVA<br/>EUCC High / CRA Boundary Dossier<br/>+ 25-Min Tier 0 Live<br/>Chalkboard & Isabelle Viva"]
```
