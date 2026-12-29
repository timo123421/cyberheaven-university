"""STA-311 Extreme Value Theory Peaks-Over-Threshold GPD Tail-Risk Lab."""

from .evt_tail import (
    EvtTailFit,
    GaussianBenchmark,
    fit_pot_gpd,
    gaussian_var_es,
    mean_excess_profile,
    simulate_heavy_tail_losses,
)

__all__ = [
    "EvtTailFit",
    "GaussianBenchmark",
    "fit_pot_gpd",
    "gaussian_var_es",
    "mean_excess_profile",
    "simulate_heavy_tail_losses",
]
