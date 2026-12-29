"""Toy 64-bit modular arithmetic, Montgomery reduction, and Bellcore CRT fault-recovery lab.

Educational scope: strictly toy 64-bit integer parameters demonstrating algebraic
correctness, branchless constant-time arithmetic, and CRT fault countermeasures.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence


def egcd(a: int, b: int) -> tuple[int, int, int]:
    """Return (g, x, y) satisfying a*x + b*y = g = gcd(a, b)."""
    old_r, r = abs(a), abs(b)
    old_s, s = (1 if a >= 0 else -1), 0
    old_t, t = 0, (1 if b >= 0 else -1)
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def modinv(a: int, modulus: int) -> int:
    """Compute a^(-1) mod modulus; raise ValueError if not invertible."""
    if modulus <= 1:
        raise ValueError("modulus must be > 1")
    g, x, _ = egcd(a % modulus, modulus)
    if g != 1:
        raise ValueError(f"{a} is not invertible modulo {modulus} (gcd={g})")
    return x % modulus


def ct_select_int(flag: int, if_one: int, if_zero: int) -> int:
    """Branchless integer selection: returns if_one when flag == 1 else if_zero."""
    mask = -(flag & 1)
    return (if_zero & ~mask) | (if_one & mask)


def ct_cswap(flag: int, a: int, b: int) -> tuple[int, int]:
    """Branchless conditional swap of two integers controlled by bit flag in {0, 1}."""
    mask = -(flag & 1)
    diff = (a ^ b) & mask
    return a ^ diff, b ^ diff


def crt_garner(remainders: Sequence[int], moduli: Sequence[int]) -> int:
    """Recombine x mod prod(moduli) via Garner's algorithm for pairwise coprime moduli."""
    if not remainders or len(remainders) != len(moduli):
        raise ValueError("remainders and moduli must be non-empty and equal length")
    x = remainders[0] % moduli[0]
    m_prod = moduli[0]
    for r_i, m_i in zip(remainders[1:], moduli[1:]):
        if math.gcd(m_prod, m_i) != 1:
            raise ValueError(f"Moduli are not pairwise coprime: gcd({m_prod}, {m_i}) != 1")
        inv = modinv(m_prod % m_i, m_i)
        k = ((r_i - x) * inv) % m_i
        x = x + m_prod * k
        m_prod *= m_i
    return x % m_prod


class MontgomeryContext:
    """Division-free Montgomery modular arithmetic over a toy 64-bit odd modulus."""

    def __init__(self, modulus: int, radix_bits: int = 64) -> None:
        if modulus <= 1 or (modulus & 1) == 0:
            raise ValueError("Montgomery modulus must be an odd integer > 1")
        if modulus >= (1 << radix_bits):
            raise ValueError(f"Modulus {modulus} does not fit in {radix_bits} bits")
        self.n = modulus
        self.radix_bits = radix_bits
        self.r = 1 << radix_bits
        self.r_mask = self.r - 1
        self.n_prime = (-modinv(self.n, self.r)) & self.r_mask
        self.r2 = (self.r * self.r) % self.n
        self.one_mont = self.r % self.n

    def redc_unreduced(self, t_val: int) -> int:
        """Compute t = (T + m*N) / R with provable bound 0 <= t < 2N for 0 <= T < R*N."""
        if t_val < 0 or t_val >= self.r * self.n:
            raise ValueError("REDC input must satisfy 0 <= T < R * N")
        m = ((t_val & self.r_mask) * self.n_prime) & self.r_mask
        return (t_val + m * self.n) >> self.radix_bits

    def redc(self, t_val: int) -> int:
        """Branchless Montgomery reduction returning T * R^(-1) mod N in [0, N - 1]."""
        t = self.redc_unreduced(t_val)
        diff = t - self.n
        # Sign bit extraction without branching: negative diff shifts to -1 -> bit 1.
        borrow = (diff >> (self.radix_bits + 4)) & 1
        return ct_select_int(borrow, t, diff)

    def to_mont(self, a: int) -> int:
        """Transform a into Montgomery form a * R mod N."""
        return self.redc((a % self.n) * self.r2)

    def from_mont(self, a_mont: int) -> int:
        """Transform a_mont back to standard residue a_mont * R^(-1) mod N."""
        return self.redc(a_mont)

    def mul(self, a_mont: int, b_mont: int) -> int:
        """Montgomery multiplication: returns (a * b) * R mod N."""
        return self.redc(a_mont * b_mont)

    def pow_const_time(self, base: int, exp: int, bit_length: int | None = None) -> tuple[int, int]:
        """Fixed-schedule Montgomery powering ladder returning (base^exp mod N, mul_count)."""
        if exp < 0:
            raise ValueError("Exponent must be non-negative")
        bits = bit_length if bit_length is not None else max(1, exp.bit_length())
        r0 = self.one_mont
        r1 = self.to_mont(base)
        mul_count = 0
        for i in range(bits - 1, -1, -1):
            bit = (exp >> i) & 1
            r0, r1 = ct_cswap(bit, r0, r1)
            r1 = self.mul(r0, r1)
            r0 = self.mul(r0, r0)
            r0, r1 = ct_cswap(bit, r0, r1)
            mul_count += 2
        return self.from_mont(r0), mul_count


@dataclass(frozen=True)
class ToyRsaCrtKey:
    """Toy 64-bit RSA-CRT key strictly for algebraic Bellcore fault-recovery exercises."""

    p: int
    q: int
    e: int = 65537

    @property
    def n(self) -> int:
        return self.p * self.q

    @property
    def phi(self) -> int:
        return (self.p - 1) * (self.q - 1)

    @property
    def d(self) -> int:
        return modinv(self.e, self.phi)

    @property
    def dp(self) -> int:
        return self.d % (self.p - 1)

    @property
    def dq(self) -> int:
        return self.d % (self.q - 1)

    @property
    def q_inv_mod_p(self) -> int:
        return modinv(self.q, self.p)


def rsa_crt_sign(key: ToyRsaCrtKey, message: int) -> int:
    """Standard RSA-CRT signing using Garner recombination."""
    m = message % key.n
    sp = pow(m % key.p, key.dp, key.p)
    sq = pow(m % key.q, key.dq, key.q)
    return crt_garner((sp, sq), (key.p, key.q))


def rsa_crt_sign_faulted(key: ToyRsaCrtKey, message: int, fault_delta: int = 1) -> int:
    """Intentionally faulted toy RSA-CRT oracle injecting a single-branch q error."""
    if fault_delta % key.q == 0:
        raise ValueError("fault_delta must be non-zero modulo q to induce a branch fault")
    m = message % key.n
    sp = pow(m % key.p, key.dp, key.p)
    sq_faulty = (pow(m % key.q, key.dq, key.q) + fault_delta) % key.q
    return crt_garner((sp, sq_faulty), (key.p, key.q))


def bellcore_factor_from_fault(n: int, e: int, message: int, faulty_sig: int) -> int | None:
    """Recover prime factor p = gcd(s_tilde^e - m, N) under the Boneh-DeMillo-Lipton model."""
    g = math.gcd((pow(faulty_sig, e, n) - (message % n)) % n, n)
    if 1 < g < n:
        return g
    return None


def rsa_crt_sign_verified(
    key: ToyRsaCrtKey, message: int, inject_fault_delta: int = 0
) -> int:
    """Defensive RSA-CRT signer enforcing post-recombination signature verification."""
    sig = (
        rsa_crt_sign_faulted(key, message, inject_fault_delta)
        if inject_fault_delta != 0
        else rsa_crt_sign(key, message)
    )
    if pow(sig, key.e, key.n) != message % key.n:
        raise ValueError("CRT fault detected during post-recombination verification")
    return sig


def rsa_crt_sign_shamir(
    key: ToyRsaCrtKey,
    message: int,
    check_prime: int = 65521,
    inject_fault_delta: int = 0,
) -> int:
    """Shamir's redundant-modulus CRT fault check modulo a coprime auxiliary prime r."""
    if math.gcd(check_prime, key.n) != 1:
        raise ValueError("check_prime must be coprime to N")
    m = message % key.n
    s_pr = pow(m, key.d, key.p * check_prime)
    s_qr = (pow(m, key.d, key.q * check_prime) + inject_fault_delta) % (key.q * check_prime)
    if (s_pr % check_prime) != (s_qr % check_prime):
        raise ValueError("Shamir CRT fault check detected branch inconsistency")
    return crt_garner((s_pr % key.p, s_qr % key.q), (key.p, key.q))
