"""
HeavenForge Labs Equipment & Fit-Out CapEx Model (USD Millions, Q4 2026 Basis).

Source: Founding Charter Edition v1.1 (Section 5).
Reconciles Launch Fleet ($20.6M) vs Full Scale (exact 1.9x = $39.14M; rounded row sum = $39.3M)
and explicitly excludes building, land, and cleanroom MEP (~$40M-$120M extra).
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

from chu_palette import EDITION_FOOTER, PALETTE, apply_chu_theme, save_deterministic_svg, style_axes

# (Lab short display name, Launch $M [200-400 students], Full $M [800-1200 students, rounded ~1.9x], Basis tag)
LAB_CAPEX_ROWS = [
    ("Prometheus Sovereign GPU Cluster", 6.5, 12.4, "Secondary OEM bands"),
    ("Tartarus Tier-4 Bare-Metal Range", 3.5, 6.7, "Illustrative estimate"),
    ("Silicon / Photonics & Side-Channel Lab", 3.2, 6.1, "Illustrative (no vendor quotes)"),
    ("RF Anechoic, 5G/6G SA & CubeSat", 2.4, 4.6, "Illustrative estimate"),
    ("OT/ICS, Automotive & Drone Twin", 1.8, 3.4, "Illustrative estimate"),
    ("Hague-Style Moot Court & War Room", 1.2, 2.3, "Illustrative estimate"),
    ("Formal Verification & SLSA Foundry", 1.1, 2.1, "Illustrative estimate"),
    ("Aegis Commons 24/7 Live SOC", 0.9, 1.7, "Illustrative estimate"),
]


def compute_capex_summary() -> dict[str, float]:
    launch_total = round(sum(r[1] for r in LAB_CAPEX_ROWS), 2)
    full_rounded_sum = round(sum(r[2] for r in LAB_CAPEX_ROWS), 2)
    full_exact_1_9x = round(launch_total * 1.9, 2)

    assert abs(launch_total - 20.6) < 1e-9, f"Expected $20.6M launch total, got {launch_total}"
    assert abs(full_exact_1_9x - 39.14) < 1e-9, f"Expected $39.14M exact 1.9x, got {full_exact_1_9x}"
    assert abs(full_rounded_sum - 39.3) < 1e-9, f"Expected $39.3M rounded row sum, got {full_rounded_sum}"

    return {
        "launch_total_m": launch_total,
        "full_exact_1_9x_m": full_exact_1_9x,
        "full_rounded_sum_m": full_rounded_sum,
        "building_mep_min_m": 40.0,
        "building_mep_max_m": 120.0,
    }


def generate_capex_chart() -> tuple[Path, dict[str, float]]:
    apply_chu_theme()
    summary = compute_capex_summary()

    labels = [r[0] for r in LAB_CAPEX_ROWS][::-1]
    launch_vals = np.array([r[1] for r in LAB_CAPEX_ROWS][::-1])
    full_vals = np.array([r[2] for r in LAB_CAPEX_ROWS][::-1])
    y = np.arange(len(labels))
    bar_h = 0.36

    fig, ax = plt.subplots(figsize=(12.2, 6.8))
    style_axes(ax, grid_axis="x")

    bars_full = ax.barh(
        y + bar_h / 2,
        full_vals,
        height=bar_h,
        color=PALETTE["teal"],
        edgecolor=PALETTE["teal_light"],
        linewidth=0.8,
        label=f"Full Scale (800–1,200 students): $39.14M exact 1.9×  |  $39.3M rounded row sum",
    )
    bars_launch = ax.barh(
        y - bar_h / 2,
        launch_vals,
        height=bar_h,
        color=PALETTE["amber"],
        edgecolor=PALETTE["amber_light"],
        linewidth=0.8,
        label=f"Launch Fleet (200–400 students): $20.6M total",
    )

    for b in bars_full:
        w = b.get_width()
        ax.text(
            w + 0.18,
            b.get_y() + b.get_height() / 2,
            f"${w:.1f}M",
            va="center",
            ha="left",
            fontsize=9.2,
            fontweight="bold",
            color=PALETTE["teal_light"],
        )
    for b in bars_launch:
        w = b.get_width()
        ax.text(
            w + 0.18,
            b.get_y() + b.get_height() / 2,
            f"${w:.1f}M",
            va="center",
            ha="left",
            fontsize=9.0,
            color=PALETTE["amber_light"],
        )

    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=10, color=PALETTE["text_primary"])
    ax.set_xlim(0, 14.8)
    ax.set_ylim(-0.65, len(labels) - 0.15)
    ax.set_xlabel("Indicative Equipment & Lab Fit-Out CapEx (USD Millions, Q4 2026 Basis)", labelpad=8)
    ax.set_title(
        "HeavenForge Labs CapEx: Launch Fleet ($20.6M) vs. Full Scale ($39.14M Exact 1.9× / $39.3M Row Sum)",
        loc="left",
        pad=38,
        fontsize=12.8,
    )
    ax.text(
        0.0,
        1.075,
        "Illustrative laboratory fit-out estimates & secondary 2026 OEM GPU bands (Nvidia publishes no official list prices)",
        transform=ax.transAxes,
        fontsize=9.2,
        color=PALETTE["text_muted"],
    )

    # Prominent exclusion callout box in lower-right open space
    callout_text = (
        "SCOPE EXCLUSION — REAL ESTATE & CLEANROOM MEP\n"
        "• Totals cover lab equipment & technical fit-out ONLY.\n"
        "• Building shell, land, Faraday/anechoic civil works,\n"
        "  liquid cooling & cleanroom MEP (~$40M–$120M extra)\n"
        "  are budgeted separately in campus capital planning.\n"
        "• Full-scale rounding note: 1.9 × $20.6M = $39.14M\n"
        "  ($39.1M); sum of rounded lab rows = $39.3M."
    )
    ax.text(
        0.985,
        0.05,
        callout_text,
        transform=ax.transAxes,
        va="bottom",
        ha="right",
        fontsize=8.6,
        color=PALETTE["text_primary"],
        linespacing=1.42,
        bbox=dict(
            boxstyle="round,pad=0.65",
            facecolor=PALETTE["navy"],
            edgecolor=PALETTE["amber"],
            linewidth=1.35,
            alpha=0.96,
        ),
    )

    ax.legend(
        loc="lower left",
        bbox_to_anchor=(0.0, 1.005),
        ncol=2,
        frameon=True,
        fontsize=8.7,
    )
    fig.text(0.01, -0.02, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "capex-launch-vs-full.svg")
    return out_path, summary


if __name__ == "__main__":
    p, s = generate_capex_chart()
    print(f"Wrote {p} | {s}")
