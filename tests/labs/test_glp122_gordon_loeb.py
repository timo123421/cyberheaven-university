"""Pytest suite for GLP-122 Gordon-Loeb Optimal Security Investment Solver Lab."""
from __future__ import annotations

import math

import pytest

from labs.python.glp122_gordon_loeb import (
    INV_E,
    solve_gordon_loeb,
    verify_one_over_e_bound,
)


def test_analytical_matches_numerical_across_all_breach_classes() -> None:
    cases = [
        ("class1", 0.6, 1_000_000.0, 1e-5, 1.0),
        ("class1", 0.8, 500_000.0, 2e-5, 3.0),
        ("class2", 0.5, 1_000_000.0, 1e-5, 1.0),
        ("class2", 0.85, 250_000.0, 5e-5, 1.0),
        ("exponential", 0.7, 1_000_000.0, 1e-5, 1.0),
    ]
    for model_cls, v, loss, alpha, beta in cases:
        sol = solve_gordon_loeb(v, potential_loss=loss, alpha=alpha, beta=beta, model_class=model_cls)
        assert sol.z_star_analytical == pytest.approx(sol.z_star_numerical, rel=1e-5, abs=1e-5)
        assert sol.enbis >= 0.0
        assert sol.total_cost_optimal <= sol.total_cost_zero + 1e-9
        assert sol.satisfies_bound


def test_one_over_e_bound_sweep_and_tightness() -> None:
    report = verify_one_over_e_bound(potential_loss=1.0)
    assert report["all_satisfied"] is True
    assert report["violations"] == []
    assert int(report["checked_points"]) > 150

    # Verify exact tightness of the 1/e bound in Class II at -alpha * v * L * ln(v) = e
    v = 0.5
    loss = 1.0
    alpha_tight = math.e / (-v * loss * math.log(v))
    sol_tight = solve_gordon_loeb(v, potential_loss=loss, alpha=alpha_tight, model_class="class2")
    assert sol_tight.ratio_to_expected_loss == pytest.approx(INV_E, rel=1e-9)
    assert sol_tight.z_star_analytical == pytest.approx(INV_E * v * loss, rel=1e-9)


def test_class2_non_monotonicity_in_vulnerability() -> None:
    # Gordon-Loeb classic result: in Class II, optimal spend declines for extremely high v -> 1
    z_mid = solve_gordon_loeb(0.50, potential_loss=1.0, alpha=10.0, model_class="class2").z_star_analytical
    z_extreme = solve_gordon_loeb(0.99, potential_loss=1.0, alpha=10.0, model_class="class2").z_star_analytical
    assert z_mid > z_extreme
