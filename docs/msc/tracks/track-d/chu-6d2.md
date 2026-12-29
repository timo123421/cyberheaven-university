---
code: "CHU-6D2"
title: "RefinedRust 2, Verus & Lean 4 Backends"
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
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Tier 0 Air-Gapped Separation-Logic & Rust Proof Exam": 30
  "Five-Phase Tri-Backend Verified Rust Signature Lab": 40
  "Live Chalkboard & Proof-Assistant Oral Defence": 20
  "Weekly Verification Engineering Sets (Rocq, Verus, Lean 4)": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6d2.webp"
last_verified: "2026-12-29"
---

# `CHU-6D2`: RefinedRust 2, Verus & Lean 4 Backends

![CHU-6D2 RefinedRust 2, Verus, and Lean 4 Rust Verification Backends](../../../assets/images/courses/chu-6d2.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track D) | Semester 1 | `MSC-D` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Rust's ownership and borrow-checking discipline has fundamentally altered systems security economics: by December 2025, the Linux Kernel Maintainers Summit formally concluded Rust's experimental phase in mainline Linux (followed by Miguel Ojeda's December 13, 2025 patch series), Cloudflare's Rust-based FL2 proxy (September 2025) reported using less than half the CPU and far less than half the memory of its legacy Nginx/OpenResty/LuaJIT predecessor FL1, and Android reported memory-safety vulnerabilities dropping below `20%` of total vulnerabilities for the first time (November 2025) alongside a Rust DNS parser shipping in Pixel 10 modem firmware. Yet the illusion that compiling with `rustc` suffices for high-assurance systems vanished in the exact same month: **CVE-2025-68260**, the first official CVE assigned to mainline Linux kernel Rust code, exposed a concurrent race condition inside `rust_binder` (`Node::release` dropping a lock around a temporary stack list moved out of `death_list` while another thread executed an `unsafe` intrusive-list `.remove()`), corrupting internal `prev`/`next` pointers and causing memory corruption.

`CVE-2025-68260` crystalizes the central thesis of `CHU-6D2`: **memory safety in safe Rust is neither concurrency soundness across `unsafe` boundaries nor functional correctness of security-critical logic**. Systems software—kernel IPC queues, intrusive linked lists, zero-copy network parsers, page-table allocators, cryptographic state machines, and capability monitors—inevitably crosses `unsafe` boundaries, manipulates raw pointers, and relies on subtle protocol invariants that the Rust borrow checker cannot express.

To equip Track D graduates for 2029–2035 verification leadership, `CHU-6D2` systematically masters the **three complementary paradigms of modern deductive Rust verification**:

1. **Foundational Separation-Logic Refinement (`RefinedRust` / `RefinedRust 2` on Iris & Rocq):** Building on the semantic type-soundness tradition of *RustBelt* and *RefinedC*, students use refinement ownership types, higher-order concurrent separation logic in **Iris/Rocq**, and the **Lithium** deterministic separation-logic proof-search engine to produce foundational, machine-checked proofs for *both* safe and `unsafe` Rust—precisely where bugs like `CVE-2025-68260` live.
2. **SMT-Automated Systems Verification (`Verus`):** Exploiting Rust's own linearity and borrow checker to track **linear ghost types** (`Tracked<T>`, `Ghost<T>`, `PointsTo` permissions) inside Rust syntax itself, students verify complex concurrent systems components (ring buffers, slab allocators, page tables) with rapid Z3-backed SMT feedback while auditing SMT solver trust and quantifier instantiation behavior.
3. **Pure Functional Translation into Interactive Proof Assistants (`Charon` / `Aeneas` -> `Lean 4`):** Translating safe, ownership-disciplined Rust via Charon's Low-Level Borrow Calculus (`LLBC`) into pure functional definitions inside **Lean 4** (and examining emerging Lean-backed Rust verifiers), students verify deep algebraic and cryptographic correctness properties inside Lean 4's minimal, zero-SMT dependent-type kernel.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6D2` (`>= 85%` of course content) and remain fixed across annual Living Syllabus refreshes:

1. **ILO-1 (Semantic Soundness of Rust & `unsafe` Encapsulation):** Formulate semantic typing invariants in the *RustBelt* / Iris tradition explaining why safe Rust guarantees memory safety and data-race freedom, and prove exact safety obligations required whenever `unsafe` blocks manipulate raw pointers, intrusive data structures, interior mutability, or lock-guarded shared state.
2. **ILO-2 (Foundational Verification with RefinedRust, Iris & Lithium):** Specify ownership-and-refinement types for low-level safe and `unsafe` Rust modules, construct separation-logic representation predicates, drive predictable automated proof search via Lithium, and discharge residual proof obligations inside Rocq's foundational kernel.
3. **ILO-3 (SMT-Driven Systems Verification with Verus):** Engineer verified systems Rust using Verus's three-mode discipline (`spec`, `proof`, `exec`), linear ghost permissions (`Tracked`), state-machine invariants, and loop/termination measures, while diagnosing SMT quantifier-trigger instabilities and solver timeouts systematically.
4. **ILO-4 (Functional Translation via Charon & Aeneas to Lean 4):** Extract Rust Mid-Level Intermediate Representation (MIR) to LLBC with Charon, generate pure functional Lean 4 translations via Aeneas (handling backward functions for mutable borrows), and discharge rich functional-correctness and algebraic theorems directly in Lean 4.
5. **ILO-5 (Comparative Verification Architecture & TCB Engineering):** Quantitatively compare the Trusted Computing Base (TCB), proof-to-code ratio, concurrency expressiveness, and maintenance economics across RefinedRust/Rocq, Verus/SMT, and Aeneas/Lean 4, selecting hybrid multi-backend verification strategies for heterogeneous systems codebases.
6. **ILO-6 (Adversarial Soundness Auditing & Regulatory Accountability):** Diagnose and exploit subtle `unsafe` aliasing, lock-drop concurrency races (modeled on `CVE-2025-68260`), unverified `assume`/external-body escapes, and translation mismatches in synthetic Foundry targets; patch and re-verify them; and articulate the statutory disclosure and supply-chain implications under EU CRA and SLSA v1.2.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Separation-Logic & Rust Proof Exam + Weekly Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Five-Phase Tri-Backend Lab (`Build`, `Prove`) + Weekly Sets | Cybersecurity Implementer, Cybersecurity Researcher |
| `ILO-5` | Tier 0 Exam + Live Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-6` | Five-Phase Tri-Backend Lab (`Break`, `Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-500` (Pre-Term Diagnostic Bridge, Pre-Term S0):** Confirms entering proficiency in Rust ownership, lifetimes, `Send`/`Sync`, `unsafe` raw-pointer mechanics, discrete logic, and introductory interactive theorem proving in Rocq or Lean 4.

### Math-to-Metal Traceability Chain

`CHU-6D2` establishes a direct pipeline from separation logic, affine type theory, and dependent type theory down to LLVM-compiled Rust machine code and onward to Semester 2 Track D courses:

1. **Affine Separation Logic (`P * Q`) $\to$ Aliasing & `noalias` Codegen:** The separating conjunction of Iris captures the exact disjoint-memory invariant that Rust's `&mut T` promises LLVM's `noalias` attribute; violating that invariant inside `unsafe` causes undefined behavior before a single byte is visibly overwritten.
2. **Linear Ghost Permissions $\to$ Zero-Cost Verified Concurrency:** In Verus, `Tracked<PointsTo<T>>` values obey Rust's affine move semantics at compile time and erase completely to zero bytes at runtime—turning lock ownership and intrusive-list node invariants (whose omission triggered `CVE-2025-68260`) into compile-time-checked proof tokens.
3. **Borrow Lifetimes $\to$ Pure Backward Functions in Lean 4:** Aeneas compiles mutable borrows `&mut T` into pure functional state transformers paired with backward prophecy/continuation functions, enabling algebraic theorems in Lean 4 without explicit heap reasoning whenever code stays within safe Rust.
4. **Downstream Track D Feeds (`CHU-6D4`, `CHU-6D5`):** `CHU-6D2` is the formal prerequisite for **`CHU-6D4` (Verified Compilers & LLVM Soundness)**—where students verify what happens *after* Rust MIR lowers to LLVM IR—and **`CHU-6D5` (Agentic Proof Generation)**, where students evaluate and build LLM-driven synthesis loops targeting Verus and Lean-backed Rust verifiers (`VeriContest`, `Rust-Prover`, `AutoVerus`).

---

## 16-Week Schedule

Aligned with CyberHeaven University's Edition v1.1 semester structure (**16 teaching weeks** + 1 buffer week + 2–3 exam/viva weeks; `5 ECTS = 140 h`), `CHU-6D2` devotes Weeks 1–5 to foundational separation logic and RefinedRust, Weeks 6–9 to Verus and concurrent ghost state, Weeks 10–12 to Charon/Aeneas and Lean 4, and Weeks 13–16 to the Tri-Backend Signature Crucible:

| Week | Module Topic & Verification Theory | Foundry Studio & Practical Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Beyond Borrow Checking: Anatomy of `CVE-2025-68260` (`rust_binder`), `unsafe` Soundness & TCB Taxonomies | Configure hermetic Foundry Nix environment (Rocq `9.3.0`/Iris, RefinedRust, Verus, Charon/Aeneas, Lean 4); reproduce synthetic lock-drop race | Weekly Set 1 (`unsafe` Soundness Audit) |
| 2 | Higher-Order Concurrent Separation Logic (Iris): Ghost State, Resource Algebras, Invariants & Later Modality | Prove basic heap-ownership and spinlock safety lemmas in Iris/Rocq without automation | Weekly Set 2 (Iris Proof Mode Fundamentals) |
| 3 | *RustBelt* Semantic Typing: Lifetime Logic, Borrowed Resources, `Send`/`Sync` Semantics & Stacked/Tree Borrows | Verify semantic soundness of a synthetic `Cell`/`Mutex` wrapper encapsulating `unsafe` raw pointers | Studio Checkpoint 1 (Semantic Typing Proof) |
| 4 | RefinedRust / RefinedRust 2 Architecture: Ownership Refinement Types, Representation Predicates & Lithium Automation | Annotate a `no_std` safe+`unsafe` ring buffer in RefinedRust; trace Lithium goal-directed proof search in Rocq | Weekly Set 3 (RefinedRust Ownership Proofs) |
| 5 | Verifying `unsafe` Intrusive Data Structures in RefinedRust 2: Pointer Provenance, Slab Allocators & FFI Contracts | Prove functional correctness and aliasing soundness of an `unsafe` intrusive doubly linked list (directly countering `CVE-2025-68260` class) | Lab Milestone 1 (RefinedRust `unsafe` Module) |
| 6 | Verus Foundations: `spec`/`proof`/`exec` Modes, Integer Arithmetic, Overflow Safety & Trigger Discipline | Implement and verify a bounds-safe zero-copy packet header parser in Verus; eliminate non-linear SMT timeouts | Weekly Set 4 (Verus Functional Verification) |
| 7 | Verus Linear Ghost Types (`Tracked`, `Ghost`, `PointsTo`): Verifying Low-Level Memory & Zero-Cost Permissions | Verify a Verus-backed page-frame or slab allocator using `Tracked<PointsTo>` permissions with zero runtime overhead | Studio Checkpoint 2 (Linear Ghost Allocator) |
| 8 | Verus Concurrent State Machines (`tokenized_state_machine!`): Lock Protocols & Binder-Style Death Lists | Formalize a concurrent lock-guarded intrusive queue protocol in Verus; prove absence of premature lock-drop races | Mid-Term Tier 0 Timed Proof Checkpoint (Formative) |
| 9 | Auditing SMT Soundness & Verus TCB Boundaries: External Body Specs, `assume`, Quantifier Instability & Solver Drift | Audit a realistic Verus crate for unsound `#[verifier::external_body]` contracts and brittle trigger loops | Lab Milestone 2 (Verus Concurrent Module) |
| 10 | Functional Translation Theory: Rust MIR -> Charon (`LLBC`) -> Aeneas Pure Lambda Calculus & Backward Functions | Translate a safe Rust cryptographic/policy state machine via Charon and Aeneas into Lean 4; inspect generated backward functions | Weekly Set 5 (Charon/Aeneas Pipeline) |
| 11 | Deep Functional & Algebraic Proofs in Lean 4: Mathlib/Std Tactics, Termination Proofs & Kernel Axiom Auditing (`#print axioms`) | Prove full functional equivalence and invariant preservation for the Aeneas-translated Rust module inside Lean 4 (`0` unproved holes) | Weekly Set 6 (Lean 4 Functional Proof) |
| 12 | Hybrid Multi-Backend Verification Architecture: Composing RefinedRust (`unsafe` core), Verus (concurrency) & Lean 4 (logic) | Design cross-backend specification interface contract connecting `unsafe` storage, concurrent queue, and pure policy engine | Lab Milestone 3 (`Build` + `Prove` Freeze) |
| 13 | Proof-Engineering Economics: Maintenance Cost, Proof-to-Code Ratios, Refactoring Fragility & Foundry CI Caching | Benchmark proof check times, CI determinism, and TCB footprints across all three backends in Foundry | Comparative TCB Benchmark Report |
| 14 | **Adversarial Verification Crucible (`Break` Start):** Injected Soundness Holes, `unsafe` Races & Translation Desyncs | Receive Break-team faulted Tri-Backend Rust workspace in Foundry; hunt hidden unsound assumptions & concurrency flaws | Lab `Break` Investigation |
| 15 | **Crucible Resolution (`Break` & `Defend`):** Demonstrating Soundness Violations, Patching & Full Tri-Backend Re-Proof | Trigger synthetic corruption/race on faulted targets, remove every unsound escape, and achieve clean Foundry CI replay across all 3 provers | Lab `Break` + `Defend` Submission |
| 16 | Supply-Chain & Regulatory Litigation (`Litigate`): CRA Disclosure, SLSA v1.2 Provenance & Mock Oral Defences | Author a CVE-2025-68260-caliber root-cause advisory, CRA Art. 14 timeline (applicable September 11, 2026), and SLSA v1.2 Source L4 review dossier; mock vivas | Final Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = buffer/recovery and proof polishing; Weeks 18–20 = Tier 0 Air-Gapped Separation-Logic & Rust Proof Exam and 25-minute Live Oral Defence.)*

---

## Five-Phase Signature Lab

The Signature Lab of `CHU-6D2`—**The Tri-Backend Verified IPC & Capability Broker Crucible**—mirrors the exact architectural pattern behind `rust_binder` (`CVE-2025-68260`) inside an isolated, synthetic `no_std` Rust workspace checked deterministically in the **HeavenForge Foundry**.

### Build

Students architect a three-layer synthetic **Inter-Process Capability & Message Broker** in Rust, intentionally partitioning each layer to the verification backend suited to its semantics:

1. **Layer 1 (`unsafe` Intrusive Node & Death-List Store — RefinedRust 2 Target):** A `no_std` intrusive doubly linked list and fixed-pool node arena manipulating raw `*mut Node` pointers to support O(1) node insertion, removal, and cleanup without heap fragmentation.
2. **Layer 2 (Concurrent Lock-Guarded Release & Queue Protocol — Verus Target):** A multithreaded release-and-reclaim state machine coordinating concurrent worker threads that enqueue notifications, move pending death-notification nodes out of shared state, and invoke cleanup callbacks.
3. **Layer 3 (Safe Rust Capability-Policy Evaluator & Wire Codec — Charon/Aeneas -> Lean 4 Target):** A pure, safe Rust binary-message parser and hierarchical capability-policy validator enforcing strict non-escalation and canonical wire deserialization.

### Prove

Foundry CI executes all three verification engines hermetically and requires **zero unproved holes, zero unverified escape hatches outside the audited FFI specification boundary, and zero unapproved axioms**:

1. **RefinedRust / Iris / Rocq Proof (Layer 1):** Prove ownership invariants, pointer alignment, absence of dangling pointers or aliasing cycles, and exact list-membership semantics for the `unsafe` intrusive list using RefinedRust annotations, Lithium automation, and Rocq `9.3.0` kernel checking.
2. **Verus SMT & Linear-Ghost Proof (Layer 2):** Prove via `tokenized_state_machine!` and `Tracked` lock-permission tokens that no thread can invoke `.remove()` on an intrusive-list node unless it holds the exact owning list lock—mathematically ruling out the premature-lock-drop race class of `CVE-2025-68260`.
3. **Charon/Aeneas -> Lean 4 Proof (Layer 3):** Translate Layer 3 cleanly to Lean 4 via Charon and Aeneas, prove parser round-trip bijectivity (`decode(encode(m)) = Some m`) and monotonic capability attenuation, and verify clean axiom hygiene via `#print axioms`.

### Break

In Weeks 14–15, a designated **Break-team** injects **three high-realism verification and concurrency defects** into each team's synthetic Foundry challenge repository:

1. **Defect 1 — Premature Lock-Drop Race (`CVE-2025-68260` Analog):** Inside the release routine, the Break-team moves `death_list` elements onto a temporary stack list, releases the spinlock early, and iterates without holding ownership of concurrent `.remove()` paths, masking the violation behind an overly permissive `#[verifier::external_body]` stub in Verus.
2. **Defect 2 — Aliasing & Stacked/Tree-Borrows Violation in `unsafe` Rust:** A raw-pointer helper creates an overlapping `&mut` reference from a shared raw pointer inside an `unsafe` helper whose RefinedRust contract omitted disjoint-provenance guards, triggering undefined behavior under Miri and optimized LLVM codegen.
3. **Defect 3 — Spec-to-Code Desynchronization in Functional Translation:** An unchecked integer truncation or subtle panic path in Layer 3 is silently hidden behind an inconsistent hand-written specification wrapper between Layer 2 and Layer 3, allowing a crafted synthetic message to escalate capability bits despite each layer compiling independently.

Teams must detect all three defects, demonstrate deterministic failures using Miri / Loom / synthetic Foundry test harnesses, and pinpoint the exact soundness gap in the verification boundary.

### Defend

Students repair every defect and harden the multi-backend verification boundary:

- **Eliminate Unsound `external_body` Escapes:** Replace the permissive Verus wrapper with explicit `Tracked` lock-ownership tokens required throughout stack-list teardown, proving under Verus that concurrent `.remove()` cannot race with `release`.
- **Restore Strict Provenance:** Rewrite Layer 1 using strict raw-pointer provenance APIs (`NonNull`, explicit ownership tokens) and verify the full `unsafe` implementation in RefinedRust / Rocq so both Miri (with Tree Borrows) and the Rocq kernel pass cleanly.
- **Mechanically Check Cross-Layer Glue:** Enforce an automated Foundry CI manifest auditing every `unsafe` block, every Verus `external_body`, and every Lean 4 `#print axioms` output, ensuring Layer 2 and Layer 3 share a single canonical machine-checked specification.

### Litigate

Memory-safe rewrites are increasingly cited in boardrooms and regulatory filings as proof of "by-design security." Teams produce a concise **Verified-Rust Assurance & Disclosure Dossier**:

- **Post-`CVE-2025-68260` Root-Cause & Architecture Memo:** Explain to an executive engineering committee and external auditor why Rust's borrow checker stops spatial/temporal bugs in safe code yet leaves `unsafe` concurrency protocols exposed, quantifying the risk reduction achieved by layering RefinedRust, Verus, and Lean 4.
- **EU CRA Art. 14 & SLSA v1.2 Evidence Package:** Draft a compliant 24-hour/72-hour vulnerability notification for Defect 1 (assuming deployment inside an EU-market kernel component) paired with a **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** policy requiring dual human sign-off on every PR touching `unsafe`, `external_body`, or formal-spec files.

---

## Assessment & Rubric

Assessment weights sum strictly to `100%`, enforcing independent Tier 0 formal mastery before crediting Tier 1 assisted proof engineering:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Tier 0 Air-Gapped Separation-Logic & Rust Proof Exam** | `30%` | 3-hour closed-book written & air-gapped proof exam in RF-shielded Tier 0 hall (zero AI, zero internet) | `>= 65%` |
| **Five-Phase Tri-Backend Verified Rust Signature Lab** | `40%` | Tri-backend Rust broker (`Build`), machine-checked RefinedRust/Verus/Lean 4 proofs (`Prove`), defect audit (`Break`), verified patch (`Defend`), CRA/SLSA dossier (`Litigate`) | `>= 70%` |
| **Live Chalkboard & Proof-Assistant Oral Defence** | `20%` | 25-minute individual live viva: derive Iris/Verus invariants on board + live repair of perturbed proof in air-gapped Foundry terminal | `>= 70%` |
| **Weekly Verification Engineering Sets** | `10%` | Six graded weekly sets spanning Iris/Rocq, RefinedRust, Verus, and Charon/Aeneas/Lean 4 | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` with mandatory component floors | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Separation Logic & `unsafe` Soundness** | Airtight Iris/RefinedRust ownership invariants; zero aliasing/provenance errors under Miri and Rocq kernel | Sound ownership specs with minor manual proof verbosity in Lithium/Rocq | Verifies happy paths only; misses subtle drop/panic or aliasing edge cases | Unsound `unsafe` invariants, Miri failures, or unproved proof holes |
| **Verus SMT & Linear Ghost Engineering** | Clean `Tracked` permission design, deterministic low-latency SMT triggers, zero unsound `external_body` escapes | Verified concurrent module with occasional SMT flakiness or verbose ghost boilerplate | Relies on unchecked `assume` statements or overly broad trusted wrappers | Verification fails, times out indeterminately, or hides race condition |
| **Charon/Aeneas & Lean 4 Mastery** | Idiomatic safe Rust translating cleanly to Lean 4; crisp functional proofs with clean `#print axioms` audit | Clean translation and valid Lean 4 proofs with minor proof-engineering inefficiency | Requires awkward Rust rewrites or leaves partial specification coverage | Translation fails or proofs remain incomplete |
| **Live Oral Defence** | Articulates TCB differences across all 3 provers sharply; repairs perturbed Verus/Rocq/Lean goal live in `< 4 min` | Accurately explains own annotations and ghost tokens with occasional examiner cues | Confuses Verus `Ghost` vs. `Tracked` or cannot trace Aeneas backward functions | Cannot explain own submitted proofs or `unsafe` blocks (triggers integrity review) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners draw from and perturb the following 10 questions:

1. **Anatomy of `CVE-2025-68260`:** *Trace on the board exactly how `rust_binder`'s `Node::release` triggered memory corruption despite being written in Rust. Explain why `rustc`'s borrow checker did not reject it, and show how either a Verus `Tracked` lock token or an Iris lock invariant forces a compile-time/proof-time rejection.*
   - *Expected Mastery:* Traces moving `death_list` entries to a stack list, dropping the lock early, and racing with another thread's `unsafe` `.remove()` on `prev`/`next` pointers; specifies the exact lock-ownership invariant required before mutating list links.
2. **Foundational Proof Kernel vs. SMT Oracle:** *Compare the Trusted Computing Base of RefinedRust (checked by Rocq's kernel), Verus (backed by Z3 SMT), and Aeneas (checked by Lean 4's kernel). Why might a safety-critical organization accept Verus's larger TCB for a 15,000-line storage engine while insisting on RefinedRust or Lean 4 for a 1,000-line cryptographic or `unsafe` kernel core?*
   - *Expected Mastery:* Distinguishes small de Bruijn proof checkers (Rocq/Lean 4) from large C++ SMT solvers + Rust-to-SMT encoders (Verus), balancing proof-engineering velocity, concurrency expressiveness, and foundational soundness guarantees.
3. **Separating Conjunction vs. Classical Conjunction:** *Write the Iris separation-logic specification of a mutable swap function on two raw pointers `p` and `q`. Explain why `p |-> v1 * q |-> v2` rules out aliasing whereas `p |-> v1 /\ q |-> v2` does not, and relate this directly to Rust's `&mut` uniqueness invariant.*
   - *Expected Mastery:* Derives disjoint heap-domain semantics of `*`, demonstrates why `p = q` is impossible under `*`, and connects disjointness to Rust's aliasing XOR mutability rule.
4. **Lithium Automation Philosophy:** *How does Lithium (originating in RefinedC and used in RefinedRust) achieve predictable, fast separation-logic proof automation inside Rocq without relying on an external SMT solver or unbounded backtracking?*
   - *Expected Mastery:* Explains goal-directed separation-logic programming, deterministic rule selection, canonicalization of ownership predicates, and controlled handoff of pure arithmetic side conditions.
5. **Verus `Ghost<T>` vs. `Tracked<T>`:** *In Verus, both `Ghost<T>` and `Tracked<T>` erase completely at runtime. Why is `Ghost<T>` strictly insufficient for representing exclusive memory ownership (`PointsTo`) or a non-duplicable lock token?*
   - *Expected Mastery:* Explains that `Ghost<T>` is freely duplicable (`Copy`), which would let a proof fabricate two simultaneous exclusive permissions to the same pointer; `Tracked<T>` obeys Rust's affine/linear move checker so permissions are conserved.
6. **SMT Quantifier Trigger Instability ("Butterfly Effect"):** *A student's Verus proof passes on one commit and times out after renaming an unrelated helper lemma. Explain mechanically how E-matching triggers and quantifier matching loops cause Z3 instability, and give two disciplined strategies to make Verus proofs deterministic.*
   - *Expected Mastery:* Explains E-matching instantiation explosions and matching cycles; specifies explicit `#[trigger]` annotations, opaque definitions (`#[verifier::opaque]` + `reveal`), and modular lemma scoping (`assert(...) by { ... }`).
7. **Aeneas Backward Functions for Mutable Borrows:** *Consider `fn get_mut(v: &mut Vec<u32>, i: usize) -> &mut u32`. Since Lean 4 is a pure functional language without mutable memory, how does Aeneas translate this signature and preserve mutations performed through the returned reference?*
   - *Expected Mastery:* Explains the forward function returning the borrowed value alongside a backward function (continuation) taking the final mutated value of the borrowed element and returning the updated outer `Vec` once the borrow ends.
8. **Dangerous Trust Escapes (`external_body` and Axioms):** *Suppose an engineer verifies 99% of a Rust crate in Verus but places a single flawed `ensures` clause on an `#[verifier::external_body]` FFI wrapper. Show how a false postcondition on one leaf function can make the verifier silently prove `false` (and thus every security theorem in the entire crate).*
   - *Expected Mastery:* Demonstrates explosion (`False -> P`) inside SMT queries, stressing why Foundry CI must treat `external_body` and `unsafe` manifests as high-risk TCB artifacts requiring SLSA v1.2 Source L4 two-party review.
9. **Handling Panics & Integer Overflows Across Backends:** *How do RefinedRust, Verus, and Aeneas each model Rust arithmetic overflow (`a + b`) and slice bounds checks? Under what conditions can a verified Rust function still panic in release builds?*
   - *Expected Mastery:* Explains proof obligations for panic-freedom (arithmetic bounds, index bounds) across all three tools, noting the difference between debug overflow panics and release two's-complement wraparound unless explicitly specified (`checked_add`/`wrapping_add`).
10. **Live Proof Repair:** *Examiner injects a subtle off-by-one bug into an `ensures` clause or removes a `Tracked` permission threading step inside the student's submitted Verus or Lean 4 file on an air-gapped Foundry machine. Diagnose the error message live and restore a passing proof.*
    - *Expected Mastery:* Rapidly distinguishes specification bugs from missing loop invariants or moved linear tokens, confirming genuine personal authorship.

---

## AI Policy

`CHU-6D2` enforces CyberHeaven University's **Tier 0/1 (Bimodal)** policy:

- **Tier 0 (Air-Gapped — Zero AI Assistance):** Mandatory for the `30%` Separation-Logic & Rust Proof Exam, the `20%` Live Oral Defence, and Weeks 1–4 Iris/RefinedRust foundational exercises. All Tier 0 assessments occur inside **RF-shielded Tier 0 halls** on air-gapped Foundry workstations. Mastering ownership logic without AI prevents blind acceptance of subtly vacuous specifications or unsound `external_body` escapes.
- **Tier 1 (Audited Orchestration — Weeks 5–16 Signature Lab):** Students may use AI assistants during Weeks 5–16 to explore Verus loop invariants, draft Lean 4 tactic sequences, or refactor repetitive RefinedRust annotations, strictly governed by mandatory signed **Git Provenance & Prompt Audit Logs** and automated Foundry CI verification. Every line of AI-assisted proof must be checked by the Rocq, Verus, or Lean 4 kernel with zero unproved holes and defended personally without AI during the Tier 0 Oral Defence.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring is used (**EU AI Act Art. 5**). Any formative self-study viva tool obeys **Art. 50** transparency (active August 2, 2026), human-only final evaluation, and **Annex III** conformity by **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`).

---

## Safety & Dual-Use Scope

`CHU-6D2` is purely defensive, teaching machine-checked verification of memory-safe and `unsafe` systems code:

- **Synthetic Isolated Foundry Workspaces Only:** All concurrency races, `unsafe` aliasing faults, and `CVE-2025-68260` analogs run strictly inside isolated synthetic Foundry containers using pedagogical broker code. Zero live Linux kernels or production deployments are targeted.
- **Zero Weaponized Artifacts:** No exploit chains, kernel privilege-escalation payloads, or offensive evasion tools are developed. Every `Break` demonstration consists of a minimal deterministic sanitizer/Miri/Loom witness proving the unsoundness of a specification or `unsafe` block, paired immediately with its formal proof repair.
- **Governance & Disclosure:** Students adhere to the **CHU Adversarial Covenant**, **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** if any genuine upstream soundness bug is discovered in open-source verification toolchains or Rust libraries, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026 via **Commission Delegated Regulation (EU) 2026/2288**) scientific-research standards.

---

## Readings & Resources

### Seminal Papers & Official Documentation
1. **Lennard Gäher, Michael Sammler, Ralf Jung, Robbert Krebbers, and Derek Dreyer**, *RefinedRust: A Type System for High-Assurance Verification of Rust Programs*, Proceedings of the ACM on Programming Languages (PLDI 2024), Vol. 8, Issue PLDI — [https://doi.org/10.1145/3656422](https://doi.org/10.1145/3656422); project: [https://plv.mpi-sws.org/refinedrust/](https://plv.mpi-sws.org/refinedrust/); Iris: [https://iris-project.org/](https://iris-project.org/).
2. **Michael Sammler, Rodolphe Lepigre, Robbert Krebbers, Kayvan Memarian, Derek Dreyer, and Deepak Garg**, *RefinedC: Automating the Foundational Verification of C Code with Refined Ownership Types* (introducing Lithium separation-logic automation), PLDI 2021 — [https://doi.org/10.1145/3453483.3454036](https://doi.org/10.1145/3453483.3454036); project: [https://plv.mpi-sws.org/refinedc/](https://plv.mpi-sws.org/refinedc/).
3. **Ralf Jung, Jacques-Henri Jourdan, Robbert Krebbers, and Derek Dreyer**, *RustBelt: Securing the Foundations of the Rust Programming Language*, Proceedings of the ACM on Programming Languages (POPL 2018), Vol. 2, Issue POPL — [https://doi.org/10.1145/3158154](https://doi.org/10.1145/3158154); project: [https://plv.mpi-sws.org/rustbelt/popl18/](https://plv.mpi-sws.org/rustbelt/popl18/).
4. **Andrea Lattuada, Travis Hance, Chanhee Cho, Matthias Brun, Isitha Subasinghe, Yi Zhou, Jon Howell, Bryan Parno, and Chris Hawblitzel**, *Verus: Verifying Rust Programs using Linear Ghost Types*, Proceedings of the ACM on Programming Languages (OOPSLA 2023), Vol. 7, Issue OOPSLA1 — [https://doi.org/10.1145/3586037](https://doi.org/10.1145/3586037); tool: [https://github.com/verus-lang/verus](https://github.com/verus-lang/verus).
5. **Andrea Lattuada, Travis Hance, Jay Bosamiya, Matthias Brun, Chanhee Cho, Hayley LeBlanc, Pranav Srinivasan, Reto Achermann, Tej Chajed, Chris Hawblitzel, Jon Howell, Jacob R. Lorch, Oded Padon, and Bryan Parno**, *Verus: A Practical Foundation for Systems Verification*, Proceedings of the 30th ACM Symposium on Operating Systems Principles (SOSP 2024) — [https://doi.org/10.1145/3694715.3695952](https://doi.org/10.1145/3694715.3695952); docs: [https://verus-lang.github.io/verus/guide/](https://verus-lang.github.io/verus/guide/).
6. **Son Ho and Jonathan Protzenko**, *Aeneas: Rust Verification by Functional Translation*, Proceedings of the ACM on Programming Languages (ICFP 2022), Vol. 6, Issue ICFP — [https://doi.org/10.1145/3547647](https://doi.org/10.1145/3547647); tool: [https://github.com/AeneasVerif/aeneas](https://github.com/AeneasVerif/aeneas).
7. **Traian Șerbănuță, Jun Xu, Andrei Ștefănescu, and Cosmin Radoi**, *Solving VeriContest with a Lean-Backed Rust Verifier* (`Rust-Prover`), arXiv:2610.03994 (October 2026) — [https://arxiv.org/abs/2610.03994](https://arxiv.org/abs/2610.03994).
8. **NVD / Linux Kernel Security Team**, *CVE-2025-68260: Race condition in `rust_binder` `death_list` handling during `Node::release`* (December 2025) — [https://nvd.nist.gov/vuln/detail/CVE-2025-68260](https://nvd.nist.gov/vuln/detail/CVE-2025-68260).
9. **Jeremy Avigad, Leonardo de Moura, Soonho Kong, Sebastian Ullrich, and the Lean Community**, *Theorem Proving in Lean 4* (open online book) — [https://lean-lang.org/theorem_proving_in_lean4/](https://lean-lang.org/theorem_proving_in_lean4/).
10. **Son Ho, Guillaume Boisseau, Lucas Franceschino, Yoann Prak, Aymeric Fromherz, and Jonathan Protzenko**, *Charon: An Analysis Framework for Rust* (CAV 2025), arXiv:2410.18042 — [https://arxiv.org/abs/2410.18042](https://arxiv.org/abs/2410.18042).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6D2` (`volatile_pct: 15`, strictly `<= 18%`) captures rapidly advancing Rust-verification tooling, kernel adoption case studies, and Lean-backend translators refreshed annually via Curriculum-CI without altering the NVAO-locked ILOs:

- **Linux Kernel Rust Post-Experimental Baseline (`2026-12-29`):** Integrates post-December-2025 mainline Linux kernel Rust abstractions (starting from Miguel Ojeda's December 13, 2025 patch concluding the experimental phase) and emerging CVEs in `unsafe` kernel bindings anchored by **`CVE-2025-68260`** (`rust_binder` race condition).
- **RefinedRust 2, Verus & Lean 4 Backend Convergence:** Tracks the Foundry-pinned **RefinedRust 2** development line (the course's name for the post-PLDI-2024 `refinedrust-dev` toolchain, not a separately published system) on a Rocq `9.3.0`/Iris toolchain whose exact Iris/RefinedRust versions are fixed in the Nix lockfile once mutually compatible, Verus concurrency libraries, Charon/Aeneas Lean 4 support for traits and closures, and emerging Lean-backed Rust translation pipelines such as **Rust-Prover** (`arXiv:2610.03994`, October 2026). *(Note: Underlying SMT solver versions such as Z3 are pinned deterministically in Foundry Nix lockfiles rather than asserting unverified 2026 release numbers.)*
- **Regulatory & Provenance Alignment:** Updates the `Litigate` phase against active **EU CRA Art. 14** reporting (live September 11, 2026; full CE conformity December 11, 2027) and **SLSA v1.2 Build L3 / Source L4 (Two-party review)** controls governing `unsafe` and formal-specification diffs.

---

## Diagrams

### Tri-Backend Verified Rust Architecture (`CHU-6D2`)

```mermaid
flowchart TB
    SRC["Rust Systems Codebase<br/>(Safe Policy + Concurrent Protocol + unsafe Intrusive Store)"]

    subgraph RR["Backend 1: RefinedRust 2 (Iris / Rocq 9.3)"]
        RR1["unsafe Raw Pointers &<br/>Intrusive Linked Lists"]
        RR2["Refinement Ownership Types<br/>+ Lithium Automation"]
        RR3["Foundational Rocq Kernel Check<br/>(Minimal TCB)"]
    end

    subgraph VR["Backend 2: Verus (Linear Ghost Types)"]
        VR1["Concurrent State Machines<br/>& Lock-Guarded Release"]
        VR2["Tracked PointsTo Tokens<br/>+ Zero-Cost Erasure"]
        VR3["SMT Solver Check (Z3)<br/>(High Automation)"]
    end

    subgraph LN["Backend 3: Charon / Aeneas -> Lean 4"]
        LN1["Safe Wire Codec &<br/>Capability Policy Logic"]
        LN2["MIR -> LLBC -> Pure Functional<br/>Model + Backward Functions"]
        LN3["Lean 4 Kernel Check<br/>(#print axioms Audit)"]
    end

    SRC --> RR1
    RR1 --> RR2
    RR2 --> RR3

    SRC --> VR1
    VR1 --> VR2
    VR2 --> VR3

    SRC --> LN1
    LN1 --> LN2
    LN2 --> LN3
```

### Five-Phase Tri-Backend Signature Crucible (`CVE-2025-68260` Defense)

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>3-Layer Rust Broker:<br/>unsafe List · Lock Protocol<br/>Safe Policy Codec"] --> P["2. PROVE<br/>RefinedRust (Rocq) +<br/>Verus (Tracked Locks) +<br/>Aeneas (Lean 4) — 0 Holes"]
    P --> BR["3. BREAK<br/>Audit 3 Injected Faults:<br/>Lock-Drop Race · Aliasing UB<br/>Cross-Layer Spec Desync"]
    BR --> D["4. DEFEND<br/>Eliminate external_body,<br/>Strict Provenance + Miri,<br/>Unified CI Spec Replay"]
    D --> L["5. LITIGATE & VIVA<br/>CVE-2025-68260 Analog Memo<br/>CRA Art. 14 (11 Sep 2026) + SLSA v1.2<br/>Build L3 / Source L4 + 25-Min Viva"]
```
