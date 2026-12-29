#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Cinematic Narration & Score Audio Engine
=======================================================================
Synthesizes broadcast-mastered stereo 48 kHz audio soundtracks for CHU
architectural motion films:
  1. Dual neural documentary narration (`en-GB-RyanNeural` & `en-GB-SoniaNeural`)
     via `edge-tts` with exact `WordBoundary` millisecond timestamps.
  2. Original modal dark-academia ambient score (warm detuned analog pads,
     velvety sub-bass pedal, crystalline stereo-delayed glass arpeggios) with
     automatic sidechain speech ducking.
  3. Subtle architectural foley (transition glass-air swells, blueprint scan
     chimes, Act sub-drops) aligned to visual cuts.
  4. Synchronized WebVTT closed captions (`.vtt`) and per-video-frame 12-band
     audio-reactive spectrum envelopes for subtle HUD telemetry animation.
  5. Seamless 14.0-second cross-wrapped ambient loop bed for `hero-loop.mp4`.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
import hashlib
import math
from pathlib import Path
import subprocess
import tempfile
import wave

import edge_tts
import imageio_ffmpeg
import numpy as np
from scipy import signal

SR = 48000  # 48 kHz broadcast stereo

VOICE_RYAN = "en-GB-RyanNeural"
VOICE_SONIA = "en-GB-SoniaNeural"


@dataclass(frozen=True)
class WordTiming:
    start_s: float
    end_s: float
    text: str


@dataclass(frozen=True)
class SpeechClip:
    audio_mono: np.ndarray  # float32 @ 48 kHz
    duration_s: float
    words: tuple[WordTiming, ...]


def _decode_mp3_to_mono_f32(mp3_path: Path) -> np.ndarray:
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    cmd = [
        ff,
        "-loglevel",
        "error",
        "-i",
        str(mp3_path),
        "-f",
        "f32le",
        "-acodec",
        "pcm_f32le",
        "-ar",
        str(SR),
        "-ac",
        "1",
        "-",
    ]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def _trim_silence(x: np.ndarray, thresh: float = 0.006, pad_s: float = 0.04) -> tuple[np.ndarray, float]:
    """Trim leading/trailing digital silence; return (trimmed, leading_trim_s)."""
    idx = np.flatnonzero(np.abs(x) > thresh)
    if len(idx) == 0:
        return x, 0.0
    pad = int(pad_s * SR)
    i0 = max(0, int(idx[0]) - pad)
    i1 = min(len(x), int(idx[-1]) + pad)
    return x[i0:i1].copy(), i0 / float(SR)


def _master_voice(mono: np.ndarray) -> np.ndarray:
    """Broadcast vocal chain: 85 Hz HPF + gentle 3 kHz clarity + soft leveling."""
    if len(mono) < 64:
        return mono
    # 1. Clean high-pass at 85 Hz
    sos_hp = signal.butter(3, 85.0 / (SR * 0.5), btype="highpass", output="sos")
    y = signal.sosfilt(sos_hp, mono).astype(np.float32)

    # 2. Gentle broadcast presence lift around 2.8 kHz (+2.0 dB via band add)
    sos_pres = signal.butter(2, [2100.0 / (SR * 0.5), 4400.0 / (SR * 0.5)], btype="bandpass", output="sos")
    y = y + 0.22 * signal.sosfilt(sos_pres, y).astype(np.float32)

    # 3. Gentle soft-knee compression for even documentary intelligibility
    env_win = max(1, int(0.030 * SR))
    rms = np.sqrt(np.convolve(y * y, np.ones(env_win, dtype=np.float32) / env_win, mode="same") + 1e-8)
    target = 0.16
    gain = np.where(rms > target, (target / rms) ** 0.52, 1.0).astype(np.float32)
    # Smooth gain
    sm_win = max(1, int(0.045 * SR))
    gain = np.convolve(gain, np.ones(sm_win, dtype=np.float32) / sm_win, mode="same")
    y = y * gain

    # Normalize to consistent broadcast speech RMS (~ -15.5 dBFS)
    cur_rms = float(np.sqrt(np.mean(y * y) + 1e-9))
    if cur_rms > 1e-5:
        y *= 0.165 / cur_rms
    y = np.tanh(y * 1.15) / 1.15
    return y.astype(np.float32)


def _voice_to_stereo_hall(mono: np.ndarray) -> np.ndarray:
    """Place centered mono voice into subtle dark-wood architectural room."""
    n = len(mono)
    out = np.zeros((n, 2), dtype=np.float32)
    out[:, 0] = mono
    out[:, 1] = mono
    # Subtle early reflections (17ms L, 27ms R, 41ms L, 59ms R) low-passed at 3.2 kHz
    sos_lp = signal.butter(2, 3200.0 / (SR * 0.5), btype="lowpass", output="sos")
    wet = signal.sosfilt(sos_lp, mono).astype(np.float32)
    taps = [(0.017, 0.055, 0), (0.027, 0.050, 1), (0.041, 0.032, 0), (0.059, 0.026, 1)]
    for delay_s, amp, ch in taps:
        d = int(delay_s * SR)
        if d < n:
            out[d:, ch] += wet[: n - d] * amp
    return out


async def _synth_edge_tts_async(text: str, voice: str, rate: str, cache_dir: Path) -> SpeechClip:
    cache_dir.mkdir(parents=True, exist_ok=True)
    key = hashlib.sha256(f"{voice}|{rate}|{text}".encode("utf-8")).hexdigest()[:16]
    mp3_path = cache_dir / f"tts_{key}.mp3"
    meta_path = cache_dir / f"tts_{key}.words.txt"

    words_raw: list[tuple[float, float, str]] = []
    if mp3_path.exists() and meta_path.exists():
        for line in meta_path.read_text(encoding="utf-8").splitlines():
            if not line.strip():
                continue
            s_str, d_str, w = line.split("\t", 2)
            words_raw.append((float(s_str), float(d_str), w))
    else:
        comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
        with open(mp3_path, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    words_raw.append((chunk["offset"] / 1e7, chunk["duration"] / 1e7, chunk["text"]))
        meta_path.write_text(
            "\n".join(f"{s:.4f}\t{d:.4f}\t{w}" for s, d, w in words_raw),
            encoding="utf-8",
        )

    mono_raw = _decode_mp3_to_mono_f32(mp3_path)
    mono_trim, trim_lead = _trim_silence(mono_raw)
    mono_master = _master_voice(mono_trim)
    dur_s = len(mono_master) / float(SR)

    words: list[WordTiming] = []
    for s, d, w in words_raw:
        ws = max(0.0, s - trim_lead)
        we = min(dur_s, max(ws + 0.05, s + d - trim_lead))
        words.append(WordTiming(start_s=ws, end_s=we, text=w))
    return SpeechClip(audio_mono=mono_master, duration_s=dur_s, words=tuple(words))


def synthesize_narration_batch(
    items: list[tuple[str, str, str]],
    cache_dir: Path,
) -> list[SpeechClip]:
    """Synthesize a list of (text, voice, rate) clips using edge-tts with local caching."""

    async def _run() -> list[SpeechClip]:
        out: list[SpeechClip] = []
        for text, voice, rate in items:
            out.append(await _synth_edge_tts_async(text, voice, rate, cache_dir))
        return out

    return asyncio.run(_run())


def _midi_to_hz(m: float) -> float:
    return 440.0 * (2.0 ** ((m - 69.0) / 12.0))


def _render_analog_pad_chord(n_samples: int, midi_notes: list[int], phase_seed: int = 0) -> np.ndarray:
    """Lush band-limited stereo detuned analog synth pad chord."""
    t = np.arange(n_samples, dtype=np.float64) / SR
    left = np.zeros(n_samples, dtype=np.float64)
    right = np.zeros(n_samples, dtype=np.float64)
    rng = np.random.default_rng(phase_seed)
    # Warm additive harmonics (1st..6th) with gentle detune spread
    for note in midi_notes:
        f0 = _midi_to_hz(note)
        for detune_cents, pan_l, pan_r in [(-4.2, 0.85, 0.35), (0.0, 0.65, 0.65), (+4.5, 0.35, 0.85)]:
            f = f0 * (2.0 ** (detune_cents / 1200.0))
            voice = np.zeros(n_samples, dtype=np.float64)
            for h in range(1, 7):
                if f * h > 4200.0:
                    break
                ph = rng.uniform(0.0, 2.0 * math.pi)
                amp = (1.0 / (h ** 1.55)) * (1.0 if h % 2 == 1 else 0.72)
                voice += amp * np.sin(2.0 * math.pi * f * h * t + ph)
            left += voice * pan_l
            right += voice * pan_r
    norm = max(1.0, len(midi_notes) * 3.2)
    stereo = np.stack([left / norm, right / norm], axis=1).astype(np.float32)
    # Low-pass warmth filter with breathing LFO
    sos = signal.butter(4, 980.0 / (SR * 0.5), btype="lowpass", output="sos")
    stereo[:, 0] = signal.sosfilt(sos, stereo[:, 0])
    stereo[:, 1] = signal.sosfilt(sos, stereo[:, 1])
    # Subtle slow organic swell
    lfo = (0.86 + 0.14 * np.sin(2.0 * math.pi * 0.14 * t + phase_seed)).astype(np.float32)
    stereo *= lfo[:, None]
    return stereo


def _render_ambient_score(
    duration_s: float,
    root_midi: int,
    chords_offsets: list[list[int]],
    arp_offsets: list[int],
    chord_sec: float = 6.0,
    tempo_bpm: float = 78.0,
    seed: int = 42,
    seamless: bool = False,
) -> np.ndarray:
    """Compose a stereo dark-academia cyber-architectural ambient score."""
    extra_s = 2.4 if seamless else 0.0
    total_s = duration_s + extra_s
    n = int(round(total_s * SR))
    pad_buf = np.zeros((n, 2), dtype=np.float32)
    sub_buf = np.zeros((n, 2), dtype=np.float32)
    arp_buf = np.zeros((n, 2), dtype=np.float32)

    # 1. Evolving modal chord progression pads with smooth 1.8s crossfades
    cf_n = int(1.8 * SR)
    pos = 0
    c_idx = 0
    while pos < n:
        seg_n = min(n - pos, int(round(chord_sec * SR)) + cf_n)
        offsets = chords_offsets[c_idx % len(chords_offsets)]
        notes = [root_midi + o for o in offsets]
        chord = _render_analog_pad_chord(seg_n, notes, phase_seed=seed + c_idx * 17)

        # Smooth fade-in and fade-out envelope for seamless chord glue
        env = np.ones(seg_n, dtype=np.float32)
        fi = min(cf_n, seg_n // 2)
        if fi > 0:
            ramp = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, fi, dtype=np.float32))
            env[:fi] *= ramp
            env[-fi:] *= ramp[::-1]
        pad_buf[pos : pos + seg_n] += chord * env[:, None]

        # Deep velvety sub-bass pedal on chord root (-12 semitones)
        sub_f = _midi_to_hz(root_midi + offsets[0] - 12)
        tt = np.arange(seg_n, dtype=np.float64) / SR
        sub_w = (np.sin(2.0 * math.pi * sub_f * tt) + 0.16 * np.sin(4.0 * math.pi * sub_f * tt)).astype(np.float32)
        sub_w *= env * 0.28
        sub_buf[pos : pos + seg_n, 0] += sub_w
        sub_buf[pos : pos + seg_n, 1] += sub_w

        pos += int(round(chord_sec * SR))
        c_idx += 1

    # 2. Crystalline glass arpeggio plucks (delicate suspended intervals + stereo delay)
    step_s = 60.0 / tempo_bpm / 2.0  # eighth-note pulse
    n_steps = int(total_s / step_s)
    rng = np.random.default_rng(seed + 999)
    pattern = [0, 2, 4, 3, 5, 2, 1, 4]
    for k in range(n_steps):
        # Leave delicate breathing spaces so it feels thoughtful, never busy
        if k % 8 in (3, 7) and rng.random() < 0.55:
            continue
        t_hit = k * step_s
        i0 = int(t_hit * SR)
        chord_i = int(t_hit / chord_sec) % len(chords_offsets)
        base_off = chords_offsets[chord_i][0]
        note_m = root_midi + 12 + base_off + arp_offsets[pattern[k % len(pattern)] % len(arp_offsets)]
        f = _midi_to_hz(note_m)
        pluck_n = min(n - i0, int(1.35 * SR))
        if pluck_n < 128:
            continue
        tt = np.arange(pluck_n, dtype=np.float64) / SR
        # Felt-glass FM pluck: warm fundamental + gentle 2x/3x metallic bell overtone
        env_p = (1.0 - np.exp(-tt / 0.008)) * np.exp(-tt / 0.42)
        mod = 0.25 * np.exp(-tt / 0.09) * np.sin(2.0 * math.pi * (f * 3.0) * tt)
        sig = (np.sin(2.0 * math.pi * f * tt + mod) + 0.22 * np.exp(-tt / 0.18) * np.sin(4.0 * math.pi * f * tt))
        sig = (sig * env_p * 0.095).astype(np.float32)
        pan = 0.5 + 0.32 * math.sin(k * 0.9)
        arp_buf[i0 : i0 + pluck_n, 0] += sig * (1.0 - pan * 0.5)
        arp_buf[i0 : i0 + pluck_n, 1] += sig * (0.5 + pan * 0.5)

    # Stereo ping-pong feedback delay on glass arpeggio (375ms L / 500ms R)
    d_l = int(0.375 * SR)
    d_r = int(0.500 * SR)
    wet_arp = arp_buf.copy()
    for _ in range(3):
        fb = np.zeros_like(wet_arp)
        if d_l < n:
            fb[d_l:, 0] = wet_arp[: n - d_l, 1] * 0.42
        if d_r < n:
            fb[d_r:, 1] = wet_arp[: n - d_r, 0] * 0.38
        sos_d = signal.butter(2, 2400.0 / (SR * 0.5), btype="lowpass", output="sos")
        fb[:, 0] = signal.sosfilt(sos_d, fb[:, 0])
        fb[:, 1] = signal.sosfilt(sos_d, fb[:, 1])
        wet_arp += fb

    mix = pad_buf * 0.36 + sub_buf * 0.44 + wet_arp * 0.52

    if seamless:
        # Cross-wrap trailing tail smoothly onto opening so loop boundary has ZERO seam/click!
        target_n = int(round(duration_s * SR))
        ov = min(n - target_n, int(2.2 * SR))
        body = mix[:target_n].copy()
        tail = mix[target_n : target_n + ov]
        ramp = 0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, ov, dtype=np.float32))
        body[:ov] = body[:ov] * ramp[:, None] + tail * (1.0 - ramp[:, None])
        return body

    # Gentle 0.9s musical fade-in and 1.8s graceful outro decay
    fi = min(int(0.9 * SR), n // 4)
    fo = min(int(1.8 * SR), n // 3)
    mix[:fi] *= (0.5 - 0.5 * np.cos(np.linspace(0.0, math.pi, fi, dtype=np.float32)))[:, None]
    mix[-fo:] *= (0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, fo, dtype=np.float32)))[:, None]
    return mix


def _add_foley_whoosh(buf: np.ndarray, t_center_s: float, strength: float = 0.16, seed: int = 1) -> None:
    """Subtle dark architectural glass-air swell at scene transitions."""
    dur = 0.85
    n_w = int(dur * SR)
    i0 = int(round((t_center_s - dur * 0.5) * SR))
    if i0 + n_w <= 0 or i0 >= len(buf):
        return
    rng = np.random.default_rng(seed)
    noise = rng.standard_normal(n_w).astype(np.float32)
    sos = signal.butter(3, [280.0 / (SR * 0.5), 1450.0 / (SR * 0.5)], btype="bandpass", output="sos")
    f_noise = signal.sosfilt(sos, noise).astype(np.float32)
    f_noise /= max(1e-5, float(np.std(f_noise)))
    env = (0.5 - 0.5 * np.cos(np.linspace(0.0, 2.0 * math.pi, n_w, dtype=np.float32))) ** 1.4
    # Add faint crystalline harmonic chime at center
    tt = np.arange(n_w, dtype=np.float64) / SR
    chime = (np.sin(2.0 * math.pi * 587.33 * tt) + 0.5 * np.sin(2.0 * math.pi * 880.0 * tt)).astype(np.float32)
    w = (f_noise * 0.08 + chime * 0.025) * env * strength

    src0 = max(0, -i0)
    dst0 = max(0, i0)
    cnt = min(n_w - src0, len(buf) - dst0)
    if cnt > 0:
        buf[dst0 : dst0 + cnt, 0] += w[src0 : src0 + cnt] * 0.92
        buf[dst0 : dst0 + cnt, 1] += w[src0 : src0 + cnt] * 1.08


def _add_blueprint_sweep(buf: np.ndarray, t_start_s: float, dur_s: float = 1.15) -> None:
    """Crisp futuristic drafting scanline harmonic shimmer + subtle sub-impact."""
    n_w = int(dur_s * SR)
    i0 = int(round(t_start_s * SR))
    if i0 + n_w <= 0 or i0 >= len(buf):
        return
    tt = np.arange(n_w, dtype=np.float64) / SR
    # Smooth rising-then-settling sine sweep + warm low resonance
    freq_t = 440.0 + 720.0 * np.sin(math.pi * tt / dur_s)
    phase = 2.0 * math.pi * np.cumsum(freq_t) / SR
    env = np.sin(math.pi * tt / dur_s) ** 1.3
    shimmer = np.sin(phase) * env * 0.032

    # Subtle sub-drop impact at t=0.05s
    sub_f = 92.0 * np.exp(-tt / 0.38) + 38.0
    sub_ph = 2.0 * math.pi * np.cumsum(sub_f) / SR
    sub_env = (1.0 - np.exp(-tt / 0.02)) * np.exp(-tt / 0.45)
    boom = np.sin(sub_ph) * sub_env * 0.14

    sig = (shimmer + boom).astype(np.float32)
    src0 = max(0, -i0)
    dst0 = max(0, i0)
    cnt = min(n_w - src0, len(buf) - dst0)
    if cnt > 0:
        buf[dst0 : dst0 + cnt, 0] += sig[src0 : src0 + cnt]
        buf[dst0 : dst0 + cnt, 1] += sig[src0 : src0 + cnt]


def _add_pill_tick(buf: np.ndarray, t_s: float) -> None:
    """Ultra-delicate crystalline UI telemetry tick when a keyword callout pill appears."""
    dur = 0.14
    n_w = int(dur * SR)
    i0 = int(round(t_s * SR))
    if i0 < 0 or i0 + n_w > len(buf):
        return
    tt = np.arange(n_w, dtype=np.float64) / SR
    env = (1.0 - np.exp(-tt / 0.003)) * np.exp(-tt / 0.038)
    tick = (np.sin(2.0 * math.pi * 1174.66 * tt) + 0.35 * np.sin(2.0 * math.pi * 1760.0 * tt)) * env * 0.036
    tick = tick.astype(np.float32)
    buf[i0 : i0 + n_w, 0] += tick * 0.85
    buf[i0 : i0 + n_w, 1] += tick * 1.15


def _compute_sidechain_duck(voice_mono: np.ndarray, duck_db: float = -9.5) -> np.ndarray:
    """Smooth attack/release envelope ducking the music bed whenever narrator speaks."""
    n = len(voice_mono)
    # Fast RMS detector (50ms window)
    win = int(0.050 * SR)
    rms = np.sqrt(np.convolve(voice_mono * voice_mono, np.ones(win, dtype=np.float32) / win, mode="same") + 1e-10)
    # Soft speech activity detector in [0, 1]
    activity = np.clip((rms - 0.012) / 0.035, 0.0, 1.0)
    # Asymmetric smoothing (60ms attack, 360ms release) via downsampled envelope for speed
    hop = 240  # 5ms steps
    act_ds = activity[::hop]
    env_ds = np.zeros_like(act_ds)
    a_att = 1.0 - math.exp(-0.005 / 0.055)
    a_rel = 1.0 - math.exp(-0.005 / 0.380)
    cur = 0.0
    for i, v in enumerate(act_ds):
        coef = a_att if v > cur else a_rel
        cur += coef * (float(v) - cur)
        env_ds[i] = cur
    # Upsample back to SR
    env = np.interp(np.arange(n, dtype=np.float32), np.arange(len(env_ds), dtype=np.float32) * hop, env_ds)
    min_gain = 10.0 ** (duck_db / 20.0)
    return (1.0 - (1.0 - min_gain) * env).astype(np.float32)


def compute_spectrum_envelopes(stereo: np.ndarray, total_frames: int, fps: int = 24, n_bars: int = 12) -> np.ndarray:
    """Compute subtle per-video-frame 12-band visual spectrum bars in [0, 1]."""
    mono = 0.5 * (stereo[:, 0] + stereo[:, 1])
    out = np.zeros((total_frames, n_bars), dtype=np.float32)
    win_n = 2048
    hann = np.hanning(win_n).astype(np.float32)
    freqs = np.fft.rfftfreq(win_n, d=1.0 / SR)
    edges = np.geomspace(70.0, 5200.0, n_bars + 1)

    for f in range(total_frames):
        center = int((f + 0.5) * SR / fps)
        i0 = max(0, center - win_n // 2)
        seg = mono[i0 : i0 + win_n]
        if len(seg) < win_n:
            seg = np.pad(seg, (0, win_n - len(seg)))
        mag = np.abs(np.fft.rfft(seg * hann)) / (win_n * 0.25)
        for b in range(n_bars):
            mask = (freqs >= edges[b]) & (freqs < edges[b + 1])
            if np.any(mask):
                val = float(np.sqrt(np.mean(mag[mask] ** 2)))
                out[f, b] = min(1.0, math.log1p(val * 18.0) / 1.85)
    # Temporal smoothing across frames so bars dance gracefully
    for f in range(1, total_frames):
        out[f] = 0.55 * out[f] + 0.45 * out[f - 1]
    return out


def write_wav_stereo(stereo: np.ndarray, wav_path: Path) -> None:
    """Broadcast-limit stereo float32 mix (-1.5 dBFS peak) and write 16-bit PCM WAV."""
    # Gentle soft limiter guaranteeing zero harsh clipping
    limited = np.tanh(stereo * 1.12) / 1.12
    peak = float(np.max(np.abs(limited)) + 1e-9)
    if peak > 0.86:
        limited = limited * (0.86 / peak)
    pcm = np.clip(limited * 32767.0, -32768.0, 32767.0).astype(np.int16)
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(wav_path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())


def _fmt_vtt_time(sec: float) -> str:
    sec = max(0.0, sec)
    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = sec % 60.0
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def write_webvtt(cues: list[tuple[float, float, str]], vtt_path: Path) -> None:
    """Write clean W3C WebVTT closed caption track."""
    lines = ["WEBVTT", ""]
    for idx, (t0, t1, text) in enumerate(cues, start=1):
        lines.append(str(idx))
        lines.append(f"{_fmt_vtt_time(t0)} --> {_fmt_vtt_time(t1)}")
        lines.append(text.strip())
        lines.append("")
    vtt_path.write_text("\n".join(lines), encoding="utf-8")


def build_hero_ambient_audio(duration_s: float) -> tuple[np.ndarray, np.ndarray]:
    """Build a seamless 14s D-minor architectural ambient soundscape for hero-loop."""
    # D minor 9 -> Bb maj7 -> C add9 -> D minor 9 (looping smoothly!)
    score = _render_ambient_score(
        duration_s=duration_s,
        root_midi=50,  # D3
        chords_offsets=[
            [0, 3, 7, 14],   # Dm9
            [-4, 0, 3, 10],  # Bb maj7
            [-2, 2, 5, 12],  # C sus/add9
        ],
        arp_offsets=[0, 3, 7, 10, 14, 15],
        chord_sec=duration_s / 3.0,
        tempo_bpm=72.0,
        seed=2031,
        seamless=True,
    )
    score *= 0.72  # tasteful refined ambient volume
    return score, np.zeros((int(round(duration_s * 24)), 12), dtype=np.float32)


def build_story_soundtrack(
    total_duration_s: float,
    total_frames: int,
    fps: int,
    speech_placements: list[tuple[float, SpeechClip]],
    transition_times: list[float],
    blueprint_times: list[float],
    pill_times: list[float],
    musical_theme: str,
) -> tuple[np.ndarray, np.ndarray]:
    """Assemble full narrated + sidechain-ducked score + foley stereo soundtrack."""
    n = int(round(total_duration_s * SR))

    themes = {
        # Campus Tour: D minor noble academic architecture (Dm9 -> Bb -> F -> C -> Gm -> A7sus4)
        "campus": dict(
            root_midi=50,
            chords_offsets=[[0, 3, 7, 14], [-4, 0, 3, 10], [3, 7, 10, 15], [-2, 2, 7, 14], [5, 8, 12, 17], [-5, 0, 2, 7]],
            arp_offsets=[0, 3, 7, 10, 14, 19],
            chord_sec=7.5,
            tempo_bpm=76.0,
            seed=1101,
        ),
        # HeavenForge: C minor deeper subterranean tension (Cm9 -> Ab maj7 -> Fm9 -> G sus4)
        "heavenforge": dict(
            root_midi=48,
            chords_offsets=[[0, 3, 7, 14], [-4, 0, 3, 11], [5, 8, 12, 19], [-5, 0, 2, 7]],
            arp_offsets=[0, 3, 7, 12, 14, 15],
            chord_sec=7.0,
            tempo_bpm=82.0,
            seed=2202,
        ),
        # Programs Overview: E minor crisp forward-looking clarity (Em9 -> C maj7 -> D add9 -> Bm7)
        "programs": dict(
            root_midi=52,
            chords_offsets=[[0, 3, 7, 14], [-4, 0, 3, 11], [-2, 2, 5, 14], [-5, -2, 2, 10]],
            arp_offsets=[0, 3, 7, 10, 14, 19],
            chord_sec=6.8,
            tempo_bpm=80.0,
            seed=3303,
        ),
    }
    cfg = themes[musical_theme]
    score = _render_ambient_score(duration_s=total_duration_s, seamless=False, **cfg)
    if len(score) < n:
        score = np.pad(score, ((0, n - len(score)), (0, 0)))
    else:
        score = score[:n]

    # Place all speech clips cleanly on exact narrative timeline
    voice_mono_sum = np.zeros(n, dtype=np.float32)
    voice_stereo = np.zeros((n, 2), dtype=np.float32)
    for t_start, clip in speech_placements:
        i0 = int(round(t_start * SR))
        st = _voice_to_stereo_hall(clip.audio_mono)
        cnt = min(len(st), n - i0)
        if i0 >= 0 and cnt > 0:
            voice_mono_sum[i0 : i0 + cnt] += clip.audio_mono[:cnt]
            voice_stereo[i0 : i0 + cnt] += st[:cnt]

    # Automatic broadcast sidechain ducking on musical score
    duck = _compute_sidechain_duck(voice_mono_sum, duck_db=-9.5)
    mix = score * (duck[:, None] * 0.82) + voice_stereo * 1.06

    # Layer subtle architectural foley & telemetry cues
    for idx, t_tr in enumerate(transition_times):
        _add_foley_whoosh(mix, t_tr, strength=0.22, seed=500 + idx)
    for t_bp in blueprint_times:
        _add_blueprint_sweep(mix, t_bp, dur_s=1.15)
    for t_p in pill_times:
        _add_pill_tick(mix, t_p)

    # Smooth closing fade-out over final 1.2s
    fo = min(int(1.2 * SR), n // 5)
    mix[-fo:] *= (0.5 + 0.5 * np.cos(np.linspace(0.0, math.pi, fo, dtype=np.float32)))[:, None]

    spec_env = compute_spectrum_envelopes(mix, total_frames=total_frames, fps=fps, n_bars=12)
    return mix, spec_env
