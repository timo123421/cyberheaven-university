"""Pytest suite for SEC-221 Constant-Time vs Early-Exit Timing-Leak Lab."""
from __future__ import annotations

import numpy as np

from labs.python.sec221_timing_demo import (
    branchless_xor_compare,
    early_exit_compare,
    hmac_compare_digest_safe,
    measure_timing_leakage,
    welch_t_test,
)


def test_comparator_functional_correctness() -> None:
    secret = b"CHU-SEC221-TEST-DIGEST-012345678"
    same = bytes(secret)
    diff_start = b"X" + secret[1:]
    diff_end = secret[:-1] + b"X"
    short = secret[:-1]

    for fn in (early_exit_compare, branchless_xor_compare, hmac_compare_digest_safe):
        assert fn(secret, same) is True
        assert fn(secret, diff_start) is False
        assert fn(secret, diff_end) is False
        assert fn(secret, short) is False


def test_welch_t_test_synthetic_distributions() -> None:
    rng = np.random.default_rng(1234)
    a_same = rng.normal(500.0, 20.0, size=1000)
    b_same = rng.normal(500.0, 20.0, size=1000)
    res_same = welch_t_test(a_same, b_same, threshold_t=4.5)
    assert res_same.leakage_detected is False
    assert abs(res_same.t_stat) < 4.5

    b_shifted = rng.normal(540.0, 20.0, size=1000)
    res_leak = welch_t_test(a_same, b_shifted, threshold_t=4.5)
    assert res_leak.leakage_detected is True
    assert abs(res_leak.t_stat) > 20.0
    assert res_leak.p_value < 1e-10


def test_live_timing_leak_early_exit_vs_constant_time() -> None:
    secret = bytes(range(32))

    # Early-exit byte loop exhibits massive statistically significant timing leakage (|t| >> 4.5)
    leaky = measure_timing_leakage(
        lambda a, b: early_exit_compare(a, b, per_byte_work=8),
        secret=secret,
        n_samples_per_class=600,
        inner_repeats=4,
        seed=2031,
    )
    assert leaky.leakage_detected is True
    assert abs(leaky.t_stat) > 15.0
    assert leaky.mean_b_ns > leaky.mean_a_ns * 3.0

    # Constant-time comparators exhibit near-zero prefix delta compared to leaky comparator
    ct_hmac = measure_timing_leakage(
        hmac_compare_digest_safe,
        secret=secret,
        n_samples_per_class=800,
        inner_repeats=16,
        seed=2032,
    )
    ct_xor = measure_timing_leakage(
        branchless_xor_compare,
        secret=secret,
        n_samples_per_class=800,
        inner_repeats=8,
        seed=2033,
    )
    assert abs(ct_hmac.t_stat) < 4.5
    assert abs(ct_xor.t_stat) < 4.5
