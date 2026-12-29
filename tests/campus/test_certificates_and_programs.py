"""Pytest suite for Ed25519 certificate issuance, program milestone auto-issuance, and revocation."""
from __future__ import annotations

import datetime as dt
import json
from pathlib import Path

from tools.campus._shadow import (
    IssuerKeyPair,
    assert_no_floats,
    verify_open_badge_vc,
)
from tools.campus.grade import (
    evaluate_completed_programs,
    grade_assignment_submission,
    grade_exam_submission,
    handle_github_issue_event,
    issue_campus_certificate,
    load_program_rules,
    load_registry_courses,
)
from tools.campus.revoke import revoke_certificate


def test_program_rules_year_full_bsc_msc_and_4plus1_honors(tmp_campus_repo: Path) -> None:
    rules = load_program_rules(tmp_campus_repo)
    registry = load_registry_courses(tmp_campus_repo)

    # Every course referenced in programs.yaml must exist in canonical registry/courses.yaml
    for r in rules:
        for c in r.get("required_courses") or []:
            assert c in registry, f"Unknown course {c} in programs.yaml rule {r['code']}"
        for pool in r.get("elective_pools") or []:
            for c in pool.get("courses") or []:
                assert c in registry, f"Unknown elective {c} in programs.yaml rule {r['code']}"

    # 1. Year 1 completion -> BSC-Y1 only
    y1_set = {
        "MTH-111", "MTH-112", "PRG-111", "SYS-111", "SEC-111", "GLP-111",
        "MTH-121", "STA-121", "PRG-121", "PRG-122", "NET-121", "GLP-122", "GATE-I",
    }
    assert [r["code"] for r in evaluate_completed_programs(y1_set, rules)] == ["BSC-Y1"]
    assert evaluate_completed_programs(y1_set - {"GATE-I"}, rules) == []

    # 2. Full B.Sc. ASCE (45 fixed core + 4 Gates + 2 concrete electives, NO EAC physics) -> Y1..Y4 + BSC-ASCE
    bsc_fixed = {
        c for c, meta in registry.items()
        if meta["program"] == "bsc" and c not in {"ELC-4xx-A", "ELC-4xx-B"}
    } | {"GATE-I", "GATE-II", "GATE-III", "GATE-IV"}
    # Only 1 elective is NOT enough for Y4 or BSC-ASCE
    codes_1_elc = {r["code"] for r in evaluate_completed_programs(bsc_fixed | {"ELC-401"}, rules)}
    assert codes_1_elc == {"BSC-Y1", "BSC-Y2", "BSC-Y3"}

    # With 2 concrete electives (ELC-401, ELC-407), Y4 and full BSC-ASCE unlock (EAC optional!)
    bsc_complete = bsc_fixed | {"ELC-401", "ELC-407"}
    codes_bsc = {r["code"] for r in evaluate_completed_programs(bsc_complete, rules)}
    assert codes_bsc == {"BSC-Y1", "BSC-Y2", "BSC-Y3", "BSC-Y4", "BSC-ASCE"}

    # 3. Adding optional EAC Physics unlocks ABET-EAC-PHYSICS
    codes_eac = {r["code"] for r in evaluate_completed_programs(bsc_complete | {"PHY-131", "PHY-231", "PHY-331"}, rules)}
    assert "ABET-EAC-PHYSICS" in codes_eac

    # 4. Completing M.Sc. Track B + 4 seminars + capstone unlocks MSC-FCAD-B and HONORS-4PLUS1
    msc_b = {
        "CHU-501", "CHU-502", "CHU-503", "CHU-504",
        "CHU-6B1", "CHU-6B2", "CHU-6B3", "CHU-6B4", "CHU-6B5", "CHU-6B6",
        "CHU-6S1", "CHU-6S2", "CHU-6S3", "CHU-6S4",
        "CHU-701", "CHU-702",
    }
    codes_msc_only = {r["code"] for r in evaluate_completed_programs(msc_b, rules)}
    assert codes_msc_only == {"MSC-FCAD-B"}

    codes_honors = {r["code"] for r in evaluate_completed_programs(bsc_complete | msc_b, rules)}
    assert "BSC-ASCE" in codes_honors and "MSC-FCAD-B" in codes_honors and "HONORS-4PLUS1" in codes_honors


def test_auto_year_certificate_issuance_and_revocation_rbac(
    tmp_campus_repo: Path,
    sample_keys_payload: dict[str, Any],
    campus_keypair: IssuerKeyPair,
) -> None:
    t0 = dt.datetime(2026, 12, 29, 14, 0, 0, tzinfo=dt.timezone.utc)

    # Pre-seed 12 of the 13 Year 1 courses in alice's user index (all except MTH-121)
    y1_other = [
        "MTH-111", "MTH-112", "PRG-111", "SYS-111", "SEC-111", "GLP-111",
        "STA-121", "PRG-121", "PRG-122", "NET-121", "GLP-122", "GATE-I",
    ]
    user_dir = tmp_campus_repo / "records" / "alice"
    user_dir.mkdir(parents=True, exist_ok=True)
    seed_idx = {
        "schema_version": 1,
        "github_login": "alice",
        "display_name": "Alice Achiever",
        "updated_at": "2026-12-29T13:00:00Z",
        "courses": {
            c: {
                "course_code": c,
                "course_title": c,
                "exam_passed": True,
                "best_score_pct": 95,
                "assignment_accepted": True,
                "completed": True,
                "certificate_id": f"seed-{c.lower()}",
            }
            for c in y1_other
        },
        "certificates": [],
    }
    (user_dir / "index.json").write_text(json.dumps(seed_idx), encoding="utf-8")

    # Complete the final Year 1 course (MTH-121): exam + assignment -> auto-issues BOTH MTH-121 AND BSC-Y1!
    items = sample_keys_payload["courses"]["MTH-121"]["exam"]["items"]
    ans_str = ";".join(f"{it['id']}={it['answer']}" for it in items)
    r_ex = grade_exam_submission(
        tmp_campus_repo,
        github_login="alice",
        course_code="MTH-121",
        full_name="Alice Achiever",
        answers_raw=ans_str,
        consent_checked=True,
        keys_payload=sample_keys_payload,
        keypair=campus_keypair,
        now_utc=t0,
    )
    assert r_ex["passed"] is True

    import base64

    para = " ".join(["proof"] * 120)
    rep = f"## Build\n{para}\n## Prove\n{para}\n## Break\n{para}\n## Defend\n{para}\n## Litigate\n{para}\n"
    b64_rep = base64.b64encode(rep.encode("utf-8")).decode("ascii")

    def _fetch(url: str, _hdrs: dict[str, str]) -> tuple[int, dict[str, Any]]:
        if url.endswith("/repos/alice/mth121"):
            return 200, {"private": False, "default_branch": "main"}
        if "git/trees/main" in url:
            return 200, {"sha": "deadbeef1234", "tree": [{"path": "README.md"}, {"path": "report.md"}]}
        if url.endswith("/contents/report.md"):
            return 200, {"encoding": "base64", "content": b64_rep}
        return 404, {}

    r_asgn = grade_assignment_submission(
        tmp_campus_repo,
        github_login="alice",
        course_code="MTH-121",
        repo_url="https://github.com/alice/mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        keypair=campus_keypair,
        http_get=_fetch,
        now_utc=t0 + dt.timedelta(minutes=2),
    )
    assert r_asgn["accepted"] is True
    issued_codes = [c["code"] for c in r_asgn["issued_certificates"]]
    assert issued_codes == ["MTH-121", "BSC-Y1"]

    # Verify both credentials via tools/shadow-transcript verifier + zero-float invariant
    status_cred = json.loads((tmp_campus_repo / "certificates" / "status.json").read_text(encoding="utf-8"))
    assert_no_floats(status_cred)
    mth_cert_id = r_asgn["issued_certificates"][0]["certificate_id"]
    y1_cert_id = r_asgn["issued_certificates"][1]["certificate_id"]

    mth_vc = json.loads((tmp_campus_repo / "certificates" / f"{mth_cert_id}.json").read_text(encoding="utf-8"))
    y1_vc = json.loads((tmp_campus_repo / "certificates" / f"{y1_cert_id}.json").read_text(encoding="utf-8"))
    assert_no_floats(mth_vc)
    assert_no_floats(y1_vc)

    check_time = t0 + dt.timedelta(minutes=5)
    assert verify_open_badge_vc(mth_vc, campus_keypair.public_key, status_list_cred=status_cred, now_utc=check_time).valid
    assert verify_open_badge_vc(y1_vc, campus_keypair.public_key, status_list_cred=status_cred, now_utc=check_time).valid

    # Non-admin revocation issue rejected
    from cryptography.hazmat.primitives import serialization

    priv_pem = campus_keypair.private_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ).decode("utf-8")

    revoke_body = f"### Certificate ID\n\n{mth_cert_id}\n\n### Revocation Reason\n\nTest revoke\n"
    res_non_admin = handle_github_issue_event(
        tmp_campus_repo,
        repo_slug="timo123421/cyberheaven-university",
        issue_number=101,
        issue_author="random-student",
        issue_body=revoke_body,
        labels=["campus-revoke"],
        github_token="tok",
        keys_passphrase="",
        signing_key_material=priv_pem,
        http_get=lambda _u, _h: (200, {"permission": "read"}),
        http_request=lambda _u, _h, _p, _m: (200, {}),
    )
    assert res_non_admin["status"] == "rejected"

    # Admin revocation succeeds, invalidating mth_cert_id while keeping neighbor y1_cert_id active!
    rev_out = revoke_certificate(
        tmp_campus_repo,
        mth_cert_id,
        campus_keypair,
        reason="Audit test revocation",
        revoked_by="timo123421",
    )
    assert rev_out["certificate_id"] == mth_cert_id

    updated_status = json.loads((tmp_campus_repo / "certificates" / "status.json").read_text(encoding="utf-8"))
    v_revoked = verify_open_badge_vc(mth_vc, campus_keypair.public_key, status_list_cred=updated_status, now_utc=check_time)
    v_neighbor = verify_open_badge_vc(y1_vc, campus_keypair.public_key, status_list_cred=updated_status, now_utc=check_time)
    assert v_revoked.valid is False
    assert v_revoked.checks["bitstring_status_active"] is False
    assert v_neighbor.valid is True
    assert v_neighbor.checks["bitstring_status_active"] is True

    # Bonus: direct issuance idempotency check
    dup = issue_campus_certificate(
        tmp_campus_repo,
        campus_keypair,
        github_login="alice",
        display_name="Alice Achiever",
        achievement_code="MTH-121",
        achievement_title="Number Theory, Abstract Algebra & Applied Crypto Math",
        achievement_description="Duplicate check",
        credential_kind="course",
        ects_reference=5,
        assessment_summary={"examScorePercent": 100},
        now_utc=t0 + dt.timedelta(minutes=2),
    )
    assert dup["already_issued"] is True
