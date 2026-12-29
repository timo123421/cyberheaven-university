#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — High-Craft Parameterized Discipline & M.Sc. Motif Renderers (v1.1)

Every family renderer derives distinct macro-composition parameters from its asset-ID RNG:
- layout variant (3 distinct architectural structures per family)
- studio backdrop architecture (vault walls / circular rotunda / optical drafting studio)
- focal center pan & zoom, horizontal mirror polarity, and volumetric key-light coordinates
- structural element counts, plinth shapes, and teal/amber dominance balance

Guarantees strong visual uniqueness (mean abs pixel diff >> 5.0 across any two IDs in the same
family) while maintaining strict CHU palette cohesion and ZERO text/letters/numbers/glyphs.
"""

from __future__ import annotations

import math
from typing import Any

import numpy as np
from PIL import Image

from canvas_core import (
    C_AMBER,
    C_AMBER_BRIGHT,
    C_AMBER_CORE,
    C_AMBER_DEEP,
    C_COPPER,
    C_DEEP_NAVY,
    C_MID_SLATE,
    C_OBSIDIAN,
    C_PALE_SLATE,
    C_SLATE_DARK,
    C_SLATE_EDGE,
    C_SLATE_MID2,
    C_SOFT_SLATE,
    C_TEAL,
    C_TEAL_BRIGHT,
    C_TEAL_CORE,
    C_TEAL_DEEP,
    H,
    W,
    EditorialCanvas,
    cubic_bezier,
    draw_ellipse_ring_3d,
    draw_hex_shield_plate,
    lerp_color,
    project_3d_iso,
    rgba,
)


def _course_cycle_index(asset_id: str, rng: np.random.Generator, modulo: int) -> int:
    """Deterministically spread sequential course codes evenly across architectural sub-variants."""
    digits = "".join(ch for ch in asset_id if ch.isdigit())
    if len(digits) >= 3:
        a, b, c = int(digits[-3]), int(digits[-2]), int(digits[-1])
        return (a * 2 + b + c * 3) % modulo
    if digits:
        return int(digits) % modulo
    return int(rng.integers(0, modulo))


def _scene_profile(asset_id: str, rng: np.random.Generator) -> dict[str, Any]:
    """Generate macro-level deterministic composition variables that strongly diversify each asset ID."""
    variant = _course_cycle_index(asset_id, rng, 3)
    backdrop = int(rng.integers(0, 3))
    mirror_x = bool(rng.integers(0, 2))
    warm_lead = bool(rng.integers(0, 2))
    cx = W * float(rng.uniform(0.39, 0.61))
    cy = H * float(rng.uniform(0.44, 0.56))
    scale = float(rng.uniform(0.88, 1.14))
    primary = C_AMBER if warm_lead else C_TEAL
    secondary = C_TEAL if warm_lead else C_AMBER
    primary_hi = C_AMBER_BRIGHT if warm_lead else C_TEAL_BRIGHT
    secondary_hi = C_TEAL_BRIGHT if warm_lead else C_AMBER_BRIGHT
    primary_core = C_AMBER_CORE if warm_lead else C_TEAL_CORE
    return {
        "variant": variant,
        "backdrop": backdrop,
        "mirror_x": mirror_x,
        "warm_lead": warm_lead,
        "cx": cx,
        "cy": cy,
        "scale": scale,
        "primary": primary,
        "secondary": secondary,
        "primary_hi": primary_hi,
        "secondary_hi": secondary_hi,
        "primary_core": primary_core,
        "lx1": float(rng.uniform(0.18, 0.45)),
        "ly1": float(rng.uniform(0.28, 0.58)),
        "lx2": float(rng.uniform(0.55, 0.84)),
        "ly2": float(rng.uniform(0.34, 0.68)),
    }


def _init_canvas(rng: np.random.Generator, p: dict[str, Any], top_tint: tuple[int, int, int] = (7, 12, 29)) -> EditorialCanvas:
    h_tint = (22, 36, 68) if not p["warm_lead"] else (28, 34, 58)
    cv = EditorialCanvas(rng, top_color=top_tint, bottom_color=C_OBSIDIAN, horizon_y=float(rng.uniform(0.42, 0.58)), horizon_tint=h_tint)
    cv.add_radial_light(p["lx1"], p["ly1"], 0.36, 0.32, p["primary"], intensity=float(rng.uniform(0.20, 0.32)))
    cv.add_radial_light(p["lx2"], p["ly2"], 0.34, 0.30, p["secondary"], intensity=float(rng.uniform(0.18, 0.30)))
    cv.draw_architectural_backdrop(p["backdrop"], p["cx"], p["cy"], p["primary"])
    return cv


def _draw_poly_plinth(cv: EditorialCanvas, cx: float, cy: float, rx: float, ry: float, sides: int, depth: float, edge_col: tuple[int, int, int]) -> list[tuple[float, float]]:
    """Draw a stepped faceted isometric architectural plinth (hexagonal/octagonal/diamond)."""
    top_pts = [(cx + rx * math.cos(k * 2 * math.pi / sides + math.pi / sides), cy + ry * math.sin(k * 2 * math.pi / sides + math.pi / sides)) for k in range(sides)]
    bot_pts = [(x, y + depth) for x, y in top_pts]
    for k in range(sides):
        nxt = (k + 1) % sides
        if top_pts[k][1] > cy - ry * 0.15 or top_pts[nxt][1] > cy - ry * 0.15:
            shade = (18, 26, 48) if k % 2 == 0 else (13, 20, 38)
            cv.draw.polygon([top_pts[k], top_pts[nxt], bot_pts[nxt], bot_pts[k]], fill=rgba(shade, 245))
            cv.draw.line([top_pts[k], bot_pts[k]], fill=rgba(C_SOFT_SLATE, 95), width=2)
    cv.draw.polygon(top_pts, fill=rgba((25, 36, 64), 245))
    cv.draw_glow_polyline(top_pts + [top_pts[0]], edge_col, core_w=3, tight_w=9, wide_w=22, tight_alpha=125, wide_alpha=45)
    return top_pts


# ---------------------------------------------------------------------------
# 1. MTH — Mathematical Lattices, Polyhedral Prisms & Algebraic Refraction
# ---------------------------------------------------------------------------
def render_mth(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    sides = [4, 6, 8][p["variant"]]
    _draw_poly_plinth(cv, cx, cy + 250 * sc, 560 * sc, 250 * sc, sides, 78, p["primary"])

    # Geometric elliptic / modular curves sweeping behind hero
    a_val = float(rng.uniform(-1.7, -0.9))
    for i, b_val in enumerate([0.6, 1.1, 1.7, 2.3]):
        u_pts, l_pts = [], []
        for s in range(150):
            xv = -1.7 + 3.6 * (s / 149.0)
            rhs = xv**3 + a_val * xv + b_val
            if rhs >= 0:
                yv = math.sqrt(rhs)
                px = cx - 180 + xv * 240 * sc
                py_u, py_l = cy - yv * 105 * sc, cy + yv * 105 * sc
                if 50 < px < W - 50 and 50 < py_u < H - 50:
                    u_pts.append((px, py_u))
                    l_pts.append((px, py_l))
        if len(u_pts) > 8:
            col = p["primary"] if i % 2 == 0 else p["secondary"]
            cv.draw_glow_polyline(u_pts, col, core_w=3 if i == 1 else 2, tight_w=10, wide_w=22, tight_alpha=110, wide_alpha=42)
            cv.draw_glow_polyline(l_pts, col, core_w=3 if i == 1 else 2, tight_w=10, wide_w=22, tight_alpha=110, wide_alpha=42)

    if p["variant"] == 0:
        # 3D isometric crystal lattice + refractive dual prisms
        for ix in range(-2, 3):
            for iy in range(-1, 2):
                for iz in range(0, 2):
                    if abs(ix) + abs(iy) > 2:
                        continue
                    px, py = project_3d_iso(ix * 140 * sc, iy * 140 * sc, iz * 140 * sc, cx, cy + 120)
                    r = 34 * sc if (ix == 0 and iz == 1) else 20 * sc
                    dia = [(px, py - r * 1.4), (px + r, py), (px, py + r * 1.4), (px - r, py)]
                    col = p["secondary_hi"] if (ix + iy + iz) % 2 == 0 else p["primary_hi"]
                    cv.draw_glow_polygon(dia, C_MID_SLATE, 175, col, 215, 3, 95)
                    cv.draw_glow_node(px, py, 6.0, col)
        draw_ellipse_ring_3d(cv, cx, cy, 480 * sc, 210 * sc, -16, C_COPPER, width=6, alpha=185)
        draw_ellipse_ring_3d(cv, cx, cy, 380 * sc, 310 * sc, 24, p["primary"], width=3, alpha=165, glow=True)
    elif p["variant"] == 1:
        # Tall twin faceted crystal monoliths with optical beam bridge
        for idx, (ox, h_m, col) in enumerate([(-290 * sc, 460 * sc, p["primary"]), (260 * sc, 520 * sc, p["secondary"])]):
            mx, my = cx + ox, cy + 210 * sc
            prism = [(mx - 120 * sc, my), (mx - 150 * sc, my - h_m * 0.72), (mx, my - h_m), (mx + 145 * sc, my - h_m * 0.66), (mx + 110 * sc, my)]
            cv.draw_glow_polygon(prism, C_OBSIDIAN, 235, col, 225, 4, 115)
            cv.draw.polygon([(mx, my - h_m), (mx + 145 * sc, my - h_m * 0.66), (mx, my - h_m * 0.35)], fill=rgba(C_SLATE_MID2, 165))
        for k in range(-3, 4):
            y_off = k * 34 * sc
            cv.draw_glow_polyline([(cx - 290 * sc, cy - 40 + y_off), (cx + 260 * sc, cy - 80 - y_off * 0.8)], p["primary_hi"] if k % 2 == 0 else p["secondary_hi"], core_w=3, tight_w=11, wide_w=28)
    else:
        # Concentric algebraic astrolabe rings enclosing floating Platonic crystal core
        for k, (rx, ry, tilt, col) in enumerate([
            (540 * sc, 240 * sc, -18, C_COPPER),
            (460 * sc, 340 * sc, 28, p["primary"]),
            (370 * sc, 200 * sc, -35, p["secondary"]),
            (280 * sc, 260 * sc, 12, C_SOFT_SLATE),
        ]):
            draw_ellipse_ring_3d(cv, cx, cy - 20, rx, ry, tilt, col, width=6 if k == 0 else 4, alpha=190, glow=(k in (1, 2)))
        for ang_i in range(8):
            a = ang_i * math.pi / 4.0
            sx, sy = cx + 220 * sc * math.cos(a), cy - 20 + 220 * sc * math.sin(a)
            cv.draw_glow_polyline([(cx, cy - 20), (sx, sy)], p["primary_hi"], core_w=3, tight_w=9, wide_w=22)
            cv.draw_glow_node(sx, sy, 8.0, p["secondary_hi"])
        cv.draw_glow_node(cx, cy - 20, 22.0, p["primary_hi"], p["primary_core"])

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 2. STA — Probability Manifolds, Heavy-Tail EVT Ridges & Bayesian Wave Fields
# ---------------------------------------------------------------------------
def render_sta(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    n_slices = int(rng.integers(9, 15))
    peak_x = float(rng.uniform(-1.3, 0.4))
    tail_x = float(rng.uniform(1.5, 2.4))

    # Elevated dark slate analytical instrument deck
    cv.draw_iso_box(cx, cy + 360 * sc, dx=980 * sc, dy=760 * sc, dz=56, top_col=(22, 32, 58), edge_col=C_SOFT_SLATE, edge_w=3)

    if p["variant"] in (0, 1):
        # Sculpted 3D isometric probability density & heavy-tail extreme-value ridge field
        for s in range(n_slices):
            frac_s = s / float(max(1, n_slices - 1))
            y_off = (s - n_slices * 0.5) * (54.0 * sc)
            pts, base_pts = [], []
            for i in range(110):
                u = -3.3 + 6.9 * (i / 109.0)
                if p["variant"] == 0:
                    z_v = 290 * math.exp(-0.5 * ((u - peak_x) / (0.78 + 0.03 * s)) ** 2) + 215 * math.exp(-0.5 * ((u - tail_x) / 0.52) ** 2) * (0.35 + 0.65 * frac_s)
                else:
                    # Bimodal stochastic ridge + sudden tail shock spike
                    z_v = 240 * math.exp(-0.5 * ((u + 1.4) / 0.65) ** 2) + 190 * math.exp(-0.5 * ((u - 0.3) / 0.72) ** 2) + 260 * math.exp(-0.5 * ((u - 2.15) / 0.36) ** 2) * frac_s
                pts.append(project_3d_iso(u * 175 * sc, y_off, z_v * sc, cx, cy + 160))
                base_pts.append(project_3d_iso(u * 175 * sc, y_off, 0.0, cx, cy + 160))
            cv.draw.polygon(pts + base_pts[::-1], fill=rgba(lerp_color(C_OBSIDIAN, C_MID_SLATE, frac_s), 185))
            split = int(len(pts) * 0.66)
            cv.draw_glow_polyline(pts[: split + 1], p["primary"], core_w=3, tight_w=9, wide_w=20, tight_alpha=125, wide_alpha=45)
            cv.draw_glow_polyline(pts[split:], p["secondary_hi"], core_w=4, tight_w=13, wide_w=30, tight_alpha=185, wide_alpha=85)
    else:
        # Isometric tiered histogram monolith amphitheater with glowing Pareto tail envelope curve
        env_pts = []
        for idx in range(13):
            u = (idx - 6) * 108 * sc
            val = (340 * math.exp(-0.5 * ((idx - 4.2) / 2.2) ** 2) + 240 * math.exp(-0.5 * ((idx - 10.5) / 1.1) ** 2)) * sc
            bx, by = project_3d_iso(u, -120 * sc, 0, cx, cy + 220)
            is_tail = idx >= 9
            box = cv.draw_iso_box(
                bx, by, dx=74 * sc, dy=220 * sc, dz=max(40, val),
                top_col=(44, 56, 86) if is_tail else C_SLATE_MID2,
                edge_col=C_AMBER_BRIGHT if is_tail else C_TEAL,
                top_glow=C_AMBER if is_tail else C_TEAL,
            )
            env_pts.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5 - 24))
        cv.draw_glow_polyline(env_pts, C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=5, tight_w=15, wide_w=40)
        for pt in env_pts:
            cv.draw_glow_node(pt[0], pt[1], 6.5, C_TEAL_BRIGHT)

    # Subtle vertical quantile threshold plane slicing the tail
    tx = cx + 340 * sc
    cv.draw_glow_polyline([(tx, cy - 290 * sc), (tx, cy + 280 * sc)], C_AMBER, core_w=3, tight_w=10, wide_w=26, tight_alpha=140, wide_alpha=60)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 3. PRG — Memory Grids, Ownership Graphs & Capability Bulkheads
# ---------------------------------------------------------------------------
def render_prg(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    nodes = []
    if p["variant"] == 0:
        # Isometric tiered memory-arena architecture with glowing ownership-borrow arcs
        for ix in range(-2, 3):
            for iy in range(-2, 3):
                if abs(ix) + abs(iy) > 3:
                    continue
                bx, by = project_3d_iso(ix * 205 * sc, iy * 205 * sc, 0, cx, cy + 185)
                h_blk = float(rng.uniform(95, 350)) * sc
                is_owner = (ix == 0 and iy == 0) or (ix == -1 and iy == 1)
                box = cv.draw_iso_box(
                    bx, by, dx=132 * sc, dy=132 * sc, dz=h_blk,
                    top_col=(48, 62, 96) if is_owner else C_SLATE_MID2,
                    left_col=C_MID_SLATE, right_col=C_SLATE_DARK,
                    edge_col=p["secondary_hi"] if is_owner else C_SOFT_SLATE,
                    top_glow=p["secondary"] if is_owner else (p["primary"] if (ix + iy) % 2 == 0 else None),
                )
                # Horizontal memory slot strata etched on faces
                for lv in range(1, int(h_blk // 52)):
                    ly = box["t0"][1] + lv * 48
                    cv.draw.line([(box["t0"][0] + 8, ly), (box["t1"][0] - 8, ly - 32)], fill=rgba(C_SLATE_EDGE, 85), width=2)
                nodes.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5, is_owner))
    elif p["variant"] == 1:
        # Multi-stage horizontal compiler pipeline viaduct (AST -> IR -> Verified Machine Code blocks)
        for stage in range(5):
            sx = cx + (stage - 2) * 320 * sc
            sy = cy + 210 * sc - stage * 42 * sc
            h_s = (220 + (stage % 2) * 120 + float(rng.uniform(0, 90))) * sc
            is_key = stage in (1, 3)
            box = cv.draw_iso_box(
                sx, sy, dx=165 * sc, dy=210 * sc, dz=h_s,
                top_col=(42, 56, 88) if is_key else C_MID_SLATE,
                edge_col=p["secondary_hi"] if is_key else p["primary"],
                top_glow=p["secondary"] if is_key else p["primary"],
            )
            nodes.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5, is_key))
    else:
        # Nested watertight bulkhead sandbox vaults (Wasm / SFI compartment rings)
        for tier, (dx_v, dz_v, col_g) in enumerate([(840, 80, C_SOFT_SLATE), (610, 145, p["primary"]), (380, 230, p["secondary"]), (180, 340, p["primary_hi"])]):
            box = cv.draw_iso_box(
                cx, cy + 310 * sc - tier * 30, dx=dx_v * sc, dy=dx_v * sc, dz=dz_v * sc,
                top_col=(24 + tier * 6, 34 + tier * 7, 58 + tier * 9),
                edge_col=col_g, top_glow=col_g if tier >= 1 else None, edge_w=3,
            )
            nodes.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5, tier >= 2))

    # Connect nodes with sweeping ownership/control-flow Bezier arcs
    for i in range(len(nodes) - 1):
        p0, p1 = (nodes[i][0], nodes[i][1]), (nodes[i + 1][0], nodes[i + 1][1])
        lift = float(rng.uniform(110, 260)) * sc
        arc = cubic_bezier(p0, (p0[0], p0[1] - lift), (p1[0], p1[1] - lift), p1, steps=44)
        col = p["secondary_hi"] if (nodes[i][2] or nodes[i + 1][2]) else p["primary_hi"]
        cv.draw_glow_polyline(arc, col, core_w=3, tight_w=10, wide_w=26)
        cv.draw_glow_node(p0[0], p0[1], 7.0, col)
    if nodes:
        cv.draw_glow_node(nodes[-1][0], nodes[-1][1], 8.5, p["secondary_hi"], p["primary_core"])
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 4. NET — Packet Backbone Viaducts, BGP Meshes & RF/Orbital Waveforms
# ---------------------------------------------------------------------------
def render_net(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    nodes = []
    if p["variant"] == 0:
        # Circular subterranean BGP routing ring with sweeping fiber arcs
        n_nodes = int(rng.integers(10, 15))
        for k in range(n_nodes):
            ang = k * (2 * math.pi / n_nodes) + float(rng.uniform(-0.1, 0.1))
            rad = float(rng.uniform(420, 880)) * sc
            nx, ny = cx + math.cos(ang) * rad, cy + 120 + math.sin(ang) * rad * 0.44
            dz = float(rng.uniform(75, 220)) * sc
            box = cv.draw_iso_box(nx, ny + 60, dx=74 * sc, dy=74 * sc, dz=dz, edge_col=C_SOFT_SLATE, top_glow=p["primary"] if k % 3 != 0 else p["secondary"])
            nodes.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5))
    elif p["variant"] == 1:
        # Sweeping elevated twin-deck optical highway viaduct crossing canyon
        for lane in (-1, 1):
            for step_i in range(6):
                t = (step_i - 2.5) / 2.5
                px, py = project_3d_iso(t * 580 * sc, lane * 240 * sc, 0, cx, cy + 200)
                box = cv.draw_iso_box(px, py, dx=90 * sc, dy=90 * sc, dz=(150 + abs(step_i - 2.5) * 45) * sc, edge_col=C_SOFT_SLATE, top_glow=p["primary"])
                nodes.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5))
    else:
        # Geodesic parabolic RF antenna plinth & multi-shell orbital propagation waveforms
        _draw_poly_plinth(cv, cx, cy + 280 * sc, 520 * sc, 210 * sc, 8, 70, p["primary"])
        for w_i in range(6):
            rad = (180 + w_i * 140) * sc
            draw_ellipse_ring_3d(cv, cx, cy + 60, rad, rad * 0.42, -12, p["primary"] if w_i % 2 == 0 else p["secondary"], width=4 if w_i < 2 else 2, alpha=170, glow=(w_i < 3), arc_start=math.pi, arc_end=2 * math.pi)
        for k in range(8):
            ang = math.pi + (k + 0.5) * (math.pi / 8.0)
            nodes.append((cx + 760 * sc * math.cos(ang), cy + 60 + 460 * sc * math.sin(ang)))
        cv.draw_iso_box(cx, cy + 210 * sc, dx=160 * sc, dy=160 * sc, dz=240 * sc, top_col=C_SLATE_MID2, edge_col=C_AMBER, top_glow=C_AMBER)

    for i in range(len(nodes)):
        j = (i + int(rng.integers(2, max(3, min(6, len(nodes) - 1))))) % len(nodes)
        p0, p1 = nodes[i], nodes[j]
        lift = float(rng.uniform(160, 410)) * sc
        arc = cubic_bezier(p0, (p0[0], p0[1] - lift), (p1[0], p1[1] - lift), p1, steps=54)
        col = p["secondary_hi"] if i % 3 == 0 else p["primary_hi"]
        cv.draw_glow_polyline(arc, col, core_w=3, tight_w=11, wide_w=28, tight_alpha=165, wide_alpha=72)
    for nx, ny in nodes:
        cv.draw_glow_node(nx, ny, 7.5, p["primary_hi"])
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 5. SYS — Silicon Die Cross-Sections, TEE Enclaves & Kernel Capability Rings
# ---------------------------------------------------------------------------
def render_sys(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]
    # 5 structurally distinct SYS architectural layouts spread deterministically across course codes
    sys_variant = _course_cycle_index(asset_id, rng, 5)

    if sys_variant == 0:
        # Stepped multi-die silicon interposer with 4 HBM towers & radiating copper/teal bus traces
        cv.draw_iso_box(cx, cy + 360 * sc, dx=940 * sc, dy=940 * sc, dz=66, top_col=(20, 29, 52), edge_col=C_SOFT_SLATE, edge_w=3)
        cv.draw_iso_box(cx, cy + 260 * sc, dx=680 * sc, dy=680 * sc, dz=84, top_col=(26, 38, 68), edge_col=p["primary"], top_glow=p["primary"], edge_w=3)
        for ox, oy in [(-240, -140), (240, -140), (-240, 140), (240, 140)]:
            px, py = project_3d_iso(ox * sc, oy * sc, 80, cx, cy + 160)
            cv.draw_iso_box(px, py, dx=145 * sc, dy=145 * sc, dz=125 * sc, top_col=C_SLATE_MID2, edge_col=p["primary_hi"], top_glow=p["primary"])
        cv.draw_iso_box(cx, cy + 135 * sc, dx=320 * sc, dy=320 * sc, dz=185 * sc, top_col=(38, 50, 82), edge_col=p["secondary_hi"], top_glow=p["secondary"], edge_w=3)
        for k in range(-6, 7):
            off = k * 58 * sc
            col = p["secondary"] if k % 3 == 0 else p["primary"]
            cv.draw_glow_polyline([project_3d_iso(off, 190 * sc, 60, cx, cy + 110), project_3d_iso(off, 540 * sc, 0, cx, cy + 110)], col, core_w=3, tight_w=8, wide_w=18)
            cv.draw_glow_polyline([project_3d_iso(190 * sc, off, 60, cx, cy + 110), project_3d_iso(540 * sc, off, 0, cx, cy + 110)], col, core_w=3, tight_w=8, wide_w=18)
    elif sys_variant == 1:
        # Microkernel concentric isolation stack (Ring 0 / Hypervisor / User capability slabs stacked vertically)
        for lv in range(4):
            y_lv = cy + (260 - lv * 165) * sc
            rad = (540 - lv * 82) * sc
            _draw_poly_plinth(cv, cx, y_lv, rad, rad * 0.44, 6, 44, p["secondary"] if lv == 3 else p["primary"])
            if lv < 3:
                for ang_i in range(6):
                    a = ang_i * math.pi / 3.0 + math.pi / 6.0
                    px, py = cx + (rad * 0.72) * math.cos(a), y_lv + (rad * 0.30) * math.sin(a)
                    cv.draw_glow_polyline([(px, py), (px, py - 140 * sc)], p["primary"] if ang_i % 2 == 0 else C_COPPER, core_w=3, tight_w=9, wide_w=20)
        cv.draw_glow_node(cx, cy - 260 * sc, 18.0, p["secondary_hi"], p["primary_core"])
    elif sys_variant == 2:
        # Rack-scale distributed bare-metal blades & zero-trust control plane matrix
        for row in range(3):
            for col_i in range(4):
                px, py = project_3d_iso((col_i - 1.5) * 240 * sc, (row - 1) * 240 * sc, 0, cx, cy + 210)
                dz = (160 + (row + col_i) * 42 + float(rng.uniform(0, 80))) * sc
                is_ctrl = (row == 1 and col_i in (1, 2))
                box = cv.draw_iso_box(px, py, dx=115 * sc, dy=155 * sc, dz=dz, edge_col=p["secondary_hi"] if is_ctrl else C_SOFT_SLATE, top_glow=p["secondary"] if is_ctrl else p["primary"])
                if is_ctrl:
                    cv.draw_glow_node((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5 - 30, 12.0, p["secondary_hi"])
        draw_ellipse_ring_3d(cv, cx, cy - 110 * sc, 590 * sc, 220 * sc, -6, p["primary"], width=4, alpha=170, glow=True)
    elif sys_variant == 3:
        # Confidential Computing TEE Enclave Sanctuary (armored translucent glass cube over golden inner die + attestation rings)
        _draw_poly_plinth(cv, cx, cy + 280 * sc, 620 * sc, 250 * sc, 8, 76, p["primary"])
        cv.draw_iso_box(cx, cy + 210 * sc, dx=390 * sc, dy=390 * sc, dz=350 * sc, top_col=(24, 42, 74), left_col=(18, 32, 58), right_col=(14, 24, 46), edge_col=C_TEAL_BRIGHT, fill_alpha=155, top_glow=C_TEAL, edge_w=4)
        cv.draw_iso_box(cx, cy + 125 * sc, dx=195 * sc, dy=195 * sc, dz=215 * sc, top_col=(52, 42, 24), edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER, edge_w=3)
        for rx, ry, tilt in [(520, 210, -14), (440, 290, 20)]:
            draw_ellipse_ring_3d(cv, cx, cy - 20 * sc, rx * sc, ry * sc, tilt, C_AMBER_BRIGHT if tilt > 0 else C_TEAL_BRIGHT, width=4, alpha=200, glow=True)
        cv.draw_glow_node(cx, cy - 110 * sc, 16.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    else:
        # Architectural ISA Pipeline & CHERI Capability Bus Bridge (5 stepped processor stages linked by copper/teal conduits)
        stage_tops = []
        for s_i in range(5):
            t = s_i - 2
            px, py = project_3d_iso(t * 255 * sc, -t * 75 * sc, 0, cx, cy + 235)
            h_st = (175 + (s_i % 3) * 95) * sc
            is_exec = (s_i == 2)
            box = cv.draw_iso_box(px, py, dx=145 * sc, dy=195 * sc, dz=h_st, top_col=(48, 56, 86) if is_exec else C_MID_SLATE, edge_col=C_AMBER_BRIGHT if is_exec else C_TEAL, top_glow=C_AMBER if is_exec else C_TEAL)
            stage_tops.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5))
        cv.draw_glow_polyline(stage_tops, C_AMBER_BRIGHT, core_w=5, tight_w=14, wide_w=36)
        for st in stage_tops:
            draw_ellipse_ring_3d(cv, st[0], st[1] - 28 * sc, 64 * sc, 28 * sc, 0, C_TEAL_BRIGHT, width=3, alpha=190, glow=True)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 6. SEC — Hardened Vault Airlocks, Cryptographic Bastions & Provenance Rings
# ---------------------------------------------------------------------------
def render_sec(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    if p["variant"] == 0:
        # Concentric hexagonal vault airlock sanctuary with twin flanking defensive bastions
        for r_idx, rad in enumerate([680, 535, 395, 255]):
            rot = float(rng.uniform(-0.2, 0.2)) + r_idx * 0.14
            pts = [(cx + rad * sc * math.cos(rot + k * math.pi / 3), cy + rad * sc * 0.58 * math.sin(rot + k * math.pi / 3)) for k in range(6)]
            col = p["secondary_hi"] if r_idx == 3 else (p["primary"] if r_idx >= 1 else C_SOFT_SLATE)
            cv.draw_glow_polygon(pts, (16, 26, 50), 135, col, 220 if r_idx >= 2 else 145, 4 if r_idx >= 2 else 3, 120 if r_idx >= 2 else 55)
        cv.draw_iso_box(cx, cy + 175 * sc, dx=185 * sc, dy=185 * sc, dz=365 * sc, top_col=C_SLATE_MID2, edge_col=p["secondary_hi"], top_glow=p["secondary"], edge_w=3)
        for sgn in (-1, 1):
            cv.draw_iso_box(cx + sgn * 560 * sc, cy + 250 * sc, dx=155 * sc, dy=155 * sc, dz=245 * sc, edge_col=p["primary"], top_glow=p["primary"])
    elif p["variant"] == 1:
        # Layered architectural fortress bastions arranged along a diagonal zero-trust perimeter wall
        for idx in range(5):
            px, py = project_3d_iso((idx - 2) * 230 * sc, (idx - 2) * -80 * sc, 0, cx, cy + 220)
            dz = (390 - abs(idx - 2) * 65) * sc
            is_center = idx == 2
            box = cv.draw_iso_box(px, py, dx=145 * sc, dy=145 * sc, dz=dz, top_col=(44, 58, 90) if is_center else C_MID_SLATE, edge_col=p["secondary_hi"] if is_center else p["primary"], top_glow=p["secondary"] if is_center else p["primary"])
            # Protective shield facet floating in front of each bastion
            draw_hex_shield_plate(cv, px, py - dz * 0.65, 95 * sc, 78 * sc, 0.15, (20, 38, 68), 115, p["primary_hi"] if not is_center else p["secondary_hi"], 205, 3, 90)
        # Diagonal defensive perimeter laser barrier linking bastions
        cv.draw_glow_polyline([(cx - 640 * sc, cy + 90), (cx + 640 * sc, cy - 160)], p["secondary_hi"], core_w=4, tight_w=13, wide_w=34)
    else:
        # Vault iris & interlocking cryptographic key-chain rings floating above an octagonal pedestal
        _draw_poly_plinth(cv, cx, cy + 260 * sc, 580 * sc, 240 * sc, 8, 82, p["primary"])
        for k in range(6):
            ang = k * math.pi / 3.0
            rx_k, ry_k = cx + 270 * sc * math.cos(ang), cy - 30 + 135 * sc * math.sin(ang)
            draw_ellipse_ring_3d(cv, rx_k, ry_k, 165 * sc, 115 * sc, k * 30, p["primary"] if k % 2 == 0 else p["secondary"], width=5, alpha=190, glow=True)
        # Central golden cryptographic keystone octahedron
        oct_pts = [(cx, cy - 230 * sc), (cx + 150 * sc, cy - 30), (cx, cy + 150 * sc), (cx - 150 * sc, cy - 30)]
        cv.draw_glow_polygon(oct_pts, C_OBSIDIAN, 235, C_AMBER_BRIGHT, 240, 4, 145)
        cv.draw_glow_node(cx, cy - 30, 14.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 7. AIS / Track A Courses — Crystalline Neural Core & Autonomous Defense
# ---------------------------------------------------------------------------
def render_ais(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Draw 1, 2, or 3 coupled crystalline neural cores depending on variant!
    if p["variant"] == 0:
        core_specs = [(cx, cy - 15, 165 * sc, p["primary_hi"])]
    elif p["variant"] == 1:
        # Twin adversarial/defensive dual-agent polyhedral cores exchanging verification arcs
        core_specs = [(cx - 330 * sc, cy + 15, 132 * sc, C_TEAL_BRIGHT), (cx + 330 * sc, cy - 35, 132 * sc, C_AMBER_BRIGHT)]
    else:
        # Triad multi-agent CRS orchestration constellation orbiting central policy shield
        core_specs = [
            (cx, cy - 175 * sc, 112 * sc, C_TEAL_BRIGHT),
            (cx - 340 * sc, cy + 125 * sc, 112 * sc, C_TEAL),
            (cx + 340 * sc, cy + 125 * sc, 112 * sc, C_AMBER_BRIGHT),
        ]

    # Protective hexagonal shield orbital arc
    n_hex = int(rng.integers(7, 12))
    orx, ory = 590 * sc, 275 * sc
    for k in range(n_hex):
        th = k * (2 * math.pi / n_hex) + 0.2
        sx, sy = cx + orx * math.cos(th), cy + ory * math.sin(th)
        is_heal = (k == 1)
        draw_hex_shield_plate(
            cv, sx, sy, 98 * sc, 78 * sc, math.cos(th) * 0.25,
            (46, 36, 22) if is_heal else (20, 42, 72), 145 if is_heal else 108,
            C_AMBER_BRIGHT if is_heal else C_TEAL, 230 if is_heal else 160, 4 if is_heal else 2, 130 if is_heal else 55,
        )

    phi = (1.0 + math.sqrt(5.0)) / 2.0
    raw_v = [(-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0), (0, -1, phi), (0, 1, phi), (0, -1, -phi), (0, 1, -phi), (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1)]
    for c_idx, (kx, ky, rad, col_c) in enumerate(core_specs):
        ry_r, rx_r = float(rng.uniform(0.2, 1.2)), float(rng.uniform(0.2, 0.9))
        proj = []
        for vx, vy, vz in raw_v:
            x1, z1 = vx * math.cos(ry_r) + vz * math.sin(ry_r), -vx * math.sin(ry_r) + vz * math.cos(ry_r)
            y2, z2 = vy * math.cos(rx_r) - z1 * math.sin(rx_r), vy * math.sin(rx_r) + z1 * math.cos(rx_r)
            proj.append((kx + x1 * rad, ky + y2 * rad, z2))
        for i in range(len(raw_v)):
            for j in range(i + 1, len(raw_v)):
                if math.dist(raw_v[i], raw_v[j]) < 2.1:
                    cv.draw_glow_polyline([(proj[i][0], proj[i][1]), (proj[j][0], proj[j][1])], col_c, core_w=3, tight_w=10, wide_w=24)
        for px, py, _ in proj:
            cv.draw_glow_node(px, py, 6.0, col_c)

    # Golden circuit-healing / policy-guardrail arcs linking cores
    if len(core_specs) > 1:
        for i in range(len(core_specs)):
            a = (core_specs[i][0], core_specs[i][1])
            b = (core_specs[(i + 1) % len(core_specs)][0], core_specs[(i + 1) % len(core_specs)][1])
            cv.draw_glow_polyline(cubic_bezier(a, (a[0], a[1] - 120), (b[0], b[1] + 120), b), C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=4, tight_w=14, wide_w=38)
    else:
        fx, fy = cx + orx * math.cos(2 * math.pi / n_hex + 0.2), cy + ory * math.sin(2 * math.pi / n_hex + 0.2)
        cv.draw_glow_polyline(cubic_bezier((cx + 120, cy - 40), (cx + 280, cy - 110), (fx - 90, fy + 90), (fx, fy)), C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=5, tight_w=15, wide_w=40)
        cv.draw_glow_node(fx, fy, 11.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 8. GLP — Modernist Civic Amphitheaters, Fluted Colonnades & Provenance Scales
# ---------------------------------------------------------------------------
def render_glp(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    p["warm_lead"] = True  # GLP leans warm civic amber with cool teal architectural clerestory
    p["primary"], p["secondary"] = C_AMBER, C_TEAL
    cv = _init_canvas(rng, p, top_tint=(8, 13, 30))
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    if p["variant"] == 0:
        # Hague semicircular fluted amphitheater & balanced brass beam
        for tier in range(6):
            rx, ry = (380 + tier * 170) * sc, (150 + tier * 65) * sc
            draw_ellipse_ring_3d(cv, cx, cy + 160, rx, ry, 0, C_MID_SLATE, width=26, alpha=235, arc_start=0.05, arc_end=math.pi - 0.05)
            draw_ellipse_ring_3d(cv, cx, cy + 160, rx, ry, 0, C_AMBER if tier < 2 else C_SOFT_SLATE, width=3, alpha=170, glow=(tier == 0), arc_start=0.05, arc_end=math.pi - 0.05)
        for i in range(-4, 5):
            col_x = cx + i * 245 * sc
            cv.draw.rectangle([col_x - 32, H * 0.08, col_x + 32, cy + 140], fill=rgba((20, 30, 56), 245))
            cv.draw.line([(col_x - 32, H * 0.08), (col_x - 32, cy + 140)], fill=rgba(C_SOFT_SLATE, 130), width=3)
            cv.draw.line([(col_x + 32, H * 0.08), (col_x + 32, cy + 140)], fill=rgba(C_AMBER, 105), width=2)
        cv.draw_glow_polyline([(cx - 410 * sc, cy - 165), (cx + 410 * sc, cy - 165)], C_AMBER_BRIGHT, core_w=5, tight_w=15, wide_w=38)
        cv.draw_glow_node(cx, cy - 165, 14.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    elif p["variant"] == 1:
        # Twin monumental basalt colonnades framing a glowing provenance glass obelisk
        for sgn in (-1, 1):
            for k in range(4):
                px = cx + sgn * (280 + k * 215) * sc
                py = cy + 290 * sc - k * 34
                cv.draw_iso_box(px, py, dx=92 * sc, dy=92 * sc, dz=(480 - k * 35) * sc, top_col=C_SLATE_MID2, edge_col=C_COPPER if k == 0 else C_SOFT_SLATE, top_glow=C_AMBER if k == 0 else None)
        ob = [(cx, cy - 360 * sc), (cx + 125 * sc, cy + 140 * sc), (cx, cy + 260 * sc), (cx - 125 * sc, cy + 140 * sc)]
        cv.draw_glow_polygon(ob, (24, 38, 66), 215, C_TEAL_BRIGHT, 225, 4, 120)
        cv.draw_glow_polyline([(cx, cy - 360 * sc), (cx, cy + 260 * sc)], C_AMBER_BRIGHT, core_w=4, tight_w=12, wide_w=32)
    else:
        # Isometric civic stepped courtyard tribunal with concentric amber lantern rings
        _draw_poly_plinth(cv, cx, cy + 270 * sc, 660 * sc, 280 * sc, 8, 86, C_AMBER)
        _draw_poly_plinth(cv, cx, cy + 185 * sc, 420 * sc, 180 * sc, 8, 64, C_TEAL)
        for ang_i in range(6):
            a = ang_i * math.pi / 3.0
            px, py = cx + 310 * sc * math.cos(a), cy + 165 + 130 * sc * math.sin(a)
            cv.draw.line([(px, py), (px, py - 240 * sc)], fill=rgba(C_COPPER, 210), width=7)
            cv.draw_glow_node(px, py - 245 * sc, 10.0, C_AMBER_BRIGHT, C_AMBER_CORE)
        draw_ellipse_ring_3d(cv, cx, cy - 80 * sc, 315 * sc, 132 * sc, 0, C_AMBER_BRIGHT, width=4, alpha=210, glow=True)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 9. FRG / PHX — Summer Forges & Project Phoenix Foundry Monuments
# ---------------------------------------------------------------------------
def render_forge(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    cv.draw_iso_box(cx, cy + 320 * sc, dx=520 * sc, dy=520 * sc, dz=96, top_col=C_MID_SLATE, edge_col=C_SOFT_SLATE, top_glow=C_AMBER, edge_w=3)
    wing_count = 4 + p["variant"]
    for sgn in (-1, 1):
        for k in range(wing_count):
            spread = (150 + k * 140) * sc
            rise = (155 + k * 105) * sc
            wing = [
                (cx + sgn * 32, cy + 75 - k * 42 * sc),
                (cx + sgn * spread, cy + 75 - rise),
                (cx + sgn * (spread + 125 * sc), cy + 75 - rise - 120 * sc),
                (cx + sgn * (spread - 55 * sc), cy + 75 - rise + 85 * sc),
            ]
            col_e = C_AMBER_BRIGHT if k < wing_count - 2 else C_TEAL_BRIGHT
            cv.draw_glow_polygon(wing, (26, 34, 58), 175, col_e, 220, 3, 115)
    # Overhead steel foundry gantry beam framing the phoenix monument
    cv.draw.line([(W * 0.08, H * 0.14), (W * 0.92, H * 0.14)], fill=rgba(C_SLATE_MID2, 220), width=16)
    cv.draw_glow_polyline([(W * 0.12, H * 0.14), (W * 0.88, H * 0.14)], C_TEAL, core_w=3, tight_w=10, wide_w=24)
    spire = [(cx, cy - 490 * sc), (cx + 120 * sc, cy - 35), (cx, cy + 120 * sc), (cx - 120 * sc, cy - 35)]
    cv.draw_glow_polygon(spire, C_OBSIDIAN, 235, C_AMBER_BRIGHT, 245, 4, 150)
    cv.draw_glow_node(cx, cy - 35, 16.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 10. ELC — OWN Distinct Motif: Modular Interlocking Prism-Synthesis Matrix
# ---------------------------------------------------------------------------
def render_elc(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """Technical Concentration Electives: sculptural isometric prism-synthesis bay & optical couplers."""
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Grounded stepped dark-slate synthesis platform anchoring all prism modules
    _draw_poly_plinth(cv, cx, cy + 285 * sc, 760 * sc, 290 * sc, 6, 84, p["primary"])

    # Overhead twin cantilevered brushed-slate optical bridge gantries
    for dy_g in (-320, 310):
        cv.draw.line([(W * 0.08, cy + dy_g - 65), (W * 0.92, cy + dy_g + 65)], fill=rgba(C_SLATE_MID2, 190), width=14)
        cv.draw.line([(W * 0.08, cy + dy_g - 65), (W * 0.92, cy + dy_g + 65)], fill=rgba(C_SOFT_SLATE, 130), width=2)

    n_pods = 5 if p["variant"] != 1 else 6
    pod_centers = []
    for k in range(n_pods):
        t = (k / float(max(1, n_pods - 1))) - 0.5
        if p["variant"] == 0:
            px, py = cx + t * 1140 * sc, cy + math.sin(t * math.pi * 2.0) * 165 * sc
        elif p["variant"] == 1:
            ang = k * (2 * math.pi / n_pods) + 0.25
            px, py = cx + 490 * sc * math.cos(ang), cy + 205 * sc * math.sin(ang)
        else:
            px, py = cx + t * 1080 * sc, cy + (-1 if k % 2 == 0 else 1) * 135 * sc

        is_accent = (k == n_pods // 2) or (k % 3 == 0)
        col = p["secondary_hi"] if is_accent else p["primary_hi"]
        # Solid isometric optical pedestal beneath each synthesis prism
        ped_h = (120 if is_accent else 75) * sc
        cv.draw_iso_box(px, py + 150 * sc, dx=118 * sc, dy=118 * sc, dz=ped_h, top_col=C_SLATE_MID2, edge_col=C_COPPER if is_accent else C_SOFT_SLATE, top_glow=col if is_accent else None)

        # Large multi-faceted translucent optical synthesis crystal chamber
        r_pod = (135 if k == n_pods // 2 else 102) * sc
        pc_y = py - 22 * sc
        diamond = [(px, pc_y - r_pod * 1.25), (px + r_pod, pc_y), (px, pc_y + r_pod * 1.25), (px - r_pod, pc_y)]
        inner_d = [(px, pc_y - r_pod * 0.68), (px + r_pod * 0.58, pc_y), (px, pc_y + r_pod * 0.68), (px - r_pod * 0.58, pc_y)]
        cv.draw_glow_polygon(diamond, (18, 30, 56), 218, col, 225, 4, 115)
        cv.draw_glow_polygon(inner_d, (46, 38, 22) if is_accent else (24, 52, 82), 185, C_PALE_SLATE, 175, 2, 55)
        draw_ellipse_ring_3d(cv, px, pc_y, r_pod * 1.15, r_pod * 0.45, -18 if k % 2 == 0 else 18, C_COPPER if is_accent else C_SOFT_SLATE, width=3, alpha=165)
        pod_centers.append((px, pc_y, col))

    # Dual-rail optical coupler beams + sweeping harmonic link curves connecting synthesis pods
    for i in range(len(pod_centers) - 1):
        a = (pod_centers[i][0], pod_centers[i][1])
        b = (pod_centers[i + 1][0], pod_centers[i + 1][1])
        cv.draw_glow_polyline([a, b], pod_centers[i][2], core_w=5, tight_w=14, wide_w=36)
        arc = cubic_bezier(a, (a[0], a[1] - 135 * sc), (b[0], b[1] - 135 * sc), b, steps=44)
        cv.draw_glow_polyline(arc, p["primary"] if i % 2 == 0 else p["secondary"], core_w=2, tight_w=8, wide_w=20, tight_alpha=115, wide_alpha=45)
        cv.draw_glow_node(a[0], a[1], 9.0, pod_centers[i][2])
    cv.draw_glow_node(pod_centers[-1][0], pod_centers[-1][1], 10.5, pod_centers[-1][2], p["primary_core"])
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 11. PHY — OWN Distinct Motif: Electromagnetism, Standing Waves & Quantum Optics
# ---------------------------------------------------------------------------
def render_phy(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """ABET EAC Physics Dual-Track: grounded Helmholtz coils, harmonic standing waves & interferometer."""
    p = _scene_profile(asset_id, rng)
    # Use clean isometric vault or studio optical bench (never mismatched concentric rings)
    p["backdrop"] = 0 if p["backdrop"] == 1 else p["backdrop"]
    cv = _init_canvas(rng, p, top_tint=(6, 12, 28))
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Grounded horizontal dark-slate granite optical bench aligned directly under coil axis
    bench_y = cy + 255 * sc
    cv.draw.polygon([(cx - 760 * sc, bench_y), (cx + 760 * sc, bench_y), (cx + 880 * sc, bench_y + 165 * sc), (cx - 880 * sc, bench_y + 165 * sc)], fill=rgba((22, 32, 58), 245))
    cv.draw.polygon([(cx - 880 * sc, bench_y + 165 * sc), (cx + 880 * sc, bench_y + 165 * sc), (cx + 880 * sc, bench_y + 235 * sc), (cx - 880 * sc, bench_y + 235 * sc)], fill=rgba((14, 21, 40), 255))
    cv.draw.line([(cx - 760 * sc, bench_y), (cx + 760 * sc, bench_y)], fill=rgba(C_SOFT_SLATE, 155), width=3)
    cv.draw.line([(cx - 880 * sc, bench_y + 165 * sc), (cx + 880 * sc, bench_y + 165 * sc)], fill=rgba(C_TEAL, 120), width=3)

    # Twin or triple brushed-brass/copper toroidal Helmholtz electromagnetic coils on solid bench cradles
    coil_xs = [cx - 430 * sc, cx + 430 * sc] if p["variant"] != 2 else [cx - 490 * sc, cx, cx + 490 * sc]
    for c_x in coil_xs:
        # Solid slate cradle pedestal seated directly on optical bench
        cv.draw.polygon([(c_x - 85 * sc, bench_y + 95 * sc), (c_x + 85 * sc, bench_y + 95 * sc), (c_x + 56 * sc, cy + 215 * sc), (c_x - 56 * sc, cy + 215 * sc)], fill=rgba(C_MID_SLATE, 250))
        cv.draw.line([(c_x - 85 * sc, bench_y + 95 * sc), (c_x + 85 * sc, bench_y + 95 * sc)], fill=rgba(C_COPPER, 195), width=4)
        draw_ellipse_ring_3d(cv, c_x, cy - 10 * sc, 132 * sc, 315 * sc, 6, C_COPPER, width=16, alpha=238)
        draw_ellipse_ring_3d(cv, c_x, cy - 10 * sc, 116 * sc, 294 * sc, 6, C_AMBER_BRIGHT, width=4, alpha=210, glow=True)
        draw_ellipse_ring_3d(cv, c_x, cy - 10 * sc, 92 * sc, 260 * sc, 6, C_OBSIDIAN, width=8, alpha=225)

    # Electromagnetic dipole field lines sweeping between coils
    for loop_i in range(1, 5):
        amp = (115 + loop_i * 88) * sc
        for sgn in (-1, 1):
            arc = cubic_bezier(
                (coil_xs[0], cy - 10 * sc),
                (coil_xs[0] + 180 * sc, cy - 10 * sc + sgn * amp),
                (coil_xs[-1] - 180 * sc, cy - 10 * sc + sgn * amp),
                (coil_xs[-1], cy - 10 * sc),
                steps=72,
            )
            cv.draw_glow_polyline(arc, C_TEAL if loop_i % 2 == 0 else C_TEAL_BRIGHT, core_w=3 if loop_i <= 2 else 2, tight_w=10, wide_w=24, tight_alpha=145, wide_alpha=55)

    # Harmonic standing-wave interference envelopes running through coil axis
    harmonics = [2.5, 3.5, 4.5][p["variant"]]
    for phase_k, (amp_f, col_w) in enumerate([(148 * sc, C_AMBER_BRIGHT), (-148 * sc, C_TEAL_BRIGHT), (88 * sc, C_AMBER)]):
        w_pts = []
        for s in range(160):
            t = s / 159.0
            wx = (coil_xs[0] - 240 * sc) + t * ((coil_xs[-1] - coil_xs[0]) + 480 * sc)
            env = math.sin(t * math.pi)
            wy = cy - 10 * sc + amp_f * env * math.sin(t * math.pi * harmonics * 2.0 + phase_k * 0.4)
            w_pts.append((wx, wy))
        cv.draw_glow_polyline(w_pts, col_w, core_w=4 if phase_k == 0 else 3, tight_w=12, wide_w=30)

    cv.draw_glow_node(cx, cy - 10 * sc, 18.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 12. M.Sc. UNIVERSAL CORE (CHU-500..504) — Graduate Observatory & Quadrant Pavilions
# ---------------------------------------------------------------------------
def render_msc_core(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """M.Sc. Core & Bridge: elevated graduate observatory rotunda with twin-axis astrolabe monolith."""
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    _draw_poly_plinth(cv, cx, cy + 280 * sc, 640 * sc, 265 * sc, 8, 84, p["primary"])

    # Four symmetrical quadrant glass study pavilions orbiting the graduate axis
    for q in range(4):
        ang = q * (math.pi / 2.0) + math.pi / 4.0 + p["variant"] * 0.22
        qx, qy = cx + 440 * sc * math.cos(ang), cy + 165 + 185 * sc * math.sin(ang)
        is_hi = q % 2 == 0
        cv.draw_iso_box(qx, qy, dx=145 * sc, dy=145 * sc, dz=(190 + q * 35) * sc, top_col=C_SLATE_MID2, edge_col=p["secondary_hi"] if is_hi else p["primary"], top_glow=p["secondary"] if is_hi else p["primary"])
        cv.draw_glow_polyline([(qx, qy - (190 + q * 35) * sc), (cx, cy - 110 * sc)], p["primary_hi"] if is_hi else p["secondary_hi"], core_w=3, tight_w=10, wide_w=24)

    # Soaring twin-axis obsidian-and-brass graduate observatory armillary centerpiece
    draw_ellipse_ring_3d(cv, cx, cy - 110 * sc, 310 * sc, 310 * sc, 0, C_COPPER, width=8, alpha=210)
    draw_ellipse_ring_3d(cv, cx, cy - 110 * sc, 310 * sc, 130 * sc, -22, p["primary_hi"], width=4, alpha=210, glow=True)
    draw_ellipse_ring_3d(cv, cx, cy - 110 * sc, 250 * sc, 250 * sc, 32, p["secondary_hi"], width=4, alpha=200, glow=True)
    cv.draw_glow_node(cx, cy - 110 * sc, 20.0, p["secondary_hi"], p["primary_core"])
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 13. TRACK B (CHU-6B1..6B6 / track-b*) — Post-Quantum Lattice & Threshold MPC Vault
# ---------------------------------------------------------------------------
def render_track_b_pqc(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Threshold-MPC suspended crystal key shards orbiting a central lattice cube
    n_shards = 5 + p["variant"] * 2
    shard_pts = []
    for k in range(n_shards):
        ang = k * (2 * math.pi / n_shards) - math.pi / 2.0
        sx, sy = cx + 520 * sc * math.cos(ang), cy + 235 * sc * math.sin(ang)
        r = 68 * sc
        oct_p = [(sx, sy - r * 1.45), (sx + r * 0.72, sy), (sx, sy + r * 1.45), (sx - r * 0.72, sy)]
        col = C_AMBER_BRIGHT if k % 2 == 0 else C_TEAL_BRIGHT
        cv.draw_glow_polygon(oct_p, C_MID_SLATE, 205, col, 225, 3, 105)
        shard_pts.append((sx, sy, col))

    # Threshold consensus mesh connecting every shard pair (k-of-n geometric web)
    for i in range(n_shards):
        for j in range(i + 1, n_shards):
            if (j - i) in (1, 2, n_shards - 1):
                cv.draw_glow_polyline([(shard_pts[i][0], shard_pts[i][1]), (shard_pts[j][0], shard_pts[j][1])], C_TEAL if (i + j) % 2 == 0 else C_AMBER, core_w=2, tight_w=8, wide_w=18, tight_alpha=125, wide_alpha=45)

    # Central high-dimensional PQC lattice cube (3x3x3 wireframe inside obsidian housing)
    cv.draw_iso_box(cx, cy + 165 * sc, dx=225 * sc, dy=225 * sc, dz=245 * sc, top_col=(24, 42, 74), left_col=(16, 28, 52), right_col=(12, 20, 40), edge_col=C_TEAL_BRIGHT, fill_alpha=180, top_glow=C_AMBER)
    for ix in (-1, 0, 1):
        for iy in (-1, 0, 1):
            px, py = project_3d_iso(ix * 72 * sc, iy * 72 * sc, 95 * sc, cx, cy + 50)
            cv.draw_glow_node(px, py, 5.5, C_AMBER_BRIGHT if (ix == 0 and iy == 0) else C_TEAL_BRIGHT)

    draw_ellipse_ring_3d(cv, cx, cy, 550 * sc, 250 * sc, 0, C_COPPER, width=5, alpha=185)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 14. TRACK C (CHU-6C1..6C6 / track-c*) — Silicon, CHERI Capabilities & CPS/Space
# ---------------------------------------------------------------------------
def render_track_c_silicon(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Silicon wafer circular disc seated on isometric inspection stage
    draw_ellipse_ring_3d(cv, cx, cy + 170 * sc, 600 * sc, 250 * sc, 0, C_MID_SLATE, width=36, alpha=245)
    cv.draw.ellipse([cx - 585 * sc, cy + 170 * sc - 242 * sc, cx + 585 * sc, cy + 170 * sc + 242 * sc], fill=rgba((18, 28, 52), 240))
    draw_ellipse_ring_3d(cv, cx, cy + 170 * sc, 585 * sc, 242 * sc, 0, C_TEAL, width=4, alpha=200, glow=True)

    # Die grid chiplets + CHERI pure-capability gold lock rings
    for ix in range(-2, 3):
        for iy in range(-1, 2):
            px, py = project_3d_iso(ix * 145 * sc, iy * 145 * sc, 0, cx, cy + 170 * sc)
            is_hi = (ix == 0 and iy == 0)
            cv.draw_iso_box(px, py, dx=92 * sc, dy=92 * sc, dz=(115 if is_hi else 48) * sc, top_col=(44, 58, 92) if is_hi else C_MID_SLATE, edge_col=C_AMBER_BRIGHT if is_hi else C_SOFT_SLATE, top_glow=C_AMBER if is_hi else None)

    # Overhead optical/EM fault-injection laser probe arm descending toward central die
    arm_x = cx - 420 * sc if p["variant"] != 1 else cx + 420 * sc
    cv.draw.line([(arm_x, H * 0.06), (arm_x, cy - 180 * sc), (cx, cy - 180 * sc), (cx, cy - 40 * sc)], fill=rgba(C_COPPER, 235), width=14)
    cv.draw_glow_polyline([(cx, cy - 40 * sc), (cx, cy + 95 * sc)], C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=5, tight_w=16, wide_w=44)
    cv.draw_glow_node(cx, cy + 95 * sc, 13.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Orbital/CPS telemetry arc hovering above hardware bench
    draw_ellipse_ring_3d(cv, cx, cy - 80 * sc, 640 * sc, 220 * sc, -14 + p["variant"] * 12, C_TEAL_BRIGHT, width=3, alpha=175, glow=True, arc_start=math.pi * 1.05, arc_end=math.pi * 1.95)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 15. TRACK D (CHU-6D1..6D6 / track-d*) — Formal Verification & Deductive Proof Towers
# ---------------------------------------------------------------------------
def render_track_d_formal(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Ascending binary/ternary deductive proof-tree crystal architecture converging to QED apex!
    levels = 4
    apex = (cx, cy - 360 * sc)
    level_nodes: list[list[tuple[float, float]]] = [[apex]]
    for lv in range(1, levels):
        cnt = lv + 2 if p["variant"] != 2 else lv * 2 + 1
        row = []
        span = (260 + lv * 265) * sc
        y_lv = cy - 360 * sc + lv * 195 * sc
        for i in range(cnt):
            frac = (i / float(max(1, cnt - 1))) - 0.5
            row.append((cx + frac * span, y_lv + abs(frac) * 55 * sc))
        level_nodes.append(row)

    # Architectural plinth grounding base axiom tier
    _draw_poly_plinth(cv, cx, cy + 275 * sc, 690 * sc, 240 * sc, 6, 72, C_TEAL)

    # Deductive implication beams rising cleanly from axioms -> lemmas -> machine-checked theorem apex
    for lv in range(levels - 1):
        parents = level_nodes[lv]
        children = level_nodes[lv + 1]
        for ci, c_pt in enumerate(children):
            p_idx = min(len(parents) - 1, int(round(ci * (len(parents) - 1) / float(max(1, len(children) - 1)))))
            p_pt = parents[p_idx]
            col = C_AMBER_BRIGHT if lv == 0 else C_TEAL_BRIGHT
            cv.draw_glow_polyline([c_pt, p_pt], col, core_w=4 if lv == 0 else 3, tight_w=12, wide_w=30)

    # Draw beveled architectural theorem crystal blocks at every proof node
    for lv, row in enumerate(level_nodes):
        for nx, ny in row:
            sz = (96 if lv == 0 else 58 - lv * 6) * sc
            poly = [(nx, ny - sz * 1.15), (nx + sz * 0.9, ny), (nx, ny + sz * 1.15), (nx - sz * 0.9, ny)]
            col = C_AMBER_BRIGHT if lv == 0 else (C_TEAL_BRIGHT if lv == 1 else C_SOFT_SLATE)
            cv.draw_glow_polygon(poly, C_OBSIDIAN if lv == 0 else C_MID_SLATE, 225, col, 230, 4 if lv == 0 else 2, 135 if lv == 0 else 60)
            cv.draw_glow_node(nx, ny, 10.0 if lv == 0 else 6.0, col)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 16. TRACK E (CHU-6E1..6E6 / track-e*) — OWN Distinct Motif: Isolated Vulnerability
#     Dissection & SLSA Provenance Inspection Vault (NOT generic SEC!)
# ---------------------------------------------------------------------------
def render_track_e_research(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """Track E: optical tomographic scanner slicing suspended layered firmware monolith + provenance chain."""
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p, top_tint=(6, 10, 24))
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Concentric Faraday optical calibration dial recessed into bench floor
    for r_d, col_d in [(680, C_SLATE_EDGE), (520, C_COPPER), (360, C_TEAL_DEEP)]:
        draw_ellipse_ring_3d(cv, cx, cy + 255 * sc, r_d * sc, r_d * 0.40 * sc, 0, col_d, width=5, alpha=175)

    # Suspended exploded cross-section layers of a dark obsidian binary/firmware monolith
    n_slices = 5 + p["variant"]
    slice_y_top = cy - 290 * sc
    slice_step = (440 * sc) / float(n_slices - 1)
    fault_idx = int(rng.integers(1, n_slices - 1))

    for i in range(n_slices):
        sy = slice_y_top + i * slice_step
        is_fault = (i == fault_idx)
        offset_x = (78 * sc if is_fault else 0.0)
        box = cv.draw_iso_box(
            cx + offset_x, sy + 70 * sc, dx=270 * sc, dy=270 * sc, dz=36 * sc,
            top_col=(56, 38, 22) if is_fault else (24, 36, 62),
            left_col=(36, 24, 16) if is_fault else (16, 24, 46),
            right_col=(26, 18, 12) if is_fault else (12, 18, 36),
            edge_col=C_AMBER_BRIGHT if is_fault else C_TEAL,
            fill_alpha=225,
            top_glow=C_AMBER if is_fault else (C_TEAL if i in (0, n_slices - 1) else None),
            edge_w=3,
        )
        # Optical laser tomography scan plane slicing right across the isolated fault stratum!
        if is_fault:
            scan_y = sy + 18 * sc
            cv.draw_glow_polyline([(W * 0.08, scan_y), (W * 0.92, scan_y)], C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=4, tight_w=14, wide_w=40)
            cv.draw_glow_node(cx + offset_x, scan_y, 13.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Dual vertical optical inspection scanner pylons flanking the dissected monolith
    for sgn in (-1, 1):
        px = cx + sgn * 560 * sc
        cv.draw_iso_box(px, cy + 280 * sc, dx=88 * sc, dy=88 * sc, dz=560 * sc, top_col=C_SLATE_MID2, edge_col=C_SOFT_SLATE, top_glow=C_TEAL)
        cv.draw_glow_polyline([(px, cy - 230 * sc), (px, cy + 210 * sc)], C_TEAL, core_w=3, tight_w=10, wide_w=24)

    # Flanking SLSA cryptographic provenance chain links ascending on right side
    for k in range(4):
        lx, ly = cx + 690 * sc, cy + (170 - k * 115) * sc
        draw_ellipse_ring_3d(cv, lx, ly, 62 * sc, 36 * sc, 25 if k % 2 == 0 else -25, C_AMBER if k == 2 else C_TEAL_BRIGHT, width=5, alpha=215, glow=True)

    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 17. TRACK F (CHU-6F1..6F6 / track-f*) — Policy, Geopolitics & Crisis Command
# ---------------------------------------------------------------------------
def render_track_f_policy(asset_id: str, rng: np.random.Generator) -> Image.Image:
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p, top_tint=(8, 13, 30))
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Tall modernist fluted architectural pillars framing the international cyber-law rotunda
    for i in range(-4, 5):
        if abs(i) < 2:
            continue
        col_x = cx + i * 310 * sc
        cv.draw.rectangle([col_x - 32, H * 0.06, col_x + 32, H * 0.68], fill=rgba((18, 28, 52), 235))
        cv.draw.line([(col_x - 32, H * 0.06), (col_x - 32, H * 0.68)], fill=rgba(C_SOFT_SLATE, 115), width=3)
        cv.draw.line([(col_x + 32, H * 0.06), (col_x + 32, H * 0.68)], fill=rgba(C_AMBER, 95), width=2)

    # Grand curved geopolitical geodesic globe-horizon dome arcs towering above crisis amphitheater
    for k in range(5):
        rad = (470 + k * 115) * sc
        draw_ellipse_ring_3d(cv, cx, cy + 75, rad, rad * 0.48, -16 + k * 8, C_TEAL_BRIGHT if k % 2 == 0 else C_AMBER_BRIGHT, width=4 if k < 3 else 3, alpha=190, glow=(k in (0, 1, 3)), arc_start=math.pi, arc_end=2 * math.pi)
    for m in range(-3, 4):
        draw_ellipse_ring_3d(cv, cx, cy + 75, abs(m) * 165 * sc + 115 * sc, 465 * sc, 0, C_SOFT_SLATE, width=2, alpha=120, arc_start=math.pi, arc_end=2 * math.pi)

    # Semicircular dark-slate ministerial command desks with warm amber briefing lamps
    for tier in range(4):
        rx, ry = (540 + tier * 195) * sc, (205 + tier * 76) * sc
        draw_ellipse_ring_3d(cv, cx, cy + 175, rx, ry, 0, C_MID_SLATE, width=38, alpha=248, arc_start=0.07, arc_end=math.pi - 0.07)
        draw_ellipse_ring_3d(cv, cx, cy + 175, rx, ry, 0, C_AMBER_BRIGHT if tier < 2 else C_SOFT_SLATE, width=3, alpha=195, glow=(tier == 0), arc_start=0.07, arc_end=math.pi - 0.07)
    for k in range(9):
        ang = 0.20 + k * ((math.pi - 0.40) / 8.0)
        lx, ly = cx + 540 * sc * math.cos(ang), cy + 175 + 205 * sc * math.sin(ang)
        cv.draw_glow_node(lx, ly - 12, 9.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Monumental central diplomatic podium & glowing legal balance beam
    cv.draw_iso_box(cx, cy + 195 * sc, dx=255 * sc, dy=255 * sc, dz=215 * sc, top_col=C_SLATE_MID2, edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER, edge_w=4)
    cv.draw_glow_polyline([(cx - 320 * sc, cy - 115 * sc), (cx + 320 * sc, cy - 115 * sc)], C_AMBER_BRIGHT, core_w=4, tight_w=12, wide_w=32)
    cv.draw_glow_node(cx, cy - 115 * sc, 13.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 18. M.Sc. SEMINARS (CHU-6S1..6S6) — Circular Academic Symposium & Monograph Table
# ---------------------------------------------------------------------------
def render_msc_seminar(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """M.Sc. Cross-Track Seminars: circular symposium chamber with glowing monograph table & discourse arcs."""
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p)
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Stepped circular symposium floor & warm illuminated round reading table
    draw_ellipse_ring_3d(cv, cx, cy + 120 * sc, 720 * sc, 310 * sc, 0, C_SLATE_DARK, width=42, alpha=245)
    draw_ellipse_ring_3d(cv, cx, cy + 120 * sc, 520 * sc, 224 * sc, 0, C_MID_SLATE, width=38, alpha=245)
    draw_ellipse_ring_3d(cv, cx, cy + 120 * sc, 520 * sc, 224 * sc, 0, C_AMBER, width=4, alpha=215, glow=True)

    # Symmetrical reading stations around the circular seminar table
    n_seats = 8 + p["variant"] * 2
    seat_pts = []
    for k in range(n_seats):
        ang = k * (2 * math.pi / n_seats) + 0.15
        sx, sy = cx + 520 * sc * math.cos(ang), cy + 120 * sc + 224 * sc * math.sin(ang)
        cv.draw_iso_box(sx, sy + 24, dx=68 * sc, dy=68 * sc, dz=52 * sc, top_col=C_SLATE_MID2, edge_col=C_COPPER if k % 2 == 0 else C_SOFT_SLATE)
        cv.draw_glow_node(sx, sy - 38 * sc, 7.5, C_AMBER_BRIGHT if k % 2 == 0 else C_TEAL_BRIGHT)
        seat_pts.append((sx, sy - 42 * sc))

    # Graceful discourse light arcs crisscrossing across the central symposium table!
    for i in range(n_seats):
        j = (i + n_seats // 2 - 1) % n_seats
        a, b = seat_pts[i], seat_pts[j]
        lift = (210 + (i % 3) * 65) * sc
        arc = cubic_bezier(a, (a[0] * 0.6 + cx * 0.4, a[1] - lift), (b[0] * 0.6 + cx * 0.4, b[1] - lift), b, steps=48)
        cv.draw_glow_polyline(arc, C_TEAL_BRIGHT if i % 2 == 0 else C_AMBER_BRIGHT, core_w=3, tight_w=10, wide_w=26, tight_alpha=145, wide_alpha=55)

    # Central suspended luminous geometric symposium oculus chandelier
    draw_ellipse_ring_3d(cv, cx, cy - 230 * sc, 280 * sc, 115 * sc, 0, C_TEAL_BRIGHT, width=5, alpha=215, glow=True)
    cv.draw_glow_node(cx, cy + 90 * sc, 18.0, C_AMBER, C_AMBER_CORE)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 19. M.Sc. CAPSTONE (CHU-701 Residency & CHU-702 Thesis) — Sovereign Landmark Pavilion
# ---------------------------------------------------------------------------
def render_msc_capstone(asset_id: str, rng: np.random.Generator) -> Image.Image:
    """M.Sc. Residency & Thesis: cathedral-scale glass ribs framing a sovereign celestial masterwork."""
    p = _scene_profile(asset_id, rng)
    cv = _init_canvas(rng, p, top_tint=(6, 10, 26))
    cx, cy, sc = p["cx"], p["cy"], p["scale"]

    # Grand vaulted glass-and-slate cathedral ribs converging overhead
    for k in range(-4, 5):
        base_x = cx + k * 340 * sc
        pts = cubic_bezier((base_x, H), (base_x * 0.7 + cx * 0.3, H * 0.45), (base_x * 0.3 + cx * 0.7, H * 0.14), (cx, H * 0.04), steps=60)
        cv.draw.line(pts, fill=rgba(C_SLATE_MID2, 165), width=12)
        cv.draw.line(pts, fill=rgba(C_SOFT_SLATE, 105), width=2)

    # Grand stepped podium
    _draw_poly_plinth(cv, cx, cy + 310 * sc, 640 * sc, 240 * sc, 8, 92, C_AMBER)
    _draw_poly_plinth(cv, cx, cy + 230 * sc, 410 * sc, 155 * sc, 8, 68, C_TEAL)

    # Monumental triple-gimbal celestial armillary & crystalline landmark monolith
    for rx, ry, tilt, col in [(420, 420, 0, C_COPPER), (420, 185, -24, C_TEAL_BRIGHT), (360, 165, 28, C_AMBER_BRIGHT), (275, 275, 14, C_PALE_SLATE)]:
        draw_ellipse_ring_3d(cv, cx, cy - 85 * sc, rx * sc, ry * sc, tilt, col, width=6 if col == C_COPPER else 4, alpha=210, glow=(col in (C_TEAL_BRIGHT, C_AMBER_BRIGHT)))

    spire = [(cx, cy - 355 * sc), (cx + 125 * sc, cy - 85 * sc), (cx, cy + 165 * sc), (cx - 125 * sc, cy - 85 * sc)]
    cv.draw_glow_polygon(spire, C_OBSIDIAN, 238, C_AMBER_BRIGHT, 245, 4, 155)
    cv.draw_glow_node(cx, cy - 85 * sc, 20.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final(mirror_x=p["mirror_x"])


# ---------------------------------------------------------------------------
# 20. INSTITUTIONAL BANNERS (Program / Governance / Shadow Transcript)
# ---------------------------------------------------------------------------
def render_institution(asset_id: str, rng: np.random.Generator) -> Image.Image:
    aid = asset_id.lower()
    if "transcript" in aid or "credential" in aid or "badge" in aid:
        return render_track_b_pqc(asset_id, rng)
    if "governance" in aid or "accredit" in aid or "charter" in aid:
        return render_track_f_policy(asset_id, rng)
    return render_msc_core(asset_id, rng)
