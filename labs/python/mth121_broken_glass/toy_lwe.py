"""Toy Module-LWE over R_q = Z_q[x]/(x^n + 1) with noise-budget and bias-fault analysis.

Educational scope: small didactic parameters (n=16, q=3329, k=2) strictly for verifying
negacyclic ring algebra, decryption bound ||e||_inf < q/4, and error-sampler bias faults.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from scipy import stats


@dataclass(frozen=True)
class ToyModuleLweParams:
    """Didactic Module-LWE parameter set modeled on FIPS 203 modulus q = 3329."""

    n: int = 16
    q: int = 3329
    k: int = 2
    eta: int = 2


def _center(coeff: int, q: int) -> int:
    c = coeff % q
    return c - q if c > q // 2 else c


def poly_add(a: Sequence[int], b: Sequence[int], q: int) -> list[int]:
    return [(x + y) % q for x, y in zip(a, b)]


def poly_sub(a: Sequence[int], b: Sequence[int], q: int) -> list[int]:
    return [(x - y) % q for x, y in zip(a, b)]


def poly_mul_negacyclic(a: Sequence[int], b: Sequence[int], q: int) -> list[int]:
    """Exact multiplication in Z_q[x] / (x^n + 1) where x^n = -1."""
    n = len(a)
    res = [0] * n
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            idx = i + j
            if idx < n:
                res[idx] = (res[idx] + ai * bj) % q
            else:
                res[idx - n] = (res[idx - n] - ai * bj) % q
    return res


def sample_cbd_poly(
    n: int, eta: int, q: int, rng: np.random.Generator, bias: int = 0
) -> list[int]:
    """Sample polynomial with Centered Binomial Distribution CBD_eta plus optional fault bias."""
    pos = rng.integers(0, 2, size=(n, eta)).sum(axis=1)
    neg = rng.integers(0, 2, size=(n, eta)).sum(axis=1)
    return [int((int(p) - int(g) + bias) % q) for p, g in zip(pos, neg)]


def _mat_vec_mul(
    mat: list[list[list[int]]], vec: list[list[int]], q: int
) -> list[list[int]]:
    n = len(vec[0])
    out: list[list[int]] = []
    for row in mat:
        acc = [0] * n
        for poly_a, poly_v in zip(row, vec):
            acc = poly_add(acc, poly_mul_negacyclic(poly_a, poly_v, q), q)
        out.append(acc)
    return out


def _vec_dot(v1: list[list[int]], v2: list[list[int]], q: int) -> list[int]:
    n = len(v1[0])
    acc = [0] * n
    for p1, p2 in zip(v1, v2):
        acc = poly_add(acc, poly_mul_negacyclic(p1, p2, q), q)
    return acc


def lwe_keygen(
    params: ToyModuleLweParams, rng: np.random.Generator, bias: int = 0
) -> tuple[tuple[list[list[list[int]]], list[list[int]]], list[list[int]]]:
    """Generate didactic Module-LWE public key (A, t = A*s + e) and secret key s."""
    mat_a = [
        [rng.integers(0, params.q, size=params.n).tolist() for _ in range(params.k)]
        for _ in range(params.k)
    ]
    secret_s = [sample_cbd_poly(params.n, params.eta, params.q, rng, bias=0) for _ in range(params.k)]
    err_e = [sample_cbd_poly(params.n, params.eta, params.q, rng, bias=bias) for _ in range(params.k)]
    a_s = _mat_vec_mul(mat_a, secret_s, params.q)
    pub_t = [poly_add(a_s[i], err_e[i], params.q) for i in range(params.k)]
    return (mat_a, pub_t), secret_s


def lwe_encrypt(
    params: ToyModuleLweParams,
    pk: tuple[list[list[list[int]]], list[list[int]]],
    msg_bits: Sequence[int],
    rng: np.random.Generator,
    bias: int = 0,
) -> tuple[list[list[int]], list[int]]:
    """Encrypt an n-bit message into (u = A^T r + e1, v = t^T r + e2 + round(q/2)*m)."""
    if len(msg_bits) != params.n:
        raise ValueError(f"Expected {params.n} message bits, got {len(msg_bits)}")
    mat_a, pub_t = pk
    mat_a_t = [[mat_a[r][c] for r in range(params.k)] for c in range(params.k)]
    r_vec = [sample_cbd_poly(params.n, params.eta, params.q, rng, bias=0) for _ in range(params.k)]
    e1 = [sample_cbd_poly(params.n, params.eta, params.q, rng, bias=bias) for _ in range(params.k)]
    e2 = sample_cbd_poly(params.n, params.eta, params.q, rng, bias=bias)

    at_r = _mat_vec_mul(mat_a_t, r_vec, params.q)
    u = [poly_add(at_r[i], e1[i], params.q) for i in range(params.k)]
    half_q = (params.q + 1) // 2
    encoded = [(int(bit) & 1) * half_q for bit in msg_bits]
    v = poly_add(poly_add(_vec_dot(pub_t, r_vec, params.q), e2, params.q), encoded, params.q)
    return u, v


def lwe_decrypt(
    params: ToyModuleLweParams,
    sk: list[list[int]],
    ct: tuple[list[list[int]], list[int]],
) -> list[int]:
    """Decrypt ciphertext (u, v) via nearest-multiple-of-q/2 threshold decoding."""
    u, v = ct
    noisy = poly_sub(v, _vec_dot(sk, u, params.q), params.q)
    q_quarter = params.q / 4.0
    bits: list[int] = []
    for coeff in noisy:
        centered = abs(_center(coeff, params.q))
        bits.append(1 if centered >= q_quarter else 0)
    return bits


def measure_decryption_noise(
    params: ToyModuleLweParams,
    sk: list[list[int]],
    ct: tuple[list[list[int]], list[int]],
    msg_bits: Sequence[int],
) -> int:
    """Return L_infinity norm of the decryption noise polynomial e_total."""
    u, v = ct
    half_q = (params.q + 1) // 2
    encoded = [(int(bit) & 1) * half_q for bit in msg_bits]
    noisy = poly_sub(v, _vec_dot(sk, u, params.q), params.q)
    err = poly_sub(noisy, encoded, params.q)
    return max(abs(_center(c, params.q)) for c in err)


def detect_noise_bias_fault(
    centered_samples: Sequence[int], eta: int, alpha: float = 1e-4
) -> dict[str, float | bool]:
    """Detect injected non-zero-mean error bias against theoretical CBD_eta distribution."""
    arr = np.asarray(centered_samples, dtype=float)
    mean_est = float(np.mean(arr))
    # Variance of CBD_eta = B(eta, 0.5) - B(eta, 0.5) is eta / 2.
    expected_var = eta / 2.0
    se = float(np.sqrt(expected_var / max(1, len(arr))))
    z_stat = mean_est / se if se > 0 else 0.0
    p_value = float(2.0 * stats.norm.sf(abs(z_stat)))
    return {
        "sample_mean": mean_est,
        "z_stat": float(z_stat),
        "p_value": p_value,
        "bias_detected": bool(p_value < alpha),
    }
