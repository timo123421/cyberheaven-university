-- STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed)
-- Course: MTH-111 (Discrete Structures, Proof & Symbolic Logic)
-- Target Toolchain: Lean 4 (pure Init core, zero external Mathlib dependency)

namespace Chu.Mth111

/-! ## 1. Propositional Logic & Intuitionistic Foundations -/

theorem modus_tollens {P Q : Prop} (h : P → Q) (hnq : ¬Q) : ¬P :=
  fun hp => hnq (h hp)

theorem contrapositive {P Q : Prop} (h : P → Q) : ¬Q → ¬P :=
  fun hnq hp => hnq (h hp)

theorem double_neg_intro {P : Prop} (hp : P) : ¬¬P :=
  fun hnp => hnp hp

theorem triple_neg_elim {P : Prop} (h : ¬¬¬P) : ¬P :=
  fun hp => h (double_neg_intro hp)

theorem de_morgan_or {P Q : Prop} : ¬(P ∨ Q) ↔ (¬P ∧ ¬Q) :=
  Iff.intro
    (fun h => And.intro (fun hp => h (Or.inl hp)) (fun hq => h (Or.inr hq)))
    (fun ⟨hnp, hnq⟩ hpq => Or.elim hpq hnp hnq)

theorem or_imp_iff {P Q R : Prop} : ((P ∨ Q) → R) ↔ ((P → R) ∧ (Q → R)) :=
  Iff.intro
    (fun h => And.intro (fun hp => h (Or.inl hp)) (fun hq => h (Or.inr hq)))
    (fun ⟨hpr, hqr⟩ hpq => Or.elim hpq hpr hqr)

/-! ## 2. Predicate Logic & Quantifier Duality -/

theorem not_exists_iff_forall_not {α : Type} {P : α → Prop} :
    (¬∃ x, P x) ↔ (∀ x, ¬P x) :=
  Iff.intro
    (fun hne x hpx => hne ⟨x, hpx⟩)
    (fun hfa ⟨x, hpx⟩ => hfa x hpx)

theorem exists_not_imp_not_forall {α : Type} {P : α → Prop} :
    (∃ x, ¬P x) → ¬(∀ x, P x) :=
  fun ⟨x, hnpx⟩ hfa => hnpx (hfa x)

theorem leibniz_subst {α : Type} {P : α → Prop} {x y : α} (heq : x = y) (hx : P x) : P y :=
  heq ▸ hx

/-! ## 3. Mathematical Induction & Structural Tree Invariants -/

def sumUpTo : Nat → Nat
  | 0 => 0
  | n + 1 => sumUpTo n + (n + 1)

theorem two_mul_sumUpTo (n : Nat) : 2 * sumUpTo n = n * (n + 1) := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    calc
      2 * sumUpTo (k + 1)
          = 2 * (sumUpTo k + (k + 1)) := rfl
      _   = 2 * sumUpTo k + 2 * (k + 1) := Nat.mul_add 2 (sumUpTo k) (k + 1)
      _   = k * (k + 1) + 2 * (k + 1) := by rw [ih]
      _   = (k + 2) * (k + 1) := (Nat.add_mul k 2 (k + 1)).symm
      _   = (k + 1) * (k + 2) := Nat.mul_comm (k + 2) (k + 1)

theorem even_consecutive_product (n : Nat) : ∃ m : Nat, n * (n + 1) = 2 * m :=
  ⟨sumUpTo n, (two_mul_sumUpTo n).symm⟩

def sumPowTwo : Nat → Nat
  | 0 => 1
  | n + 1 => sumPowTwo n + 2 ^ (n + 1)

theorem sumPowTwo_closed (n : Nat) : sumPowTwo n + 1 = 2 ^ (n + 1) := by
  induction n with
  | zero =>
    rfl
  | succ k ih =>
    have hpow : 2 ^ (k + 2) = 2 ^ (k + 1) + 2 ^ (k + 1) := by
      rw [Nat.pow_succ, Nat.mul_two]
    calc
      sumPowTwo (k + 1) + 1
          = (sumPowTwo k + 2 ^ (k + 1)) + 1 := rfl
      _   = (sumPowTwo k + 1) + 2 ^ (k + 1) := by
            rw [Nat.add_assoc, Nat.add_comm (2 ^ (k + 1)) 1, ← Nat.add_assoc]
      _   = 2 ^ (k + 1) + 2 ^ (k + 1) := by rw [ih]
      _   = 2 ^ (k + 2) := hpow.symm

inductive FullBinTree (α : Type) where
  | leaf : α → FullBinTree α
  | node : FullBinTree α → FullBinTree α → FullBinTree α

def leafCount {α : Type} : FullBinTree α → Nat
  | FullBinTree.leaf _ => 1
  | FullBinTree.node l r => leafCount l + leafCount r

def internalCount {α : Type} : FullBinTree α → Nat
  | FullBinTree.leaf _ => 0
  | FullBinTree.node l r => internalCount l + internalCount r + 1

theorem full_tree_leaves_eq_internal_succ {α : Type} (t : FullBinTree α) :
    leafCount t = internalCount t + 1 := by
  induction t with
  | leaf _ =>
    rfl
  | node l r ihl ihr =>
    calc
      leafCount (FullBinTree.node l r)
          = leafCount l + leafCount r := rfl
      _   = (internalCount l + 1) + (internalCount r + 1) := by rw [ihl, ihr]
      _   = (internalCount l + internalCount r + 1) + 1 := by
            rw [Nat.add_assoc (internalCount l) 1 (internalCount r + 1)]
            rw [Nat.add_comm 1 (internalCount r + 1)]
            rw [← Nat.add_assoc, ← Nat.add_assoc]

/-! ## 4. Graph Reachability & Trust-Boundary Non-Interference -/

structure SimpleGraph (V : Type) where
  adj : V → V → Prop
  symm : ∀ {u v : V}, adj u v → adj v u
  loopless : ∀ (v : V), ¬adj v v

inductive Reachable {V : Type} (G : SimpleGraph V) : V → V → Prop where
  | refl (u : V) : Reachable G u u
  | step {u v w : V} : G.adj u v → Reachable G v w → Reachable G u w

theorem reachable_trans {V : Type} {G : SimpleGraph V} {u v w : V}
    (h1 : Reachable G u v) (h2 : Reachable G v w) : Reachable G u w := by
  induction h1 with
  | refl _ => exact h2
  | step hadj _ ih => exact Reachable.step hadj (ih h2)

theorem reachable_symm {V : Type} {G : SimpleGraph V} {u v : V}
    (h : Reachable G u v) : Reachable G v u := by
  induction h with
  | refl x => exact Reachable.refl x
  | step hadj _ ih =>
    exact reachable_trans ih (Reachable.step (G.symm hadj) (Reachable.refl _))

/-- If no edge crosses a trust-zone boundary `zone : V → Bool`, then no finite path
    in the network graph can connect two nodes in different trust zones. -/
theorem trust_boundary_non_interference {V : Type} (G : SimpleGraph V)
    (zone : V → Bool)
    (hcut : ∀ {x y : V}, G.adj x y → zone x = zone y)
    {u v : V} (hreach : Reachable G u v) : zone u = zone v := by
  induction hreach with
  | refl _ => rfl
  | step hadj _ ih => exact Eq.trans (hcut hadj) ih

end Chu.Mth111
