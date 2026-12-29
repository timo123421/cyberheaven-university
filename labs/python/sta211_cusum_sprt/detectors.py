"""Sequential change-point detection (CUSUM + Wald SPRT) with BH-FDR control (STA-211).

Detects low-and-slow stealth beacons in synthetic host telemetry streams while
controlling the multi-host False Discovery Rate via Benjamini-Hochberg step-up testing.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class CusumResult:
    """Output of Page's upper one-sided CUSUM detector."""

    statistics: np.ndarray
    alarm_indices: list[int]
    first_alarm: int | None
    max_statistic: float


@dataclass(frozen=True)
class SprtResult:
    """Output of Wald's Sequential Probability Ratio Test."""

    decision: str  # "ACCEPT_H1", "ACCEPT_H0", or "CONTINUE"
    stopping_index: int | None
    final_llr: float
    upper_bound: float
    lower_bound: float
    llr_trajectory: np.ndarray


@dataclass(frozen=True)
class BhFdrResult:
    """Output of Benjamini-Hochberg step-up False Discovery Rate control."""

    q_level: float
    rejected_indices: list[int]
    adjusted_q_values: np.ndarray


def page_cusum_gaussian(
    observations: Sequence[float] | np.ndarray,
    mu0: float,
    mu1: float,
    sigma: float,
    threshold_h: float,
) -> CusumResult:
    """Run Page's one-sided CUSUM for an upward shift mu0 -> mu1 (> mu0) in N(mu, sigma^2)."""
    if mu1 <= mu0 or sigma <= 0.0 or threshold_h <= 0.0:
        raise ValueError("Require mu1 > mu0, sigma > 0, and threshold_h > 0")
    x = np.asarray(observations, dtype=float)
    drift = (mu1 - mu0) / (2.0 * sigma)
    stat = np.zeros(len(x), dtype=float)
    alarms: list[int] = []
    s_cur = 0.0
    for i, val in enumerate(x):
        z = (val - mu0) / sigma
        s_cur = max(0.0, s_cur + z - drift)
        stat[i] = s_cur
        if s_cur >= threshold_h:
            alarms.append(i)
    return CusumResult(
        statistics=stat,
        alarm_indices=alarms,
        first_alarm=alarms[0] if alarms else None,
        max_statistic=float(np.max(stat)) if len(stat) > 0 else 0.0,
    )


def wald_sprt_bernoulli(
    observations: Sequence[int] | np.ndarray,
    p0: float,
    p1: float,
    alpha: float = 0.01,
    beta: float = 0.01,
) -> SprtResult:
    """Wald SPRT for Bernoulli beacon-hit stream H0: p=p0 vs H1: p=p1."""
    if not (0.0 < p0 < p1 < 1.0):
        raise ValueError("Require 0 < p0 < p1 < 1")
    if not (0.0 < alpha < 0.5 and 0.0 < beta < 0.5):
        raise ValueError("Require 0 < alpha, beta < 0.5")
    upper = math.log((1.0 - beta) / alpha)
    lower = math.log(beta / (1.0 - alpha))
    inc_one = math.log(p1 / p0)
    inc_zero = math.log((1.0 - p1) / (1.0 - p0))

    x = np.asarray(observations, dtype=int)
    traj = np.zeros(len(x), dtype=float)
    llr = 0.0
    decision = "CONTINUE"
    stop_idx: int | None = None
    for i, obs in enumerate(x):
        llr += inc_one if obs == 1 else inc_zero
        traj[i] = llr
        if stop_idx is None:
            if llr >= upper:
                decision = "ACCEPT_H1"
                stop_idx = i
            elif llr <= lower:
                decision = "ACCEPT_H0"
                stop_idx = i
    return SprtResult(
        decision=decision,
        stopping_index=stop_idx,
        final_llr=float(traj[stop_idx] if stop_idx is not None else llr),
        upper_bound=upper,
        lower_bound=lower,
        llr_trajectory=traj,
    )


def wald_sprt_gaussian(
    observations: Sequence[float] | np.ndarray,
    mu0: float,
    mu1: float,
    sigma: float,
    alpha: float = 0.01,
    beta: float = 0.01,
) -> SprtResult:
    """Wald SPRT for Gaussian stream H0: N(mu0, sigma^2) vs H1: N(mu1, sigma^2)."""
    if mu1 == mu0 or sigma <= 0.0:
        raise ValueError("Require mu1 != mu0 and sigma > 0")
    upper = math.log((1.0 - beta) / alpha)
    lower = math.log(beta / (1.0 - alpha))
    x = np.asarray(observations, dtype=float)
    delta = mu1 - mu0
    mid = 0.5 * (mu0 + mu1)
    scale = delta / (sigma * sigma)

    traj = np.zeros(len(x), dtype=float)
    llr = 0.0
    decision = "CONTINUE"
    stop_idx: int | None = None
    for i, val in enumerate(x):
        llr += scale * (val - mid)
        traj[i] = llr
        if stop_idx is None:
            if llr >= upper:
                decision = "ACCEPT_H1"
                stop_idx = i
            elif llr <= lower:
                decision = "ACCEPT_H0"
                stop_idx = i
    return SprtResult(
        decision=decision,
        stopping_index=stop_idx,
        final_llr=float(traj[stop_idx] if stop_idx is not None else llr),
        upper_bound=upper,
        lower_bound=lower,
        llr_trajectory=traj,
    )


def benjamini_hochberg(p_values: Sequence[float] | np.ndarray, q_level: float = 0.05) -> BhFdrResult:
    """Benjamini-Hochberg (1995) step-up FDR control returning rejected indices and q-values."""
    p = np.asarray(p_values, dtype=float)
    m = len(p)
    if m == 0:
        return BhFdrResult(q_level=q_level, rejected_indices=[], adjusted_q_values=np.array([]))
    if np.any((p < 0.0) | (p > 1.0)):
        raise ValueError("All p-values must lie in [0, 1]")
    order = np.argsort(p)
    p_sorted = p[order]
    ranks = np.arange(1, m + 1, dtype=float)

    # Step-up monotonicity enforcement from right to left.
    q_sorted = np.minimum(1.0, (m / ranks) * p_sorted)
    for i in range(m - 2, -1, -1):
        q_sorted[i] = min(q_sorted[i], q_sorted[i + 1])

    q_adj = np.empty(m, dtype=float)
    q_adj[order] = q_sorted

    passing = np.where(p_sorted <= (ranks / m) * q_level)[0]
    if len(passing) == 0:
        rejected: list[int] = []
    else:
        k_max = int(passing[-1])
        rejected = sorted(int(idx) for idx in order[: k_max + 1])
    return BhFdrResult(q_level=q_level, rejected_indices=rejected, adjusted_q_values=q_adj)


def simulate_stealth_beacon_stream(
    n_steps: int = 400,
    changepoint: int = 180,
    mu0: float = 0.0,
    delta_mu: float = 0.8,
    sigma: float = 1.0,
    seed: int = 42,
) -> np.ndarray:
    """Synthesize noisy host telemetry with a low-and-slow mean shift starting at changepoint."""
    rng = np.random.default_rng(seed)
    stream = rng.normal(mu0, sigma, size=n_steps)
    if 0 <= changepoint < n_steps:
        stream[changepoint:] += delta_mu
    return stream


def simulate_fleet_beacon_hunt(
    n_hosts: int = 200,
    n_compromised: int = 10,
    n_windows: int = 200,
    p0: float = 0.02,
    p1: float = 0.12,
    q_fdr: float = 0.05,
    seed: int = 123,
) -> dict[str, object]:
    """Run multi-host Bernoulli beacon hunting with Wald SPRT + Benjamini-Hochberg FDR control."""
    rng = np.random.default_rng(seed)
    compromised_set = set(range(n_compromised))
    p_values = np.zeros(n_hosts, dtype=float)
    sprt_flags: list[int] = []

    for h in range(n_hosts):
        rate = p1 if h in compromised_set else p0
        hits = rng.binomial(1, rate, size=n_windows)
        res = wald_sprt_bernoulli(hits, p0=p0, p1=p1, alpha=0.01, beta=0.01)
        if res.decision == "ACCEPT_H1":
            sprt_flags.append(h)
        k_obs = int(np.sum(hits))
        # Exact upper-tail binomial p-value under H0: Bin(n_windows, p0)
        p_values[h] = float(stats.binom.sf(k_obs - 1, n_windows, p0))

    bh = benjamini_hochberg(p_values, q_level=q_fdr)
    rejected = set(bh.rejected_indices)
    tp = len(rejected & compromised_set)
    fp = len(rejected - compromised_set)
    empirical_fdr = fp / len(rejected) if rejected else 0.0
    recall = tp / n_compromised if n_compromised > 0 else 1.0
    return {
        "compromised_hosts": sorted(compromised_set),
        "bh_rejected": bh.rejected_indices,
        "sprt_flagged": sprt_flags,
        "true_positives": tp,
        "false_positives": fp,
        "empirical_fdr": empirical_fdr,
        "recall": recall,
        "adjusted_q_values": bh.adjusted_q_values,
    }
