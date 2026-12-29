"""Constant-time vs. early-exit byte-comparison timing-leak demonstrator (SEC-221).

Educational scope: strictly in-memory toy byte comparators illustrating why early-exit
string/MAC equality leaks prefix length via Welch's t-test (dudect methodology), whereas
branchless XOR accumulation and hmac.compare_digest eliminate secret-dependent control flow.
"""
from __future__ import annotations

import hmac
import time
from dataclasses import dataclass
from typing import Callable, Sequence

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class WelchTimingResult:
    """Result of a dudect-style Welch two-sample unequal-variance t-test."""

    t_stat: float
    p_value: float
    mean_a_ns: float
    mean_b_ns: float
    std_a_ns: float
    std_b_ns: float
    n_a: int
    n_b: int
    threshold_t: float
    leakage_detected: bool


def early_exit_compare(a: bytes, b: bytes, per_byte_work: int = 8) -> bool:
    """Intentionally leaky naive byte comparison returning immediately on first mismatch.

    per_byte_work performs harmless deterministic integer mixing per compared byte so the
    early-exit branch timing delta remains cleanly observable above OS timer jitter.
    """
    if len(a) != len(b):
        return False
    sink = 0
    for x, y in zip(a, b):
        for r in range(per_byte_work):
            sink ^= (x + r) * 131 + y
        if x != y:
            return False
    return sink >= -1  # Always True when all bytes matched


def branchless_xor_compare(a: bytes, b: bytes) -> bool:
    """Constant-control-flow byte comparison accumulating bitwise XOR differences."""
    if len(a) != len(b):
        return False
    diff = 0
    for x, y in zip(a, b):
        diff |= x ^ y
    return diff == 0


def hmac_compare_digest_safe(a: bytes, b: bytes) -> bool:
    """Production constant-time comparison backed by CPython's hmac.compare_digest."""
    return hmac.compare_digest(a, b)


def _crop_upper_outliers(samples: np.ndarray, keep_quantile: float) -> np.ndarray:
    """Discard extreme OS-scheduling interrupt spikes above keep_quantile (dudect convention)."""
    if not (0.5 <= keep_quantile <= 1.0):
        raise ValueError("keep_quantile must lie in [0.5, 1.0]")
    if keep_quantile == 1.0 or len(samples) < 10:
        return samples
    cutoff = float(np.quantile(samples, keep_quantile))
    trimmed = samples[samples <= cutoff]
    return trimmed if len(trimmed) >= 5 else samples


def welch_t_test(
    class_a_ns: Sequence[float] | np.ndarray,
    class_b_ns: Sequence[float] | np.ndarray,
    threshold_t: float = 4.5,
    keep_quantile: float = 0.95,
) -> WelchTimingResult:
    """Run Welch's unequal-variance two-sample t-test (|t| > 4.5 indicates leakage)."""
    a = _crop_upper_outliers(np.asarray(class_a_ns, dtype=float), keep_quantile)
    b = _crop_upper_outliers(np.asarray(class_b_ns, dtype=float), keep_quantile)
    if len(a) < 5 or len(b) < 5:
        raise ValueError("Need at least 5 samples per class")

    std_a = float(np.std(a, ddof=1))
    std_b = float(np.std(b, ddof=1))
    mean_a = float(np.mean(a))
    mean_b = float(np.mean(b))

    if std_a == 0.0 and std_b == 0.0:
        t_val = 0.0 if mean_a == mean_b else float("inf")
        p_val = 1.0 if mean_a == mean_b else 0.0
    else:
        res = stats.ttest_ind(a, b, equal_var=False)
        t_val = float(res.statistic)
        p_val = float(res.pvalue)

    return WelchTimingResult(
        t_stat=t_val,
        p_value=p_val,
        mean_a_ns=mean_a,
        mean_b_ns=mean_b,
        std_a_ns=std_a,
        std_b_ns=std_b,
        n_a=len(a),
        n_b=len(b),
        threshold_t=threshold_t,
        leakage_detected=bool(abs(t_val) > threshold_t),
    )


def measure_timing_leakage(
    comparator: Callable[[bytes, bytes], bool],
    secret: bytes,
    n_samples_per_class: int = 1200,
    inner_repeats: int = 8,
    threshold_t: float = 4.5,
    seed: int = 2031,
) -> WelchTimingResult:
    """Measure randomized interleaved timing between byte-0 mismatch (A) and last-byte mismatch (B)."""
    if len(secret) < 2:
        raise ValueError("secret must be at least 2 bytes long")
    # Class A: mismatches at byte 0; Class B: matches all bytes except the final byte.
    cand_a = bytes([secret[0] ^ 0xFF]) + secret[1:]
    cand_b = secret[:-1] + bytes([secret[-1] ^ 0xFF])

    rng = np.random.default_rng(seed)
    schedule = np.concatenate(
        [np.zeros(n_samples_per_class, dtype=int), np.ones(n_samples_per_class, dtype=int)]
    )
    rng.shuffle(schedule)

    # Brief warm-up to stabilize Python bytecode / CPU caches before sampling.
    for _ in range(100):
        comparator(secret, cand_a)
        comparator(secret, cand_b)

    times_a: list[float] = []
    times_b: list[float] = []
    perf = time.perf_counter_ns
    for cls in schedule:
        cand = cand_a if cls == 0 else cand_b
        t0 = perf()
        for _ in range(inner_repeats):
            comparator(secret, cand)
        elapsed = (perf() - t0) / inner_repeats
        if cls == 0:
            times_a.append(elapsed)
        else:
            times_b.append(elapsed)

    return welch_t_test(times_a, times_b, threshold_t=threshold_t)
