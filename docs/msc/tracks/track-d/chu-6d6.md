---
code: "CHU-6D6"
title: "Rocq 9.3 Metaprogramming"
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
  - "CHU-6D1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
assessment:
  "Tier 0 Air-Gapped Type-Theory & Reflection Exam": 30
  "Five-Phase Rocq 9.3 Verified-Solver & PCC Crucible": 40
  "Live Chalkboard & Rocq 9.3 Terminal Oral Defence": 20
  "Weekly Ltac2, MetaRocq & Rocq-Elpi Engineering Sets": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6d6.webp"
last_verified: "2026-12-29"
---

# `CHU-6D6`: Rocq 9.3 Metaprogramming

![CHU-6D6 Rocq 9.3 Metaprogramming, Ltac2, MetaRocq, and Proof by Reflection](../../../assets/images/courses/chu-6d6.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track D) | Semester 2 | `MSC-D` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Industrial-scale formal verification—spanning CompCert (`CHU-6D4`), RefinedRust/Iris (`CHU-6D2`), certified cryptographic libraries, and security-policy proof-carrying code—collapses rapidly under manual proof scripts. A hand-crafted tactic script that works for a 200-line textbook proof becomes an unmaintainable, exponentially slow liability on a 50,000-line systems codebase whenever a single data-structure field changes. Scaling machine-checked security from isolated academic demonstrations to maintainable critical infrastructure requires treating **proof automation itself as first-class, statically typed, and formally verified software engineering**.

With the release of `Rocq 9.0.0` on March 12, 2025, the world's premier dependent-type proof assistant completed its historic transition from *Coq* to **The Rocq Prover**, unifying its CLI (`rocq`), decoupling the lean foundational prelude (**Corelib** / `rocq-core`) from the external standard library (**Stdlib** / `rocq-stdlib`), and elevating **Ltac2** into Corelib as a first-class statically typed tactic language. By **Rocq 9.3.0** (released 2026-09-19), modern Rocq proof engineering centers around hermetic Dune builds (`rocq.theory` stanzas, which Rocq 9.3 requires Dune `3.21.0+` to support, and the new `-package DEP` option that adds the correct `-Q`/`-I` flags for `DEP` and its transitive dependencies), ergonomic OCaml-inspired Ltac2 pipelines (the new `@@` and `|>` notations), **MetaRocq** (formerly MetaCoq: self-formalized PCUIC type checking and certified erasure shrinking the extraction Trusted Computing Base), and **Rocq-Elpi** (embedding higher-order logic programming in $\lambda$Prolog/ELPI for clean binder-safe metaprogramming).

`CHU-6D6` transforms Track D students from proof *users* into verification *toolsmiths*. Inside the **HeavenForge Foundry**, candidates master all four pillars of modern Rocq `9.3.0` metaprogramming—**Ltac2**, **Proof by Reflection** (building verified decision procedures on par with `ring` and `lia`), **MetaRocq** (quoting/unquoting terms, certified type checking, and verified erasure), and **Rocq-Elpi** (higher-order abstract syntax derivations and custom commands)—culminating in an end-to-end **Proof-Carrying Code (PCC)** and verified extraction workbench whose proof terms check cleanly inside Rocq's minimal kernel with strictly zero unproved proof holes.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6D6` (`>= 85%` of course content) and remain invariant across annual Living Syllabus updates:

1. **ILO-1 (Modern Rocq 9.x Architecture & Hermetic Build Engineering):** Architect modular, parallelized verification projects using the **Corelib / Stdlib** split, Dune `rocq.theory` stanzas, universe polymorphism discipline, and reproducible Foundry Nix builds meeting **SLSA v1.2 Build L3** (isolated builds + unforgeable provenance; Foundry tightens locally to hermetic Nix builds).
2. **ILO-2 (Typed Tactic Programming in Ltac2):** Engineer fast, maintainable, statically typed proof automation in **Ltac2**—mastering algebraic data types, mutable references, backtracking control (`Control.plus`, `Control.zero`, `Control.case`, `Control.once`), term quotations (`constr:(...)`, `open_constr:(...)`), and Rocq `9.3.0` `@@`/`|>` tactic pipelines without falling into legacy untyped Ltac1 pitfalls.
3. **ILO-3 (Proof by Reflection & Verified Decision Procedures):** Design syntax ASTs, denotation functions (`eval`), reification engines (in Ltac2 or typeclasses), and machine-checked soundness theorems (`forall e, solve e = true -> eval e`), constructing verified decision procedures for security policies, finite-field identities, or bounded linear arithmetic whose kernel checks execute in milliseconds via `vm_compute` / `native_compute`.
4. **ILO-4 (Self-Verification, Quoting & Certified Erasure with MetaRocq):** Manipulate quoted PCUIC terms via **MetaRocq**, explain how MetaRocq's verified type checker shifts trust from the OCaml kernel to a formal Trusted Theory Base (TTB), and apply certified erasure to extract verified decision procedures and security checkers with minimized extraction TCB.
5. **ILO-5 (Higher-Order Logic Programming with Rocq-Elpi):** Implement binder-safe metaprograms, custom Rocq commands, and generic boilerplate generators (decidable equality, serialization/deserialization invariants, induction principles) using **Rocq-Elpi** ($\lambda$Prolog / HOAS), contrasting Elpi's unification-driven paradigm against Ltac2 and MetaRocq.
6. **ILO-6 (Proof-Carrying Code, Kernel Hygiene & Adversarial Soundness Auditing):** Build a Proof-Carrying Code (PCC) verifier where untrusted producers ship checkable certificates verified by a small Rocq-extracted checker; audit and expose unsound extraction, `vm_compute` trust assumptions, universe inconsistencies, and illicit axioms (`Print Assumptions`); and defend formal toolchain assurance under EUCC and EU CRA requirements.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Type-Theory & Reflection Exam + Weekly Sets | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Five-Phase Verified-Solver & PCC Crucible (`Build`, `Prove`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Weekly Engineering Sets + Live Terminal Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-6` | Five-Phase Crucible (`Break`, `Defend`, `Litigate`) + Oral Defence | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies dependent type theory foundations, inductive families, soundness/completeness proofs, and formal specification methodology.
- **`CHU-6D1` (Machine-Checked OS Verification (seL4), Semester 1):** Exposes students first-hand to the engineering pain of maintaining large-scale interactive proof scripts—motivating why typed metaprogramming, reflection, and certified extraction are indispensable for production verification.

### Math-to-Metal Traceability Chain

`CHU-6D6` connects the Calculus of Inductive Constructions directly to executable binary checkers and scalable industrial proof factories:

1. **Proof by Reflection $\to$ Order-of-Magnitude Proof-Size Compression:** Instead of emitting megabyte-sized proof terms stepping through every arithmetic or access-control rule one lemma at a time, a reflective decision procedure proves soundness *once* (`solve_sound`) and reduces verification of an arbitrarily large security policy instance to a single fast conversion check (`vm_compute; reflexivity`).
2. **MetaRocq Certified Erasure $\to$ Minimal-TCB Extracted Executables:** Standard Rocq-to-OCaml extraction is an unverified OCaml plugin; certified erasure in MetaRocq proves that erasing `Prop` proof terms preserves computational semantics, closing a notorious TCB gap between verified proofs and running binaries.
3. **Capstone Multiplier (`CHU-701`, `CHU-702` & `CHU-6D5`):** Domain-specific Ltac2 and reflective decision procedures built in `CHU-6D6` directly accelerate student thesis artifacts in `CHU-702` and serve as deterministic leaf solvers invoked by neural proof-synthesis agents in `CHU-6D5`.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 semester calendar (**16 teaching weeks** + 1 buffer week + 2–3 exam/viva weeks; `5 ECTS = 140 h`), `CHU-6D6` progresses from modern Rocq `9.3.0` architecture through Ltac2, reflection, MetaRocq, Rocq-Elpi, and Proof-Carrying Code across 16 structured weeks:

| Week | Module Topic & Dependent-Type Metaprogramming Theory | Foundry Studio & Practical Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Modern **Rocq `9.3.0`** Ecosystem: Transition from Coq (Mar 2025), **Corelib vs. Stdlib** Split & `rocq` CLI | Provision hermetic Foundry Nix workspace (Rocq `9.3.0`, Dune `3.21.0+`, MetaRocq, Rocq-Elpi); migrate legacy module to `Corelib` | Weekly Set 1 (`Corelib`/`Stdlib` Migration) |
| 2 | Reproducible Proof Engineering with Dune `rocq.theory`: Package Layouts (`-package DEP`), Incremental Builds & Universe Hygiene | Configure multi-library `rocq.theory` Dune workspace with strict `-w +default` warning gates and parallel Foundry CI | Studio Checkpoint 1 (Hermetic `rocq.theory` Build) |
| 3 | **Ltac2** Foundations: Static Typing, Algebraic Data Types, Effects, `Control` Monad & Rocq `9.3.0` `@@`/`|>` Pipelines | Rewrite brittle untyped Ltac1 automation into modular, statically typed Ltac2 libraries with clean error reporting | Weekly Set 2 (Typed Ltac2 Automation) |
| 4 | Advanced **Ltac2**: Term Inspection (`Constr.Unsafe`), Matching (`lazy_match!`), Backtracking Control & Proof-State Hygiene | Build an Ltac2 goal-normalizer and custom hypothesis-indexing engine avoiding exponential backtracking | Studio Checkpoint 2 (Ltac2 Term-Inspecting Solver) |
| 5 | **Proof by Reflection I**: Deep vs. Shallow Embeddings, Reified ASTs, Interpretation Functions & Soundness Proofs | Implement a small-scale reflective boolean/ACL tautology checker in Rocq `9.3.0` and prove `solver_sound` | Weekly Set 3 (Reflective Soundness Theorem) |
| 6 | **Proof by Reflection II**: Internals of `ring`, `lia` & `lra`; Certificate-Checking vs. Full Decision Procedures; `vm_compute` | Build an untrusted certificate producer (in Ltac2/OCaml) paired with a verified reflective certificate checker for linear bounds | Studio Checkpoint 3 (Reflective Certificate Checker) |
| 7 | Typeclasses vs. Canonical Structures for Automated Reification & Proof Search | Implement automatic term reification comparing Ltac2 traversal against typeclass / canonical-structure inference | Weekly Set 4 (Reification Benchmarks) |
| 8 | Mid-Term Integration: Scaling Reflective Decision Procedures to 10,000-Rule Security Policies in `< 1s` | Benchmark proof-term size, kernel checking time, and memory usage (`Check` / `Qed` / `vm_compute`) in Foundry CI | Mid-Term Tier 0 Type-Theory Checkpoint (Formative) |
| 9 | **MetaRocq (MetaCoq)** Architecture: PCUIC Formalization, Template-Rocq Quoting/Unquoting & Safe Environments | Quote Rocq security-policy terms into MetaRocq ASTs, perform syntactic verification passes, and unquote back safely | Weekly Set 5 (MetaRocq Quoting & Transforms) |
| 10 | **MetaRocq** Verified Type Checking & Certified Erasure: Moving from OCaml TCB to Formal Trusted Theory Base (TTB) | Run MetaRocq's certified erasure pipeline on a verified policy/crypto checker; inspect residual TCB assumptions | Lab Milestone 1 (Certified Erasure Pipeline) |
| 11 | **Rocq-Elpi (Coq-Elpi)** Foundations: $\lambda$Prolog, Higher-Order Abstract Syntax (HOAS), Unification & Custom Commands | Author a Rocq-Elpi custom command automatically deriving decidable equality and structural invariants for inductive ASTs | Weekly Set 6 (Rocq-Elpi Generic Deriver) |
| 12 | Advanced **Rocq-Elpi**: Binder-Safe Program Transformations, Elaboration Hooks & Comparing Ltac2 vs. MetaRocq vs. Elpi | Implement a Rocq-Elpi tactic discharging capability-monotonicity side conditions; produce 3-paradigm architecture matrix | Lab Milestone 2 (`Build` + `Prove` Freeze) |
| 13 | **Proof-Carrying Code (PCC)** & Verified Extraction: Untrusted Code/Proof Producers, Kernel Checkers & OCaml/Wasm Targets | Assemble end-to-end PCC pipeline where untrusted policy/bytecode bundles ship checkable certificates validated by extracted checker | Lab Milestone 3 (End-to-End PCC Prototype) |
| 14 | **Metaprogramming Soundness Crucible (`Break` Start):** Hunting Unsound Extraction, Axiom Leaks, Universe Bugs & Reification Flaws | Receive Break-team faulted synthetic Rocq `9.3.0` solver & extraction project in Foundry; expose soundness breaches | Lab `Break` Audit Begins |
| 15 | **Crucible Resolution (`Break` & `Defend`):** Demonstrating Soundness Violations, Patching Metaprograms & Re-Proving Cleanly | Produce minimal `False` / mis-extracted counterexamples, harden extraction/reflection/CI gates, and pass full Foundry replay | Lab `Break` + `Defend` Submission |
| 16 | High-Assurance Toolchain Litigation (`Litigate`): TCB/TTB Disclosure, **SLSA v1.2**, **EUCC** / **EU CRA** & Mock Oral Defences | Author a formal TCB/TTB assurance dossier for a Rocq-extracted security verifier under EUCC and CRA; conduct mock vivas | Final Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = buffer/recovery and proof profiling; Weeks 18–20 = Tier 0 Air-Gapped Type-Theory & Reflection Exam and 25-minute Live Terminal Oral Defence.)*

---

## Five-Phase Signature Lab

The Signature Lab of `CHU-6D6`—**The Rocq 9.3 Reflective Security-Policy Solver & Proof-Carrying Code Crucible**—runs hermetically inside the **HeavenForge Foundry** using Dune `rocq.theory` builds pinned via Nix.

### Build

Students architect a modular Rocq `9.3.0` metaprogramming library and Proof-Carrying Code (PCC) verification stack split cleanly across `Corelib` and `Stdlib`:

1. **Reflective Domain Solver (`Corelib` + `Ltac2`):** Formalize a security-critical domain language (capability-attenuation firewall policies or bounded bitvector/modular-arithmetic invariants), implement a fast certified decision procedure (`check_cert : PolicyAST -> Certificate -> bool`), and write a typed **Ltac2** reifier and certificate synthesizer using Rocq `9.3.0` `@@`/`|>` pipelines.
2. **Generic Derivation Plugin (`Rocq-Elpi`):** Implement a **Rocq-Elpi** command that automatically generates decidable equality, canonical serialization codecs, and well-formedness lemmas for arbitrary finite inductive policy ASTs without hand-written boilerplate.
3. **Certified Extraction & PCC Checker (`MetaRocq`):** Extract the verified certificate checker via **MetaRocq** certified erasure (contrasted against standard Rocq extraction) into a standalone executable PCC gate capable of validating untrusted producer certificates in milliseconds.

### Prove

Foundry CI compiles the entire `rocq.theory` Dune project with zero warnings, **strictly zero unproved proof holes**, and clean `Print Assumptions` audits:

1. **Reflective Soundness Theorem:** Machine-check `Theorem check_cert_sound : forall env ast cert, check_cert ast cert = true -> denote env ast`, guaranteeing that any certificate accepted by the fast boolean checker mathematically implies the target security property.
2. **Reification Completeness & Performance Benchmark:** Demonstrate that the Ltac2 reifier and `vm_compute` reflective tactic discharge `1,000+` synthetic policy obligations at least `20x` faster (illustrative Foundry performance floor) than non-reflective term-building tactics, with bounded `.vo` artifact sizes.
3. **Axiom & TCB Cleanliness (`Print Assumptions`):** Prove that `check_cert_sound` depends on zero custom axioms (closed under CIC + optional explicitly audited standard functional extensionality only where justified) and verify exact MetaRocq erasure preconditions.

### Break

In Weeks 14–15, an assigned **Break-team** injects **three subtle metaprogramming and extraction soundness defects** into each team's synthetic Foundry challenge repository:

1. **Defect 1 — Unsound Extraction Realization (`Extract Constant` Misconfiguration):** A handwritten standard-extraction directive maps Rocq's unbounded `Z` or `nat` arithmetic directly onto wrapping 63-bit OCaml `int` without range guards, enabling a crafted synthetic certificate to overflow and pass the extracted PCC binary despite `check_cert_sound` remaining 100% proved inside Rocq!
2. **Defect 2 — Reification Desynchronization & Unsound `Ltac2` Unsafe Construction:** A buggy `Constr.Unsafe` tactic constructs an ill-typed or mis-indexed de Bruijn term—or a reflective reifier drops a negation/boundary flag when translating a subtle policy expression—causing the automation to stall or silently verify the wrong goal unless audited properly.
3. **Defect 3 — Hidden Axiom / Proof-Irrelevance & `native_compute` Trust Leak:** A helper library pulls in an inconsistent classical/propositional-extensionality combination or relies on un-audited opaque assumptions masked from cursory code review, violating closed-term soundness under `Print Assumptions`.

Students must uncover all three flaws, trigger a concrete false-accept on the mis-extracted PCC binary (Defect 1), produce the exact `Print Assumptions` / kernel-rejection diagnostics (Defects 2 and 3), and trace the exact TCB boundary where each failure bypassed naive checks.

### Defend

Students close every vulnerability across Rocq, Dune, MetaRocq, and Foundry CI:

- **Eliminate Unsound Extraction:** Replace unchecked `Extract Constant` overrides with Rocq `Corelib` primitive 63-bit integer proofs (`Uint63`/`Sint63` with explicit overflow semantics) or certified **MetaRocq** erasure, verifying bitwise equivalence against reference test vectors.
- **Enforce Kernel-Checked Reification & Safe Ltac2:** Guard every `Ltac2` term transformation with safe conversion checks, write explicit unit tests verifying reflective tactics fail closed on malformed inputs, and enforce `-w +all` warnings in `rocq.theory`.
- **Automated `Print Assumptions` CI Gate:** Add a mandatory Foundry CI verification target running `Print Assumptions` on every exported top-level theorem and failing the build automatically if any unlisted axiom appears.

### Litigate

High-assurance organizations increasingly deploy extracted proof checkers in aerospace, finance, and sovereign cloud gateways—yet auditors rarely inspect the extraction boundary or kernel assumptions. Teams deliver a **Formal Toolchain TCB/TTB Assurance Dossier**:

- **TCB vs. TTB Audit Statement (EUCC & EU CRA):** Clearly distinguish the Rocq `9.3.0` kernel, `vm_compute` bytecode evaluator, standard OCaml extraction, and MetaRocq's certified erasure/Trusted Theory Base for an EUCC *High* evaluator, explaining how Defect 1 (`Extract Constant` integer wraparound) would trigger **EU CRA Art. 14** reporting duties (24 h early warning, 72 h notification, final report within 14 days of a corrective measure; applicable from 11 September 2026) if shipped in a commercial product and actively exploited, and relating the evaluation to the EUCC Implementing Regulation (EU) 2024/482.
- **SLSA v1.2 & Hermetic Foundry Proof-Factory Policy:** Specify a Foundry Dune + Nix build attestation workflow meeting **SLSA v1.2 Build L3** (isolated build platform + unforgeable provenance; SLSA does not mandate hermeticity, which Foundry enforces as an institutional tightening) and **Source L4 (Two-party review)** where CHU policy tightens the SLSA minimum (changes in protected branches agreed by two or more trusted persons: uploader plus a different reviewer, or two different reviewers) into mandatory sign-off by two independent reviewers on any file containing `Axiom`, `Parameter`, `Extract`, or `Constr.Unsafe`.

---

## Assessment & Rubric

Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Tier 0 Air-Gapped Type-Theory & Reflection Exam** | `30%` | 3-hour closed-book written & air-gapped Rocq `9.3.0` exam in RF-shielded Tier 0 hall (zero AI, zero internet) | `>= 65%` |
| **Five-Phase Rocq 9.3 Verified-Solver & PCC Crucible** | `40%` | Reflective solver (`Ltac2`), `Rocq-Elpi` deriver, `MetaRocq` erasure (`Build`/`Prove`), 3 soundness exposures (`Break`), hardened CI (`Defend`), TCB/TTB dossier (`Litigate`) | `>= 70%` |
| **Live Chalkboard & Rocq 9.3 Terminal Oral Defence** | `20%` | 25-minute individual live viva: derive reflective soundness & erasure invariants on board + live debugging of perturbed Ltac2/reflection script in air-gapped terminal | `>= 70%` |
| **Weekly Ltac2, MetaRocq & Rocq-Elpi Sets** | `10%` | Six bi-weekly graded Dune `rocq.theory` repositories checked via Foundry CI | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` with mandatory passing floors on Exam, Crucible, and Oral Defence | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Ltac2 & Dune `rocq.theory` Mastery** | Clean, statically typed Ltac2 modules using Rocq `9.3.0` conventions, `Corelib`/`Stdlib` discipline, and zero-warning hermetic Dune builds | Well-structured Ltac2 scripts and working Dune stanzas with minor redundancy or suboptimal backtracking | Falls back to brittle untyped Ltac1 idioms or fragile manual proof scripts | Code fails Dune build, leaks unsafe ill-typed terms, or relies on unproved holes |
| **Reflection, MetaRocq & Rocq-Elpi** | Airtight reflective soundness theorem with fast `vm_compute` checking, clean Elpi HOAS deriver, and working MetaRocq erasure pipeline | Sound reflective decision procedure and working Elpi/MetaRocq integration with minor performance or generality limits | Builds toy reflection without scalable reification or omits erasure TCB auditing | Unsound reflection denotation, failing kernel check, or unverified shortcuts |
| **Soundness Auditing (`Break`/`Defend`)** | Reproduces all 3 injected defects (including false-accept on mis-extracted PCC binary) and closes every escape via automated CI gates | Identifies and fixes 2–3 defects cleanly with minor gaps in extraction TCB analysis | Spots syntactic issues but misses semantic `Extract Constant` overflow hazard | Fails to audit `Print Assumptions` or approves unsound extraction overrides |
| **Live Oral Defence** | Explains CIC, reflection, PCUIC erasure, and HOAS sharply; debugs a live perturbed Ltac2/reflective goal in `< 4 min` | Accurately explains own Ltac2, Elpi, and MetaRocq modules with light examiner prompting | Confuses kernel checking vs. extraction TCB or struggles to trace `vm_compute` | Cannot explain own submitted Rocq files (triggers academic integrity review) |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 questions during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Why Proof by Reflection Scales When Term-Building Tactics Collapse:** *Compare verifying a 2,000-term linear-arithmetic or firewall-policy goal via an Ltac2 term-building tactic versus a verified reflective decision procedure with `vm_compute`. Explain both the proof-term size difference and the exact extra TCB component introduced by `vm_compute`.*
   - *Expected Mastery:* Explains that term-building emits $O(N)$ or $O(N^2)$ kernel-checked proof-term nodes (one per rewriting or arithmetic step) whereas reflection emits only the $O(N)$-size reified instance plus a single application of `check_sound` whose premise is discharged by conversion (`vm_compute`/`reflexivity`), so no per-step proof nodes exist; notes that `vm_compute` adds the bytecode virtual machine (and `native_compute` adds the OCaml compiler) to the kernel TCB relative to pure reduction.
2. **Rocq 9.0–9.3.0 Corelib vs. Stdlib Architectural Split:** *Why did the Rocq Prover team split the monolithic Coq standard library into `Corelib` (`rocq-core`) and `Stdlib` (`rocq-stdlib`) starting in Rocq 9.0, and how does Dune's `rocq.theory` stanza (`-package DEP` in Rocq `9.3.0`) enforce cleaner verification dependency boundaries?*
   - *Expected Mastery:* Explains minimizing the core prelude (basic types, primitive integers/floats/arrays/strings, native Ltac2) to decouple kernel evolution from legacy standard-library baggage and enable lean, reproducible third-party ecosystems like MathComp or Iris.
3. **Why Untrusted Certificate Generation + Verified Checker Beats Full Verified Solvers:** *In `lia` and Proof-Carrying Code, why is it often far superior to run an untrusted OCaml/SMT/LLM oracle that outputs a witness certificate and verify that certificate with a 150-line proved Rocq checker rather than verifying the entire heuristic solver inside Rocq?*
   - *Expected Mastery:* Explains separation of *search* (heuristics, performance, untrusted) from *checking* (small, simple, machine-checked soundness theorem), directly embodying the de Bruijn criterion and eliminating heuristic complexity from the proof burden.
4. **The Unsound Extraction Trap (`Extract Constant`):** *Suppose `Theorem check_sound` compiles in Rocq with `Closed under the global context` (`Print Assumptions` returns zero axioms). Demonstrate on the board how a single line `Extract Constant Z.add => "(+)"` targeting OCaml `int` can still cause the extracted security monitor to accept an attacker's invalid policy.*
   - *Expected Mastery:* Demonstrates 63-bit signed OCaml integer wraparound violating mathematical integer properties of Rocq's `Z`, stressing why primitive `Uint63`/`Sint63` specifications or certified MetaRocq erasure are essential.
5. **MetaRocq's Shift from Trusted Code Base (TCB) to Trusted Theory Base (TTB):** *What does MetaRocq's theorem *"Correct and Complete Type Checking and Certified Erasure for Coq/Rocq, in Coq/Rocq"* actually prove, and why can Gödel's second incompleteness theorem never let MetaRocq eliminate all assumptions?*
   - *Expected Mastery:* Explains proving soundness and completeness of an executable PCUIC type checker relative to formal PCUIC typing rules and verified `Prop` erasure, while explicitly noting reliance on strong normalization / logical consistency of the underlying type theory (the Trusted Theory Base).
6. **Ltac2 vs. MetaRocq vs. Rocq-Elpi Selection Criteria:** *Given three tasks—(a) fast goal-directed tactic automation inside proofs, (b) generating decidable-equality and induction schemes cleanly across arbitrary inductive types with binders, and (c) formally verifying a source-to-source program transformation with a soundness proof—assign each task to Ltac2, Rocq-Elpi, or MetaRocq and defend your architecture.*
   - *Expected Mastery:* Maps (a) to Ltac2 (fast, typed, native Corelib tactic engine), (b) to Rocq-Elpi (HOAS binder hygiene, declarative unification, custom commands), and (c) to MetaRocq (deep formal PCUIC AST + certified theorems/erasure inside Rocq).
7. **Ltac2 Static Typing & `Constr.Unsafe` Discipline:** *Why does Ltac2 distinguish safe quoted term construction (`constr:(...)`) from `Constr.Unsafe.make`? What guarantees remain intact even if a student's `Constr.Unsafe` code constructs an ill-typed term?*
   - *Expected Mastery:* Explains that safe quotations typecheck at elaboration time whereas `Constr.Unsafe` builds raw unchecked ASTs that fail loudly when passed to the Rocq kernel at `Qed`—preserving logical soundness (kernel never trusts tactics) at the cost of fragile tactic runtime errors.
8. **Backtracking & Performance Hazards in Tactics:** *Explain the difference between `Control.plus` and deterministic branching in Ltac2, and diagnose how an accidental multi-branch tactic inside a `repeat` loop can trigger exponential blowup during `Foundry` CI proof checking.*
   - *Expected Mastery:* Traces backtracking failure continuations, explains committing deterministic choices (`Control.once`, `lazy_match!`), and demonstrates profiling proof-check latency cleanly.
9. **Universe Polymorphism & Inconsistency Traps:** *Why does Rocq enforce a stratified universe hierarchy (`Type_0 : Type_1 : ...`) rather than `Type : Type`? How can an improperly constrained monomorphic library trigger a `Universe inconsistency` error only when two independently verified Track D libraries are composed?*
   - *Expected Mastery:* Links `Type : Type` directly to Girard's / Hurkens's paradox (proving `False`), explains global monomorphic universe constraints colliding across modules, and shows how universe polymorphism (`#[universes(polymorphic)]`) resolves reusable container/category libraries.
10. **Live Terminal Debugging:** *Examiner injects a subtle error into the student's `Ltac2` reifier or alters a single branch in the reflective `denote` function on an air-gapped Foundry workstation and runs `dune build`. Diagnose the type or conversion failure live and restore a green build.*
    - *Expected Mastery:* Navigates `dune build` diagnostics, Ltac2 backtraces, and `Print Assumptions` fluently without AI assistance, proving authentic authorship.

---

## AI Policy

`CHU-6D6` enforces CyberHeaven University's **Tier 0/1 (Bimodal)** doctrine:

- **Tier 0 (Air-Gapped — Zero AI Assistance):** Mandatory for the `30%` Type-Theory & Reflection Exam, the `20%` Live Terminal Oral Defence, and Weeks 1–4 foundational `Corelib`/`Stdlib`, Dune `rocq.theory`, and typed **Ltac2** exercises. Executed inside **RF-shielded Tier 0 halls** on air-gapped Foundry workstations to ensure students internalize dependent type checking, reification, and kernel soundness without stochastic crutches.
- **Tier 1 (Audited Orchestration — Weeks 5–16 Signature Crucible):** Permitted during Weeks 5–16 for exploring reflective-tactic ergonomics, drafting boilerplate test suites, or refactoring Rocq-Elpi rules, strictly governed by signed **Git Provenance & Prompt Audit Logs**, hermetic Foundry Dune CI replay (`0` unproved holes, clean `Print Assumptions`), and unaided defense during the Tier 0 Oral Defence.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). Any pilot formative self-study viva tool complies with **Art. 50** upfront disclosure (active August 2, 2026), human-only summative adjudication, and **Annex III** conformity prior to **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`).

---

## Safety & Dual-Use Scope

`CHU-6D6` is purely defensive, building verified metaprogramming infrastructure and minimal-TCB Proof-Carrying Code checkers:

- **Isolated Synthetic Foundry Workspaces Only:** All reflective solvers, mis-extracted PCC fault demonstrations, and axiom-auditing exercises execute strictly inside air-gapped **Foundry** containers against pedagogical security-policy engines. Zero external software ecosystems or live services are targeted.
- **Zero Offensive Tooling:** No exploit code, compiler backdoors targeting production repositories, or dual-use offensive payloads are developed. `Break` artifacts exist solely to expose TCB/extraction soundness gaps and verify that Foundry CI blocks them deterministically.
- **Ethical Covenant & Disclosure:** Any genuine kernel, extraction, or soundness bug discovered in open-source proof assistants (`Rocq`, `MetaRocq`, `Rocq-Elpi`) follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** practices, the **CHU Adversarial Covenant**, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026 via **Commission Delegated Regulation (EU) 2026/2288**).

---

## Readings & Resources

### Official Documentation, Textbooks & Seminal Papers
1. **The Rocq Prover Team**, *The Rocq Prover Reference Manual & Release Notes (Rocq 9.0.0 – 9.3.0: Corelib/Stdlib Split, Ltac2 & Dune `rocq.theory`)* — [https://rocq-prover.org/](https://rocq-prover.org/) and [https://rocq-prover.org/docs](https://rocq-prover.org/docs).
2. **Adam Chlipala**, *Certified Programming with Dependent Types: A Pragmatic Introduction to the Coq Proof Assistant* (CPDT), MIT Press (2013; ISBN `978-0-262-02665-9`) — Openly available at [http://adam.chlipala.net/cpdt/](http://adam.chlipala.net/cpdt/) (foundational reference on proof by reflection and proof automation, adapted to modern Rocq `9.3.0` / Ltac2).
3. **Benjamin C. Pierce et al.**, *Software Foundations* (Vol. 1–6, Open Interactive Textbook Series) — [https://softwarefoundations.cis.upenn.edu/](https://softwarefoundations.cis.upenn.edu/).
4. **Pierre-Marie Pédrot**, *Ltac2: Tactical Warfare*, CoqPL Workshop (2019) & Official Rocq `9.3.0` Ltac2 Documentation — [https://rocq-prover.org/doc/V9.3.0/refman/proof-engine/ltac2.html](https://rocq-prover.org/doc/V9.3.0/refman/proof-engine/ltac2.html).
5. **Matthieu Sozeau, Abhishek Anand, Simon Boulier, Cyril Cohen, Yannick Forster, Fabian Kunze, Gregory Malecha, Nicolas Tabareau, and Théo Winterhalter**, *The MetaCoq Project*, Journal of Automated Reasoning (JAR), Vol. 64, No. 5 (2020), pp. 947–999, DOI [10.1007/s10817-019-09540-0](https://doi.org/10.1007/s10817-019-09540-0) — [https://metacoq.github.io/](https://metacoq.github.io/).
6. **Matthieu Sozeau, Yannick Forster, Meven Lennon-Bertrand, Jakob Botsch Nielsen, Nicolas Tabareau, and Théo Winterhalter**, *Correct and Complete Type Checking and Certified Erasure for Coq, in Coq* *Journal of the ACM*, Vol. 72, No. 1, Article 8 (January 2025), DOI [10.1145/3706056](https://doi.org/10.1145/3706056) (the journal evolution of *Coq Coq Correct!*, POPL 2020) — [https://metacoq.github.io/](https://metacoq.github.io/).
7. **Enrico Tassi**, *Elpi: an extension language for Coq (Metaprogramming Coq in the Elpi λProlog dialect)*, The Fourth International Workshop on Coq for Programming Languages (CoqPL 2018), Los Angeles (Jan 2018); and **Cvetan Dunchev, Ferruccio Guidi, Claudio Sacerdoti Coen, and Enrico Tassi**, *ELPI: Fast, Embeddable, λProlog Interpreter*, LPAR-20, LNCS 9450 (Springer, 2015), pp. 460–468; official repository (`Rocq-Elpi`, formerly `Coq-Elpi`) — [https://github.com/LPCIC/coq-elpi](https://github.com/LPCIC/coq-elpi).
8. **George C. Necula**, *Proof-Carrying Code*, Proceedings of the 24th ACM SIGPLAN-SIGACT Symposium on Principles of Programming Languages (POPL 1997), pp. 106–119, DOI [10.1145/263699.263712](https://doi.org/10.1145/263699.263712).
9. **Dune Build System Team**, *Dune Documentation: Rocq / Coq Theories (`rocq.theory` Stanza)* — [https://dune.readthedocs.io/](https://dune.readthedocs.io/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6D6` (`volatile_pct: 15`, strictly `<= 18%`) tracks live Rocq 9.x releases, Dune build stanzas, and MetaRocq / Rocq-Elpi API updates refreshed annually via Git-versioned Curriculum-CI without altering the NVAO-locked ILOs:

- **Rocq `9.3.0` Platform Baseline (`2026-12-29`):** Tracks the post-March-12-2025 rename from Coq to **The Rocq Prover** through **Rocq `9.3.0`** (released 2026-09-19), including the **Corelib / Stdlib** split, the `rocq.theory` stanza (Dune `3.21.0+` required by Rocq 9.3) with `-package DEP` layout support, and Rocq `9.3.0` Ltac2 `@@` and `|>` notations (added in 9.3.0).
- **MetaRocq & Rocq-Elpi Convergence:** Refreshes Weeks 9–12 labs against upstream **MetaRocq** certified-erasure targets (OCaml, C/Malfunction, Wasm research backends) and **Rocq-Elpi** compatibility releases for Rocq `9.3.0`.
- **High-Assurance Extraction & Provenance Alignment:** Tracks **EUCC** (*High* assurance) evaluation guidance for verified-toolchain artifacts alongside **EU CRA** CE conformity (**December 11, 2027**) and **SLSA v1.2 Build L3 / Source L4 (Two-party review)** governance for Foundry proof builds.

---

## Diagrams

### Modern Rocq `9.3.0` Metaprogramming & Certified Extraction Stack

```mermaid
flowchart TB
    subgraph BUILD["Hermetic Foundry Build Layer (Dune rocq.theory + Nix)"]
        CORE["Corelib (rocq-core)<br/>Primitive Types + Native Ltac2"]
        STD["Stdlib (rocq-stdlib)<br/>Decoupled Standard Library"]
    end

    subgraph META["Four Metaprogramming Pillars"]
        LT2["Ltac2 (Typed Tactics)<br/>Reification, @@ / |> Pipelines,<br/>Safe Term Control"]
        REFL["Proof by Reflection<br/>AST + Denote + Soundness Proof<br/>+ Fast vm_compute Checking"]
        ELPI["Rocq-Elpi (HOAS / lambda-Prolog)<br/>Custom Commands & Generic<br/>Eq / Serialization Derivers"]
        MR["MetaRocq (PCUIC in Rocq)<br/>Quoting, Verified Type Checker<br/>& Certified Erasure"]
    end

    subgraph PCC["Minimal-TCB Output"]
        KERN["Rocq 9.3.0 Kernel Check<br/>(0 Holes + Print Assumptions Audit)"]
        EXEC["Extracted PCC Security Checker<br/>+ SLSA v1.2 Build L3 Attestation"]
    end

    CORE --> LT2
    CORE --> REFL
    STD --> REFL
    CORE --> ELPI
    CORE --> MR
    LT2 --> REFL
    REFL --> KERN
    ELPI --> KERN
    MR --> KERN
    MR --> EXEC
    KERN --> EXEC
```

### `CHU-6D6` Five-Phase Reflective Solver & PCC Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>Corelib/Dune rocq.theory Solver +<br/>Ltac2 Reifier + Elpi Deriver +<br/>MetaRocq PCC Checker"] --> P["2. PROVE<br/>check_cert_sound Theorem +<br/>vm_compute Speedup +<br/>Clean Print Assumptions"]
    P --> BR["3. BREAK<br/>Expose 3 Soundness Faults:<br/>Extract Constant Overflow ·<br/>Unsafe Reifier · Hidden Axiom"]
    BR --> D["4. DEFEND<br/>Uint63/MetaRocq Erasure ·<br/>Safe Ltac2 Checks ·<br/>Automated CI Axiom Gate"]
    D --> L["5. LITIGATE & VIVA<br/>TCB vs TTB EUCC/CRA Dossier +<br/>SLSA v1.2 Source L4 Review Policy +<br/>25-Min Tier 0 Live Viva"]
```
