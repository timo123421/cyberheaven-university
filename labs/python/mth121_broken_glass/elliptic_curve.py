"""Small-prime elliptic-curve lab: Montgomery ladder, subgroup confinement, and ECDSA faults.

Educational scope: toy small-prime curves strictly for demonstrating algebraic subgroup
hygiene, constant-time Montgomery ladder invariants, and nonce-fault key recovery.
"""
from __future__ import annotations

import hashlib
import hmac
import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

from .modular import crt_garner, ct_cswap, modinv

Point = tuple[int, int] | None


@dataclass(frozen=True)
class ShortWeierstrassCurve:
    """Toy elliptic curve y^2 = x^3 + a*x + b over F_p."""

    p: int
    a: int
    b: int
    g: tuple[int, int]
    n: int

    def is_on_curve(self, pt: Point) -> bool:
        if pt is None:
            return True
        x, y = pt
        return (y * y - (x * x * x + self.a * x + self.b)) % self.p == 0

    def negate(self, pt: Point) -> Point:
        if pt is None:
            return None
        return (pt[0], (-pt[1]) % self.p)

    def add(self, p1: Point, p2: Point) -> Point:
        if p1 is None:
            return p2
        if p2 is None:
            return p1
        x1, y1 = p1
        x2, y2 = p2
        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None
        if p1 == p2:
            lam = ((3 * x1 * x1 + self.a) * modinv((2 * y1) % self.p, self.p)) % self.p
        else:
            lam = ((y2 - y1) * modinv((x2 - x1) % self.p, self.p)) % self.p
        x3 = (lam * lam - x1 - x2) % self.p
        y3 = (lam * (x1 - x3) - y1) % self.p
        return (x3, y3)

    def scalar_mul(self, k: int, pt: Point | None = None) -> Point:
        base = self.g if pt is None else pt
        if base is None or k == 0:
            return None
        if k < 0:
            return self.scalar_mul(-k, self.negate(base))
        acc: Point = None
        addend: Point = base
        while k > 0:
            if k & 1:
                acc = self.add(acc, addend)
            addend = self.add(addend, addend)
            k >>= 1
        return acc


def ecdsa_sign(
    curve: ShortWeierstrassCurve, priv_d: int, msg_hash: int, nonce_k: int
) -> tuple[int, int]:
    """Toy ECDSA signature with explicit ephemeral nonce k."""
    k = nonce_k % curve.n
    if k == 0:
        raise ValueError("Nonce must be non-zero modulo curve order")
    pt = curve.scalar_mul(k)
    if pt is None:
        raise ValueError("Degenerate nonce produced point at infinity")
    r = pt[0] % curve.n
    if r == 0:
        raise ValueError("Degenerate r == 0; pick another nonce")
    s = (modinv(k, curve.n) * ((msg_hash % curve.n) + r * priv_d)) % curve.n
    if s == 0:
        raise ValueError("Degenerate s == 0; pick another nonce")
    return r, s


def ecdsa_sign_deterministic(
    curve: ShortWeierstrassCurve, priv_d: int, message: bytes
) -> tuple[int, int]:
    """Deterministic RFC 6979-style domain-separated nonce derivation defeating nonce reuse."""
    msg_hash = int.from_bytes(hashlib.sha256(message).digest(), "big") % curve.n
    key_bytes = priv_d.to_bytes((curve.n.bit_length() + 7) // 8, "big")
    counter = 0
    while True:
        tag = hmac.new(
            key_bytes,
            b"CHU-MTH121-DET-NONCE|" + message + counter.to_bytes(4, "big"),
            hashlib.sha256,
        ).digest()
        k = (int.from_bytes(tag, "big") % (curve.n - 1)) + 1
        try:
            return ecdsa_sign(curve, priv_d, msg_hash, k)
        except ValueError:
            counter += 1


def ecdsa_verify(
    curve: ShortWeierstrassCurve, pub_q: Point, msg_hash: int, sig: tuple[int, int]
) -> bool:
    """Verify toy ECDSA signature (r, s) against public key Q."""
    r, s = sig
    if pub_q is None or not curve.is_on_curve(pub_q):
        return False
    if not (1 <= r < curve.n and 1 <= s < curve.n):
        return False
    w = modinv(s, curve.n)
    u1 = ((msg_hash % curve.n) * w) % curve.n
    u2 = (r * w) % curve.n
    pt = curve.add(curve.scalar_mul(u1, curve.g), curve.scalar_mul(u2, pub_q))
    return pt is not None and (pt[0] % curve.n) == r


def recover_ecdsa_key_reused_nonce(
    n: int, z1: int, z2: int, sig1: tuple[int, int], sig2: tuple[int, int]
) -> tuple[int, int]:
    """Algebraically recover (nonce k, private key d) from two signatures sharing r."""
    r1, s1 = sig1
    r2, s2 = sig2
    if r1 != r2:
        raise ValueError("Signatures do not share the same r value")
    if s1 == s2:
        raise ValueError("Identical signatures cannot isolate nonce k")
    k = ((z1 - z2) * modinv((s1 - s2) % n, n)) % n
    d = ((s1 * k - z1) * modinv(r1, n)) % n
    return k, d


def _dot(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def _gram_schmidt(basis: list[list[int]]) -> tuple[list[list[Fraction]], list[list[Fraction]]]:
    m = len(basis)
    dim = len(basis[0])
    ortho: list[list[Fraction]] = []
    mu: list[list[Fraction]] = [[Fraction(0)] * m for _ in range(m)]
    for i in range(m):
        v = [Fraction(x) for x in basis[i]]
        for j in range(i):
            denom = _dot(ortho[j], ortho[j])
            if denom != 0:
                mu[i][j] = _dot(v, ortho[j]) / denom
                v = [v[k] - mu[i][j] * ortho[j][k] for k in range(dim)]
        ortho.append(v)
    return ortho, mu


def lll_reduce(basis: Sequence[Sequence[int]], delta: Fraction = Fraction(3, 4)) -> list[list[int]]:
    """Exact rational-arithmetic LLL lattice basis reduction for didactic low-dimension HNP."""
    b = [list(row) for row in basis]
    m = len(b)
    dim = len(b[0])
    ortho, mu = _gram_schmidt(b)
    k = 1
    while k < m:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > Fraction(1, 2):
                q = round(mu[k][j])
                b[k] = [b[k][c] - q * b[j][c] for c in range(dim)]
                ortho, mu = _gram_schmidt(b)
        lhs = _dot(ortho[k], ortho[k])
        rhs = (delta - mu[k][k - 1] * mu[k][k - 1]) * _dot(ortho[k - 1], ortho[k - 1])
        if lhs >= rhs:
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            ortho, mu = _gram_schmidt(b)
            k = max(k - 1, 1)
    return b


def recover_ecdsa_key_biased_nonces(
    curve: ShortWeierstrassCurve,
    pub_q: Point,
    samples: Sequence[tuple[int, tuple[int, int]]],
    nonce_bound: int,
) -> int | None:
    """Recover private key d from ECDSA signatures with MSB-biased nonces (0 < k_i < B) via LLL.

    Constructs the exact integer Kannan-embedded Hidden Number Problem lattice:
      - rows 0..m-1 : n^2 * e_i
      - row m       : (n * t_0, ..., n * t_{m-1}, B, 0)
      - row m+1     : (n * u_0, ..., n * u_{m-1}, 0, n * B)
    where t_i = r_i * s_i^(-1) mod n and u_i = z_i * s_i^(-1) mod n.
    """
    n = curve.n
    m = len(samples)
    if m < 2:
        raise ValueError("Need at least 2 biased signature samples")
    t_vals: list[int] = []
    u_vals: list[int] = []
    for z_i, (r_i, s_i) in samples:
        s_inv = modinv(s_i, n)
        t_vals.append((r_i * s_inv) % n)
        u_vals.append((z_i * s_inv) % n)

    basis: list[list[int]] = []
    for i in range(m):
        row = [0] * (m + 2)
        row[i] = n * n
        basis.append(row)
    basis.append([n * t for t in t_vals] + [nonce_bound, 0])
    basis.append([n * u for u in u_vals] + [0, n * nonce_bound])

    reduced = lll_reduce(basis)
    target_scale = n * nonce_bound
    for vec in reduced:
        if abs(vec[-1]) == target_scale and vec[-2] % nonce_bound == 0:
            sign = 1 if vec[-1] > 0 else -1
            cand_d = (sign * (vec[-2] // nonce_bound)) % n
            if cand_d != 0 and curve.scalar_mul(cand_d) == pub_q:
                return cand_d
            alt_d = (-cand_d) % n
            if alt_d != 0 and curve.scalar_mul(alt_d) == pub_q:
                return alt_d
    return None


@dataclass(frozen=True)
class MontgomeryCurve:
    """Toy Montgomery curve B*y^2 = x^3 + A*x^2 + x over prime field F_p.

    Supports both variable-time affine double-and-add and constant-time projective
    XZ Montgomery ladder for side-by-side invariant and operation-count verification.
    """

    p: int
    a: int
    b: int = 1

    @property
    def a24(self) -> int:
        return ((self.a + 2) * modinv(4, self.p)) % self.p

    def is_on_curve(self, pt: Point) -> bool:
        if pt is None:
            return True
        x, y = pt
        return (self.b * y * y - (x * x * x + self.a * x * x + x)) % self.p == 0

    def add_affine(self, p1: Point, p2: Point) -> Point:
        if p1 is None:
            return p2
        if p2 is None:
            return p1
        x1, y1 = p1
        x2, y2 = p2
        if x1 == x2 and (y1 + y2) % self.p == 0:
            return None
        if p1 == p2:
            if y1 % self.p == 0:
                return None
            lam = ((3 * x1 * x1 + 2 * self.a * x1 + 1) * modinv((2 * self.b * y1) % self.p, self.p)) % self.p
        else:
            lam = ((y2 - y1) * modinv((x2 - x1) % self.p, self.p)) % self.p
        x3 = (self.b * lam * lam - self.a - x1 - x2) % self.p
        y3 = (lam * (x1 - x3) - y1) % self.p
        return (x3, y3)

    def scalar_mul_naive(self, scalar: int, pt: Point) -> tuple[Point, int]:
        """Variable-time double-and-add returning (result_point, group_op_count)."""
        acc: Point = None
        addend = pt
        ops = 0
        k = scalar
        while k > 0:
            if k & 1:
                acc = self.add_affine(acc, addend)
                ops += 1
            addend = self.add_affine(addend, addend)
            ops += 1
            k >>= 1
        return acc, ops

    def _x_dbl_add(
        self, x1: int, x2: int, z2: int, x3: int, z3: int
    ) -> tuple[int, int, int, int]:
        """Single constant-time Montgomery ladder step (RFC 7748 differential add & double)."""
        p = self.p
        a_val = (x2 + z2) % p
        aa = (a_val * a_val) % p
        b_val = (x2 - z2) % p
        bb = (b_val * b_val) % p
        e = (aa - bb) % p
        c_val = (x3 + z3) % p
        d_val = (x3 - z3) % p
        da = (d_val * a_val) % p
        cb = (c_val * b_val) % p
        x5 = ((da + cb) * (da + cb)) % p
        z5 = (x1 * ((da - cb) * (da - cb) % p)) % p
        x4 = (aa * bb) % p
        z4 = (e * (bb + self.a24 * e)) % p
        return x4, z4, x5, z5

    def scalar_mul_ladder_x(
        self, scalar: int, x_coord: int, bit_length: int
    ) -> tuple[int, int]:
        """Constant-time RFC 7748-style XZ Montgomery ladder returning (x([scalar]P), step_count).

        Returns 0 when the projective Z coordinate vanishes (point at infinity).
        """
        x1 = x_coord % self.p
        x2, z2 = 1, 0
        x3, z3 = x1, 1
        swap = 0
        steps = 0
        for t in range(bit_length - 1, -1, -1):
            k_t = (scalar >> t) & 1
            swap ^= k_t
            x2, x3 = ct_cswap(swap, x2, x3)
            z2, z3 = ct_cswap(swap, z2, z3)
            swap = k_t
            x2, z2, x3, z3 = self._x_dbl_add(x1, x2, z2, x3, z3)
            steps += 1
        x2, x3 = ct_cswap(swap, x2, x3)
        z2, z3 = ct_cswap(swap, z2, z3)
        if z2 % self.p == 0:
            return 0, steps
        return (x2 * modinv(z2, self.p)) % self.p, steps

    def validate_prime_order_point(self, pt: Point, prime_order: int) -> bool:
        """Reject point at infinity, off-curve points, and non-prime-order torsion points."""
        if pt is None or not self.is_on_curve(pt):
            return False
        res, _ = self.scalar_mul_naive(prime_order, pt)
        return res is None


def clamp_scalar(scalar: int, cofactor: int) -> int:
    """Clear small-subgroup residues by forcing cofactor | scalar (RFC 7748 principle)."""
    if cofactor <= 0:
        raise ValueError("cofactor must be positive")
    return scalar - (scalar % cofactor)


def small_subgroup_recover_residues(
    curve: MontgomeryCurve,
    oracle_scalar: int,
    low_order_points: Sequence[tuple[Point, int]],
    clamped_cofactor: int | None = None,
) -> tuple[dict[int, int], int]:
    """Demonstrate Lim-Lee / small-subgroup confinement against an unclamped toy DH oracle.

    Given low-order points (Q_i, order_i) with pairwise coprime orders, queries the toy
    oracle [s]Q_i, solves each small discrete log s mod order_i, and recombines via CRT.
    If clamped_cofactor is enforced by the oracle, residues collapse to 0 mod factors dividing it.
    """
    effective_scalar = (
        clamp_scalar(oracle_scalar, clamped_cofactor)
        if clamped_cofactor is not None
        else oracle_scalar
    )
    residues: dict[int, int] = {}
    moduli: list[int] = []
    rems: list[int] = []
    for pt, order_i in low_order_points:
        target, _ = curve.scalar_mul_naive(effective_scalar, pt)
        cur: Point = None
        found = None
        for r in range(order_i):
            if cur == target:
                found = r
                break
            cur = curve.add_affine(cur, pt)
        if found is None:
            raise ValueError(f"Point does not have claimed order {order_i}")
        residues[order_i] = found
        moduli.append(order_i)
        rems.append(found)
    combined = crt_garner(rems, moduli)
    return residues, combined
