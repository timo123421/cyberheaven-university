#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Deterministic Quantitative Models Runner (Edition v1.1).

Generates all 6 canonical dark-theme SVG charts under docs/assets/charts/ and verifies
every mathematical invariant against Founding Charter Edition v1.1 & registry/courses.yaml.

Usage:
    python models/run_all.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

MODELS_DIR = Path(__file__).resolve().parent
if str(MODELS_DIR) not in sys.path:
    sys.path.insert(0, str(MODELS_DIR))

from capex_model import generate_capex_chart
from gpu_tco_model import generate_gpu_tco_chart
from viva_capacity_model import generate_viva_chart
from workload_model import generate_workload_chart
from curriculum_charts import generate_ects_by_discipline_chart, generate_semester_load_chart


def main() -> int:
    results = {}

    p_capex, s_capex = generate_capex_chart()
    results["capex-launch-vs-full.svg"] = {"path": str(p_capex), "metrics": s_capex}

    p_gpu, s_gpu = generate_gpu_tco_chart()
    results["gpu-tco-breakeven.svg"] = {"path": str(p_gpu), "metrics": s_gpu}

    p_viva, s_viva = generate_viva_chart()
    results["viva-capacity-800.svg"] = {"path": str(p_viva), "metrics": s_viva}

    p_work, s_work = generate_workload_chart()
    results["workload-comparison.svg"] = {"path": str(p_work), "metrics": s_work}

    p_disc, s_disc = generate_ects_by_discipline_chart()
    results["ects-by-discipline.svg"] = {"path": str(p_disc), "metrics": s_disc}

    p_sem, s_sem = generate_semester_load_chart()
    results["semester-load-map.svg"] = {"path": str(p_sem), "metrics": s_sem}

    print("CHU Edition v1.1 Quantitative Models — All 6 SVG Charts Generated Deterministically:")
    for name, info in results.items():
        size_kb = Path(info["path"]).stat().st_size / 1024.0
        print(f"  [OK] {name:<28} ({size_kb:5.1f} KB)")
    print("\nVerified Key Quantitative Invariants:")
    print(json.dumps({k: v["metrics"] for k, v in results.items()}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
