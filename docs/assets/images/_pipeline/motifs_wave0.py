#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Preserved Wave 0 Bespoke Flagship Renderers (v1.1)

Exact deterministic renderers for the 5 Wave 0 approved covers:
- MTH-121
- hero-campus
- lab-tartarus
- track-a-ai-crs
- gate-1

Kept bit-for-bit identical so Wave 0 approved assets remain 100% reproducible.
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image, ImageFilter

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
    OUT_H,
    OUT_W,
    W,
    EditorialCanvas,
    cubic_bezier,
    draw_ellipse_ring_3d,
    draw_hex_shield_plate,
    draw_modernist_curtain_wall,
    lerp_color,
    project_3d_iso,
    rgba,
)


def render_wave0_mth121(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(
        rng, top_color=(7, 13, 30), bottom_color=(11, 19, 43), horizon_y=0.48, horizon_tint=(18, 30, 58)
    )
    cv.add_radial_light(0.28, 0.46, 0.36, 0.34, C_TEAL, intensity=0.23)
    cv.add_radial_light(0.67, 0.52, 0.34, 0.28, C_AMBER, intensity=0.27)
    cv.add_radial_light(0.50, 0.52, 0.24, 0.22, C_SLATE_MID2, intensity=0.16)

    cv.draw_iso_grid(W * 0.5, H * 0.62, step=92, count=28, color=C_SOFT_SLATE, alpha=22)

    bench = cv.draw_iso_box(
        W * 0.50, H * 0.90, dx=1140, dy=1140, dz=78,
        top_col=(24, 34, 60), left_col=(16, 24, 46), right_col=(12, 18, 36),
        edge_col=C_SOFT_SLATE, edge_alpha=140, edge_w=3,
    )
    bench_top_poly = [bench["t0"], bench["t1"], bench["t2"], bench["t3"]]
    cv.draw_iso_grid(W * 0.50, H * 0.56, step=76, count=18, color=C_SOFT_SLATE, alpha=34, clip_polygon=bench_top_poly)

    groove_pts = [
        project_3d_iso(-460, -460, 0, W * 0.50, H * 0.54),
        project_3d_iso(460, -460, 0, W * 0.50, H * 0.54),
        project_3d_iso(460, 460, 0, W * 0.50, H * 0.54),
        project_3d_iso(-460, 460, 0, W * 0.50, H * 0.54),
        project_3d_iso(-460, -460, 0, W * 0.50, H * 0.54),
    ]
    cv.draw.line(groove_pts, fill=rgba(C_TEAL, 72), width=3)

    for (bx, by, sx, sy) in [
        (120, 110, 1, 1), (W - 120, 110, -1, 1), (120, H - 110, 1, -1), (W - 120, H - 110, -1, -1)
    ]:
        cv.draw.line([(bx, by + sy * 54), (bx, by), (bx + sx * 54, by)], fill=rgba(C_SOFT_SLATE, 75), width=3)

    a_param = float(rng.uniform(-1.55, -1.05))
    for idx, b_param in enumerate([0.75, 1.15, 1.65]):
        upper, lower = [], []
        for s in range(180):
            xv = -1.6 + 3.4 * (s / 179.0)
            rhs = xv**3 + a_param * xv + b_param
            if rhs >= 0.0:
                yv = math.sqrt(rhs)
                px = W * 0.36 + xv * 240.0
                py_u = H * 0.45 - yv * 110.0
                py_l = H * 0.45 + yv * 110.0
                if 60 < px < W - 60 and 60 < py_u < H - 60:
                    upper.append((px, py_u))
                    lower.append((px, py_l))
        if len(upper) > 8:
            alpha_line = 55 + idx * 25
            cv.draw.line(upper, fill=rgba(C_TEAL, alpha_line), width=2)
            cv.draw.line(lower, fill=rgba(C_TEAL, alpha_line), width=2)
            if idx == 1:
                cv.draw_glow_polyline(upper, C_TEAL, core_w=3, tight_w=10, wide_w=24, tight_alpha=120, wide_alpha=50)
                cv.draw_glow_polyline(lower, C_TEAL, core_w=3, tight_w=10, wide_w=24, tight_alpha=120, wide_alpha=50)

    col_bx, col_by = W * 0.13, H * 0.52
    cv.draw_iso_box(
        col_bx, col_by, dx=175, dy=150, dz=135,
        top_col=C_SLATE_MID2, left_col=C_MID_SLATE, right_col=C_SLATE_DARK, edge_col=C_SOFT_SLATE, top_glow=C_TEAL,
    )
    emit_x, emit_y = col_bx + 42, col_by - 150
    cv.draw_glow_node(emit_x, emit_y, 9.0, C_TEAL_BRIGHT, C_TEAL_CORE)

    px0, py0 = W * 0.56, H * 0.49
    prism_hit_x, prism_hit_y = px0 - 115, py0 - 8

    for offset in (-26, -11, 0, 11, 26):
        pts = [(emit_x, emit_y + offset * 0.7), (prism_hit_x, prism_hit_y + offset * 0.55)]
        cv.draw_glow_polyline(
            pts,
            C_TEAL_BRIGHT if offset == 0 else C_TEAL,
            core_w=5 if offset == 0 else 2,
            tight_w=16 if offset == 0 else 8,
            wide_w=42 if offset == 0 else 18,
            tight_alpha=180 if offset == 0 else 100,
            wide_alpha=88 if offset == 0 else 36,
        )

    cx, cy = W * 0.48, H * 0.48
    draw_ellipse_ring_3d(cv, cx, cy, 465, 228, -14, C_COPPER, width=7, alpha=170)
    draw_ellipse_ring_3d(cv, cx, cy, 449, 218, -14, C_AMBER_BRIGHT, width=2, alpha=145)
    draw_ellipse_ring_3d(cv, cx, cy, 388, 348, 22, C_SOFT_SLATE, width=5, alpha=130)
    draw_ellipse_ring_3d(cv, cx, cy, 315, 160, 8, C_TEAL, width=3, alpha=145, glow=True)

    lat_ox, lat_oy = W * 0.34, H * 0.46
    lattice_pts = {}
    for ix in range(-1, 2):
        for iy in range(-1, 2):
            for iz in range(-1, 2):
                px, py = project_3d_iso(ix * 112, iy * 112, iz * 108, lat_ox, lat_oy)
                lattice_pts[(ix, iy, iz)] = (px, py)

    for (ix, iy, iz), p in lattice_pts.items():
        for dx, dy, dz in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            nb = (ix + dx, iy + dy, iz + dz)
            if nb in lattice_pts:
                cv.draw.line([p, lattice_pts[nb]], fill=rgba(C_TEAL, 120), width=2)
                if iz == 0:
                    cv.gdraw_tight.line([p, lattice_pts[nb]], fill=rgba(C_TEAL, 70), width=6)

    for (ix, iy, iz), (px, py) in lattice_pts.items():
        if (ix + iy + iz) % 2 == 0:
            r = 26 if (ix == 0 and iy == 0 and iz == 0) else 15
            diamond = [(px, py - r * 1.3), (px + r, py), (px, py + r * 1.3), (px - r, py)]
            cv.draw_glow_polygon(
                diamond, fill_color=C_TEAL_DEEP, fill_alpha=130, edge_color=C_TEAL_BRIGHT, edge_alpha=215, edge_w=2, glow_alpha=85
            )
        cv.draw_glow_node(px, py, 6.5 if iz >= 0 else 4.5, C_TEAL_BRIGHT)

    cv.draw_iso_box(
        W * 0.24, H * 0.80, dx=110, dy=110, dz=58,
        top_col=C_SLATE_MID2, left_col=C_MID_SLATE, right_col=C_SLATE_DARK, edge_col=C_COPPER, edge_alpha=180,
    )
    draw_ellipse_ring_3d(cv, W * 0.24, H * 0.71, 56, 72, 12, C_COPPER, width=5, alpha=205)
    draw_ellipse_ring_3d(cv, W * 0.24, H * 0.71, 44, 58, 12, C_TEAL, width=2, alpha=160, glow=True)

    left_prism = [
        (px0 - 150, py0 + 210), (px0 - 195, py0 - 165), (px0 - 45, py0 - 295),
        (px0 + 25, py0 - 110), (px0 - 18, py0 + 20), (px0 + 12, py0 + 185),
    ]
    cv.draw_glow_polygon(left_prism, C_OBSIDIAN, 238, C_SOFT_SLATE, edge_alpha=200, edge_w=3, glow_alpha=45)
    cv.draw.polygon([(px0 - 195, py0 - 165), (px0 - 45, py0 - 295), (px0 - 65, py0 - 15)], fill=rgba(C_MID_SLATE, 190))
    cv.draw.polygon([(px0 - 65, py0 - 15), (px0 + 25, py0 - 110), (px0 - 18, py0 + 20)], fill=rgba(C_TEAL_DEEP, 165))
    cv.draw_glow_node(prism_hit_x, prism_hit_y, 11.0, C_TEAL_BRIGHT, C_TEAL_CORE)

    seam_dx, seam_dy = 34, -18
    right_shard = [
        (px0 + 25 + seam_dx, py0 - 110 + seam_dy), (px0 + 170 + seam_dx, py0 - 205 + seam_dy),
        (px0 + 220 + seam_dx, py0 + 130 + seam_dy), (px0 + 50 + seam_dx, py0 + 225 + seam_dy),
        (px0 + 12 + seam_dx, py0 + 185 + seam_dy), (px0 - 18 + seam_dx, py0 + 20 + seam_dy),
    ]
    cv.draw_glow_polygon(right_shard, (16, 22, 42), 232, C_AMBER, edge_alpha=220, edge_w=3, glow_alpha=120)
    cv.draw.polygon(
        [(px0 + 25 + seam_dx, py0 - 110 + seam_dy), (px0 + 170 + seam_dx, py0 - 205 + seam_dy), (px0 + 95 + seam_dx, py0 + 40)],
        fill=rgba(C_AMBER_DEEP, 125),
    )

    fracture_pts = [
        (px0 + 42, py0 - 120), (px0 + 8, py0 - 35), (px0 + 22, py0 + 18), (px0 - 4, py0 + 102), (px0 + 28, py0 + 195),
    ]
    cv.draw_glow_polyline(
        fracture_pts, C_AMBER, core_color=C_AMBER_CORE, core_w=6, tight_w=18, wide_w=56, tight_alpha=225, wide_alpha=140
    )

    for k in range(12):
        ang = rng.uniform(-1.1, 1.1)
        dist = rng.uniform(135, 395)
        sx = px0 + 90 + math.cos(ang) * dist
        sy = py0 - 20 + math.sin(ang) * dist * 0.72
        sz = rng.uniform(18, 48)
        rot = rng.uniform(0, math.pi)
        shard = [
            (sx + math.cos(rot) * sz, sy + math.sin(rot) * sz),
            (sx + math.cos(rot + 1.9) * sz * 0.55, sy + math.sin(rot + 1.9) * sz * 0.55),
            (sx + math.cos(rot + 3.4) * sz * 0.9, sy + math.sin(rot + 3.4) * sz * 0.9),
            (sx + math.cos(rot + 4.9) * sz * 0.45, sy + math.sin(rot + 4.9) * sz * 0.45),
        ]
        col_edge = C_AMBER_BRIGHT if k % 3 != 0 else C_TEAL_BRIGHT
        cv.draw_glow_polygon(shard, C_MID_SLATE, 195, col_edge, edge_alpha=205, edge_w=2, glow_alpha=75)

    caustic_origin = (px0 + 16, py0 + 15)
    for j in range(9):
        frac = (j - 4) / 4.0
        target_x = W * 0.96
        target_y = H * (0.48 + frac * 0.34)
        col = C_AMBER if abs(frac) < 0.75 else C_AMBER_BRIGHT
        cv.draw_glow_polyline(
            [caustic_origin, (target_x, target_y)], col, core_color=C_AMBER_CORE,
            core_w=4 if j in (3, 4, 5) else 2, tight_w=14 if j in (3, 4, 5) else 8,
            wide_w=38 if j in (3, 4, 5) else 20, tight_alpha=160 if j in (3, 4, 5) else 95,
            wide_alpha=78 if j in (3, 4, 5) else 40,
        )

    for r_idx in range(4):
        rx = 120 + r_idx * 85
        draw_ellipse_ring_3d(cv, W * 0.75, H * 0.73, rx, rx * 0.46, -8, C_AMBER, width=2, alpha=115 - r_idx * 18, glow=(r_idx == 0))

    return cv.render_final()


def render_wave0_hero_campus(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(
        rng, top_color=(6, 11, 27), bottom_color=(12, 22, 48), horizon_y=0.61, horizon_tint=(30, 52, 92)
    )
    cv.add_radial_light(0.50, 0.56, 0.58, 0.22, (48, 88, 142), intensity=0.30)
    cv.add_radial_light(0.50, 0.50, 0.28, 0.18, C_AMBER, intensity=0.18)
    cv.add_radial_light(0.22, 0.45, 0.26, 0.20, C_TEAL, intensity=0.15)
    cv.add_radial_light(0.78, 0.45, 0.26, 0.20, C_TEAL, intensity=0.15)

    for _ in range(10):
        cx = float(rng.uniform(0.05, 0.95)) * W
        cy = float(rng.uniform(0.08, 0.36)) * H
        rw = float(rng.uniform(360, 860))
        rh = float(rng.uniform(20, 52))
        cv.gdraw_wide.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=rgba(C_SOFT_SLATE, 22))

    waterline = int(H * 0.65)
    ly_bot = waterline - 42

    for x0, x1, top_f in [
        (0.01, 0.12, 0.47), (0.11, 0.22, 0.43), (0.28, 0.38, 0.48),
        (0.62, 0.72, 0.47), (0.78, 0.89, 0.42), (0.88, 0.99, 0.49),
    ]:
        cv.draw.rectangle([x0 * W, top_f * H, x1 * W, ly_bot], fill=rgba((14, 22, 44), 235))
        cv.draw.line([(x0 * W, top_f * H), (x1 * W, top_f * H)], fill=rgba(C_SOFT_SLATE, 65), width=2)

    cv.draw.rectangle([0, ly_bot, W, waterline + 8], fill=rgba((18, 26, 48), 255))
    cv.draw.line([(0, ly_bot), (W, ly_bot)], fill=rgba(C_SOFT_SLATE, 135), width=3)
    cv.draw.line([(0, waterline + 6), (W, waterline + 6)], fill=rgba(C_TEAL, 100), width=3)

    for bx in np.linspace(W * 0.04, W * 0.96, 24):
        cv.draw_glow_node(float(bx), waterline - 20, 4.2, C_AMBER, C_AMBER_CORE)

    lx0, lx1, ly_top = W * 0.055, W * 0.305, H * 0.355
    cv.draw.polygon([(lx0, ly_bot), (lx1, ly_bot), (lx1, ly_top), (lx0, ly_top + 22)], fill=rgba(C_MID_SLATE, 255))
    cv.draw.polygon([(lx1, ly_bot), (lx1 + 110, ly_bot), (lx1 + 110, ly_top + 36), (lx1, ly_top)], fill=rgba(C_SLATE_DARK, 255))
    draw_modernist_curtain_wall(
        cv.draw, cv.gdraw_tight,
        (lx0 + 20, ly_bot - 14), (lx1 - 18, ly_bot - 14), (lx1 - 18, ly_top + 24), (lx0 + 20, ly_top + 42),
        floors=6, bays=12, rng=rng,
    )
    cv.draw_glow_polyline([(lx0, ly_top + 22), (lx1, ly_top), (lx1 + 110, ly_top + 36)], C_TEAL, core_w=3, tight_w=10, wide_w=24)

    dome_cx, dome_cy, dome_r = W * 0.195, ly_top + 10, 126
    cv.draw.pieslice([dome_cx - dome_r, dome_cy - dome_r, dome_cx + dome_r, dome_cy + dome_r], 180, 360, fill=rgba((20, 32, 60), 240))
    for ang_deg in range(180, 361, 20):
        rad = math.radians(ang_deg)
        cv.draw.line([(dome_cx, dome_cy), (dome_cx + dome_r * math.cos(rad), dome_cy + dome_r * math.sin(rad))], fill=rgba(C_TEAL, 120), width=2)
    for frac in (0.38, 0.70, 1.0):
        r_arc = dome_r * frac
        pts = [(dome_cx + r_arc * math.cos(math.radians(a)), dome_cy + r_arc * math.sin(math.radians(a))) for a in range(180, 361, 5)]
        cv.draw.line(pts, fill=rgba(C_SOFT_SLATE, 130), width=2)
    cv.draw_glow_polyline(
        [(dome_cx + dome_r * math.cos(math.radians(a)), dome_cy + dome_r * math.sin(math.radians(a))) for a in range(180, 361, 4)],
        C_TEAL, core_w=3, tight_w=10, wide_w=22, tight_alpha=120, wide_alpha=48,
    )

    rx0, rx1, ry_top = W * 0.695, W * 0.945, H * 0.315
    cv.draw.polygon([(rx0 - 110, ly_bot), (rx0, ly_bot), (rx0, ry_top), (rx0 - 110, ry_top + 42)], fill=rgba((18, 28, 52), 255))
    cv.draw.polygon([(rx0, ly_bot), (rx1, ly_bot), (rx1, ry_top + 26), (rx0, ry_top)], fill=rgba(C_MID_SLATE, 255))
    draw_modernist_curtain_wall(
        cv.draw, cv.gdraw_tight,
        (rx0 + 18, ly_bot - 14), (rx1 - 20, ly_bot - 14), (rx1 - 20, ry_top + 44), (rx0 + 18, ry_top + 24),
        floors=7, bays=12, rng=rng,
    )
    cant_bl, cant_br = (rx0 - 155, ry_top + 118), (rx0 + 18, ry_top + 102)
    cant_tr, cant_tl = (rx0 + 18, ry_top + 12), (rx0 - 155, ry_top + 32)
    cv.draw_glow_polygon([cant_bl, cant_br, cant_tr, cant_tl], (22, 38, 68), 235, C_TEAL, edge_alpha=185, edge_w=3, glow_alpha=75)
    draw_modernist_curtain_wall(
        cv.draw, cv.gdraw_tight,
        (cant_bl[0] + 10, cant_bl[1] - 10), (cant_br[0] - 10, cant_br[1] - 10),
        (cant_tr[0] - 10, cant_tr[1] + 10), (cant_tl[0] + 10, cant_tl[1] + 10),
        floors=2, bays=6, rng=rng,
    )
    cv.draw.line([(rx0 - 95, cant_bl[1] - 4), (rx0 - 10, ry_top + 225)], fill=rgba(C_SOFT_SLATE, 175), width=6)
    cv.draw_glow_polyline([(rx0 - 110, ry_top + 42), (rx0, ry_top), (rx1, ry_top + 26)], C_TEAL, core_w=3, tight_w=10, wide_w=24)

    for bridge_y, x_start, x_end in ((H * 0.455, W * 0.305, W * 0.415), (H * 0.445, W * 0.585, W * 0.695)):
        bh = 38
        cv.draw.rectangle([x_start, bridge_y, x_end, bridge_y + bh], fill=rgba((24, 42, 74), 205))
        cv.draw_glow_polyline([(x_start, bridge_y), (x_end, bridge_y)], C_TEAL_BRIGHT, core_w=3, tight_w=10, wide_w=24)
        cv.draw_glow_polyline([(x_start, bridge_y + bh), (x_end, bridge_y + bh)], C_TEAL, core_w=3, tight_w=10, wide_w=22)
        for mx in np.linspace(x_start + 22, x_end - 22, 8):
            cv.draw.line([(mx, bridge_y), (mx, bridge_y + bh)], fill=rgba(C_SOFT_SLATE, 130), width=2)

    pcx, p_base, p_peak, p_w = W * 0.50, ly_bot, H * 0.155, 395
    left_facet = [(pcx - p_w, p_base), (pcx, p_base), (pcx, p_peak), (pcx - p_w * 0.82, H * 0.27)]
    right_facet = [(pcx, p_base), (pcx + p_w, p_base), (pcx + p_w * 0.82, H * 0.27), (pcx, p_peak)]
    cv.draw.polygon(left_facet, fill=rgba((22, 36, 68), 240))
    cv.draw.polygon(right_facet, fill=rgba((15, 25, 50), 240))

    for tier_i, (tw_bot, tw_top, ty_bot, ty_top, col_t, alp) in enumerate([
        (230, 175, p_base - 12, H * 0.36, C_AMBER_DEEP, 125),
        (170, 125, p_base - 18, H * 0.41, C_AMBER, 135),
        (108, 76, p_base - 24, H * 0.47, C_AMBER_BRIGHT, 115),
    ]):
        poly = [(pcx - tw_bot, ty_bot), (pcx + tw_bot, ty_bot), (pcx + tw_top, ty_top), (pcx - tw_top, ty_top)]
        cv.draw.polygon(poly, fill=rgba(col_t, alp))
        if tier_i == 1:
            cv.gdraw_wide.polygon(poly, fill=rgba(C_AMBER, 95))
            cv.gdraw_tight.polygon(poly, fill=rgba(C_AMBER_BRIGHT, 65))

    for lv in range(1, 6):
        fy = p_base - lv * 102
        half_w = p_w * (1.0 - 0.16 * (lv / 6.0))
        cv.draw.line([(pcx - half_w + 18, fy), (pcx + half_w - 18, fy)], fill=rgba(C_OBSIDIAN, 225), width=10)
        cv.draw.line([(pcx - half_w + 18, fy - 4), (pcx + half_w - 18, fy - 4)], fill=rgba(C_AMBER_BRIGHT, 175), width=4)
        cv.gdraw_tight.line([(pcx - half_w + 26, fy - 4), (pcx + half_w - 26, fy - 4)], fill=rgba(C_AMBER, 85), width=12)

    for i in range(0, 7):
        t = i / 6.0
        cv.draw.line([(pcx - p_w * (1 - t), p_base), (pcx - p_w * 0.82 * (1 - t), H * 0.27 + (p_peak - H * 0.27) * t)], fill=rgba(C_SOFT_SLATE, 135), width=3)
        cv.draw.line([(pcx + p_w * (1 - t), p_base), (pcx + p_w * 0.82 * (1 - t), H * 0.27 + (p_peak - H * 0.27) * t)], fill=rgba(C_SOFT_SLATE, 120), width=3)

    crown = [(pcx - p_w, p_base), (pcx - p_w * 0.82, H * 0.27), (pcx, p_peak), (pcx + p_w * 0.82, H * 0.27), (pcx + p_w, p_base)]
    cv.draw_glow_polyline(crown, C_TEAL_BRIGHT, core_w=4, tight_w=14, wide_w=36, tight_alpha=185, wide_alpha=90)
    cv.draw_glow_polyline([(pcx, p_peak), (pcx, p_base)], C_TEAL, core_w=3, tight_w=10, wide_w=24, tight_alpha=125, wide_alpha=55)

    pre = cv.render_final(grain_strength=0.0)
    pre_arr = np.asarray(pre, dtype=np.float32)

    wl_out = int(OUT_H * 0.65)
    water_h = OUT_H - wl_out
    src_slice = pre_arr[max(0, wl_out - water_h) : wl_out, :, :][::-1, :, :].copy()

    y_idx = np.arange(water_h, dtype=np.float32)[:, None]
    x_idx = np.arange(OUT_W, dtype=np.float32)[None, :]
    depth_t = y_idx / float(water_h)
    ripple = (
        np.sin(y_idx * 0.72 + x_idx * 0.018) * (1.2 + 3.8 * depth_t)
        + np.sin(y_idx * 1.45 - x_idx * 0.035) * (0.6 + 1.8 * depth_t)
    )
    sample_x = np.clip((x_idx + ripple).astype(np.int32), 0, OUT_W - 1)
    sample_y = np.arange(water_h, dtype=np.int32)[:, None]
    refl = src_slice[sample_y, sample_x, :]

    refl_img = Image.fromarray(np.clip(refl, 0, 255).astype(np.uint8), mode="RGB").filter(ImageFilter.GaussianBlur(radius=1.1))
    refl = np.asarray(refl_img, dtype=np.float32)

    atten = (0.60 - 0.32 * depth_t)[:, :, None]
    water_tint = np.array(C_DEEP_NAVY, dtype=np.float32)[None, None, :]
    water = refl * atten + water_tint * (1.0 - atten)

    shimmer = np.clip(np.sin(y_idx * 1.15 + np.sin(x_idx * 0.03) * 1.6), 0.0, 1.0) ** 10
    shimmer_mask = shimmer * (0.09 + 0.12 * (1.0 - depth_t))
    water += shimmer_mask[:, :, None] * np.array([58.0, 108.0, 148.0], dtype=np.float32)[None, None, :]

    pre_arr[wl_out:, :, :] = water
    pre_arr[wl_out : wl_out + 2, :, :] = np.clip(pre_arr[wl_out : wl_out + 2, :, :] + 26.0, 0, 255)
    noise = rng.normal(0.0, 1.7, size=(OUT_H, OUT_W, 1)).astype(np.float32)
    return Image.fromarray(np.clip(pre_arr + noise, 0.0, 255.0).astype(np.uint8), mode="RGB")


def render_wave0_lab_tartarus(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 10, 24), bottom_color=(10, 17, 38), horizon_y=0.42)
    cv.add_radial_light(0.50, 0.28, 0.44, 0.24, C_TEAL, intensity=0.22)
    cv.add_radial_light(0.60, 0.72, 0.28, 0.22, C_AMBER, intensity=0.30)
    cv.add_radial_light(0.24, 0.48, 0.26, 0.24, C_TEAL_DEEP, intensity=0.22)

    corner_x, corner_y = W * 0.50, H * 0.50
    left_wall_poly = [(0, H * 0.06), (corner_x, 0), (corner_x, corner_y), (0, corner_y + 290)]
    right_wall_poly = [(corner_x, 0), (W, H * 0.06), (W, corner_y + 290), (corner_x, corner_y)]
    floor_poly = [(0, corner_y + 290), (corner_x, corner_y), (W, corner_y + 290), (W, H), (0, H)]

    cv.draw.polygon(left_wall_poly, fill=rgba((13, 20, 40), 255))
    cv.draw.polygon(right_wall_poly, fill=rgba((10, 16, 33), 255))
    cv.draw.line([(corner_x, 0), (corner_x, corner_y)], fill=rgba(C_SLATE_EDGE, 85), width=4)

    for i in range(1, 11):
        t = i / 11.0
        lx = corner_x * (1.0 - t)
        ly_top, ly_bot = t * H * 0.06, corner_y + t * 290
        cv.draw.line([(lx, ly_top), (lx, ly_bot)], fill=rgba(C_SLATE_MID2, 115), width=8)
        cv.draw.line([(lx + 4, ly_top), (lx + 4, ly_bot)], fill=rgba(C_OBSIDIAN, 150), width=4)
        cv.draw.line([(lx - 38, ly_top + 88), (lx + 26, ly_top + 80)], fill=rgba(C_COPPER, 185), width=16)

        rx = corner_x + (W - corner_x) * t
        ry_top, ry_bot = t * H * 0.06, corner_y + t * 290
        cv.draw.line([(rx, ry_top), (rx, ry_bot)], fill=rgba(C_MID_SLATE, 115), width=8)
        cv.draw.line([(rx - 4, ry_top), (rx - 4, ry_bot)], fill=rgba(C_OBSIDIAN, 150), width=4)
        cv.draw.line([(rx - 26, ry_top + 80), (rx + 38, ry_top + 88)], fill=rgba(C_COPPER, 155), width=16)

    cv.draw_glow_polyline(
        [(W * 0.04, H * 0.085), (corner_x, H * 0.025), (W * 0.96, H * 0.085)],
        C_SOFT_SLATE, core_w=4, tight_w=14, wide_w=42, tight_alpha=125, wide_alpha=55,
    )

    cv.draw.polygon(floor_poly, fill=rgba((16, 23, 44), 255))
    cv.draw_iso_grid(corner_x, corner_y + 120, step=86, count=26, color=C_SOFT_SLATE, alpha=38, clip_polygon=floor_poly)
    cv.draw.line([(0, corner_y + 290), (corner_x, corner_y), (W, corner_y + 290)], fill=rgba(C_SLATE_EDGE, 145), width=4)

    spine_top, spine_bot = (corner_x, H * 0.03), (corner_x, H * 0.34)
    cv.draw.polygon(
        [(corner_x - 32, spine_top[1]), (corner_x + 32, spine_top[1]), (corner_x + 22, spine_bot[1]), (corner_x - 22, spine_bot[1])],
        fill=rgba(C_MID_SLATE, 235),
    )
    cv.draw.line([(corner_x - 22, spine_top[1]), (corner_x - 16, spine_bot[1])], fill=rgba(C_SOFT_SLATE, 145), width=3)
    cv.draw.line([(corner_x + 22, spine_top[1]), (corner_x + 16, spine_bot[1])], fill=rgba(C_SOFT_SLATE, 145), width=3)
    cv.draw_glow_polyline([(corner_x, spine_top[1] + 24), (corner_x, spine_bot[1] - 6)], C_TEAL, core_w=4, tight_w=12, wide_w=28, tight_alpha=145, wide_alpha=60)
    cv.draw_iso_box(corner_x, spine_bot[1] + 38, dx=78, dy=78, dz=34, top_col=C_SLATE_MID2, edge_col=C_TEAL, top_glow=C_TEAL)

    left_row_tops, right_row_tops = [], []
    for row_idx in range(5):
        bx_l, by_l = corner_x - 240 - row_idx * 175, corner_y + 145 + row_idx * 102
        box_l = cv.draw_iso_box(
            bx_l, by_l, dx=118, dy=152, dz=435,
            top_col=(30, 40, 68), left_col=(18, 25, 46), right_col=(12, 18, 34),
            edge_col=C_SOFT_SLATE, edge_alpha=140, top_glow=C_TEAL if row_idx % 2 == 0 else None,
        )
        left_row_tops.append(((box_l["t0"][0] + box_l["t2"][0]) * 0.5, (box_l["t0"][1] + box_l["t2"][1]) * 0.5))
        for slot in range(9):
            sy = box_l["t0"][1] + 42 + slot * 38
            cv.draw.line([(box_l["t0"][0] + 12, sy), (box_l["t1"][0] - 10, sy - 42)], fill=rgba(C_SLATE_EDGE, 88), width=3)
            if slot in (1, 4, 7):
                cv.draw_glow_node(box_l["t0"][0] + 22, sy - 6, 3.2, C_TEAL_BRIGHT if slot != 4 else C_AMBER)

        bx_r, by_r = corner_x + 240 + row_idx * 175, corner_y + 145 + row_idx * 102
        box_r = cv.draw_iso_box(
            bx_r, by_r, dx=152, dy=118, dz=435,
            top_col=(30, 40, 68), left_col=(14, 20, 38), right_col=(20, 28, 52),
            edge_col=C_SOFT_SLATE, edge_alpha=140, top_glow=C_TEAL if row_idx % 2 == 0 else None,
        )
        right_row_tops.append(((box_r["t0"][0] + box_r["t2"][0]) * 0.5, (box_r["t0"][1] + box_r["t2"][1]) * 0.5))
        for slot in range(9):
            sy = box_r["t0"][1] + 42 + slot * 38
            cv.draw.line([(box_r["t0"][0] - 12, sy), (box_r["t3"][0] + 10, sy - 42)], fill=rgba(C_SLATE_EDGE, 88), width=3)
            if slot in (2, 5, 8):
                cv.draw_glow_node(box_r["t0"][0] - 22, sy - 6, 3.2, C_TEAL_BRIGHT if slot != 5 else C_AMBER)

    for idx in range(5):
        p_start, p_end = left_row_tops[idx], right_row_tops[idx]
        arch_h = 195 + idx * 14
        for strand in (-16, 0, 16):
            arc = cubic_bezier(p_start, (p_start[0] + 145, p_start[1] - arch_h + strand), (p_end[0] - 145, p_end[1] - arch_h + strand), p_end, steps=60)
            cv.draw_glow_polyline(
                arc, C_TEAL_BRIGHT if strand == 0 else C_TEAL,
                core_w=4 if strand == 0 else 2, tight_w=12 if strand == 0 else 7, wide_w=32 if strand == 0 else 16,
                tight_alpha=175 if strand == 0 else 95, wide_alpha=80 if strand == 0 else 35,
            )

    con_x, con_y = W * 0.55, H * 0.90
    cv.draw_iso_box(con_x, con_y, dx=285, dy=225, dz=182, top_col=(36, 48, 76), left_col=(24, 34, 58), right_col=(16, 24, 44), edge_col=C_SOFT_SLATE, edge_alpha=180, edge_w=3)
    deck = cv.draw_iso_box(con_x, con_y - 182, dx=315, dy=250, dz=56, top_col=(44, 58, 90), left_col=(28, 39, 66), right_col=(20, 29, 50), edge_col=C_PALE_SLATE, edge_alpha=185, edge_w=3, top_glow=C_AMBER)
    kx, ky = (deck["t0"][0] + deck["t2"][0]) * 0.5 - 15, (deck["t0"][1] + deck["t2"][1]) * 0.5 - 6

    draw_ellipse_ring_3d(cv, kx, ky, 95, 56, 0, C_COPPER, width=10, alpha=235)
    cv.draw.ellipse([kx - 78, ky - 45, kx + 78, ky + 45], fill=rgba(C_OBSIDIAN, 245))
    draw_ellipse_ring_3d(cv, kx, ky, 74, 42, 0, C_AMBER, width=5, alpha=240, glow=True)

    cv.draw.ellipse([kx - 52, ky - 38, kx + 52, ky + 22], fill=rgba(C_AMBER_DEEP, 245))
    cv.draw.ellipse([kx - 48, ky - 56, kx + 48, ky - 2], fill=rgba(C_AMBER, 250))
    cv.gdraw_wide.ellipse([kx - 92, ky - 75, kx + 92, ky + 42], fill=rgba(C_AMBER, 135))
    cv.gdraw_tight.ellipse([kx - 56, ky - 58, kx + 56, ky + 10], fill=rgba(C_AMBER_BRIGHT, 170))
    cv.draw.polygon([(kx - 38, ky - 36), (kx + 38, ky - 18), (kx + 32, ky - 6), (kx - 44, ky - 24)], fill=rgba(C_AMBER_CORE, 245))

    shroud = [(kx - 76, ky - 24), (kx - 30, ky - 135), (kx + 66, ky - 118), (kx + 76, ky - 20)]
    cv.draw_glow_polygon(shroud, (120, 170, 200), 38, C_PALE_SLATE, edge_alpha=155, edge_w=2, glow_alpha=35)

    for idx in range(4):
        tx, ty = kx + 106 + idx * 34, ky - 14 - idx * 18
        cv.draw.ellipse([tx - 10, ty - 6, tx + 10, ty + 6], fill=rgba(C_OBSIDIAN, 240))
        cv.draw.line([(tx, ty), (tx + 4, ty - 26)], fill=rgba(C_PALE_SLATE, 235), width=6)
        cv.draw_glow_node(tx + 4, ty - 28, 5.0, C_AMBER if idx < 2 else C_TEAL_BRIGHT)

    for idx in range(5):
        cv.draw_glow_node(kx - 126 + idx * 30, ky + 26 + idx * 16, 5.2, C_AMBER_BRIGHT if idx % 2 == 0 else C_TEAL_BRIGHT)

    return cv.render_final()


def render_wave0_track_a(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 11, 28), bottom_color=(10, 18, 42), horizon_y=0.50)
    cv.add_radial_light(0.50, 0.48, 0.36, 0.34, C_TEAL, intensity=0.30)
    cv.add_radial_light(0.64, 0.47, 0.25, 0.24, C_AMBER, intensity=0.29)
    cv.add_radial_light(0.50, 0.80, 0.42, 0.16, C_TEAL_DEEP, intensity=0.22)

    cx, cy = W * 0.50, H * 0.47
    chamber_cy = H * 0.67
    for rx, ry, col_ring, w_ring in [
        (1400, 560, C_MID_SLATE, 26), (1150, 460, C_SLATE_DARK, 20), (920, 368, C_MID_SLATE, 16),
        (705, 282, C_SLATE_MID2, 12), (510, 204, C_TEAL_DEEP, 7),
    ]:
        draw_ellipse_ring_3d(cv, cx, chamber_cy, rx, ry, 0, col_ring, width=w_ring, alpha=215)
        draw_ellipse_ring_3d(cv, cx, chamber_cy, rx - 15, ry - 6, 0, C_SOFT_SLATE, width=2, alpha=105)

    for k in range(16):
        ang = k * (2 * math.pi / 16.0)
        cv.draw.line([(cx + 250 * math.cos(ang), chamber_cy + 100 * math.sin(ang)), (cx + 1450 * math.cos(ang), chamber_cy + 585 * math.sin(ang))], fill=rgba(C_SLATE_EDGE, 70), width=3)

    for sgn in (-1, 1):
        for r_off in (0, 145, 290):
            pts = cubic_bezier((cx + sgn * (480 + r_off), 0), (cx + sgn * (940 + r_off * 0.55), H * 0.14), (cx + sgn * (1290 + r_off * 0.3), H * 0.42), (cx + sgn * 1580, H * 0.72))
            cv.draw.line(pts, fill=rgba(C_SLATE_MID2, 120), width=9)
            cv.draw.line(pts, fill=rgba(C_SOFT_SLATE, 80), width=2)

    draw_ellipse_ring_3d(cv, cx, cy, 620, 270, -8, C_SLATE_EDGE, width=5, alpha=145)
    draw_ellipse_ring_3d(cv, cx, cy, 515, 360, 14, C_TEAL_DEEP, width=4, alpha=150)

    ring_specs = [(610, 265, -8.0, 10, 118, 92), (500, 345, 14.0, 8, 102, 82)]
    back_shields, front_shields = [], []
    for r_idx, (orx, ory, tilt_deg, count, prx, pry) in enumerate(ring_specs):
        t_rad = math.radians(tilt_deg)
        ca, sa = math.cos(t_rad), math.sin(t_rad)
        for p in range(count):
            theta = p * (2 * math.pi / count) + (0.28 if r_idx == 1 else 0.08)
            lx, ly = orx * math.cos(theta), ory * math.sin(theta)
            sx, sy = cx + lx * ca - ly * sa, cy + lx * sa + ly * ca
            depth = math.sin(theta)
            foreshort = 0.55 + 0.45 * abs(depth)
            entry = (depth, r_idx, p, sx, sy, prx * foreshort, pry, t_rad + math.cos(theta) * 0.22)
            (back_shields if depth < 0 else front_shields).append(entry)

    for _, r_idx, _, sx, sy, prx, pry, rot in sorted(back_shields, key=lambda x: x[0]):
        draw_hex_shield_plate(cv, sx, sy, prx, pry, rot, (18, 34, 62), 105, C_SOFT_SLATE if r_idx == 0 else C_TEAL, 125, 2, 35)

    phi = (1.0 + math.sqrt(5.0)) / 2.0
    raw_verts = [
        (-1, phi, 0), (1, phi, 0), (-1, -phi, 0), (1, -phi, 0), (0, -1, phi), (0, 1, phi),
        (0, -1, -phi), (0, 1, -phi), (phi, 0, -1), (phi, 0, 1), (-phi, 0, -1), (-phi, 0, 1),
    ]
    inner_verts = [(0.55, 0, 0), (-0.55, 0, 0), (0, 0.55, 0), (0, -0.55, 0), (0, 0, 0.55), (0, 0, -0.55)]
    all_v3 = raw_verts + inner_verts

    rot_y, rot_x = float(rng.uniform(0.35, 0.72)), float(rng.uniform(0.28, 0.52))
    cy_r, sy_r, cx_r, sx_r = math.cos(rot_y), math.sin(rot_y), math.cos(rot_x), math.sin(rot_x)
    proj_pts = []
    for vx, vy, vz in all_v3:
        x1, z1 = vx * cy_r + vz * sy_r, -vx * sy_r + vz * cy_r
        y2, z2 = vy * cx_r - z1 * sx_r, vy * sx_r + z1 * cx_r
        proj_pts.append((cx + x1 * 172.0, cy + y2 * 172.0, z2))

    outer_n = len(raw_verts)
    for i in range(outer_n):
        for j in range(i + 1, outer_n):
            if math.dist(raw_verts[i], raw_verts[j]) < 2.1:
                for k in range(j + 1, outer_n):
                    if math.dist(raw_verts[j], raw_verts[k]) < 2.1 and math.dist(raw_verts[i], raw_verts[k]) < 2.1:
                        z_avg = (proj_pts[i][2] + proj_pts[j][2] + proj_pts[k][2]) / 3.0
                        shade = lerp_color(C_OBSIDIAN, C_TEAL_DEEP, max(0.0, min(1.0, (z_avg + 1.8) / 3.6)))
                        cv.draw.polygon([(proj_pts[i][0], proj_pts[i][1]), (proj_pts[j][0], proj_pts[j][1]), (proj_pts[k][0], proj_pts[k][1])], fill=rgba(shade, 155))

    for i in range(len(all_v3)):
        for j in range(i + 1, len(all_v3)):
            dist3 = math.dist(all_v3[i], all_v3[j])
            if (i < outer_n and j < outer_n and dist3 < 2.1) or (i < outer_n <= j and dist3 < 1.85) or (i >= outer_n and j >= outer_n and dist3 < 0.9):
                is_front = (proj_pts[i][2] + proj_pts[j][2]) > 0
                cv.draw_glow_polyline(
                    [(proj_pts[i][0], proj_pts[i][1]), (proj_pts[j][0], proj_pts[j][1])],
                    C_TEAL_BRIGHT if is_front else C_TEAL,
                    core_w=4 if is_front else 2, tight_w=12 if is_front else 7, wide_w=28 if is_front else 14,
                    tight_alpha=185 if is_front else 90, wide_alpha=78 if is_front else 35,
                )

    for idx, (px, py, pz) in enumerate(proj_pts):
        cv.draw_glow_node(px, py, 9.5 if idx >= outer_n else (7.5 if pz > 0 else 5.0), C_TEAL_BRIGHT, C_TEAL_CORE)

    healing_center = (cx + 470, cy + 125)
    for _, r_idx, p, sx, sy, prx, pry, rot in sorted(front_shields, key=lambda x: x[0]):
        is_healing = (r_idx == 0 and p == 1)
        if is_healing:
            healing_center = (sx, sy)
        draw_hex_shield_plate(
            cv, sx, sy, prx, pry, rot,
            (48, 36, 22) if is_healing else (20, 42, 74), 150 if is_healing else 115,
            C_AMBER_BRIGHT if is_healing else (C_TEAL_BRIGHT if r_idx == 1 else C_SOFT_SLATE),
            240 if is_healing else 175, 4 if is_healing else 3, 155 if is_healing else 65,
        )

    fx, fy = healing_center
    crack = [(fx - 76, fy - 58), (fx - 22, fy - 14), (fx + 14, fy + 10), (fx + 74, fy + 52)]
    cv.draw_glow_polyline(crack, C_AMBER, core_color=C_AMBER_CORE, core_w=6, tight_w=18, wide_w=56, tight_alpha=240, wide_alpha=150)

    for a_idx, anc in enumerate([(cx + 150, cy - 55), (cx + 180, cy + 70), (fx + 160, fy - 120), (fx - 170, fy + 145), (fx + 185, fy + 105)]):
        target = crack[a_idx % len(crack)]
        c1 = ((anc[0] * 2 + target[0]) / 3.0, (anc[1] * 2 + target[1]) / 3.0 - 58)
        c2 = ((anc[0] + target[0] * 2) / 3.0, (anc[1] + target[1] * 2) / 3.0 + 42)
        cv.draw_glow_polyline(cubic_bezier(anc, c1, c2, target, steps=52), C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=4, tight_w=13, wide_w=36, tight_alpha=220, wide_alpha=125)
        cv.draw_glow_node(target[0], target[1], 8.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    draw_ellipse_ring_3d(cv, fx, fy, 145, 92, 22, C_AMBER, width=3, alpha=185, glow=True, arc_start=-0.4, arc_end=2.5)
    draw_ellipse_ring_3d(cv, fx, fy, 195, 118, 22, C_AMBER_BRIGHT, width=2, alpha=130, arc_start=2.8, arc_end=5.5)

    return cv.render_final()


def render_wave0_gate_1(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 10, 24), bottom_color=(10, 16, 36), horizon_y=0.45)
    vp_x, vp_y = W * 0.50, H * 0.44

    cv.add_radial_light(0.50, 0.24, 0.38, 0.24, C_TEAL, intensity=0.16)
    cv.add_radial_light(0.25, 0.65, 0.30, 0.24, C_AMBER, intensity=0.23)
    cv.add_radial_light(0.75, 0.65, 0.30, 0.24, C_AMBER, intensity=0.23)
    cv.add_radial_light(0.50, 0.48, 0.16, 0.24, C_TEAL_DEEP, intensity=0.20)

    focal = W * 0.56

    def hall_pt(x: float, y: float, z: float) -> tuple[float, float]:
        return (vp_x + (x * focal) / z, vp_y + (y * focal) / z)

    z_near, z_far = 0.55, 4.6
    fl_nl, fl_nr = hall_pt(-1.05, 0.62, z_near), hall_pt(1.05, 0.62, z_near)
    fl_fl, fl_fr = hall_pt(-1.05, 0.62, z_far), hall_pt(1.05, 0.62, z_far)
    ce_nl, ce_nr = hall_pt(-1.05, -0.78, z_near), hall_pt(1.05, -0.78, z_near)
    ce_fl, ce_fr = hall_pt(-1.05, -0.78, z_far), hall_pt(1.05, -0.78, z_far)

    cv.draw.polygon([fl_nl, fl_nr, fl_fr, fl_fl], fill=rgba((13, 20, 38), 255))
    cv.draw.polygon([ce_nl, ce_nr, ce_fr, ce_fl], fill=rgba((8, 13, 30), 255))
    cv.draw.polygon([fl_nl, ce_nl, ce_fl, fl_fl], fill=rgba((16, 24, 46), 255))
    cv.draw.polygon([fl_nr, ce_nr, ce_fr, fl_fr], fill=rgba((15, 22, 43), 255))
    cv.draw.polygon([fl_fl, fl_fr, ce_fr, ce_fl], fill=rgba((11, 17, 35), 255))

    cv.gdraw_wide.polygon([hall_pt(-0.14, 0.62, z_far), hall_pt(0.14, 0.62, z_far), hall_pt(0.22, 0.62, z_near), hall_pt(-0.22, 0.62, z_near)], fill=rgba(C_TEAL_DEEP, 72))

    for s_idx, sx in enumerate((-0.17, 0.0, 0.17)):
        slot_w = 0.030 if s_idx == 1 else 0.016
        pts = [hall_pt(sx - slot_w, -0.58, z_far), hall_pt(sx + slot_w, -0.58, z_far), hall_pt(sx + slot_w, 0.56, z_far), hall_pt(sx - slot_w, 0.56, z_far)]
        cv.draw.polygon(pts, fill=rgba(C_TEAL_DEEP if s_idx != 1 else (40, 165, 198), 210))
        cv.gdraw_wide.polygon(pts, fill=rgba(C_TEAL, 90 if s_idx == 1 else 50))
        cv.gdraw_tight.polygon(pts, fill=rgba(C_TEAL_BRIGHT, 95 if s_idx == 1 else 55))

    bay_zs = np.linspace(0.72, 4.15, 9)
    for b_idx, bz in enumerate(bay_zs):
        for side in (-1.0, 1.0):
            cv.draw.line([hall_pt(side * 1.03, 0.62, bz), hall_pt(side * 1.03, -0.78, bz)], fill=rgba(C_MID_SLATE, 235), width=max(4, int(24 / bz)))
            cv.draw.line([hall_pt(side * 1.01, 0.58, bz + 0.04), hall_pt(side * 1.01, -0.74, bz + 0.04)], fill=rgba(C_COPPER, 155), width=max(2, int(6 / bz)))

            if b_idx < len(bay_zs) - 1:
                zm = (bz + bay_zs[b_idx + 1]) * 0.5
                s_l, s_r = hall_pt(side * 1.04, -0.68, zm - 0.038), hall_pt(side * 1.04, -0.68, zm + 0.038)
                s_br, s_bl = hall_pt(side * 1.04, -0.14, zm + 0.038), hall_pt(side * 1.04, -0.14, zm - 0.038)
                cv.draw.polygon([s_l, s_r, s_br, s_bl], fill=rgba((24, 128, 162), 195))
                cv.gdraw_tight.polygon([s_l, s_r, s_br, s_bl], fill=rgba(C_TEAL, 85))
                cv.gdraw_wide.polygon([s_l, s_r, s_br, s_bl], fill=rgba(C_TEAL_DEEP, 45))
                for lv in np.linspace(-0.56, -0.22, 4):
                    cv.draw.line([hall_pt(side * 1.04, float(lv), zm - 0.040), hall_pt(side * 1.04, float(lv), zm + 0.040)], fill=rgba(C_OBSIDIAN, 220), width=max(2, int(5 / zm)))
                if b_idx < 5:
                    cv.gdraw_wide.polygon([s_l, s_r, hall_pt(side * 0.42, 0.42, zm + 0.04), hall_pt(side * 0.42, 0.42, zm - 0.04)], fill=rgba(C_TEAL, 16))

        cv.draw.line([hall_pt(-1.05, -0.78, bz), hall_pt(1.05, -0.78, bz)], fill=rgba(C_SLATE_MID2, 165), width=max(3, int(14 / bz)))
        cv.draw.line([hall_pt(-1.05, 0.62, bz), hall_pt(1.05, 0.62, bz)], fill=rgba(C_SOFT_SLATE, 48), width=2)

    for ax in (-0.21, 0.21):
        cv.draw.line([hall_pt(ax, 0.62, z_near), hall_pt(ax, 0.62, z_far)], fill=rgba(C_SOFT_SLATE, 80), width=2)

    for z_front in [3.65, 2.95, 2.38, 1.90, 1.48, 1.12, 0.84]:
        z_back = z_front + 0.23
        for side in (-1.0, 1.0):
            for col_center in (0.43, 0.80):
                cx_u, hw, y_floor, y_desk, y_thick = side * col_center, 0.155, 0.62, 0.34, 0.375
                for lx in (cx_u - hw + 0.015, cx_u + hw - 0.015):
                    cv.draw.line([hall_pt(lx, y_thick, z_front), hall_pt(lx, y_floor, z_front)], fill=rgba(C_OBSIDIAN, 245), width=max(3, int(12 / z_front)))
                    cv.draw.line([hall_pt(lx, y_thick, z_back), hall_pt(lx, y_floor, z_back)], fill=rgba(C_OBSIDIAN, 230), width=max(2, int(9 / z_front)))

                ch_x = cx_u - side * (hw - 0.055)
                chassis = [hall_pt(ch_x - 0.025, y_thick + 0.04, z_front + 0.04), hall_pt(ch_x + 0.025, y_thick + 0.04, z_front + 0.04), hall_pt(ch_x + 0.025, y_floor - 0.01, z_front + 0.04), hall_pt(ch_x - 0.025, y_floor - 0.01, z_front + 0.04)]
                cv.draw.polygon(chassis, fill=rgba((14, 20, 36), 245))
                cv.draw.line([chassis[0], chassis[1]], fill=rgba(C_SLATE_EDGE, 90), width=1)

                d_fl, d_fr = hall_pt(cx_u - hw, y_desk, z_front), hall_pt(cx_u + hw, y_desk, z_front)
                d_bl, d_br = hall_pt(cx_u - hw, y_desk, z_back), hall_pt(cx_u + hw, y_desk, z_back)
                d_fl_b, d_fr_b = hall_pt(cx_u - hw, y_thick, z_front), hall_pt(cx_u + hw, y_thick, z_front)
                cv.draw.polygon([d_fl, d_fr, d_br, d_bl], fill=rgba((30, 40, 64), 255))
                cv.draw.polygon([d_fl, d_fr, d_fr_b, d_fl_b], fill=rgba((20, 28, 48), 255))
                cv.draw.line([d_fl, d_fr], fill=rgba(C_SOFT_SLATE, 135), width=max(1, int(3 / z_front)))

                pool_c = hall_pt(cx_u + side * 0.03, y_desk, (z_front + z_back) * 0.5)
                pr_x, pr_y = max(14, int(130 / z_front)), max(6, int(36 / z_front))
                cv.gdraw_tight.ellipse([pool_c[0] - pr_x, pool_c[1] - pr_y, pool_c[0] + pr_x, pool_c[1] + pr_y], fill=rgba(C_AMBER, 145))
                cv.gdraw_wide.ellipse([pool_c[0] - pr_x * 1.5, pool_c[1] - pr_y * 1.8, pool_c[0] + pr_x * 1.5, pool_c[1] + pr_y * 1.8], fill=rgba(C_AMBER, 75))

                mw, mh_top, mh_bot, zm = 0.072, y_desk - 0.155, y_desk - 0.025, z_front + 0.13
                m_tl, m_tr = hall_pt(cx_u - mw, mh_top, zm), hall_pt(cx_u + mw, mh_top, zm)
                m_br, m_bl = hall_pt(cx_u + mw, mh_bot, zm), hall_pt(cx_u - mw, mh_bot, zm)
                cv.draw.line([hall_pt(cx_u, mh_bot, zm), hall_pt(cx_u, y_desk, zm)], fill=rgba(C_SLATE_EDGE, 200), width=max(2, int(8 / z_front)))
                cv.draw.polygon([m_tl, m_tr, m_br, m_bl], fill=rgba((12, 18, 34), 255))
                cv.draw.line([m_tl, m_tr, m_br, m_bl, m_tl], fill=rgba(C_SOFT_SLATE, 150), width=max(1, int(3 / z_front)))
                cv.draw.polygon([hall_pt(cx_u - mw * 0.88, mh_top + 0.012, zm), hall_pt(cx_u + mw * 0.88, mh_top + 0.012, zm), hall_pt(cx_u + mw * 0.88, mh_bot - 0.012, zm), hall_pt(cx_u - mw * 0.88, mh_bot - 0.012, zm)], fill=rgba((18, 34, 56), 235))

                kw = 0.058
                cv.draw.polygon([hall_pt(cx_u - kw, y_desk - 0.004, z_front + 0.03), hall_pt(cx_u + kw, y_desk - 0.004, z_front + 0.03), hall_pt(cx_u + kw, y_desk - 0.004, z_front + 0.085), hall_pt(cx_u - kw, y_desk - 0.004, z_front + 0.085)], fill=rgba((16, 22, 38), 240))

                lamp_x = cx_u + side * 0.115
                lamp_base, lamp_elbow, lamp_head = hall_pt(lamp_x, y_desk, z_front + 0.11), hall_pt(lamp_x + side * 0.015, y_desk - 0.145, z_front + 0.11), hall_pt(lamp_x - side * 0.045, y_desk - 0.175, z_front + 0.10)
                cv.draw.line([lamp_base, lamp_elbow, lamp_head], fill=rgba(C_COPPER, 240), width=max(2, int(6 / z_front)))
                cv.gdraw_tight.polygon([(lamp_head[0] - max(4, int(12 / z_front)), lamp_head[1] + max(3, int(8 / z_front))), (lamp_head[0] + max(4, int(12 / z_front)), lamp_head[1] + max(3, int(8 / z_front))), (pool_c[0] + pr_x * 0.85, pool_c[1]), (pool_c[0] - pr_x * 0.85, pool_c[1])], fill=rgba(C_AMBER, 42))

                sh_r = max(5, int(24 / z_front))
                cv.draw.polygon([(lamp_head[0] - sh_r, lamp_head[1] + sh_r * 0.35), (lamp_head[0] + sh_r, lamp_head[1] + sh_r * 0.35), (lamp_head[0] + sh_r * 0.45, lamp_head[1] - sh_r * 0.45), (lamp_head[0] - sh_r * 0.45, lamp_head[1] - sh_r * 0.45)], fill=rgba(C_COPPER, 250))
                cv.draw_glow_node(lamp_head[0], lamp_head[1] + sh_r * 0.42, max(3.5, 11.0 / z_front), C_AMBER, C_AMBER_CORE)

    return cv.render_final()


WAVE0_EXACT_RENDERERS = {
    "mth-121": render_wave0_mth121,
    "hero-campus": render_wave0_hero_campus,
    "lab-tartarus": render_wave0_lab_tartarus,
    "track-a-ai-crs": render_wave0_track_a,
    "gate-1": render_wave0_gate_1,
}
