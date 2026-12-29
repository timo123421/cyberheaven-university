"""GLP-122 FAIR Monte Carlo Loss Exceedance Curve (LEC) Simulator Lab."""

from .fair_mc import (
    ControlComparison,
    FairScenario,
    FairSimulationResult,
    compare_control_investment,
    lognormal_params_from_90ci,
    simulate_fair_lec,
)

__all__ = [
    "ControlComparison",
    "FairScenario",
    "FairSimulationResult",
    "compare_control_investment",
    "lognormal_params_from_90ci",
    "simulate_fair_lec",
]
