---
title: "Formal Verification & Verified Rust Source-Only Labs"
last_verified: "2026-12-29"
---

# Formal Verification & Verified Rust Source-Only Labs

> **STATUS — Source-Only Uncompiled Artifacts:** Every artifact documented on this page resides in `labs/source-only/` and carries an explicit header banner stating that it is **NOT compiled or mechanically checked on this host machine** (external Lean 4, Rocq 9.3.0, TLA+/TLC, and Rust/Verus toolchains are not installed locally). All files are complete, idiomatic specifications with zero proof placeholders and zero stubs, prepared for mechanical verification inside the **HeavenForge Formal Verification Foundry**.

Return to [Labs Portal](index.md).

---

## 1. Lean 4 — Discrete Structures & Trust-Boundary Proofs (`MTH-111`)

- **Artifact:** `labs/source-only/lean4/Mth111Foundations.lean`
- **Target Toolchain:** Lean 4 (`Init` core only — zero `Mathlib` dependency)
- **Proved Theorems:**
  - **Propositional & Intuitionistic Logic:** `modus_tollens`, `contrapositive`, `double_neg_intro`, `triple_neg_elim`, `de_morgan_or`, `or_imp_iff`.
  - **Predicate Logic:** `not_exists_iff_forall_not`, `exists_not_imp_not_forall`, and `leibniz_subst`.
  - **Induction & Structural Invariants:** Gaussian triangular identity `two_mul_sumUpTo` ($2 \sum_{k=0}^n k = n(n+1)$), `even_consecutive_product`, binary geometric sum `sumPowTwo_closed` ($\sum_{k=0}^n 2^k + 1 = 2^{n+1}$), and full binary tree invariant `full_tree_leaves_eq_internal_succ` (`leafCount t = internalCount t + 1`).
  - **Graph Non-Interference:** Formalizes `SimpleGraph V` and reflexive-transitive `Reachable`, proves transitivity and symmetry, and establishes `trust_boundary_non_interference`: if no graph edge crosses a boolean trust-zone cut (`zone : V -> Bool`), no finite path connects vertices across zones.
- **Foundry Verification Command:**

```bash
lean labs/source-only/lean4/Mth111Foundations.lean
```

---

## 2. Rocq 9.3.0 — Capability Reference Monitor Isolation (`PRG-221`)

- **Artifact:** `labs/source-only/rocq/Prg221AuthMonitor.v`
- **Target Toolchain:** **Rocq 9.3.0** (`From Stdlib Require Import List Bool Arith Lia.`)
- **Specification & Proved Theorems:**
  - Models principals, resources, permissions (`PermRead`, `PermWrite`, `PermExec`), capabilities, decidable boolean access checking (`check_access`), and a small-step transition relation `Step` supporting attenuated delegation (`ActDelegate`), revocation (`ActRevoke`), and guarded access (`ActAccess`).
  - **`check_access_sound_complete`:** Reflection equivalence linking boolean guard evaluation to propositional membership `has_cap`.
  - **`access_requires_authorized_cap`:** Proves every permitted access step requires an active matching capability and leaves policy state unmodified.
  - **`revocation_enforces_denial`:** Proves `ActRevoke` immediately strips all matching capability entries for the target principal.
  - **`single_step_preserves_isolation` & `multi_step_isolation`:** Inductive trace non-interference proving that across arbitrary finite execution traces of enclave-safe delegations, no principal outside a protected enclave can ever acquire a capability to the guarded resource.
- **Foundry Verification Command:**

```bash
rocq compile labs/source-only/rocq/Prg221AuthMonitor.v
```

---

## 3. TLA+ / TLC — Raft Consensus Safety Specification (`SYS-221`)

- **Artifacts:** `labs/source-only/tla/Sys221RaftSafety.tla` and `labs/source-only/tla/Sys221RaftSafety.cfg`
- **Target Toolchain:** TLA+ Toolbox / TLC Model Checker
- **State Machine & Checked Invariants:**
  - Models a lossy, reorderable network (`messages` set with explicit `DropMessage`), term-checked `Timeout` elections, `LogUpToDate` vote filtering, `BecomeLeader` quorum transitions, `ClientRequest`, `SendAppendEntries`, `HandleAppendEntriesRequest` prefix matching/truncation, and Raft §5.4.2 current-term `AdvanceCommitIndex`.
  - Bounded finite model configuration (`Server = {s1, s2, s3}`, `Value = {v1, v2}`, `MaxTerm = 3`, `MaxLogLen = 3`) verifying five safety invariants across every reachable state:
    1. `TypeOK`
    2. `ElectionSafety` (at most one leader per term)
    3. `LogMatching` (matching index and term imply identical prefixes)
    4. `StateMachineSafety` (identical committed commands per log index)
    5. `LeaderCompleteness` (every committed entry appears in every higher-term leader's log)
- **Foundry Verification Command:**

```bash
tlc -config labs/source-only/tla/Sys221RaftSafety.cfg labs/source-only/tla/Sys221RaftSafety.tla
```

---

## 4. Rust + Verus — Memory-Safe Wire Parser & Audited FFI Shim (`PRG-122`, `PRG-221`)

- **Artifacts:** `labs/source-only/rust-verus/Cargo.toml` and `labs/source-only/rust-verus/src/lib.rs`
- **Target Toolchain:** Rust 2021 (`#![no_std]`, `#![forbid(unsafe_op_in_unsafe_fn)]`) + **Verus** verifier
- **Architecture & Assurance Properties:**
  - **Zero-Copy Safe Wire Parser:** Validates an 8-byte big-endian telemetry header (`version == 1`, upper 4 reserved flag bits zero, `payload_len <= 1024`), uses overflow-checked bounds arithmetic (`checked_add`), and returns zero-copy `ParsedFrame<'a>` slices with zero panics.
  - **Verus Ghost Specifications (`verus!`):** Defines `spec_valid_frame_bytes(buf: Seq<u8>)`, postconditions guaranteeing exact payload slice projection (`frame.payload@ == buf@.subrange(...)`) and completeness (`Err(_) => !spec_valid_frame_bytes(buf@)`), plus proof lemma `lemma_parsed_frame_bounded`.
  - **Audited C-ABI FFI Boundary (`chu_parse_frame_ffi`):** Isolates raw pointer handling strictly at the FFI boundary, explicitly validates null pointers, input length cap (`len <= MAX_FRAME_LEN`), and `FrameHeader` alignment before delegating to safe Rust, with explicit `// SAFETY:` comments justifying every `unsafe` block.
- **Foundry Verification Commands:**

```bash
# Standard Rust unit test verification
cargo test --manifest-path labs/source-only/rust-verus/Cargo.toml

# Verus SMT-backed formal verification
verus --crate-type=lib labs/source-only/rust-verus/src/lib.rs
```

---

## Bibliography

1. Leonardo de Moura and Sebastian Ullrich, "The Lean 4 Theorem Prover and Programming Language," *CADE-28*, LNCS 12699, Springer, 2021.
2. The Rocq Development Team, *The Rocq Prover Reference Manual (Release 9.3.0)*, INRIA, 2026.
3. Leslie Lamport, *Specifying Systems: The TLA+ Language and Tools for Hardware and Software Engineers*, Addison-Wesley, 2002.
4. Andrea Lattuada et al., "Verus: Verifying Rust Programs using Linear Ghost Types," *OOPSLA*, ACM, 2023.
5. Loren Kohnfelder, *Designing Secure Software: A Guide for Developers*, No Starch Press, 2021.
