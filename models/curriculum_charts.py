"""
Curriculum Credit & Semester Flow Charts Loaded Directly from registry/courses.yaml.

Generates two authoritative SVG charts:
  1. docs/assets/charts/ects-by-discipline.svg
     - Left: All 11 B.Sc. ASCE discipline buckets (sum = exact 240 ECTS / 120.0 US CH) + opt-in +16 ECTS EAC Physics
     - Right: M.Sc. FCAD single-path 120 ECTS structure (Core 20 + Track 30 + Seminars 20 + Residency 20 + Thesis 30)
  2. docs/assets/charts/semester-load-map.svg
     - Top: B.Sc. S1-S8 (30 ECTS/sem, 47 units) & M.Sc. S1-S4 (30 ECTS/sem) stacked by curriculum spine
     - Bottom: 5-Year Integrated Honors Fast-Track (4+1) 180 + 60 dual Y4 + 60 = 300 distinct ECTS visualization
"""
from __future__ import annotations

from collections import Counter, defaultdict
from pathlib import Path
import yaml
import numpy as np
import matplotlib.pyplot as plt

from chu_palette import (
    EDITION_FOOTER,
    PALETTE,
    REGISTRY_PATH,
    apply_chu_theme,
    save_deterministic_svg,
    style_axes,
)

DISCIPLINE_NAMES = {
    "SEC": "SEC — Security, Crypto, PQC, Ops & Supply Chain",
    "SYS": "SYS — Silicon, OS/seL4, TEEs, OT/ICS & SRE",
    "PRG": "PRG — Algorithms, C/Asm, Rust & Formal Proofs",
    "MTH": "MTH — Discrete Logic, LinAlg, Number & Lattice Math",
    "GLP": "GLP — EU/Global Law, Economics, Dual-Use & Moot Court",
    "PHX": "PHX — Project Phoenix Capstone (FRG-412/421)",
    "AIS": "AIS — Adversarial ML, Agentic AI & CRS",
    "STA": "STA — Probability, Causal Inference & EVT Tail Risk",
    "FRG": "FRG — Summer Forges I & II (FRG-251/351)",
    "NET": "NET — Packet-to-Backbone, RF, 5G/6G & Orbital",
    "ELC": "ELC — Technical Electives (ELC-4xx-A/B)",
}

SPINE_MAP = {
    "MTH": "Math & Stats (MTH/STA)",
    "STA": "Math & Stats (MTH/STA)",
    "PRG": "Code & Proof (PRG)",
    "SYS": "Systems & Net (SYS/NET)",
    "NET": "Systems & Net (SYS/NET)",
    "SEC": "Security & AI (SEC/AIS)",
    "AIS": "Security & AI (SEC/AIS)",
    "GLP": "Law & Governance (GLP)",
    "FRG": "Forges, Electives & Phoenix",
    "ELC": "Forges, Electives & Phoenix",
    "PHX": "Forges, Electives & Phoenix",
}

SPINE_COLORS = {
    "Math & Stats (MTH/STA)": PALETTE["violet"],
    "Code & Proof (PRG)": PALETTE["teal"],
    "Systems & Net (SYS/NET)": PALETTE["sky"],
    "Security & AI (SEC/AIS)": PALETTE["amber"],
    "Law & Governance (GLP)": PALETTE["emerald"],
    "Forges, Electives & Phoenix": PALETTE["amber_deep"],
}


def load_registry() -> dict:
    with REGISTRY_PATH.open("r", encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def generate_ects_by_discipline_chart() -> tuple[Path, dict]:
    apply_chu_theme()
    reg = load_registry()
    courses = reg["courses"]

    bsc = [c for c in courses if c["program"] == "bsc"]
    eac = [c for c in courses if c["program"] == "eac"]
    meta_bsc = reg["metadata"]["bsc"]
    meta_msc = reg["metadata"]["msc"]

    disc_counts: Counter[str] = Counter()
    for c in bsc:
        disc_counts[c["discipline"]] += int(c["ects"])

    bsc_total = sum(disc_counts.values())
    eac_total = sum(int(c["ects"]) for c in eac)

    assert len(bsc) == 47, f"Expected 47 B.Sc. units, found {len(bsc)}"
    assert bsc_total == 240, f"Expected 240 B.Sc. ECTS, found {bsc_total}"
    assert dict(disc_counts) == meta_bsc["discipline_buckets"], "Registry B.Sc. buckets mismatch!"
    assert eac_total == 16, f"Expected 16 EAC Physics ECTS, found {eac_total}"

    # Sort descending by ECTS, then code
    ordered_codes = sorted(disc_counts.keys(), key=lambda k: (-disc_counts[k], k))
    labels = [DISCIPLINE_NAMES[k] for k in ordered_codes][::-1]
    values = [disc_counts[k] for k in ordered_codes][::-1]
    bar_colors = [
        PALETTE["amber"] if k in ("SEC", "AIS") else
        PALETTE["teal"] if k in ("SYS", "PRG", "NET") else
        PALETTE["violet"] if k in ("MTH", "STA") else
        PALETTE["emerald"] if k == "GLP" else
        PALETTE["sky"]
        for k in ordered_codes[::-1]
    ]

    fig, (ax1, ax2) = plt.subplots(
        1, 2, figsize=(15.4, 7.2), gridspec_kw={"width_ratios": [1.45, 1.05], "wspace": 0.46}
    )

    # --- LEFT PANEL: 11 B.Sc. Discipline Buckets ---
    style_axes(ax1, grid_axis="x")
    y = np.arange(len(labels))
    bars = ax1.barh(y, values, height=0.62, color=bar_colors, edgecolor=PALETTE["navy"], linewidth=0.8)

    for b, val in zip(bars, values):
        pct = 100.0 * val / bsc_total
        us_ch = val / 2.0
        ax1.text(
            val + 0.9,
            b.get_y() + b.get_height() / 2,
            f"{val} ECTS ({pct:.1f}% · {us_ch:.1f} CH)",
            va="center",
            ha="left",
            fontsize=8.5,
            fontweight="bold",
            color=PALETTE["text_primary"],
        )

    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.7, color=PALETTE["text_primary"])
    ax1.set_xlim(0, 76)
    ax1.set_xlabel("Dedicated Credits (ECTS; Primary US Ratio 2:1 -> 120.0 US CH)")
    ax1.set_title("A. B.Sc. ASCE — 11 Discipline Buckets (240 ECTS / 47 Units)", loc="left", pad=12)

    ax1.text(
        0.0,
        -0.16,
        "Optional ABET EAC Physics Dual-Track: +16 ECTS (PHY-131/231/331) outside core\n-> 55 dedicated + 5 embedded = 60 ECTS (30.0 US CH at 2:1)",
        transform=ax1.transAxes,
        va="top",
        ha="left",
        fontsize=8.2,
        color=PALETTE["text_secondary"],
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["navy"], edgecolor=PALETTE["violet"], lw=1.0),
    )

    # --- RIGHT PANEL: M.Sc. FCAD 120 ECTS Structure ---
    style_axes(ax2, grid_axis="x")
    msc_blocks = [
        ("Universal Core\n(CHU-501..504, S1)", meta_msc["core_ects"], PALETTE["teal"]),
        ("Specialization Track\n(Track A–F, 6×5, S1–S2)", meta_msc["track_ects"], PALETTE["amber"]),
        ("Cross-Track Seminars\n(4×5, ≥1 outside track)", meta_msc["seminars_required_ects"], PALETTE["sky"]),
        ("Graduate Residency\n(CHU-701, S3)", meta_msc["residency_ects"], PALETTE["emerald"]),
        ("M.Sc. Thesis / Artifact\n(CHU-702, S4)", meta_msc["thesis_ects"], PALETTE["violet"]),
    ]
    msc_sum = sum(b[1] for b in msc_blocks)
    assert msc_sum == 120, f"Expected 120 M.Sc. ECTS, got {msc_sum}"

    m_labels = [b[0] for b in msc_blocks][::-1]
    m_vals = [b[1] for b in msc_blocks][::-1]
    m_cols = [b[2] for b in msc_blocks][::-1]
    my = np.arange(len(m_labels))

    mbars = ax2.barh(my, m_vals, height=0.52, color=m_cols, edgecolor=PALETTE["navy"], linewidth=0.9)
    for b, val in zip(mbars, m_vals):
        ax2.text(
            val + 0.8,
            b.get_y() + b.get_height() / 2,
            f"{val} ECTS ({100*val/120:.1f}% · {val/2:.0f} CH)",
            va="center",
            ha="left",
            fontsize=8.7,
            fontweight="bold",
            color=PALETTE["text_primary"],
        )

    ax2.set_yticks(my)
    ax2.set_yticklabels(m_labels, fontsize=8.8, color=PALETTE["text_primary"])
    ax2.set_xlim(0, 56)
    ax2.set_xlabel("Single Student Path (120 ECTS / 60.0 US CH at 2:1)")
    ax2.set_title("B. M.Sc. FCAD — Single-Path Architecture (120 ECTS)", loc="left", pad=12)

    ax2.text(
        0.0,
        -0.16,
        "Bridge: CHU-500 (0 ECTS) • 6 Tracks (A–F, 36 units)\nDual Modality: Research vs Principal Engineer",
        transform=ax2.transAxes,
        va="top",
        ha="left",
        fontsize=8.2,
        color=PALETTE["text_secondary"],
        bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["navy"], edgecolor=PALETTE["teal"], lw=1.0),
    )

    fig.suptitle(
        "CHU Curriculum Credit Distribution — Loaded Dynamically from registry/courses.yaml (115 Units)",
        x=0.05,
        y=0.99,
        ha="left",
        fontsize=13.5,
        fontweight="bold",
        color=PALETTE["text_primary"],
    )
    fig.text(0.01, -0.09, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "ects-by-discipline.svg")
    return out_path, {"bsc_total": bsc_total, "bsc_buckets": dict(disc_counts), "msc_total": msc_sum, "eac_total": eac_total}


def generate_semester_load_chart() -> tuple[Path, dict]:
    apply_chu_theme()
    reg = load_registry()
    courses = reg["courses"]

    # Compute exact B.Sc. semester x spine matrix from registry/courses.yaml
    bsc_sem_spine: dict[int, Counter[str]] = defaultdict(Counter)
    for c in courses:
        if c["program"] == "bsc":
            sem = int(c["semester"])
            spine = SPINE_MAP[c["discipline"]]
            bsc_sem_spine[sem][spine] += int(c["ects"])

    for sem in range(1, 9):
        tot = sum(bsc_sem_spine[sem].values())
        assert tot == 30, f"B.Sc. S{sem} ECTS != 30 ({tot})"

    # M.Sc. single-path semester composition verified against registry metadata
    msc_meta = reg["metadata"]["msc"]
    msc_sems = [
        {"Core (CHU-501..504)": 20, "Track A–F (6x1–6x2)": 10},
        {"Track A–F (6x3–6x6)": 20, "Cross-Track Seminars": 10},
        {"Cross-Track Seminars": 10, "Residency (CHU-701)": 20},
        {"Thesis / Artifact (CHU-702)": 30},
    ]
    assert sum(sum(d.values()) for d in msc_sems) == msc_meta["single_path_ects"] == 120

    honors = reg["metadata"]["honors_4plus1"]
    assert (
        honors["exclusive_bsc_ects"] == 180
        and honors["dual_year4_ects"] == 60
        and honors["exclusive_msc_ects"] == 60
        and honors["total_distinct_ects"] == 300
    )

    fig = plt.figure(figsize=(14.4, 8.8))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.55, 0.78], width_ratios=[1.85, 1.0], hspace=0.62, wspace=0.20)
    ax_bsc = fig.add_subplot(gs[0, 0])
    ax_msc = fig.add_subplot(gs[0, 1])
    ax_41 = fig.add_subplot(gs[1, :])

    # --- TOP-LEFT: B.Sc. S1-S8 Stacked Bar ---
    style_axes(ax_bsc, grid_axis="y")
    sems = np.arange(1, 9)
    bottoms = np.zeros(8)
    spine_order = list(SPINE_COLORS.keys())

    for sp in spine_order:
        vals = np.array([bsc_sem_spine[s][sp] for s in range(1, 9)], dtype=float)
        ax_bsc.bar(
            sems,
            vals,
            width=0.62,
            bottom=bottoms,
            color=SPINE_COLORS[sp],
            edgecolor=PALETTE["navy"],
            linewidth=0.7,
            label=sp,
        )
        for idx, v in enumerate(vals):
            if v >= 4:
                ax_bsc.text(
                    sems[idx],
                    bottoms[idx] + v / 2.0,
                    f"{int(v)}",
                    ha="center",
                    va="center",
                    fontsize=8.2,
                    fontweight="bold",
                    color=PALETTE["navy"] if sp in ("Code & Proof (PRG)", "Systems & Net (SYS/NET)", "Security & AI (SEC/AIS)", "Law & Governance (GLP)") else PALETTE["text_primary"],
                )
        bottoms += vals

    # Annotate Qualifying Gates & Summer Forges
    gate_labels = {2: "GATE-I", 4: "GATE-II\n(≥85% 4+1)", 6: "GATE-III\n(48h Crisis)", 8: "GATE-IV\n(Phoenix)"}
    for s_idx, gtxt in gate_labels.items():
        ax_bsc.text(
            s_idx,
            31.2,
            gtxt,
            ha="center",
            va="bottom",
            fontsize=7.8,
            fontweight="bold",
            color=PALETTE["amber_light"],
        )
    for sf_idx, sftxt in [(5, "incl.\nFRG-251 (6)"), (7, "incl.\nFRG-351 (6)")]:
        ax_bsc.text(sf_idx, 31.2, sftxt, ha="center", va="bottom", fontsize=7.4, color=PALETTE["teal_light"])

    ax_bsc.set_xticks(sems)
    ax_bsc.set_xticklabels([f"S{s}\n(Y{(s+1)//2})" for s in sems], fontsize=9.2)
    ax_bsc.set_ylim(0, 39.5)
    ax_bsc.set_ylabel("Credits per Semester (ECTS)")
    ax_bsc.set_title("A. B.Sc. ASCE Semester Load Map (S1–S8: 8 × 30 = 240 ECTS)", loc="left", pad=10)
    ax_bsc.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, fontsize=8.0, frameon=True)

    # --- TOP-RIGHT: M.Sc. S1-S4 Stacked Bar ---
    style_axes(ax_msc, grid_axis="y")
    m_x = np.arange(1, 5)
    msc_cat_colors = {
        "Core (CHU-501..504)": PALETTE["teal"],
        "Track A–F (6x1–6x2)": PALETTE["amber"],
        "Track A–F (6x3–6x6)": PALETTE["amber"],
        "Cross-Track Seminars": PALETTE["sky"],
        "Residency (CHU-701)": PALETTE["emerald"],
        "Thesis / Artifact (CHU-702)": PALETTE["violet"],
    }
    shown_labels: set[str] = set()
    for i, sem_dict in enumerate(msc_sems):
        bot = 0.0
        for cat, val in sem_dict.items():
            legend_lbl = "Track A–F Core (30)" if cat.startswith("Track") else cat
            lbl = legend_lbl if legend_lbl not in shown_labels else None
            if lbl:
                shown_labels.add(legend_lbl)
            ax_msc.bar(
                m_x[i],
                val,
                width=0.58,
                bottom=bot,
                color=msc_cat_colors[cat],
                edgecolor=PALETTE["navy"],
                linewidth=0.8,
                label=lbl,
            )
            ax_msc.text(
                m_x[i],
                bot + val / 2.0,
                f"{val}",
                ha="center",
                va="center",
                fontsize=8.8,
                fontweight="bold",
                color=PALETTE["navy"] if msc_cat_colors[cat] != PALETTE["violet"] else PALETTE["text_primary"],
            )
            bot += val

    ax_msc.set_xticks(m_x)
    ax_msc.set_xticklabels(["M-S1\n(Y1)", "M-S2\n(Y1)", "M-S3\n(Y2)", "M-S4\n(Y2)"], fontsize=9.2)
    ax_msc.set_ylim(0, 39)
    ax_msc.text(1.0, 31.2, "Pre: CHU-500\n(0 ECTS)", ha="center", va="bottom", fontsize=7.8, color=PALETTE["text_muted"])
    ax_msc.text(4.0, 31.2, "Public\nDefense", ha="center", va="bottom", fontsize=7.8, fontweight="bold", color=PALETTE["amber_light"])
    ax_msc.set_title("B. M.Sc. FCAD (4 × 30 = 120 ECTS)", loc="left", pad=10)
    ax_msc.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=2, fontsize=7.8, frameon=True)

    # --- BOTTOM PANEL: 5-Year Integrated Honors Fast-Track (4+1 = 300 Distinct ECTS) ---
    style_axes(ax_41, grid_axis="x")
    ax_41.set_yticks([0])
    ax_41.set_yticklabels(["4+1 Honors\nFast-Track"], fontsize=9.8, fontweight="bold", color=PALETTE["text_primary"])

    # Horizontal 3-segment accounting bar: 180 + 60 + 60 = 300
    ax_41.barh([0], [180], left=[0], height=0.52, color=PALETTE["teal_deep"], edgecolor=PALETTE["navy"], linewidth=1.2)
    ax_41.barh([0], [60], left=[180], height=0.52, color=PALETTE["amber"], edgecolor=PALETTE["navy"], linewidth=1.2)
    ax_41.barh([0], [60], left=[240], height=0.52, color=PALETTE["violet"], edgecolor=PALETTE["navy"], linewidth=1.2)

    ax_41.text(90, 0, "Years 1–3 Exclusive B.Sc.\n180 ECTS (S1–S6 · GATE-I..III)", ha="center", va="center", fontsize=9.4, fontweight="bold", color=PALETTE["text_primary"])
    ax_41.text(210, 0, "Year 4 Dual\n60 ECTS\n(B.Sc. & M.Sc.)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=PALETTE["navy"])
    ax_41.text(270, 0, "Year 5 M.Sc.\n60 ECTS\n(S9–S10)", ha="center", va="center", fontsize=8.8, fontweight="bold", color=PALETTE["text_primary"])

    # Degree span brackets above bar
    ax_41.annotate("", xy=(0, 0.36), xytext=(240, 0.36), arrowprops=dict(arrowstyle="<->", color=PALETTE["teal_light"], lw=1.6))
    ax_41.text(120, 0.42, "B.Sc. ASCE Conferred: 180 + 60 = 240 ECTS (120 US CH)", ha="center", va="bottom", fontsize=8.6, fontweight="bold", color=PALETTE["teal_light"])

    ax_41.annotate("", xy=(180, -0.36), xytext=(300, -0.36), arrowprops=dict(arrowstyle="<->", color=PALETTE["amber_light"], lw=1.6))
    ax_41.text(240, -0.43, "M.Sc. FCAD Conferred: 60 + 60 = 120 ECTS (60 US CH)", ha="center", va="top", fontsize=8.6, fontweight="bold", color=PALETTE["amber_light"])

    ax_41.set_xlim(0, 315)
    ax_41.set_ylim(-0.72, 0.72)
    ax_41.set_xticks([0, 60, 120, 180, 240, 300])
    ax_41.set_xlabel("Distinct Cumulative Credits (ECTS) — Total = 300 Distinct ECTS (150.0 US CH @ 2:1; exact 60 ECTS savings vs. 360; requires GATE-II ≥ 85%)")
    ax_41.set_title("C. 5-Year Integrated Honors Fast-Track (4+1): Exact 180 + 60 + 60 = 300 Distinct ECTS", loc="left", pad=8)

    fig.suptitle(
        "CHU Semester-by-Semester Credit Flow & 4+1 Integrated Honors Accounting",
        x=0.05,
        y=0.98,
        ha="left",
        fontsize=14,
        fontweight="bold",
        color=PALETTE["text_primary"],
    )
    fig.text(0.01, -0.02, EDITION_FOOTER, fontsize=8.0, color=PALETTE["text_muted"])

    out_path = save_deterministic_svg(fig, "semester-load-map.svg")
    return out_path, {"bsc_semesters": 8, "msc_semesters": 4, "honors_distinct_ects": 300}


if __name__ == "__main__":
    p1, s1 = generate_ects_by_discipline_chart()
    p2, s2 = generate_semester_load_chart()
    print(f"Wrote {p1} | {s1}")
    print(f"Wrote {p2} | {s2}")
