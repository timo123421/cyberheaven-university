#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — AI Image Ingestion & Atomic Manifest Updater (v1.1)

Converts raw generated AI images (PNG/JPEG/WebP) into CHU-compliant WebP assets
(<= 1600px longest edge, quality 82-88, sRGB RGB, stripped metadata) at the exact
canonical path, and atomically updates docs/assets/images/manifest.json with
"source": "ai" (replacing "procedural" in place).
"""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from pathlib import Path
from typing import Any

from PIL import Image

MAX_SIDE = 1600


def atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".manifest_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise


def fit_and_save_webp(
    src_path: Path,
    dst_path: Path,
    quality: int = 86,
    max_side: int = MAX_SIDE,
    enforce_16_9: bool = False,
) -> tuple[int, int, float]:
    if not src_path.exists():
        raise FileNotFoundError(f"Raw AI image not found: {src_path}")

    with Image.open(src_path) as im:
        im.load()
        if im.mode in ("RGBA", "LA", "P"):
            bg = Image.new("RGB", im.size, (11, 19, 43))
            converted = im.convert("RGBA")
            bg.paste(converted, mask=converted.split()[-1])
            img = bg
        else:
            img = im.convert("RGB")

    w, h = img.size
    if enforce_16_9:
        target_ratio = 16.0 / 9.0
        cur_ratio = w / float(h)
        if abs(cur_ratio - target_ratio) > 0.02:
            if cur_ratio > target_ratio:
                new_w = int(round(h * target_ratio))
                left = (w - new_w) // 2
                img = img.crop((left, 0, left + new_w, h))
            else:
                new_h = int(round(w / target_ratio))
                top = (h - new_h) // 2
                img = img.crop((0, top, w, top + new_h))
            w, h = img.size

    if max(w, h) > max_side:
        scale = max_side / float(max(w, h))
        new_size = (int(round(w * scale)), int(round(h * scale)))
        img = img.resize(new_size, Image.Resampling.LANCZOS)

    dst_path.parent.mkdir(parents=True, exist_ok=True)
    q = max(82, min(88, quality))
    tmp_webp = dst_path.with_suffix(".webp.tmp")
    try:
        img.save(tmp_webp, format="WEBP", quality=q, method=6)
        size_kb = tmp_webp.stat().st_size / 1024.0
        if size_kb > 300.0 and q > 82:
            for try_q in (84, 82):
                img.save(tmp_webp, format="WEBP", quality=try_q, method=6)
                size_kb = tmp_webp.stat().st_size / 1024.0
                if size_kb <= 300.0:
                    break
        os.replace(tmp_webp, dst_path)
    except Exception:
        if tmp_webp.exists():
            tmp_webp.unlink()
        raise

    return img.size[0], img.size[1], round(size_kb, 1)


def load_prompt_index(prompts_path: Path) -> dict[str, dict[str, Any]]:
    if not prompts_path.exists():
        return {}
    data = json.loads(prompts_path.read_text(encoding="utf-8"))
    return {item["id"]: item for item in data.get("assets", [])}


def ingest_one(
    repo_root: Path,
    manifest: dict[str, Any],
    prompt_index: dict[str, dict[str, Any]],
    asset_id: str,
    raw_input: Path,
    target_rel: str | None = None,
    category: str | None = None,
    prompt: str | None = None,
    quality: int = 86,
    verified: bool = False,
    enforce_16_9: bool = False,
) -> dict[str, Any]:
    prev = manifest.get(asset_id, {})
    meta = prompt_index.get(asset_id, {})

    rel_path = target_rel or prev.get("path") or meta.get("path")
    if not rel_path:
        raise ValueError(f"Cannot resolve target path for '{asset_id}'; pass --target or register in manifest/ai_prompts.json")
    rel_path = rel_path.replace("\\", "/")

    resolved_cat = category or prev.get("category") or meta.get("category") or "institution"
    resolved_prompt = prompt or prev.get("prompt") or meta.get("prompt") or ""

    dst_file = repo_root / rel_path
    w, h, size_kb = fit_and_save_webp(
        src_path=raw_input,
        dst_path=dst_file,
        quality=quality,
        enforce_16_9=enforce_16_9,
    )

    entry = {
        "path": rel_path,
        "width": w,
        "height": h,
        "size_kb": size_kb,
        "prompt": resolved_prompt,
        "category": resolved_cat,
        "source": "ai",
        "verified": bool(verified),
    }
    manifest[asset_id] = entry
    return entry


def main() -> None:
    parser = argparse.ArgumentParser(description="Ingest raw AI image(s) into CHU WebP library & manifest.json")
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[4])
    parser.add_argument("--manifest", type=Path, default=None, help="Override manifest.json path")
    parser.add_argument("--prompts", type=Path, default=Path(__file__).with_name("ai_prompts.json"))
    parser.add_argument("--id", dest="asset_id", help="Single asset ID (e.g., MTH-121, hero-campus)")
    parser.add_argument("--input", dest="raw_input", type=Path, help="Path to raw AI PNG/JPEG/WebP")
    parser.add_argument("--target", dest="target_rel", help="Optional repo-relative target WebP path")
    parser.add_argument("--category", help="Optional category override")
    parser.add_argument("--prompt", help="Optional prompt override")
    parser.add_argument("--batch", type=Path, help="JSON file mapping asset_id -> raw_image_path (or list of objects)")
    parser.add_argument("--quality", type=int, default=86, help="WebP quality (82-88)")
    parser.add_argument("--verified", action="store_true", help="Mark ingested asset(s) as verified=true after visual review")
    parser.add_argument("--enforce-16-9", action="store_true", help="Center-crop source to 16:9 if aspect differs")
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    manifest_path = (args.manifest or (repo_root / "docs/assets/images/manifest.json")).resolve()
    manifest: dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    prompt_index = load_prompt_index(args.prompts)

    jobs: list[dict[str, Any]] = []
    if args.batch:
        raw_batch = json.loads(args.batch.read_text(encoding="utf-8"))
        if isinstance(raw_batch, dict):
            for k, v in raw_batch.items():
                jobs.append({"id": k, "input": Path(v)})
        elif isinstance(raw_batch, list):
            for row in raw_batch:
                jobs.append({
                    "id": row["id"],
                    "input": Path(row["input"]),
                    "target": row.get("target"),
                    "category": row.get("category"),
                    "prompt": row.get("prompt"),
                    "verified": row.get("verified", args.verified),
                })
        else:
            raise ValueError("--batch JSON must be an object or array")
    elif args.asset_id and args.raw_input:
        jobs.append({
            "id": args.asset_id,
            "input": args.raw_input,
            "target": args.target_rel,
            "category": args.category,
            "prompt": args.prompt,
            "verified": args.verified,
        })
    else:
        parser.error("Provide either (--id and --input) or --batch <file.json>")

    for job in jobs:
        entry = ingest_one(
            repo_root=repo_root,
            manifest=manifest,
            prompt_index=prompt_index,
            asset_id=job["id"],
            raw_input=job["input"],
            target_rel=job.get("target"),
            category=job.get("category"),
            prompt=job.get("prompt"),
            quality=args.quality,
            verified=bool(job.get("verified", args.verified)),
            enforce_16_9=args.enforce_16_9,
        )
        print(
            f"[ai-ingested] {job['id']:16s} -> {entry['path']} "
            f"({entry['width']}x{entry['height']}, {entry['size_kb']} KB, verified={entry['verified']})"
        )

    atomic_write_json(manifest_path, manifest)
    print(f"Manifest updated atomically at {manifest_path}")


if __name__ == "__main__":
    main()
