"""Extreme Value Theory (EVT) Peaks-Over-Threshold GPD tail-risk fitter (STA-311).

Fits a Generalized Pareto Distribution (scipy.stats.genpareto) to cyber-loss exceedances
above a high threshold u, computes 1-in-T-year VaR and Expected Shortfall (ES), runs KS
goodness-of-fit validation, and contrasts against naive Gaussian tail risk.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class EvtTailFit:
    """Fitted Peaks-Over-Threshold Generalized Pareto tail model."""

    threshold_u: float
    n_total: int
    n_exceedances: int
    exceedance_prob: float
    shape_xi: float
    scale_beta: float
    ks_statistic: float
    ks_pvalue: float
    return_period_years: float
    annual_event_rate: float
    var_return_level: float
    expected_shortfall: float


@dataclass(frozen=True)
class GaussianBenchmark:
    """Naive Normal-distribution tail-risk benchmark for EVT contrast."""

    mean: float
    std: float
    var_return_level: float
    expected_shortfall: float


def mean_excess_profile(
    losses: Sequence[float] | np.ndarray,
    quantiles: Sequence[float] = (0.50, 0.65, 0.75, 0.85, 0.90, 0.95),
) -> list[tuple[float, float, int]]:
    """Compute empirical mean excess e(u) = E[X - u | X > u] across candidate thresholds."""
    arr = np.asarray(losses, dtype=float)
    out: list[tuple[float, float, int]] = []
    for q in quantiles:
        u = float(np.quantile(arr, q))
        exc = arr[arr > u] - u
        if len(exc) > 0:
            out.append((u, float(np.mean(exc)), int(len(exc))))
    return out


def gpd_var_es_from_params(
    threshold_u: float,
    exceedance_prob: float,
    shape_xi: float,
    scale_beta: float,
    tail_prob: float,
) -> tuple[float, float]:
    """Closed-form POT VaR and Expected Shortfall at exceedance probability tail_prob = 1 - p."""
    if not (0.0 < tail_prob < exceedance_prob):
        raise ValueError("tail_prob must lie strictly in (0, exceedance_prob)")
    if scale_beta <= 0.0:
        raise ValueError("scale_beta must be positive")
    ratio = exceedance_prob / tail_prob
    if abs(shape_xi) < 1e-8:
        var_val = threshold_u + scale_beta * math.log(ratio)
        es_val = var_val + scale_beta
        return var_val, es_val
    var_val = threshold_u + (scale_beta / shape_xi) * (ratio**shape_xi - 1.0)
    if shape_xi >= 1.0:
        es_val = float("inf")
    else:
        es_val = (var_val + scale_beta - shape_xi * threshold_u) / (1.0 - shape_xi)
    return var_val, es_val


def fit_pot_gpd(
    losses: Sequence[float] | np.ndarray,
    threshold_quantile: float = 0.90,
    return_period_years: float = 100.0,
    annual_event_rate: float = 10.0,
) -> EvtTailFit:
    """Fit GPD via MLE (floc=0) to exceedances above threshold_quantile and compute VaR & ES."""
    arr = np.asarray(losses, dtype=float)
    if len(arr) < 50:
        raise ValueError("Need at least 50 loss observations for POT GPD fitting")
    if not (0.5 <= threshold_quantile < 0.995):
        raise ValueError("threshold_quantile must lie in [0.5, 0.995)")
    u = float(np.quantile(arr, threshold_quantile))
    exceedances = arr[arr > u] - u
    n_exc = len(exceedances)
    if n_exc < 20:
        raise ValueError("Insufficient exceedances above threshold for stable GPD fit")

    shape_hat, _loc, scale_hat = stats.genpareto.fit(exceedances, floc=0.0)
    ks_res = stats.kstest(exceedances, "genpareto", args=(shape_hat, 0.0, scale_hat))

    zeta_u = n_exc / len(arr)
    # 1-in-T-year tail probability per single loss event: 1 / (T * lambda_annual)
    tail_prob = 1.0 / (return_period_years * annual_event_rate)
    var_val, es_val = gpd_var_es_from_params(
        threshold_u=u,
        exceedance_prob=zeta_u,
        shape_xi=float(shape_hat),
        scale_beta=float(scale_hat),
        tail_prob=tail_prob,
    )
    return EvtTailFit(
        threshold_u=u,
        n_total=len(arr),
        n_exceedances=n_exc,
        exceedance_prob=zeta_u,
        shape_xi=float(shape_hat),
        scale_beta=float(scale_hat),
        ks_statistic=float(ks_res.statistic),
        ks_pvalue=float(ks_res.pvalue),
        return_period_years=return_period_years,
        annual_event_rate=annual_event_rate,
        var_return_level=var_val,
        expected_shortfall=es_val,
    )


def gaussian_var_es(
    losses: Sequence[float] | np.ndarray,
    return_period_years: float = 100.0,
    annual_event_rate: float = 10.0,
) -> GaussianBenchmark:
    """Compute naive Normal-distribution VaR and ES at the same 1-in-T-year tail probability."""
    arr = np.asarray(losses, dtype=float)
    mu = float(np.mean(arr))
    sigma = float(np.std(arr, ddof=1))
    tail_prob = 1.0 / (return_period_years * annual_event_rate)
    z = float(stats.norm.isf(tail_prob))
    var_val = mu + sigma * z
    es_val = mu + sigma * (float(stats.norm.pdf(z)) / tail_prob)
    return GaussianBenchmark(
        mean=mu,
        std=sigma,
        var_return_level=var_val,
        expected_shortfall=es_val,
    )


def simulate_heavy_tail_losses(
    n_samples: int = 10_000,
    shape_xi: float = 0.35,
    scale_beta: float = 250_000.0,
    loc: float = 100_000.0,
    seed: int = 2031,
) -> np.ndarray:
    """Generate synthetic heavy-tailed cyber-incident losses drawn from GPD(xi, loc, beta)."""
    rng = np.random.default_rng(seed)
    return stats.genpareto.rvs(c=shape_xi, loc=loc, scale=scale_beta, size=n_samples, random_state=rng)
