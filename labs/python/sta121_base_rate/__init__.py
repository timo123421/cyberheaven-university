"""STA-121 Base-Rate Fallacy & Bayesian Posterior SOC Triage Lab."""

from .simulator import (
    DetectorProfile,
    MonteCarloResult,
    TriageMetrics,
    bayes_optimal_alert_action,
    evaluate_detector,
    mutual_information_bits,
    sequential_bayes_posterior,
    simulate_soc_stream,
    sweep_base_rates,
)

__all__ = [
    "DetectorProfile",
    "MonteCarloResult",
    "TriageMetrics",
    "bayes_optimal_alert_action",
    "evaluate_detector",
    "mutual_information_bits",
    "sequential_bayes_posterior",
    "simulate_soc_stream",
    "sweep_base_rates",
]
