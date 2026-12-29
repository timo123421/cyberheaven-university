"""Pytest suite for GLP-122 FAIR Monte Carlo Loss Exceedance Curve Lab."""
from __future__ import annotations

import math

import numpy as np
import pytest

from labs.python.glp122_fair_mc import (
    FairScenario,
    compare_control_investment,
    lognormal_params_from_90ci,
    simulate_fair_lec,
)
from labs.python.glp122_fair_mc.fair_mc import analytical_compound_moments


def test_calibrated_90ci_to_lognormal_quantiles() -> None:
    low, high = 50_000.0, 2_000_000.0
    mu, sigma = lognormal_params_from_90ci(low, high)
    rng = np.random.default_rng(7)
    draws = rng.lognormal(mu, sigma, size=200_000)
    p05, p95 = np.quantile(draws, [0.05, 0.95])
    assert p05 == pytest.approx(low, rel=0.03)
    assert p95 == pytest.approx(high, rel=0.03)


def test_compound_poisson_lognormal_matches_analytical_moments_and_lec_monotonicity() -> None:
    mu_p, sig_p = lognormal_params_from_90ci(100_000.0, 800_000.0)
    mu_s, sig_s = lognormal_params_from_90ci(50_000.0, 500_000.0)
    scenario = FairScenario(
        name="Ransomware-Baseline",
        tef_per_year=4.0,
        vulnerability=0.25,  # LEF = 1.0 event/year
        primary_mu=mu_p,
        primary_sigma=sig_p,
        secondary_prob=0.40,
        secondary_mu=mu_s,
        secondary_sigma=sig_s,
    )
    exact_mean, exact_var = analytical_compound_moments(scenario)
    res = simulate_fair_lec(scenario, n_trials=80_000, seed=2031)

    assert res.ale == pytest.approx(exact_mean, rel=0.03)
    assert res.std_dev == pytest.approx(math.sqrt(exact_var), rel=0.05)
    assert res.prob_any_loss == pytest.approx(1.0 - math.exp(-scenario.lef), abs=0.01)
    assert res.es_95 >= res.var_95 >= res.var_90 >= res.median_loss

    # Loss Exceedance Curve P(L > x) is non-increasing and bounded in [0, 1]
    assert np.all(res.lec_probabilities >= 0.0) and np.all(res.lec_probabilities <= 1.0)
    assert np.all(np.diff(res.lec_probabilities) <= 1e-12)


def test_control_comparison_positive_rosi() -> None:
    mu_p, sig_p = lognormal_params_from_90ci(150_000.0, 1_500_000.0)
    baseline = FairScenario("Baseline", tef_per_year=5.0, vulnerability=0.30, primary_mu=mu_p, primary_sigma=sig_p)
    mitigated = FairScenario("ZeroTrust-EDR", tef_per_year=5.0, vulnerability=0.10, primary_mu=mu_p, primary_sigma=sig_p)
    comp = compare_control_investment(baseline, mitigated, annual_control_cost=120_000.0, n_trials=50_000, seed=99)

    assert comp.mitigated_ale < comp.baseline_ale
    assert comp.annual_risk_reduction > 120_000.0
    assert comp.net_expected_benefit > 0.0
    assert comp.rosi > 0.0
    assert comp.var_95_reduction > 0.0
