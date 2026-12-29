#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Deterministic Procedural Cover Pipeline & CLI (v1.1)

Dispatches:
- Exact preserved Wave 0 flagship covers (`MTH-121`, `hero-campus`, `lab-tartarus`,
  `track-a-ai-crs`, `gate-1`) via motifs_wave0.py (100% pixel-identical reproducibility)
- High-craft, strongly seed-varied discipline & M.Sc. track/core/seminar/capstone/elective/
  physics motifs via motifs_disciplines.py
- Dedicated bespoke architectural cutaways for all 8 HeavenForge Labs & all 4 Qualifying
  Gates via motifs_labs_gates.py

HARD INVARIANT: ZERO text, letters, numbers, fonts, or glyphs anywhere in any image.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import sys
from pathlib import Path
from typing import Any

# Guarantee sibling imports work regardless of current working directory
_PIPELINE_DIR = Path(__file__).resolve().parent
if str(_PIPELINE_DIR) not in sys.path:
    sys.path.insert(0, str(_PIPELINE_DIR))

import numpy as np
from PIL import Image

from canvas_core import atomic_write_json, make_rng, save_webp_tuned
from motifs_disciplines import (
    render_ais,
    render_elc,
    render_forge,
    render_glp,
    render_institution,
    render_msc_capstone,
    render_msc_core,
    render_msc_seminar,
    render_mth,
    render_net,
    render_phy,
    render_prg,
    render_sec,
    render_sta,
    render_sys,
    render_track_b_pqc,
    render_track_c_silicon,
    render_track_d_formal,
    render_track_e_research,
    render_track_f_policy,
)
from motifs_labs_gates import (
    render_gate_2,
    render_gate_3,
    render_gate_4,
    render_lab_aegis,
    render_lab_foundry,
    render_lab_moot_court,
    render_lab_ot_ics,
    render_lab_prometheus,
    render_lab_rf_orbital,
    render_lab_silicon,
)
from motifs_wave0 import WAVE0_EXACT_RENDERERS, render_wave0_lab_tartarus, render_wave0_gate_1

MOTIF_RENDERERS = {
    # Core B.Sc. disciplines
    "mth": render_mth,
    "sta": render_sta,
    "prg": render_prg,
    "net": render_net,
    "sys": render_sys,
    "sec": render_sec,
    "ais": render_ais,
    "glp": render_glp,
    "frg": render_forge,
    "phx": render_forge,
    # Electives & ABET EAC Physics (own distinct motifs!)
    "elc": render_elc,
    "phy": render_phy,
    # M.Sc. Core, Tracks A-F, Seminars & Capstone (own distinct motifs!)
    "msc_core": render_msc_core,
    "track_ai": render_ais,
    "track_b_pqc": render_track_b_pqc,
    "track_c_silicon": render_track_c_silicon,
    "track_d_formal": render_track_d_formal,
    "track_e_research": render_track_e_research,
    "track_f_policy": render_track_f_policy,
    "msc_seminar": render_msc_seminar,
    "msc_capstone": render_msc_capstone,
    # All 8 HeavenForge Labs (each lab bespoke!)
    "lab_tartarus": render_wave0_lab_tartarus,
    "lab_silicon": render_lab_silicon,
    "lab_ot_ics": render_lab_ot_ics,
    "lab_rf_orbital": render_lab_rf_orbital,
    "lab_prometheus": render_lab_prometheus,
    "lab_aegis": render_lab_aegis,
    "lab_foundry": render_lab_foundry,
    "lab_moot_court": render_lab_moot_court,
    # All 4 Qualifying Gates (each gate bespoke!)
    "gate_1": render_wave0_gate_1,
    "gate_2": render_gate_2,
    "gate_3": render_gate_3,
    "gate_4": render_gate_4,
    "gate": render_gate_2,
    # Institutional / campus banners
    "campus": render_institution,
    "institution": render_institution,
}


def infer_motif(asset_id: str, category: str = "") -> str:
    """Route every CHU v1.1 course code, M.Sc. unit, lab, track, gate, and institution ID cleanly."""
    aid = asset_id.strip().lower()

    # 1. Exact Wave 0 flagship slugs (preserved separately in generate_image too)
    if aid == "hero-campus":
        return "campus"

    # 2. All 8 HeavenForge Labs (distinct bespoke cutaways; token-safe matching)
    if aid.startswith("lab-"):
        tokens = set(aid.split("-"))
        if "tartarus" in tokens or "range" in tokens:
            return "lab_tartarus"
        if "moot" in tokens or "hague" in tokens or "court" in tokens:
            return "lab_moot_court"
        if "silicon" in tokens or "photonics" in tokens or "photon" in tokens or "side" in tokens:
            return "lab_silicon"
        if "ot" in tokens or "ics" in tokens or "mobility" in tokens:
            return "lab_ot_ics"
        if "rf" in tokens or "5g" in tokens or "6g" in tokens or "orbital" in tokens or "space" in tokens:
            return "lab_rf_orbital"
        if "prometheus" in tokens or "gpu" in tokens or "ai" in tokens:
            return "lab_prometheus"
        if "aegis" in tokens or "soc" in tokens:
            return "lab_aegis"
        if "foundry" in tokens or "formal" in tokens or "hsm" in tokens:
            return "lab_foundry"
        return "lab_foundry"

    # 3. All 4 Qualifying Gates (GATE-I..IV / gate-1..4)
    if aid in ("gate-1", "gate-i"):
        return "gate_1"
    if aid in ("gate-2", "gate-ii"):
        return "gate_2"
    if aid in ("gate-3", "gate-iii"):
        return "gate_3"
    if aid in ("gate-4", "gate-iv"):
        return "gate_4"
    if aid.startswith("gate"):
        return "gate_2"

    # 4. M.Sc. Track Banners (`track-a*` .. `track-f*`)
    if aid.startswith("track-a"):
        return "track_ai"
    if aid.startswith("track-b"):
        return "track_b_pqc"
    if aid.startswith("track-c"):
        return "track_c_silicon"
    if aid.startswith("track-d"):
        return "track_d_formal"
    if aid.startswith("track-e"):
        return "track_e_research"
    if aid.startswith("track-f"):
        return "track_f_policy"

    # 5. All 49 M.Sc. FCAD Course Codes (`CHU-*`) — ZERO fallback to render_sec!
    if aid.startswith("chu-"):
        rest = aid[4:]
        if rest.startswith("5"):  # CHU-500 Bridge + CHU-501..504 Universal Core
            return "msc_core"
        if rest.startswith("6a"):
            return "track_ai"
        if rest.startswith("6b"):
            return "track_b_pqc"
        if rest.startswith("6c"):
            return "track_c_silicon"
        if rest.startswith("6d"):
            return "track_d_formal"
        if rest.startswith("6e"):
            return "track_e_research"
        if rest.startswith("6f"):
            return "track_f_policy"
        if rest.startswith("6s"):  # CHU-6S1..6S6 Cross-Track Seminars
            return "msc_seminar"
        if rest.startswith("7"):  # CHU-701 Residency & CHU-702 Thesis
            return "msc_capstone"
        return "msc_core"

    # 6. B.Sc. Disciplines, Electives & EAC Physics
    prefix = aid.split("-")[0]
    if prefix in ("mth", "sta", "prg", "net", "sys", "sec", "ais", "glp", "frg", "phx", "elc", "phy"):
        return prefix

    # 7. B.Sc. Year Banners, Program & Portal Heroes (distinct semantic motifs!)
    if aid == "year-1":
        return "mth"
    if aid == "year-2":
        return "prg"
    if aid == "year-3":
        return "sys"
    if aid == "year-4":
        return "frg"
    if aid == "program-bsc":
        return "msc_core"
    if aid == "program-msc":
        return "msc_capstone"
    if aid == "program-honors-4plus1":
        return "frg"
    if aid in ("program-eac", "program-eac-track"):
        return "phy"
    if aid == "portal-charter":
        return "glp"
    if aid == "portal-governance":
        return "track_f_policy"
    if aid == "portal-accreditation":
        return "track_d_formal"
    if aid == "portal-assessment":
        return "gate_2"
    if aid == "portal-shadow-transcript":
        return "track_b_pqc"
    if aid == "portal-labs":
        return "lab_prometheus"

    # 8. Remaining Institutional pages (`program-*`, `shadow-transcript`, `governance-*`, etc.)
    if category in ("institution", "campus") or aid.startswith(("program-", "portal-", "shadow-", "governance-", "accredit", "living-")):
        return "institution"
    if category in MOTIF_RENDERERS:
        return category
    return "institution"


def generate_image(asset_id: str, category: str = "", motif: str | None = None) -> tuple[Image.Image, str]:
    """Render a deterministic 1600x900 RGB Image for any CHU asset ID."""
    aid_lower = asset_id.strip().lower()
    rng = make_rng(asset_id)

    # Preserve exact Wave 0 approved renders when generating the 5 flagship Wave 0 IDs
    if aid_lower in WAVE0_EXACT_RENDERERS:
        return WAVE0_EXACT_RENDERERS[aid_lower](asset_id, rng), f"wave0:{aid_lower}"

    chosen_motif = motif if (motif and motif in MOTIF_RENDERERS) else infer_motif(asset_id, category)
    return MOTIF_RENDERERS[chosen_motif](asset_id, rng), chosen_motif


def render_asset(
    repo_root: Path,
    asset_id: str,
    rel_path: str,
    category: str,
    prompt: str,
    motif: str | None = None,
    quality: int = 86,
) -> dict[str, Any]:
    img, _ = generate_image(asset_id, category=category, motif=motif)
    out_file = repo_root / rel_path
    w, h, size_kb = save_webp_tuned(img, out_file, quality=quality)
    return {
        "path": rel_path.replace("\\", "/"),
        "width": w,
        "height": h,
        "size_kb": size_kb,
        "prompt": prompt,
        "category": category,
        "source": "procedural",
        "verified": False,
    }


def build_contact_sheet(sample_ids: list[str], out_path: Path, cols: int = 4) -> dict[str, Any]:
    """
    Render a text-free visual contact sheet PNG (for reviewer inspection inside _pipeline/)
    and compute pairwise mean absolute pixel diffs (0-255 scale) across rendered samples.
    """
    rendered: dict[str, tuple[Image.Image, str, np.ndarray]] = {}
    for aid in sample_ids:
        img, motif_used = generate_image(aid)
        rendered[aid] = (img, motif_used, np.asarray(img, dtype=np.float32))

    tile_w, tile_h = 640, 360
    pad = 16
    rows = (len(sample_ids) + cols - 1) // cols
    sheet_w = cols * tile_w + (cols + 1) * pad
    sheet_h = rows * tile_h + (rows + 1) * pad
    sheet = Image.new("RGB", (sheet_w, sheet_h), (7, 12, 29))

    for idx, aid in enumerate(sample_ids):
        r, c = divmod(idx, cols)
        x = pad + c * (tile_w + pad)
        y = pad + r * (tile_h + pad)
        thumb = rendered[aid][0].resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        sheet.paste(thumb, (x, y))

    out_path.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path, format="PNG", optimize=True)

    # Compute pairwise mean absolute pixel differences (0-255 scale)
    pairwise: dict[str, float] = {}
    min_diff = 999.0
    min_pair = ""
    for i in range(len(sample_ids)):
        for j in range(i + 1, len(sample_ids)):
            a, b = sample_ids[i], sample_ids[j]
            mad = float(np.mean(np.abs(rendered[a][2] - rendered[b][2])))
            key = f"{a} vs {b}"
            pairwise[key] = round(mad, 2)
            if mad < min_diff:
                min_diff = mad
                min_pair = key

    return {
        "contact_sheet": str(out_path),
        "grid": f"{cols}x{rows}",
        "motifs": {aid: rendered[aid][1] for aid in sample_ids},
        "min_pairwise_mad": round(min_diff, 2),
        "min_pair": min_pair,
        "pairwise": pairwise,
    }


def _render_job(job: tuple[str, str, str, str, str, str | None, int, bool]) -> tuple[str, dict[str, Any]]:
    repo_root_s, aid, rel_path, category, prompt, motif, quality, mark_verified = job
    entry = render_asset(
        repo_root=Path(repo_root_s),
        asset_id=aid,
        rel_path=rel_path,
        category=category,
        prompt=prompt,
        motif=motif,
        quality=quality,
    )
    if mark_verified:
        entry["verified"] = True
    return aid, entry


def main() -> None:
    parser = argparse.ArgumentParser(description="CHU v1.1 Deterministic Procedural Cover Renderer")
    parser.add_argument("--prompts", type=Path, default=Path(__file__).with_name("ai_prompts.json"))
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[4])
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--ids", nargs="*", help="Optional subset of asset IDs to render from prompts catalog")
    parser.add_argument("--ad-hoc", nargs="*", help="Render arbitrary asset IDs directly into --ad-hoc-dir (does not touch manifest)")
    parser.add_argument("--ad-hoc-dir", type=Path, default=None)
    parser.add_argument("--contact-sheet", type=Path, default=None, help="Output PNG path for sample contact sheet")
    parser.add_argument("--contact-ids", nargs="*", help="Asset IDs to include in --contact-sheet")
    parser.add_argument("--quality", type=int, default=86)
    parser.add_argument("--workers", type=int, default=1, help="Parallel worker processes (deterministic per ID)")
    parser.add_argument("--mark-verified", action="store_true")
    parser.add_argument("--preserve-ai", action="store_true", default=True)
    args = parser.parse_args()

    if args.contact_sheet:
        sample_ids = args.contact_ids or [
            "SEC-221", "SEC-311", "SYS-211", "SYS-321",
            "CHU-6A1", "CHU-6E1", "CHU-6F1", "CHU-501",
            "ELC-405", "PHY-231", "lab-silicon", "gate-3",
        ]
        report = build_contact_sheet(sample_ids, args.contact_sheet.resolve())
        print(json.dumps(report, indent=2))
        return

    if args.ad_hoc:
        out_dir = (args.ad_hoc_dir or Path.cwd()).resolve()
        out_dir.mkdir(parents=True, exist_ok=True)
        for aid in args.ad_hoc:
            img, motif_used = generate_image(aid)
            out_file = out_dir / f"{aid.lower()}.webp"
            w, h, kb = save_webp_tuned(img, out_file, quality=args.quality)
            print(f"[ad-hoc] {aid:16s} ({motif_used:18s}) -> {out_file} ({w}x{h}, {kb} KB)")
        return

    repo_root = args.repo_root.resolve()
    manifest_path = (args.manifest or (repo_root / "docs/assets/images/manifest.json")).resolve()

    catalog = json.loads(args.prompts.read_text(encoding="utf-8"))
    existing: dict[str, Any] = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}

    selected = set(args.ids) if args.ids else None
    jobs: list[tuple[str, str, str, str, str, str | None, int, bool]] = []
    skipped_ai = 0
    for item in catalog["assets"]:
        aid = item["id"]
        if selected is not None and aid not in selected:
            continue
        if args.preserve_ai and aid in existing and existing[aid].get("source") == "ai":
            skipped_ai += 1
            print(f"[skip-ai] {aid} already upgraded to source='ai'")
            continue
        jobs.append((
            str(repo_root),
            aid,
            item["path"],
            item["category"],
            item["prompt"],
            item.get("motif"),
            args.quality,
            bool(args.mark_verified),
        ))

    rendered_count = 0
    if args.workers > 1 and len(jobs) > 1:
        max_w = min(args.workers, os.cpu_count() or 4, len(jobs))
        with concurrent.futures.ProcessPoolExecutor(max_workers=max_w) as ex:
            for aid, entry in ex.map(_render_job, jobs):
                existing[aid] = entry
                rendered_count += 1
                print(f"[ok] {aid:24s} -> {entry['path']} ({entry['width']}x{entry['height']}, {entry['size_kb']} KB)")
    else:
        for job in jobs:
            aid, entry = _render_job(job)
            existing[aid] = entry
            rendered_count += 1
            print(f"[ok] {aid:24s} -> {entry['path']} ({entry['width']}x{entry['height']}, {entry['size_kb']} KB)")

    # Keep manifest ordered cleanly to match catalog asset order
    ordered: dict[str, Any] = {}
    for item in catalog["assets"]:
        if item["id"] in existing:
            ordered[item["id"]] = existing[item["id"]]
    for k, v in existing.items():
        if k not in ordered:
            ordered[k] = v

    atomic_write_json(manifest_path, ordered)
    print(f"Rendered {rendered_count} procedural WebP cover(s) (skipped {skipped_ai} AI); manifest updated at {manifest_path}")


if __name__ == "__main__":
    main()
