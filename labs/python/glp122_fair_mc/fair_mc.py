"""FAIR Monte Carlo Loss Exceedance Curve (LEC) simulator (GLP-122).

Models aggregate annual cyber risk via a compound Poisson-LogNormal process aligned with
Open FAIR (TEF x Vulnerability = LEF; Primary + Secondary Loss Magnitude) and Hubbard &
Seiersen calibrated 90% confidence intervals.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

import numpy as np

# Normal 95th percentile z_{0.95} for symmetric 90% confidence intervals [5%, 95%].
Z_95 = 1.6448536269514722


@dataclass(frozen=True)
class FairScenario:
    """Parameterized FAIR cyber-risk scenario."""

    name: str
    tef_per_year: float
    vulnerability: float
    primary_mu: float
    primary_sigma: float
    secondary_prob: float = 0.0
    secondary_mu: float = 0.0
    secondary_sigma: float = 0.5

    @property
    def lef(self) -> float:
        return self.tef_per_year * self.vulnerability

    def __post_init__(self) -> None:
        if self.tef_per_year < 0.0:
            raise ValueError("tef_per_year must be non-negative")
        if not (0.0 <= self.vulnerability <= 1.0):
            raise ValueError("vulnerability must lie in [0, 1]")
        if self.primary_sigma <= 0.0 or self.secondary_sigma <= 0.0:
            raise ValueError("LogNormal sigma values must be positive")
        if not (0.0 <= self.secondary_prob <= 1.0):
            raise ValueError("secondary_prob must lie in [0, 1]")


@dataclass(frozen=True)
class FairSimulationResult:
    """Aggregate annual loss distribution and Loss Exceedance Curve summary."""

    scenario_name: str
    n_trials: int
    annual_losses: np.ndarray
    ale: float
    std_dev: float
    median_loss: float
    var_90: float
    var_95: float
    var_99: float
    es_95: float
    prob_any_loss: float
    lec_thresholds: np.ndarray
    lec_probabilities: np.ndarray


@dataclass(frozen=True)
class ControlComparison:
    """Quantitative Return on Security Investment (ROSI) comparison between two scenarios."""

    baseline_ale: float
    mitigated_ale: float
    annual_risk_reduction: float
    annual_control_cost: float
    net_expected_benefit: float
    rosi: float
    var_95_reduction: float


def lognormal_params_from_90ci(low_90: float, high_90: float) -> tuple[float, float]:
    """Convert calibrated 90% confidence interval [p05, p95] into LogNormal (mu, sigma)."""
    if low_90 <= 0.0 or high_90 <= low_90:
        raise ValueError("Require 0 < low_90 < high_90")
    ln_low = math.log(low_90)
    ln_high = math.log(high_90)
    mu = 0.5 * (ln_low + ln_high)
    sigma = (ln_high - ln_low) / (2.0 * Z_95)
    return mu, sigma


def analytical_compound_moments(scenario: FairScenario) -> tuple[float, float]:
    """Exact theoretical mean and variance of the compound Poisson-LogNormal annual loss."""
    lam = scenario.lef
    m1_p = math.exp(scenario.primary_mu + 0.5 * scenario.primary_sigma**2)
    m2_p = math.exp(2.0 * scenario.primary_mu + 2.0 * scenario.primary_sigma**2)

    p_sec = scenario.secondary_prob
    if p_sec > 0.0:
        m1_s = math.exp(scenario.secondary_mu + 0.5 * scenario.secondary_sigma**2)
        m2_s = math.exp(2.0 * scenario.secondary_mu + 2.0 * scenario.secondary_sigma**2)
        mean_single = m1_p + p_sec * m1_s
        # Primary and secondary loss magnitudes per event are independent
        second_moment_single = m2_p + 2.0 * p_sec * m1_p * m1_s + p_sec * m2_s
    else:
        mean_single = m1_p
        second_moment_single = m2_p

    # Compound Poisson identities: E[L] = lam * E[X], Var(L) = lam * E[X^2]
    return lam * mean_single, lam * second_moment_single


def simulate_fair_lec(
    scenario: FairScenario,
    n_trials: int = 50_000,
    thresholds: Sequence[float] | None = None,
    seed: int = 2031,
) -> FairSimulationResult:
    """Run vectorized compound Poisson-LogNormal Monte Carlo simulation and build LEC."""
    if n_trials <= 0:
        raise ValueError("n_trials must be positive")
    rng = np.random.default_rng(seed)
    counts = rng.poisson(scenario.lef, size=n_trials)
    total_events = int(np.sum(counts))

    annual = np.zeros(n_trials, dtype=float)
    if total_events > 0:
        primary_losses = rng.lognormal(scenario.primary_mu, scenario.primary_sigma, size=total_events)
        if scenario.secondary_prob > 0.0:
            sec_triggers = rng.random(total_events) < scenario.secondary_prob
            sec_losses = rng.lognormal(scenario.secondary_mu, scenario.secondary_sigma, size=total_events)
            event_losses = primary_losses + np.where(sec_triggers, sec_losses, 0.0)
        else:
            event_losses = primary_losses

        # Vectorized segment sum via reduceat over trials with count > 0
        nonzero_trials = np.nonzero(counts)[0]
        offsets = np.cumsum(counts[nonzero_trials])
        starts = np.empty_like(offsets)
        starts[0] = 0
        starts[1:] = offsets[:-1]
        annual[nonzero_trials] = np.add.reduceat(event_losses, starts)

    ale = float(np.mean(annual))
    std_dev = float(np.std(annual, ddof=1)) if n_trials > 1 else 0.0
    median_loss = float(np.median(annual))
    var_90, var_95, var_99 = [float(x) for x in np.quantile(annual, [0.90, 0.95, 0.99])]
    tail_95 = annual[annual >= var_95]
    es_95 = float(np.mean(tail_95)) if len(tail_95) > 0 else var_95
    prob_any = float(np.mean(annual > 0.0))

    if thresholds is None:
        max_t = max(var_99 * 1.25, 1.0)
        lec_x = np.linspace(0.0, max_t, 50)
    else:
        lec_x = np.asarray(thresholds, dtype=float)
    lec_p = np.array([float(np.mean(annual > t)) for t in lec_x], dtype=float)

    return FairSimulationResult(
        scenario_name=scenario.name,
        n_trials=n_trials,
        annual_losses=annual,
        ale=ale,
        std_dev=std_dev,
        median_loss=median_loss,
        var_90=var_90,
        var_95=var_95,
        var_99=var_99,
        es_95=es_95,
        prob_any_loss=prob_any,
        lec_thresholds=lec_x,
        lec_probabilities=lec_p,
    )


def compare_control_investment(
    baseline: FairScenario,
    mitigated: FairScenario,
    annual_control_cost: float,
    n_trials: int = 50_000,
    seed: int = 2031,
) -> ControlComparison:
    """Evaluate expected risk reduction and ROSI for a candidate security control."""
    if annual_control_cost <= 0.0:
        raise ValueError("annual_control_cost must be positive")
    res_base = simulate_fair_lec(baseline, n_trials=n_trials, seed=seed)
    res_mit = simulate_fair_lec(mitigated, n_trials=n_trials, seed=seed + 1)
    reduction = res_base.ale - res_mit.ale
    net_benefit = reduction - annual_control_cost
    rosi = net_benefit / annual_control_cost
    return ControlComparison(
        baseline_ale=res_base.ale,
        mitigated_ale=res_mit.ale,
        annual_risk_reduction=reduction,
        annual_control_cost=annual_control_cost,
        net_expected_benefit=net_benefit,
        rosi=rosi,
        var_95_reduction=res_base.var_95 - res_mit.var_95,
    )
