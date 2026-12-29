#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Dedicated Bespoke Renderers for All 8 HeavenForge Labs
& All 4 Qualifying Gates (v1.1)

Wave 0 preserved renderers (`lab-tartarus`, `gate-1`) live in motifs_wave0.py.
This module provides distinct architectural cutaway illustrations for the remaining
7 HeavenForge Labs and 3 Qualifying Gates — ZERO shared server-hall fallbacks and
STRICTLY ZERO text/letters/numbers/glyphs.
"""

from __future__ import annotations

import math

import numpy as np
from PIL import Image

from canvas_core import (
    C_AMBER,
    C_AMBER_BRIGHT,
    C_AMBER_CORE,
    C_AMBER_DEEP,
    C_COPPER,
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
    project_3d_iso,
    rgba,
)


# ---------------------------------------------------------------------------
# LAB 2: Silicon / Photonics & Side-Channel Lab (`lab-silicon*`)
# ---------------------------------------------------------------------------
def render_lab_silicon(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 11, 26), bottom_color=(10, 18, 40), horizon_y=0.46)
    cv.add_radial_light(0.50, 0.44, 0.34, 0.28, C_AMBER, intensity=0.30)
    cv.add_radial_light(0.26, 0.48, 0.32, 0.28, C_TEAL, intensity=0.25)
    cv.add_radial_light(0.76, 0.56, 0.28, 0.24, C_TEAL_DEEP, intensity=0.22)

    cv.draw_architectural_backdrop(0, W * 0.50, H * 0.48, C_TEAL)

    # Vibration-isolated dark granite optical cleanroom table
    bench = cv.draw_iso_box(
        W * 0.50, H * 0.88, dx=1180, dy=980, dz=92,
        top_col=(24, 34, 60), left_col=(16, 24, 44), right_col=(12, 18, 34),
        edge_col=C_SOFT_SLATE, edge_alpha=165, edge_w=3,
    )
    # Optical breadboard grid clipped cleanly to bench top
    cv.draw_iso_grid(W * 0.50, H * 0.56, step=68, count=20, color=C_SOFT_SLATE, alpha=38, clip_polygon=[bench["t0"], bench["t1"], bench["t2"], bench["t3"]])

    # Circular silicon wafer chuck seated at optical table center
    cx, cy = W * 0.50, H * 0.55
    draw_ellipse_ring_3d(cv, cx, cy + 28, 360, 165, 0, C_COPPER, width=14, alpha=235)
    cv.draw.ellipse([cx - 348, cy + 28 - 156, cx + 348, cy + 28 + 156], fill=rgba((14, 24, 46), 245))
    draw_ellipse_ring_3d(cv, cx, cy + 28, 348, 156, 0, C_TEAL_BRIGHT, width=4, alpha=215, glow=True)

    # Decapped silicon die lattice chiplets etched on wafer surface
    for ix in range(-2, 3):
        for iy in range(-1, 2):
            px, py = project_3d_iso(ix * 88, iy * 88, 0, cx, cy + 26)
            is_target = (ix == 0 and iy == 0)
            cv.draw_iso_box(
                px, py, dx=58, dy=58, dz=48 if is_target else 18,
                top_col=(56, 42, 24) if is_target else C_MID_SLATE,
                edge_col=C_AMBER_BRIGHT if is_target else C_TEAL,
                top_glow=C_AMBER if is_target else None,
            )

    # Overhead brushed-brass laser fault-injection (LFI) microscope gantry bridge
    for sgn in (-1, 1):
        cv.draw_iso_box(cx + sgn * 480, cy + 120, dx=86, dy=86, dz=460, top_col=C_SLATE_MID2, edge_col=C_SOFT_SLATE)
    cv.draw.polygon([(cx - 500, cy - 340), (cx + 500, cy - 340), (cx + 500, cy - 285), (cx - 500, cy - 285)], fill=rgba(C_MID_SLATE, 245))
    cv.draw.line([(cx - 500, cy - 340), (cx + 500, cy - 340)], fill=rgba(C_PALE_SLATE, 175), width=3)
    # Brass optical objective turret descending to focus on central die
    cv.draw.polygon([(cx - 64, cy - 285), (cx + 64, cy - 285), (cx + 38, cy - 115), (cx - 38, cy - 115)], fill=rgba(C_COPPER, 245))
    cv.draw_glow_polyline([(cx, cy - 115), (cx, cy + 6)], C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=6, tight_w=18, wide_w=54)
    cv.draw_glow_node(cx, cy + 6, 15.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Optical mirrors & cyber-teal photonic steering beam routed along left optical mounts
    m1, m2 = (W * 0.21, H * 0.44), (W * 0.34, H * 0.37)
    for mx, my in (m1, m2):
        cv.draw_iso_box(mx, my + 120, dx=78, dy=78, dz=110, edge_col=C_TEAL_BRIGHT, top_glow=C_TEAL)
    cv.draw_glow_polyline([(W * 0.08, H * 0.47), m1, m2, (cx, cy - 155)], C_TEAL_BRIGHT, core_w=4, tight_w=12, wide_w=32)

    # Pure geometric side-channel DPA power-trace waveform arc projected subtly on right optical screen (NO text/axes!)
    w_pts = []
    for s in range(110):
        t = s / 109.0
        wx = W * 0.67 + t * W * 0.25
        spike = math.exp(-((t - 0.52) / 0.05) ** 2) * 115 + math.sin(t * 48.0) * 28 * math.exp(-((t - 0.52) / 0.28) ** 2)
        wy = H * 0.32 - spike
        w_pts.append((wx, wy))
    cv.draw_glow_polyline(w_pts, C_AMBER_BRIGHT, core_w=4, tight_w=12, wide_w=32)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 3: OT/ICS & Autonomous Mobility Micro-Twin (`lab-ot*`)
# ---------------------------------------------------------------------------
def render_lab_ot_ics(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(7, 12, 27), bottom_color=(11, 19, 43), horizon_y=0.48)
    cv.add_radial_light(0.32, 0.48, 0.34, 0.30, C_AMBER, intensity=0.28)
    cv.add_radial_light(0.72, 0.45, 0.34, 0.30, C_TEAL, intensity=0.26)
    cv.draw_architectural_backdrop(0, W * 0.48, H * 0.50, C_AMBER)

    # Left Bay: Mini-Substation Industrial Transformer & PLC Monoliths with Copper Busbars
    for i in range(3):
        bx, by = W * 0.22 + i * 165, H * 0.72 - i * 85
        cv.draw_iso_box(bx, by, dx=135, dy=165, dz=295, top_col=C_SLATE_MID2, edge_col=C_COPPER, top_glow=C_AMBER if i == 1 else None)
        # Ceramic high-voltage insulator coils rising from transformer top
        for ins in (-30, 30):
            ix, iy = bx + ins, by - 320
            cv.draw.line([(ix, iy + 30), (ix, iy - 95)], fill=rgba(C_COPPER, 235), width=12)
            for ring_y in range(3):
                cv.draw.ellipse([ix - 22, iy - 15 - ring_y * 28, ix + 22, iy - 2 - ring_y * 28], fill=rgba(C_AMBER, 215))

    # Overhead twin armored copper power busbars spanning the micro-twin substation
    cv.draw_glow_polyline([(W * 0.16, H * 0.30), (W * 0.54, H * 0.19)], C_AMBER_BRIGHT, core_w=5, tight_w=14, wide_w=36)
    cv.draw_glow_polyline([(W * 0.18, H * 0.34), (W * 0.56, H * 0.23)], C_COPPER, core_w=4, tight_w=10, wide_w=24)

    # Right Bay: Shielded Geodesic Autonomous Mobility / Drone Test Dome Cage
    dcx, dcy, dr = W * 0.72, H * 0.68, 365
    draw_ellipse_ring_3d(cv, dcx, dcy, dr, dr * 0.42, 0, C_TEAL, width=6, alpha=210, glow=True)
    for ang_d in range(180, 361, 20):
        rad = math.radians(ang_d)
        cv.draw.line([(dcx, dcy - dr * 0.85), (dcx + dr * math.cos(rad), dcy + dr * 0.42 * math.sin(rad))], fill=rgba(C_SOFT_SLATE, 115), width=2)
    for f_h in (0.35, 0.68, 1.0):
        pts = [(dcx + dr * f_h * math.cos(math.radians(a)), dcy + dr * f_h * math.sin(math.radians(a))) for a in range(180, 361, 5)]
        cv.draw.line(pts, fill=rgba(C_TEAL, 145), width=3)
    # Floating autonomous quad-rotor geometric frame illuminated inside safety cage
    qcx, qcy = dcx, dcy - 140
    for sgn_x in (-1, 1):
        for sgn_y in (-1, 1):
            rx_q, ry_q = qcx + sgn_x * 92, qcy + sgn_y * 38
            cv.draw.line([(qcx, qcy), (rx_q, ry_q)], fill=rgba(C_PALE_SLATE, 210), width=5)
            draw_ellipse_ring_3d(cv, rx_q, ry_q, 42, 18, 0, C_TEAL_BRIGHT, width=3, alpha=210, glow=True)
    cv.draw_glow_node(qcx, qcy, 11.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Industrial PLC telemetry conduit bridge linking substation to robotics dome
    cv.draw_glow_polyline(cubic_bezier((W * 0.42, H * 0.62), (W * 0.50, H * 0.78), (W * 0.58, H * 0.76), (dcx - 240, dcy + 10)), C_TEAL_BRIGHT, core_w=4, tight_w=12, wide_w=30)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 4: RF / 5G-6G Anechoic Chamber & Orbital Ground Station (`lab-rf*`)
# ---------------------------------------------------------------------------
def render_lab_rf_orbital(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 10, 25), bottom_color=(10, 17, 38), horizon_y=0.48)
    cv.add_radial_light(0.45, 0.50, 0.36, 0.30, C_TEAL, intensity=0.30)
    cv.add_radial_light(0.76, 0.28, 0.28, 0.24, C_AMBER, intensity=0.28)

    # Anechoic chamber acoustic/RF pyramidal absorber wedge walls (left & right!)
    for row_w in range(9):
        wy = H * 0.08 + row_w * (H * 0.095)
        # Left wall sawtooth pyramid wedges pointing inward
        cv.draw.polygon([(0, wy), (185, wy + 44), (0, wy + 88)], fill=rgba((20, 30, 56), 245))
        cv.draw.line([(0, wy), (185, wy + 44), (0, wy + 88)], fill=rgba(C_SOFT_SLATE, 95), width=2)
        # Right wall sawtooth wedges
        cv.draw.polygon([(W, wy), (W - 185, wy + 44), (W, wy + 88)], fill=rgba((18, 27, 50), 245))
        cv.draw.line([(W, wy), (W - 185, wy + 44), (W, wy + 88)], fill=rgba(C_SOFT_SLATE, 95), width=2)

    # Pedestal & sleek parabolic RF/Orbital dish angled up-right toward orbital satellite arc
    px, py = W * 0.38, H * 0.78
    cv.draw_iso_box(px, py + 95, dx=260, dy=260, dz=125, top_col=C_MID_SLATE, edge_col=C_SOFT_SLATE, top_glow=C_TEAL)
    dish_pts = cubic_bezier((px - 185, py - 240), (px - 105, py - 25), (px + 115, py + 15), (px + 245, py - 115), steps=60)
    cv.draw.polygon(dish_pts + [(px - 20, py - 145)], fill=rgba(C_SLATE_MID2, 235))
    cv.draw_glow_polyline(dish_pts, C_TEAL_BRIGHT, core_w=5, tight_w=14, wide_w=36)
    feed = (px + 135, py - 285)
    cv.draw.line([(px - 185, py - 240), feed, (px + 245, py - 115)], fill=rgba(C_COPPER, 230), width=5)
    cv.draw_glow_node(feed[0], feed[1], 12.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Concentric translucent RF propagation wavefront arcs radiating toward upper-right orbital node
    for w_i in range(7):
        rad = 140 + w_i * 155
        draw_ellipse_ring_3d(cv, feed[0], feed[1], rad, rad * 0.56, -34, C_TEAL_BRIGHT if w_i % 2 == 0 else C_TEAL, width=4 if w_i < 3 else 2, alpha=190 - w_i * 18, glow=(w_i < 4), arc_start=-0.55, arc_end=0.55)

    # CubeSat geometric satellite node gliding on upper-right amber orbital trajectory
    orb_arc = cubic_bezier((W * 0.42, H * 0.06), (W * 0.64, H * 0.12), (W * 0.80, H * 0.24), (W * 0.92, H * 0.42), steps=64)
    cv.draw_glow_polyline(orb_arc, C_AMBER, core_w=3, tight_w=10, wide_w=26)
    sat_x, sat_y = W * 0.77, H * 0.24
    cv.draw_iso_box(sat_x, sat_y + 40, dx=74, dy=74, dz=74, top_col=C_SLATE_MID2, edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER)
    # Solar array wings
    cv.draw_glow_polygon([(sat_x - 210, sat_y - 38), (sat_x - 52, sat_y - 6), (sat_x - 62, sat_y + 42), (sat_x - 220, sat_y + 12)], C_TEAL_DEEP, 185, C_TEAL_BRIGHT, 215, 2, 70)
    cv.draw_glow_polygon([(sat_x + 52, sat_y + 14), (sat_x + 210, sat_y + 46), (sat_x + 200, sat_y + 92), (sat_x + 42, sat_y + 62)], C_TEAL_DEEP, 185, C_TEAL_BRIGHT, 215, 2, 70)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 5: Prometheus Sovereign Confidential AI & GPU Cluster (`lab-prometheus*`)
# ---------------------------------------------------------------------------
def render_lab_prometheus(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 10, 26), bottom_color=(10, 18, 42), horizon_y=0.46)
    cv.add_radial_light(0.50, 0.48, 0.36, 0.30, C_AMBER, intensity=0.30)
    cv.add_radial_light(0.50, 0.46, 0.50, 0.34, C_TEAL, intensity=0.22)
    cv.draw_architectural_backdrop(1, W * 0.50, H * 0.48, C_AMBER)

    cx, cy = W * 0.50, H * 0.52
    # Hexagonal ring of 6 liquid-cooled Sovereign GPU monolith pods surrounding central golden TEE Enclave Core
    pod_tops = []
    for k in range(6):
        ang = k * (math.pi / 3.0) + math.pi / 6.0
        px, py = cx + 520 * math.cos(ang), cy + 165 + 225 * math.sin(ang)
        box = cv.draw_iso_box(px, py, dx=135, dy=135, dz=350, top_col=(32, 44, 74), edge_col=C_TEAL_BRIGHT, top_glow=C_TEAL)
        # Vertical liquid-cooling optical light channels
        cv.draw_glow_polyline([(box["t0"][0], box["t0"][1] + 24), (box["b0"][0], box["b0"][1] - 24)], C_TEAL_BRIGHT, core_w=3, tight_w=10, wide_w=24)
        pod_tops.append(((box["t0"][0] + box["t2"][0]) * 0.5, (box["t0"][1] + box["t2"][1]) * 0.5))

    # Central Confidential-Computing Enclave Monolith enclosed in glowing golden TEE shields
    cv.draw_iso_box(cx, cy + 205, dx=235, dy=235, dz=430, top_col=(44, 52, 78), edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER, edge_w=4)
    for rx, ry, tilt in [(390, 175, 0), (350, 260, -18), (350, 260, 18)]:
        draw_ellipse_ring_3d(cv, cx, cy - 35, rx, ry, tilt, C_AMBER_BRIGHT, width=4, alpha=210, glow=True)
    for pt in pod_tops:
        cv.draw_glow_polyline([pt, (cx, cy - 110)], C_TEAL_BRIGHT, core_w=3, tight_w=10, wide_w=24)
    cv.draw_glow_node(cx, cy - 110, 18.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 6: Aegis Commons 24/7 Live Enterprise SOC (`lab-aegis*`)
# ---------------------------------------------------------------------------
def render_lab_aegis(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 11, 27), bottom_color=(10, 18, 40), horizon_y=0.44)
    cv.add_radial_light(0.50, 0.30, 0.46, 0.24, C_TEAL, intensity=0.28)
    cv.add_radial_light(0.50, 0.72, 0.44, 0.22, C_AMBER, intensity=0.26)

    cx = W * 0.50
    # Soaring curved panoramic glass operations telemetry wall (pure geometric arcs & node pulses — ZERO text!)
    wall_top = [(W * 0.08 + i * (W * 0.84 / 40.0), H * 0.14 + math.sin(i / 40.0 * math.pi) * 68) for i in range(41)]
    wall_bot = [(x, y + 365) for x, y in wall_top]
    cv.draw.polygon(wall_top + wall_bot[::-1], fill=rgba((14, 24, 46), 245))
    cv.draw_glow_polyline(wall_top, C_TEAL_BRIGHT, core_w=4, tight_w=12, wide_w=30)
    cv.draw_glow_polyline(wall_bot, C_TEAL, core_w=3, tight_w=10, wide_w=24)

    # Pure abstract telemetry sine-pulses & radial radar arcs on the panoramic glass wall (ZERO words/digits!)
    for wave_k, (amp, freq, col) in enumerate([(52, 2.5, C_TEAL_BRIGHT), (36, 4.0, C_AMBER_BRIGHT), (28, 3.2, C_TEAL)]):
        pts = [(W * 0.12 + (s / 119.0) * W * 0.76, H * 0.33 + wave_k * 28 + math.sin((s / 119.0) * math.pi * 2 * freq) * amp) for s in range(120)]
        cv.draw_glow_polyline(pts, col, core_w=3, tight_w=9, wide_w=22)

    # Three terraced semicircular dark-slate SOC analyst console rings with warm amber task lamps
    for tier in range(3):
        rx, ry = 540 + tier * 245, 165 + tier * 78
        cy_t = H * 0.65 + tier * 42
        draw_ellipse_ring_3d(cv, cx, cy_t, rx, ry, 0, C_MID_SLATE, width=42, alpha=250, arc_start=0.06, arc_end=math.pi - 0.06)
        draw_ellipse_ring_3d(cv, cx, cy_t, rx, ry, 0, C_SOFT_SLATE, width=3, alpha=165, arc_start=0.06, arc_end=math.pi - 0.06)
        for k in range(5 + tier * 2):
            ang = 0.22 + k * ((math.pi - 0.44) / float(4 + tier * 2))
            ax, ay = cx + rx * math.cos(ang), cy_t + ry * math.sin(ang)
            cv.draw_glow_node(ax, ay - 14, 7.5, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 7: Formal Verification & Reproducible Build Foundry (`lab-foundry*`)
# ---------------------------------------------------------------------------
def render_lab_foundry(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 11, 26), bottom_color=(10, 18, 40), horizon_y=0.48)
    cv.add_radial_light(0.34, 0.50, 0.32, 0.28, C_AMBER, intensity=0.28)
    cv.add_radial_light(0.68, 0.46, 0.34, 0.30, C_TEAL, intensity=0.26)
    cv.draw_architectural_backdrop(0, W * 0.50, H * 0.48, C_TEAL)

    # Left: Air-Gapped Hardware Security Module (HSM) Vault Cage behind armored glass
    hx, hy = W * 0.31, H * 0.74
    cv.draw_iso_box(hx, hy, dx=340, dy=340, dz=340, top_col=(28, 40, 68), edge_col=C_AMBER_BRIGHT, fill_alpha=175, top_glow=C_AMBER, edge_w=4)
    cv.draw_iso_box(hx, hy - 48, dx=175, dy=175, dz=220, top_col=C_OBSIDIAN, edge_col=C_COPPER, top_glow=C_AMBER)
    cv.draw_glow_node(hx, hy - 180, 14.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Right: Ascending Crystalline Formal Proof-Checking Spire (Rocq/Lean/Verus Foundry)
    px, py = W * 0.69, H * 0.76
    for lv in range(4):
        sz = 260 - lv * 52
        cv.draw_iso_box(px, py - lv * 105, dx=sz, dy=sz, dz=85, top_col=(26 + lv * 7, 42 + lv * 9, 72 + lv * 9), edge_col=C_TEAL_BRIGHT, top_glow=C_TEAL)
    cv.draw_glow_node(px, py - 465, 16.0, C_TEAL_BRIGHT, C_TEAL_CORE)

    # Golden SLSA Provenance Reproducible-Build Chain linking HSM Signing Vault to Proof Foundry
    for k in range(5):
        t = (k + 0.5) / 5.0
        lx = hx + (px - hx) * t
        ly = H * 0.50 - math.sin(t * math.pi) * 140
        draw_ellipse_ring_3d(cv, lx, ly, 72, 38, 22 if k % 2 == 0 else -22, C_AMBER_BRIGHT if k % 2 == 0 else C_TEAL_BRIGHT, width=6, alpha=220, glow=True)
    return cv.render_final()


# ---------------------------------------------------------------------------
# LAB 8: Hague-Style Moot Court & Crisis War Room (`lab-moot*`)
# ---------------------------------------------------------------------------
def render_lab_moot_court(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(8, 13, 30), bottom_color=(12, 20, 44), horizon_y=0.45)
    cv.add_radial_light(0.50, 0.36, 0.44, 0.28, C_AMBER, intensity=0.32)
    cv.add_radial_light(0.50, 0.16, 0.40, 0.18, C_TEAL, intensity=0.18)

    cx = W * 0.50
    # Tall fluted modernist judicial chamber columns + warm acoustic timber-amber canopy
    for i in range(-5, 6):
        col_x = cx + i * 240
        cv.draw.rectangle([col_x - 30, H * 0.06, col_x + 30, H * 0.64], fill=rgba((20, 30, 56), 245))
        cv.draw.line([(col_x - 30, H * 0.06), (col_x - 30, H * 0.64)], fill=rgba(C_SOFT_SLATE, 125), width=3)
        cv.draw.line([(col_x + 30, H * 0.06), (col_x + 30, H * 0.64)], fill=rgba(C_AMBER, 95), width=2)

    # Suspended warm amber acoustic judicial canopy beam overhead
    cv.draw_glow_polygon([(W * 0.16, H * 0.16), (W * 0.84, H * 0.16), (W * 0.78, H * 0.23), (W * 0.22, H * 0.23)], (42, 34, 24), 220, C_AMBER_BRIGHT, 225, 3, 120)

    # Raised judicial tribunal bench (center) + opposing counsel lecterns (left/right)
    cv.draw_iso_box(cx, H * 0.66, dx=440, dy=210, dz=135, top_col=(42, 48, 72), edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER, edge_w=3)
    for sgn in (-1, 1):
        cv.draw_iso_box(cx + sgn * 520, H * 0.82, dx=165, dy=145, dz=125, top_col=C_MID_SLATE, edge_col=C_TEAL, top_glow=C_TEAL)
        cv.draw_glow_node(cx + sgn * 520, H * 0.65, 9.0, C_AMBER_BRIGHT, C_AMBER_CORE)

    # Stepped public gallery amphitheater arc in foreground
    for tier in range(3):
        draw_ellipse_ring_3d(cv, cx, H * 0.72, 720 + tier * 200, 220 + tier * 75, 0, C_MID_SLATE, width=30, alpha=240, arc_start=0.08, arc_end=math.pi - 0.08)
        draw_ellipse_ring_3d(cv, cx, H * 0.72, 720 + tier * 200, 220 + tier * 75, 0, C_SOFT_SLATE, width=2, alpha=130, arc_start=0.08, arc_end=math.pi - 0.08)
    return cv.render_final()


# ---------------------------------------------------------------------------
# GATE II: Integrated 4-Quadrant Build-Prove-Break-Litigate Crucible (`gate-2`)
# ---------------------------------------------------------------------------
def render_gate_2(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(6, 11, 26), bottom_color=(10, 18, 40), horizon_y=0.46)
    cv.add_radial_light(0.50, 0.46, 0.36, 0.30, C_TEAL, intensity=0.26)
    cv.add_radial_light(0.50, 0.56, 0.30, 0.24, C_AMBER, intensity=0.28)
    cv.draw_architectural_backdrop(1, W * 0.50, H * 0.50, C_TEAL)

    cx, cy = W * 0.50, H * 0.56
    # Four symmetrical glass-walled Build / Prove / Break / Litigate assessment quadrant bays
    for idx, (ox, oy, col_g) in enumerate([(-430, -145, C_TEAL), (430, -145, C_AMBER), (-430, 195, C_AMBER), (430, 195, C_TEAL)]):
        cv.draw_iso_box(cx + ox, cy + oy, dx=270, dy=230, dz=195, top_col=(24, 36, 64), edge_col=col_g, fill_alpha=215, top_glow=col_g, edge_w=3)
        cv.draw_glow_polyline([(cx + ox, cy + oy - 195), (cx, cy - 125)], col_g, core_w=3, tight_w=10, wide_w=26)

    # Central elevated 2-examiner viva glass dais crowned by twin glowing Honors threshold arches
    cv.draw_iso_box(cx, cy + 75, dx=280, dy=280, dz=160, top_col=(36, 48, 78), edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER, edge_w=4)
    draw_ellipse_ring_3d(cv, cx, cy - 125, 290, 290, 0, C_AMBER_BRIGHT, width=5, alpha=215, glow=True, arc_start=math.pi, arc_end=2 * math.pi)
    draw_ellipse_ring_3d(cv, cx, cy - 125, 360, 360, 0, C_TEAL_BRIGHT, width=4, alpha=190, glow=True, arc_start=math.pi, arc_end=2 * math.pi)
    cv.draw_glow_node(cx, cy - 125, 16.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final()


# ---------------------------------------------------------------------------
# GATE III: 48-Hour Full-Stack Tartarus Crisis War-Room Rotunda (`gate-3`)
# ---------------------------------------------------------------------------
def render_gate_3(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(5, 9, 22), bottom_color=(10, 16, 36), horizon_y=0.45)
    cv.add_radial_light(0.50, 0.42, 0.40, 0.32, C_AMBER, intensity=0.34)
    cv.add_radial_light(0.50, 0.24, 0.46, 0.24, C_TEAL, intensity=0.25)

    cx, cy = W * 0.50, H * 0.62
    # Dramatic concentric crisis war-room rotunda console decks (radial circular geometry — totally distinct from Gate I!)
    for tier, (rx, ry, col_e) in enumerate([(1160, 440, C_SOFT_SLATE), (860, 325, C_TEAL), (560, 212, C_AMBER_BRIGHT)]):
        draw_ellipse_ring_3d(cv, cx, cy, rx, ry, 0, C_MID_SLATE, width=44, alpha=248)
        draw_ellipse_ring_3d(cv, cx, cy, rx, ry, 0, col_e, width=4, alpha=215, glow=(tier > 0))
        # Tactile amber desk-lamp light nodes around each concentric command ring
        n_ops = 14 - tier * 3
        for k in range(n_ops):
            ang = k * (2 * math.pi / n_ops) + 0.1
            ox, oy = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
            cv.draw_glow_node(ox, oy - 12, 6.5, C_AMBER_BRIGHT if tier == 2 else C_TEAL_BRIGHT)

    # Soaring suspended 48-hour dual-ring tactical crisis horizon dome overhead
    dome_y = H * 0.25
    draw_ellipse_ring_3d(cv, cx, dome_y, 760, 210, 0, C_TEAL_BRIGHT, width=6, alpha=220, glow=True)
    draw_ellipse_ring_3d(cv, cx, dome_y + 42, 610, 165, 0, C_AMBER_BRIGHT, width=6, alpha=230, glow=True)
    # 6 diagonal radial crisis spotlight trusses anchoring overhead rings to vault ceiling
    for k in range(6):
        ang = k * (math.pi / 3.0) + math.pi / 6.0
        p_ring = (cx + 760 * math.cos(ang), dome_y + 210 * math.sin(ang))
        p_ceil = (cx + 1280 * math.cos(ang), 0)
        cv.draw.line([p_ring, p_ceil], fill=rgba(C_SLATE_MID2, 210), width=10)
        cv.draw.line([p_ring, p_ceil], fill=rgba(C_SOFT_SLATE, 125), width=2)

    # Central elevated volumetric holographic crisis terrain monolith (pure hexagonal prism, ZERO text!)
    draw_hex_shield_plate(cv, cx, cy - 115, 220, 120, 0.0, (32, 48, 78), 165, C_TEAL_BRIGHT, 235, 4, 120)
    cv.draw_glow_polyline([(cx, dome_y + 42), (cx, cy - 115)], C_AMBER_BRIGHT, core_color=C_AMBER_CORE, core_w=5, tight_w=16, wide_w=46)
    cv.draw_glow_node(cx, cy - 115, 16.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final()


# ---------------------------------------------------------------------------
# GATE IV: Project Phoenix Public Adversarial Defense Amphitheater (`gate-4`)
# ---------------------------------------------------------------------------
def render_gate_4(asset_id: str, rng: np.random.Generator) -> Image.Image:
    cv = EditorialCanvas(rng, top_color=(7, 13, 30), bottom_color=(11, 19, 43), horizon_y=0.44)
    cv.add_radial_light(0.50, 0.34, 0.44, 0.30, C_AMBER, intensity=0.34)
    cv.add_radial_light(0.50, 0.22, 0.52, 0.26, C_TEAL, intensity=0.22)

    cx = W * 0.50
    # Soaring arched twilight cathedral-glass tribunal façade behind the public defense stage
    for k in range(-5, 6):
        rx = cx + k * 230
        cv.draw.line([(rx, H * 0.05), (rx, H * 0.62)], fill=rgba(C_SOFT_SLATE, 115), width=4)
    draw_ellipse_ring_3d(cv, cx, H * 0.60, 1180, 560, 0, C_TEAL_BRIGHT, width=6, alpha=210, glow=True, arc_start=math.pi, arc_end=2 * math.pi)
    draw_ellipse_ring_3d(cv, cx, H * 0.60, 960, 455, 0, C_AMBER_BRIGHT, width=4, alpha=190, glow=True, arc_start=math.pi, arc_end=2 * math.pi)

    # Grand semicircular tiered stone auditorium facing the central Phoenix defense monolith
    for tier in range(5):
        draw_ellipse_ring_3d(cv, cx, H * 0.66, 520 + tier * 205, 185 + tier * 75, 0, C_MID_SLATE, width=32, alpha=245, arc_start=0.05, arc_end=math.pi - 0.05)
        draw_ellipse_ring_3d(cv, cx, H * 0.66, 520 + tier * 205, 185 + tier * 75, 0, C_AMBER if tier == 0 else C_SOFT_SLATE, width=3, alpha=175, glow=(tier == 0), arc_start=0.05, arc_end=math.pi - 0.05)

    # Central Phoenix public defense monolith & ascending geometric light plume
    cv.draw_iso_box(cx, H * 0.69, dx=260, dy=260, dz=120, top_col=C_SLATE_MID2, edge_col=C_AMBER_BRIGHT, top_glow=C_AMBER)
    spire = [(cx, H * 0.16), (cx + 110, H * 0.46), (cx, H * 0.58), (cx - 110, H * 0.46)]
    cv.draw_glow_polygon(spire, C_OBSIDIAN, 230, C_AMBER_BRIGHT, 245, 4, 155)
    cv.draw_glow_node(cx, H * 0.44, 18.0, C_AMBER_BRIGHT, C_AMBER_CORE)
    return cv.render_final()
