"""
WHW / Bologna Student Workload Audit Model (1 ECTS = 28 hours; 240 ECTS = 6,720 hours).

Contrasts v1.0 compressed 15+1 week semesters (52.5-56.0 h/wk burnout zone) against
Edition v1.1 restructured 18-20 week semesters (42-44 h/wk peak; 40.0 h/wk 4-year WO norm)
plus Summer Forges I & II (6 ECTS = 168 h over 6-8 weeks -> 21.0-28.0 h/wk).
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from chu_palette import EDITION_FOOTER, PALETTE, apply_chu_theme, save_deterministic_svg, style_axes

HOURS_PER_ECTS = 28.0

# (Label, ECTS, Weeks, Category color key, Status annotation)
WORKLOAD_SCENARIOS = [
    ("v1.0 Compressed (15 teach wks, 30 ECTS)", 30, 15.0, "rose", "Structurally unsustainable (1.40 FTE)"),
    ("v1.0 Nominal (15+1 wks, 30 ECTS)", 30, 16.0, "rose", "High burnout risk (>1.31 FTE)"),
    ("v1.1 Peak Term (19 eff. wks, 30 ECTS)", 30, 19.0, "amber", "Peak in-term upper bound (44.2 h/wk)"),
    ("v1.1 Standard Term (20 wks, 30 ECTS) / S5 & S7 (24/16)", 30, 20.0, "teal", "Realistic intensive pace (42.0 h/wk)"),
    ("v1.1 4-Year Average (168 active wks, 240 ECTS)", 240, 168.0, "emerald", "Exact Dutch WO / Bologna norm (40.0 h/wk)"),
    ("Summer Forge I/II — 6-Week Sprint (6 ECTS)", 6, 6.0, "sky", "Balanced residency + recovery (28.0 h/wk)"),
    ("Summer Forge I/II — 8-Week Immersion (6 ECTS)", 6, 8.0, "sky", "Low fatigue, deep mastery (21.0 h/wk)"),
]


def compute_workload_summary() -> dict[str, float]:
    rates = {row[0]: round((row[1] * HOURS_PER_ECTS) / row[2], 1) for row in WORKLOAD_SCENARIOS}
    assert rates["v1.0 Compressed (15 teach wks, 30 ECTS)"] == 56.0
    assert rates["v1.0 Nominal (15+1 wks, 30 ECTS)"] == 52.5
    assert rates["v1.1 Standard Term (20 wks, 30 ECTS) / S5 & S7 (24/16)"] == 42.0
    assert rates["v1.1 4-Year Average (168 active wks, 240 ECTS)"] == 40.0
    assert rates["Summer Forge I/II — 6-Week Sprint (6 ECTS)"] == 28.0
    assert rates["Summer Forge I/II — 8-Week Immersion (6 ECTS)"] == 21.0
    return rates


def generate_workload_chart() -> tuple[Path, dict[str, float]]:
    apply_chu_theme()
    rates = compute_workload_summary()

    rows = WORKLOAD_SCENARIOS[::-1]
    labels = [r[0] for r in rows]
    vals = np.array([(r[1] * HOURS_PER_ECTS) / r[2] for r in rows])
    colors = [PALETTE[r[3]] for r in rows]
    notes = [r[4] for r in rows]
    y = np.arange(len(rows))

    fig, ax = plt.subplots(figsize=(12.6, 6.4))
    style_axes(ax, grid_axis="x")

    # Background risk zones
    ax.axvspan(0, 40.0, color=PALETTE["emerald"], alpha=0.06, zorder=0)
    ax.axvspan(40.0, 46.0, color=PALETTE["amber"], alpha=0.07, zorder=0)
    ax.axvspan(46.0, 88.0, color=PALETTE["rose"], alpha=0.09, zorder=0)

    ax.axvline(40.0, color=PALETTE["emerald"], linestyle="--", linewidth=1.6, zorder=2)
    ax.axvline(46.0, color=PALETTE["rose"], linestyle=":", linewidth=1.3, zorder=2)

    bars = ax.barh(y, vals, height=0.54, color=colors, edgecolor=PALETTE["navy"], linewidth=0.9, zorder=3)

    for b, val, note in zip(bars, vals, notes):
        ax.text(
            val + 0.85,
            b.get_y() + b.get_height() / 2,
            f"{val:.1f} h/wk  —  {note}",
            va="center",
            ha="left",
            fontsize=8.7,
            fontweight="bold" if val in (40.0, 52.5, 56.0) else "normal",
            color=PALETTE["text_primary"],
        )

    ax.text(
        39.2,
        len(rows) - 0.12,
        "40.0 h/wk Dutch WO Norm",
        ha="right",
        va="center",
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["emerald"],
    )
    ax.text(
        46.8,
        len(rows) - 0.12,
        "Burnout Risk Zone (>46 h/wk)",
        ha="left",
        va="center",
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["rose"],
    )

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=9.4, color=PALETTE["text_primary"])
    ax.set_xlim(0, 88.0)
    ax.set_ylim(-0.6, len(rows) + 0.35)
    ax.set_xlabel("Average Weekly Student Study Load (Hours / Week at WHW / Bologna 1 ECTS = 28 h)", labelpad=8)
    ax.set_title(
        "Edition v1.1 Calendar Calibration: Eliminating v1.0's 52.5–56.0 h/wk Burnout Compression",
        loc="left",
        pad=26,
        fontsize=13,
    )
    fig.text(
        0.125,
        0.915,
        "18–20 wk semesters (16 teach + 1 recovery + 2–3 exam/defense wks ≈ 42 active wks/yr) hold 4-yr average at exact 40.0 h/wk (6,720 h / 168 wks)",
        fontsize=9.1,
        color=PALETTE["text_muted"],
    )
    fig.text(0.01, -0.02, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "workload-comparison.svg")
    return out_path, rates


if __name__ == "__main__":
    p, r = generate_workload_chart()
    print(f"Wrote {p} | {r}")
