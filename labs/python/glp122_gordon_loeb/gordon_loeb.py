"""Gordon-Loeb (2002) optimal information-security investment solver (GLP-122).

Computes analytical and numerical optimal investment z*(v, loss) minimizing total expected
cyber cost S(z, v) * loss + z across Class I, Class II, and exponential breach-probability
functions, verifying the fundamental Gordon-Loeb bound z*(v, loss) <= (1/e) * v * loss
(and normalized z* / loss <= (1/e) * v).
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable, Sequence

from scipy import optimize

INV_E = 1.0 / math.e


@dataclass(frozen=True)
class GordonLoebSolution:
    """Analytical and numerical verification of Gordon-Loeb optimal security spend."""

    model_class: str
    vulnerability: float
    potential_loss: float
    alpha: float
    beta: float
    z_star_analytical: float
    z_star_numerical: float
    enbis: float
    total_cost_zero: float
    total_cost_optimal: float
    gl_upper_bound: float
    ratio_to_expected_loss: float
    satisfies_bound: bool


def breach_prob_class1(z: float, v: float, alpha: float, beta: float = 1.0) -> float:
    """Gordon-Loeb Class I: S^I(z, v) = v / (alpha * z + 1)^beta, alpha > 0, beta >= 1."""
    return v / ((alpha * z + 1.0) ** beta)


def breach_prob_class2(z: float, v: float, alpha: float) -> float:
    """Gordon-Loeb Class II: S^II(z, v) = v^(alpha * z + 1), alpha > 0, 0 < v < 1."""
    return v ** (alpha * z + 1.0)


def breach_prob_exponential(z: float, v: float, alpha: float) -> float:
    """Exponential mitigation class: S^exp(z, v) = v * exp(-alpha * z), alpha > 0."""
    return v * math.exp(-alpha * z)


def _analytical_z_star(
    model_class: str, v: float, potential_loss: float, alpha: float, beta: float
) -> tuple[float, Callable[[float], float]]:
    if model_class == "class1":
        if beta < 1.0:
            raise ValueError("Class I requires beta >= 1")
        raw = ((alpha * beta * v * potential_loss) ** (1.0 / (beta + 1.0)) - 1.0) / alpha
        return max(0.0, raw), lambda z: breach_prob_class1(z, v, alpha, beta)
    if model_class == "class2":
        if not (0.0 < v < 1.0):
            raise ValueError("Class II requires 0 < v < 1")
        neg_ln_v = -math.log(v)
        arg = alpha * v * potential_loss * neg_ln_v
        raw = math.log(arg) / (alpha * neg_ln_v) if arg > 1.0 else 0.0
        return max(0.0, raw), lambda z: breach_prob_class2(z, v, alpha)
    if model_class == "exponential":
        arg = alpha * v * potential_loss
        raw = math.log(arg) / alpha if arg > 1.0 else 0.0
        return max(0.0, raw), lambda z: breach_prob_exponential(z, v, alpha)
    raise ValueError("model_class must be 'class1', 'class2', or 'exponential'")


def solve_gordon_loeb(
    vulnerability: float,
    potential_loss: float = 1.0,
    alpha: float = 10.0,
    beta: float = 1.0,
    model_class: str = "class1",
) -> GordonLoebSolution:
    """Solve for optimal security investment z* analytically and cross-check numerically."""
    if not (0.0 < vulnerability <= 1.0):
        raise ValueError("vulnerability v must lie in (0, 1]")
    if potential_loss <= 0.0 or alpha <= 0.0:
        raise ValueError("potential_loss and alpha must be positive")

    z_analyt, s_fn = _analytical_z_star(model_class, vulnerability, potential_loss, alpha, beta)

    def total_cost(z: float) -> float:
        return s_fn(z) * potential_loss + z

    upper_search = max(potential_loss * vulnerability, z_analyt * 3.0, 1.0)
    opt = optimize.minimize_scalar(
        total_cost,
        bounds=(0.0, upper_search),
        method="bounded",
        options={"xatol": 1e-11},
    )
    z_num = float(opt.x) if opt.fun < total_cost(0.0) else 0.0

    cost_zero = total_cost(0.0)
    cost_opt = total_cost(z_analyt)
    enbis = cost_zero - cost_opt
    expected_unprotected = vulnerability * potential_loss
    bound = INV_E * expected_unprotected
    ratio = z_analyt / expected_unprotected

    return GordonLoebSolution(
        model_class=model_class,
        vulnerability=vulnerability,
        potential_loss=potential_loss,
        alpha=alpha,
        beta=beta,
        z_star_analytical=z_analyt,
        z_star_numerical=z_num,
        enbis=enbis,
        total_cost_zero=cost_zero,
        total_cost_optimal=cost_opt,
        gl_upper_bound=bound,
        ratio_to_expected_loss=ratio,
        satisfies_bound=(z_analyt <= bound + 1e-12),
    )


def verify_one_over_e_bound(
    vulnerabilities: Sequence[float] = (0.05, 0.1, 0.25, 0.5, 0.75, 0.9, 0.99),
    alphas: Sequence[float] = (0.5, 2.0, 10.0, 50.0, 200.0),
    betas: Sequence[float] = (1.0, 2.0, 5.0, 20.0),
    potential_loss: float = 1.0,
) -> dict[str, object]:
    """Sweep parameter space across all breach classes confirming z* <= (1/e) * v * L."""
    max_ratios: dict[str, float] = {"class1": 0.0, "class2": 0.0, "exponential": 0.0}
    violations: list[GordonLoebSolution] = []
    checked = 0

    for v in vulnerabilities:
        for alpha in alphas:
            for beta in betas:
                sol1 = solve_gordon_loeb(v, potential_loss, alpha=alpha, beta=beta, model_class="class1")
                checked += 1
                max_ratios["class1"] = max(max_ratios["class1"], sol1.ratio_to_expected_loss)
                if not sol1.satisfies_bound:
                    violations.append(sol1)
            if v < 1.0:
                sol2 = solve_gordon_loeb(v, potential_loss, alpha=alpha, model_class="class2")
                checked += 1
                max_ratios["class2"] = max(max_ratios["class2"], sol2.ratio_to_expected_loss)
                if not sol2.satisfies_bound:
                    violations.append(sol2)
            sol_exp = solve_gordon_loeb(v, potential_loss, alpha=alpha, model_class="exponential")
            checked += 1
            max_ratios["exponential"] = max(max_ratios["exponential"], sol_exp.ratio_to_expected_loss)
            if not sol_exp.satisfies_bound:
                violations.append(sol_exp)

    return {
        "checked_points": checked,
        "max_ratios": max_ratios,
        "inv_e": INV_E,
        "violations": violations,
        "all_satisfied": len(violations) == 0,
    }
