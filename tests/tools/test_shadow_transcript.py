"""
Comprehensive Verification Suite for CHU Dual Shadow Transcript Reference Tool.

Covers:
  1. Valid Ed25519 signing & verification of Open Badges 3.0 / W3C VCDM 2.0 VC
  2. Rejection of any payload tampering (achievement name, provenance hash, statusListIndex)
  3. Rejection when verified against a wrong Ed25519 public key
  4. W3C BitstringStatusListEntry revocation: revoked index rejected, unrevoked neighbors
     (index - 1, index + 1) accepted, tampered status list rejected
  5. Strict zero-PII enforcement on public badge assertions
  6. Companion ELM / EDC metadata envelope schema, EQF 6/7 & ECTS/2:1 US CH arithmetic,
     Reg. (EU) 2026/1731 non-QEAA notice, cross-digest binding, and tamper rejection
  7. CLR 2.0 transcript bundling & verification
  8. End-to-end CLI subprocess smoke test (keygen -> init-status-list -> issue -> verify -> revoke -> verify)
"""
from __future__ import annotations

import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
TOOL_DIR = REPO_ROOT / "tools" / "shadow-transcript"
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))

from shadow_transcript import (
    BitstringRevocationList,
    IssuerKeyPair,
    OB3_CONTEXT,
    VCDM2_CONTEXT,
    bundle_clr_transcript,
    issue_elm_companion_envelope,
    issue_open_badge_vc,
    sha256_canonical_hex,
    verify_clr_transcript,
    verify_elm_companion_envelope,
    verify_open_badge_vc,
)


@pytest.fixture()
def issuer_and_list() -> tuple[IssuerKeyPair, BitstringRevocationList]:
    kp = IssuerKeyPair.generate(issuer_did="did:web:cyberheaven.edu")
    rev = BitstringRevocationList(list_id="https://credentials.cyberheaven.edu/status/revocation-list-1")
    return kp, rev


def _sample_provenance_hash(tag: str = "mth-121") -> str:
    return "sha256:" + sha256_canonical_hex({"lab": tag, "slsa": "v1.2-build-L3-source-L4"})


def _issue_sample(kp: IssuerKeyPair, rev: BitstringRevocationList, status_index: int = 100) -> dict:
    return issue_open_badge_vc(
        kp,
        learner_did="did:key:z6MkiCHULearnerTest0001",
        course_code="MTH-121",
        achievement_name="Number Theory, Abstract Algebra & Applied Crypto Math",
        achievement_description="Tier 0 Algebraic Broken-Glass Lab and formal proof defense.",
        criteria_narrative="Air-gapped constant-time crypto lab + chalkboard proof viva >= 70%.",
        provenance_hash=_sample_provenance_hash(),
        ai_tier="Tier 0",
        ecsf_profiles=["Cybersecurity Architect", "Cybersecurity Researcher"],
        status_list=rev,
        status_index=status_index,
    )


def test_valid_sign_and_verify(issuer_and_list):
    kp, rev = issuer_and_list
    status_cred = rev.to_signed_credential(kp)
    vc = _issue_sample(kp, rev, status_index=77)

    assert VCDM2_CONTEXT in vc["@context"]
    assert OB3_CONTEXT in vc["@context"]
    assert vc["credentialStatus"]["type"] == "BitstringStatusListEntry"
    assert vc["credentialStatus"]["statusListIndex"] == "77"

    res = verify_open_badge_vc(
        vc,
        kp.public_key,
        status_list_cred=status_cred,
        expected_issuer_did="did:web:cyberheaven.edu",
    )
    assert res.valid is True
    assert res.errors == []
    assert res.checks["ed25519_signature"] is True
    assert res.checks["bitstring_status_active"] is True
    assert res.checks["zero_pii"] is True


@pytest.mark.parametrize(
    "mutator",
    [
        lambda d: d["credentialSubject"]["achievement"].update({"name": "MTH-121: Forged Title"}),
        lambda d: d["credentialSubject"]["evidence"][0].update({"provenanceHash": "sha256:" + "0" * 64}),
        lambda d: d["credentialStatus"].update({"statusListIndex": "78"}),
        lambda d: d.update({"validFrom": "2020-01-01T00:00:00Z"}),
    ],
)
def test_payload_tampering_rejected(issuer_and_list, mutator):
    kp, rev = issuer_and_list
    status_cred = rev.to_signed_credential(kp)
    vc = _issue_sample(kp, rev, status_index=77)

    tampered = copy.deepcopy(vc)
    mutator(tampered)

    res = verify_open_badge_vc(tampered, kp.public_key, status_list_cred=status_cred)
    assert res.valid is False
    assert res.checks["ed25519_signature"] is False
    assert any("signature" in e.lower() for e in res.errors)


def test_wrong_public_key_rejected(issuer_and_list):
    kp, rev = issuer_and_list
    other_kp = IssuerKeyPair.generate(issuer_did="did:web:attacker.invalid")
    status_cred = rev.to_signed_credential(kp)
    vc = _issue_sample(kp, rev, status_index=12)

    res = verify_open_badge_vc(vc, other_kp.public_key, status_list_cred=status_cred)
    assert res.valid is False
    assert res.checks["ed25519_signature"] is False
    assert res.checks["bitstring_status_active"] is False


def test_bitstring_revocation_rejects_revoked_and_accepts_neighbors(issuer_and_list):
    kp, rev = issuer_and_list
    # Choose index 1007 (crosses byte boundary cleanly: 1007 // 8 = 125, bit 7; 1008 // 8 = 126, bit 0)
    vc_prev = _issue_sample(kp, rev, status_index=1006)
    vc_target = _issue_sample(kp, rev, status_index=1007)
    vc_next = _issue_sample(kp, rev, status_index=1008)

    # Before revocation, all three are valid
    sl_before = rev.to_signed_credential(kp)
    assert verify_open_badge_vc(vc_prev, kp.public_key, status_list_cred=sl_before).valid is True
    assert verify_open_badge_vc(vc_target, kp.public_key, status_list_cred=sl_before).valid is True
    assert verify_open_badge_vc(vc_next, kp.public_key, status_list_cred=sl_before).valid is True

    # Revoke strictly index 1007
    rev.revoke(1007)
    sl_after = rev.to_signed_credential(kp)

    res_target = verify_open_badge_vc(vc_target, kp.public_key, status_list_cred=sl_after)
    assert res_target.valid is False
    assert res_target.checks["ed25519_signature"] is True
    assert res_target.checks["bitstring_status_active"] is False
    assert any("REVOKED" in e and "1007" in e for e in res_target.errors)

    # Unrevoked immediate neighbors MUST remain valid (exact single-bit precision)
    res_prev = verify_open_badge_vc(vc_prev, kp.public_key, status_list_cred=sl_after)
    res_next = verify_open_badge_vc(vc_next, kp.public_key, status_list_cred=sl_after)
    assert res_prev.valid is True
    assert res_next.valid is True

    # Verify W3C 131,072-bit herd-anonymity default & compact gzip compression
    assert rev.size_bits == 131_072
    assert len(sl_after["credentialSubject"]["encodedList"]) < 500


def test_tampered_status_list_rejected(issuer_and_list):
    kp, rev = issuer_and_list
    vc = _issue_sample(kp, rev, status_index=5)
    rev.revoke(5)
    sl_revoked = rev.to_signed_credential(kp)

    # Attacker replaces encodedList with a clean unrevoked bitstring without valid issuer signature
    clean_rev = BitstringRevocationList(list_id=rev.list_id)
    forged_sl = copy.deepcopy(sl_revoked)
    forged_sl["credentialSubject"]["encodedList"] = clean_rev.encode_multibase()

    res = verify_open_badge_vc(vc, kp.public_key, status_list_cred=forged_sl)
    assert res.valid is False
    assert res.checks["bitstring_status_active"] is False


def test_zero_pii_guard(issuer_and_list):
    kp, rev = issuer_and_list
    vc = _issue_sample(kp, rev, status_index=9)
    # Re-sign a credential that erroneously embeds PII so signature passes, isolating PII check
    from shadow_transcript.crypto import sign_document

    dirty = copy.deepcopy(vc)
    dirty["credentialSubject"]["email"] = "student@example.org"
    dirty_signed = sign_document(dirty, kp)

    res = verify_open_badge_vc(dirty_signed, kp.public_key)
    assert res.valid is False
    assert res.checks["zero_pii"] is False
    assert any("PII" in e for e in res.errors)


def test_elm_companion_schema_and_binding(issuer_and_list):
    kp, rev = issuer_and_list
    vc = _issue_sample(kp, rev, status_index=25)

    elm_bsc = issue_elm_companion_envelope(
        kp,
        linked_open_badge_vc=vc,
        learner_did="did:key:z6MkiCHULearnerTest0001",
        course_code="MTH-121",
        title="Number Theory, Abstract Algebra & Applied Crypto Math",
        eqf_level=6,
        ects_credits=5.0,
        assessment_mode="Tier 0 Air-Gapped Proof Exam + Broken-Glass Lab + Viva",
    )

    la = elm_bsc["credentialSubject"]["learningAchievement"]
    assert la["eqfLevel"] == 6
    assert la["nqfLevel"] == "NLQF 6"
    assert la["ectsCredits"] == 5.0
    assert la["usCreditHours"] == 2.5
    assert la["studyLoadHours"] == 140
    assert elm_bsc["regulatoryAlignment"]["isQualifiedEAA"] is False
    assert "2026/1731" in elm_bsc["regulatoryAlignment"]["eudiWalletRegulation"]
    assert "QEAA" in elm_bsc["regulatoryAlignment"]["legalStatusNotice"]

    res_elm = verify_elm_companion_envelope(elm_bsc, kp.public_key, linked_open_badge_vc=vc)
    assert res_elm.valid is True
    assert res_elm.checks["ob3_cross_digest_match"] is True
    assert res_elm.checks["eu_2026_1731_non_qeaa_notice"] is True

    # M.Sc. EQF 7 check
    elm_msc = issue_elm_companion_envelope(
        kp,
        linked_open_badge_vc=vc,
        learner_did="did:key:z6MkiCHULearnerTest0001",
        course_code="CHU-702",
        title="M.Sc. Thesis / Landmark Artifact & Defense",
        eqf_level=7,
        ects_credits=30.0,
        assessment_mode="Public Adversarial Defense + Tier 0 Interrogation",
    )
    assert verify_elm_companion_envelope(elm_msc, kp.public_key, linked_open_badge_vc=vc).valid is True
    assert elm_msc["credentialSubject"]["learningAchievement"]["usCreditHours"] == 15.0

    # Invalid EQF level must raise
    with pytest.raises(ValueError):
        issue_elm_companion_envelope(
            kp,
            linked_open_badge_vc=vc,
            learner_did="did:key:z6MkiCHULearnerTest0001",
            course_code="MTH-121",
            title="Invalid EQF",
            eqf_level=4,
            ects_credits=5.0,
            assessment_mode="Viva",
        )

    # Mismatched OB3 VC breaks cross-digest check
    other_vc = _issue_sample(kp, rev, status_index=26)
    res_mismatch = verify_elm_companion_envelope(elm_bsc, kp.public_key, linked_open_badge_vc=other_vc)
    assert res_mismatch.valid is False
    assert res_mismatch.checks["ob3_cross_digest_match"] is False


def test_clr2_transcript_bundle_and_revocation_cascade(issuer_and_list):
    kp, rev = issuer_and_list
    vc1 = _issue_sample(kp, rev, status_index=301)
    vc2 = _issue_sample(kp, rev, status_index=302)
    clr = bundle_clr_transcript(kp, learner_did="did:key:z6MkiCHULearnerTest0001", badge_credentials=[vc1, vc2])

    sl_active = rev.to_signed_credential(kp)
    assert verify_clr_transcript(clr, kp.public_key, status_list_cred=sl_active).valid is True

    # Revoking one embedded badge invalidates CLR verification against updated status list
    rev.revoke(302)
    sl_revoked = rev.to_signed_credential(kp)
    res_clr = verify_clr_transcript(clr, kp.public_key, status_list_cred=sl_revoked)
    assert res_clr.valid is False
    assert res_clr.checks["badge_0_valid"] is True
    assert res_clr.checks["badge_1_valid"] is False


def test_cli_end_to_end_lifecycle(tmp_path: Path):
    cli_py = str(TOOL_DIR / "cli.py")
    keys_dir = tmp_path / "keys"
    sl_file = tmp_path / "status_list.json"
    vc_file = tmp_path / "badge.json"
    elm_file = tmp_path / "elm.json"

    def run_cli(*cli_args: str) -> subprocess.CompletedProcess:
        return subprocess.run(
            [sys.executable, cli_py, *cli_args],
            capture_output=True,
            text=True,
            check=False,
        )

    # 1. keygen
    p1 = run_cli("keygen", "--out-dir", str(keys_dir))
    assert p1.returncode == 0, p1.stderr

    priv = str(keys_dir / "issuer_ed25519_private.pem")
    pub = str(keys_dir / "issuer_ed25519_public.pem")

    # 2. init-status-list
    p2 = run_cli("init-status-list", "--private-key", priv, "--out", str(sl_file))
    assert p2.returncode == 0, p2.stderr

    # 3. issue
    p3 = run_cli(
        "issue",
        "--private-key", priv,
        "--status-list", str(sl_file),
        "--status-index", "55",
        "--learner-did", "did:key:z6MkiCLITestLearner",
        "--course-code", "SEC-321",
        "--title", "Software Supply Chain Security, Provenance & SLSA v1.2",
        "--description", "Verified SLSA v1.2 Build L3 & Source L4 Foundry pipeline.",
        "--criteria", "Hermetic Nix build, Cosign provenance, two-party review, viva >= 70%.",
        "--provenance-hash", _sample_provenance_hash("sec-321"),
        "--ai-tier", "Tier 1",
        "--ecsf", "Cybersecurity Architect,Cybersecurity Auditor",
        "--eqf-level", "6",
        "--ects", "5",
        "--out-vc", str(vc_file),
        "--out-elm", str(elm_file),
    )
    assert p3.returncode == 0, p3.stderr

    # 4. verify (should exit 0)
    p4 = run_cli("verify", "--public-key", pub, "--vc", str(vc_file), "--status-list", str(sl_file), "--elm", str(elm_file))
    assert p4.returncode == 0, p4.stdout + p4.stderr
    assert json.loads(p4.stdout)["overall_valid"] is True

    # 5. revoke index 55
    p5 = run_cli("revoke", "--private-key", priv, "--status-list", str(sl_file), "--index", "55")
    assert p5.returncode == 0, p5.stderr

    # 6. verify after revocation (MUST exit 1)
    p6 = run_cli("verify", "--public-key", pub, "--vc", str(vc_file), "--status-list", str(sl_file), "--elm", str(elm_file))
    assert p6.returncode == 1
    out6 = json.loads(p6.stdout)
    assert out6["overall_valid"] is False
    assert out6["ob3_checks"]["bitstring_status_active"] is False

    # 7. demo command
    p7 = run_cli("demo")
    assert p7.returncode == 0, p7.stderr
    demo_out = json.loads(p7.stdout)
    assert demo_out["step_1_issue_and_verify_ob3"]["valid"] is True
    assert demo_out["step_2_verify_elm_companion"]["valid"] is True
    assert demo_out["step_4_tampered_payload_rejected"]["valid"] is False
    assert demo_out["step_5_revoked_index_42_rejected"]["valid"] is False
