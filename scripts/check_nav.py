#!/usr/bin/env python3
"""
Verify exact 1:1 coverage between authored Markdown pages under docs/
(excluding charter/source/**, framework/**, and generated campus/courses/<code-lower>.md)
and mkdocs.yml nav:.

When docs/campus/courses/ exists, also verifies that campus/courses/index.md is in nav
and all 115 generated course assessment pages match registry/courses.yaml (unless partial).

Fails (exit 1) if any page is missing from nav, duplicated in nav, or dead (missing on disk).
"""
from __future__ import annotations

import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
MKDOCS_PATH = REPO_ROOT / "mkdocs.yml"
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
EXCLUDED_PREFIXES = ("charter/source/", "framework/")


class MkDocsSafeLoader(yaml.SafeLoader):
    """SafeLoader that ignores MkDocs !!python/name:* tags without executing code."""


def _ignore_python_tag(loader: yaml.SafeLoader, tag_suffix: str, node: yaml.Node) -> str:
    return f"!python/{tag_suffix}:{loader.construct_scalar(node)}"


MkDocsSafeLoader.add_multi_constructor("tag:yaml.org,2002:python/", _ignore_python_tag)


def extract_nav_paths(node: Any) -> list[str]:
    paths: list[str] = []
    if isinstance(node, str):
        if node.endswith(".md"):
            paths.append(node.replace("\\", "/").lstrip("./"))
    elif isinstance(node, list):
        for item in node:
            paths.extend(extract_nav_paths(item))
    elif isinstance(node, dict):
        for val in node.values():
            paths.extend(extract_nav_paths(val))
    return paths


def is_generated_campus_course_page(rel: str) -> bool:
    return rel.startswith("campus/courses/") and rel != "campus/courses/index.md"


def main() -> int:
    if not MKDOCS_PATH.exists():
        print(f"ERROR: Missing {MKDOCS_PATH}", file=sys.stderr)
        return 2

    cfg = yaml.load(MKDOCS_PATH.read_text(encoding="utf-8"), Loader=MkDocsSafeLoader)
    nav = cfg.get("nav")
    if not isinstance(nav, list):
        print("ERROR: mkdocs.yml missing top-level 'nav:' list", file=sys.stderr)
        return 1

    nav_paths = extract_nav_paths(nav)
    counts = Counter(nav_paths)
    duplicates = sorted(p for p, n in counts.items() if n > 1)

    all_disk_paths = sorted(
        p.relative_to(DOCS_DIR).as_posix()
        for p in DOCS_DIR.rglob("*.md")
        if not p.relative_to(DOCS_DIR).as_posix().startswith(EXCLUDED_PREFIXES)
    )
    gen_campus_pages = [p for p in all_disk_paths if is_generated_campus_course_page(p)]
    disk_paths = [p for p in all_disk_paths if not is_generated_campus_course_page(p)]

    disk_set = set(disk_paths)
    nav_set = set(nav_paths)

    missing = sorted(disk_set - nav_set)
    dead = sorted(nav_set - disk_set)

    campus_errors: list[str] = []
    if gen_campus_pages and REGISTRY_PATH.exists():
        reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
        expected_campus = {f"campus/courses/{c['code'].lower()}.md" for c in reg.get("courses", [])}
        actual_campus = set(gen_campus_pages)
        stray = sorted(actual_campus - expected_campus)
        if stray:
            campus_errors.append(f"Unregistered campus course pages: {stray[:10]}")
        if len(actual_campus) == len(expected_campus):
            pass  # Complete 115/115
        elif len(actual_campus) > 1:
            # Allow 1-page smoke test, flag partial mismatch if >1 and <115
            missing_c = sorted(expected_campus - actual_campus)
            campus_errors.append(
                f"Generated campus/courses/*.md incomplete: {len(actual_campus)}/{len(expected_campus)} (missing e.g. {missing_c[:5]})"
            )

    top_groups = [
        next(iter(item.keys())) if isinstance(item, dict) else str(item)
        for item in nav
    ]

    print(
        f"CHU Nav Audit: {len(top_groups)} top-level groups, {len(nav_paths)} nav entries "
        f"({len(nav_set)} unique), {len(disk_paths)} authored docs/*.md on disk"
        + (f" (+ {len(gen_campus_pages)} generated campus/courses/*.md)." if gen_campus_pages else ".")
    )
    print(f"  Missing from nav : {len(missing)}")
    print(f"  Duplicate in nav : {len(duplicates)}")
    print(f"  Dead nav paths   : {len(dead)}")

    for p in missing:
        print(f"  [MISSING] {p}")
    for p in duplicates:
        print(f"  [DUPLICATE] {p} (appears {counts[p]} times)")
    for p in dead:
        print(f"  [DEAD] {p}")
    for err in campus_errors:
        print(f"  [CAMPUS] {err}")

    if missing or duplicates or dead or campus_errors:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
