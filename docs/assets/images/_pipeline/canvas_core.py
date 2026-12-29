#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Shared Rendering Core & Style-Guide Palette (v1.1)

Provides 2x supersampled (3200x1800 -> LANCZOS -> 1600x900) volumetric rendering,
isometric/perspective geometry primitives, deterministic SHA-256 seeding, WebP encoding,
and atomic JSON writing.

HARD INVARIANT: ZERO text, letters, numbers, fonts, or glyphs anywhere in any image.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import tempfile
from pathlib import Path
from typing import Any

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

# ---------------------------------------------------------------------------
# Canonical CHU Style-Guide Palette
# ---------------------------------------------------------------------------
OUT_W, OUT_H = 1600, 900
SS = 2
W, H = OUT_W * SS, OUT_H * SS

C_OBSIDIAN = (11, 19, 43)       # #0B132B
C_DEEP_NAVY = (7, 12, 29)       # #070C1D
C_SLATE_DARK = (20, 30, 56)     # #141E38
C_MID_SLATE = (28, 37, 65)      # #1C2541
C_SLATE_MID2 = (42, 55, 88)     # #2A3758
C_SLATE_EDGE = (100, 118, 148)  # #647694
C_SOFT_SLATE = (148, 163, 184)  # #94A3B8
C_PALE_SLATE = (203, 213, 225)  # #CBD5E1

C_TEAL_DEEP = (0, 108, 148)     # #006C94
C_TEAL = (0, 180, 216)          # #00B4D8
C_TEAL_BRIGHT = (104, 222, 244) # #68DEF4
C_TEAL_CORE = (210, 248, 255)   # #D2F8FF

C_AMBER_DEEP = (168, 92, 8)     # #A85C08
C_AMBER = (245, 158, 11)        # #F59E0B
C_AMBER_BRIGHT = (253, 206, 86) # #FDCE56
C_AMBER_CORE = (255, 243, 204)  # #FFF3CC
C_COPPER = (182, 110, 56)       # #B66E38


def make_rng(asset_id: str) -> np.random.Generator:
    digest = hashlib.sha256(f"CHU-v1.1::{asset_id}".encode("utf-8")).digest()
    seed = int.from_bytes(digest[:8], "big")
    return np.random.default_rng(seed)


def rgba(rgb: tuple[int, int, int], a: int = 255) -> tuple[int, int, int, int]:
    return (rgb[0], rgb[1], rgb[2], max(0, min(255, int(a))))


def lerp_color(
    c1: tuple[int, int, int], c2: tuple[int, int, int], t: float
) -> tuple[int, int, int]:
    t = max(0.0, min(1.0, t))
    return (
        int(c1[0] + (c2[0] - c1[0]) * t),
        int(c1[1] + (c2[1] - c1[1]) * t),
        int(c1[2] + (c2[2] - c1[2]) * t),
    )


def cubic_bezier(
    p0: tuple[float, float],
    p1: tuple[float, float],
    p2: tuple[float, float],
    p3: tuple[float, float],
    steps: int = 64,
) -> list[tuple[float, float]]:
    pts = []
    for i in range(steps + 1):
        t = i / steps
        u = 1.0 - t
        x = u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0]
        y = u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1]
        pts.append((x, y))
    return pts


def project_3d_iso(
    x: float, y: float, z: float, ox: float, oy: float, scale: float = 1.0
) -> tuple[float, float]:
    cos30 = 0.8660254
    sin30 = 0.5
    px = ox + (x - y) * cos30 * scale
    py = oy + (x + y) * sin30 * scale - z * scale
    return (px, py)


class EditorialCanvas:
    """High-craft supersampled canvas with separate geometry and volumetric glow layers."""

    def __init__(
        self,
        rng: np.random.Generator,
        top_color: tuple[int, int, int] = C_DEEP_NAVY,
        bottom_color: tuple[int, int, int] = C_OBSIDIAN,
        horizon_y: float = 0.52,
        horizon_tint: tuple[int, int, int] = (20, 34, 66),
    ) -> None:
        self.rng = rng
        yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        xx = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]

        base = np.zeros((H, W, 3), dtype=np.float32)
        for ch in range(3):
            base[:, :, ch] = top_color[ch] * (1.0 - yy) + bottom_color[ch] * yy

        h_band = np.exp(-((yy - horizon_y) ** 2) / (2.0 * 0.18 ** 2))
        for ch in range(3):
            base[:, :, ch] += h_band * (horizon_tint[ch] - base[:, :, ch]) * 0.55

        r2 = ((xx - 0.5) * 1.15) ** 2 + ((yy - 0.48) * 1.15) ** 2
        vignette = np.clip(1.0 - 0.42 * r2, 0.52, 1.0)
        base *= vignette[:, :, None]

        self.bg_arr = base
        self.geom = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.draw = ImageDraw.Draw(self.geom, "RGBA")
        self.glow_tight = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.gdraw_tight = ImageDraw.Draw(self.glow_tight, "RGBA")
        self.glow_wide = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.gdraw_wide = ImageDraw.Draw(self.glow_wide, "RGBA")
        self.top_fx = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        self.fdraw = ImageDraw.Draw(self.top_fx, "RGBA")

    def add_radial_light(
        self,
        cx_norm: float,
        cy_norm: float,
        rx_norm: float,
        ry_norm: float,
        color: tuple[int, int, int],
        intensity: float = 0.35,
    ) -> None:
        yy = np.linspace(0.0, 1.0, H, dtype=np.float32)[:, None]
        xx = np.linspace(0.0, 1.0, W, dtype=np.float32)[None, :]
        d2 = ((xx - cx_norm) / rx_norm) ** 2 + ((yy - cy_norm) / ry_norm) ** 2
        falloff = np.exp(-0.5 * d2) * intensity
        for ch in range(3):
            self.bg_arr[:, :, ch] += falloff * color[ch]

    def draw_iso_grid(
        self,
        origin_x: float,
        origin_y: float,
        step: float = 96.0,
        count: int = 26,
        color: tuple[int, int, int] = C_SOFT_SLATE,
        alpha: int = 24,
        clip_polygon: list[tuple[float, float]] | None = None,
    ) -> None:
        cos30 = 0.8660254
        sin30 = 0.5
        span = step * count
        col = rgba(color, alpha)

        if clip_polygon is not None:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ldraw = ImageDraw.Draw(layer, "RGBA")
        else:
            layer = None
            ldraw = self.draw

        for i in range(-count, count + 1):
            sx = origin_x + i * step * (-cos30)
            sy = origin_y + i * step * sin30
            p0 = (sx - span * cos30, sy - span * sin30)
            p1 = (sx + span * cos30, sy + span * sin30)
            ldraw.line([p0, p1], fill=col, width=2)

            sx2 = origin_x + i * step * cos30
            sy2 = origin_y + i * step * sin30
            q0 = (sx2 + span * cos30, sy2 - span * sin30)
            q1 = (sx2 - span * cos30, sy2 + span * sin30)
            ldraw.line([q0, q1], fill=col, width=2)

        if layer is not None and clip_polygon is not None:
            mask = Image.new("L", (W, H), 0)
            ImageDraw.Draw(mask).polygon(clip_polygon, fill=255)
            layer_alpha = layer.split()[3]
            clipped_alpha = ImageChops.multiply(layer_alpha, mask)
            layer.putalpha(clipped_alpha)
            self.geom = Image.alpha_composite(self.geom, layer)
            self.draw = ImageDraw.Draw(self.geom, "RGBA")

    def draw_corner_brackets(self, margin_x: int = 115, margin_y: int = 105, arm: int = 52, alpha: int = 75) -> None:
        for bx, by, sx, sy in [
            (margin_x, margin_y, 1, 1),
            (W - margin_x, margin_y, -1, 1),
            (margin_x, H - margin_y, 1, -1),
            (W - margin_x, H - margin_y, -1, -1),
        ]:
            self.draw.line([(bx, by + sy * arm), (bx, by), (bx + sx * arm, by)], fill=rgba(C_SOFT_SLATE, alpha), width=3)

    def draw_architectural_backdrop(self, style: int, focal_x: float, focal_y: float, primary_col: tuple[int, int, int]) -> None:
        """Draw rich, seed-varied architectural room/studio framing behind hero subjects."""
        if style == 0:
            # Isometric corner vault walls with ribbed pilasters and strictly clipped raised floor
            cx = focal_x
            cy = H * 0.46
            lw = [(0, H * 0.05), (cx, 0), (cx, cy), (0, cy + 280)]
            rw = [(cx, 0), (W, H * 0.05), (W, cy + 280), (cx, cy)]
            fl = [(0, cy + 280), (cx, cy), (W, cy + 280), (W, H), (0, H)]
            self.draw.polygon(lw, fill=rgba((13, 21, 42), 235))
            self.draw.polygon(rw, fill=rgba((10, 16, 34), 235))
            self.draw.polygon(fl, fill=rgba((16, 24, 46), 240))
            for i in range(1, 9):
                t = i / 9.0
                lx = cx * (1 - t)
                self.draw.line([(lx, t * H * 0.05), (lx, cy + t * 280)], fill=rgba(C_SLATE_MID2, 95), width=7)
                rx = cx + (W - cx) * t
                self.draw.line([(rx, t * H * 0.05), (rx, cy + t * 280)], fill=rgba(C_MID_SLATE, 95), width=7)
            self.draw_iso_grid(cx, cy + 120, step=88, count=26, color=C_SOFT_SLATE, alpha=34, clip_polygon=fl)
            self.draw.line([(0, cy + 280), (cx, cy), (W, cy + 280)], fill=rgba(C_SLATE_EDGE, 125), width=3)
            self.draw_glow_polyline([(W * 0.06, H * 0.08), (cx, H * 0.03), (W * 0.94, H * 0.08)], primary_col, core_w=3, tight_w=10, wide_w=28, tight_alpha=95, wide_alpha=40)
        elif style == 1:
            # Circular stepped architectural containment amphitheater floor & vaulted dome ribs
            floor_y = H * 0.67
            for rx, ry, col_r, wr in [
                (1420, 560, C_MID_SLATE, 22),
                (1140, 450, C_SLATE_DARK, 16),
                (880, 348, C_MID_SLATE, 12),
                (640, 255, C_SLATE_MID2, 8),
            ]:
                draw_ellipse_ring_3d(self, focal_x, floor_y, rx, ry, 0, col_r, width=wr, alpha=205)
                draw_ellipse_ring_3d(self, focal_x, floor_y, rx - 14, ry - 5, 0, C_SOFT_SLATE, width=2, alpha=85)
            for k in range(14):
                ang = k * (2 * math.pi / 14.0)
                self.draw.line(
                    [(focal_x + 220 * math.cos(ang), floor_y + 88 * math.sin(ang)),
                     (focal_x + 1480 * math.cos(ang), floor_y + 590 * math.sin(ang))],
                    fill=rgba(C_SLATE_EDGE, 58), width=3,
                )
            for sgn in (-1, 1):
                for off in (0, 150, 300):
                    pts = cubic_bezier(
                        (focal_x + sgn * (460 + off), 0),
                        (focal_x + sgn * (920 + off * 0.5), H * 0.15),
                        (focal_x + sgn * (1280 + off * 0.25), H * 0.42),
                        (focal_x + sgn * 1580, H * 0.72),
                    )
                    self.draw.line(pts, fill=rgba(C_SLATE_MID2, 105), width=7)
                    self.draw.line(pts, fill=rgba(C_SOFT_SLATE, 65), width=2)
        else:
            # Full-field precision optical studio grid with elevated architectural horizon plinth & drafting arcs
            self.draw_iso_grid(focal_x, focal_y + 160, step=88, count=28, color=C_SOFT_SLATE, alpha=24)
            for rad in (520, 760, 1020):
                draw_ellipse_ring_3d(self, focal_x, focal_y, rad, rad * 0.44, -6, C_SOFT_SLATE, width=2, alpha=55)
            for bx in np.linspace(W * 0.08, W * 0.92, 8):
                self.draw.line([(float(bx), 0), (float(bx), H * 0.24)], fill=rgba(C_SLATE_MID2, 75), width=4)
            self.draw_corner_brackets()

    def draw_glow_polyline(
        self,
        pts: list[tuple[float, float]],
        color: tuple[int, int, int],
        core_color: tuple[int, int, int] | None = None,
        core_w: int = 4,
        tight_w: int = 12,
        wide_w: int = 28,
        tight_alpha: int = 165,
        wide_alpha: int = 75,
        core_alpha: int = 235,
    ) -> None:
        if len(pts) < 2:
            return
        self.gdraw_wide.line(pts, fill=rgba(color, wide_alpha), width=wide_w, joint="curve")
        self.gdraw_tight.line(pts, fill=rgba(color, tight_alpha), width=tight_w, joint="curve")
        cc = core_color if core_color is not None else lerp_color(color, (255, 255, 255), 0.55)
        self.fdraw.line(pts, fill=rgba(cc, core_alpha), width=core_w, joint="curve")

    def draw_glow_polygon(
        self,
        pts: list[tuple[float, float]],
        fill_color: tuple[int, int, int],
        fill_alpha: int,
        edge_color: tuple[int, int, int],
        edge_alpha: int = 190,
        edge_w: int = 3,
        glow_alpha: int = 90,
    ) -> None:
        self.draw.polygon(pts, fill=rgba(fill_color, fill_alpha))
        ring = pts + [pts[0]]
        if glow_alpha > 0:
            self.gdraw_tight.line(ring, fill=rgba(edge_color, glow_alpha), width=edge_w * 3)
        self.fdraw.line(ring, fill=rgba(edge_color, edge_alpha), width=edge_w)

    def draw_glow_node(
        self,
        x: float,
        y: float,
        r: float,
        color: tuple[int, int, int],
        core_color: tuple[int, int, int] = (240, 250, 255),
    ) -> None:
        self.gdraw_wide.ellipse([x - r * 3.8, y - r * 3.8, x + r * 3.8, y + r * 3.8], fill=rgba(color, 75))
        self.gdraw_tight.ellipse([x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9], fill=rgba(color, 175))
        self.fdraw.ellipse([x - r, y - r, x + r, y + r], fill=rgba(color, 240))
        self.fdraw.ellipse([x - r * 0.45, y - r * 0.45, x + r * 0.45, y + r * 0.45], fill=rgba(core_color, 255))

    def draw_iso_box(
        self,
        cx: float,
        cy: float,
        dx: float,
        dy: float,
        dz: float,
        top_col: tuple[int, int, int] = C_SLATE_MID2,
        left_col: tuple[int, int, int] = C_MID_SLATE,
        right_col: tuple[int, int, int] = C_SLATE_DARK,
        edge_col: tuple[int, int, int] = C_SOFT_SLATE,
        edge_alpha: int = 135,
        fill_alpha: int = 255,
        top_glow: tuple[int, int, int] | None = None,
        edge_w: int = 2,
    ) -> dict[str, tuple[float, float]]:
        cos30 = 0.8660254
        sin30 = 0.5

        b0 = (cx, cy)
        b1 = (cx + dx * cos30, cy - dx * sin30)
        b2 = (cx + (dx - dy) * cos30, cy - (dx + dy) * sin30)
        b3 = (cx - dy * cos30, cy - dy * sin30)

        t0 = (b0[0], b0[1] - dz)
        t1 = (b1[0], b1[1] - dz)
        t2 = (b2[0], b2[1] - dz)
        t3 = (b3[0], b3[1] - dz)

        self.draw.polygon([b0, b3, t3, t0], fill=rgba(left_col, fill_alpha))
        self.draw.polygon([b0, b1, t1, t0], fill=rgba(right_col, fill_alpha))
        self.draw.polygon([t0, t1, t2, t3], fill=rgba(top_col, fill_alpha))

        ec = rgba(edge_col, edge_alpha)
        self.draw.line([t0, t1, t2, t3, t0], fill=ec, width=edge_w)
        self.draw.line([t0, b0], fill=rgba(edge_col, int(edge_alpha * 0.9)), width=edge_w)
        self.draw.line([t1, b1], fill=rgba(edge_col, int(edge_alpha * 0.55)), width=edge_w)
        self.draw.line([t3, b3], fill=rgba(edge_col, int(edge_alpha * 0.55)), width=edge_w)

        if top_glow is not None:
            self.gdraw_tight.line([t0, t1, t2, t3, t0], fill=rgba(top_glow, 130), width=6)
            self.fdraw.line([t0, t1, t2, t3, t0], fill=rgba(top_glow, 195), width=2)

        return {"b0": b0, "b1": b1, "b2": b2, "b3": b3, "t0": t0, "t1": t1, "t2": t2, "t3": t3}

    def render_final(self, grain_strength: float = 2.0, mirror_x: bool = False) -> Image.Image:
        bg = Image.fromarray(np.clip(self.bg_arr, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")

        wide_blur = self.glow_wide.filter(ImageFilter.GaussianBlur(radius=42))
        tight_blur = self.glow_tight.filter(ImageFilter.GaussianBlur(radius=14))

        comp = Image.alpha_composite(bg, self.geom)
        comp_arr = np.asarray(comp.convert("RGB"), dtype=np.float32)
        for glow_img, boost in ((wide_blur, 0.95), (tight_blur, 1.05)):
            g_arr = np.asarray(glow_img, dtype=np.float32)
            alpha = (g_arr[:, :, 3:4] / 255.0) * boost
            comp_arr += g_arr[:, :, :3] * alpha

        over = np.maximum(comp_arr - 235.0, 0.0)
        comp_arr = np.minimum(comp_arr, 235.0) + 20.0 * np.tanh(over / 40.0)

        base_rgb = Image.fromarray(np.clip(comp_arr, 0, 255).astype(np.uint8), mode="RGB").convert("RGBA")
        final_rgba = Image.alpha_composite(base_rgb, self.top_fx).convert("RGB")
        if mirror_x:
            final_rgba = final_rgba.transpose(Image.Transpose.FLIP_LEFT_RIGHT)

        out = final_rgba.resize((OUT_W, OUT_H), resample=Image.Resampling.LANCZOS)

        if grain_strength > 0:
            arr = np.asarray(out, dtype=np.float32)
            noise = self.rng.normal(0.0, grain_strength, size=(OUT_H, OUT_W, 1)).astype(np.float32)
            arr = np.clip(arr + noise, 0.0, 255.0).astype(np.uint8)
            out = Image.fromarray(arr, mode="RGB")

        return out


def draw_ellipse_ring_3d(
    canvas: EditorialCanvas,
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    tilt_deg: float,
    color: tuple[int, int, int],
    width: int = 3,
    alpha: int = 160,
    glow: bool = False,
    segments: int = 120,
    arc_start: float = 0.0,
    arc_end: float = 2 * math.pi,
) -> list[tuple[float, float]]:
    ang = math.radians(tilt_deg)
    ca, sa = math.cos(ang), math.sin(ang)
    pts = []
    for i in range(segments + 1):
        t = arc_start + (arc_end - arc_start) * (i / segments)
        lx = rx * math.cos(t)
        ly = ry * math.sin(t)
        px = cx + lx * ca - ly * sa
        py = cy + lx * sa + ly * ca
        pts.append((px, py))
    if glow:
        canvas.draw_glow_polyline(pts, color, core_w=max(2, width), tight_w=width * 3, wide_w=width * 7)
    else:
        canvas.draw.line(pts, fill=rgba(color, alpha), width=width, joint="curve")
    return pts


def draw_hex_shield_plate(
    cv: EditorialCanvas,
    cx: float,
    cy: float,
    rx: float,
    ry: float,
    tilt_rad: float,
    fill_col: tuple[int, int, int],
    fill_alpha: int,
    edge_col: tuple[int, int, int],
    edge_alpha: int,
    edge_w: int = 3,
    glow_alpha: int = 70,
) -> list[tuple[float, float]]:
    ca, sa = math.cos(tilt_rad), math.sin(tilt_rad)
    outer, inner = [], []
    for k in range(6):
        ang = k * (math.pi / 3.0) + math.pi / 6.0
        lx, ly = rx * math.cos(ang), ry * math.sin(ang)
        outer.append((cx + lx * ca - ly * sa, cy + lx * sa + ly * ca))
        inner.append((cx + lx * 0.78 * ca - ly * 0.78 * sa, cy + lx * 0.78 * sa + ly * 0.78 * ca))
    cv.draw_glow_polygon(outer, fill_col, fill_alpha, edge_col, edge_alpha=edge_alpha, edge_w=edge_w, glow_alpha=glow_alpha)
    cv.draw.line(inner + [inner[0]], fill=rgba(edge_col, int(edge_alpha * 0.45)), width=2)
    return outer


def draw_modernist_curtain_wall(
    draw: ImageDraw.ImageDraw,
    gdraw: ImageDraw.ImageDraw,
    p_bl: tuple[float, float],
    p_br: tuple[float, float],
    p_tr: tuple[float, float],
    p_tl: tuple[float, float],
    floors: int,
    bays: int,
    rng: np.random.Generator,
) -> None:
    def bilerp(u: float, v: float) -> tuple[float, float]:
        bx = p_bl[0] * (1 - u) + p_br[0] * u
        by = p_bl[1] * (1 - u) + p_br[1] * u
        tx = p_tl[0] * (1 - u) + p_tr[0] * u
        ty = p_tl[1] * (1 - u) + p_tr[1] * u
        return (bx * (1 - v) + tx * v, by * (1 - v) + ty * v)

    for f in range(floors):
        v0 = (f + 0.22) / floors
        v1 = (f + 0.78) / floors
        band = [bilerp(0.02, v0), bilerp(0.98, v0), bilerp(0.98, v1), bilerp(0.02, v1)]
        draw.polygon(band, fill=rgba((14, 24, 46), 235))
        for b in range(bays):
            u0 = 0.03 + 0.94 * (b + 0.06) / bays
            u1 = 0.03 + 0.94 * (b + 0.94) / bays
            pane = [bilerp(u0, v0 + 0.015), bilerp(u1, v0 + 0.015), bilerp(u1, v1 - 0.015), bilerp(u0, v1 - 0.015)]
            roll = float(rng.random())
            if roll < 0.56:
                warm = lerp_color((148, 86, 18), C_AMBER_BRIGHT, float(rng.uniform(0.35, 0.90)))
                draw.polygon(pane, fill=rgba(warm, int(rng.integers(145, 220))))
                gdraw.polygon(pane, fill=rgba(C_AMBER, int(rng.integers(45, 95))))
            elif roll < 0.76:
                cool = lerp_color(C_TEAL_DEEP, C_TEAL, float(rng.uniform(0.25, 0.80)))
                draw.polygon(pane, fill=rgba(cool, int(rng.integers(95, 165))))
                gdraw.polygon(pane, fill=rgba(C_TEAL, int(rng.integers(35, 75))))
            else:
                draw.polygon(pane, fill=rgba((22, 34, 58), 210))
        draw.line([bilerp(0.01, v0), bilerp(0.99, v0)], fill=rgba(C_SOFT_SLATE, 90), width=2)

    for b in range(1, bays):
        u = 0.03 + 0.94 * (b / bays)
        draw.line([bilerp(u, 0.02), bilerp(u, 0.98)], fill=rgba(C_OBSIDIAN, 225), width=4)
        draw.line([bilerp(u, 0.02), bilerp(u, 0.98)], fill=rgba(C_SLATE_EDGE, 90), width=1)


def save_webp_tuned(img: Image.Image, target_path: Path, quality: int = 86) -> tuple[int, int, float]:
    target_path.parent.mkdir(parents=True, exist_ok=True)
    w, h = img.size
    if max(w, h) > 1600:
        scale = 1600.0 / max(w, h)
        img = img.resize((int(round(w * scale)), int(round(h * scale))), Image.Resampling.LANCZOS)
    img = img.convert("RGB")

    q = max(82, min(88, quality))
    tmp_path = target_path.with_suffix(".webp.tmp")
    img.save(tmp_path, format="WEBP", quality=q, method=6)
    size_kb = tmp_path.stat().st_size / 1024.0
    if size_kb > 300.0 and q > 82:
        for try_q in (84, 82):
            img.save(tmp_path, format="WEBP", quality=try_q, method=6)
            size_kb = tmp_path.stat().st_size / 1024.0
            if size_kb <= 300.0:
                break
    os.replace(tmp_path, target_path)
    return img.size[0], img.size[1], round(size_kb, 1)


def atomic_write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=str(path.parent), prefix=".manifest_", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=2, ensure_ascii=False)
            fh.write("\n")
        os.replace(tmp_name, path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
