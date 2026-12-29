"""
Command-Line Interface for CyberHeaven University's Dual Shadow Transcript Tool.

Commands:
  keygen            Generate an Ed25519 issuer keypair (PEM) + JWK public metadata
  init-status-list  Initialize a signed W3C BitstringStatusListCredential (131,072 bits)
  issue             Issue a dual bundle: OB3 VCDM 2.0 VC + companion ELM/EDC envelope
  revoke            Revoke a bitstring index and re-sign the BitstringStatusListCredential
  verify            Verify an OB3 VC (plus optional BitstringStatusList + ELM companion)
  demo              Run an end-to-end cryptographic demo (issue -> verify -> tamper -> revoke)
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path
from typing import Sequence

from .credentials import bundle_clr_transcript, issue_open_badge_vc, verify_clr_transcript, verify_open_badge_vc
from .crypto import DEFAULT_ISSUER_DID, IssuerKeyPair, sha256_canonical_hex
from .elm import issue_elm_companion_envelope, verify_elm_companion_envelope
from .status_list import BitstringRevocationList, DEFAULT_STATUS_LIST_URL


def _write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def cmd_keygen(args: argparse.Namespace) -> int:
    out_dir = Path(args.out_dir)
    kp = IssuerKeyPair.generate(issuer_did=args.issuer_did)
    priv_path = out_dir / "issuer_ed25519_private.pem"
    pub_path = out_dir / "issuer_ed25519_public.pem"
    jwk_path = out_dir / "issuer_public.jwk.json"
    kp.save_pem_files(priv_path, pub_path)
    _write_json(jwk_path, kp.to_jwk_public())
    print(json.dumps({
        "status": "OK",
        "issuer_did": kp.issuer_did,
        "verification_method": kp.verification_method,
        "public_key_multibase": kp.public_key_multibase,
        "private_pem": str(priv_path),
        "public_pem": str(pub_path),
        "public_jwk": str(jwk_path),
    }, indent=2))
    return 0


def cmd_init_status_list(args: argparse.Namespace) -> int:
    kp = IssuerKeyPair.load_private_pem(Path(args.private_key), issuer_did=args.issuer_did)
    rev = BitstringRevocationList(list_id=args.list_id, size_bits=args.bits)
    signed = rev.to_signed_credential(kp)
    out_path = Path(args.out)
    _write_json(out_path, signed)
    print(json.dumps({
        "status": "OK",
        "list_id": args.list_id,
        "bits": args.bits,
        "encoded_chars": len(signed["credentialSubject"]["encodedList"]),
        "out": str(out_path),
    }, indent=2))
    return 0


def cmd_issue(args: argparse.Namespace) -> int:
    kp = IssuerKeyPair.load_private_pem(Path(args.private_key), issuer_did=args.issuer_did)
    status_path = Path(args.status_list)
    status_cred = _read_json(status_path)
    rev = BitstringRevocationList.from_signed_credential(status_cred, public_key=kp.public_key)

    ob3_vc = issue_open_badge_vc(
        kp,
        learner_did=args.learner_did,
        course_code=args.course_code,
        achievement_name=args.title,
        achievement_description=args.description,
        criteria_narrative=args.criteria,
        provenance_hash=args.provenance_hash,
        ai_tier=args.ai_tier,
        ecsf_profiles=[p.strip() for p in args.ecsf.split(",") if p.strip()],
        status_list=rev,
        status_index=args.status_index,
    )
    elm_env = issue_elm_companion_envelope(
        kp,
        linked_open_badge_vc=ob3_vc,
        learner_did=args.learner_did,
        course_code=args.course_code,
        title=args.title,
        eqf_level=args.eqf_level,
        ects_credits=args.ects,
        assessment_mode=args.assessment_mode,
    )
    _write_json(Path(args.out_vc), ob3_vc)
    _write_json(Path(args.out_elm), elm_env)
    print(json.dumps({
        "status": "ISSUED",
        "credential_id": ob3_vc["id"],
        "status_index": args.status_index,
        "out_vc": args.out_vc,
        "out_elm": args.out_elm,
        "linked_digest": elm_env["linkedOpenBadgeDigest"],
    }, indent=2))
    return 0


def cmd_revoke(args: argparse.Namespace) -> int:
    kp = IssuerKeyPair.load_private_pem(Path(args.private_key), issuer_did=args.issuer_did)
    status_path = Path(args.status_list)
    status_cred = _read_json(status_path)
    rev = BitstringRevocationList.from_signed_credential(status_cred, public_key=kp.public_key)
    rev.revoke(args.index)
    updated = rev.to_signed_credential(kp)
    _write_json(status_path, updated)
    print(json.dumps({
        "status": "REVOKED",
        "index": args.index,
        "bit": rev.get_bit(args.index),
        "status_list": str(status_path),
    }, indent=2))
    return 0


def cmd_verify(args: argparse.Namespace) -> int:
    pub = IssuerKeyPair.load_public_pem(Path(args.public_key))
    vc = _read_json(Path(args.vc))
    status_cred = _read_json(Path(args.status_list)) if args.status_list else None
    res = verify_open_badge_vc(vc, pub, status_list_cred=status_cred)

    output = {
        "ob3_valid": res.valid,
        "ob3_checks": res.checks,
        "ob3_errors": res.errors,
    }
    all_ok = res.valid
    if args.elm:
        elm_env = _read_json(Path(args.elm))
        elm_res = verify_elm_companion_envelope(elm_env, pub, linked_open_badge_vc=vc)
        output["elm_valid"] = elm_res.valid
        output["elm_checks"] = elm_res.checks
        output["elm_errors"] = elm_res.errors
        all_ok = all_ok and elm_res.valid

    output["overall_valid"] = all_ok
    print(json.dumps(output, indent=2))
    return 0 if all_ok else 1


def cmd_demo(_args: argparse.Namespace) -> int:
    """Self-contained deterministic demonstration of Dual Shadow Transcript lifecycle."""
    kp = IssuerKeyPair.generate(issuer_did=DEFAULT_ISSUER_DID)
    rev_list = BitstringRevocationList(list_id=DEFAULT_STATUS_LIST_URL)
    status_cred_active = rev_list.to_signed_credential(kp)

    artifact_digest = "sha256:" + sha256_canonical_hex({
        "repo": "chu-student/mth-121-broken-glass",
        "commit": "9b4f1a2d88e71c3a500c42a8e19d70244a1c5b6e",
        "slsa_vsa": "SLSA_BUILD_LEVEL_3+SLSA_SOURCE_LEVEL_4",
        "viva_result": "PASS_92",
    })

    vc = issue_open_badge_vc(
        kp,
        learner_did="did:key:z6MkiCHULearnerPseudonymousDemo0001",
        course_code="MTH-121",
        achievement_name="Number Theory, Abstract Algebra & Applied Crypto Math",
        achievement_description="Completed Tier 0 Algebraic Broken-Glass Lab and chalkboard proof viva.",
        criteria_narrative="Air-gapped constant-time implementation, 48h fault recovery, and >=70% panel viva.",
        provenance_hash=artifact_digest,
        ai_tier="Tier 0",
        ecsf_profiles=["Cybersecurity Architect", "Cybersecurity Researcher"],
        status_list=rev_list,
        status_index=42,
    )
    elm = issue_elm_companion_envelope(
        kp,
        linked_open_badge_vc=vc,
        learner_did="did:key:z6MkiCHULearnerPseudonymousDemo0001",
        course_code="MTH-121",
        title="Number Theory, Abstract Algebra & Applied Crypto Math",
        eqf_level=6,
        ects_credits=5.0,
        assessment_mode="Tier 0 Air-Gapped Proof Exam + Broken-Glass Lab + Panel Viva",
    )
    clr = bundle_clr_transcript(
        kp,
        learner_did="did:key:z6MkiCHULearnerPseudonymousDemo0001",
        badge_credentials=[vc],
    )

    res_valid = verify_open_badge_vc(vc, kp.public_key, status_list_cred=status_cred_active)
    res_elm = verify_elm_companion_envelope(elm, kp.public_key, linked_open_badge_vc=vc)
    res_clr = verify_clr_transcript(clr, kp.public_key, status_list_cred=status_cred_active)

    # Tamper test
    tampered = copy.deepcopy(vc)
    tampered["credentialSubject"]["achievement"]["name"] = "MTH-121: Forged Distinction"
    res_tampered = verify_open_badge_vc(tampered, kp.public_key, status_list_cred=status_cred_active)

    # Revocation test
    rev_list.revoke(42)
    status_cred_revoked = rev_list.to_signed_credential(kp)
    res_revoked = verify_open_badge_vc(vc, kp.public_key, status_list_cred=status_cred_revoked)

    report = {
        "issuer_did": kp.issuer_did,
        "verification_method": kp.verification_method,
        "bitstring_size_bits": rev_list.size_bits,
        "bitstring_encoded_length_chars": len(status_cred_active["credentialSubject"]["encodedList"]),
        "step_1_issue_and_verify_ob3": {"valid": res_valid.valid, "checks": res_valid.checks},
        "step_2_verify_elm_companion": {
            "valid": res_elm.valid,
            "eqfLevel": elm["credentialSubject"]["learningAchievement"]["eqfLevel"],
            "ectsCredits": elm["credentialSubject"]["learningAchievement"]["ectsCredits"],
            "isQualifiedEAA": elm["regulatoryAlignment"]["isQualifiedEAA"],
            "checks": res_elm.checks,
        },
        "step_3_verify_clr2_bundle": {"valid": res_clr.valid, "checks": res_clr.checks},
        "step_4_tampered_payload_rejected": {"valid": res_tampered.valid, "errors": res_tampered.errors},
        "step_5_revoked_index_42_rejected": {"valid": res_revoked.valid, "errors": res_revoked.errors},
    }
    print(json.dumps(report, indent=2))
    assert res_valid.valid and res_elm.valid and res_clr.valid
    assert not res_tampered.valid and not res_revoked.valid
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="shadow-transcript",
        description="CyberHeaven University Dual Shadow Transcript CLI (OB3/CLR 2.0 VCDM 2.0 + ELM/EDC + BitstringStatusList)",
    )
    sub = p.add_subparsers(dest="command", required=True)

    p_kg = sub.add_parser("keygen", help="Generate Ed25519 issuer keypair")
    p_kg.add_argument("--out-dir", required=True)
    p_kg.add_argument("--issuer-did", default=DEFAULT_ISSUER_DID)
    p_kg.set_defaults(func=cmd_keygen)

    p_sl = sub.add_parser("init-status-list", help="Create signed BitstringStatusListCredential")
    p_sl.add_argument("--private-key", required=True)
    p_sl.add_argument("--out", required=True)
    p_sl.add_argument("--issuer-did", default=DEFAULT_ISSUER_DID)
    p_sl.add_argument("--list-id", default=DEFAULT_STATUS_LIST_URL)
    p_sl.add_argument("--bits", type=int, default=131_072)
    p_sl.set_defaults(func=cmd_init_status_list)

    p_iss = sub.add_parser("issue", help="Issue OB3 VCDM 2.0 VC + companion ELM/EDC envelope")
    p_iss.add_argument("--private-key", required=True)
    p_iss.add_argument("--status-list", required=True)
    p_iss.add_argument("--status-index", type=int, required=True)
    p_iss.add_argument("--learner-did", required=True)
    p_iss.add_argument("--course-code", required=True)
    p_iss.add_argument("--title", required=True)
    p_iss.add_argument("--description", required=True)
    p_iss.add_argument("--criteria", required=True)
    p_iss.add_argument("--provenance-hash", required=True)
    p_iss.add_argument("--ai-tier", default="Tier 0")
    p_iss.add_argument("--ecsf", default="Cybersecurity Architect")
    p_iss.add_argument("--eqf-level", type=int, default=6)
    p_iss.add_argument("--ects", type=float, default=5.0)
    p_iss.add_argument("--assessment-mode", default="Tier 0 Practical + Panel Viva")
    p_iss.add_argument("--issuer-did", default=DEFAULT_ISSUER_DID)
    p_iss.add_argument("--out-vc", required=True)
    p_iss.add_argument("--out-elm", required=True)
    p_iss.set_defaults(func=cmd_issue)

    p_rev = sub.add_parser("revoke", help="Revoke bitstring index and re-sign status list")
    p_rev.add_argument("--private-key", required=True)
    p_rev.add_argument("--status-list", required=True)
    p_rev.add_argument("--index", type=int, required=True)
    p_rev.add_argument("--issuer-did", default=DEFAULT_ISSUER_DID)
    p_rev.set_defaults(func=cmd_revoke)

    p_ver = sub.add_parser("verify", help="Verify OB3 VC + optional status list + optional ELM envelope")
    p_ver.add_argument("--public-key", required=True)
    p_ver.add_argument("--vc", required=True)
    p_ver.add_argument("--status-list")
    p_ver.add_argument("--elm")
    p_ver.set_defaults(func=cmd_verify)

    p_demo = sub.add_parser("demo", help="Run self-contained end-to-end cryptographic verification demo")
    p_demo.set_defaults(func=cmd_demo)

    return p


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
