"""
Prometheus Sovereign AI Cluster — 8x H100 Cumulative Cost & Break-Even TCO Model.

Compares over 36 months (1,095 days) at 24/7 continuous utilization:
  1. AWS p5.48xlarge On-Demand: $55.04/hr = $482,150.40/yr
  2. Owned 8x HGX H100 (Pure CapEx): ~$285,000 median secondary 2026 OEM guide
     -> exact crossing at 215.75 days (215.8d / ~7.1 months)
  3. Owned 8x HGX H100 (Full Loaded TCO — Illustrative): $285,000 CapEx + ~$72,500/yr
     (power 10.2 kW * 1.35 PUE @ $0.22/kWh ≈ $26.5K + colo/cooling $18K + ops/networking $28K)
     -> crossing vs AWS On-Demand at ~254.0 days (~8.4 months)
  4. Neo-Cloud / Spot 8x H100 sensitivity band: $1.88-$3.99/GPU-hr
     ($131,750/yr to $279,619/yr for 8 GPUs)
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from chu_palette import EDITION_FOOTER, PALETTE, apply_chu_theme, save_deterministic_svg, style_axes

AWS_HOURLY_USD = 55.04
AWS_DAILY_USD = AWS_HOURLY_USD * 24.0
AWS_ANNUAL_USD = AWS_DAILY_USD * 365.0

OWN_CAPEX_USD = 285_000.0
# Illustrative full-TCO annual operating costs for a single 8x HGX H100 node (NL/EU campus datacenter)
POWER_KW_IT = 10.2
PUE = 1.35
ELECTRICITY_USD_PER_KWH = 0.22
ANNUAL_POWER_USD = POWER_KW_IT * PUE * 24.0 * 365.0 * ELECTRICITY_USD_PER_KWH  # ~$26,538
ANNUAL_COLO_COOLING_USD = 18_000.0
ANNUAL_OPS_MAINT_USD = 28_000.0
ANNUAL_OPEX_USD = ANNUAL_POWER_USD + ANNUAL_COLO_COOLING_USD + ANNUAL_OPS_MAINT_USD  # ~$72,538

NEOCLOUD_LOW_GPU_HR = 1.88
NEOCLOUD_HIGH_GPU_HR = 3.99
NEOCLOUD_LOW_ANNUAL = NEOCLOUD_LOW_GPU_HR * 8.0 * 24.0 * 365.0   # $131,750.40
NEOCLOUD_HIGH_ANNUAL = NEOCLOUD_HIGH_GPU_HR * 8.0 * 24.0 * 365.0  # $279,619.20


def compute_gpu_tco_summary() -> dict[str, float]:
    breakeven_pure_days = OWN_CAPEX_USD / AWS_DAILY_USD
    breakeven_tco_days = OWN_CAPEX_USD / (AWS_DAILY_USD - ANNUAL_OPEX_USD / 365.0)
    breakeven_neohigh_days = OWN_CAPEX_USD / ((NEOCLOUD_HIGH_ANNUAL - ANNUAL_OPEX_USD) / 365.0)

    assert abs(AWS_ANNUAL_USD - 482_150.40) < 0.05, f"AWS annual mismatch: {AWS_ANNUAL_USD}"
    assert abs(round(breakeven_pure_days, 1) - 215.8) < 1e-6, f"Expected 215.8d, got {breakeven_pure_days}"

    return {
        "aws_annual_usd": round(AWS_ANNUAL_USD, 2),
        "own_capex_usd": OWN_CAPEX_USD,
        "annual_opex_illustrative_usd": round(ANNUAL_OPEX_USD, 2),
        "breakeven_pure_capex_days": round(breakeven_pure_days, 1),
        "breakeven_full_tco_days": round(breakeven_tco_days, 1),
        "neocloud_low_annual_usd": round(NEOCLOUD_LOW_ANNUAL, 2),
        "neocloud_high_annual_usd": round(NEOCLOUD_HIGH_ANNUAL, 2),
        "breakeven_vs_neohigh_days": round(breakeven_neohigh_days, 1),
    }


def generate_gpu_tco_chart() -> tuple[Path, dict[str, float]]:
    apply_chu_theme()
    summary = compute_gpu_tco_summary()

    days = np.linspace(0, 1095, 400)
    aws_cum = (AWS_DAILY_USD * days) / 1000.0  # $K
    own_capex_cum = np.full_like(days, OWN_CAPEX_USD / 1000.0)
    own_tco_cum = (OWN_CAPEX_USD + (ANNUAL_OPEX_USD / 365.0) * days) / 1000.0
    neo_low_cum = ((NEOCLOUD_LOW_ANNUAL / 365.0) * days) / 1000.0
    neo_high_cum = ((NEOCLOUD_HIGH_ANNUAL / 365.0) * days) / 1000.0

    fig, ax = plt.subplots(figsize=(12.2, 6.7))
    style_axes(ax, grid_axis="both")

    # Neo-cloud band first (background layer)
    ax.fill_between(
        days,
        neo_low_cum,
        neo_high_cum,
        color=PALETTE["sky"],
        alpha=0.16,
        label=f"Neo-Cloud / Spot 8× H100 Band ($1.88–$3.99/GPU-h = $132K–$280K/yr)",
    )
    ax.plot(days, neo_high_cum, color=PALETTE["sky"], linestyle=":", linewidth=1.5, alpha=0.9)
    ax.plot(days, neo_low_cum, color=PALETTE["sky"], linestyle=":", linewidth=1.2, alpha=0.75)

    # AWS On-Demand curve
    ax.plot(
        days,
        aws_cum,
        color=PALETTE["rose"],
        linewidth=2.6,
        label="AWS p5.48xlarge On-Demand ($55.04/h = $482.2K/yr, 24/7)",
    )

    # Owned Pure CapEx flat baseline
    ax.plot(
        days,
        own_capex_cum,
        color=PALETTE["amber"],
        linewidth=2.2,
        linestyle="--",
        label="Owned 8× HGX H100 — Pure CapEx Baseline (~$285K median secondary OEM)",
    )

    # Owned Full TCO curve
    ax.plot(
        days,
        own_tco_cum,
        color=PALETTE["teal"],
        linewidth=2.8,
        label=f"Owned 8× HGX H100 — Full TCO (+~$72.5K/yr power/PUE/colo/ops, illustrative)",
    )

    # Mark exact 215.8-day pure CapEx crossing
    d_pure = summary["breakeven_pure_capex_days"]
    y_pure = OWN_CAPEX_USD / 1000.0
    ax.scatter([d_pure], [y_pure], color=PALETTE["amber_light"], s=72, zorder=6, edgecolor=PALETTE["navy"], linewidth=1.3)
    ax.vlines(d_pure, 0, y_pure, colors=PALETTE["amber"], linestyles=":", linewidth=1.4, alpha=0.85)
    ax.annotate(
        f"Pure CapEx Break-Even\n215.8 days (~7.1 mo) @ $285K",
        xy=(d_pure, y_pure),
        xytext=(d_pure + 65, y_pure - 155),
        fontsize=9.1,
        fontweight="bold",
        color=PALETTE["amber_light"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["amber"], lw=1.4, connectionstyle="arc3,rad=-0.12"),
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["navy"], edgecolor=PALETTE["amber"], lw=1.0),
    )

    # Mark Full TCO crossing vs AWS On-Demand
    d_tco = summary["breakeven_full_tco_days"]
    y_tco = (AWS_DAILY_USD * d_tco) / 1000.0
    ax.scatter([d_tco], [y_tco], color=PALETTE["teal_light"], s=72, zorder=6, edgecolor=PALETTE["navy"], linewidth=1.3)
    ax.annotate(
        f"Full-TCO Crossing vs AWS\n{d_tco:.1f} days (~{d_tco/30.4:.1f} mo) @ ${y_tco:.0f}K",
        xy=(d_tco, y_tco),
        xytext=(d_tco - 205, y_tco + 225),
        fontsize=9.1,
        fontweight="bold",
        color=PALETTE["teal_light"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal"], lw=1.4, connectionstyle="arc3,rad=0.14"),
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["navy"], edgecolor=PALETTE["teal"], lw=1.0),
    )

    # Mark crossing vs high neo-cloud ($3.99/GPU-h)
    d_nh = summary["breakeven_vs_neohigh_days"]
    y_nh = (NEOCLOUD_HIGH_ANNUAL / 365.0 * d_nh) / 1000.0
    ax.scatter([d_nh], [y_nh], color=PALETTE["sky"], s=60, zorder=6, edgecolor=PALETTE["navy"], linewidth=1.2)
    ax.annotate(
        f"Full-TCO vs $3.99/GPU-h Neo-Cloud\n~{d_nh:.0f} days (~{d_nh/365:.2f} yr)",
        xy=(d_nh, y_nh),
        xytext=(d_nh + 65, y_nh - 145),
        fontsize=8.7,
        color=PALETTE["sky"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["sky"], lw=1.2),
        bbox=dict(boxstyle="round,pad=0.35", facecolor=PALETTE["navy"], edgecolor=PALETTE["sky"], lw=0.9),
    )

    # Year markers on x-axis
    ax.set_xticks([0, 182.5, 365, 547.5, 730, 912.5, 1095])
    ax.set_xticklabels(["Day 0", "6 mo", "Year 1\n(365 d)", "18 mo", "Year 2\n(730 d)", "30 mo", "Year 3\n(1,095 d)"])
    ax.set_xlim(0, 1095)
    ax.set_ylim(0, 1550)
    ax.set_xlabel("Continuous 24/7 Utilization Horizon (Days / Years)", labelpad=8)
    ax.set_ylabel("Cumulative Expenditure (USD Thousands)", labelpad=8)

    ax.set_title(
        "Prometheus AI Cluster TCO: Owned 8× HGX H100 vs. AWS p5.48xlarge & Neo-Cloud Sensitivity",
        loc="left",
        pad=26,
        fontsize=13,
    )
    fig.text(
        0.125,
        0.915,
        "24/7 sovereignty baseline • Secondary resale value improves 3-yr TCO; peak B200 bursts ($9.32/GPU-h / $117/h TDX-VM) remain cloud-rented",
        fontsize=9.2,
        color=PALETTE["text_muted"],
    )

    ax.legend(loc="upper left", fontsize=8.8, frameon=True)
    fig.text(0.01, -0.02, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "gpu-tco-breakeven.svg")
    return out_path, summary


if __name__ == "__main__":
    p, s = generate_gpu_tco_chart()
    print(f"Wrote {p} | {s}")
