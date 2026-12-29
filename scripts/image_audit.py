#!/usr/bin/env python3
"""
Audit all images across docs/ and docs/assets/images/ against:
1. Existence on disk for every referenced raster image AND vector .svg chart
2. Maximum edge <= 1600px (via Pillow) for raster images
3. Presence in docs/assets/images/manifest.json with valid source ("procedural" | "ai") for raster images
4. Zero unreferenced raster images in docs/assets/images/{courses,institution}/ (unless --allow-unreferenced)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from typing import Any

import yaml
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
IMAGES_DIR = DOCS_DIR / "assets" / "images"
MANIFEST_PATH = IMAGES_DIR / "manifest.json"
MAX_DIM = 1600
VALID_SOURCES = {"procedural", "ai"}
IMAGE_EXTS = {".webp", ".png", ".jpg", ".jpeg", ".gif"}

# Images legitimately consumed outside Markdown (source artwork for the hero motion film /
# poster rendered by docs/assets/images/_pipeline/build_videos.py and served via overrides/home.html).
HTML_SERVED_IMAGES = {"docs/assets/images/institution/hero-campus.webp"}

MD_IMAGE_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")


def norm_rel(p: Path) -> str:
    return p.resolve().relative_to(REPO_ROOT).as_posix()


def extract_referenced_images(md_files: list[Path]) -> list[tuple[Path, str]]:
    refs: list[tuple[Path, str]] = []
    for md in md_files:
        text = md.read_text(encoding="utf-8", errors="ignore")
        if text.startswith("---"):
            parts = text.split("---", 2)
            if len(parts) >= 3:
                try:
                    fm = yaml.safe_load(parts[1])
                except yaml.YAMLError:
                    fm = None
                if isinstance(fm, dict) and isinstance(fm.get("image"), str) and fm["image"].strip():
                    refs.append((md, fm["image"].strip()))
        for m in MD_IMAGE_RE.finditer(text):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "data:")):
                continue
            refs.append((md, target))
    return refs


def load_manifest() -> tuple[dict[str, dict[str, Any]], list[str]]:
    errors: list[str] = []
    by_path: dict[str, dict[str, Any]] = {}
    if not MANIFEST_PATH.exists():
        errors.append(f"Missing image manifest: {norm_rel(MANIFEST_PATH)}")
        return by_path, errors
    try:
        data = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"Invalid JSON in manifest.json: {exc}")
        return by_path, errors

    items: list[tuple[str, Any]] = []
    if isinstance(data, dict):
        if "assets" in data and isinstance(data["assets"], dict):
            items = list(data["assets"].items())
        elif "assets" in data and isinstance(data["assets"], list):
            items = [(str(i), v) for i, v in enumerate(data["assets"])]
        else:
            items = [(k, v) for k, v in data.items() if isinstance(v, dict)]
    elif isinstance(data, list):
        items = [(str(i), v) for i, v in enumerate(data)]

    for key, item in items:
        if not isinstance(item, dict):
            continue
        raw_p = item.get("path")
        if not isinstance(raw_p, str) or not raw_p.strip():
            errors.append(f"manifest.json entry '{key}' missing 'path'")
            continue
        p = raw_p.replace("\\", "/").lstrip("./")
        if not p.startswith("docs/"):
            candidate = "docs/" + p.lstrip("/")
            if (REPO_ROOT / candidate).exists() or p.startswith("assets/"):
                p = candidate
        src = item.get("source")
        if src not in VALID_SOURCES:
            errors.append(
                f"manifest.json entry '{key}' ({p}): 'source' must be one of {sorted(VALID_SOURCES)}, got {src!r}"
            )
        by_path[p] = item

    return by_path, errors


def discover_disk_images() -> set[str]:
    found: set[str] = set()
    if not IMAGES_DIR.exists():
        return found
    for p in IMAGES_DIR.rglob("*"):
        if not p.is_file():
            continue
        if "_pipeline" in p.parts:
            continue
        if p.suffix.lower() in IMAGE_EXTS:
            found.add(norm_rel(p))
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit CHU referenced and stored images.")
    parser.add_argument("--paths", nargs="*", help="Limit reference scan to specific Markdown file(s).")
    parser.add_argument(
        "--allow-unreferenced",
        action="store_true",
        help="Do not fail when images exist on disk or in manifest without a doc reference.",
    )
    args = parser.parse_args()

    if args.paths:
        md_files = [
            (REPO_ROOT / p).resolve() if not Path(p).is_absolute() else Path(p).resolve()
            for p in args.paths
        ]
    else:
        md_files = [
            p
            for p in sorted(DOCS_DIR.rglob("*.md"))
            if not norm_rel(p).startswith(("docs/charter/source/", "docs/framework/", "docs/verification/"))
        ]

    manifest_by_path, errors = load_manifest()
    refs = extract_referenced_images(md_files)
    referenced_raster_paths: set[str] = set()
    checked_raster_imgs: set[str] = set()
    checked_svg_charts: set[str] = set()

    for md, rel_img in refs:
        resolved = (md.parent / rel_img).resolve()
        try:
            repo_rel = norm_rel(resolved)
        except ValueError:
            errors.append(f"{norm_rel(md)}: image escapes repo root: {rel_img}")
            continue

        if not resolved.exists():
            errors.append(f"{norm_rel(md)}: missing referenced image '{rel_img}' ({repo_rel})")
            continue

        # Vector SVG charts (e.g. docs/assets/charts/*.svg): verify existence & valid non-empty XML/SVG, skip Pillow/manifest
        if resolved.suffix.lower() == ".svg":
            if repo_rel not in checked_svg_charts:
                checked_svg_charts.add(repo_rel)
                raw_svg = resolved.read_text(encoding="utf-8", errors="strict").strip()
                if not raw_svg:
                    errors.append(f"{repo_rel}: SVG file is empty")
                else:
                    try:
                        root = ET.fromstring(raw_svg)
                        if not root.tag.lower().endswith("svg"):
                            errors.append(f"{repo_rel}: XML root tag '{root.tag}' is not <svg>")
                    except ET.ParseError as exc:
                        errors.append(f"{repo_rel}: invalid XML/SVG: {exc}")
            continue

        referenced_raster_paths.add(repo_rel)
        if repo_rel not in checked_raster_imgs:
            checked_raster_imgs.add(repo_rel)
            try:
                with Image.open(resolved) as im:
                    w, h = im.size
                    if max(w, h) > MAX_DIM:
                        errors.append(f"{repo_rel}: image dimensions {w}x{h} exceed max {MAX_DIM}px")
            except Exception as exc:
                errors.append(f"{repo_rel}: failed to open image with Pillow: {exc}")

            if repo_rel.startswith("docs/assets/images/") and repo_rel not in manifest_by_path:
                errors.append(f"{repo_rel}: image not listed in {norm_rel(MANIFEST_PATH)}")

    # Check disk raster images for unlisted, oversized, or unreferenced files (full repo mode)
    disk_images = discover_disk_images()
    if not args.paths:
        for img_rel in sorted(disk_images):
            if img_rel not in manifest_by_path:
                errors.append(f"{img_rel}: exists on disk but is unlisted in {norm_rel(MANIFEST_PATH)}")
            if img_rel not in checked_raster_imgs:
                try:
                    with Image.open(REPO_ROOT / img_rel) as im:
                        w, h = im.size
                        if max(w, h) > MAX_DIM:
                            errors.append(f"{img_rel}: image dimensions {w}x{h} exceed max {MAX_DIM}px")
                except Exception as exc:
                    errors.append(f"{img_rel}: failed to open image with Pillow: {exc}")
            if (
                not args.allow_unreferenced
                and img_rel not in referenced_raster_paths
                and img_rel not in HTML_SERVED_IMAGES
            ):
                errors.append(f"{img_rel}: unreferenced image file (no Markdown doc references it)")

        # Check manifest entries point to existing files
        for m_path in sorted(manifest_by_path):
            if not (REPO_ROOT / m_path).exists():
                errors.append(f"{m_path}: listed in manifest.json but missing on disk")

    source_counts: Counter[str] = Counter()
    for entry in manifest_by_path.values():
        src = entry.get("source", "unknown")
        source_counts[str(src)] += 1

    print(
        f"CHU Image Audit: {len(md_files)} doc(s), {len(refs)} reference(s), "
        f"{len(referenced_raster_paths)} unique raster referenced, {len(checked_svg_charts)} unique SVG chart(s) verified, "
        f"{len(disk_images)} raster on disk, {len(manifest_by_path)} in manifest."
    )
    print(
        f"  Manifest sources -> procedural: {source_counts.get('procedural', 0)}, "
        f"ai: {source_counts.get('ai', 0)}"
        + (
            f", invalid: {sum(v for k, v in source_counts.items() if k not in VALID_SOURCES)}"
            if any(k not in VALID_SOURCES for k in source_counts)
            else ""
        )
    )
    for e in errors:
        print(f"  [ERROR] {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
