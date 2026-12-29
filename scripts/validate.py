#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Edition v1.1 Master Curriculum & Repository Validator.

Usage:
    python scripts/validate.py --strict --report
    python scripts/validate.py --paths docs/bsc/year-1/mth-121.md --skip-images
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import networkx as nx
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
REPORT_PATH = REPO_ROOT / "docs" / "verification" / "report.md"

EXPECTED_BSC_DISCIPLINES = {
    "MTH": 25,
    "STA": 14,
    "PRG": 32,
    "NET": 10,
    "SYS": 37,
    "SEC": 46,
    "AIS": 15,
    "GLP": 22,
    "FRG": 12,
    "ELC": 6,
    "PHX": 21,
}

VALID_AI_TIERS = {"Tier 0", "Tier 1", "Tier 0/1"}
MIN_VERIFIED_DATE = dt.date(2026, 12, 29)

REQUIRED_FRONT_MATTER_KEYS = [
    "code",
    "title",
    "program",
    "semester",
    "discipline",
    "ects",
    "us_ch",
    "contact",
    "ai_tier",
    "labs",
    "prerequisites",
    "ecsf_profiles",
    "assessment",
    "volatile_pct",
    "image",
    "last_verified",
]

COURSE_REQUIRED_H2 = [
    "Overview & 2031 Horizon",
    "Intended Learning Outcomes (stable)",
    "Prerequisites & Math-to-Metal Links",
    "16-Week Schedule",
    "Five-Phase Signature Lab",
    "Assessment & Rubric",
    "Oral Defence Question Bank",
    "AI Policy",
    "Safety & Dual-Use Scope",
    "Readings & Resources",
    "Living Syllabus Frontier Layer",
    "Diagrams",
]

GATE_REQUIRED_H2 = [
    "Overview & Progression Mandate",
    "Assessed Competencies & Cumulative Scope",
    "Examination Architecture & Timing",
    "Scoring Rubric & Passing Thresholds",
    "Sample Adversarial Prompts & Viva Bank",
    "AI Tier & Air-Gapped Integrity Protocol",
    "Remediation & Retake Policy",
    "Shadow Transcript & Dual Credential Issuance",
    "Diagrams",
]

FIVE_PHASES = ["Build", "Prove", "Break", "Defend", "Litigate"]

# Construct banned-token regexes programmatically so scripts/validate.py itself
# can be scanned with zero special-case exemptions.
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
FORBIDDEN_PLACEHOLDER_RE = re.compile(
    r"\b(?:"
    + "TO" + "DO|"
    + "TB" + "D|"
    + "FIX" + "ME|"
    + "lo" + "rem"
    + r")\b",
    re.IGNORECASE,
)
PROOF_PLACEHOLDER_RE = re.compile(
    r"\b(?:" + "sor" + "ry|" + "ad" + "mit" + r")\b"
)
CONTACT_RE = re.compile(r"^\d+(?:\.\d+)?-\d+(?:\.\d+)?-\d+(?:\.\d+)?$")
COREQ_SUFFIX_RE = re.compile(r"^([A-Z0-9-]+)\s*\(co-?req\)\s*$", re.IGNORECASE)
ISO_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

SCAN_TEXT_EXTS = {
    ".md", ".py", ".yaml", ".yml", ".json", ".rs", ".c", ".h", ".cpp", ".hpp",
    ".sh", ".ps1", ".tf", ".toml", ".txt", ".lean", ".v", ".sv", ".ts", ".js",
    ".html", ".css", ".tex", ".sql", ".rego", ".cedar",
}
SKIP_DIR_PARTS = {"__pycache__", ".git", ".cache", "node_modules", "target", ".pytest_cache", "site"}


def norm_rel(p: Path) -> str:
    try:
        return p.resolve().relative_to(REPO_ROOT).as_posix()
    except ValueError:
        return p.as_posix()


def parse_front_matter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    if not text.startswith("---"):
        return None, text, "Missing opening YAML front matter delimiter '---'"
    lines = text.splitlines()
    end_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx is None:
        return None, text, "Missing closing YAML front matter delimiter '---'"
    raw_yaml = "\n".join(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1 :])
    try:
        data = yaml.safe_load(raw_yaml)
    except yaml.YAMLError as exc:
        return None, body, f"Invalid YAML front matter: {exc}"
    if not isinstance(data, dict):
        return None, body, "YAML front matter did not parse to a mapping"
    return data, body, None


def strip_fenced_blocks(body: str) -> str:
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in body.splitlines():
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


def extract_fenced_blocks(body: str) -> list[tuple[str, str]]:
    blocks: list[tuple[str, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    lang = ""
    buf: list[str] = []
    for line in body.splitlines():
        m = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if m:
            tok, rest = m.group(1), m.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                lang = rest.split()[0].lower() if rest else ""
                buf = []
            elif tok[0] == fence_char and len(tok) >= fence_len and not rest:
                blocks.append((lang, "\n".join(buf)))
                in_fence = False
                buf = []
            else:
                buf.append(line)
        elif in_fence:
            buf.append(line)
    return blocks


def normalize_heading(title: str) -> str:
    s = title.strip()
    s = re.sub(r"^\d+\.\s+", "", s)
    s = re.sub(r"\s+", " ", s)
    return s


def canonical_h2_matches(actual: str, expected: str) -> bool:
    norm_act = normalize_heading(actual)
    if norm_act.lower() == expected.lower():
        return True
    if expected == "Living Syllabus Frontier Layer" and norm_act.lower().startswith(
        "living syllabus frontier layer"
    ):
        return True
    if expected == "Diagrams" and norm_act.lower().startswith("diagrams"):
        return True
    if expected == "Oral Defence Question Bank" and norm_act.lower().startswith(
        "oral defence question bank"
    ):
        return True
    if expected == "16-Week Schedule" and norm_act.lower().startswith("16-week schedule"):
        return True
    if expected == "Five-Phase Signature Lab" and norm_act.lower().startswith(
        "five-phase signature lab"
    ):
        return True
    return False


def extract_sections(body: str) -> list[tuple[str, str]]:
    """Return list of (h2_title, section_text) outside fenced code blocks."""
    sections: list[tuple[str, list[str]]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    current_title: str | None = None
    current_lines: list[str] = []

    for line in body.splitlines():
        fm = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if fm:
            tok, rest = fm.group(1), fm.group(2).strip()
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
            elif tok[0] == fence_char and len(tok) >= fence_len and not rest:
                in_fence = False
            if current_title is not None:
                current_lines.append(line)
            continue

        if not in_fence:
            hm = re.match(r"^##\s+(.+?)\s*$", line)
            if hm:
                if current_title is not None:
                    sections.append((current_title, current_lines))
                current_title = hm.group(1)
                current_lines = []
                continue
        if current_title is not None:
            current_lines.append(line)

    if current_title is not None:
        sections.append((current_title, current_lines))
    return [(t, "\n".join(ls)) for t, ls in sections]


def count_schedule_table_rows(section_text: str) -> int:
    table_lines = [
        ln.strip()
        for ln in strip_fenced_blocks(section_text).splitlines()
        if ln.strip().startswith("|") and ln.strip().endswith("|")
    ]
    data_rows = 0
    seen_sep = False
    for ln in table_lines:
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
            seen_sep = True
            continue
        if seen_sep:
            data_rows += 1
    return data_rows


def check_five_phases(section_text: str) -> list[str]:
    h3s: list[str] = []
    for line in strip_fenced_blocks(section_text).splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            h3s.append(m.group(1).strip())
    missing: list[str] = []
    positions: list[int] = []
    for phase in FIVE_PHASES:
        found_idx = None
        for idx, h in enumerate(h3s):
            if re.search(rf"\b{re.escape(phase)}\b", h, re.IGNORECASE):
                found_idx = idx
                break
        if found_idx is None:
            missing.append(phase)
        else:
            positions.append(found_idx)
    errors: list[str] = []
    if missing:
        errors.append(f"Five-Phase Signature Lab missing H3 subsections: {', '.join(missing)}")
    elif positions != sorted(positions):
        errors.append(
            "Five-Phase Signature Lab H3 subsections out of order "
            f"(expected Build -> Prove -> Break -> Defend -> Litigate; got {h3s})"
        )
    return errors


def count_oral_questions(section_text: str) -> int:
    """Count top-level questions only (anchored at column 0 so nested sub-lists do not inflate)."""
    clean = strip_fenced_blocks(section_text)
    numbered = re.findall(
        r"(?m)^(?:\d+[\.\)]\s+|\*\*Q\d+[\.\):]|###\s+(?:Q|Question\s*)\d+\b|-\s+\*\*Q\d+)",
        clean,
    )
    return len(numbered)


def count_words(text: str) -> int:
    return len(re.findall(r"[A-Za-z0-9_'-]+", text))


def semester_value(sem: Any) -> int:
    if isinstance(sem, int):
        return sem
    if isinstance(sem, list) and sem and all(isinstance(x, int) for x in sem):
        return min(sem)
    raise ValueError(f"Invalid semester value: {sem!r}")


def program_tier(program: str) -> int:
    return 1 if program == "msc" else 0


def parse_prereq_entry(item: str) -> tuple[str, bool]:
    m = COREQ_SUFFIX_RE.match(item.strip())
    if m:
        return m.group(1), True
    return item.strip(), False


def split_prereqs_coreqs(prereqs: list[Any], coreqs: list[Any]) -> tuple[set[str], set[str]]:
    p_set: set[str] = set()
    co_set: set[str] = set()
    for raw in prereqs or []:
        code, is_co = parse_prereq_entry(str(raw))
        if is_co:
            co_set.add(code)
        else:
            p_set.add(code)
    for raw in coreqs or []:
        code, _ = parse_prereq_entry(str(raw))
        co_set.add(code)
    return p_set, co_set


def parse_verified_date(val: Any) -> tuple[str | None, str | None]:
    if isinstance(val, dt.date) and not isinstance(val, dt.datetime):
        d = val
        iso = d.isoformat()
    elif isinstance(val, str) and ISO_DATE_RE.match(val.strip()):
        iso = val.strip()
        try:
            d = dt.date.fromisoformat(iso)
        except ValueError as exc:
            return None, f"invalid ISO date '{val}': {exc}"
    else:
        return None, f"last_verified ({val!r}) must be an ISO date string 'YYYY-MM-DD'"
    if d < MIN_VERIFIED_DATE:
        return None, f"last_verified ({iso}) predates edition baseline {MIN_VERIFIED_DATE.isoformat()}"
    return iso, None


def validate_registry(reg: dict[str, Any]) -> tuple[list[str], dict[str, dict[str, Any]]]:
    errors: list[str] = []
    courses = reg.get("courses", [])
    if not isinstance(courses, list):
        return ["registry/courses.yaml: 'courses' must be a list"], {}

    if len(courses) != 115:
        errors.append(f"Registry total count must be 115, found {len(courses)}")

    by_code: dict[str, dict[str, Any]] = {}
    seen_paths: set[str] = set()
    for c in courses:
        code = c.get("code")
        path = c.get("path")
        if not code:
            errors.append(f"Registry entry missing 'code': {c}")
            continue
        if code in by_code:
            errors.append(f"Duplicate registry code: {code}")
        by_code[code] = c
        if not path:
            errors.append(f"Registry entry {code} missing 'path'")
        elif path in seen_paths:
            errors.append(f"Duplicate registry path: {path}")
        else:
            seen_paths.add(path)

        ects = c.get("ects")
        us_ch = c.get("us_ch")
        if ects is None or us_ch is None:
            errors.append(f"Registry entry {code} missing ects or us_ch")
        elif abs(float(us_ch) - float(ects) / 2.0) > 1e-6:
            errors.append(f"Registry {code}: us_ch ({us_ch}) != ects/2 ({ects / 2.0})")

        ai_t = c.get("ai_tier")
        if ai_t not in VALID_AI_TIERS:
            errors.append(f"Registry {code}: ai_tier ({ai_t!r}) not in {sorted(VALID_AI_TIERS)}")

    # B.Sc. checks
    bsc = [c for c in courses if c.get("program") == "bsc"]
    if len(bsc) != 47:
        errors.append(f"B.Sc. unit count must be 47, found {len(bsc)}")
    bsc_total = sum(c["ects"] for c in bsc)
    if bsc_total != 240:
        errors.append(f"B.Sc. total ECTS must be 240, found {bsc_total}")

    sem_totals: dict[int, int] = defaultdict(int)
    disc_totals: Counter[str] = Counter()
    for c in bsc:
        sem_totals[int(c["semester"])] += int(c["ects"])
        disc_totals[c["discipline"]] += int(c["ects"])
    for sem in range(1, 9):
        if sem_totals[sem] != 30:
            errors.append(f"B.Sc. Semester {sem} ECTS must be 30, found {sem_totals[sem]}")
    if dict(disc_totals) != EXPECTED_BSC_DISCIPLINES:
        errors.append(
            f"B.Sc. discipline totals mismatch: expected {EXPECTED_BSC_DISCIPLINES}, got {dict(disc_totals)}"
        )

    # Gates, Electives, EAC
    gates = [c for c in courses if c.get("program") == "gate"]
    if len(gates) != 4 or any(c["ects"] != 0 for c in gates):
        errors.append(f"Gates check failed: expected 4 gates with 0 ECTS, found {len(gates)}")
    electives = [c for c in courses if c.get("program") == "elective"]
    if len(electives) != 12 or any(c["ects"] != 3 for c in electives):
        errors.append(f"Electives check failed: expected 12 electives with 3 ECTS each, found {len(electives)}")
    eac = [c for c in courses if c.get("program") == "eac"]
    if len(eac) != 3 or sum(c["ects"] for c in eac) != 16:
        errors.append(f"EAC physics track check failed: expected 3 courses totaling 16 ECTS, found {len(eac)}")

    # M.Sc. checks
    msc = [c for c in courses if c.get("program") == "msc"]
    if len(msc) != 49:
        errors.append(f"M.Sc. page count must be 49, found {len(msc)}")
    bridge = [c for c in msc if c["code"] == "CHU-500"]
    if len(bridge) != 1 or bridge[0]["ects"] != 0:
        errors.append("M.Sc. bridge CHU-500 (0 ECTS) missing or malformed")
    msc_core = [c for c in msc if c.get("discipline") == "MSC-CORE"]
    if len(msc_core) != 4 or sum(c["ects"] for c in msc_core) != 20:
        errors.append(f"M.Sc. core must be 4 courses / 20 ECTS, found {len(msc_core)} / {sum(c['ects'] for c in msc_core)}")
    for track_letter in ("A", "B", "C", "D", "E", "F"):
        tc = [c for c in msc if c.get("track") == track_letter]
        if len(tc) != 6 or sum(c["ects"] for c in tc) != 30:
            errors.append(f"M.Sc. Track {track_letter} must be 6 courses / 30 ECTS, found {len(tc)} / {sum(c['ects'] for c in tc)}")
        s1_ects = sum(c["ects"] for c in tc if c["semester"] == 1)
        s2_ects = sum(c["ects"] for c in tc if c["semester"] == 2)
        if s1_ects != 10 or s2_ects != 20:
            errors.append(f"M.Sc. Track {track_letter} split must be 10 (S1) + 20 (S2), got {s1_ects} + {s2_ects}")
    sems = [c for c in msc if c.get("discipline") == "MSC-SEM"]
    if len(sems) != 6 or any(c["ects"] != 5 for c in sems):
        errors.append(f"M.Sc. seminars must be 6 units at 5 ECTS each, found {len(sems)}")
    r701 = by_code.get("CHU-701")
    r702 = by_code.get("CHU-702")
    if not r701 or r701["ects"] != 20:
        errors.append("M.Sc. CHU-701 must be 20 ECTS")
    if not r702 or r702["ects"] != 30:
        errors.append("M.Sc. CHU-702 must be 30 ECTS")
    single_path = 20 + 30 + 20 + (r701["ects"] if r701 else 0) + (r702["ects"] if r702 else 0)
    if single_path != 120:
        errors.append(f"M.Sc. single-path ECTS must equal 120, computed {single_path}")

    # 4+1 Honors metadata + structured block check
    h_meta = reg.get("metadata", {}).get("honors_4plus1", {})
    e_bsc = h_meta.get("exclusive_bsc_ects")
    d_y4 = h_meta.get("dual_year4_ects")
    e_msc = h_meta.get("exclusive_msc_ects")
    tot = h_meta.get("total_distinct_ects")
    if (e_bsc, d_y4, e_msc, tot) != (180, 60, 60, 300) or (e_bsc + d_y4 != 240) or (d_y4 + e_msc != 120):
        errors.append(f"Registry 4+1 honors math invalid: {h_meta}")

    honors_doc = REPO_ROOT / "docs" / "programs" / "honors-4plus1.md"
    if honors_doc.exists():
        fm, _, fm_err = parse_front_matter(honors_doc.read_text(encoding="utf-8"))
        if fm_err or not fm or "honors_4plus1" not in fm:
            errors.append(f"docs/programs/honors-4plus1.md missing structured honors_4plus1 YAML front matter ({fm_err})")
        else:
            hd = fm["honors_4plus1"]
            if (
                hd.get("exclusive_bsc_ects") != 180
                or hd.get("dual_year4_ects") != 60
                or hd.get("exclusive_msc_ects") != 60
                or hd.get("total_distinct_ects") != 300
                or hd.get("exclusive_bsc_ects", 0) + hd.get("dual_year4_ects", 0) + hd.get("exclusive_msc_ects", 0) != 300
            ):
                errors.append(f"docs/programs/honors-4plus1.md honors_4plus1 math mismatch: {hd}")

    return errors, by_code


def validate_dag(
    by_code: dict[str, dict[str, Any]],
    page_prereq_overrides: dict[str, tuple[list[str], list[str]]],
) -> list[str]:
    errors: list[str] = []
    graph = nx.DiGraph()
    for code in by_code:
        graph.add_node(code)

    for code, meta in by_code.items():
        if code in page_prereq_overrides:
            prereqs, coreqs = page_prereq_overrides[code]
        else:
            prereqs = list(meta.get("prerequisites") or [])
            coreqs = list(meta.get("corequisites") or [])

        c_tier = program_tier(meta["program"])
        c_sem = semester_value(meta["semester"])

        for raw_p in prereqs:
            p_code, is_coreq = parse_prereq_entry(str(raw_p))
            if p_code not in by_code:
                errors.append(f"DAG: {code} references unknown prerequisite '{p_code}'")
                continue
            p_meta = by_code[p_code]
            p_tier = program_tier(p_meta["program"])
            p_sem = semester_value(p_meta["semester"])
            graph.add_edge(p_code, code)
            if p_tier > c_tier:
                errors.append(f"DAG: {code} ({meta['program']}) cannot depend on higher-tier {p_code} ({p_meta['program']})")
            elif p_tier == c_tier:
                if is_coreq:
                    if p_sem > c_sem:
                        errors.append(f"DAG: {code} (S{c_sem}) co-req {p_code} is in later semester S{p_sem}")
                else:
                    if p_sem >= c_sem:
                        errors.append(
                            f"DAG: {code} (S{c_sem}) prerequisite {p_code} (S{p_sem}) must be in a strictly earlier semester (tag as co-req if same semester)"
                        )

        for raw_co in coreqs:
            co_code, _ = parse_prereq_entry(str(raw_co))
            if co_code not in by_code:
                errors.append(f"DAG: {code} references unknown corequisite '{co_code}'")
                continue
            p_meta = by_code[co_code]
            p_tier = program_tier(p_meta["program"])
            p_sem = semester_value(p_meta["semester"])
            if p_tier > c_tier or (p_tier == c_tier and p_sem > c_sem):
                errors.append(f"DAG: {code} (S{c_sem}) corequisite {co_code} (S{p_sem}) is in a later semester")

    if not nx.is_directed_acyclic_graph(graph):
        cycles = list(nx.simple_cycles(graph))
        errors.append(f"DAG contains cycle(s): {cycles[:5]}")

    return errors


def check_text_hygiene(file_path: Path, text: str) -> list[str]:
    errors: list[str] = []
    rel = norm_rel(file_path)

    # Exempt immutable historical source archives, framework reference, and auto-generated report.
    if rel.startswith("docs/charter/source/") or rel.startswith("docs/framework/") or rel == "docs/verification/report.md":
        return errors

    # Placeholder scan across all docs and code
    for m in FORBIDDEN_PLACEHOLDER_RE.finditer(text):
        line_no = text.count("\n", 0, m.start()) + 1
        errors.append(f"{rel}:{line_no}: forbidden placeholder token '{m.group(0)}'")

    # Lean / Rocq proof placeholders
    if file_path.suffix.lower() in {".lean", ".v"}:
        for m in PROOF_PLACEHOLDER_RE.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel}:{line_no}: forbidden proof placeholder '{m.group(0)}' in proof file")
    elif file_path.suffix.lower() == ".md":
        for lang, block in extract_fenced_blocks(text):
            is_proof_lang = lang in {"lean", "lean4", "coq", "rocq", "verus"}
            for b_line in block.splitlines():
                if is_proof_lang and PROOF_PLACEHOLDER_RE.search(b_line):
                    errors.append(f"{rel}: forbidden proof placeholder in ```{lang} block: '{b_line.strip()}'")
                elif re.match(r"^\s*(?:" + "sor" + "ry|" + "ad" + r"mit)\s*\.?\s*$", b_line):
                    errors.append(f"{rel}: bare proof placeholder '{b_line.strip()}' in code block")

    # Legacy v1.0 code scan across all docs and code (exempting crosswalk page)
    if rel != "docs/charter/v1.0-to-v1.1-crosswalk.md":
        for m in LEGACY_V10_RE.finditer(text):
            line_no = text.count("\n", 0, m.start()) + 1
            errors.append(f"{rel}:{line_no}: forbidden legacy v1.0 code '{m.group(0)}'")

    return errors


def scan_repo_tree_hygiene(skip_rels: set[str]) -> list[str]:
    """Scan docs/, labs/, registry/, and scripts/ for forbidden tokens, legacy codes, and proof stubs."""
    errors: list[str] = []
    for root_name in ("docs", "labs", "registry", "scripts"):
        root_dir = REPO_ROOT / root_name
        if not root_dir.exists():
            continue
        for fp in sorted(root_dir.rglob("*")):
            if not fp.is_file():
                continue
            if any(part in SKIP_DIR_PARTS for part in fp.parts):
                continue
            if fp.suffix.lower() not in SCAN_TEXT_EXTS:
                continue
            rel = norm_rel(fp)
            if rel in skip_rels:
                continue
            text = fp.read_text(encoding="utf-8", errors="ignore")
            errors.extend(check_text_hygiene(fp, text))
    return errors


def validate_living_syllabus_section(
    rel: str,
    heading: str,
    section_text: str,
    volatile_pct: Any,
    verified_iso: str | None,
) -> list[str]:
    errors: list[str] = []
    combined = f"{heading}\n{strip_fenced_blocks(section_text)}"

    if isinstance(volatile_pct, (int, float)) and 0 <= volatile_pct <= 18:
        vp_str = f"{volatile_pct:g}"
        # Require explicit stated percentage matching front matter volatile_pct (not just '<=18%')
        pct_re = re.compile(rf"(?<!<=)(?<!<)\b{re.escape(vp_str)}\s*%")
        if not pct_re.search(combined):
            errors.append(
                f"{rel}: Living Syllabus Frontier Layer section must explicitly state its volatile percentage '{vp_str}%' (<=18%)"
            )
    else:
        # Fallback if volatile_pct was invalid
        matches = [float(m.group(1)) for m in re.finditer(r"(?<!<=)(?<!<)\b(\d+(?:\.\d+)?)\s*%", combined)]
        if not any(0 <= x <= 18 for x in matches):
            errors.append(f"{rel}: Living Syllabus Frontier Layer section missing explicit percentage <=18%")

    if verified_iso:
        if verified_iso not in combined:
            errors.append(
                f"{rel}: Living Syllabus Frontier Layer section must include verification date '{verified_iso}'"
            )
    elif not re.search(r"\b20\d{2}-\d{2}-\d{2}\b", combined):
        errors.append(f"{rel}: Living Syllabus Frontier Layer section must include an ISO date (YYYY-MM-DD)")

    return errors


def validate_page(
    md_path: Path,
    by_code: dict[str, dict[str, Any]],
    by_path: dict[str, dict[str, Any]],
    skip_images: bool,
) -> tuple[list[str], dict[str, Any]]:
    rel = norm_rel(md_path)
    errors: list[str] = []
    metrics: dict[str, Any] = {
        "path": rel,
        "code": "?",
        "program": "?",
        "words": 0,
        "schedule_rows": None,
        "oral_questions": 0,
        "mermaid_blocks": 0,
        "volatile_pct": None,
        "assessment_sum": None,
        "status": "PASS",
    }

    if not md_path.exists():
        errors.append(f"{rel}: file does not exist")
        metrics["status"] = "FAIL"
        return errors, metrics

    text = md_path.read_text(encoding="utf-8")
    errors.extend(check_text_hygiene(md_path, text))

    fm, body, fm_err = parse_front_matter(text)
    if fm_err or fm is None:
        errors.append(f"{rel}: {fm_err}")
        metrics["status"] = "FAIL"
        return errors, metrics

    for k in REQUIRED_FRONT_MATTER_KEYS:
        if k not in fm:
            errors.append(f"{rel}: missing required YAML front matter key '{k}'")

    code = str(fm.get("code", "")).strip()
    metrics["code"] = code or "?"
    program = str(fm.get("program", "")).strip()
    metrics["program"] = program or "?"

    ai_tier = fm.get("ai_tier")
    if ai_tier not in VALID_AI_TIERS:
        errors.append(f"{rel}: ai_tier ({ai_tier!r}) must be one of {sorted(VALID_AI_TIERS)}")

    verified_iso, date_err = parse_verified_date(fm.get("last_verified"))
    if date_err:
        errors.append(f"{rel}: {date_err}")

    reg_entry = by_path.get(rel) or by_code.get(code)
    if not reg_entry:
        errors.append(f"{rel}: code '{code}' / path '{rel}' not found in registry/courses.yaml")
    else:
        if code != reg_entry["code"]:
            errors.append(f"{rel}: front matter code '{code}' != registry '{reg_entry['code']}'")
        if norm_rel(REPO_ROOT / reg_entry["path"]) != rel:
            errors.append(f"{rel}: path mismatch vs registry '{reg_entry['path']}'")
        if fm.get("title") != reg_entry["title"]:
            errors.append(f"{rel}: title '{fm.get('title')}' != registry '{reg_entry['title']}'")
        if program != reg_entry["program"]:
            errors.append(f"{rel}: program '{program}' != registry '{reg_entry['program']}'")
        if fm.get("discipline") != reg_entry["discipline"]:
            errors.append(f"{rel}: discipline '{fm.get('discipline')}' != registry '{reg_entry['discipline']}'")
        if fm.get("ects") != reg_entry["ects"]:
            errors.append(f"{rel}: ects '{fm.get('ects')}' != registry '{reg_entry['ects']}'")
        if fm.get("semester") != reg_entry["semester"]:
            errors.append(f"{rel}: semester '{fm.get('semester')}' != registry '{reg_entry['semester']}'")
        if ai_tier in VALID_AI_TIERS and reg_entry.get("ai_tier") and ai_tier != reg_entry["ai_tier"]:
            errors.append(f"{rel}: ai_tier '{ai_tier}' != registry '{reg_entry['ai_tier']}'")

        if isinstance(fm.get("prerequisites"), list):
            p_pre, p_co = split_prereqs_coreqs(fm.get("prerequisites") or [], fm.get("corequisites") or [])
            r_pre, r_co = split_prereqs_coreqs(
                reg_entry.get("prerequisites") or [], reg_entry.get("corequisites") or []
            )
            if p_pre != r_pre:
                errors.append(
                    f"{rel}: prerequisites {sorted(p_pre)} != registry {sorted(r_pre)}"
                )
            if p_co != r_co:
                errors.append(
                    f"{rel}: corequisites {sorted(p_co)} != registry {sorted(r_co)}"
                )

    ects = fm.get("ects")
    us_ch = fm.get("us_ch")
    if isinstance(ects, (int, float)) and isinstance(us_ch, (int, float)):
        if abs(float(us_ch) - float(ects) / 2.0) > 1e-6:
            errors.append(f"{rel}: us_ch ({us_ch}) must equal ects/2 ({ects / 2.0})")
    else:
        errors.append(f"{rel}: ects and us_ch must be numbers")

    contact = str(fm.get("contact", ""))
    if not CONTACT_RE.match(contact):
        errors.append(f"{rel}: contact '{contact}' must match 'L-Lab-S' numeric format")

    if not isinstance(fm.get("labs"), list) or not fm.get("labs"):
        errors.append(f"{rel}: 'labs' must be a non-empty list")
    if not isinstance(fm.get("prerequisites"), list):
        errors.append(f"{rel}: 'prerequisites' must be a list")
    if not isinstance(fm.get("ecsf_profiles"), list) or not fm.get("ecsf_profiles"):
        errors.append(f"{rel}: 'ecsf_profiles' must be a non-empty list")

    assessment = fm.get("assessment")
    if isinstance(assessment, dict) and assessment and all(isinstance(v, (int, float)) for v in assessment.values()):
        a_sum = sum(float(v) for v in assessment.values())
        metrics["assessment_sum"] = a_sum
        if abs(a_sum - 100.0) > 1e-6:
            errors.append(f"{rel}: assessment weights sum to {a_sum}, must equal 100")
    else:
        errors.append(f"{rel}: 'assessment' must be a non-empty dict of numeric weights summing to 100")

    vp = fm.get("volatile_pct")
    metrics["volatile_pct"] = vp
    if not isinstance(vp, (int, float)) or vp < 0 or vp > 18:
        errors.append(f"{rel}: volatile_pct ({vp}) must be a number between 0 and 18")

    img = fm.get("image")
    if not isinstance(img, str) or not img.strip():
        errors.append(f"{rel}: 'image' must be a non-empty relative path")
    elif not skip_images:
        img_path = (md_path.parent / img).resolve()
        if not img_path.exists():
            errors.append(f"{rel}: referenced image does not exist: {img} (resolved {norm_rel(img_path)})")

    # Word count strictly excludes fenced code blocks
    words = count_words(strip_fenced_blocks(body))
    metrics["words"] = words
    min_words = 1200 if program == "gate" else 2000
    if words < min_words:
        errors.append(f"{rel}: prose word count {words} < minimum {min_words} (excluding fenced code blocks)")

    # Sections
    sections = extract_sections(body)
    h2_titles = [t for t, _ in sections]
    expected_h2 = GATE_REQUIRED_H2 if program == "gate" else COURSE_REQUIRED_H2

    if len(h2_titles) != len(expected_h2):
        errors.append(
            f"{rel}: expected {len(expected_h2)} H2 sections in exact order, found {len(h2_titles)} ({h2_titles})"
        )
    else:
        for idx, (act, exp) in enumerate(zip(h2_titles, expected_h2), start=1):
            if not canonical_h2_matches(act, exp):
                errors.append(f"{rel}: H2 #{idx} mismatch: got '{act}', expected '{exp}'")

    sec_map = {normalize_heading(t).lower(): (t, txt) for t, txt in sections}

    if program == "gate":
        viva_sec = next((txt for k, (_, txt) in sec_map.items() if "viva" in k or "prompt" in k), "")
        q_count = count_oral_questions(viva_sec)
        metrics["oral_questions"] = q_count
        if q_count < 8:
            errors.append(f"{rel}: Sample Adversarial Prompts & Viva Bank has {q_count} top-level items (minimum 8)")
    else:
        sched_sec = next((txt for k, (_, txt) in sec_map.items() if k.startswith("16-week schedule")), "")
        s_rows = count_schedule_table_rows(sched_sec)
        metrics["schedule_rows"] = s_rows
        if s_rows != 16:
            errors.append(f"{rel}: 16-Week Schedule must have exactly 16 data rows, found {s_rows}")

        lab_sec = next((txt for k, (_, txt) in sec_map.items() if k.startswith("five-phase signature lab")), "")
        errors.extend([f"{rel}: {e}" for e in check_five_phases(lab_sec)])

        oral_sec = next((txt for k, (_, txt) in sec_map.items() if k.startswith("oral defence question bank")), "")
        q_count = count_oral_questions(oral_sec)
        metrics["oral_questions"] = q_count
        if q_count < 8:
            errors.append(f"{rel}: Oral Defence Question Bank has {q_count} top-level questions (minimum 8)")

        living_pair = next(
            ((hdr, txt) for k, (hdr, txt) in sec_map.items() if k.startswith("living syllabus frontier layer")),
            None,
        )
        if living_pair is not None:
            errors.extend(validate_living_syllabus_section(rel, living_pair[0], living_pair[1], vp, verified_iso))

    mermaid_blocks = [b for lang, b in extract_fenced_blocks(body) if lang == "mermaid"]
    metrics["mermaid_blocks"] = len(mermaid_blocks)
    if len(mermaid_blocks) < 1:
        errors.append(f"{rel}: must include at least 1 fenced ```mermaid diagram block")

    if errors:
        metrics["status"] = "FAIL"
    return errors, metrics


def write_report(
    mode: str,
    strict: bool,
    reg_errors: list[str],
    dag_errors: list[str],
    hygiene_errors: list[str],
    page_metrics: list[dict[str, Any]],
    page_errors: list[str],
    missing_pages: list[str],
) -> None:
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    hard_errors = reg_errors + dag_errors + hygiene_errors + page_errors
    all_errors = list(hard_errors)
    if strict:
        all_errors.extend([f"Missing registered page: {p}" for p in missing_pages])
    status = "PASS" if not all_errors else "FAIL"
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    passed_pages = sum(1 for m in page_metrics if m["status"] == "PASS")

    lines = [
        "# CyberHeaven University (CHU) — Verification Report",
        "",
        f"- **Generated:** `{now}`",
        f"- **Mode:** `{mode}` (`strict={strict}`)",
        f"- **Overall Status:** **{status}**",
        f"- **Registry Integrity Errors:** `{len(reg_errors)}`",
        f"- **DAG / Prerequisite Errors:** `{len(dag_errors)}`",
        f"- **Hygiene / Legacy-Code Errors:** `{len(hygiene_errors)}`",
        f"- **Pages Validated:** `{len(page_metrics)}` (`{passed_pages}` PASS, `{len(page_metrics) - passed_pages}` FAIL)",
        f"- **Missing Registered Pages:** `{len(missing_pages)}`",
        "",
        "## Constitutional Checks Summary",
        "",
        "| Check | Result | Details |",
        "| :--- | :---: | :--- |",
        f"| Registry 115-Page & Credit Arithmetic | {'PASS' if not reg_errors else 'FAIL'} | 47 B.Sc. (240 ECTS, 30/sem, exact buckets), 4 Gates, 12 Electives, 3 EAC (+16), 49 M.Sc. (120/path), 4+1 (300) |",
        f"| Prerequisite DAG & Semester Ordering | {'PASS' if not dag_errors else 'FAIL'} | NetworkX acyclicity + strictly-earlier-semester check + exact page/registry prereq sync |",
        f"| Repository Hygiene & v1.1 Code Purity | {'PASS' if not hygiene_errors else 'FAIL'} | Zero placeholders, zero Lean/Rocq proof stubs, zero stray legacy codes across docs/, labs/, registry/, scripts/ |",
        f"| Page-Level Course & Gate Template Checks | {'PASS' if not page_errors else 'FAIL'} | YAML schema, 2:1 US CH, ai_tier, last_verified, H2 order, 16 rows, 5 phases, >=8 top-level oral Qs, >=2000/1200 prose words, Living Syllabus %/date, Mermaid |",
        "",
        "## Validated Pages",
        "",
        "| Code | Path | Program | Prose Words | Schedule Rows | Oral Qs | Volatile % | Assessment | Mermaid | Status |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for m in page_metrics:
        srows = "N/A" if m["schedule_rows"] is None else str(m["schedule_rows"])
        vp = "-" if m["volatile_pct"] is None else f"{m['volatile_pct']}%"
        asum = "-" if m["assessment_sum"] is None else f"{m['assessment_sum']:.0f}%"
        lines.append(
            f"| `{m['code']}` | `{m['path']}` | `{m['program']}` | {m['words']} | {srows} | {m['oral_questions']} | {vp} | {asum} | {m['mermaid_blocks']} | **{m['status']}** |"
        )

    if all_errors:
        lines.extend(["", "## Defects & Findings", ""])
        for err in all_errors[:200]:
            lines.append(f"- {err}")
        if len(all_errors) > 200:
            lines.append(f"- ... and {len(all_errors) - 200} additional findings.")

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CHU Edition v1.1 repository.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="In full-repo mode, also fail when any of the 115 registered pages is missing.",
    )
    parser.add_argument("--report", action="store_true", help="Write Markdown summary to docs/verification/report.md.")
    parser.add_argument("--paths", nargs="*", help="Validate specific Markdown file path(s) in addition to registry/DAG.")
    parser.add_argument("--skip-images", action="store_true", help="Do not fail when referenced image files do not yet exist.")
    args = parser.parse_args()

    if not REGISTRY_PATH.exists():
        print(f"ERROR: Missing registry file {REGISTRY_PATH}", file=sys.stderr)
        return 2

    reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    reg_errors, by_code = validate_registry(reg)
    by_path = {c["path"]: c for c in reg.get("courses", []) if "path" in c}

    page_prereq_overrides: dict[str, tuple[list[str], list[str]]] = {}
    page_metrics: list[dict[str, Any]] = []
    page_errors: list[str] = []
    missing_pages: list[str] = []
    hygiene_errors: list[str] = []

    if args.paths:
        mode = f"targeted ({len(args.paths)} path(s))"
        targets = [
            (REPO_ROOT / p).resolve() if not Path(p).is_absolute() else Path(p).resolve()
            for p in args.paths
        ]
        for tp in targets:
            errs, metrics = validate_page(tp, by_code, by_path, skip_images=args.skip_images)
            page_errors.extend(errs)
            page_metrics.append(metrics)
            if tp.exists():
                fm, _, _ = parse_front_matter(tp.read_text(encoding="utf-8"))
                if fm and fm.get("code") in by_code:
                    page_prereq_overrides[fm["code"]] = (
                        list(fm.get("prerequisites") or []),
                        list(fm.get("corequisites") or []),
                    )
        # Always check registry/courses.yaml hygiene too
        hygiene_errors.extend(check_text_hygiene(REGISTRY_PATH, REGISTRY_PATH.read_text(encoding="utf-8")))
    else:
        mode = "full-repo"
        checked_rels: set[str] = set()
        for c in reg.get("courses", []):
            p = REPO_ROOT / c["path"]
            if not p.exists():
                missing_pages.append(c["path"])
                continue
            checked_rels.add(norm_rel(p))
            errs, metrics = validate_page(p, by_code, by_path, skip_images=args.skip_images)
            page_errors.extend(errs)
            page_metrics.append(metrics)
            fm, _, _ = parse_front_matter(p.read_text(encoding="utf-8"))
            if fm and fm.get("code") in by_code:
                page_prereq_overrides[fm["code"]] = (
                    list(fm.get("prerequisites") or []),
                    list(fm.get("corequisites") or []),
                )

        # Scan all remaining docs/, labs/, registry/, scripts/ for placeholders, legacy codes, and proof stubs
        hygiene_errors.extend(scan_repo_tree_hygiene(skip_rels=checked_rels))

    dag_errors = validate_dag(by_code, page_prereq_overrides)

    if args.report:
        write_report(
            mode,
            bool(args.strict),
            reg_errors,
            dag_errors,
            hygiene_errors,
            page_metrics,
            page_errors,
            missing_pages,
        )

    hard_errors = len(reg_errors) + len(dag_errors) + len(hygiene_errors) + len(page_errors)
    missing_fail = len(missing_pages) if (not args.paths and args.strict) else 0

    print(f"CHU v1.1 Validator ({mode})")
    print(f"  Registry errors : {len(reg_errors)}")
    print(f"  DAG errors      : {len(dag_errors)}")
    print(f"  Hygiene errors  : {len(hygiene_errors)}")
    print(f"  Pages checked   : {len(page_metrics)} (errors: {len(page_errors)})")
    if not args.paths:
        print(f"  Missing pages   : {len(missing_pages)} / 115")

    for err in reg_errors + dag_errors + hygiene_errors + page_errors:
        print(f"  [ERROR] {err}")
    if missing_fail:
        for mp in missing_pages[:20]:
            print(f"  [MISSING] {mp}")
        if len(missing_pages) > 20:
            print(f"  [MISSING] ... and {len(missing_pages) - 20} more")

    if hard_errors > 0 or missing_fail > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
