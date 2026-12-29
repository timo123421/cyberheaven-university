"""Pytest suite for Open Campus exam grading, rate limiting, assignment checks, and injection hardening."""
from __future__ import annotations

import base64
import datetime as dt
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import pytest

from tools.campus._shadow import IssuerKeyPair
from tools.campus.cert_svg import MANDATORY_DISCLAIMER, render_certificate_svg, sanitize_display_name
from tools.campus.crypto_store import encrypt_file
from tools.campus.grade import (
    grade_assignment_submission,
    grade_exam_submission,
    handle_github_issue_event,
    parse_answers_string,
    parse_issue_form,
)


def _valid_answer_string(items: list[dict[str, Any]], wrong_count: int = 0) -> str:
    pairs: list[str] = []
    for idx, it in enumerate(items):
        if idx < wrong_count:
            val = 9999 if it["type"] == "mcq" else -99999.0
        else:
            val = it["answer"]
        pairs.append(f"{it['id']}={val}")
    return ";".join(pairs)


def _valid_report_markdown(word_multiplier: int = 120) -> str:
    para = " ".join(["verification"] * word_multiplier)
    return (
        f"# MTH-121 Broken-Glass Lab Report\n\n"
        f"## Build\n{para}\n\n"
        f"## Prove\n{para}\n\n"
        f"## Break\n{para}\n\n"
        f"## Defend\n{para}\n\n"
        f"## Litigate\n{para}\n"
    )


def _mock_github_fetcher(
    owner: str,
    repo: str,
    *,
    private: bool = False,
    files: list[str] = ("README.md", "report.md"),
    report_text: str | None = None,
    commit_sha: str = "a1b2c3d4e5f678901234567890abcdef12345678",
) -> Any:
    rep_body = report_text if report_text is not None else _valid_report_markdown()
    b64_rep = base64.b64encode(rep_body.encode("utf-8")).decode("ascii")

    def _fetch(url: str, _headers: dict[str, str]) -> tuple[int, dict[str, Any]]:
        if url == f"https://api.github.com/repos/{owner}/{repo}":
            return 200, {"private": private, "default_branch": "main"}
        if url == f"https://api.github.com/repos/{owner}/{repo}/git/trees/main?recursive=1":
            return 200, {
                "sha": commit_sha,
                "tree": [{"path": p, "type": "blob"} for p in files],
            }
        if url == f"https://api.github.com/repos/{owner}/{repo}/contents/report.md":
            return 200, {"encoding": "base64", "content": b64_rep}
        return 404, {"message": "Not Found"}

    return _fetch


def test_exam_pass_fail_and_numeric_tolerance_boundaries(
    tmp_campus_repo: Path, sample_keys_payload: dict[str, Any]
) -> None:
    items = sample_keys_payload["courses"]["MTH-121"]["exam"]["items"]
    t0 = dt.datetime(2026, 12, 29, 10, 0, 0, tzinfo=dt.timezone.utc)

    # 1. Fail: 13/20 (65% < 70%)
    fail_ans = _valid_answer_string(items, wrong_count=7)
    r_fail = grade_exam_submission(
        tmp_campus_repo,
        github_login="alice",
        course_code="MTH-121",
        full_name="Alice Example",
        answers_raw=fail_ans,
        consent_checked=True,
        keys_payload=sample_keys_payload,
        now_utc=t0,
    )
    assert r_fail["status"] == "graded"
    assert r_fail["correct"] == 13
    assert r_fail["score_pct"] == 65
    assert r_fail["passed"] is False

    # 2. Numeric tolerance exact boundary pass: e18 answer=3.14 tol=0.02 -> 3.16 passes; e20 NaN fails -> 19/20
    boundary_pairs = [f"{it['id']}={it['answer']}" for it in items[:17]]
    boundary_pairs.append("e18=3.16")       # exactly within tolerance (0.02)
    boundary_pairs.append("e19=367.50001")  # slightly outside tolerance (0.5) -> wrong
    boundary_pairs.append("e20=nan")        # non-finite rejected safely -> wrong
    r_pass = grade_exam_submission(
        tmp_campus_repo,
        github_login="alice",
        course_code="mth-121",
        full_name="Alice Example",
        answers_raw=";".join(boundary_pairs),
        consent_checked=True,
        keys_payload=sample_keys_payload,
        now_utc=t0 + dt.timedelta(minutes=10),
    )
    assert r_pass["status"] == "graded"
    assert r_pass["correct"] == 18
    assert r_pass["score_pct"] == 90
    assert r_pass["passed"] is True

    # Verify per-user dashboard index was updated
    user_idx = json.loads((tmp_campus_repo / "records" / "alice" / "index.json").read_text(encoding="utf-8"))
    assert user_idx["courses"]["MTH-121"]["exam_passed"] is True
    assert user_idx["courses"]["MTH-121"]["best_score_pct"] == 90


def test_rate_limit_three_attempts_per_24_hours(
    tmp_campus_repo: Path, sample_keys_payload: dict[str, Any]
) -> None:
    items = sample_keys_payload["courses"]["MTH-121"]["exam"]["items"]
    fail_ans = _valid_answer_string(items, wrong_count=10)
    t0 = dt.datetime(2026, 12, 29, 8, 0, 0, tzinfo=dt.timezone.utc)

    for attempt_idx in range(3):
        res = grade_exam_submission(
            tmp_campus_repo,
            github_login="bob",
            course_code="MTH-121",
            full_name="Bob Tester",
            answers_raw=fail_ans,
            consent_checked=True,
            keys_payload=sample_keys_payload,
            now_utc=t0 + dt.timedelta(hours=attempt_idx),
        )
        assert res["status"] == "graded"
        assert res["attempts_used_24h"] == attempt_idx + 1

    # 4th attempt within 24h must be rate-limited
    r4 = grade_exam_submission(
        tmp_campus_repo,
        github_login="bob",
        course_code="MTH-121",
        full_name="Bob Tester",
        answers_raw=_valid_answer_string(items, wrong_count=0),
        consent_checked=True,
        keys_payload=sample_keys_payload,
        now_utc=t0 + dt.timedelta(hours=5),
    )
    assert r4["status"] == "rate_limited"
    assert r4["passed"] is False

    # After 24h + 1 min from the 1st attempt, a fresh slot opens and passes
    r5 = grade_exam_submission(
        tmp_campus_repo,
        github_login="bob",
        course_code="MTH-121",
        full_name="Bob Tester",
        answers_raw=_valid_answer_string(items, wrong_count=0),
        consent_checked=True,
        keys_payload=sample_keys_payload,
        now_utc=t0 + dt.timedelta(hours=24, minutes=1),
    )
    assert r5["status"] == "graded"
    assert r5["passed"] is True


def test_xml_shell_and_answer_injection_hardening(
    tmp_campus_repo: Path, sample_keys_payload: dict[str, Any]
) -> None:
    # 1. XML/XSS injection + >80-char display name safely escaped and truncated in SVG
    hostile_name = 'Ada <script>alert("xss")</script> & "Lovelace" \'Test\' ' + ("X" * 80)
    clean_name = sanitize_display_name(hostile_name)
    assert len(clean_name) <= 80
    svg = render_certificate_svg(
        cert_id="chu-2026-mth-121-ada-deadbeef",
        display_name=hostile_name,
        github_login="ada-sec",
        achievement_code="MTH-121",
        achievement_title="Number Theory & Abstract Algebra <Test>",
        issued_date="2026-12-29",
        brand_dir=tmp_campus_repo / "docs" / "assets" / "brand",
    )
    # Must parse as strict valid XML with ZERO raw <script> tags
    root = ET.fromstring(svg.encode("utf-8"))
    assert root.tag.endswith("svg")
    assert "<script>" not in svg
    assert "&lt;script&gt;" in svg
    assert MANDATORY_DISCLAIMER.split(". ")[0] in svg

    # 2. Shell/code injection in answers string is parsed safely as inert strings
    hostile_answers = "e1=$(whoami);e2=`id`;e3=__import__('os').system('echo pwn');e4=3;e17=40"
    parsed = parse_answers_string(hostile_answers)
    assert parsed["e4"] == "3"
    assert parsed["e17"] == "40"

    r_inj = grade_exam_submission(
        tmp_campus_repo,
        github_login="ada-sec",
        course_code="MTH-121",
        full_name=hostile_name,
        answers_raw=hostile_answers,
        consent_checked=True,
        keys_payload=sample_keys_payload,
    )
    assert r_inj["status"] == "graded"
    assert r_inj["correct"] == 2  # Only e4 and e17 matched safely

    # 3. Path traversal in course_code or github_login rejected
    r_bad_course = grade_exam_submission(
        tmp_campus_repo,
        github_login="ada-sec",
        course_code="../../etc/passwd",
        full_name="Ada",
        answers_raw="e1=0",
        consent_checked=True,
        keys_payload=sample_keys_payload,
    )
    assert r_bad_course["status"] == "rejected"

    with pytest.raises(ValueError, match="Invalid GitHub username"):
        grade_exam_submission(
            tmp_campus_repo,
            github_login="../admin",
            course_code="MTH-121",
            full_name="Ada",
            answers_raw="e1=0",
            consent_checked=True,
            keys_payload=sample_keys_payload,
        )

    # 4. Unchecked consent rejected
    r_noconsent = grade_exam_submission(
        tmp_campus_repo,
        github_login="ada-sec",
        course_code="MTH-121",
        full_name="Ada",
        answers_raw="e1=0",
        consent_checked=False,
        keys_payload=sample_keys_payload,
    )
    assert r_noconsent["status"] == "rejected"


def test_assignment_checks_and_order_independent_cert_issuance(
    tmp_campus_repo: Path,
    sample_keys_payload: dict[str, Any],
    campus_keypair: IssuerKeyPair,
) -> None:
    items = sample_keys_payload["courses"]["MTH-121"]["exam"]["items"]
    t0 = dt.datetime(2026, 12, 29, 12, 0, 0, tzinfo=dt.timezone.utc)

    # Reject wrong repo owner
    r_owner = grade_assignment_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        repo_url="https://github.com/someone-else/chu-mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        http_get=_mock_github_fetcher("someone-else", "chu-mth121"),
    )
    assert r_owner["accepted"] is False
    assert "ownership" in r_owner["reason"].lower()

    # Reject private repo
    r_priv = grade_assignment_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        repo_url="https://github.com/carol/chu-mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        http_get=_mock_github_fetcher("carol", "chu-mth121", private=True),
    )
    assert r_priv["accepted"] is False
    assert "private" in r_priv["reason"].lower()

    # Reject missing deliverable
    r_miss = grade_assignment_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        repo_url="https://github.com/carol/chu-mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        http_get=_mock_github_fetcher("carol", "chu-mth121", files=("README.md",)),
    )
    assert r_miss["accepted"] is False
    assert "report.md" in r_miss["reason"]

    # Reject missing ## Litigate heading or short report
    short_report = "## Build\nhello\n## Prove\nworld\n## Break\nx\n## Defend\ny\n"
    r_short = grade_assignment_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        repo_url="https://github.com/carol/chu-mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        http_get=_mock_github_fetcher("carol", "chu-mth121", report_text=short_report),
    )
    assert r_short["accepted"] is False
    assert "## Litigate" in r_short["reason"]

    # Order A: Assignment FIRST (accepted, no cert yet), then Exam SECOND -> auto-issues cert!
    r_asgn = grade_assignment_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        repo_url="https://github.com/carol/chu-mth121",
        consent_checked=True,
        keys_payload=sample_keys_payload,
        keypair=campus_keypair,
        http_get=_mock_github_fetcher("carol", "chu-mth121"),
        now_utc=t0,
    )
    assert r_asgn["accepted"] is True
    assert r_asgn["issued_certificates"] == []

    r_exam = grade_exam_submission(
        tmp_campus_repo,
        github_login="carol",
        course_code="MTH-121",
        full_name="Carol Cryptographer",
        answers_raw=_valid_answer_string(items, wrong_count=0),
        consent_checked=True,
        keys_payload=sample_keys_payload,
        keypair=campus_keypair,
        now_utc=t0 + dt.timedelta(minutes=5),
    )
    assert r_exam["passed"] is True
    assert len(r_exam["issued_certificates"]) == 1
    cert = r_exam["issued_certificates"][0]
    assert (tmp_campus_repo / cert["json_path"]).exists()
    assert (tmp_campus_repo / cert["svg_path"]).exists()

    # Full issue-event end-to-end test (parsing GitHub Issue Form markdown + posting comment/closing)
    encrypt_file(sample_keys_payload, tmp_campus_repo / "assessments" / "keys.enc", "secret-pass")
    posted_calls: list[tuple[str, str, dict[str, Any]]] = []

    def _mock_post(url: str, _hdrs: dict[str, str], payload: dict[str, Any], method: str) -> tuple[int, dict[str, Any]]:
        posted_calls.append((method, url, payload))
        return 200, {"ok": True}

    issue_body = (
        "### Course Code\n\nSTA-121\n\n"
        "### Full Name\n\nDave Defender\n\n"
        f"### Exam Answers\n\n{_valid_answer_string(items, wrong_count=0)}\n\n"
        "### Public Verification Consent\n\n"
        "- [X] I understand my certificate name and GitHub username will be published on a public verification record\n"
    )
    assert parse_issue_form(issue_body)["course_code"] == "STA-121"

    from cryptography.hazmat.primitives import serialization

    priv_pem = campus_keypair.private_key.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption(),
    ).decode("utf-8")

    ev = handle_github_issue_event(
        tmp_campus_repo,
        repo_slug="timo123421/cyberheaven-university",
        issue_number=99,
        issue_author="dave",
        issue_body=issue_body,
        labels=["exam-submission"],
        github_token="ghs_dummy",
        keys_passphrase="secret-pass",
        signing_key_material=priv_pem,
        http_request=_mock_post,
        now_utc=t0,
    )
    assert ev["status"] == "graded" and ev["passed"] is True
    assert len(posted_calls) == 2
    assert posted_calls[0][0] == "POST" and "PASSED" in posted_calls[0][2]["body"]
    assert posted_calls[1][0] == "PATCH" and posted_calls[1][2]["state"] == "closed"
