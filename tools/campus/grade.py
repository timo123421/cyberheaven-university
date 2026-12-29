"""GitHub-Native Open Campus Automated Grader, Assignment Checker & Certificate Issuer.

Handles three GitHub Issue submission workflows safely without shell interpolation:
  1. `exam-submission`       — validates course/consent, enforces 3 attempts / 24h rate limit,
                               grades 20 MCQ + numeric exam items against `assessments/keys.enc`
  2. `assignment-submission` — validates GitHub repo ownership, required deliverables, 5-phase
                               `report.md` headings, and minimum prose word count via GitHub API
  3. `campus-revoke`         — admin-only (`ADMIN`/`MAINTAIN`) BitstringStatusList revocation

Automatically issues Ed25519-signed Open Badges 3.0 / W3C VCDM 2.0 JSON credentials and
printable vector SVG certificates whenever a course is completed (exam passed + assignment
accepted, in either order), plus automatic Year / Program / 4+1 Honors milestone certificates.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import math
import os
import re
import sys
import urllib.error
import urllib.request
import uuid
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Callable

import yaml

from ._shadow import (
    DEFAULT_RAW_BASE_URL,
    DEFAULT_SITE_BASE_URL,
    DEFAULT_STATUS_LIST_URL,
    MANDATORY_DISCLAIMER,
    OB3_CONTEXT,
    REPO_ROOT,
    VCDM2_CONTEXT,
    IssuerKeyPair,
    assert_no_floats,
    load_signing_keypair,
    sign_document,
    utc_now_iso,
    verify_open_badge_vc,
)
from .cert_svg import render_certificate_svg, sanitize_display_name
from .crypto_store import decrypt_file
from .revoke import load_or_init_status_list, revoke_certificate, verify_admin_permission

GITHUB_LOGIN_RE = re.compile(r"^[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?$")
GITHUB_REPO_URL_RE = re.compile(
    r"^https://github\.com/([A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?)/([A-Za-z0-9._-]{1,100})(?:\.git)?/?$"
)
ANSWER_ID_RE = re.compile(r"^[A-Za-z0-9_-]{1,16}$")
CONSENT_TEXT = "I understand my certificate name and GitHub username will be published on a public verification record"
MAX_ATTEMPTS_PER_24H = 3

HttpGetFn = Callable[[str, dict[str, str]], tuple[int, dict[str, Any]]]
HttpPostFn = Callable[[str, dict[str, str], dict[str, Any], str], tuple[int, dict[str, Any]]]


def _default_http_get(url: str, headers: dict[str, str]) -> tuple[int, dict[str, Any]]:
    req = urllib.request.Request(url, headers=headers, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            body = json.loads(exc.read().decode("utf-8"))
        except Exception:
            body = {"message": str(exc)}
        return exc.code, body


def _default_http_request(
    url: str, headers: dict[str, str], payload: dict[str, Any], method: str = "POST"
) -> tuple[int, dict[str, Any]]:
    data = json.dumps(payload).encode("utf-8")
    hdrs = dict(headers)
    hdrs["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method)
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        try:
            body = json.loads(exc.read().decode("utf-8"))
        except Exception:
            body = {"message": str(exc)}
        return exc.code, body


def _parse_iso_utc(value: str) -> dt.datetime:
    s = value[:-1] + "+00:00" if value.endswith("Z") else value
    parsed = dt.datetime.fromisoformat(s)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def load_registry_courses(repo_root: Path) -> dict[str, dict[str, Any]]:
    """Load canonical course map `{CODE: course_meta}` from `registry/courses.yaml`."""
    reg_path = repo_root / "registry" / "courses.yaml"
    reg = yaml.safe_load(reg_path.read_text(encoding="utf-8"))
    return {str(c["code"]).upper(): c for c in reg.get("courses", [])}


def load_program_rules(repo_root: Path) -> list[dict[str, Any]]:
    """Load program & year certificate completion rules from `tools/campus/programs.yaml`."""
    prog_path = repo_root / "tools" / "campus" / "programs.yaml"
    if not prog_path.exists():
        prog_path = Path(__file__).resolve().parent / "programs.yaml"
    doc = yaml.safe_load(prog_path.read_text(encoding="utf-8"))
    return list(doc.get("programs") or [])


def validate_github_login(login: str) -> str:
    clean = str(login or "").strip()
    if not GITHUB_LOGIN_RE.match(clean):
        raise ValueError(f"Invalid GitHub username: {login!r}")
    return clean


def parse_issue_form(body: str) -> dict[str, str]:
    """Parse GitHub Issue Form markdown (`### Label\\n\\nValue`) into normalized keys."""
    sections: dict[str, list[str]] = {}
    current_key: str | None = None
    for line in str(body or "").splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            current_key = m.group(1).strip().lower()
            sections[current_key] = []
        elif current_key is not None:
            sections[current_key].append(line)

    parsed: dict[str, str] = {}
    for k, lines in sections.items():
        val = "\n".join(lines).strip()
        if val == "_No response_":
            val = ""
        parsed[k] = val

    # Map both form labels and explicit field IDs to canonical keys
    def _pick(*names: str) -> str:
        for n in names:
            if n in parsed and parsed[n]:
                return parsed[n]
        return ""

    return {
        "course_code": _pick("course code", "course_code").strip().upper(),
        "full_name": _pick("full name", "full_name").strip(),
        "answers": _pick("exam answers", "answers").strip(),
        "repo_url": _pick("public github repository url", "repo_url").strip(),
        "consent": _pick("public verification consent", "consent").strip(),
        "certificate_id": _pick("certificate id", "certificate_id").strip(),
        "reason": _pick("revocation reason", "reason").strip(),
    }


def has_valid_consent(consent_field: str) -> bool:
    """Confirm the mandatory public-record consent checkbox was explicitly checked."""
    for line in str(consent_field or "").splitlines():
        s = line.strip()
        if re.match(r"^-\s*\[[xX]\]\s*", s) and CONSENT_TEXT.lower() in s.lower():
            return True
    return False


def parse_answers_string(raw_answers: str) -> dict[str, str]:
    """Safely parse `e1=2;e2=3.14;...` (semicolon or newline separated) without eval."""
    out: dict[str, str] = {}
    if not raw_answers or len(raw_answers) > 20_000:
        return out
    tokens = re.split(r"[;\r\n]+", raw_answers)
    for tok in tokens:
        part = tok.strip()
        if not part or "=" not in part:
            continue
        k, v = part.split("=", 1)
        key = k.strip()
        val = v.strip()
        if ANSWER_ID_RE.match(key) and len(val) <= 64:
            out[key] = val
    return out


def _strip_fenced_blocks(md_text: str) -> str:
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in md_text.splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if m:
            tok, rest = m.group(1), m.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                continue
            elif tok[0] == fence_char and len(tok) >= fence_len and not rest:
                in_fence = False
                continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def _count_prose_words(md_text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_'-]+", _strip_fenced_blocks(md_text)))


def _user_record_dir(repo_root: Path, github_login: str) -> Path:
    clean_login = validate_github_login(github_login)
    return repo_root / "records" / clean_login.lower()


def _load_course_record(repo_root: Path, github_login: str, course_code: str, course_title: str) -> dict[str, Any]:
    rec_path = _user_record_dir(repo_root, github_login) / f"{course_code.lower()}.json"
    if rec_path.exists():
        return json.loads(rec_path.read_text(encoding="utf-8"))
    return {
        "schema_version": 1,
        "github_login": github_login,
        "display_name": "",
        "course_code": course_code,
        "course_title": course_title,
        "consent_public_record": True,
        "exam": {
            "passed": False,
            "best_score_pct": 0,
            "pass_mark_pct": 70,
            "passed_at": None,
            "attempts": [],
        },
        "assignment": {
            "accepted": False,
            "repo_url": None,
            "repo_commit_sha": None,
            "report_words": 0,
            "accepted_at": None,
            "issue_number": None,
        },
        "certificate_id": None,
    }


def _load_user_index(repo_root: Path, github_login: str) -> dict[str, Any]:
    idx_path = _user_record_dir(repo_root, github_login) / "index.json"
    if idx_path.exists():
        return json.loads(idx_path.read_text(encoding="utf-8"))
    return {
        "schema_version": 1,
        "github_login": github_login,
        "display_name": "",
        "updated_at": utc_now_iso(),
        "courses": {},
        "certificates": [],
    }


def _sync_user_index(
    repo_root: Path,
    github_login: str,
    course_record: dict[str, Any] | None = None,
    new_cert_summary: dict[str, Any] | None = None,
    display_name: str | None = None,
    now_iso: str | None = None,
) -> dict[str, Any]:
    idx = _load_user_index(repo_root, github_login)
    idx["github_login"] = github_login
    if display_name:
        idx["display_name"] = display_name
    elif course_record and course_record.get("display_name"):
        idx["display_name"] = course_record["display_name"]
    idx["updated_at"] = now_iso or utc_now_iso()

    if course_record is not None:
        code = course_record["course_code"]
        exam_p = bool(course_record["exam"]["passed"])
        assign_a = bool(course_record["assignment"]["accepted"])
        idx.setdefault("courses", {})[code] = {
            "course_code": code,
            "course_title": course_record["course_title"],
            "exam_passed": exam_p,
            "best_score_pct": int(course_record["exam"]["best_score_pct"]),
            "assignment_accepted": assign_a,
            "completed": exam_p and assign_a,
            "certificate_id": course_record.get("certificate_id"),
        }

    if new_cert_summary is not None:
        existing_ids = {c["certificate_id"] for c in idx.setdefault("certificates", [])}
        if new_cert_summary["certificate_id"] not in existing_ids:
            idx["certificates"].append(new_cert_summary)

    _write_json(_user_record_dir(repo_root, github_login) / "index.json", idx)
    return idx


def _deterministic_cert_id(code: str, github_login: str, issued_iso: str) -> str:
    year = issued_iso[:4]
    slug = f"{code.lower()}-{github_login.lower()}"
    digest = hashlib.sha256(f"CHU-CERT-V1|{code.upper()}|{github_login.lower()}".encode("utf-8")).hexdigest()[:8]
    return f"chu-{year}-{slug}-{digest}"


def issue_campus_certificate(
    repo_root: Path,
    keypair: IssuerKeyPair,
    *,
    github_login: str,
    display_name: str,
    achievement_code: str,
    achievement_title: str,
    achievement_description: str,
    credential_kind: str,
    ects_reference: int,
    assessment_summary: dict[str, Any],
    now_utc: dt.datetime | None = None,
    status_list_url: str = DEFAULT_STATUS_LIST_URL,
    site_base_url: str = DEFAULT_SITE_BASE_URL,
) -> dict[str, Any]:
    """Issue a signed Open Badges 3.0 VCDM 2.0 JSON credential and vector SVG certificate."""
    clean_login = validate_github_login(github_login)
    clean_name = sanitize_display_name(display_name)
    code_up = achievement_code.strip().upper()
    ts = (
        now_utc.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        if now_utc is not None
        else utc_now_iso()
    )

    cert_id = _deterministic_cert_id(code_up, clean_login, ts)
    cert_json_path = repo_root / "certificates" / f"{cert_id}.json"
    cert_svg_path = repo_root / "certificates" / f"{cert_id}.svg"
    verify_url = f"{site_base_url}/campus/verify/?id={cert_id}"

    # Idempotency check: never duplicate an already-issued certificate
    idx_path = repo_root / "certificates" / "index.json"
    cert_index = (
        json.loads(idx_path.read_text(encoding="utf-8"))
        if idx_path.exists()
        else {"schema_version": 1, "next_status_index": 0, "certificates": {}}
    )
    if cert_id in cert_index.get("certificates", {}) and cert_json_path.exists():
        existing = cert_index["certificates"][cert_id]
        return {
            "certificate_id": cert_id,
            "kind": credential_kind,
            "code": code_up,
            "title": achievement_title,
            "issued_at": existing["issued_at"],
            "status_index": int(existing["status_index"]),
            "json_path": f"certificates/{cert_id}.json",
            "svg_path": f"certificates/{cert_id}.svg",
            "verify_url": verify_url,
            "already_issued": True,
        }

    # Allocate next BitstringStatusList index and ensure signed status.json exists
    status_index = int(cert_index.get("next_status_index", 0))
    rev_list, status_cred = load_or_init_status_list(repo_root, keypair, status_list_url=status_list_url)

    learner_urn = f"urn:uuid:{uuid.uuid5(uuid.NAMESPACE_URL, f'https://github.com/{clean_login.lower()}')}"
    ach_url = (
        f"{site_base_url}/campus/courses/{code_up.lower()}/"
        if credential_kind == "course"
        else f"{site_base_url}/campus/"
    )

    achievement_type_map = {
        "course": "CourseCompletion",
        "year": "AcademicYearCompletion",
        "program": "ProgramCompletion",
        "honors": "HonorsProgramCompletion",
        "endorsement": "TrackEndorsement",
    }

    vc_unsigned: dict[str, Any] = {
        "@context": [VCDM2_CONTEXT, OB3_CONTEXT],
        "id": verify_url,
        "type": ["VerifiableCredential", "OpenBadgeCredential"],
        "name": f"CyberHeaven University Open Curriculum \u2014 {code_up}: {achievement_title}",
        "issuer": {
            "id": keypair.issuer_did,
            "type": ["Profile"],
            "name": "CyberHeaven University (CHU) Open Curriculum",
            "url": f"{site_base_url}/",
        },
        "validFrom": ts,
        "credentialSubject": {
            "id": learner_urn,
            "type": ["AchievementSubject"],
            "name": clean_name,
            "githubLogin": clean_login,
            "certificateId": cert_id,
            "credentialKind": credential_kind,
            "achievement": {
                "id": ach_url,
                "type": ["Achievement"],
                "achievementType": achievement_type_map.get(credential_kind, "Completion"),
                "code": code_up,
                "name": f"{code_up}: {achievement_title}",
                "description": achievement_description,
                "ectsReference": int(ects_reference),
                "criteria": {
                    "narrative": (
                        "Passed the automated Open Campus graded exam (>=70%) and completed the verified "
                        "public GitHub repository assignment deliverables and five-phase report."
                        if credential_kind == "course"
                        else achievement_description
                    )
                },
            },
            "assessmentSummary": assessment_summary,
            "openCampusDisclaimer": MANDATORY_DISCLAIMER,
        },
        "credentialStatus": rev_list.make_status_entry(status_index),
    }

    # Guarantee Python/JS JCS float-free parity before signing
    assert_no_floats(vc_unsigned)
    signed_vc = sign_document(vc_unsigned, keypair, created=ts)
    assert_no_floats(signed_vc)

    # Self-verify against tools/shadow-transcript verifier + status list before persisting
    check_now = _parse_iso_utc(ts) + dt.timedelta(seconds=1)
    v_res = verify_open_badge_vc(
        signed_vc,
        keypair.public_key,
        status_list_cred=status_cred,
        expected_issuer_did=keypair.issuer_did,
        now_utc=check_now,
    )
    if not v_res.valid:
        raise RuntimeError(f"Issued certificate failed self-verification: {v_res.errors}")

    score_label = None
    if credential_kind == "course" and "examScorePercent" in assessment_summary:
        score_label = f"EXAM SCORE: {assessment_summary['examScorePercent']}%  •  ASSIGNMENT VERIFIED"
    elif ects_reference > 0:
        score_label = f"OPEN CURRICULUM REFERENCE LOAD: {ects_reference} ECTS"

    svg_text = render_certificate_svg(
        cert_id=cert_id,
        display_name=clean_name,
        github_login=clean_login,
        achievement_code=code_up,
        achievement_title=achievement_title,
        credential_kind=credential_kind,
        issued_date=ts[:10],
        score_text=score_label,
        verify_url=verify_url,
        brand_dir=repo_root / "docs" / "assets" / "brand",
    )

    _write_json(cert_json_path, signed_vc)
    cert_svg_path.write_text(svg_text, encoding="utf-8")

    cert_index["next_status_index"] = status_index + 1
    cert_index.setdefault("certificates", {})[cert_id] = {
        "certificate_id": cert_id,
        "kind": credential_kind,
        "code": code_up,
        "title": f"{code_up}: {achievement_title}",
        "github_login": clean_login,
        "display_name": clean_name,
        "issued_at": ts,
        "status_index": status_index,
        "revoked": False,
        "verify_url": verify_url,
    }
    _write_json(idx_path, cert_index)

    summary = {
        "certificate_id": cert_id,
        "kind": credential_kind,
        "code": code_up,
        "title": f"{code_up}: {achievement_title}",
        "issued_at": ts,
        "status_index": status_index,
        "json_path": f"certificates/{cert_id}.json",
        "svg_path": f"certificates/{cert_id}.svg",
        "verify_url": verify_url,
    }
    _sync_user_index(repo_root, clean_login, new_cert_summary=summary, display_name=clean_name, now_iso=ts)
    return {**summary, "already_issued": False}


def evaluate_completed_programs(
    completed_courses: set[str],
    program_rules: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    """Return ordered list of program/year rule dicts satisfied by `completed_courses`."""
    completed_up = {c.upper() for c in completed_courses}
    satisfied_codes: set[str] = set()
    satisfied_rules: list[dict[str, Any]] = []

    for rule in program_rules:
        req_courses = {c.upper() for c in (rule.get("required_courses") or [])}
        if not req_courses.issubset(completed_up):
            continue

        req_progs = {p.upper() for p in (rule.get("required_programs") or [])}
        if not req_progs.issubset(satisfied_codes):
            continue

        pools_ok = True
        for pool in rule.get("elective_pools") or []:
            pool_courses = {c.upper() for c in (pool.get("courses") or [])}
            if len(completed_up & pool_courses) < int(pool.get("min_count", 1)):
                pools_ok = False
                break
        if not pools_ok:
            continue

        any_prog = rule.get("any_of_programs")
        if any_prog:
            cand_progs = {p.upper() for p in (any_prog.get("programs") or [])}
            if len(satisfied_codes & cand_progs) < int(any_prog.get("min_count", 1)):
                continue

        satisfied_codes.add(str(rule["code"]).upper())
        satisfied_rules.append(rule)

    return satisfied_rules


def _maybe_issue_course_and_program_certs(
    repo_root: Path,
    keypair: IssuerKeyPair | None,
    registry: dict[str, dict[str, Any]],
    record: dict[str, Any],
    *,
    now_utc: dt.datetime,
) -> list[dict[str, Any]]:
    """Auto-issue course certificate and any newly completed year/program certs when eligible."""
    if keypair is None:
        return []
    if not (record["exam"]["passed"] and record["assignment"]["accepted"]):
        return []

    github_login = record["github_login"]
    user_idx = _load_user_index(repo_root, github_login)
    display_name = record.get("display_name") or user_idx.get("display_name") or github_login
    code = record["course_code"]
    course_meta = registry[code]
    ects_ref = int(course_meta.get("ects", 0))

    issued_now: list[dict[str, Any]] = []
    if not record.get("certificate_id"):
        cert_info = issue_campus_certificate(
            repo_root,
            keypair,
            github_login=github_login,
            display_name=display_name,
            achievement_code=code,
            achievement_title=str(course_meta["title"]),
            achievement_description=(
                f"Completed CyberHeaven University Open Curriculum course {code} ({course_meta['title']})."
            ),
            credential_kind="course",
            ects_reference=ects_ref,
            assessment_summary={
                "examScorePercent": int(record["exam"]["best_score_pct"]),
                "passMarkPercent": int(record["exam"]["pass_mark_pct"]),
                "assignmentRepo": str(record["assignment"]["repo_url"] or ""),
                "assignmentCommit": str(record["assignment"]["repo_commit_sha"] or ""),
            },
            now_utc=now_utc,
        )
        record["certificate_id"] = cert_info["certificate_id"]
        _write_json(_user_record_dir(repo_root, github_login) / f"{code.lower()}.json", record)
        _sync_user_index(repo_root, github_login, course_record=record, display_name=display_name)
        if not cert_info["already_issued"]:
            issued_now.append(cert_info)

    # Refresh user index and check year / full-program / 4+1 Honors milestones
    refreshed_idx = _load_user_index(repo_root, github_login)
    completed_courses = {
        c_code
        for c_code, c_info in (refreshed_idx.get("courses") or {}).items()
        if c_info.get("completed")
    }
    already_issued_codes = {
        str(c.get("code", "")).upper() for c in (refreshed_idx.get("certificates") or [])
    }

    for rule in evaluate_completed_programs(completed_courses, load_program_rules(repo_root)):
        pcode = str(rule["code"]).upper()
        if pcode in already_issued_codes:
            continue
        pcert = issue_campus_certificate(
            repo_root,
            keypair,
            github_login=github_login,
            display_name=display_name,
            achievement_code=pcode,
            achievement_title=str(rule["title"]),
            achievement_description=str(rule["description"]),
            credential_kind=str(rule.get("kind", "program")),
            ects_reference=int(rule.get("ects_reference", 0)),
            assessment_summary={
                "completedCourseCount": len(completed_courses),
                "completedCourses": sorted(completed_courses),
            },
            now_utc=now_utc,
        )
        if not pcert["already_issued"]:
            issued_now.append(pcert)
            already_issued_codes.add(pcode)

    return issued_now


def grade_exam_submission(
    repo_root: Path,
    *,
    github_login: str,
    course_code: str,
    full_name: str,
    answers_raw: str,
    consent_checked: bool,
    keys_payload: dict[str, Any],
    issue_number: int = 0,
    keypair: IssuerKeyPair | None = None,
    now_utc: dt.datetime | None = None,
) -> dict[str, Any]:
    """Grade a single exam submission, enforce 3/24h attempt limit, update records, and auto-issue certs."""
    now = now_utc or dt.datetime.now(dt.timezone.utc)
    now_iso = now.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    clean_login = validate_github_login(github_login)

    if not consent_checked:
        return {
            "status": "rejected",
            "reason": "Public verification consent checkbox is required before grading.",
            "passed": False,
        }

    try:
        clean_name = sanitize_display_name(full_name)
    except ValueError as exc:
        return {"status": "rejected", "reason": str(exc), "passed": False}

    registry = load_registry_courses(repo_root)
    code_up = course_code.strip().upper()
    if code_up not in registry:
        return {
            "status": "rejected",
            "reason": f"Unknown course code '{code_up}'. Must match a canonical CHU v1.1 code in registry/courses.yaml.",
            "passed": False,
        }

    course_keys = (keys_payload.get("courses") or {}).get(code_up)
    if not course_keys:
        return {
            "status": "rejected",
            "reason": f"No exam key configured yet for course '{code_up}'.",
            "passed": False,
        }

    record = _load_course_record(repo_root, clean_login, code_up, str(registry[code_up]["title"]))

    # Enforce strict 3 attempts per course per user per rolling 24-hour window
    window_start = now - dt.timedelta(hours=24)
    recent_attempts = [
        a
        for a in record["exam"].get("attempts", [])
        if _parse_iso_utc(a["timestamp"]) > window_start
    ]
    if len(recent_attempts) >= MAX_ATTEMPTS_PER_24H:
        oldest_ts = min(_parse_iso_utc(a["timestamp"]) for a in recent_attempts)
        retry_after = (oldest_ts + dt.timedelta(hours=24)).replace(microsecond=0).isoformat().replace("+00:00", "Z")
        return {
            "status": "rate_limited",
            "reason": (
                f"Rate limit exceeded: maximum {MAX_ATTEMPTS_PER_24H} exam attempts per course in 24 hours. "
                f"Next attempt available after {retry_after}."
            ),
            "retry_after": retry_after,
            "passed": False,
        }

    submitted = parse_answers_string(answers_raw)
    exam_spec = course_keys["exam"]
    items = list(exam_spec.get("items") or [])
    if not items:
        return {"status": "rejected", "reason": f"Empty exam item bank for '{code_up}'.", "passed": False}

    pass_mark = float(exam_spec.get("pass_mark", 0.7))
    pass_mark_pct = int(round(pass_mark * 100))

    correct = 0
    for item in items:
        item_id = str(item["id"])
        raw_val = submitted.get(item_id)
        if raw_val is None:
            continue
        item_type = str(item["type"])
        if item_type == "mcq":
            try:
                if int(raw_val) == int(item["answer"]):
                    correct += 1
            except ValueError:
                pass
        elif item_type == "numeric":
            try:
                val_f = float(raw_val)
                if not math.isfinite(val_f):
                    continue
                val_d = Decimal(raw_val.strip())
                ans_d = Decimal(str(item["answer"]))
                tol_d = Decimal(str(item["tolerance"]))
                if abs(val_d - ans_d) <= tol_d:
                    correct += 1
            except (ValueError, InvalidOperation):
                pass

    total = len(items)
    score_pct = int(round((100 * correct) / total))
    passed = (correct / total) >= (pass_mark - 1e-12)

    attempt = {
        "timestamp": now_iso,
        "issue_number": int(issue_number),
        "correct": correct,
        "total": total,
        "score_pct": score_pct,
        "passed": passed,
    }
    record["display_name"] = clean_name
    record["consent_public_record"] = True
    record["exam"]["pass_mark_pct"] = pass_mark_pct
    record["exam"].setdefault("attempts", []).append(attempt)
    if score_pct > int(record["exam"].get("best_score_pct", 0)):
        record["exam"]["best_score_pct"] = score_pct
    if passed and not record["exam"]["passed"]:
        record["exam"]["passed"] = True
        record["exam"]["passed_at"] = now_iso

    _write_json(_user_record_dir(repo_root, clean_login) / f"{code_up.lower()}.json", record)
    _sync_user_index(repo_root, clean_login, course_record=record, display_name=clean_name, now_iso=now_iso)

    issued_certs = _maybe_issue_course_and_program_certs(
        repo_root, keypair, registry, record, now_utc=now
    )

    return {
        "status": "graded",
        "course_code": code_up,
        "correct": correct,
        "total": total,
        "score_pct": score_pct,
        "pass_mark_pct": pass_mark_pct,
        "passed": passed,
        "attempts_used_24h": len(recent_attempts) + 1,
        "assignment_accepted": bool(record["assignment"]["accepted"]),
        "issued_certificates": issued_certs,
    }


def grade_assignment_submission(
    repo_root: Path,
    *,
    github_login: str,
    course_code: str,
    repo_url: str,
    consent_checked: bool,
    keys_payload: dict[str, Any],
    github_token: str = "",
    full_name: str = "",
    issue_number: int = 0,
    keypair: IssuerKeyPair | None = None,
    http_get: HttpGetFn | None = None,
    now_utc: dt.datetime | None = None,
) -> dict[str, Any]:
    """Verify learner assignment repo via GitHub API, record acceptance, and auto-issue certs."""
    now = now_utc or dt.datetime.now(dt.timezone.utc)
    now_iso = now.astimezone(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")
    clean_login = validate_github_login(github_login)

    if not consent_checked:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": "Public verification consent checkbox is required before accepting assignments.",
        }

    registry = load_registry_courses(repo_root)
    code_up = course_code.strip().upper()
    if code_up not in registry:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"Unknown course code '{code_up}'. Must match a canonical CHU v1.1 code in registry/courses.yaml.",
        }

    course_keys = (keys_payload.get("courses") or {}).get(code_up)
    if not course_keys:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"No assignment rubric configured yet for course '{code_up}'.",
        }

    m = GITHUB_REPO_URL_RE.match(repo_url.strip())
    if not m:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": "Repository URL must be a valid public GitHub repository URL: https://github.com/<owner>/<repo>",
        }
    repo_owner, repo_name = m.group(1), m.group(2)
    if repo_owner.lower() != clean_login.lower():
        return {
            "status": "rejected",
            "accepted": False,
            "reason": (
                f"Repository ownership check failed: repository owner '{repo_owner}' "
                f"must match issue author '{clean_login}'."
            ),
        }

    fetcher = http_get or _default_http_get
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "chu-open-campus-bot",
    }
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"

    # 1. Check repository exists and is public
    st_repo, repo_meta = fetcher(f"https://api.github.com/repos/{repo_owner}/{repo_name}", headers)
    if st_repo != 200 or not isinstance(repo_meta, dict):
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"Could not access repository https://github.com/{repo_owner}/{repo_name} (HTTP {st_repo}). Ensure it is public.",
        }
    if repo_meta.get("private") is True:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": "Submitted repository is private. Assignment repositories must be public.",
        }
    default_branch = str(repo_meta.get("default_branch") or "main")

    # 2. Fetch repository file tree and verify required deliverables
    st_tree, tree_data = fetcher(
        f"https://api.github.com/repos/{repo_owner}/{repo_name}/git/trees/{default_branch}?recursive=1",
        headers,
    )
    if st_tree != 200 or not isinstance(tree_data, dict):
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"Could not inspect repository file tree on branch '{default_branch}' (HTTP {st_tree}).",
        }
    commit_sha = str(tree_data.get("sha") or "")
    tree_paths = {
        str(node.get("path", "")): str(node.get("type", ""))
        for node in (tree_data.get("tree") or [])
        if isinstance(node, dict)
    }
    tree_paths_lower = {p.lower(): p for p in tree_paths}

    assign_spec = course_keys["assignment"]
    deliverables = list(assign_spec.get("deliverables") or ["README.md", "report.md"])
    missing_deliverables: list[str] = []
    for req_file in deliverables:
        req_norm = req_file.strip().lstrip("./")
        if req_norm not in tree_paths and req_norm.lower() not in tree_paths_lower:
            missing_deliverables.append(req_norm)

    if missing_deliverables:
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"Missing required deliverable(s): {', '.join(missing_deliverables)}",
        }

    # 3. Fetch report.md and check 5-phase headings + minimum prose word count
    report_path = tree_paths_lower.get("report.md", "report.md")
    st_rep, rep_data = fetcher(
        f"https://api.github.com/repos/{repo_owner}/{repo_name}/contents/{report_path}",
        headers,
    )
    if st_rep != 200 or not isinstance(rep_data, dict):
        return {
            "status": "rejected",
            "accepted": False,
            "reason": f"Could not fetch '{report_path}' from repository (HTTP {st_rep}).",
        }

    if rep_data.get("encoding") == "base64" and isinstance(rep_data.get("content"), str):
        report_text = base64.b64decode(rep_data["content"]).decode("utf-8", errors="replace")
    else:
        report_text = str(rep_data.get("content") or "")

    required_headings = list(
        assign_spec.get("report_headings")
        or ["## Build", "## Prove", "## Break", "## Defend", "## Litigate"]
    )
    missing_headings = [
        h
        for h in required_headings
        if not re.search(rf"(?im)^{re.escape(h.strip())}\b", _strip_fenced_blocks(report_text))
    ]
    min_words = int(assign_spec.get("min_report_words", 500))
    word_count = _count_prose_words(report_text)

    if missing_headings or word_count < min_words:
        problems: list[str] = []
        if missing_headings:
            problems.append(f"missing required headings: {', '.join(missing_headings)}")
        if word_count < min_words:
            problems.append(f"report prose word count {word_count} < required minimum {min_words}")
        return {
            "status": "rejected",
            "accepted": False,
            "reason": "Assignment report check failed: " + "; ".join(problems),
            "report_words": word_count,
            "missing_headings": missing_headings,
        }

    # Accepted! Persist record and issue certificates if exam already passed
    record = _load_course_record(repo_root, clean_login, code_up, str(registry[code_up]["title"]))
    if full_name.strip():
        try:
            record["display_name"] = sanitize_display_name(full_name)
        except ValueError:
            pass
    record["consent_public_record"] = True
    record["assignment"] = {
        "accepted": True,
        "repo_url": f"https://github.com/{repo_owner}/{repo_name}",
        "repo_commit_sha": commit_sha,
        "report_words": word_count,
        "accepted_at": now_iso,
        "issue_number": int(issue_number),
    }

    _write_json(_user_record_dir(repo_root, clean_login) / f"{code_up.lower()}.json", record)
    _sync_user_index(
        repo_root,
        clean_login,
        course_record=record,
        display_name=record.get("display_name") or None,
        now_iso=now_iso,
    )

    issued_certs = _maybe_issue_course_and_program_certs(
        repo_root, keypair, registry, record, now_utc=now
    )

    return {
        "status": "accepted",
        "accepted": True,
        "course_code": code_up,
        "repo_url": f"https://github.com/{repo_owner}/{repo_name}",
        "repo_commit_sha": commit_sha,
        "report_words": word_count,
        "exam_passed": bool(record["exam"]["passed"]),
        "issued_certificates": issued_certs,
    }


def _format_certs_markdown(certs: list[dict[str, Any]]) -> str:
    if not certs:
        return ""
    lines = ["", "### Verifiable Certificate(s) Issued"]
    for c in certs:
        raw_svg = f"{DEFAULT_RAW_BASE_URL}/{c['svg_path']}"
        raw_json = f"{DEFAULT_RAW_BASE_URL}/{c['json_path']}"
        lines.append(
            f"- **{c['title']}** (`{c['certificate_id']}`)\n"
            f"  - Verify online & print PDF: {c['verify_url']}\n"
            f"  - Signed VC JSON: {raw_json}\n"
            f"  - Printable SVG: {raw_svg}"
        )
    lines.append(f"\n> *{MANDATORY_DISCLAIMER}*")
    return "\n".join(lines)


def handle_github_issue_event(
    repo_root: Path,
    *,
    repo_slug: str,
    issue_number: int,
    issue_author: str,
    issue_body: str,
    labels: list[str],
    github_token: str,
    keys_passphrase: str,
    signing_key_material: str,
    http_get: HttpGetFn | None = None,
    http_request: HttpPostFn | None = None,
    now_utc: dt.datetime | None = None,
) -> dict[str, Any]:
    """Process a GitHub Issue event, comment feedback, and close the issue."""
    label_set = {lb.lower() for lb in labels}
    if not (label_set & {"exam-submission", "assignment-submission", "campus-revoke"}):
        return {"status": "ignored", "reason": "No Open Campus workflow label present"}

    fields = parse_issue_form(issue_body)
    keypair = load_signing_keypair(signing_key_material) if signing_key_material.strip() else None

    if "campus-revoke" in label_set:
        if not verify_admin_permission(repo_slug, issue_author, github_token, http_get=http_get):
            result: dict[str, Any] = {
                "status": "rejected",
                "reason": f"User `@{issue_author}` is not authorized to revoke certificates (ADMIN/MAINTAIN required).",
            }
            comment = f"### Revocation Rejected\n\n{result['reason']}"
        elif keypair is None:
            result = {"status": "rejected", "reason": "Signing key is not configured on this repository."}
            comment = f"### Revocation Failed\n\n{result['reason']}"
        else:
            try:
                rev_res = revoke_certificate(
                    repo_root,
                    fields["certificate_id"],
                    keypair,
                    reason=fields["reason"] or "Administrative revocation",
                    revoked_by=issue_author,
                )
                result = {"status": "revoked", **rev_res}
                comment = (
                    f"### Certificate Revoked\n\n"
                    f"- **Certificate ID:** `{rev_res['certificate_id']}`\n"
                    f"- **BitstringStatusList Index:** `{rev_res['status_index']}`\n"
                    f"- **Revoked By:** `@{rev_res['revoked_by']}`\n"
                    f"- **Reason:** {rev_res['reason']}\n\n"
                    "`certificates/status.json` has been updated and re-signed."
                )
            except Exception as exc:
                result = {"status": "rejected", "reason": str(exc)}
                comment = f"### Revocation Failed\n\n{exc}"
    elif "exam-submission" in label_set:
        keys_payload = decrypt_file(repo_root / "assessments" / "keys.enc", keys_passphrase)
        result = grade_exam_submission(
            repo_root,
            github_login=issue_author,
            course_code=fields["course_code"],
            full_name=fields["full_name"],
            answers_raw=fields["answers"],
            consent_checked=has_valid_consent(fields["consent"]),
            keys_payload=keys_payload,
            issue_number=issue_number,
            keypair=keypair,
            now_utc=now_utc,
        )
        if result["status"] == "graded":
            verdict = "PASSED" if result["passed"] else "NOT PASSED"
            next_step = (
                "Both exam and assignment are complete!"
                if result["passed"] and result["assignment_accepted"]
                else (
                    "Next step: submit your public GitHub lab repository via the Assignment Submission form to unlock your certificate."
                    if result["passed"]
                    else f"Passing threshold is `{result['pass_mark_pct']}%`. You have used `{result['attempts_used_24h']}/{MAX_ATTEMPTS_PER_24H}` attempts in the last 24 hours."
                )
            )
            comment = (
                f"### Open Campus Exam Result — `{result['course_code']}`: **{verdict}**\n\n"
                f"- **Score:** `{result['correct']} / {result['total']}` (`{result['score_pct']}%`; pass mark `{result['pass_mark_pct']}%`)\n"
                f"- **Learner:** `@{issue_author}`\n"
                f"- **Status:** {next_step}"
                f"{_format_certs_markdown(result['issued_certificates'])}"
            )
        else:
            comment = f"### Exam Submission Not Graded\n\n{result['reason']}"
    else:
        keys_payload = decrypt_file(repo_root / "assessments" / "keys.enc", keys_passphrase)
        result = grade_assignment_submission(
            repo_root,
            github_login=issue_author,
            course_code=fields["course_code"],
            repo_url=fields["repo_url"],
            consent_checked=has_valid_consent(fields["consent"]),
            keys_payload=keys_payload,
            github_token=github_token,
            full_name=fields["full_name"],
            issue_number=issue_number,
            keypair=keypair,
            http_get=http_get,
            now_utc=now_utc,
        )
        if result["status"] == "accepted":
            next_step = (
                "Both assignment and exam are complete!"
                if result["exam_passed"]
                else "Next step: pass the course graded exam (`>=70%`) to automatically unlock your verifiable certificate."
            )
            comment = (
                f"### Open Campus Assignment Accepted — `{result['course_code']}`\n\n"
                f"- **Repository:** {result['repo_url']} (`{result['repo_commit_sha'][:12]}`)\n"
                f"- **Report Prose Words:** `{result['report_words']}` (all 5 required headings verified)\n"
                f"- **Status:** {next_step}"
                f"{_format_certs_markdown(result['issued_certificates'])}"
            )
        else:
            comment = f"### Assignment Submission Rejected\n\n{result['reason']}"

    if repo_slug and issue_number and github_token:
        poster = http_request or _default_http_request
        headers = {
            "Authorization": f"Bearer {github_token}",
            "Accept": "application/vnd.github+json",
            "User-Agent": "chu-open-campus-bot",
        }
        poster(
            f"https://api.github.com/repos/{repo_slug}/issues/{issue_number}/comments",
            headers,
            {"body": comment},
            "POST",
        )
        poster(
            f"https://api.github.com/repos/{repo_slug}/issues/{issue_number}",
            headers,
            {"state": "closed"},
            "PATCH",
        )

    return {**result, "comment": comment}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CHU Open Campus automated issue grader.")
    parser.add_argument("--github-actions", action="store_true", help="Read GitHub Actions env vars and process issue.")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    args = parser.parse_args(argv)

    if not args.github_actions:
        parser.print_help()
        return 0

    labels_raw = os.environ.get("ISSUE_LABELS_JSON", "[]")
    try:
        labels = json.loads(labels_raw)
        if not isinstance(labels, list):
            labels = []
    except Exception:
        labels = []

    res = handle_github_issue_event(
        args.repo_root,
        repo_slug=os.environ.get("GITHUB_REPOSITORY", ""),
        issue_number=int(os.environ.get("ISSUE_NUMBER", "0") or "0"),
        issue_author=os.environ.get("ISSUE_AUTHOR", ""),
        issue_body=os.environ.get("ISSUE_BODY", ""),
        labels=[str(x) for x in labels],
        github_token=os.environ.get("GITHUB_TOKEN", ""),
        keys_passphrase=os.environ.get("CHU_KEYS_PASSPHRASE") or os.environ.get("CHU_EXAM_KEY", ""),
        signing_key_material=os.environ.get("CHU_SIGNING_KEY", ""),
    )
    print(f"Processed issue: status={res.get('status')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
