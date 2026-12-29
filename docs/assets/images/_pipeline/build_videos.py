#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Dynamic Storytelling Architectural Film Engine
=============================================================================
Renders the four official 1280x720 H.264 + stereo AAC MP4 motion films,
1280x720 WebP posters, and synchronized WebVTT closed captions under
`docs/assets/video/` strictly from verified CHU AI architectural illustrations
in `docs/assets/images/institution/`.

Dynamic Storytelling & Audio Architecture:
- `hero-loop.mp4` + `hero-loop-poster.webp`: 14.0s seamless visual + ambient
  D-minor soundscape loop; strictly zero text and zero progress bar for HTML
  hero typography overlays.
- `campus-tour.mp4`, `heavenforge-tour.mp4`, `programs-overview.mp4`:
  - Dual neural documentary narration (`en-GB-RyanNeural` & `en-GB-SoniaNeural`)
    with `WordBoundary` millisecond alignment driving exact visual pacing.
  - Multi-shot narrated chapters cutting smoothly on spoken narrative beats.
  - Diagonal Sobel architectural blueprint-to-color reveal wipes on Act turns.
  - Animated three-act drafting overlays, slide-in obsidian lower-third cards,
    word-triggered kinetic telemetry pills (including live Five-Phase light-up),
    and subtle 12-band audio-reactive spectrum bars inside the CHU HUD badge.
  - Original synthesized dark-academia stereo ambient score with automatic
    sidechain speech ducking + architectural foley transitions.
  - Synchronized W3C WebVTT closed captions (`*.vtt`) exported alongside MP4s.

Honesty & Scope:
- Programmatic architectural motion films rendered from verified static CHU
  illustrations with neural narration and synthesized score — NOT live-action
  footage or generative AI video.

Usage:
    python docs/assets/images/_pipeline/build_videos.py
    python docs/assets/images/_pipeline/build_videos.py --only campus-tour
    python docs/assets/images/_pipeline/build_videos.py --workers 4
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from dataclasses import dataclass
import math
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
from typing import Optional

import imageio_ffmpeg
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

# Allow sibling import whether invoked as script or module
THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

from audio_engine import (  # noqa: E402
    VOICE_RYAN,
    VOICE_SONIA,
    SpeechClip,
    build_hero_ambient_audio,
    build_story_soundtrack,
    synthesize_narration_batch,
    write_wav_stereo,
    write_webvtt,
)

REPO_ROOT = THIS_DIR.parents[3]
INST_DIR = REPO_ROOT / "docs" / "assets" / "images" / "institution"
VIDEO_DIR = REPO_ROOT / "docs" / "assets" / "video"
TTS_CACHE_DIR = Path(tempfile.gettempdir()) / "chu_tts_cache_v1"

WIDTH = 1280
HEIGHT = 720
FPS = 24
MAX_BYTES = 8 * 1024 * 1024  # 8.0 MiB strict ceiling
AUDIO_KBPS = 96

# Official CHU Palette
NAVY_RGB = (11, 19, 43)       # #0B132B
TEAL_RGB = (0, 180, 216)      # #00B4D8
TEAL_BRIGHT = (104, 222, 244) # #68DEF4
AMBER_RGB = (245, 158, 11)    # #F59E0B
SLATE_LIGHT = (203, 213, 225) # #CBD5E1
WHITE_SOFT = (248, 250, 252)  # #F8FAFC


@dataclass(frozen=True)
class ShotSpec:
    slug: str
    zoom_start: float
    zoom_end: float
    pan_start: tuple[float, float]
    pan_end: tuple[float, float]
    trigger_word: str = ""  # Empty for first shot; substring matched in narration words


@dataclass(frozen=True)
class PillSpec:
    label: str
    trigger_word: str
    accent: str = "teal"  # "teal" or "amber"


@dataclass(frozen=True)
class ChapterSpec:
    shots: tuple[ShotSpec, ...]
    narration: str
    voice: str
    kicker: str
    title: str
    subtitle: str
    rate: str = "-3%"
    act_banner: Optional[tuple[str, str]] = None
    blueprint_reveal: bool = False
    pills: tuple[PillSpec, ...] = ()
    five_phase_bar: bool = False
    pre_pad_s: float = 0.42
    post_hold_s: float = 0.62


@dataclass(frozen=True)
class StoryFilmSpec:
    name: str
    musical_theme: str
    poster_kicker: str
    poster_title: str
    poster_subtitle: str
    chapters: tuple[ChapterSpec, ...]


def _load_font(candidates: list[str], size: int) -> ImageFont.FreeTypeFont:
    font_dirs = [Path("C:/Windows/Fonts"), Path("/usr/share/fonts")]
    for name in candidates:
        for d in font_dirs:
            p = d / name
            if p.exists():
                return ImageFont.truetype(str(p), size=size)
    return ImageFont.load_default()


def _smoothstep(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return x * x * (3.0 - 2.0 * x)


def _ease_out_cubic(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 1.0 - (1.0 - x) ** 3


def _cosine_ease(x: float) -> float:
    x = max(0.0, min(1.0, x))
    return 0.5 - 0.5 * math.cos(math.pi * x)


def _ken_burns_frame(
    img: Image.Image,
    t: float,
    zoom0: float,
    zoom1: float,
    pan0: tuple[float, float],
    pan1: tuple[float, float],
    linear_motion: bool = False,
) -> np.ndarray:
    u = max(0.0, min(1.0, t)) if linear_motion else (0.60 * max(0.0, min(1.0, t)) + 0.40 * _cosine_ease(t))
    zoom = zoom0 + (zoom1 - zoom0) * u
    px = pan0[0] + (pan1[0] - pan0[0]) * u
    py = pan0[1] + (pan1[1] - pan0[1]) * u

    src_w, src_h = img.size
    crop_w = src_w / zoom
    crop_h = src_h / zoom
    slack_x = max(0.0, (src_w - crop_w) * 0.5)
    slack_y = max(0.0, (src_h - crop_h) * 0.5)

    cx = src_w * 0.5 + px * slack_x
    cy = src_h * 0.5 + py * slack_y
    x0 = max(0.0, min(src_w - crop_w, cx - crop_w * 0.5))
    y0 = max(0.0, min(src_h - crop_h, cy - crop_h * 0.5))

    matrix = (crop_w / WIDTH, 0.0, x0, 0.0, crop_h / HEIGHT, y0)
    sampled = img.transform(
        (WIDTH, HEIGHT),
        Image.Transform.AFFINE,
        matrix,
        resample=Image.Resampling.BICUBIC,
    )
    return np.asarray(sampled, dtype=np.float32)


def _make_blueprint_image(img: Image.Image) -> Image.Image:
    """Convert a CHU illustration into a crisp glowing cyan architectural blueprint."""
    arr = np.asarray(img.convert("RGB"), dtype=np.float32)
    lum = 0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2]
    gx = ndimage.sobel(lum, axis=1)
    gy = ndimage.sobel(lum, axis=0)
    mag = np.hypot(gx, gy)
    edge = np.clip((mag - 18.0) / 145.0, 0.0, 1.0) ** 0.78

    h, w = lum.shape
    bp = np.zeros((h, w, 3), dtype=np.float32)
    # Deep obsidian blueprint base
    bp[:, :, 0] = NAVY_RGB[0] + lum * 0.04
    bp[:, :, 1] = NAVY_RGB[1] + lum * 0.09
    bp[:, :, 2] = NAVY_RGB[2] + lum * 0.18

    # Subtle 48px architectural drafting grid
    bp[::48, :, 1] += 18.0
    bp[::48, :, 2] += 28.0
    bp[:, ::48, 1] += 18.0
    bp[:, ::48, 2] += 28.0

    # Glowing cyber-teal ink contours + subtle amber highlight on sharpest edges
    hi = np.clip((edge - 0.65) / 0.35, 0.0, 1.0)
    bp[:, :, 0] += edge * 26.0 + hi * 165.0
    bp[:, :, 1] += edge * 205.0 + hi * 70.0
    bp[:, :, 2] += edge * 242.0
    return Image.fromarray(np.clip(bp, 0.0, 255.0).astype(np.uint8), mode="RGB")


def _apply_blueprint_wipe(
    color_frame: np.ndarray,
    bp_frame: np.ndarray,
    progress: float,
    diag_grid: np.ndarray,
) -> np.ndarray:
    """Sweep a glowing cyber-teal + amber drafting scanline diagonally revealing color."""
    p = _smoothstep(progress)
    # diag_grid spans 0.0 (top-left) .. 1.0 (bottom-right)
    edge_pos = -0.08 + 1.16 * p
    mask_color = np.clip((edge_pos - diag_grid) / 0.055, 0.0, 1.0)
    blended = bp_frame * (1.0 - mask_color[:, :, None]) + color_frame * mask_color[:, :, None]

    # Glowing scanline band right along the diagonal reveal frontier
    line_glow = np.exp(-((diag_grid - edge_pos) ** 2) / 0.00038)
    core_line = np.exp(-((diag_grid - edge_pos) ** 2) / 0.00004)
    # Fade scanline intensity neatly near start & end
    gate = math.sin(math.pi * max(0.0, min(1.0, progress)))
    blended[:, :, 0] += (line_glow * 45.0 + core_line * 210.0) * gate
    blended[:, :, 1] += (line_glow * 185.0 + core_line * 180.0) * gate
    blended[:, :, 2] += (line_glow * 230.0 + core_line * 110.0) * gate
    return blended


def _build_vignette_and_reticle(include_bottom_veil: bool) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    yy, xx = np.mgrid[0:HEIGHT, 0:WIDTH].astype(np.float32)
    nx = (xx / (WIDTH - 1.0)) * 2.0 - 1.0
    ny = (yy / (HEIGHT - 1.0)) * 2.0 - 1.0
    r2 = nx * nx * 0.78 + ny * ny * 1.05
    vignette = 1.0 - 0.24 * np.clip((r2 - 0.32) / 1.15, 0.0, 1.0)

    if include_bottom_veil:
        bottom_ramp = np.clip((yy - (HEIGHT * 0.58)) / (HEIGHT * 0.42), 0.0, 1.0)
        vignette *= 1.0 - 0.32 * (bottom_ramp * bottom_ramp)

    overlay = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    m = 22
    arm = 24
    teal_a = (*TEAL_RGB, 130)
    amber_a = (*AMBER_RGB, 185)
    hair_a = (*TEAL_RGB, 42)

    draw.line([(m + arm + 14, m), (WIDTH // 2 - 48, m)], fill=hair_a, width=1)
    draw.line([(WIDTH // 2 + 48, m), (WIDTH - m - arm - 14, m)], fill=hair_a, width=1)

    for cx, cy, dx, dy in [
        (m, m, 1, 1),
        (WIDTH - m, m, -1, 1),
        (m, HEIGHT - m, 1, -1),
        (WIDTH - m, HEIGHT - m, -1, -1),
    ]:
        draw.line([(cx, cy), (cx + dx * arm, cy)], fill=teal_a, width=2)
        draw.line([(cx, cy), (cx, cy + dy * arm)], fill=teal_a, width=2)
        px, py = cx + dx * 6, cy + dy * 6
        draw.rectangle([px - 1, py - 1, px + 1, py + 1], fill=amber_a)

    arr = np.asarray(overlay, dtype=np.float32)
    return vignette[:, :, None], arr[:, :, :3], arr[:, :, 3:4] / 255.0


def _text_w(draw: ImageDraw.ImageDraw, font: ImageFont.FreeTypeFont, text: str) -> int:
    box = draw.textbbox((0, 0), text, font=font)
    return int(box[2] - box[0])


def _render_lower_third_box(kicker: str, title: str, subtitle: str) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Pre-render just the lower-third glass plate cropped tightly so we can slide it cleanly."""
    f_kicker = _load_font(["consolab.ttf", "consola.ttf"], 15)
    f_title = _load_font(["georgiab.ttf", "GeorgiaPro-Bold.ttf", "segoeuib.ttf"], 28)
    f_sub = _load_font(["segoeui.ttf", "bahnschrift.ttf"], 17)

    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    kicker_u = kicker.upper()
    max_tw = max(
        _text_w(tmp, f_kicker, kicker_u),
        _text_w(tmp, f_title, title),
        _text_w(tmp, f_sub, subtitle),
    )
    pad_l, pad_r = 24, 30
    pw = min(WIDTH - 96, max(440, max_tw + pad_l + pad_r))
    ph = 112

    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, pw - 1, ph - 1], fill=(11, 19, 43, 218), outline=(*TEAL_RGB, 132), width=1)
    draw.rectangle([0, 0, 5, ph - 1], fill=(*AMBER_RGB, 248))
    draw.line([(5, 0), (min(pw - 1, 145), 0)], fill=(*TEAL_RGB, 238), width=2)

    draw.text((pad_l, 13), kicker_u, font=f_kicker, fill=(*TEAL_RGB, 255))
    draw.text((pad_l, 36), title, font=f_title, fill=(*WHITE_SOFT, 255))
    draw.text((pad_l, 77), subtitle, font=f_sub, fill=(*SLATE_LIGHT, 242))

    arr = np.asarray(card, dtype=np.float32)
    return arr[:, :, :3], arr[:, :, 3:4] / 255.0, pw, ph


def _render_act_banner(act_num: str, act_title: str) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Pre-render a centered translucent obsidian-glass architectural Act header card."""
    f_act = _load_font(["consolab.ttf", "consola.ttf"], 15)
    f_main = _load_font(["georgiab.ttf", "GeorgiaPro-Bold.ttf", "segoeuib.ttf"], 34)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w1 = _text_w(tmp, f_act, act_num.upper())
    w2 = _text_w(tmp, f_main, act_title)
    pw = max(460, max(w1, w2) + 96)
    ph = 104
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, pw - 1, ph - 1], fill=(11, 19, 43, 212), outline=(*TEAL_RGB, 150), width=1)
    # Top and bottom amber accent center rules
    draw.line([(pw // 2 - 70, 0), (pw // 2 + 70, 0)], fill=(*AMBER_RGB, 245), width=3)
    draw.line([(pw // 2 - 42, ph - 1), (pw // 2 + 42, ph - 1)], fill=(*TEAL_RGB, 220), width=2)
    draw.text(((pw - w1) // 2, 16), act_num.upper(), font=f_act, fill=(*AMBER_RGB, 255))
    draw.text(((pw - w2) // 2, 43), act_title, font=f_main, fill=(*WHITE_SOFT, 255))
    arr = np.asarray(card, dtype=np.float32)
    return arr[:, :, :3], arr[:, :, 3:4] / 255.0, pw, ph


def _render_pill(label: str, accent: str = "teal") -> tuple[np.ndarray, np.ndarray, int, int]:
    """Pre-render a crisp kinetic telemetry pill badge."""
    f = _load_font(["consolab.ttf", "consola.ttf"], 14)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    txt = label.upper()
    tw = _text_w(tmp, f, txt)
    pw = tw + 30
    ph = 32
    col = AMBER_RGB if accent == "amber" else TEAL_RGB
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, pw - 1, ph - 1], fill=(11, 19, 43, 214), outline=(*col, 175), width=1)
    draw.rectangle([0, 0, 4, ph - 1], fill=(*col, 250))
    draw.text((14, 8), txt, font=f, fill=(*WHITE_SOFT, 250))
    arr = np.asarray(card, dtype=np.float32)
    return arr[:, :, :3], arr[:, :, 3:4] / 255.0, pw, ph


def _render_five_phase_pills() -> list[tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, int, int]]:
    """Pre-render (dim_rgb, dim_a, lit_rgb, lit_a, w, h) for Build->Prove->Break->Defend->Litigate."""
    f = _load_font(["consolab.ttf", "consola.ttf"], 14)
    phases = ["01 BUILD", "02 PROVE", "03 BREAK", "04 DEFEND", "05 LITIGATE"]
    out = []
    for p in phases:
        tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
        pw = _text_w(tmp, f, p) + 26
        ph = 34
        # Dim state
        c_dim = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d0 = ImageDraw.Draw(c_dim)
        d0.rectangle([0, 0, pw - 1, ph - 1], fill=(11, 19, 43, 175), outline=(*TEAL_RGB, 70), width=1)
        d0.text((13, 9), p, font=f, fill=(*SLATE_LIGHT, 155))
        a0 = np.asarray(c_dim, dtype=np.float32)

        # Lit active state
        c_lit = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
        d1 = ImageDraw.Draw(c_lit)
        d1.rectangle([0, 0, pw - 1, ph - 1], fill=(14, 34, 68, 232), outline=(*AMBER_RGB, 240), width=2)
        d1.rectangle([0, 0, 4, ph - 1], fill=(*TEAL_BRIGHT, 255))
        d1.text((13, 9), p, font=f, fill=(*WHITE_SOFT, 255))
        a1 = np.asarray(c_lit, dtype=np.float32)
        out.append((a0[:, :, :3], a0[:, :, 3:4] / 255.0, a1[:, :, :3], a1[:, :, 3:4] / 255.0, pw, ph))
    return out


def _render_hud_badge(chapter_idx: int, chapter_total: int) -> tuple[np.ndarray, np.ndarray, int, int]:
    """Top-right CHU chapter badge with reserved slot on right for 12 live audio spectrum bars."""
    f = _load_font(["consolab.ttf", "consola.ttf"], 14)
    txt = f"CHU // {chapter_idx:02d} / {chapter_total:02d}"
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    tw = _text_w(tmp, f, txt)
    pw = tw + 26 + 56  # extra 56px on right for live 12-bar audio telemetry
    ph = 32
    card = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    draw = ImageDraw.Draw(card)
    draw.rectangle([0, 0, pw - 1, ph - 1], fill=(11, 19, 43, 206), outline=(*TEAL_RGB, 130), width=1)
    draw.rectangle([0, 0, 3, ph - 1], fill=(*AMBER_RGB, 240))
    draw.text((13, 8), txt, font=f, fill=(*SLATE_LIGHT, 245))
    # Tiny vertical separator before spectrum area
    sep_x = tw + 22
    draw.line([(sep_x, 7), (sep_x, ph - 8)], fill=(*TEAL_RGB, 95), width=1)
    arr = np.asarray(card, dtype=np.float32)
    return arr[:, :, :3], arr[:, :, 3:4] / 255.0, pw, ph


def _blit_patch(
    frame: np.ndarray,
    rgb: np.ndarray,
    alpha: np.ndarray,
    x: int,
    y: int,
    opacity: float = 1.0,
) -> None:
    """Fast in-place alpha composite of a small HUD patch onto `frame`."""
    if opacity <= 0.002:
        return
    ph, pw = rgb.shape[:2]
    x0 = max(0, x)
    y0 = max(0, y)
    x1 = min(WIDTH, x + pw)
    y1 = min(HEIGHT, y + ph)
    if x1 <= x0 or y1 <= y0:
        return
    sx0, sy0 = x0 - x, y0 - y
    sx1, sy1 = sx0 + (x1 - x0), sy0 + (y1 - y0)
    a = alpha[sy0:sy1, sx0:sx1] * opacity
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1.0 - a) + rgb[sy0:sy1, sx0:sx1] * a


def _draw_spectrum_bars_inplace(frame: np.ndarray, bx1: int, by0: int, bh: int, levels: np.ndarray) -> None:
    """Draw 12 subtle cyber-teal/amber audio-reactive hairline bars inside top-right badge."""
    n_bars = len(levels)
    bar_w = 2
    gap = 2
    total_w = n_bars * (bar_w + gap) - gap
    x_start = bx1 - 10 - total_w
    max_h = bh - 12
    base_y = by0 + bh - 6
    for i, lv in enumerate(levels):
        h = max(2, int(round(float(lv) * max_h)))
        x0 = x_start + i * (bar_w + gap)
        y0 = base_y - h
        col = AMBER_RGB if float(lv) > 0.68 else TEAL_RGB
        frame[y0:base_y, x0 : x0 + bar_w, 0] = col[0]
        frame[y0:base_y, x0 : x0 + bar_w, 1] = col[1]
        frame[y0:base_y, x0 : x0 + bar_w, 2] = col[2]


def _draw_progress_bar_inplace(frame: np.ndarray, progress: float) -> None:
    y0, y1 = HEIGHT - 5, HEIGHT - 2
    x_end = max(0, min(WIDTH, int(round(progress * WIDTH))))
    frame[y0:y1, :, :] = frame[y0:y1, :, :] * 0.45 + np.array(NAVY_RGB, dtype=np.float32) * 0.55
    if x_end > 0:
        frame[y0:y1, :x_end, 0] = TEAL_RGB[0]
        frame[y0:y1, :x_end, 1] = TEAL_RGB[1]
        frame[y0:y1, :x_end, 2] = TEAL_RGB[2]
        pip0 = max(0, x_end - 8)
        frame[y0 - 1 : y1 + 1, pip0:x_end, 0] = AMBER_RGB[0]
        frame[y0 - 1 : y1 + 1, pip0:x_end, 1] = AMBER_RGB[1]
        frame[y0 - 1 : y1 + 1, pip0:x_end, 2] = AMBER_RGB[2]


def _apply_ambient_sheen(frame: np.ndarray, phase_rad: float, x_grid: np.ndarray, y_grid: np.ndarray) -> np.ndarray:
    diag = x_grid * 0.8 + y_grid * 0.5
    band = np.exp(-((diag - (0.5 + 0.45 * math.sin(phase_rad))) ** 2) / 0.045)
    strength = 6.5 * band[:, :, None]
    frame[:, :, 1:2] += strength * 0.72
    frame[:, :, 2:3] += strength * 0.95
    return frame


def _find_word_offset(clip: SpeechClip, trigger: str, fallback_frac: float) -> float:
    """Find exact spoken start offset (seconds within clip) of a keyword or phrase."""
    if not trigger or not clip.words:
        return clip.duration_s * fallback_frac
    tokens = [re.sub(r"[^a-z0-9]+", "", w.text.lower()) for w in clip.words]
    parts = [re.sub(r"[^a-z0-9]+", "", p.lower()) for p in trigger.split() if p.strip()]
    if not parts:
        return clip.duration_s * fallback_frac
    # Multi-word contiguous match first
    plen = len(parts)
    for i in range(len(tokens) - plen + 1):
        if all(parts[j] in tokens[i + j] for j in range(plen)):
            return clip.words[i].start_s
    # Single-word substring fallback
    first = parts[0]
    for i, tok in enumerate(tokens):
        if first and first in tok:
            return clip.words[i].start_s
    return clip.duration_s * fallback_frac


def _build_vtt_cues_for_clip(
    t_clip_start: float,
    clip: SpeechClip,
    narration_text: str = "",
    max_words_per_cue: int = 12,
) -> list[tuple[float, float, str]]:
    """Build crisp, punctuated, non-overlapping, orphan-free WebVTT cues."""
    if not clip.words:
        return []
    # Align punctuated narration words cleanly onto WordBoundary spans when counts match closely
    punct_words = narration_text.split() if narration_text.strip() else []
    n_wb = len(clip.words)
    if punct_words:
        # Map each punctuated word linearly onto WordBoundary time range (preserving exact speech bounds)
        n_pw = len(punct_words)
        spans: list[tuple[float, float, str]] = []
        for i, pw in enumerate(punct_words):
            wi = min(n_wb - 1, int(round(i * (n_wb - 1) / max(1, n_pw - 1))))
            spans.append((clip.words[wi].start_s, clip.words[wi].end_s, pw))
    else:
        spans = [(w.start_s, w.end_s, w.text) for w in clip.words]

    # Split into balanced chunks (never leaving <=3-word trailing orphans)
    chunks: list[list[tuple[float, float, str]]] = []
    cur: list[tuple[float, float, str]] = []
    for idx, item in enumerate(spans):
        cur.append(item)
        rem = len(spans) - 1 - idx
        ends_sent = item[2].endswith((".", "!", "?", ";", ":"))
        ends_clause = item[2].endswith((",", "—"))
        if rem == 0:
            chunks.append(cur)
            cur = []
        elif rem >= 4 and (
            (ends_sent and len(cur) >= 5)
            or (ends_clause and len(cur) >= 8)
            or len(cur) >= max_words_per_cue
        ):
            chunks.append(cur)
            cur = []
    if cur:
        chunks.append(cur)

    cues: list[tuple[float, float, str]] = []
    for i, ch in enumerate(chunks):
        t0 = t_clip_start + ch[0][0]
        t1 = t_clip_start + ch[-1][1] + 0.08
        if i + 1 < len(chunks):
            next_t0 = t_clip_start + chunks[i + 1][0][0]
            t1 = min(t1, max(t0 + 0.25, next_t0 - 0.02))
        cues.append((t0, t1, " ".join(x[2] for x in ch)))
    return cues


def _open_ffmpeg_muxer(out_path: Path, wav_path: Path, crf: int, maxrate_k: int) -> subprocess.Popen:
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ff,
        "-y",
        "-loglevel",
        "error",
        "-f",
        "rawvideo",
        "-vcodec",
        "rawvideo",
        "-pix_fmt",
        "rgb24",
        "-s",
        f"{WIDTH}x{HEIGHT}",
        "-r",
        str(FPS),
        "-i",
        "-",
        "-i",
        str(wav_path),
        "-map",
        "0:v:0",
        "-map",
        "1:a:0",
        "-c:v",
        "libx264",
        "-preset",
        "medium",
        "-crf",
        str(crf),
        "-maxrate",
        f"{maxrate_k}k",
        "-bufsize",
        f"{maxrate_k * 2}k",
        "-pix_fmt",
        "yuv420p",
        "-profile:v",
        "high",
        "-level",
        "4.0",
        "-c:a",
        "aac",
        "-b:a",
        f"{AUDIO_KBPS}k",
        "-ar",
        "48000",
        "-ac",
        "2",
        "-shortest",
        "-movflags",
        "+faststart",
        str(out_path),
    ]
    return subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)


def _compute_safe_maxrate_k(duration_s: float, target_mb: float = 6.9) -> int:
    """Guarantee total MP4 (video + 96k AAC + MP4 container overhead) stays strictly <= 8 MB."""
    total_kbps = (target_mb * 8192.0) / max(1.0, duration_s)
    video_kbps = int(total_kbps - AUDIO_KBPS - 36)
    return max(420, min(1450, video_kbps))


def render_hero_loop() -> dict:
    """Render seamless 14.0s text-free flagship hero loop + ambient stereo audio + poster."""
    t0 = time.perf_counter()
    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    mp4_path = VIDEO_DIR / "hero-loop.mp4"
    poster_path = VIDEO_DIR / "hero-loop-poster.webp"

    shots = (
        ShotSpec("hero-campus", 1.02, 1.11, (-0.35, 0.10), (0.35, -0.10)),
        ShotSpec("lab-tartarus", 1.10, 1.03, (0.40, -0.15), (-0.35, 0.15)),
        ShotSpec("track-a-ai-crs", 1.03, 1.12, (-0.25, -0.20), (0.30, 0.20)),
    )
    imgs = {s.slug: Image.open(INST_DIR / f"{s.slug}.webp").convert("RGB") for s in shots}
    vignette, ret_rgb, ret_alpha = _build_vignette_and_reticle(include_bottom_veil=False)
    x_grid = np.linspace(0.0, 1.0, WIDTH, dtype=np.float32)[None, :]
    y_grid = np.linspace(0.0, 1.0, HEIGHT, dtype=np.float32)[:, None]

    cf = 24
    dur_each = 112
    total_frames = dur_each * len(shots)  # 336 frames = 14.0s exact
    duration_s = total_frames / float(FPS)

    # Seamless looping ambient stereo soundscape
    stereo_mix, _ = build_hero_ambient_audio(duration_s)
    with tempfile.TemporaryDirectory(prefix="chu_hero_") as td:
        wav_path = Path(td) / "hero.wav"
        write_wav_stereo(stereo_mix, wav_path)

        proc = _open_ffmpeg_muxer(mp4_path, wav_path, crf=21, maxrate_k=1450)
        assert proc.stdin is not None
        try:
            for g in range(total_frames):
                s_idx = g // dur_each
                local = g % dur_each
                sc = shots[s_idx]
                motion_t = (local + cf) / float(dur_each + cf)
                frame = _ken_burns_frame(
                    imgs[sc.slug], motion_t, sc.zoom_start, sc.zoom_end, sc.pan_start, sc.pan_end, linear_motion=True
                )
                if local >= dur_each - cf:
                    n_idx = (s_idx + 1) % len(shots)
                    n_sc = shots[n_idx]
                    tail_k = local - (dur_each - cf)
                    alpha = _smoothstep((tail_k + 0.5) / float(cf))
                    n_t = tail_k / float(dur_each + cf)
                    n_frame = _ken_burns_frame(
                        imgs[n_sc.slug], n_t, n_sc.zoom_start, n_sc.zoom_end, n_sc.pan_start, n_sc.pan_end, linear_motion=True
                    )
                    frame = frame * (1.0 - alpha) + n_frame * alpha

                phase = 2.0 * math.pi * (g / float(total_frames))
                frame = _apply_ambient_sheen(frame, phase, x_grid, y_grid)
                frame *= vignette
                frame = frame * (1.0 - ret_alpha * 0.85) + ret_rgb * (ret_alpha * 0.85)

                pulse = 0.5 + 0.5 * math.sin(2.0 * math.pi * (g / float(total_frames)) * 2.0)
                frame[HEIGHT - 24 : HEIGHT - 20, WIDTH - 24 : WIDTH - 20, :] = (
                    frame[HEIGHT - 24 : HEIGHT - 20, WIDTH - 24 : WIDTH - 20, :] * (1.0 - 0.55 * pulse)
                    + np.array(AMBER_RGB, dtype=np.float32) * (0.55 * pulse)
                )
                out_u8 = np.clip(frame, 0.0, 255.0).astype(np.uint8)
                if g == 0:
                    Image.fromarray(out_u8, mode="RGB").save(poster_path, format="WEBP", quality=88, method=6)
                proc.stdin.write(out_u8.tobytes())

            proc.stdin.close()
            stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
            if proc.wait() != 0:
                raise RuntimeError(f"ffmpeg failed for hero-loop: {stderr}")
        finally:
            if proc.stdin and not proc.stdin.closed:
                proc.stdin.close()

    sz = mp4_path.stat().st_size
    if sz > MAX_BYTES:
        raise RuntimeError(f"hero-loop.mp4 exceeded 8 MB: {sz / (1024*1024):.2f} MB")
    return {
        "name": "hero-loop",
        "mp4": str(mp4_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "poster": str(poster_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "vtt": None,
        "duration_s": round(duration_s, 2),
        "size_mb": round(sz / (1024 * 1024), 2),
        "poster_kb": round(poster_path.stat().st_size / 1024.0, 1),
        "elapsed_s": round(time.perf_counter() - t0, 1),
    }


def render_story_film(spec: StoryFilmSpec) -> dict:
    """Render a full narrated, scored, dynamic-storytelling CHU documentary film."""
    t0 = time.perf_counter()
    VIDEO_DIR.mkdir(parents=True, exist_ok=True)
    mp4_path = VIDEO_DIR / f"{spec.name}.mp4"
    poster_path = VIDEO_DIR / f"{spec.name}-poster.webp"
    vtt_path = VIDEO_DIR / f"{spec.name}.vtt"

    # 1. Synthesize all neural voiceover clips first so visual beats lock to exact spoken cadence!
    clips = synthesize_narration_batch(
        [(ch.narration, ch.voice, ch.rate) for ch in spec.chapters],
        cache_dir=TTS_CACHE_DIR,
    )

    # 2. Build exact chapter timeline, sub-shot cut points, pill triggers, foley events & VTT cues
    ch_starts_f: list[int] = []
    ch_durs_f: list[int] = []
    speech_placements: list[tuple[float, SpeechClip]] = []
    transition_times: list[float] = []
    blueprint_times: list[float] = []
    pill_times: list[float] = []
    vtt_cues: list[tuple[float, float, str]] = []

    # Per-chapter compiled visual metadata
    chapter_shot_spans: list[list[tuple[int, int, ShotSpec]]] = []
    chapter_pill_events: list[list[tuple[int, PillSpec, tuple]]] = []
    chapter_five_phase_frames: list[list[int]] = []

    cur_f = 0
    for idx, (ch, clip) in enumerate(zip(spec.chapters, clips)):
        # Extra slight opening breath for Act banner if present
        pre_s = ch.pre_pad_s + (0.35 if ch.act_banner else 0.0) + (0.25 if idx == 0 else 0.0)
        post_s = ch.post_hold_s + (0.65 if idx == len(spec.chapters) - 1 else 0.0)
        ch_dur_s = pre_s + clip.duration_s + post_s
        dur_f = max(48, int(round(ch_dur_s * FPS)))

        ch_starts_f.append(cur_f)
        ch_durs_f.append(dur_f)

        t_ch_start = cur_f / float(FPS)
        t_speech_start = t_ch_start + pre_s
        speech_placements.append((t_speech_start, clip))
        vtt_cues.extend(_build_vtt_cues_for_clip(t_speech_start, clip, narration_text=ch.narration))

        if idx > 0:
            transition_times.append(t_ch_start)
        if ch.blueprint_reveal:
            blueprint_times.append(t_ch_start + (0.18 if idx == 0 else 0.08))

        # Resolve sub-shot cut frames inside chapter
        n_shots = len(ch.shots)
        cut_locals = [0]
        for s_i in range(1, n_shots):
            sh = ch.shots[s_i]
            w_off = _find_word_offset(clip, sh.trigger_word, fallback_frac=s_i / float(n_shots))
            loc_f = int(round((pre_s + w_off - 0.15) * FPS))
            # Enforce minimum shot dwell of 24 frames (1.0s)
            loc_f = max(cut_locals[-1] + 24, min(dur_f - 24 * (n_shots - s_i), loc_f))
            cut_locals.append(loc_f)
            transition_times.append((cur_f + loc_f) / float(FPS))
        cut_locals.append(dur_f)
        spans = [(cut_locals[i], cut_locals[i + 1], ch.shots[i]) for i in range(n_shots)]
        chapter_shot_spans.append(spans)

        # Resolve kinetic pill trigger frames
        p_ev = []
        for p_i, pill in enumerate(ch.pills):
            w_off = _find_word_offset(clip, pill.trigger_word, fallback_frac=(p_i + 0.35) / max(1.0, len(ch.pills) + 0.4))
            loc_f = max(14, min(dur_f - 28, int(round((pre_s + w_off) * FPS))))
            pill_times.append((cur_f + loc_f) / float(FPS))
            p_ev.append((loc_f, pill, _render_pill(pill.label, pill.accent)))
        chapter_pill_events.append(p_ev)

        # Resolve live Five-Phase word triggers if enabled
        fp_frames: list[int] = []
        if ch.five_phase_bar:
            for k_i, kw in enumerate(["build", "prove", "break", "defend", "litigate"]):
                w_off = _find_word_offset(clip, kw, fallback_frac=0.35 + k_i * 0.11)
                loc_f = max(12, min(dur_f - 20, int(round((pre_s + w_off) * FPS))))
                fp_frames.append(loc_f)
                pill_times.append((cur_f + loc_f) / float(FPS))
        chapter_five_phase_frames.append(fp_frames)

        cur_f += dur_f

    total_frames = cur_f
    total_duration_s = total_frames / float(FPS)

    # 3. Synthesize & master full stereo audio soundtrack + per-frame 12-band spectrum + WebVTT
    stereo_mix, spec_env = build_story_soundtrack(
        total_duration_s=total_duration_s,
        total_frames=total_frames,
        fps=FPS,
        speech_placements=speech_placements,
        transition_times=transition_times,
        blueprint_times=blueprint_times,
        pill_times=pill_times,
        musical_theme=spec.musical_theme,
    )
    write_webvtt(vtt_cues, vtt_path)

    # 4. Preload images & blueprint counterparts (only for chapters using blueprint_reveal)
    imgs: dict[str, Image.Image] = {}
    bp_imgs: dict[str, Image.Image] = {}
    for ch in spec.chapters:
        for s_i, sh in enumerate(ch.shots):
            if sh.slug not in imgs:
                p = INST_DIR / f"{sh.slug}.webp"
                if not p.exists():
                    raise FileNotFoundError(f"Missing verified AI cover: {p}")
                imgs[sh.slug] = Image.open(p).convert("RGB")
            if ch.blueprint_reveal and s_i == 0 and sh.slug not in bp_imgs:
                bp_imgs[sh.slug] = _make_blueprint_image(imgs[sh.slug])

    # Pre-render static plates, act banners, HUD badges, and Five-Phase bar
    vignette, ret_rgb, ret_alpha = _build_vignette_and_reticle(include_bottom_veil=True)
    x_grid = np.linspace(0.0, 1.0, WIDTH, dtype=np.float32)[None, :]
    y_grid = np.linspace(0.0, 1.0, HEIGHT, dtype=np.float32)[:, None]
    diag_grid = (x_grid * 0.68 + y_grid * 0.32).astype(np.float32)

    lower_thirds = [_render_lower_third_box(ch.kicker, ch.title, ch.subtitle) for ch in spec.chapters]
    act_banners = [_render_act_banner(*ch.act_banner) if ch.act_banner else None for ch in spec.chapters]
    hud_badges = [_render_hud_badge(i + 1, len(spec.chapters)) for i in range(len(spec.chapters))]
    five_phase_assets = _render_five_phase_pills()
    poster_card = _render_lower_third_box(spec.poster_kicker, spec.poster_title, spec.poster_subtitle)

    navy_arr = np.array(NAVY_RGB, dtype=np.float32)[None, None, :]
    cf_ch = 18  # chapter crossfade frames (0.75s)
    cf_sub = 14  # intra-chapter montage crossfade frames (0.58s)

    def _sample_chapter_visual(c_idx: int, loc: int) -> np.ndarray:
        ch = spec.chapters[c_idx]
        spans = chapter_shot_spans[c_idx]
        # Locate active sub-shot
        s_pos = len(spans) - 1
        for i, (f0, f1, _) in enumerate(spans):
            if f0 <= loc < f1:
                s_pos = i
                break
        f0, f1, sh = spans[s_pos]
        s_len = max(1, f1 - f0)
        s_loc = loc - f0
        t_u = s_loc / float(s_len)
        fr = _ken_burns_frame(imgs[sh.slug], t_u, sh.zoom_start, sh.zoom_end, sh.pan_start, sh.pan_end)

        # Diagonal blueprint-to-color reveal wipe on opening 28 frames (~1.17s) of first shot
        if ch.blueprint_reveal and s_pos == 0 and loc < 32:
            bp_fr = _ken_burns_frame(bp_imgs[sh.slug], t_u, sh.zoom_start, sh.zoom_end, sh.pan_start, sh.pan_end)
            wipe_p = max(0.0, (loc - 3) / 27.0)
            fr = _apply_blueprint_wipe(fr, bp_fr, wipe_p, diag_grid)

        # Smooth intra-chapter montage crossfade to next sub-shot
        if s_pos < len(spans) - 1 and loc >= f1 - cf_sub:
            nf0, nf1, nsh = spans[s_pos + 1]
            tail = loc - (f1 - cf_sub)
            alpha = _smoothstep((tail + 0.5) / float(cf_sub))
            nt = tail / float(max(1, nf1 - nf0 + cf_sub))
            nfr = _ken_burns_frame(imgs[nsh.slug], nt, nsh.zoom_start, nsh.zoom_end, nsh.pan_start, nsh.pan_end)
            fr = fr * (1.0 - alpha) + nfr * alpha
        return fr

    maxrate_k = _compute_safe_maxrate_k(total_duration_s, target_mb=6.8)
    crf = 23 if total_duration_s > 64 else 22

    with tempfile.TemporaryDirectory(prefix=f"chu_{spec.name}_") as td:
        wav_path = Path(td) / f"{spec.name}.wav"
        write_wav_stereo(stereo_mix, wav_path)
        proc = _open_ffmpeg_muxer(mp4_path, wav_path, crf=crf, maxrate_k=maxrate_k)
        assert proc.stdin is not None

        poster_saved = False
        try:
            for g in range(total_frames):
                # Locate active chapter
                c_idx = len(spec.chapters) - 1
                for i in range(len(spec.chapters)):
                    if ch_starts_f[i] <= g < ch_starts_f[i] + ch_durs_f[i]:
                        c_idx = i
                        break
                local = g - ch_starts_f[c_idx]
                dur = ch_durs_f[c_idx]
                ch = spec.chapters[c_idx]

                frame = _sample_chapter_visual(c_idx, local)

                # Smooth chapter-to-chapter crossfade
                if c_idx < len(spec.chapters) - 1 and local >= dur - cf_ch:
                    tail = local - (dur - cf_ch)
                    alpha = _smoothstep((tail + 0.5) / float(cf_ch))
                    next_fr = _sample_chapter_visual(c_idx + 1, tail)
                    frame = frame * (1.0 - alpha) + next_fr * alpha

                # Subtle sheen, obsidian vignette & architectural corner brackets
                phase = 2.0 * math.pi * (g / float(FPS * 12))
                frame = _apply_ambient_sheen(frame, phase, x_grid, y_grid)
                frame *= vignette
                frame = frame * (1.0 - ret_alpha * 0.90) + ret_rgb * (ret_alpha * 0.90)

                # Capture crisp poster cleanly from fully illuminated opening architectural frame
                if not poster_saved and g == 36:
                    pf = frame.copy()
                    prgb, pa, ppw, pph = poster_card
                    _blit_patch(pf, prgb, pa, 42, HEIGHT - 42 - pph, opacity=1.0)
                    Image.fromarray(np.clip(pf, 0.0, 255.0).astype(np.uint8), mode="RGB").save(
                        poster_path, format="WEBP", quality=88, method=6
                    )
                    poster_saved = True

                # Animated Act Banner (brief upper-center card at start of Act chapters)
                act_b = act_banners[c_idx]
                if act_b is not None and 2 <= local < 46:
                    argb, aa, aw, ah = act_b
                    if local < 12:
                        aop = _ease_out_cubic((local - 2) / 10.0)
                        ay_off = int(round((1.0 - aop) * 14))
                    elif local >= 34:
                        aop = 1.0 - _smoothstep((local - 34) / 12.0)
                        ay_off = 0
                    else:
                        aop = 1.0
                        ay_off = 0
                    _blit_patch(frame, argb, aa, (WIDTH - aw) // 2, 118 - ay_off, opacity=aop)

                # Slide-in Lower-Third Chapter Plate
                lrgb, la, lpw, lph = lower_thirds[c_idx]
                in_s = 10 if c_idx == 0 else 5
                in_e = in_s + 12
                out_s = dur - cf_ch - 10 if c_idx < len(spec.chapters) - 1 else dur - 24
                out_e = dur - cf_ch if c_idx < len(spec.chapters) - 1 else dur - 10
                if in_s <= local < out_e:
                    if local < in_e:
                        u = _ease_out_cubic((local - in_s) / float(in_e - in_s))
                        op = u
                        dx = int(round((1.0 - u) * -38))
                    elif local >= out_s:
                        op = 1.0 - _smoothstep((local - out_s) / float(max(1, out_e - out_s)))
                        dx = 0
                    else:
                        op = 1.0
                        dx = 0
                    _blit_patch(frame, lrgb, la, 42 + dx, HEIGHT - 42 - lph, opacity=op)

                # Word-Synced Kinetic Telemetry Pills (top-left architectural stack)
                py_cursor = 38
                for trig_f, _, (prgb, pa, ppw, pph) in chapter_pill_events[c_idx]:
                    if trig_f <= local < out_e:
                        if local < trig_f + 9:
                            u = _ease_out_cubic((local - trig_f) / 9.0)
                            pop = u
                            pdx = int(round((1.0 - u) * -26))
                        elif local >= out_s:
                            pop = 1.0 - _smoothstep((local - out_s) / float(max(1, out_e - out_s)))
                            pdx = 0
                        else:
                            pop = 1.0
                            pdx = 0
                        _blit_patch(frame, prgb, pa, 42 + pdx, py_cursor, opacity=pop)
                    py_cursor += pph + 8

                # Live Five-Phase Loop Bar (lights up Build -> Prove -> Break -> Defend -> Litigate!)
                if ch.five_phase_bar and 12 <= local < out_e:
                    fp_trigs = chapter_five_phase_frames[c_idx]
                    base_op = (
                        _ease_out_cubic((local - 12) / 10.0)
                        if local < 22
                        else (1.0 - _smoothstep((local - out_s) / float(max(1, out_e - out_s))) if local >= out_s else 1.0)
                    )
                    total_fp_w = sum(x[4] for x in five_phase_assets) + 10 * (len(five_phase_assets) - 1)
                    fx = (WIDTH - total_fp_w) // 2
                    fy = 40
                    for p_i, (drgb, da, lrgb_p, la_p, pw, ph) in enumerate(five_phase_assets):
                        trig_p = fp_trigs[p_i] if p_i < len(fp_trigs) else 99999
                        if local >= trig_p:
                            lit_u = _ease_out_cubic((local - trig_p) / 7.0)
                            _blit_patch(frame, drgb, da, fx, fy, opacity=base_op * (1.0 - lit_u))
                            _blit_patch(frame, lrgb_p, la_p, fx, fy, opacity=base_op * lit_u)
                        else:
                            _blit_patch(frame, drgb, da, fx, fy, opacity=base_op)
                        fx += pw + 10

                # Top-Right CHU Chapter HUD Badge + Live 12-Band Audio Spectrum
                hrgb, ha, hpw, hph = hud_badges[c_idx]
                hx0 = WIDTH - 42 - hpw
                hy0 = 36
                _blit_patch(frame, hrgb, ha, hx0, hy0, opacity=0.96)
                _draw_spectrum_bars_inplace(frame, hx0 + hpw, hy0, hph, spec_env[g])

                # Smooth Obsidian Fade-In / Fade-Out at Film Endpoints
                fade_io = 16
                if g < fade_io:
                    k = _smoothstep(g / float(fade_io))
                    frame = navy_arr * (1.0 - k) + frame * k
                elif g >= total_frames - fade_io:
                    k = _smoothstep((total_frames - 1 - g) / float(fade_io))
                    frame = navy_arr * (1.0 - k) + frame * k

                # Subtle Bottom Progress Hairline
                _draw_progress_bar_inplace(frame, g / float(max(1, total_frames - 1)))
                proc.stdin.write(np.clip(frame, 0.0, 255.0).astype(np.uint8).tobytes())

            proc.stdin.close()
            stderr = proc.stderr.read().decode("utf-8", errors="replace") if proc.stderr else ""
            if proc.wait() != 0:
                raise RuntimeError(f"ffmpeg failed for {spec.name}: {stderr}")
        finally:
            if proc.stdin and not proc.stdin.closed:
                proc.stdin.close()

    sz = mp4_path.stat().st_size
    if sz > MAX_BYTES:
        raise RuntimeError(f"{mp4_path.name} exceeded 8 MB ceiling: {sz / (1024*1024):.2f} MB")
    return {
        "name": spec.name,
        "mp4": str(mp4_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "poster": str(poster_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "vtt": str(vtt_path.relative_to(REPO_ROOT)).replace("\\", "/"),
        "duration_s": round(total_duration_s, 2),
        "size_mb": round(sz / (1024 * 1024), 2),
        "poster_kb": round(poster_path.stat().st_size / 1024.0, 1),
        "vtt_cues": len(vtt_cues),
        "elapsed_s": round(time.perf_counter() - t0, 1),
    }


def build_story_specs() -> list[StoryFilmSpec]:
    # 1. CAMPUS ARCHITECTURE & ACADEMIC JOURNEY DOCUMENTARY (~78s, 3 Acts, 15 AI covers)
    campus_tour = StoryFilmSpec(
        name="campus-tour",
        musical_theme="campus",
        poster_kicker="CYBERHEAVEN UNIVERSITY // ARCHITECTURAL DOCUMENTARY",
        poster_title="Built for 2031: Inside CyberHeaven University",
        poster_subtitle="Narrated Motion Film  •  Rendered from Verified CHU Architectural Artwork",
        chapters=(
            ChapterSpec(
                shots=(ShotSpec("hero-campus", 1.02, 1.11, (-0.30, 0.08), (0.28, -0.06)),),
                narration=(
                    "Critical infrastructure runs on systems too complex for intuition alone. "
                    "CyberHeaven University is an open-source founding blueprint for cybersecurity engineering, "
                    "back-cast from twenty thirty-one."
                ),
                voice=VOICE_RYAN,
                kicker="CYBERHEAVEN UNIVERSITY // EDITION v1.1",
                title="European Sovereign Cyber Research Campus",
                subtitle="Open-Source Founding Blueprint  •  Math-to-Metal Traceability",
                act_banner=("ACT I", "THE FOUNDING MANDATE"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("OPEN BLUEPRINT // v1.1", "blueprint", "teal"),
                    PillSpec("BACK-CAST FROM 2031", "thirty-one", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("portal-charter", 1.10, 1.02, (0.35, -0.10), (-0.30, 0.10)),),
                narration=(
                    "Instead of treating security as a late elective, every signature project "
                    "turns one continuous wheel: build, prove, break, defend, and litigate."
                ),
                voice=VOICE_SONIA,
                kicker="FOUNDING CHARTER // FIVE-PHASE LOOP",
                title="Build  •  Prove  •  Break  •  Defend  •  Litigate",
                subtitle="Mathematics, Bare-Metal Engineering, Red-Teaming & Law United from Day One",
                five_phase_bar=True,
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("year-1", 1.02, 1.09, (-0.28, 0.12), (0.25, -0.08)),
                    ShotSpec("year-2", 1.09, 1.02, (0.30, -0.10), (-0.28, 0.10), trigger_word="bare-metal"),
                    ShotSpec("year-3", 1.02, 1.09, (-0.25, -0.10), (0.28, 0.10), trigger_word="verified"),
                    ShotSpec("year-4", 1.09, 1.02, (0.28, 0.10), (-0.25, -0.10), trigger_word="Phoenix"),
                ),
                narration=(
                    "Across four undergraduate years and two hundred forty ECTS, students trace security "
                    "from mathematical proofs and bare-metal silicon, through verified operating systems, "
                    "into Project Phoenix."
                ),
                voice=VOICE_RYAN,
                kicker="B.SC. ASCE // YEARS 1 THROUGH 4",
                title="From Discrete Proofs to Project Phoenix",
                subtitle="240 ECTS Across Mathematics, Kernels, Hardware Roots & Adversarial Systems",
                act_banner=("ACT II", "THE FOUR-YEAR CRUCIBLE"),
                pills=(
                    PillSpec("240 ECTS // 4 YEARS", "forty", "amber"),
                    PillSpec("MATH-TO-METAL SPINE", "mathematical", "teal"),
                    PillSpec("PROJECT PHOENIX CAPSTONE", "Phoenix", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("gate-1", 1.02, 1.09, (-0.25, -0.10), (0.25, 0.10)),
                    ShotSpec("gate-2", 1.09, 1.02, (0.30, 0.10), (-0.30, -0.10), trigger_word="algorithms"),
                    ShotSpec("gate-3", 1.02, 1.10, (-0.30, 0.08), (0.30, -0.08), trigger_word="crisis"),
                    ShotSpec("gate-4", 1.09, 1.02, (0.22, -0.10), (-0.22, 0.10), trigger_word="public"),
                ),
                narration=(
                    "Four cumulative Qualifying Gates test mastery under air-gapped pressure — "
                    "from bare-metal algorithms and forty-eight-hour crisis containment "
                    "to a public adversarial defense."
                ),
                voice=VOICE_SONIA,
                kicker="QUALIFYING GATES I–IV // PROGRESSION CRUCIBLES",
                title="Air-Gapped Verification & Oral Defense",
                subtitle="Cumulative High-Stakes Gates Protecting Durable Human Engineering Judgment",
                pills=(
                    PillSpec("4 QUALIFYING GATES", "Qualifying", "amber"),
                    PillSpec("48-HOUR TARTARUS CRISIS", "crisis", "teal"),
                    PillSpec("PUBLIC VIVA VOCE", "public", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("portal-labs", 1.02, 1.11, (-0.34, 0.12), (0.34, -0.12)),),
                narration=(
                    "Beneath the quadrangle sit eight physically isolated HeavenForge laboratories: "
                    "air-gapped cyber ranges, silicon side-channel benches, sovereign compute, "
                    "and a Hague-style moot court."
                ),
                voice=VOICE_RYAN,
                kicker="HEAVENFORGE COMPLEX // 8 SOVEREIGN LABS",
                title="Living Adversary Infrastructure",
                subtitle="Air-Gapped Ranges, Cleanrooms, Anechoic Chambers & Judicial Amphitheater",
                act_banner=("ACT III", "SOVEREIGN INFRASTRUCTURE & TRUST"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("8 SOVEREIGN LABS", "HeavenForge", "teal"),
                    PillSpec("ZONE A HARD AIR-GAP", "air-gapped", "amber"),
                    PillSpec("EU DUAL-USE ICP", "moot", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("portal-assessment", 1.02, 1.10, (-0.30, -0.10), (0.30, 0.10)),
                    ShotSpec("portal-shadow-transcript", 1.10, 1.02, (0.30, 0.10), (-0.30, -0.10), trigger_word="shadow"),
                ),
                narration=(
                    "To defeat unverified shortcuts, Faraday viva chambers pair with an open shadow transcript, "
                    "issuing Ed25519 credentials anyone can verify offline in a browser."
                ),
                voice=VOICE_SONIA,
                kicker="ANTI-LLM INTEGRITY & DUAL SHADOW TRANSCRIPT",
                title="Faraday Vivas & Offline Ed25519 Proofs",
                subtitle="Audited 62.7 Examiner-Hours/Year  •  W3C VCDM 2.0 & Bitstring Revocation",
                pills=(
                    PillSpec("62.7 h/yr VIVA AUDIT", "Faraday", "teal"),
                    PillSpec("W3C VCDM 2.0", "shadow", "amber"),
                    PillSpec("OFFLINE WEBCRYPTO VERIFY", "offline", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("portal-governance", 1.02, 1.10, (-0.32, 0.08), (0.32, -0.08)),
                    ShotSpec("portal-accreditation", 1.10, 1.02, (0.32, -0.08), (-0.32, 0.08), trigger_word="European"),
                ),
                narration=(
                    "Independent academic governance, quarterly living-syllabus updates, and alignment "
                    "with European NVAO and ABET frameworks keep every syllabus transparent and auditable."
                ),
                voice=VOICE_RYAN,
                kicker="GOVERNANCE & STATUTORY QUALITY ASSURANCE",
                title="Transparent Rules & Living Syllabus CI",
                subtitle="<=18% Annual Living Syllabus Over >=82% NVAO-Locked Stable Core",
                pills=(
                    PillSpec("<=18% LIVING SYLLABUS", "living", "teal"),
                    PillSpec("NVAO • ABET • ENISA ECSF", "European", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("hero-campus", 1.10, 1.01, (0.25, -0.08), (0.0, 0.0)),),
                narration=(
                    "CyberHeaven University. Open curriculum. Verifiable mastery — "
                    "engineered for the defenders of tomorrow."
                ),
                voice=VOICE_SONIA,
                kicker="CYBERHEAVEN UNIVERSITY // OPEN CAMPUS",
                title="Open Curriculum. Verifiable Mastery.",
                subtitle="115 Open Courses, Interactive Assessments & Public Offline Verification",
                pills=(
                    PillSpec("115 OPEN COURSES", "curriculum", "teal"),
                    PillSpec("OPEN CAMPUS LIVE", "mastery", "amber"),
                ),
            ),
        ),
    )

    # 2. HEAVENFORGE 8-FACILITY SOVEREIGN LABS DOCUMENTARY (~72s, 2 Acts, 9 AI covers)
    heavenforge_tour = StoryFilmSpec(
        name="heavenforge-tour",
        musical_theme="heavenforge",
        poster_kicker="HEAVENFORGE COMPLEX // 8 SOVEREIGN LABORATORIES",
        poster_title="Beneath the Surface: Living Adversary Infrastructure",
        poster_subtitle="Narrated Architectural Showcase  •  All Eight HeavenForge Facilities",
        chapters=(
            ChapterSpec(
                shots=(ShotSpec("portal-labs", 1.02, 1.11, (-0.35, 0.12), (0.35, -0.12)),),
                narration=(
                    "Real resilience cannot be learned in disposable cloud sandboxes. "
                    "Welcome beneath the campus to HeavenForge — eight physically isolated sovereign laboratories."
                ),
                voice=VOICE_RYAN,
                kicker="HEAVENFORGE COMPLEX // SUBTERRANEAN OVERVIEW",
                title="Eight Dedicated Sovereign Laboratories",
                subtitle="Hard Air-Gaps, Hardware Kill-Switches & EU Dual-Use Compliance",
                act_banner=("HEAVENFORGE", "LIVING ADVERSARY INFRASTRUCTURE"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("8 ISOLATED FACILITIES", "eight", "amber"),
                    PillSpec("REG. (EU) 2021/821 ICP", "sovereign", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-tartarus", 1.11, 1.02, (0.38, -0.12), (-0.34, 0.12)),),
                narration=(
                    "Lab one: Tartarus. Over two thousand bare-metal cores, hardware BGP pods, "
                    "and physical kill-switches for live adversarial exercises."
                ),
                voice=VOICE_RYAN,
                kicker="FACILITY 01 / 08 // ZONE A HARD AIR-GAP",
                title="Tartarus Tier-4 Cyber Range",
                subtitle=">2,000 Bare-Metal Cores, Synthetic Critical Twins & Instant Snapshot Rollback",
                act_banner=("ZONE A", "HARD AIR-GAPPED CONTAINMENT"),
                pills=(
                    PillSpec(">2,000 BARE-METAL CORES", "thousand", "teal"),
                    PillSpec("PHYSICAL KILL-SWITCHES", "kill-switches", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-silicon", 1.02, 1.11, (-0.36, 0.14), (0.36, -0.14)),),
                narration=(
                    "Lab two: Silicon and Photonics. Power side-channel benches, laser fault injection, "
                    "and FPGA hardware roots of trust."
                ),
                voice=VOICE_SONIA,
                kicker="FACILITY 02 / 08 // HARDWARE ASSURANCE",
                title="Silicon / Photonics & Side-Channel Lab",
                subtitle="SPA/DPA Power Analysis, EMFI/Laser Glitching & CHERI/PQC FPGAs",
                pills=(
                    PillSpec("DPA / EMFI / LASER LFI", "laser", "amber"),
                    PillSpec("CHERI & PQC FPGAS", "FPGA", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-ot-ics", 1.11, 1.02, (0.35, 0.14), (-0.35, -0.14)),),
                narration=(
                    "Lab three: the OT and Mobility Micro-Twin. An IEC sixty-two-four-forty-three "
                    "electrical substation, automotive CAN bench, and shielded drone cage."
                ),
                voice=VOICE_RYAN,
                kicker="FACILITY 03 / 08 // CYBER-PHYSICAL TWIN",
                title="OT/ICS & Autonomous Mobility Micro-Twin",
                subtitle="Purdue L0–L3.5 Substation, Segregated SIS, ISO 26262 CAN & Drone Cage",
                pills=(
                    PillSpec("IEC 62443 SUBSTATION", "substation", "teal"),
                    PillSpec("ISOLATED SIS & DRONE CAGE", "drone", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-rf-orbital", 1.02, 1.11, (-0.35, -0.14), (0.35, 0.14)),),
                narration=(
                    "Lab four: RF and Orbital Telemetry. A Faraday anechoic chamber, private 5G and 6G "
                    "standalone core, and licensed CubeSat ground station."
                ),
                voice=VOICE_SONIA,
                kicker="FACILITY 04 / 08 // SPECTRUM & SPACE",
                title="RF / 5G–6G & Orbital Ground Station",
                subtitle="Faraday Anechoic Chamber, SDR Benches & Rooftop CubeSat Uplink",
                pills=(
                    PillSpec("FARADAY ANECHOIC CHAMBER", "Faraday", "teal"),
                    PillSpec("5G/6G SA & CUBESAT", "CubeSat", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-prometheus", 1.11, 1.02, (0.36, -0.10), (-0.36, 0.10)),),
                narration=(
                    "Lab five: Prometheus. Confidential GPU compute powering autonomous fuzzers "
                    "and Cyber Reasoning Systems under full human oversight."
                ),
                voice=VOICE_RYAN,
                kicker="FACILITY 05 / 08 // ZONE B SOVEREIGN COMPUTE",
                title="Prometheus Sovereign AI & Fuzzing Cluster",
                subtitle="On-Prem Intel TDX / AMD SEV-SNP & Confidential H200 / B200 GPU Nodes",
                act_banner=("ZONE B", "SOVEREIGN COMPUTE, PROOF & LAW"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("TDX / SEV-SNP / GPU-CC", "Confidential", "teal"),
                    PillSpec("AUTONOMOUS CRS AGENTS", "Reasoning", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-aegis", 1.02, 1.11, (-0.36, 0.10), (0.36, -0.10)),),
                narration=(
                    "Lab six: Aegis Commons. A humane twenty-four-seven enterprise SOC training defenders "
                    "against DORA, CRA, and national reporting clocks."
                ),
                voice=VOICE_SONIA,
                kicker="FACILITY 06 / 08 // LIVE OPERATIONS",
                title="Aegis Commons 24/7 Live Enterprise SOC",
                subtitle=">=7h Sleep-Protected Shifts & Statutory DORA / Cbw / CRA Simulators",
                pills=(
                    PillSpec("24/7 HUMANE SHIFT SOC", "humane", "teal"),
                    PillSpec("DORA • CRA • NL CBW", "DORA", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-foundry", 1.11, 1.02, (0.34, 0.12), (-0.34, -0.12)),),
                narration=(
                    "Lab seven: the Formal Foundry. Air-gapped HSM vaults, hermetic Nix builds "
                    "targeting SLSA one-point-two, and parallel proof servers."
                ),
                voice=VOICE_RYAN,
                kicker="FACILITY 07 / 08 // PROVENANCE & FORMAL PROOFS",
                title="Formal Verification & SLSA v1.2 Foundry",
                subtitle="Air-Gapped HSM Vaults, Hermetic Nix Builders & Rocq 9.3 / Lean 4 / Verus",
                pills=(
                    PillSpec("SLSA v1.2 BUILD L3 / SRC L4", "SLSA", "amber"),
                    PillSpec("ROCQ • LEAN 4 • VERUS", "proof", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("lab-moot-court", 1.02, 1.10, (-0.28, -0.10), (0.28, 0.10)),),
                narration=(
                    "And lab eight: the Hague-Style Moot Court — where engineers defend forensic evidence "
                    "under judicial cross-examination. Eight vaults. One sovereign standard."
                ),
                voice=VOICE_SONIA,
                kicker="FACILITY 08 / 08 // JUDICIAL & CRISIS COMMAND",
                title="Hague-Style Moot Court & Crisis War Room",
                subtitle="Evidentiary Admissibility, CRA / AI Act Litigation & Executive Crisis Drills",
                pills=(
                    PillSpec("BERKELEY PROTOCOL EVIDENCE", "forensic", "teal"),
                    PillSpec("EIGHT VAULTS // ONE STANDARD", "standard", "amber"),
                ),
            ),
        ),
    )

    # 3. ACADEMIC PROGRAMS & SIX M.SC. FRONTIERS DOCUMENTARY (~62s, 3 Acts, 10 AI covers)
    programs_overview = StoryFilmSpec(
        name="programs-overview",
        musical_theme="programs",
        poster_kicker="CYBERHEAVEN UNIVERSITY // ACADEMIC PATHWAYS",
        poster_title="Four Pathways, Six Frontiers",
        poster_subtitle="Narrated Curriculum Documentary  •  B.Sc. ASCE  •  M.Sc. FCAD  •  4+1  •  EAC",
        chapters=(
            ChapterSpec(
                shots=(ShotSpec("program-bsc", 1.02, 1.11, (-0.34, 0.10), (0.34, -0.10)),),
                narration=(
                    "CyberHeaven University offers four audited academic pathways. "
                    "It begins with the four-year Bachelor of Science in Adversarial Systems and Cybersecurity Engineering — "
                    "two hundred forty ECTS anchored by four Qualifying Gates."
                ),
                voice=VOICE_RYAN,
                kicker="UNDERGRADUATE DEGREE // 240 ECTS • 120 US CH",
                title="B.Sc. Adversarial Systems & Cybersecurity Engineering",
                subtitle="4 Years  •  47 Core & Forge Units  •  Four Cumulative Qualifying Gates",
                act_banner=("ACT I", "CORE DEGREE ARCHITECTURE"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("B.SC. ASCE // 240 ECTS", "Bachelor", "amber"),
                    PillSpec("4 QUALIFYING GATES", "Qualifying", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(ShotSpec("program-msc", 1.11, 1.02, (0.34, -0.10), (-0.34, 0.10)),),
                narration=(
                    "Building on that core, the two-year Master of Science in Frontier Cybersecurity "
                    "and Autonomous Defense opens into six thirty-ECTS research tracks."
                ),
                voice=VOICE_SONIA,
                kicker="GRADUATE DEGREE // 120 ECTS • 60 US CH",
                title="M.Sc. Frontier Cybersecurity & Autonomous Defense",
                subtitle="Universal Core, Cross-Track Seminars, Residency, Thesis & Six Frontier Tracks",
                pills=(
                    PillSpec("M.SC. FCAD // 120 ECTS", "Master", "teal"),
                    PillSpec("6 × 30 ECTS TRACKS", "thirty", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("track-a-ai-crs", 1.02, 1.11, (-0.35, -0.10), (0.32, 0.10)),
                    ShotSpec("track-b-pqc-pets", 1.11, 1.02, (0.35, 0.10), (-0.32, -0.10), trigger_word="Track B"),
                ),
                narration=(
                    "Track A engineers autonomous AI defense and Cyber Reasoning Systems. "
                    "Track B hardens post-quantum lattice cryptography, zero-knowledge proofs, "
                    "and privacy technologies."
                ),
                voice=VOICE_RYAN,
                kicker="M.SC. FCAD // TRACKS A & B",
                title="Autonomous AI Defense & Post-Quantum Crypto",
                subtitle="Multi-Agent CRS, Symbolic Fuzzing, Lattice PQC, MPC & Zero-Knowledge",
                act_banner=("ACT II", "SIX FRONTIER RESEARCH TRACKS"),
                pills=(
                    PillSpec("TRACK A // AI & CRS", "autonomous", "teal"),
                    PillSpec("TRACK B // PQC & PETS", "Track B", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("track-c-silicon-cps", 1.02, 1.11, (-0.35, 0.10), (0.35, -0.10)),
                    ShotSpec("track-d-formal-os", 1.11, 1.02, (0.35, -0.10), (-0.35, 0.10), trigger_word="Track D"),
                ),
                narration=(
                    "Track C secures silicon, power grids, and orbital networks. "
                    "Track D builds machine-checked microkernels, verified compilers, "
                    "and proof-carrying Rust."
                ),
                voice=VOICE_SONIA,
                kicker="M.SC. FCAD // TRACKS C & D",
                title="Silicon, Space & Machine-Checked Systems",
                subtitle="Optical Glitching, CHERI/6G Space, seL4 Verification & RefinedRust 2 / Verus",
                pills=(
                    PillSpec("TRACK C // SILICON & SPACE", "silicon", "amber"),
                    PillSpec("TRACK D // FORMAL OS", "Track D", "teal"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("track-e-offensive-cti", 1.02, 1.11, (-0.35, -0.10), (0.35, 0.10)),
                    ShotSpec("track-f-policy-risk", 1.11, 1.02, (0.35, 0.10), (-0.35, -0.10), trigger_word="Track F"),
                ),
                narration=(
                    "Track E advances responsible vulnerability research, threat attribution, and supply-chain defense. "
                    "Track F commands comparative cyber law, insurance economics, and crisis leadership."
                ),
                voice=VOICE_RYAN,
                kicker="M.SC. FCAD // TRACKS E & F",
                title="Offensive Research, Supply Chain & Cyber Law",
                subtitle="Firmware & Kernel VR, SLSA v1.2, Sanctions, C2PA Provenance & AI Act Audit",
                pills=(
                    PillSpec("TRACK E // OFFENSIVE & CTI", "vulnerability", "teal"),
                    PillSpec("TRACK F // LAW & CRISIS", "Track F", "amber"),
                ),
            ),
            ChapterSpec(
                shots=(
                    ShotSpec("program-honors-4plus1", 1.02, 1.11, (-0.30, 0.10), (0.30, -0.10)),
                    ShotSpec("program-eac", 1.11, 1.02, (0.30, -0.10), (-0.30, 0.10), trigger_word="sixteen"),
                ),
                narration=(
                    "Top performers at Gate Two unlock the five-year integrated Honors fast-track "
                    "with three hundred distinct ECTS, while hardware specialists may add the sixteen-ECTS "
                    "ABET EAC Physics dual-track. Four pathways. Six frontiers. Open to the world."
                ),
                voice=VOICE_SONIA,
                kicker="ACCELERATED HONORS & ENGINEERING DUAL-TRACK",
                title="4+1 Integrated Honors & ABET EAC Physics",
                subtitle="300 Distinct ECTS (Gate II >=85%)  •  +16 ECTS Mechanics, EM & Photonics",
                act_banner=("ACT III", "HONORS & DUAL ACCREDITATION"),
                blueprint_reveal=True,
                pills=(
                    PillSpec("4+1 HONORS // 300 ECTS", "Honors", "amber"),
                    PillSpec("ABET EAC // +16 ECTS", "sixteen", "teal"),
                    PillSpec("OPEN TO THE WORLD", "world", "amber"),
                ),
            ),
        ),
    )

    return [campus_tour, heavenforge_tour, programs_overview]


def _run_one(name: str) -> dict:
    if name == "hero-loop":
        return render_hero_loop()
    for sp in build_story_specs():
        if sp.name == name:
            return render_story_film(sp)
    raise ValueError(f"Unknown film name: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Render CHU dynamic storytelling films + audio + WebVTT + posters")
    parser.add_argument("--only", nargs="*", help="Subset of film names to render")
    parser.add_argument("--workers", type=int, default=4, help="Parallel render workers (default: 4)")
    args = parser.parse_args()

    all_names = ["hero-loop", "campus-tour", "heavenforge-tour", "programs-overview"]
    targets = [n for n in all_names if not args.only or n in set(args.only)]
    if not targets:
        print(f"No matching film targets for {args.only}", file=sys.stderr)
        return 2

    t_start = time.perf_counter()
    results = []
    if args.workers <= 1 or len(targets) == 1:
        for nm in targets:
            res = _run_one(nm)
            results.append(res)
            print(
                f"[rendered] {res['mp4']} ({res['duration_s']}s, {res['size_mb']} MB) + "
                f"{res['poster']} ({res['poster_kb']} KB)"
                + (f" + {res['vtt']} ({res['vtt_cues']} cues)" if res["vtt"] else "")
                + f" in {res['elapsed_s']}s",
                flush=True,
            )
    else:
        with ProcessPoolExecutor(max_workers=min(args.workers, len(targets))) as pool:
            futs = {pool.submit(_run_one, nm): nm for nm in targets}
            for fut in as_completed(futs):
                res = fut.result()
                results.append(res)
                print(
                    f"[rendered] {res['mp4']} ({res['duration_s']}s, {res['size_mb']} MB) + "
                    f"{res['poster']} ({res['poster_kb']} KB)"
                    + (f" + {res['vtt']} ({res['vtt_cues']} cues)" if res["vtt"] else "")
                    + f" in {res['elapsed_s']}s",
                    flush=True,
                )

    print(f"All {len(results)} CHU audio+storytelling films rendered in {time.perf_counter() - t_start:.1f}s.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
