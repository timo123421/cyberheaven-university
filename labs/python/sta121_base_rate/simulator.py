"""SOC alert-triage base-rate fallacy & Bayesian posterior simulator (STA-121).

Quantifies posterior precision P(Threat | Alert), expected alert overload, Shannon
mutual information, sequential multi-signal fusion, and Monte Carlo convergence
across base rates 10^-6 .. 10^-2.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence

import numpy as np


@dataclass(frozen=True)
class DetectorProfile:
    """Binary telemetry detector parameterized by sensitivity (TPR) and false-positive rate."""

    name: str
    tpr: float
    fpr: float

    def __post_init__(self) -> None:
        if not (0.0 <= self.tpr <= 1.0 and 0.0 <= self.fpr <= 1.0):
            raise ValueError("tpr and fpr must lie in [0, 1]")


@dataclass(frozen=True)
class TriageMetrics:
    """Analytical Bayesian triage metrics for a given base rate and daily event volume."""

    base_rate: float
    tpr: float
    fpr: float
    ppv: float
    npv: float
    alert_rate: float
    expected_daily_alerts: float
    expected_true_alerts: float
    false_to_true_ratio: float
    mutual_info_bits: float


@dataclass(frozen=True)
class MonteCarloResult:
    """Empirical SOC alert-stream simulation output."""

    n_events: int
    true_positives: int
    false_positives: int
    true_negatives: int
    false_negatives: int
    empirical_ppv: float
    analytical_ppv: float


def _binary_entropy(p: float) -> float:
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -(p * math.log2(p) + (1.0 - p) * math.log2(1.0 - p))


def mutual_information_bits(base_rate: float, tpr: float, fpr: float) -> float:
    """Compute Shannon mutual information I(Threat; Alert) in bits."""
    if not (0.0 < base_rate < 1.0):
        return 0.0
    p_a = tpr * base_rate + fpr * (1.0 - base_rate)
    p_na = 1.0 - p_a
    h_t = _binary_entropy(base_rate)
    ppv = (tpr * base_rate / p_a) if p_a > 0.0 else 0.0
    fn_rate_given_na = ((1.0 - tpr) * base_rate / p_na) if p_na > 0.0 else 0.0
    h_t_given_a = p_a * _binary_entropy(ppv) + p_na * _binary_entropy(fn_rate_given_na)
    return max(0.0, h_t - h_t_given_a)


def evaluate_detector(
    base_rate: float,
    detector: DetectorProfile,
    daily_events: int = 1_000_000,
) -> TriageMetrics:
    """Compute analytical Bayesian posterior and SOC workload metrics."""
    if not (0.0 < base_rate < 1.0):
        raise ValueError("base_rate must lie strictly in (0, 1)")
    p_true_alert = detector.tpr * base_rate
    p_false_alert = detector.fpr * (1.0 - base_rate)
    p_alert = p_true_alert + p_false_alert
    ppv = p_true_alert / p_alert if p_alert > 0.0 else 0.0

    p_true_neg = (1.0 - detector.fpr) * (1.0 - base_rate)
    p_false_neg = (1.0 - detector.tpr) * base_rate
    p_no_alert = p_true_neg + p_false_neg
    npv = p_true_neg / p_no_alert if p_no_alert > 0.0 else 1.0

    exp_alerts = daily_events * p_alert
    exp_tp = daily_events * p_true_alert
    ratio = (p_false_alert / p_true_alert) if p_true_alert > 0.0 else float("inf")

    return TriageMetrics(
        base_rate=base_rate,
        tpr=detector.tpr,
        fpr=detector.fpr,
        ppv=ppv,
        npv=npv,
        alert_rate=p_alert,
        expected_daily_alerts=exp_alerts,
        expected_true_alerts=exp_tp,
        false_to_true_ratio=ratio,
        mutual_info_bits=mutual_information_bits(base_rate, detector.tpr, detector.fpr),
    )


def sweep_base_rates(
    detector: DetectorProfile,
    base_rates: Sequence[float] | None = None,
    daily_events: int = 1_000_000,
) -> list[TriageMetrics]:
    """Evaluate a detector across base rates spanning 10^-6 to 10^-2 by default."""
    rates = (
        list(base_rates)
        if base_rates is not None
        else [1e-6, 1e-5, 1e-4, 1e-3, 1e-2]
    )
    return [evaluate_detector(r, detector, daily_events=daily_events) for r in rates]


def sequential_bayes_posterior(
    prior: float,
    detectors: Sequence[DetectorProfile],
    alerts: Sequence[bool],
) -> float:
    """Update P(Threat | A_1, ..., A_k) across conditionally independent telemetry signals."""
    if len(detectors) != len(alerts):
        raise ValueError("detectors and alerts must have matching lengths")
    if not (0.0 < prior < 1.0):
        raise ValueError("prior must lie in (0, 1)")
    log_odds = math.log(prior / (1.0 - prior))
    for det, fired in zip(detectors, alerts):
        p_h1 = det.tpr if fired else (1.0 - det.tpr)
        p_h0 = det.fpr if fired else (1.0 - det.fpr)
        if p_h1 == 0.0:
            return 0.0
        if p_h0 == 0.0:
            return 1.0
        log_odds += math.log(p_h1 / p_h0)
    # Numerically stable sigmoid
    if log_odds >= 0:
        z = math.exp(-log_odds)
        return 1.0 / (1.0 + z)
    z = math.exp(log_odds)
    return z / (1.0 + z)


def bayes_optimal_alert_action(
    posterior: float, cost_fn: float, cost_fp: float
) -> bool:
    """Return True to escalate when expected missed-breach loss >= triage cost."""
    if cost_fn < 0.0 or cost_fp < 0.0:
        raise ValueError("Costs must be non-negative")
    expected_cost_ignore = posterior * cost_fn
    expected_cost_escalate = (1.0 - posterior) * cost_fp
    return expected_cost_ignore >= expected_cost_escalate


def simulate_soc_stream(
    base_rate: float,
    detector: DetectorProfile,
    n_events: int = 500_000,
    seed: int = 42,
) -> MonteCarloResult:
    """Run a seeded Monte Carlo SOC telemetry stream and compare with analytical PPV."""
    rng = np.random.default_rng(seed)
    threats = rng.random(n_events) < base_rate
    u = rng.random(n_events)
    alerts = np.where(threats, u < detector.tpr, u < detector.fpr)

    tp = int(np.sum(threats & alerts))
    fp = int(np.sum((~threats) & alerts))
    tn = int(np.sum((~threats) & (~alerts)))
    fn = int(np.sum(threats & (~alerts)))
    emp_ppv = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    analyt = evaluate_detector(base_rate, detector).ppv
    return MonteCarloResult(
        n_events=n_events,
        true_positives=tp,
        false_positives=fp,
        true_negatives=tn,
        false_negatives=fn,
        empirical_ppv=emp_ppv,
        analytical_ppv=analyt,
    )
