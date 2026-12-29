#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Build Open Campus Static Data, Course Pages & Encrypted Keys.

Reads:
  - registry/courses.yaml (115 registered units)
  - assessments/src/<code-lowercase>.yaml (private source YAML files)

Writes:
  - docs/campus/data/<code-lowercase>.json     (public JSON; ZERO exam answer/tolerance keys!)
  - docs/campus/data/courses-index.json        (catalog index for Dashboard & Course Index)
  - docs/campus/courses/<code-lowercase>.md    (Open Campus interactive mount page per unit)
  - docs/campus/courses/index.md               (browsable index of all 115 assessment pages)
  - assessments/keys.enc                       (optional, with --encrypt-keys + CHU_KEYS_PASSPHRASE / CHU_EXAM_KEY)

Usage:
  python scripts/build_campus.py --allow-partial     # Smoke test before all 115 YAMLs land
  python scripts/build_campus.py                     # Full 115-course build
  python scripts/build_campus.py --encrypt-keys      # Also encrypt assessments/keys.enc via tools/campus/crypto_store.py
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
SRC_DIR = REPO_ROOT / "assessments" / "src"
OUT_DATA_DIR = REPO_ROOT / "docs" / "campus" / "data"
OUT_COURSES_DIR = REPO_ROOT / "docs" / "campus" / "courses"
KEYS_ENC_PATH = REPO_ROOT / "assessments" / "keys.enc"


def course_page_rel_from_campus_course(reg_path: str) -> str:
    """From /campus/courses/<code-lower>/ -> ../../../<path-without-docs-and-.md>/"""
    rel = reg_path.removeprefix("docs/").removesuffix(".md")
    return f"../../../{rel}/"


def course_page_file_rel_from_campus_course(reg_path: str) -> str:
    """File-relative MkDocs link from docs/campus/courses/<code>.md -> docs/<path>.md."""
    return "../../" + reg_path.removeprefix("docs/")


def strip_exam_secrets(exam: dict[str, Any]) -> dict[str, Any]:
    public_items: list[dict[str, Any]] = []
    for item in exam.get("items", []):
        clean: dict[str, Any] = {
            "id": item["id"],
            "type": item["type"],
            "prompt": item["prompt"],
        }
        if item["type"] == "mcq":
            clean["options"] = list(item["options"])
        # Hard invariant: never leak answer or tolerance
        assert "answer" not in clean and "tolerance" not in clean
        public_items.append(clean)
    return {
        "pass_mark": float(exam["pass_mark"]),
        "item_count": len(public_items),
        "items": public_items,
    }


def build_public_json(reg: dict[str, Any], src: dict[str, Any]) -> dict[str, Any]:
    practice = [
        {
            "id": item["id"],
            "type": item["type"],
            "prompt": item["prompt"],
            "options": list(item["options"]),
            "answer": int(item["answer"]),
            "explanation": item["explanation"],
        }
        for item in src["practice"]
    ]
    asgn = src["assignment"]
    return {
        "code": reg["code"],
        "title": reg["title"],
        "program": reg["program"],
        "semester": reg["semester"],
        "discipline": reg["discipline"],
        "track": reg.get("track"),
        "ects": reg["ects"],
        "us_ch": reg["us_ch"],
        "ai_tier": reg["ai_tier"],
        "course_page": course_page_rel_from_campus_course(reg["path"]),
        "practice": practice,
        "exam": strip_exam_secrets(src["exam"]),
        "assignment": {
            "title": asgn["title"],
            "brief": asgn["brief"],
            "deliverables": list(asgn["deliverables"]),
            "report_headings": list(asgn["report_headings"]),
            "min_report_words": int(asgn["min_report_words"]),
            "rubric": [
                {"criterion": r["criterion"], "weight": r["weight"]}
                for r in asgn["rubric"]
            ],
        },
    }


def render_course_md(reg: dict[str, Any], pub: dict[str, Any]) -> str:
    code = reg["code"]
    slug = code.lower()
    syllabus_rel = course_page_file_rel_from_campus_course(reg["path"])
    asgn = pub["assignment"]
    sem = reg["semester"]
    sem_lbl = "/".join(f"S{s}" for s in sem) if isinstance(sem, list) else ("Pre-Term" if sem == 0 else f"Semester {sem}")

    return f"""---
title: "{code} — Open Campus Assessment"
code: "{code}"
hide:
  - toc
---

# `{code}` — Open Campus Assessment Studio

**{reg["title"]}** · `{reg["program"].upper()}` · {sem_lbl} · `{reg["ects"]} ECTS` (`{reg["us_ch"]} US CH`) · `{reg["ai_tier"]}`

[Read Full Course Syllabus]({syllabus_rel}){{ .md-button }} [Open Campus Guide](../index.md){{ .md-button }} [Student Dashboard](../dashboard.md){{ .md-button }} [Verify Certificate](../verify.md){{ .md-button }}

<div id="chu-campus-course" data-course="{code}" data-json="../../data/{slug}.json"></div>

<noscript>
<div class="admonition warning">
<p class="admonition-title">JavaScript Required for Interactive Practice & Exam Serialization</p>
<p>Enable JavaScript to take the 10-question interactive practice quiz and 20-question graded exam for <strong>{code}</strong> (pass threshold: {int(pub["exam"]["pass_mark"] * 100)}%). Assignment: <em>{asgn["title"]}</em> (minimum {asgn["min_report_words"]} words in <code>report.md</code>).</p>
</div>
</noscript>
"""


def render_courses_index_md(index_entries: list[dict[str, Any]]) -> str:
    lines = [
        "---",
        'title: "Open Campus Course Assessments (115 Units)"',
        "---",
        "",
        "# Open Campus Course Assessments",
        "",
        f"Interactive Practice Quizzes (`10` MCQs with instant explanations), Graded Exams (`20` items, `70%` pass threshold, GitHub Actions auto-graded), and Five-Phase Lab Assignments across **`{len(index_entries)}`** registered CyberHeaven University units.",
        "",
        "> **How completion works:** Pass a unit's graded exam (`>= 70%`) AND submit an accepted public GitHub assignment repository (verified automatically against required deliverables and 5-phase `report.md` headings) in either order to receive a signed **Open Badges 3.0 / W3C VCDM 2.0 Certificate of Completion**.",
        "",
    ]

    groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in index_entries:
        prog = e["program"]
        if prog == "bsc":
            yr = (int(e["semester"]) + 1) // 2
            groups[f"B.Sc. ASCE — Year {yr}"].append(e)
        elif prog == "gate":
            groups["B.Sc. Qualifying Gates (I–IV)"].append(e)
        elif prog == "elective":
            groups["B.Sc. Technical Electives (ELC-401..412)"].append(e)
        elif prog == "eac":
            groups["Optional ABET EAC Physics Dual-Track (+16 ECTS)"].append(e)
        elif prog == "msc":
            if e.get("track"):
                groups[f"M.Sc. FCAD — Track {e['track']}"].append(e)
            elif e["discipline"] == "MSC-SEM":
                groups["M.Sc. FCAD — Cross-Track Seminars"].append(e)
            elif e["discipline"] == "MSC-CAP":
                groups["M.Sc. FCAD — Residency & Thesis"].append(e)
            else:
                groups["M.Sc. FCAD — Bridge & Universal Core"].append(e)

    ordered_keys = [
        "B.Sc. ASCE — Year 1",
        "B.Sc. ASCE — Year 2",
        "B.Sc. ASCE — Year 3",
        "B.Sc. ASCE — Year 4",
        "B.Sc. Qualifying Gates (I–IV)",
        "B.Sc. Technical Electives (ELC-401..412)",
        "Optional ABET EAC Physics Dual-Track (+16 ECTS)",
        "M.Sc. FCAD — Bridge & Universal Core",
        "M.Sc. FCAD — Track A",
        "M.Sc. FCAD — Track B",
        "M.Sc. FCAD — Track C",
        "M.Sc. FCAD — Track D",
        "M.Sc. FCAD — Track E",
        "M.Sc. FCAD — Track F",
        "M.Sc. FCAD — Cross-Track Seminars",
        "M.Sc. FCAD — Residency & Thesis",
    ]

    for gkey in ordered_keys:
        rows = groups.get(gkey)
        if not rows:
            continue
        lines.extend(
            [
                f"## {gkey}",
                "",
                "| Code | Course Title | ECTS | Practice | Exam | Open Campus Studio | Syllabus |",
                "| :--- | :--- | :-: | :-: | :-: | :--- | :--- |",
            ]
        )
        for r in rows:
            slug = r["code"].lower()
            syll_rel = "../../" + r["registry_path"].removeprefix("docs/")
            lines.append(
                f"| `{r['code']}` | {r['title']} | {r['ects']} | 10 MCQ | 20 items | [Launch Studio]({slug}.md) | [Syllabus]({syll_rel}) |"
            )
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Build Open Campus public JSON, course assessment pages, and optional encrypted keys.")
    parser.add_argument("--allow-partial", action="store_true", help="Allow building when fewer than 115 assessment YAMLs exist.")
    parser.add_argument(
        "--paths",
        nargs="+",
        type=Path,
        default=None,
        help="Build public JSON/pages only for the specified assessment YAML path(s).",
    )
    parser.add_argument("--encrypt-keys", action="store_true", help="Encrypt all answer keys into assessments/keys.enc using CHU_KEYS_PASSPHRASE (or CHU_EXAM_KEY).")
    args = parser.parse_args()

    reg_doc = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    courses: list[dict[str, Any]] = reg_doc["courses"]
    by_code = {c["code"].upper(): c for c in courses}

    OUT_DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUT_COURSES_DIR.mkdir(parents=True, exist_ok=True)

    missing: list[str] = []
    index_entries: list[dict[str, Any]] = []

    if args.paths:
        selected: list[tuple[dict[str, Any], Path]] = []
        for p in args.paths:
            src_path = p if p.is_absolute() else (REPO_ROOT / p)
            if not src_path.exists():
                print(f"ERROR: Assessment YAML not found: {src_path}", file=sys.stderr)
                return 1
            code = src_path.stem.upper()
            if code not in by_code:
                print(f"ERROR: Unknown course code {code!r} from {src_path.name}", file=sys.stderr)
                return 1
            selected.append((by_code[code], src_path))
    else:
        selected = [(c, SRC_DIR / f"{c['code'].lower()}.yaml") for c in courses]

    for c, src_path in selected:
        code = c["code"]
        slug = code.lower()
        if not src_path.exists():
            missing.append(code)
            continue

        try:
            src = yaml.safe_load(src_path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            print(f"ERROR: YAML parse failed in {src_path.relative_to(REPO_ROOT)}: {exc}", file=sys.stderr)
            return 1
        pub = build_public_json(c, src)

        # Final defensive leak guard before writing public JSON
        for item in pub["exam"]["items"]:
            if "answer" in item or "tolerance" in item:
                raise RuntimeError(f"REFUSING WRITE: secret leaked into public JSON for {code}")

        (OUT_DATA_DIR / f"{slug}.json").write_text(
            json.dumps(pub, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        (OUT_COURSES_DIR / f"{slug}.md").write_text(
            render_course_md(c, pub),
            encoding="utf-8",
        )
        index_entries.append(
            {
                "code": code,
                "title": c["title"],
                "program": c["program"],
                "semester": c["semester"],
                "discipline": c["discipline"],
                "track": c.get("track"),
                "ects": c["ects"],
                "us_ch": c["us_ch"],
                "ai_tier": c["ai_tier"],
                "registry_path": c["path"],
                "campus_page": f"campus/courses/{slug}/",
                "data_path": f"campus/data/{slug}.json",
            }
        )

    if missing and not args.allow_partial and not args.paths:
        print(f"ERROR: Missing {len(missing)}/115 assessment YAML(s) (first 10: {missing[:10]})", file=sys.stderr)
        return 1

    public_index = {
        "edition": "1.1",
        "count": len(index_entries),
        "courses": [
            {k: v for k, v in e.items() if k != "registry_path"}
            for e in index_entries
        ],
    }
    (OUT_DATA_DIR / "courses-index.json").write_text(
        json.dumps(public_index, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (OUT_COURSES_DIR / "index.md").write_text(
        render_courses_index_md(index_entries),
        encoding="utf-8",
    )

    print(
        f"Built Open Campus public artifacts: {len(index_entries)}/115 courses "
        f"(data JSONs -> {OUT_DATA_DIR.relative_to(REPO_ROOT)}, pages -> {OUT_COURSES_DIR.relative_to(REPO_ROOT)})."
    )

    if args.encrypt_keys:
        passphrase = (
            os.environ.get("CHU_KEYS_PASSPHRASE", "").strip()
            or os.environ.get("CHU_EXAM_KEY", "").strip()
        )
        if not passphrase:
            print("ERROR: --encrypt-keys requires CHU_KEYS_PASSPHRASE (or CHU_EXAM_KEY) environment variable.", file=sys.stderr)
            return 2
        tools_dir = REPO_ROOT / "tools"
        if str(tools_dir) not in sys.path:
            sys.path.insert(0, str(tools_dir))
        from campus.crypto_store import build_keys_payload_from_yaml_dir, encrypt_file  # type: ignore

        payload = build_keys_payload_from_yaml_dir(SRC_DIR)
        encrypt_file(payload, KEYS_ENC_PATH, passphrase)
        print(f"Encrypted {len(payload.get('courses', payload))} course key bundles -> {KEYS_ENC_PATH.relative_to(REPO_ROOT)}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
