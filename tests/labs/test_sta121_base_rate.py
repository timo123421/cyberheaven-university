"""Pytest suite for STA-121 Base-Rate Fallacy & Bayesian SOC Triage Lab."""
from __future__ import annotations

import pytest

from labs.python.sta121_base_rate import (
    DetectorProfile,
    bayes_optimal_alert_action,
    evaluate_detector,
    mutual_information_bits,
    sequential_bayes_posterior,
    simulate_soc_stream,
    sweep_base_rates,
)


def test_base_rate_fallacy_across_magnitudes() -> None:
    edr = DetectorProfile(name="EDR-99-1", tpr=0.99, fpr=0.01)
    sweep = sweep_base_rates(edr, [1e-6, 1e-5, 1e-4, 1e-3, 1e-2], daily_events=1_000_000)
    assert len(sweep) == 5

    # Even a 99% sensitive, 1% FPR detector has < 1% precision at base rate 10^-4
    m_1e4 = sweep[2]
    assert m_1e4.ppv == pytest.approx(0.99 * 1e-4 / (0.99 * 1e-4 + 0.01 * (1 - 1e-4)), rel=1e-9)
    assert m_1e4.ppv < 0.01
    assert m_1e4.false_to_true_ratio > 100.0

    # PPV increases strictly monotonically with base rate
    ppvs = [m.ppv for m in sweep]
    assert ppvs == sorted(ppvs) and ppvs[0] < ppvs[-1]


def test_sequential_multi_signal_fusion_and_optimal_decision() -> None:
    d1 = DetectorProfile("NDR", tpr=0.90, fpr=0.02)
    d2 = DetectorProfile("EDR", tpr=0.95, fpr=0.01)
    d3 = DetectorProfile("IAM-UEBA", tpr=0.85, fpr=0.005)
    prior = 1e-4

    p1 = sequential_bayes_posterior(prior, [d1], [True])
    p2 = sequential_bayes_posterior(prior, [d1, d2], [True, True])
    p3 = sequential_bayes_posterior(prior, [d1, d2, d3], [True, True, True])
    p_contradict = sequential_bayes_posterior(prior, [d1, d2], [True, False])

    assert p1 < 0.01
    assert p2 > 0.25
    assert p3 > 0.98
    assert p_contradict < p1

    # Under 500k missed-breach loss vs 250 triage cost, escalate even at posterior = 0.01
    assert bayes_optimal_alert_action(0.01, cost_fn=500_000.0, cost_fp=250.0) is True
    assert bayes_optimal_alert_action(0.0001, cost_fn=500_000.0, cost_fp=250.0) is False


def test_monte_carlo_convergence_and_mutual_information() -> None:
    det = DetectorProfile("Balanced-IDS", tpr=0.95, fpr=0.005)
    mc = simulate_soc_stream(base_rate=1e-3, detector=det, n_events=400_000, seed=2031)
    assert mc.true_positives + mc.false_positives + mc.true_negatives + mc.false_negatives == 400_000
    assert abs(mc.empirical_ppv - mc.analytical_ppv) < 0.02

    # Uninformative detector (TPR == FPR) yields zero mutual information
    assert mutual_information_bits(1e-3, tpr=0.1, fpr=0.1) == pytest.approx(0.0, abs=1e-12)
    metrics = evaluate_detector(1e-3, det)
    assert metrics.mutual_info_bits > 0.0
