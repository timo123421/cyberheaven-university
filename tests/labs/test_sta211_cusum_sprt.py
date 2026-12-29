"""Pytest suite for STA-211 Sequential Change-Point Detection (CUSUM + Wald SPRT) & BH-FDR Lab."""
from __future__ import annotations

import numpy as np

from labs.python.sta211_cusum_sprt import (
    benjamini_hochberg,
    page_cusum_gaussian,
    simulate_fleet_beacon_hunt,
    simulate_stealth_beacon_stream,
    wald_sprt_bernoulli,
    wald_sprt_gaussian,
)


def test_page_cusum_catches_stealth_shift_without_pre_change_false_alarms() -> None:
    stream = simulate_stealth_beacon_stream(
        n_steps=400, changepoint=180, mu0=0.0, delta_mu=0.8, sigma=1.0, seed=42
    )
    res = page_cusum_gaussian(stream, mu0=0.0, mu1=0.8, sigma=1.0, threshold_h=6.0)
    assert res.first_alarm is not None
    assert 180 <= res.first_alarm <= 230  # Fast detection after changepoint, zero pre-change false alarm

    # Pure null stream triggers zero alarms at threshold h=6.0
    rng = np.random.default_rng(99)
    null_stream = rng.normal(0.0, 1.0, size=300)
    null_res = page_cusum_gaussian(null_stream, mu0=0.0, mu1=0.8, sigma=1.0, threshold_h=6.0)
    assert null_res.first_alarm is None


def test_wald_sprt_bernoulli_and_gaussian_decisions() -> None:
    rng = np.random.default_rng(2031)
    benign = rng.binomial(1, 0.02, size=500)
    beacon = rng.binomial(1, 0.12, size=500)

    r_benign = wald_sprt_bernoulli(benign, p0=0.02, p1=0.12, alpha=0.01, beta=0.01)
    r_beacon = wald_sprt_bernoulli(beacon, p0=0.02, p1=0.12, alpha=0.01, beta=0.01)

    assert r_benign.decision == "ACCEPT_H0"
    assert r_beacon.decision == "ACCEPT_H1"
    assert r_beacon.stopping_index is not None and r_beacon.stopping_index < 200

    # Gaussian SPRT check
    g_h1 = rng.normal(0.7, 1.0, size=200)
    g_res = wald_sprt_gaussian(g_h1, mu0=0.0, mu1=0.7, sigma=1.0, alpha=0.01, beta=0.01)
    assert g_res.decision == "ACCEPT_H1"


def test_benjamini_hochberg_fdr_control_on_fleet() -> None:
    # Exact analytical monotonicity check on hand-crafted p-values (m=7, q=0.05):
    # ranks 1..3 satisfy p_i <= (i/7)*0.05 (0.0071, 0.0143, 0.0214); rank 4 (0.03 > 0.0286) fails.
    p_vals = [0.001, 0.004, 0.02, 0.03, 0.25, 0.60, 0.90]
    bh = benjamini_hochberg(p_vals, q_level=0.05)
    assert bh.rejected_indices == [0, 1, 2]
    assert np.all(bh.adjusted_q_values >= 0.0) and np.all(bh.adjusted_q_values <= 1.0)
    # Adjusted q-values preserve p-value ordering
    assert np.all(np.diff(bh.adjusted_q_values) >= -1e-12)

    # 200-host fleet simulation with 10 stealth compromised hosts
    fleet = simulate_fleet_beacon_hunt(
        n_hosts=200, n_compromised=10, n_windows=220, p0=0.02, p1=0.12, q_fdr=0.05, seed=123
    )
    assert float(fleet["recall"]) >= 0.9
    assert float(fleet["empirical_fdr"]) <= 0.20
