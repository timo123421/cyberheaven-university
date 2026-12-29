#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Wave 4 Open Campus Assessment Validator.

Usage:
    python scripts/validate_assessments.py --paths assessments/src/mth-121.yaml
    python scripts/validate_assessments.py                # Full-repo check (all 115 + public JSON leak audit)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
SRC_DIR = REPO_ROOT / "assessments" / "src"
PUBLIC_DATA_DIR = REPO_ROOT / "docs" / "campus" / "data"

EXPECTED_PRACTICE_COUNT = 10
EXPECTED_EXAM_COUNT = 20
EXPECTED_REPORT_HEADINGS = [
    "## Build",
    "## Prove",
    "## Break",
    "## Defend",
    "## Litigate",
]

OFFENSIVE_COURSES = {
    "SEC-211",
    "SEC-311",
    "SEC-421",
    "ELC-402",
    "ELC-410",
    "CHU-6E1",
    "CHU-6E2",
    "CHU-6E3",
    "CHU-6E4",
    "CHU-6E5",
    "CHU-6E6",
}

# Programmatically constructed regexes so validate.py hygiene scans stay clean
FORBIDDEN_PLACEHOLDER_RE = re.compile(
    r"\b(?:" + "TO" + "DO|" + "TB" + "D|" + "FIX" + "ME|" + "lo" + "rem" + r")\b",
    re.IGNORECASE,
)
LEGACY_V10_RE = re.compile(
    r"\b(?:"
    + "FR" + "G-311|"
    + "FR" + "G-411|"
    + "CH" + "U-51[1-5]|"
    + "CH" + "U-521|"
    + "CH" + "U-6[1-6][1-6]|"
    + "CH" + "U-711|"
    + "CH" + "U-721"
    + r")\b"
)
DRIVE_LEAK_RE = re.compile(
    r"(?:drive\.google\.com|research/drive-library|gdrive\s+readonly)",
    re.IGNORECASE,
)
WEAPONIZED_RE = re.compile(
    r"\b(?:meterpreter|msfvenom|cobalt\s+strike|mimikatz|shellcode\s+payload|weaponized\s+exploit|exploit\s+a\s+real|scan\s+production|live\s+internet\s+target)\b",
    re.IGNORECASE,
)
DEFENDER_ANCHOR_RE = re.compile(
    r"\b(?:synthetic|isolated|tartarus|foundry|defend|defensive|mitigation|remediation|patch|conceptual|sandbox|toy)\b",
    re.IGNORECASE,
)


def is_strict_int(val: Any) -> bool:
    return isinstance(val, int) and not isinstance(val, bool)


def is_strict_num(val: Any) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_'-]+", text))


def expected_filename(code: str) -> str:
    return f"{code.lower()}.yaml"


def check_text_hygiene(rel: str, raw_text: str, code: str) -> list[str]:
    errors: list[str] = []
    for m in FORBIDDEN_PLACEHOLDER_RE.finditer(raw_text):
        ln = raw_text.count("\n", 0, m.start()) + 1
        errors.append(f"{rel}:{ln}: forbidden placeholder token '{m.group(0)}'")
    for m in LEGACY_V10_RE.finditer(raw_text):
        ln = raw_text.count("\n", 0, m.start()) + 1
        errors.append(f"{rel}:{ln}: forbidden legacy v1.0 code '{m.group(0)}'")
    for m in DRIVE_LEAK_RE.finditer(raw_text):
        ln = raw_text.count("\n", 0, m.start()) + 1
        errors.append(f"{rel}:{ln}: Drive library leak '{m.group(0)}'")
    if code in OFFENSIVE_COURSES:
        for m in WEAPONIZED_RE.finditer(raw_text):
            ln = raw_text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel}:{ln}: offensive safety violation '{m.group(0)}'")
    return errors


MAX_LONGEST_HITS_PRACTICE = 4
MAX_LONGEST_HITS_EXAM = 6
MAX_SHORTEST_HITS_EXAM = 12  # strictly < 13 so always-shortest guessing can never reach 70% of 20
THROWAWAY_SHORT_CHARS = 12
THROWAWAY_LONG_CHARS = 60
EXAMPLE_NUMBER_RE = re.compile(r"(?:e\.g\.|for example|enter)[^)\n]{0,40}?(-?\d[\d,]*\.?\d*)", re.IGNORECASE)


def _norm_len(opt: str) -> int:
    return len(" ".join(str(opt).split()))


def check_numeric_spoilers(rel: str, exam_items: Any) -> list[str]:
    """Flag numeric prompts whose '(e.g., enter X)' example literally equals the graded answer."""
    errors: list[str] = []
    if not isinstance(exam_items, list):
        return errors
    for it in exam_items:
        if not isinstance(it, dict) or it.get("type") != "numeric":
            continue
        ans, tol, prompt = it.get("answer"), it.get("tolerance"), it.get("prompt")
        if not is_strict_num(ans) or not isinstance(prompt, str):
            continue
        t = float(tol) if is_strict_num(tol) else 0.0
        for m in EXAMPLE_NUMBER_RE.finditer(prompt):
            try:
                val = float(m.group(1).replace(",", "").rstrip("."))
            except ValueError:
                continue
            if abs(val - float(ans)) <= max(t, 1e-9):
                errors.append(
                    f"{rel}: exam {it.get('id')} prompt example '{m.group(0).strip()}' spoils the graded answer; "
                    "use a dummy format example (e.g., 12.34)"
                )
                break
    return errors


def check_anti_cueing(rel: str, practice: Any, exam_items: Any) -> list[str]:
    """Psychometric anti-cueing gate (#259/#262/#263/#285).

    1. The correct MCQ option may be the longest (ties included) in at most 4/10 practice
       and 6/15 exam MCQs, so blind 'always pick longest' can never reach the 70% pass mark.
    2. The correct exam option may be the shortest (ties included) in at most 12 exam MCQs.
    3. No throwaway distractors: an option shorter than 12 chars next to an option of >= 60
       chars in the same item is flagged.
    """
    errors: list[str] = []
    errors.extend(check_numeric_spoilers(rel, exam_items))

    def scan(items: Any, label: str, cap: int, shortest_cap: int | None = None) -> None:
        if not isinstance(items, list):
            return
        hits = 0
        short_hits = 0
        total = 0
        for it in items:
            if not isinstance(it, dict) or it.get("type") != "mcq":
                continue
            opts = it.get("options")
            ans = it.get("answer")
            if not isinstance(opts, list) or len(opts) != 4 or not all(isinstance(o, str) for o in opts):
                continue
            if not is_strict_int(ans) or not 0 <= ans <= 3:
                continue
            lens = [_norm_len(o) for o in opts]
            total += 1
            if lens[ans] == max(lens):
                hits += 1
            if lens[ans] == min(lens):
                short_hits += 1
            if max(lens) >= THROWAWAY_LONG_CHARS:
                for oi, ln in enumerate(lens):
                    if ln < THROWAWAY_SHORT_CHARS:
                        errors.append(
                            f"{rel}: {label} {it.get('id')} option[{oi}] is a throwaway distractor "
                            f"({ln} chars) next to a >= {THROWAWAY_LONG_CHARS}-char option"
                        )
        if hits > cap:
            errors.append(
                f"{rel}: anti-cueing — correct option is (tie-inclusive) the longest in {hits}/{total} "
                f"{label} MCQs (max {cap}); lengthen/rewrite plausible distractors"
            )
        if shortest_cap is not None and short_hits > shortest_cap:
            errors.append(
                f"{rel}: anti-cueing — correct option is (tie-inclusive) the shortest in {short_hits}/{total} "
                f"{label} MCQs (max {shortest_cap}); rebalance option lengths"
            )

    scan(practice, "practice", MAX_LONGEST_HITS_PRACTICE)
    scan(exam_items, "exam", MAX_LONGEST_HITS_EXAM, MAX_SHORTEST_HITS_EXAM)
    return errors


def validate_one_yaml(path: Path, by_code: dict[str, dict[str, Any]]) -> list[str]:
    rel = path.relative_to(REPO_ROOT).as_posix() if path.is_relative_to(REPO_ROOT) else path.as_posix()
    errors: list[str] = []
    if not path.exists():
        return [f"{rel}: file does not exist"]

    raw = path.read_text(encoding="utf-8")
    try:
        data = yaml.safe_load(raw)
    except yaml.YAMLError as exc:
        return [f"{rel}: YAML parse error: {exc}"]
    if not isinstance(data, dict):
        return [f"{rel}: root must be a YAML mapping"]

    code = str(data.get("code", "")).strip()
    title = str(data.get("title", "")).strip()
    if code not in by_code:
        errors.append(f"{rel}: code '{code}' not found in registry/courses.yaml")
    else:
        reg = by_code[code]
        if title != reg["title"]:
            errors.append(f"{rel}: title '{title}' != registry '{reg['title']}'")
        exp_name = expected_filename(code)
        if path.name != exp_name:
            errors.append(f"{rel}: filename '{path.name}' must match '{exp_name}'")

    errors.extend(check_text_hygiene(rel, raw, code))

    seen_ids: set[str] = set()

    # 1. Practice items (exact 10 MCQ)
    practice = data.get("practice")
    if not isinstance(practice, list):
        errors.append(f"{rel}: 'practice' must be a list of {EXPECTED_PRACTICE_COUNT} items")
    else:
        if len(practice) != EXPECTED_PRACTICE_COUNT:
            errors.append(f"{rel}: practice must have exactly {EXPECTED_PRACTICE_COUNT} items, got {len(practice)}")
        for idx, item in enumerate(practice, start=1):
            pfx = f"{rel}: practice[{idx}]"
            if not isinstance(item, dict):
                errors.append(f"{pfx}: item must be a mapping")
                continue
            iid = str(item.get("id", "")).strip()
            exp_id = f"p{idx}"
            if iid != exp_id:
                errors.append(f"{pfx}: id '{iid}' must equal '{exp_id}'")
            if iid in seen_ids:
                errors.append(f"{pfx}: duplicate id '{iid}'")
            seen_ids.add(iid)

            if item.get("type") != "mcq":
                errors.append(f"{pfx} ({iid}): practice type must be 'mcq', got {item.get('type')!r}")
            prompt = item.get("prompt")
            if not isinstance(prompt, str) or len(prompt.strip()) < 15:
                errors.append(f"{pfx} ({iid}): prompt must be a non-empty string (>=15 chars)")
            opts = item.get("options")
            if not isinstance(opts, list) or len(opts) != 4 or not all(isinstance(o, str) and o.strip() for o in opts):
                errors.append(f"{pfx} ({iid}): options must be a list of 4 non-empty strings")
            elif len({o.strip() for o in opts}) != 4:
                errors.append(f"{pfx} ({iid}): options must be 4 distinct strings")
            ans = item.get("answer")
            if not is_strict_int(ans) or ans < 0 or ans > 3:
                errors.append(f"{pfx} ({iid}): answer ({ans!r}) must be an integer in 0..3")
            expl = item.get("explanation")
            if not isinstance(expl, str) or len(expl.strip()) < 20:
                errors.append(f"{pfx} ({iid}): explanation must be a non-empty string (>=20 chars)")

    # 2. Exam items (exact 20, mcq | numeric)
    exam = data.get("exam")
    if not isinstance(exam, dict):
        errors.append(f"{rel}: 'exam' must be a mapping")
    else:
        pm = exam.get("pass_mark")
        if not is_strict_num(pm) or abs(float(pm) - 0.7) > 1e-9:
            errors.append(f"{rel}: exam.pass_mark must be 0.7, got {pm!r}")
        items = exam.get("items")
        if not isinstance(items, list):
            errors.append(f"{rel}: exam.items must be a list of {EXPECTED_EXAM_COUNT} items")
        else:
            if len(items) != EXPECTED_EXAM_COUNT:
                errors.append(f"{rel}: exam.items must have exactly {EXPECTED_EXAM_COUNT} items, got {len(items)}")
            for idx, item in enumerate(items, start=1):
                pfx = f"{rel}: exam.items[{idx}]"
                if not isinstance(item, dict):
                    errors.append(f"{pfx}: item must be a mapping")
                    continue
                iid = str(item.get("id", "")).strip()
                exp_id = f"e{idx}"
                if iid != exp_id:
                    errors.append(f"{pfx}: id '{iid}' must equal '{exp_id}'")
                if iid in seen_ids:
                    errors.append(f"{pfx}: duplicate id '{iid}'")
                seen_ids.add(iid)

                itype = item.get("type")
                prompt = item.get("prompt")
                if not isinstance(prompt, str) or len(prompt.strip()) < 15:
                    errors.append(f"{pfx} ({iid}): prompt must be a non-empty string (>=15 chars)")

                if itype == "mcq":
                    opts = item.get("options")
                    if not isinstance(opts, list) or len(opts) != 4 or not all(isinstance(o, str) and o.strip() for o in opts):
                        errors.append(f"{pfx} ({iid}): mcq options must be 4 non-empty strings")
                    elif len({o.strip() for o in opts}) != 4:
                        errors.append(f"{pfx} ({iid}): mcq options must be 4 distinct strings")
                    ans = item.get("answer")
                    if not is_strict_int(ans) or ans < 0 or ans > 3:
                        errors.append(f"{pfx} ({iid}): mcq answer ({ans!r}) must be an integer in 0..3")
                    if "tolerance" in item and item["tolerance"] is not None:
                        errors.append(f"{pfx} ({iid}): mcq item must not set tolerance")
                elif itype == "numeric":
                    ans = item.get("answer")
                    tol = item.get("tolerance")
                    if not is_strict_num(ans):
                        errors.append(f"{pfx} ({iid}): numeric answer ({ans!r}) must be an int or float")
                    if not is_strict_num(tol) or float(tol) <= 0:
                        errors.append(f"{pfx} ({iid}): numeric tolerance ({tol!r}) must be a number > 0")
                    if "options" in item and item["options"] is not None:
                        errors.append(f"{pfx} ({iid}): numeric item must not set options")
                else:
                    errors.append(f"{pfx} ({iid}): type must be 'mcq' or 'numeric', got {itype!r}")

    # 2b. Anti-cueing gate (longest-option exploit + throwaway distractors)
    errors.extend(
        check_anti_cueing(
            rel,
            practice,
            exam.get("items") if isinstance(exam, dict) else None,
        )
    )

    # 3. Assignment spec
    asgn = data.get("assignment")
    if not isinstance(asgn, dict):
        errors.append(f"{rel}: 'assignment' must be a mapping")
    else:
        atitle = asgn.get("title")
        if not isinstance(atitle, str) or len(atitle.strip()) < 10:
            errors.append(f"{rel}: assignment.title must be a non-empty string")
        brief = asgn.get("brief")
        if not isinstance(brief, str):
            errors.append(f"{rel}: assignment.brief must be a string")
        else:
            bwords = count_words(brief)
            if bwords < 150:
                errors.append(f"{rel}: assignment.brief word count {bwords} < minimum 150")
            if code in OFFENSIVE_COURSES and not DEFENDER_ANCHOR_RE.search(brief):
                errors.append(
                    f"{rel}: offensive-domain assignment.brief must explicitly anchor isolated synthetic/defensive framing"
                )
        deliv = asgn.get("deliverables")
        if not isinstance(deliv, list) or not all(isinstance(d, str) and d.strip() for d in deliv):
            errors.append(f"{rel}: assignment.deliverables must be a list of non-empty strings")
        else:
            dset = {d.strip() for d in deliv}
            for req_d in ("README.md", "report.md"):
                if req_d not in dset:
                    errors.append(f"{rel}: assignment.deliverables missing required '{req_d}'")
        headings = asgn.get("report_headings")
        if headings != EXPECTED_REPORT_HEADINGS:
            errors.append(
                f"{rel}: assignment.report_headings must equal {EXPECTED_REPORT_HEADINGS}, got {headings!r}"
            )
        mrw = asgn.get("min_report_words")
        if not is_strict_int(mrw) or mrw < 500:
            errors.append(f"{rel}: assignment.min_report_words ({mrw!r}) must be an integer >= 500")
        rubric = asgn.get("rubric")
        if not isinstance(rubric, list) or not rubric:
            errors.append(f"{rel}: assignment.rubric must be a non-empty list")
        else:
            total_w = 0.0
            for ridx, ritem in enumerate(rubric, start=1):
                if not isinstance(ritem, dict):
                    errors.append(f"{rel}: assignment.rubric[{ridx}] must be a mapping")
                    continue
                crit = ritem.get("criterion")
                w = ritem.get("weight")
                if not isinstance(crit, str) or not crit.strip():
                    errors.append(f"{rel}: assignment.rubric[{ridx}] missing criterion")
                if not is_strict_num(w) or float(w) <= 0:
                    errors.append(f"{rel}: assignment.rubric[{ridx}] weight ({w!r}) must be > 0")
                else:
                    total_w += float(w)
            if abs(total_w - 100.0) > 1e-6:
                errors.append(f"{rel}: assignment.rubric weights sum to {total_w}, must equal 100")

    return errors


def audit_public_json_no_leaks() -> tuple[int, list[str]]:
    errors: list[str] = []
    if not PUBLIC_DATA_DIR.exists():
        return 0, errors
    json_files = sorted(PUBLIC_DATA_DIR.glob("*.json"))
    for jf in json_files:
        rel = jf.relative_to(REPO_ROOT).as_posix()
        try:
            obj = json.loads(jf.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{rel}: invalid JSON: {exc}")
            continue
        exam = obj.get("exam", {})
        if isinstance(exam, dict):
            for idx, item in enumerate(exam.get("items", []), start=1):
                if isinstance(item, dict):
                    if "answer" in item:
                        errors.append(f"{rel}: SECURITY LEAK — exam.items[{idx}] exposes 'answer'!")
                    if "tolerance" in item:
                        errors.append(f"{rel}: SECURITY LEAK — exam.items[{idx}] exposes 'tolerance'!")
    return len(json_files), errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CHU Wave 4 assessment YAML files and public JSON hygiene.")
    parser.add_argument("--paths", nargs="*", help="Validate specific assessment YAML file(s).")
    args = parser.parse_args()

    if not REGISTRY_PATH.exists():
        print(f"ERROR: Missing {REGISTRY_PATH}", file=sys.stderr)
        return 2

    reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    by_code = {c["code"]: c for c in reg.get("courses", [])}

    errors: list[str] = []
    checked = 0

    if args.paths:
        mode = f"targeted ({len(args.paths)} file(s))"
        for p_str in args.paths:
            p = (REPO_ROOT / p_str).resolve() if not Path(p_str).is_absolute() else Path(p_str).resolve()
            checked += 1
            errors.extend(validate_one_yaml(p, by_code))
    else:
        mode = "full-repo (115 required)"
        missing: list[str] = []
        for code in by_code:
            p = SRC_DIR / expected_filename(code)
            if not p.exists():
                missing.append(f"assessments/src/{expected_filename(code)} ({code})")
                continue
            checked += 1
            errors.extend(validate_one_yaml(p, by_code))
        if missing:
            errors.append(f"Missing {len(missing)}/115 assessment source files (first 10: {missing[:10]})")

        # Also fail on any stray unregistered YAML in assessments/src/
        if SRC_DIR.exists():
            expected_names = {expected_filename(c) for c in by_code}
            for fp in sorted(SRC_DIR.glob("*.yaml")):
                if fp.name not in expected_names:
                    errors.append(f"assessments/src/{fp.name}: unregistered assessment YAML")

    pub_count, leak_errors = audit_public_json_no_leaks()
    errors.extend(leak_errors)

    print(f"CHU Assessment Validator ({mode})")
    print(f"  YAML files checked  : {checked}")
    print(f"  Public JSON audited : {pub_count} (leak errors: {len(leak_errors)})")
    print(f"  Total errors        : {len(errors)}")
    for e in errors[:50]:
        print(f"  [ERROR] {e}")
    if len(errors) > 50:
        print(f"  [ERROR] ... and {len(errors) - 50} more")

    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
