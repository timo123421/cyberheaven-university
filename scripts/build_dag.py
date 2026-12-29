#!/usr/bin/env python3
"""Generate Mermaid prerequisite DAGs per B.Sc. year and M.Sc. track in docs/catalog/prerequisite-dags.md."""
from __future__ import annotations

from pathlib import Path
from typing import Any

import networkx as nx
import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
OUT_PATH = REPO_ROOT / "docs" / "catalog" / "prerequisite-dags.md"


def node_id(code: str) -> str:
    return code.replace("-", "_")


def short_label(c: dict[str, Any]) -> str:
    title = c["title"]
    if len(title) > 34:
        title = title[:31].rstrip() + "..."
    title = title.replace('"', "'")
    return f'{node_id(c["code"])}["{c["code"]}: {title}"]'


def render_mermaid_subgraph(
    title: str,
    nodes: list[dict[str, Any]],
    by_code: dict[str, dict[str, Any]],
) -> list[str]:
    node_codes = {c["code"] for c in nodes}
    external_prereqs: set[str] = set()
    edges: list[tuple[str, str, bool]] = []

    for c in nodes:
        for p in c.get("prerequisites") or []:
            if p not in by_code:
                continue
            edges.append((p, c["code"], False))
            if p not in node_codes:
                external_prereqs.add(p)
        for co in c.get("corequisites") or []:
            if co in node_codes:
                edges.append((co, c["code"], True))

    lines = [
        f"## {title}",
        "",
        "```mermaid",
        "flowchart LR",
    ]
    if external_prereqs:
        lines.append('    subgraph Prior["Prior Prerequisites"]')
        for p in sorted(external_prereqs):
            lines.append(f"        {short_label(by_code[p])}")
        lines.append("    end")

    # Group nodes by semester
    sems = sorted({(c["semester"] if isinstance(c["semester"], int) else min(c["semester"])) for c in nodes})
    for s in sems:
        s_nodes = [
            c
            for c in nodes
            if (c["semester"] if isinstance(c["semester"], int) else min(c["semester"])) == s
        ]
        s_label = "Pre-Term" if s == 0 else f"Semester {s}"
        lines.append(f'    subgraph S{s}["{s_label}"]')
        for c in s_nodes:
            lines.append(f"        {short_label(c)}")
        lines.append("    end")

    for src, dst, is_co in edges:
        arrow = "-.->" if is_co else "-->"
        lines.append(f"    {node_id(src)} {arrow} {node_id(dst)}")

    lines.extend(["```", ""])
    return lines


def main() -> int:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    courses: list[dict[str, Any]] = reg["courses"]
    by_code = {c["code"]: c for c in courses}

    # Verify global DAG acyclicity
    g = nx.DiGraph()
    for c in courses:
        g.add_node(c["code"])
        for p in c.get("prerequisites") or []:
            g.add_edge(p, c["code"])
    if not nx.is_directed_acyclic_graph(g):
        raise SystemExit("ERROR: Prerequisite graph contains cycles!")

    lines = [
        "# Prerequisite Dependency Graphs (DAGs)",
        "",
        f"Auto-generated from `registry/courses.yaml` (`{g.number_of_nodes()}` nodes, `{g.number_of_edges()}` directed prerequisite edges, verified **acyclic** via NetworkX). Solid arrows denote strictly earlier-semester prerequisites; dashed arrows denote same-semester Gate co-requisites.",
        "",
    ]

    # B.Sc. Years 1-4 (including Gates)
    for year in range(1, 5):
        s_pair = {2 * year - 1, 2 * year}
        y_nodes = [
            c
            for c in courses
            if c["program"] in {"bsc", "gate"} and c["semester"] in s_pair
        ]
        lines.extend(render_mermaid_subgraph(f"B.Sc. ASCE — Year {year} (Semesters {2*year-1}–{2*year})", y_nodes, by_code))

    # Electives & EAC
    elc_nodes = [c for c in courses if c["program"] in {"elective", "eac"}]
    lines.extend(render_mermaid_subgraph("B.Sc. Technical Electives & Optional EAC Physics", elc_nodes, by_code))

    # M.Sc. Core, Seminars & Capstone
    msc_base = [c for c in courses if c["program"] == "msc" and not c.get("track")]
    lines.extend(render_mermaid_subgraph("M.Sc. FCAD — Bridge, Universal Core, Seminars & Capstone", msc_base, by_code))

    # M.Sc. Tracks A-F
    track_names = {
        "A": "Track A — Autonomous AI Security & CRS",
        "B": "Track B — PQC & Privacy-Enhancing Technologies",
        "C": "Track C — Silicon, CPS & Space Security",
        "D": "Track D — Formal Verification, Verified OS & Compilers",
        "E": "Track E — Offensive Research, CTI & Supply Chain",
        "F": "Track F — Cyber Resilience, Law, Governance & Crisis",
    }
    for letter, label in track_names.items():
        t_nodes = [c for c in courses if c.get("track") == letter]
        lines.extend(render_mermaid_subgraph(f"M.Sc. FCAD — {label}", t_nodes, by_code))

    OUT_PATH.write_text("\n".join(lines), encoding="utf-8")
    print(f"Generated prerequisite DAGs at {OUT_PATH} ({g.number_of_nodes()} nodes, {g.number_of_edges()} edges).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
