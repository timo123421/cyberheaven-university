"""
Viva Voce & Qualifying Gate Examiner Capacity Model (Steady State: 800 Students, 67 Examiners).

Applies Constitutional Erratum (a) uniformly:
  - Regular vivas: 800 students * 3 vivas/sem * 0.5 h = 1,200 examiner-hours/semester
    -> 2,400 examiner-hours/year across 2 semesters (17.91 h/examiner/sem, 35.82 h/examiner/yr)
  - Qualifying Gates I-IV (2-examiner panels): 600 B.Sc. * 1.5 h * 2 = 1,800 examiner-hours/year
    -> 26.87 h/examiner/year
  - Corrected Annual Total: (2 * 1,200 + 1,800) / 67 = 4,200 / 67 = 62.69 -> 62.7 examiner-hours/year
    (Contrasting with v1.1-nl draft's 44.8 h/yr which summed only 1 semester + annual Gates.)
"""
from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from chu_palette import EDITION_FOOTER, PALETTE, apply_chu_theme, save_deterministic_svg, style_axes

STUDENTS_TOTAL = 800
STUDENTS_BSC = 600
STUDENTS_MSC = 200
EXAMINERS = 67  # 800 / 67 = 11.94:1 student-to-examiner ratio

REG_VIVAS_PER_SEM = 3
REG_HOURS_EACH = 0.5
REG_SEM_HOURS = STUDENTS_TOTAL * REG_VIVAS_PER_SEM * REG_HOURS_EACH  # 1,200 h/sem
REG_YEAR_HOURS = 2 * REG_SEM_HOURS  # 2,400 h/yr

GATE_HOURS_EACH = 1.5
GATE_PANEL_SIZE = 2
GATE_YEAR_HOURS = STUDENTS_BSC * GATE_HOURS_EACH * GATE_PANEL_SIZE  # 1,800 h/yr

TOTAL_YEAR_HOURS = REG_YEAR_HOURS + GATE_YEAR_HOURS  # 4,200 h/yr


def compute_viva_summary() -> dict[str, float]:
    per_ex_s1 = REG_SEM_HOURS / EXAMINERS
    per_ex_s2 = REG_SEM_HOURS / EXAMINERS
    per_ex_gates = GATE_YEAR_HOURS / EXAMINERS
    per_ex_total = TOTAL_YEAR_HOURS / EXAMINERS
    erratum_old = per_ex_s1 + per_ex_gates  # 44.78 -> 44.8 h (1 sem + gates)

    assert REG_SEM_HOURS == 1200.0
    assert GATE_YEAR_HOURS == 1800.0
    assert TOTAL_YEAR_HOURS == 4200.0
    assert abs(round(per_ex_total, 1) - 62.7) < 1e-6, f"Expected 62.7 h/yr, got {per_ex_total}"

    return {
        "students_total": STUDENTS_TOTAL,
        "examiners": EXAMINERS,
        "student_examiner_ratio": round(STUDENTS_TOTAL / EXAMINERS, 2),
        "regular_sem_hours": REG_SEM_HOURS,
        "regular_year_hours": REG_YEAR_HOURS,
        "gate_year_hours": GATE_YEAR_HOURS,
        "total_year_hours": TOTAL_YEAR_HOURS,
        "hours_per_examiner_s1": round(per_ex_s1, 1),
        "hours_per_examiner_s2": round(per_ex_s2, 1),
        "hours_per_examiner_gates": round(per_ex_gates, 1),
        "hours_per_examiner_year": round(per_ex_total, 1),
        "draft_single_sem_plus_gates": round(erratum_old, 1),
    }


def generate_viva_chart() -> tuple[Path, dict[str, float]]:
    apply_chu_theme()
    s = compute_viva_summary()

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(13.6, 6.2), gridspec_kw={"width_ratios": [1.0, 1.48], "wspace": 0.25}
    )

    # --- LEFT PANEL: Annual Per-Examiner Breakdown (Erratum Correction) ---
    style_axes(ax1, grid_axis="y")
    categories = ["Charter Draft\n(1 Sem + Gates)", "Corrected Annual\n(2 Sems + Gates)"]
    s1_vals = [s["hours_per_examiner_s1"], s["hours_per_examiner_s1"]]
    s2_vals = [0.0, s["hours_per_examiner_s2"]]
    gate_vals = [s["hours_per_examiner_gates"], s["hours_per_examiner_gates"]]

    x = np.arange(len(categories))
    w = 0.52
    ax1.bar(x, s1_vals, width=w, color=PALETTE["teal"], label="Sem 1 Regular Vivas (17.9 h)")
    ax1.bar(x, s2_vals, width=w, bottom=s1_vals, color=PALETTE["teal_deep"], label="Sem 2 Regular Vivas (17.9 h)")
    ax1.bar(
        x,
        gate_vals,
        width=w,
        bottom=np.array(s1_vals) + np.array(s2_vals),
        color=PALETTE["amber"],
        label="Qualifying Gates I–IV (26.9 h)",
    )

    # Segment annotations on corrected bar
    ax1.text(1, 17.9 / 2, "17.9 h\n(1,200 h)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=PALETTE["navy"])
    ax1.text(1, 17.9 + 17.9 / 2, "17.9 h\n(1,200 h)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=PALETTE["text_primary"])
    ax1.text(1, 35.8 + 26.9 / 2, "26.9 h\n(1,800 h)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=PALETTE["navy"])

    ax1.text(0, 44.8 + 1.8, "44.8 h\n(omits Sem 2)", ha="center", va="bottom", fontsize=9.2, color=PALETTE["text_muted"])
    ax1.text(1, 62.7 + 1.8, "62.7 h/yr\n(4,200 h total\n≈ 1.57 work-wks)", ha="center", va="bottom", fontsize=9.6, fontweight="bold", color=PALETTE["amber_light"])

    ax1.set_xticks(x)
    ax1.set_xticklabels(categories, fontsize=9.8, color=PALETTE["text_primary"])
    ax1.set_ylabel("Examiner Hours per Staff Member / Year (67 Staff)")
    ax1.set_ylim(0, 82)
    ax1.set_title("A. Annual Load per Examiner (Erratum Corrected)", loc="left", pad=12)
    ax1.legend(loc="upper left", fontsize=8.3)

    # --- RIGHT PANEL: Weekly FTE Demand — Peaked vs Spread Schedule (42 Active Weeks) ---
    style_axes(ax2, grid_axis="y")
    weeks = np.arange(1, 43)  # 42 active academic weeks (Sep -> Aug)

    # Peaked model (cramming 1,200 h into 2-wk exam windows = 15.0 FTE; 1,800 h Gates into 2-wk cliff = 22.5 FTE)
    peaked_fte = np.zeros(42)
    peaked_fte[17:19] = 15.0  # Wk 18-19 Sem 1 end-term cram (600 h/wk / 40 h/FTE = 15.0 FTE)
    peaked_fte[35:37] = 15.0  # Wk 36-37 Sem 2 end-term cram
    peaked_fte[37:39] = 22.5  # Wk 38-39 Gate cliff (900 h/wk / 40 h/FTE = 22.5 FTE)
    assert abs(peaked_fte.sum() * 40.0 - 4200.0) < 1e-6

    # CHU Spread model (exact 4,200 h distributed smoothly across S1 continuous vivas, S2 vivas, May-Jun Gates, Sep retakes)
    spread_hours = np.zeros(42)
    # Sem 1 regular vivas (1,200 h spread over Wk 6-19: 14 wks)
    s1_weights = np.array([60, 60, 80, 80, 80, 90, 90, 90, 90, 100, 100, 100, 90, 90], dtype=float)
    assert s1_weights.sum() == 1200.0
    spread_hours[5:19] += s1_weights
    # Sem 2 regular vivas (1,200 h spread over Wk 24-37: 14 wks)
    spread_hours[23:37] += s1_weights
    # Qualifying Gates I-IV (1,800 h staggered across May-June Wk 33-40 [1,440 h] + Sept retake/bridge Wk 1-3 [360 h])
    spread_hours[32:40] += np.array([140, 180, 200, 200, 200, 200, 180, 140], dtype=float)  # 1,440 h
    spread_hours[0:3] += np.array([120, 120, 120], dtype=float)  # 360 h Sept retakes/early Gates
    assert abs(spread_hours.sum() - 4200.0) < 1e-6
    spread_fte = spread_hours / 40.0  # 40 h = 1.0 FTE week

    ax2.fill_between(weeks, 0, peaked_fte, step="mid", color=PALETTE["rose"], alpha=0.22)
    ax2.step(
        weeks,
        peaked_fte,
        where="mid",
        color=PALETTE["rose"],
        linewidth=2.0,
        linestyle="--",
        label="Crammed 2-Week Windows (15.0 FTE Vivas; 22.5 FTE Gate Cliff)",
    )
    ax2.fill_between(weeks, 0, spread_fte, step="mid", color=PALETTE["teal"], alpha=0.28)
    ax2.step(
        weeks,
        spread_fte,
        where="mid",
        color=PALETTE["teal_light"],
        linewidth=2.4,
        label=f"CHU Spread Schedule (May–June + Sept Retakes; Peak {spread_fte.max():.1f} FTE)",
    )

    ax2.axhline(8.0, color=PALETTE["amber"], linestyle=":", linewidth=1.3, alpha=0.9)
    ax2.text(
        1.8,
        8.65,
        "Humane Concurrent Ceiling (~8 FTE / 12% of 67 Staff)",
        fontsize=8.1,
        color=PALETTE["amber_light"],
        bbox=dict(boxstyle="round,pad=0.22", facecolor=PALETTE["slate_panel"], edgecolor="none", alpha=0.88),
    )

    ax2.annotate(
        "Unsustainable 22.5 FTE\n2-Wk Gate Cliff",
        xy=(38, 22.5),
        xytext=(22.5, 19.8),
        fontsize=8.7,
        fontweight="bold",
        color=PALETTE["rose"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["rose"], lw=1.3),
    )
    ax2.annotate(
        "May–June Staggered Gates\n(Peak 7.5 FTE, zero burnout)",
        xy=(35.5, spread_fte[35]),
        xytext=(20.8, 13.0),
        fontsize=8.5,
        fontweight="bold",
        color=PALETTE["teal_light"],
        arrowprops=dict(arrowstyle="->", color=PALETTE["teal_light"], lw=1.3),
        bbox=dict(boxstyle="round,pad=0.25", facecolor=PALETTE["navy"], edgecolor=PALETTE["teal"], lw=0.8, alpha=0.92),
    )

    ax2.set_xlim(1, 42)
    ax2.set_ylim(0, 25.5)
    ax2.set_xticks([1, 6, 12, 18, 24, 30, 36, 42])
    ax2.set_xticklabels(["Wk 1\n(Sep)", "Wk 6\n(Oct)", "Wk 12\n(Nov)", "Wk 18\n(Jan)", "Wk 24\n(Feb)", "Wk 30\n(Apr)", "Wk 36\n(May–Jun)", "Wk 42\n(Jul–Aug)"])
    ax2.set_xlabel("Academic Year Active Calendar (42 Weeks)")
    ax2.set_ylabel("Required Full-Time Equivalent Examiners (40 h/wk = 1 FTE)")
    ax2.set_title("B. Weekly FTE Demand: Peaked Cliff vs. Spread Schedule (4,200 h/yr)", loc="left", pad=12)
    ax2.legend(loc="upper left", fontsize=8.5)

    fig.suptitle(
        "Oral Assessment Capacity Audit (800 Students, 67 Examiners @ 11.94:1 Ratio)",
        x=0.06,
        y=1.01,
        ha="left",
        fontsize=14,
        fontweight="bold",
        color=PALETTE["text_primary"],
    )
    fig.text(0.01, -0.04, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "viva-capacity-800.svg")
    return out_path, s


if __name__ == "__main__":
    p, s = generate_viva_chart()
    print(f"Wrote {p} | {s}")
