(* STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed) *)
(* Course: PRG-221 (Formal Verification: Theorem Provers & Verified Rust) *)
(* Target Toolchain: Rocq 9.3.0 *)

From Stdlib Require Import List Bool Arith Lia.
Import ListNotations.

Module ChuPrg221AuthMonitor.

  Definition Principal := nat.
  Definition Resource := nat.

  Inductive Perm : Type :=
  | PermRead
  | PermWrite
  | PermExec.

  Definition eqb_perm (a b : Perm) : bool :=
    match a, b with
    | PermRead, PermRead => true
    | PermWrite, PermWrite => true
    | PermExec, PermExec => true
    | _, _ => false
    end.

  Lemma eqb_perm_true_iff : forall a b, eqb_perm a b = true <-> a = b.
  Proof.
    intros a b; destruct a, b; simpl; split; intro H; try reflexivity; discriminate.
  Qed.

  Record Capability : Type := mkCap {
    cap_owner : Principal;
    cap_res   : Resource;
    cap_perm  : Perm
  }.

  Definition eqb_cap (c1 c2 : Capability) : bool :=
    Nat.eqb (cap_owner c1) (cap_owner c2) &&
    Nat.eqb (cap_res c1) (cap_res c2) &&
    eqb_perm (cap_perm c1) (cap_perm c2).

  Lemma eqb_cap_true_iff : forall c1 c2, eqb_cap c1 c2 = true <-> c1 = c2.
  Proof.
    intros [o1 r1 p1] [o2 r2 p2].
    unfold eqb_cap; simpl.
    rewrite !andb_true_iff, !Nat.eqb_eq, eqb_perm_true_iff.
    split.
    - intros [[Ho Hr] Hp]; subst; reflexivity.
    - intro H; injection H as Ho Hr Hp; subst; split; [ split | ]; reflexivity.
  Qed.

  Definition PolicyState := list Capability.

  Definition has_cap (st : PolicyState) (p : Principal) (r : Resource) (pm : Perm) : Prop :=
    In (mkCap p r pm) st.

  Definition check_access (st : PolicyState) (p : Principal) (r : Resource) (pm : Perm) : bool :=
    existsb (eqb_cap (mkCap p r pm)) st.

  Lemma check_access_sound_complete :
    forall st p r pm, check_access st p r pm = true <-> has_cap st p r pm.
  Proof.
    intros st p r pm.
    unfold check_access, has_cap.
    rewrite existsb_exists.
    split.
    - intros [c [Hin Heq]].
      apply eqb_cap_true_iff in Heq.
      subst; exact Hin.
    - intro Hin.
      exists (mkCap p r pm); split.
      + exact Hin.
      + apply eqb_cap_true_iff; reflexivity.
  Qed.

  Inductive Action : Type :=
  | ActDelegate (from_p to_p : Principal) (r : Resource) (pm : Perm)
  | ActRevoke   (target_p : Principal) (r : Resource) (pm : Perm)
  | ActAccess   (actor : Principal) (r : Resource) (pm : Perm).

  Definition remove_cap (target : Capability) (st : PolicyState) : PolicyState :=
    filter (fun c => negb (eqb_cap target c)) st.

  (** Small-step transition relation of the capability reference monitor.
      Attenuation rule: `ActDelegate` succeeds only if `from_p` already holds `(r, pm)`. *)
  Inductive Step : PolicyState -> Action -> PolicyState -> Prop :=
  | StepDelegate : forall st from_p to_p r pm,
      has_cap st from_p r pm ->
      Step st (ActDelegate from_p to_p r pm) (mkCap to_p r pm :: st)
  | StepRevoke : forall st target_p r pm,
      Step st (ActRevoke target_p r pm) (remove_cap (mkCap target_p r pm) st)
  | StepAccess : forall st actor r pm,
      has_cap st actor r pm ->
      Step st (ActAccess actor r pm) st.

  Inductive Steps : PolicyState -> list Action -> PolicyState -> Prop :=
  | StepsNil : forall st, Steps st [] st
  | StepsCons : forall st1 act st2 rest st3,
      Step st1 act st2 ->
      Steps st2 rest st3 ->
      Steps st1 (act :: rest) st3.

  (** Theorem 1 (Reference Monitor Soundness):
      An access transition occurs only when the boolean guard authorizes the principal. *)
  Theorem access_requires_authorized_cap :
    forall st1 actor r pm st2,
      Step st1 (ActAccess actor r pm) st2 ->
      check_access st1 actor r pm = true /\ st1 = st2.
  Proof.
    intros st1 actor r pm st2 Hstep.
    inversion Hstep; subst.
    split.
    - apply check_access_sound_complete; assumption.
    - reflexivity.
  Qed.

  (** Theorem 2 (Immediate Revocation Safety):
      Immediately after `ActRevoke`, the target principal loses the revoked capability. *)
  Theorem revocation_enforces_denial :
    forall st p r pm,
      ~ has_cap (remove_cap (mkCap p r pm) st) p r pm.
  Proof.
    intros st p r pm Hin.
    unfold has_cap, remove_cap in Hin.
    apply filter_In in Hin.
    destruct Hin as [_ Hneg].
    rewrite negb_true_iff in Hneg.
    assert (Heq : eqb_cap (mkCap p r pm) (mkCap p r pm) = true).
    { apply eqb_cap_true_iff; reflexivity. }
    rewrite Heq in Hneg; discriminate.
  Qed.

  (** Helper lemma: removing capabilities cannot introduce new capabilities. *)
  Lemma remove_cap_monotone :
    forall target st c, In c (remove_cap target st) -> In c st.
  Proof.
    intros target st c Hin.
    unfold remove_cap in Hin.
    apply filter_In in Hin.
    destruct Hin as [Horig _]; exact Horig.
  Qed.

  (** Isolation Predicate: No principal holds any capability on protected resource `res`
      outside the trusted enclave set `enclave`. *)
  Definition EnclaveIsolated (enclave : Principal -> Prop) (res : Resource) (st : PolicyState) : Prop :=
    forall p pm, has_cap st p res pm -> enclave p.

  (** Policy-Compliant Action: Enclave principals never delegate capabilities for `res`
      to principals outside `enclave`. *)
  Definition EnclaveSafeAction (enclave : Principal -> Prop) (res : Resource) (act : Action) : Prop :=
    match act with
    | ActDelegate _ to_p r _ => r = res -> enclave to_p
    | _ => True
    end.

  (** Theorem 3 (Single-Step Attenuation & Enclave Isolation):
      Under attenuation and enclave-safe delegation, no outside principal can forge access. *)
  Theorem single_step_preserves_isolation :
    forall enclave res st1 act st2,
      EnclaveIsolated enclave res st1 ->
      EnclaveSafeAction enclave res act ->
      Step st1 act st2 ->
      EnclaveIsolated enclave res st2.
  Proof.
    intros enclave res st1 act st2 Hiso Hsafe Hstep.
    inversion Hstep; subst.
    - (* ActDelegate *)
      unfold EnclaveIsolated, has_cap in *.
      intros p pm0 Hin.
      simpl in Hin.
      destruct Hin as [Heq | Hold].
      + inversion Heq; subst.
        simpl in Hsafe.
        apply Hsafe; reflexivity.
      + eapply Hiso; exact Hold.
    - (* ActRevoke *)
      unfold EnclaveIsolated, has_cap in *.
      intros p pm0 Hin.
      apply remove_cap_monotone in Hin.
      eapply Hiso; exact Hin.
    - (* ActAccess *)
      exact Hiso.
  Qed.

  (** Theorem 4 (Multi-Step Inductive Trace Non-Interference):
      Across any finite sequence of enclave-safe monitor actions, capability isolation holds. *)
  Theorem multi_step_isolation :
    forall enclave res trace st1 st2,
      EnclaveIsolated enclave res st1 ->
      Forall (EnclaveSafeAction enclave res) trace ->
      Steps st1 trace st2 ->
      EnclaveIsolated enclave res st2.
  Proof.
    intros enclave res trace st1 st2 Hiso Hall Hsteps.
    revert Hiso Hall.
    induction Hsteps as [st | st1' act st2' rest st3 Hstep Hsub Hrec];
      intros Hiso Hall.
    - exact Hiso.
    - inversion Hall as [ | act' rest' Hact Hrest ]; subst.
      eapply Hrec; [ | exact Hrest ].
      eapply single_step_preserves_isolation; [ exact Hiso | exact Hact | exact Hstep ].
  Qed.

End ChuPrg221AuthMonitor.
