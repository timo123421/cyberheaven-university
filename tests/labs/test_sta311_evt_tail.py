"""Pytest suite for STA-311 Extreme Value Theory GPD Tail-Risk Fitter Lab."""
from __future__ import annotations

import math

import pytest

from labs.python.sta311_evt_tail import (
    fit_pot_gpd,
    gaussian_var_es,
    mean_excess_profile,
    simulate_heavy_tail_losses,
)
from labs.python.sta311_evt_tail.evt_tail import gpd_var_es_from_params


def test_pot_gpd_fit_recovers_heavy_tail_and_beats_gaussian() -> None:
    true_xi = 0.35
    true_beta = 250_000.0
    true_loc = 100_000.0
    losses = simulate_heavy_tail_losses(
        n_samples=12_000, shape_xi=true_xi, scale_beta=true_beta, loc=true_loc, seed=2031
    )

    # Mean excess increases with threshold for positive shape xi > 0
    mep = mean_excess_profile(losses, quantiles=(0.50, 0.75, 0.90))
    assert mep[0][1] < mep[1][1] < mep[2][1]

    fit = fit_pot_gpd(
        losses, threshold_quantile=0.90, return_period_years=100.0, annual_event_rate=10.0
    )
    assert abs(fit.shape_xi - true_xi) < 0.08
    assert fit.ks_pvalue > 0.05
    assert fit.expected_shortfall > fit.var_return_level > fit.threshold_u

    # True analytical 1-in-100-year quantile (tail_prob = 1 / 1000 = 0.001) for GPD(xi, loc, beta)
    tail_p = 1.0 / (100.0 * 10.0)
    true_var = true_loc + (true_beta / true_xi) * (tail_p ** (-true_xi) - 1.0)
    assert abs(fit.var_return_level - true_var) / true_var < 0.25

    # Naive Gaussian benchmark drastically underestimates heavy-tailed 1-in-100-year risk
    gauss = gaussian_var_es(losses, return_period_years=100.0, annual_event_rate=10.0)
    assert gauss.var_return_level < fit.var_return_level * 0.65
    assert gauss.expected_shortfall < fit.expected_shortfall * 0.50


def test_gpd_exponential_limit_continuity() -> None:
    var_0, es_0 = gpd_var_es_from_params(
        threshold_u=100.0, exceedance_prob=0.1, shape_xi=0.0, scale_beta=50.0, tail_prob=0.001
    )
    assert var_0 == pytest.approx(100.0 + 50.0 * math.log(100.0), rel=1e-9)
    assert es_0 == pytest.approx(var_0 + 50.0, rel=1e-9)
