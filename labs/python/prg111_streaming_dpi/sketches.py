"""Streaming DPI probabilistic data structures & keyed-hash DoS defense (PRG-111).

Implements:
  - BloomFilter with optimal (m, k) sizing and keyed BLAKE2b double hashing
  - CountMinSketch with epsilon-delta guarantees and heavy-hitter queries
  - UnkeyedFlowTable (intentionally vulnerable to algorithmic hash-collision flooding)
    vs. KeyedFlowTable (secret-keyed BLAKE2b / HMAC SipHash-style protection)
"""
from __future__ import annotations

import hashlib
import hmac
import math
import secrets
from dataclasses import dataclass
from typing import Iterable


def _to_bytes(item: str | bytes) -> bytes:
    return item if isinstance(item, bytes) else item.encode("utf-8")


class BloomFilter:
    """Memory-bounded Bloom filter using keyed BLAKE2b Kirsch-Mitzenmacher double hashing."""

    def __init__(
        self,
        expected_items: int,
        fp_rate: float = 0.01,
        key: bytes | None = None,
    ) -> None:
        if expected_items <= 0 or not (0.0 < fp_rate < 1.0):
            raise ValueError("expected_items must be > 0 and fp_rate in (0, 1)")
        self.expected_items = expected_items
        self.target_fp_rate = fp_rate
        self.num_bits = max(8, int(math.ceil(-expected_items * math.log(fp_rate) / (math.log(2) ** 2))))
        self.num_hashes = max(1, int(round((self.num_bits / expected_items) * math.log(2))))
        self._bits = bytearray((self.num_bits + 7) // 8)
        self._key = key if key is not None else secrets.token_bytes(16)
        self.inserted_count = 0

    def _indices(self, item: str | bytes) -> list[int]:
        raw = _to_bytes(item)
        digest = hashlib.blake2b(raw, digest_size=16, key=self._key).digest()
        h1 = int.from_bytes(digest[:8], "little")
        h2 = int.from_bytes(digest[8:], "little") | 1
        return [(h1 + i * h2) % self.num_bits for i in range(self.num_hashes)]

    def add(self, item: str | bytes) -> None:
        for idx in self._indices(item):
            self._bits[idx >> 3] |= 1 << (idx & 7)
        self.inserted_count += 1

    def __contains__(self, item: str | bytes) -> bool:
        return all((self._bits[idx >> 3] >> (idx & 7)) & 1 for idx in self._indices(item))

    def theoretical_fp_rate(self) -> float:
        n = self.inserted_count
        return (1.0 - math.exp(-self.num_hashes * n / self.num_bits)) ** self.num_hashes


class CountMinSketch:
    """Count-Min Sketch guaranteeing f_hat(x) >= f(x) and P(f_hat(x) - f(x) <= eps*N) >= 1 - delta."""

    def __init__(
        self,
        epsilon: float = 0.01,
        delta: float = 0.01,
        key: bytes | None = None,
    ) -> None:
        if not (0.0 < epsilon < 1.0 and 0.0 < delta < 1.0):
            raise ValueError("epsilon and delta must lie in (0, 1)")
        self.epsilon = epsilon
        self.delta = delta
        self.width = max(4, int(math.ceil(math.e / epsilon)))
        self.depth = max(1, int(math.ceil(math.log(1.0 / delta))))
        self._key = key if key is not None else secrets.token_bytes(16)
        self._table: list[list[int]] = [[0] * self.width for _ in range(self.depth)]
        self.total_count = 0

    def _col(self, row: int, item: str | bytes) -> int:
        raw = row.to_bytes(2, "little") + b"|" + _to_bytes(item)
        digest = hashlib.blake2b(raw, digest_size=8, key=self._key).digest()
        return int.from_bytes(digest, "little") % self.width

    def update(self, item: str | bytes, count: int = 1) -> None:
        if count < 0:
            raise ValueError("Count-Min Sketch requires non-negative increments")
        for r in range(self.depth):
            self._table[r][self._col(r, item)] += count
        self.total_count += count

    def query(self, item: str | bytes) -> int:
        return min(self._table[r][self._col(r, item)] for r in range(self.depth))

    def heavy_hitters(self, candidates: Iterable[str | bytes], fraction: float) -> list[tuple[str | bytes, int]]:
        """Return candidate flows whose estimated count meets fraction * total_count."""
        threshold = fraction * self.total_count
        out: list[tuple[str | bytes, int]] = []
        seen: set[bytes] = set()
        for c in candidates:
            b = _to_bytes(c)
            if b in seen:
                continue
            seen.add(b)
            est = self.query(c)
            if est >= threshold:
                out.append((c, est))
        out.sort(key=lambda pair: pair[1], reverse=True)
        return out


@dataclass(frozen=True)
class BucketStats:
    """Hash-table load distribution telemetry for evaluating collision-DoS resilience."""

    num_buckets: int
    total_keys: int
    max_chain: int
    mean_nonempty_chain: float
    total_insert_probes: int


class _ChainedFlowTableBase:
    """Shared separate-chaining flow table base recording exact probe counts."""

    def __init__(self, num_buckets: int) -> None:
        if num_buckets <= 0:
            raise ValueError("num_buckets must be positive")
        self.num_buckets = num_buckets
        self._buckets: list[list[tuple[bytes, int]]] = [[] for _ in range(num_buckets)]
        self.total_keys = 0
        self.total_insert_probes = 0

    def _bucket_index(self, key: bytes) -> int:
        raise NotImplementedError

    def increment_flow(self, flow_id: str | bytes, packets: int = 1) -> int:
        key = _to_bytes(flow_id)
        bucket = self._buckets[self._bucket_index(key)]
        for idx, (existing_key, count) in enumerate(bucket):
            self.total_insert_probes += 1
            if existing_key == key:
                new_val = count + packets
                bucket[idx] = (existing_key, new_val)
                return new_val
        self.total_insert_probes += 1
        bucket.append((key, packets))
        self.total_keys += 1
        return packets

    def get_flow(self, flow_id: str | bytes) -> int:
        key = _to_bytes(flow_id)
        for existing_key, count in self._buckets[self._bucket_index(key)]:
            if existing_key == key:
                return count
        return 0

    def bucket_stats(self) -> BucketStats:
        lengths = [len(b) for b in self._buckets]
        nonempty = [x for x in lengths if x > 0]
        mean_ne = sum(nonempty) / len(nonempty) if nonempty else 0.0
        return BucketStats(
            num_buckets=self.num_buckets,
            total_keys=self.total_keys,
            max_chain=max(lengths) if lengths else 0,
            mean_nonempty_chain=mean_ne,
            total_insert_probes=self.total_insert_probes,
        )


class UnkeyedFlowTable(_ChainedFlowTableBase):
    """Toy unkeyed flow table intentionally vulnerable to hash-collision DoS."""

    def _bucket_index(self, key: bytes) -> int:
        acc = 0
        for byte in key:
            acc = (acc * 31 + byte) % self.num_buckets
        return acc


class KeyedFlowTable(_ChainedFlowTableBase):
    """Secret-keyed DPI flow table (SipHash-style keyed BLAKE2b / HMAC-SHA256) resisting collision DoS."""

    def __init__(
        self,
        num_buckets: int,
        secret_key: bytes | None = None,
        mode: str = "blake2b",
    ) -> None:
        super().__init__(num_buckets)
        if mode not in {"blake2b", "hmac_sha256"}:
            raise ValueError("mode must be 'blake2b' or 'hmac_sha256'")
        self._key = secret_key if secret_key is not None else secrets.token_bytes(16)
        self.mode = mode

    def _bucket_index(self, key: bytes) -> int:
        if self.mode == "blake2b":
            digest = hashlib.blake2b(key, digest_size=8, key=self._key).digest()
        else:
            digest = hmac.new(self._key, key, hashlib.sha256).digest()[:8]
        return int.from_bytes(digest, "little") % self.num_buckets


def craft_unkeyed_colliding_keys(num_buckets: int, count: int) -> list[bytes]:
    """Generate synthetic flow keys colliding into bucket 0 of UnkeyedFlowTable (educational test)."""
    # For base 31 modulo num_buckets, brute-scanning short synthetic tags finds collisions quickly.
    colliding: list[bytes] = []
    candidate = 0
    while len(colliding) < count:
        tag = f"flow-{candidate}".encode("ascii")
        acc = 0
        for b in tag:
            acc = (acc * 31 + b) % num_buckets
        if acc == 0:
            colliding.append(tag)
        candidate += 1
    return colliding
