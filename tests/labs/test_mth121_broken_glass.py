"""Pytest suite for MTH-121 Algebraic Broken-Glass Lab."""
from __future__ import annotations

import numpy as np
import pytest

from labs.python.mth121_broken_glass import (
    MontgomeryContext,
    MontgomeryCurve,
    ShortWeierstrassCurve,
    ToyModuleLweParams,
    ToyRsaCrtKey,
    bellcore_factor_from_fault,
    clamp_scalar,
    crt_garner,
    ct_cswap,
    ct_select_int,
    detect_noise_bias_fault,
    ecdsa_sign,
    ecdsa_sign_deterministic,
    ecdsa_verify,
    egcd,
    lwe_decrypt,
    lwe_encrypt,
    lwe_keygen,
    measure_decryption_noise,
    modinv,
    recover_ecdsa_key_biased_nonces,
    recover_ecdsa_key_reused_nonce,
    rsa_crt_sign,
    rsa_crt_sign_faulted,
    rsa_crt_sign_shamir,
    rsa_crt_sign_verified,
    small_subgroup_recover_residues,
)
from labs.python.mth121_broken_glass.toy_lwe import sample_cbd_poly


def test_montgomery_redc_bounds_and_const_time_pow() -> None:
    # Toy 64-bit odd modulus (product of two 31-bit primes)
    p = 2147483647  # 2^31 - 1
    q = 2147483629
    n = p * q
    ctx = MontgomeryContext(n, radix_bits=64)
    rng = np.random.default_rng(7)

    for _ in range(100):
        a = int(rng.integers(1, n, dtype=np.int64))
        b = int(rng.integers(1, n, dtype=np.int64))
        am = ctx.to_mont(a)
        bm = ctx.to_mont(b)
        # Prove REDC intermediate strictly bounded in [0, 2N)
        t_raw = ctx.redc_unreduced(am * bm)
        assert 0 <= t_raw < 2 * n
        prod = ctx.from_mont(ctx.mul(am, bm))
        assert prod == (a * b) % n

    # Constant-time powering executes identical multiply counts regardless of Hamming weight
    low_hw_exp = (1 << 31) + 1
    high_hw_exp = (1 << 32) - 1
    val_low, muls_low = ctx.pow_const_time(123456789, low_hw_exp, bit_length=32)
    val_high, muls_high = ctx.pow_const_time(123456789, high_hw_exp, bit_length=32)
    assert val_low == pow(123456789, low_hw_exp, n)
    assert val_high == pow(123456789, high_hw_exp, n)
    assert muls_low == muls_high == 64

    assert ct_select_int(1, 42, 99) == 42
    assert ct_select_int(0, 42, 99) == 99
    assert ct_cswap(1, 10, 20) == (20, 10)
    assert ct_cswap(0, 10, 20) == (10, 20)


def test_crt_garner_and_bellcore_fault_recovery_and_mitigations() -> None:
    g, x, y = egcd(240, 46)
    assert g == 2 and 240 * x + 46 * y == 2
    assert (modinv(17, 3120) * 17) % 3120 == 1

    # Garner isomorphism round-trip
    moduli = (101, 103, 107)
    secret = 543210
    rems = [secret % m for m in moduli]
    assert crt_garner(rems, moduli) == secret

    # Toy 64-bit RSA-CRT key
    key = ToyRsaCrtKey(p=3000000019, q=3000000077, e=65537)
    msg = 987654321012345678 % key.n
    good_sig = rsa_crt_sign(key, msg)
    assert pow(good_sig, key.e, key.n) == msg

    # Injected CRT branch fault exposes prime factor p via Bellcore gcd
    faulty_sig = rsa_crt_sign_faulted(key, msg, fault_delta=7)
    factor = bellcore_factor_from_fault(key.n, key.e, msg, faulty_sig)
    assert factor == key.p

    # Post-recombination check and Shamir redundant-modulus check both block the fault
    assert rsa_crt_sign_verified(key, msg, inject_fault_delta=0) == good_sig
    with pytest.raises(ValueError, match="CRT fault detected"):
        rsa_crt_sign_verified(key, msg, inject_fault_delta=7)

    assert rsa_crt_sign_shamir(key, msg, inject_fault_delta=0) == good_sig
    with pytest.raises(ValueError, match="Shamir CRT fault check"):
        rsa_crt_sign_shamir(key, msg, inject_fault_delta=7)


def test_montgomery_ladder_and_small_subgroup_confinement() -> None:
    # Verified toy Montgomery curve y^2 = x^3 + 18x^2 + x mod 2671, order = 2760 = 120 * 23
    curve = MontgomeryCurve(p=2671, a=18, b=1)
    prime_gen = (1780, 360)  # exact prime order 23
    low_order_pts = [((1, 397), 4), ((2645, 2582), 3), ((47, 1495), 5)]

    assert curve.validate_prime_order_point(prime_gen, 23)
    for pt, _ in low_order_pts:
        assert not curve.validate_prime_order_point(pt, 23)

    # Constant-time Montgomery ladder matches naive scalar multiplication with invariant step count
    _, naive_ops_low = curve.scalar_mul_naive(16, prime_gen)  # Hamming weight 1
    _, naive_ops_high = curve.scalar_mul_naive(15, prime_gen)  # Hamming weight 4
    assert naive_ops_low != naive_ops_high  # Variable-time leak in naive double-and-add

    ladder_steps = set()
    for scalar in (1, 5, 11, 15, 16, 22):
        naive_pt, _ = curve.scalar_mul_naive(scalar, prime_gen)
        assert naive_pt is not None
        ladder_x, steps = curve.scalar_mul_ladder_x(scalar, prime_gen[0], bit_length=16)
        assert ladder_x == naive_pt[0]
        ladder_steps.add(steps)
    assert ladder_steps == {16}  # Strictly constant step count

    # Unclamped toy DH oracle leaks secret mod 60 via small-subgroup confinement + CRT
    secret = 1973
    residues, combined = small_subgroup_recover_residues(curve, secret, low_order_pts)
    assert residues == {4: secret % 4, 3: secret % 3, 5: secret % 5}
    assert combined == secret % 60

    # Clamping scalar to cofactor multiple neutralizes all small-subgroup residues
    clamped_res, clamped_combined = small_subgroup_recover_residues(
        curve, secret, low_order_pts, clamped_cofactor=60
    )
    assert clamped_res == {4: 0, 3: 0, 5: 0}
    assert clamped_combined == 0
    assert clamp_scalar(secret, 60) % 60 == 0


def test_ecdsa_reused_nonce_and_biased_nonce_lll_recovery() -> None:
    # Verified toy prime-order curve y^2 = x^3 + 2x + 7 mod 65539, order n = 65731
    curve = ShortWeierstrassCurve(p=65539, a=2, b=7, g=(2, 35708), n=65731)
    assert curve.is_on_curve(curve.g)
    assert curve.scalar_mul(curve.n) is None

    priv_d = 41923
    pub_q = curve.scalar_mul(priv_d)
    assert pub_q is not None

    # 1. Exact key recovery from reused ephemeral nonce
    z1, z2 = 12345, 54321
    k_reused = 9871
    sig1 = ecdsa_sign(curve, priv_d, z1, k_reused)
    sig2 = ecdsa_sign(curve, priv_d, z2, k_reused)
    assert ecdsa_verify(curve, pub_q, z1, sig1)
    assert ecdsa_verify(curve, pub_q, z2, sig2)
    rec_k, rec_d = recover_ecdsa_key_reused_nonce(curve.n, z1, z2, sig1, sig2)
    assert rec_k == k_reused
    assert rec_d == priv_d

    # Deterministic nonce signing produces distinct r values for distinct messages
    det1 = ecdsa_sign_deterministic(curve, priv_d, b"chu-audit-msg-1")
    det2 = ecdsa_sign_deterministic(curve, priv_d, b"chu-audit-msg-2")
    assert det1[0] != det2[0]

    # 2. Biased-nonce ECDSA recovery via Kannan-embedded HNP + LLL (8 zero MSBs -> B = 256)
    rng = np.random.default_rng(101)
    nonce_bound = 256
    samples: list[tuple[int, tuple[int, int]]] = []
    for _ in range(7):
        z_i = int(rng.integers(1, curve.n))
        k_i = int(rng.integers(1, nonce_bound))
        sig_i = ecdsa_sign(curve, priv_d, z_i, k_i)
        samples.append((z_i, sig_i))
    recovered_d = recover_ecdsa_key_biased_nonces(curve, pub_q, samples, nonce_bound)
    assert recovered_d == priv_d


def test_toy_module_lwe_decryption_and_bias_fault_detection() -> None:
    params = ToyModuleLweParams(n=16, q=3329, k=2, eta=2)
    rng = np.random.default_rng(2031)
    pk, sk = lwe_keygen(params, rng)

    for _ in range(15):
        msg = [int(b) for b in rng.integers(0, 2, size=params.n)]
        ct = lwe_encrypt(params, pk, msg, rng)
        dec = lwe_decrypt(params, sk, ct)
        noise_inf = measure_decryption_noise(params, sk, ct, msg)
        assert noise_inf < params.q // 4
        assert dec == msg

    # Statistical detection of unbiased CBD_2 vs injected bias=+1 error sampler fault
    clean_raw = [
        c - params.q if c > params.q // 2 else c
        for _ in range(250)
        for c in sample_cbd_poly(params.n, params.eta, params.q, rng, bias=0)
    ]
    fault_raw = [
        c - params.q if c > params.q // 2 else c
        for _ in range(250)
        for c in sample_cbd_poly(params.n, params.eta, params.q, rng, bias=1)
    ]
    clean_diag = detect_noise_bias_fault(clean_raw, params.eta)
    fault_diag = detect_noise_bias_fault(fault_raw, params.eta)
    assert clean_diag["bias_detected"] is False
    assert fault_diag["bias_detected"] is True
    assert float(fault_diag["sample_mean"]) > 0.8
