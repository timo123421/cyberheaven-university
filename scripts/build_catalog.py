#!/usr/bin/env python3
"""Generate docs/catalog/ program tables from registry/courses.yaml."""
from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
CATALOG_DIR = REPO_ROOT / "docs" / "catalog"


def fmt_sem(sem: Any) -> str:
    if isinstance(sem, list):
        return "/".join(f"S{s}" for s in sem)
    return "Pre" if sem == 0 else f"S{sem}"


def course_link(c: dict[str, Any]) -> str:
    target = REPO_ROOT / c["path"]
    code = c["code"]
    if target.exists():
        rel = "../" + c["path"].removeprefix("docs/")
        return f"[`{code}`]({rel})"
    return f"`{code}`"


def render_table(rows: list[dict[str, Any]], include_track: bool = False) -> list[str]:
    if include_track:
        lines = [
            "| Sem | Track | Code | Title | ECTS | US CH | AI Tier | Labs | Prerequisites |",
            "| :-: | :-: | :--- | :--- | :-: | :-: | :-: | :--- | :--- |",
        ]
    else:
        lines = [
            "| Sem | Code | Title | Disc. | ECTS | US CH | AI Tier | Labs | Prerequisites |",
            "| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :--- | :--- |",
        ]
    for c in rows:
        prereqs = ", ".join(f"`{p}`" for p in (c.get("prerequisites") or [])) or "—"
        labs = ", ".join(c.get("labs") or []) or "—"
        if include_track:
            lines.append(
                f"| {fmt_sem(c['semester'])} | {c.get('track', '—')} | {course_link(c)} | {c['title']} | {c['ects']} | {c['us_ch']:.1f} | {c['ai_tier']} | {labs} | {prereqs} |"
            )
        else:
            lines.append(
                f"| {fmt_sem(c['semester'])} | {course_link(c)} | {c['title']} | `{c['discipline']}` | {c['ects']} | {c['us_ch']:.1f} | {c['ai_tier']} | {labs} | {prereqs} |"
            )
    return lines


def main() -> int:
    CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    courses: list[dict[str, Any]] = reg["courses"]

    bsc = [c for c in courses if c["program"] == "bsc"]
    gates = [c for c in courses if c["program"] == "gate"]
    electives = [c for c in courses if c["program"] == "elective"]
    eac = [c for c in courses if c["program"] == "eac"]
    msc = [c for c in courses if c["program"] == "msc"]

    # 1. Catalog Index
    idx_lines = [
        "# Master Course Catalog (Edition v1.1)",
        "",
        "Auto-generated from `registry/courses.yaml` (`115` registered academic units). Links activate automatically as each course pack lands in the repository.",
        "",
        "## Registry Summary",
        "",
        "| Program Segment | Registered Pages | Credit Structure | Catalog Page |",
        "| :--- | :-: | :--- | :--- |",
        f"| **B.Sc. ASCE Core** | `{len(bsc)}` | `240 ECTS` / `120.0 US CH` (2:1), `30 ECTS/sem` | [B.Sc. ASCE Catalog](bsc-catalog.md) |",
        f"| **Qualifying Gates (I–IV)** | `{len(gates)}` | `0 ECTS` (mandatory annual progression hurdles) | [B.Sc. ASCE Catalog](bsc-catalog.md#qualifying-gates-iiv) |",
        f"| **B.Sc. Technical Electives** | `{len(electives)}` | `3 ECTS` / `1.5 US CH` each (fills `ELC-4xx-A/B`) | [Electives & EAC Physics](electives-eac-catalog.md) |",
        f"| **Optional ABET EAC Physics** | `{len(eac)}` | `+16 ECTS` outside 240 core (`256 ECTS` total) | [Electives & EAC Physics](electives-eac-catalog.md#optional-abet-eac-physics-dual-track-16-ects) |",
        f"| **M.Sc. FCAD** | `{len(msc)}` | `120 ECTS` / `60.0 US CH` per path (6 Tracks A–F) | [M.Sc. FCAD Catalog](msc-catalog.md) |",
        f"| **Prerequisite DAGs** | — | Acyclic dependency graphs (B.Sc. Y1–Y4 & M.Sc. A–F) | [Prerequisite DAGs](prerequisite-dags.md) |",
        f"| **Total** | **`{len(courses)}`** | Verified by `scripts/validate.py` | — |",
        "",
    ]
    (CATALOG_DIR / "index.md").write_text("\n".join(idx_lines), encoding="utf-8")

    # 2. B.Sc. Catalog
    disc_counts = Counter()
    for c in bsc:
        disc_counts[c["discipline"]] += c["ects"]
    bsc_lines = [
        "# B.Sc. ASCE Course Catalog (47 Units, 240 ECTS)",
        "",
        "Four-year **Bachelor of Science in Adversarial Systems & Cybersecurity Engineering** (`240 ECTS` / `120.0 US CH` at `2:1`).",
        "",
        "## Discipline Credit Buckets",
        "",
        "| Discipline | ECTS | US CH (2:1) | Share |",
        "| :---: | :-: | :-: | :-: |",
    ]
    for d in ["MTH", "STA", "PRG", "NET", "SYS", "SEC", "AIS", "GLP", "FRG", "ELC", "PHX"]:
        e = disc_counts[d]
        bsc_lines.append(f"| `{d}` | {e} | {e / 2:.1f} | {e / 240 * 100:.1f}% |")
    bsc_lines.append("| **Total** | **240** | **120.0** | **100.0%** |")
    bsc_lines.append("")

    by_sem: dict[int, list[dict[str, Any]]] = defaultdict(list)
    for c in bsc:
        by_sem[int(c["semester"])].append(c)
    for sem in range(1, 9):
        year = (sem + 1) // 2
        sem_ects = sum(c["ects"] for c in by_sem[sem])
        bsc_lines.extend(
            [
                f"## Year {year} — Semester {sem} ({sem_ects} ECTS)",
                "",
                *render_table(by_sem[sem]),
                "",
            ]
        )

    bsc_lines.extend(
        [
            "## Qualifying Gates (I–IV)",
            "",
            *render_table(gates),
            "",
        ]
    )
    (CATALOG_DIR / "bsc-catalog.md").write_text("\n".join(bsc_lines), encoding="utf-8")

    # 3. Electives & EAC Catalog
    elc_lines = [
        "# B.Sc. Technical Electives & Optional ABET EAC Physics Track",
        "",
        "## Technical Concentration Elective Bank (`ELC-401..ELC-412`, 3 ECTS each)",
        "",
        "B.Sc. students select two courses from this bank to satisfy `ELC-4xx-A` (Semester 7) and `ELC-4xx-B` (Semester 8). Honors `4+1` candidates may substitute approved M.Sc. core/track units under the dual-credit Year 4 plan.",
        "",
        *render_table(electives),
        "",
        "## Optional ABET EAC Physics Dual-Track (+16 ECTS)",
        "",
        "Adds `16 ECTS` of calculus-based physics and semiconductor/photonics laboratory science outside the `240 ECTS` core (`256 ECTS` total), combining with `39 ECTS` dedicated `MTH+STA` and `5 ECTS` embedded physics (`SYS-111`, `NET-211`, `SYS-321`) to satisfy ABET EAC's `30 US CH` (`60 ECTS` at 2:1) math & basic sciences requirement.",
        "",
        *render_table(eac),
        "",
    ]
    (CATALOG_DIR / "electives-eac-catalog.md").write_text("\n".join(elc_lines), encoding="utf-8")

    # 4. M.Sc. Catalog
    msc_bridge = [c for c in msc if c["discipline"] == "MSC-BRIDGE"]
    msc_core = [c for c in msc if c["discipline"] == "MSC-CORE"]
    msc_sems = [c for c in msc if c["discipline"] == "MSC-SEM"]
    msc_cap = [c for c in msc if c["discipline"] == "MSC-CAP"]

    track_names = {
        "A": "Autonomous AI Security & Cyber Reasoning Systems",
        "B": "Post-Quantum Cryptography & Privacy-Enhancing Technologies",
        "C": "Silicon, Cyber-Physical Systems & Space Security",
        "D": "Formal Verification, Verified OS & Compilers",
        "E": "Offensive Research, Threat Intelligence & Supply Chain",
        "F": "Cyber Resilience, Law, Governance & Crisis Command",
    }

    msc_lines = [
        "# M.Sc. FCAD Course Catalog (49 Units, 120 ECTS per Path)",
        "",
        "Two-year **Master of Science in Frontier Cybersecurity & Autonomous Defense**: `20 ECTS` Universal Core + `30 ECTS` Specialization Track (A–F) + `20 ECTS` Cross-Track Seminars (`>= 1` outside own track) + `20 ECTS` Graduate Residency (`CHU-701`) + `30 ECTS` Thesis / Landmark Artifact (`CHU-702`) = **`120 ECTS` (`60.0 US CH` at 2:1)**.",
        "",
        "## Pre-Term Diagnostic Bridge (0 ECTS)",
        "",
        *render_table(msc_bridge),
        "",
        "## Universal Core (`CHU-501..CHU-504`, 20 ECTS)",
        "",
        *render_table(msc_core),
        "",
    ]
    for letter, tname in track_names.items():
        tc = [c for c in msc if c.get("track") == letter]
        msc_lines.extend(
            [
                f"## Track {letter}: {tname} (30 ECTS)",
                "",
                *render_table(tc, include_track=True),
                "",
            ]
        )

    msc_lines.extend(
        [
            "## Cross-Track Seminars (`CHU-6S1..CHU-6S6`, 5 ECTS each; 20 ECTS required)",
            "",
            *render_table(msc_sems),
            "",
            "## Graduate Residency & Thesis (`CHU-701`, `CHU-702`, 50 ECTS)",
            "",
            *render_table(msc_cap),
            "",
        ]
    )
    (CATALOG_DIR / "msc-catalog.md").write_text("\n".join(msc_lines), encoding="utf-8")

    print(f"Generated catalog pages in {CATALOG_DIR} for {len(courses)} courses.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
