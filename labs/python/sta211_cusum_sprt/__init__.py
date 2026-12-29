"""STA-211 Sequential Change-Point Detection (CUSUM + Wald SPRT) & Benjamini-Hochberg FDR Lab."""

from .detectors import (
    BhFdrResult,
    CusumResult,
    SprtResult,
    benjamini_hochberg,
    page_cusum_gaussian,
    simulate_fleet_beacon_hunt,
    simulate_stealth_beacon_stream,
    wald_sprt_bernoulli,
    wald_sprt_gaussian,
)

__all__ = [
    "BhFdrResult",
    "CusumResult",
    "SprtResult",
    "benjamini_hochberg",
    "page_cusum_gaussian",
    "simulate_fleet_beacon_hunt",
    "simulate_stealth_beacon_stream",
    "wald_sprt_bernoulli",
    "wald_sprt_gaussian",
]
