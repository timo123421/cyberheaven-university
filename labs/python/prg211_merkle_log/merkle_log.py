"""RFC 6962 / RFC 9162 domain-separated append-only Merkle transparency log (PRG-211).

Implements domain-separated SHA-256 hashing (0x00 leaves / 0x01 internal nodes;
RFC 6962 was obsoleted by RFC 9162, which retains identical domain separation),
logarithmic inclusion proofs, append-only consistency proofs, and standalone verifiers.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Sequence


def hash_leaf(data: bytes) -> bytes:
    """Domain-separated RFC 6962 / RFC 9162 leaf digest: SHA-256(0x00 || data)."""
    return hashlib.sha256(b"\x00" + data).digest()


def hash_node(left: bytes, right: bytes) -> bytes:
    """Domain-separated RFC 6962 / RFC 9162 internal node digest: SHA-256(0x01 || left || right)."""
    return hashlib.sha256(b"\x01" + left + right).digest()


def _largest_power_of_two_less_than(n: int) -> int:
    """Return largest k = 2^p strictly less than n (for n >= 2)."""
    return 1 << ((n - 1).bit_length() - 1)


@dataclass(frozen=True)
class InclusionProof:
    """Merkle audit path proving entry inclusion at index inside a tree of size tree_size."""

    leaf_index: int
    tree_size: int
    root_hash: bytes
    audit_path: tuple[bytes, ...]


@dataclass(frozen=True)
class ConsistencyProof:
    """Merkle consistency proof showing tree(first_size) is an append-only prefix of tree(second_size)."""

    first_size: int
    second_size: int
    first_root: bytes
    second_root: bytes
    proof_hashes: tuple[bytes, ...]


class MerkleTransparencyLog:
    """Append-only cryptographic transparency log with inclusion & consistency proofs."""

    def __init__(self, entries: Sequence[bytes] | None = None) -> None:
        self._entries: list[bytes] = []
        self._leaf_hashes: list[bytes] = []
        if entries:
            for item in entries:
                self.append(item)

    def __len__(self) -> int:
        return len(self._entries)

    def append(self, entry: bytes) -> int:
        """Append raw entry bytes to the log and return its 0-based leaf index."""
        idx = len(self._entries)
        self._entries.append(bytes(entry))
        self._leaf_hashes.append(hash_leaf(entry))
        return idx

    def _mth(self, start: int, end: int) -> bytes:
        """Compute Merkle Tree Hash over leaf range [start, end)."""
        length = end - start
        if length <= 0:
            return hashlib.sha256(b"").digest()
        if length == 1:
            return self._leaf_hashes[start]
        k = _largest_power_of_two_less_than(length)
        return hash_node(self._mth(start, start + k), self._mth(start + k, end))

    def root(self, tree_size: int | None = None) -> bytes:
        """Return SHA-256 Merkle root hash at tree_size (defaults to current log length)."""
        n = len(self._entries) if tree_size is None else tree_size
        if not (0 <= n <= len(self._entries)):
            raise ValueError(f"Invalid tree_size {n} for log of length {len(self._entries)}")
        return self._mth(0, n)

    def _inclusion_path(self, m: int, start: int, end: int) -> list[bytes]:
        length = end - start
        if length == 1:
            return []
        k = _largest_power_of_two_less_than(length)
        if m < k:
            return self._inclusion_path(m, start, start + k) + [self._mth(start + k, end)]
        return self._inclusion_path(m - k, start + k, end) + [self._mth(start, start + k)]

    def inclusion_proof(self, index: int, tree_size: int | None = None) -> InclusionProof:
        """Generate RFC 6962 / RFC 9162 inclusion proof for leaf at index under tree_size."""
        n = len(self._entries) if tree_size is None else tree_size
        if not (0 < n <= len(self._entries)):
            raise ValueError("tree_size must be in 1..len(log)")
        if not (0 <= index < n):
            raise IndexError(f"leaf index {index} out of range for tree_size {n}")
        path = tuple(self._inclusion_path(index, 0, n))
        return InclusionProof(
            leaf_index=index,
            tree_size=n,
            root_hash=self._mth(0, n),
            audit_path=path,
        )

    def _subproof(self, m: int, start: int, end: int, complete: bool) -> list[bytes]:
        n = end - start
        if m == n:
            return [] if complete else [self._mth(start, end)]
        k = _largest_power_of_two_less_than(n)
        if m <= k:
            return self._subproof(m, start, start + k, complete) + [self._mth(start + k, end)]
        return self._subproof(m - k, start + k, end, False) + [self._mth(start, start + k)]

    def consistency_proof(self, first_size: int, second_size: int | None = None) -> ConsistencyProof:
        """Generate RFC 6962 / RFC 9162 append-only consistency proof from first_size to second_size."""
        n = len(self._entries) if second_size is None else second_size
        if not (1 <= first_size <= n <= len(self._entries)):
            raise ValueError(f"Require 1 <= first_size ({first_size}) <= second_size ({n}) <= {len(self._entries)}")
        hashes = tuple(self._subproof(first_size, 0, n, True))
        return ConsistencyProof(
            first_size=first_size,
            second_size=n,
            first_root=self._mth(0, first_size),
            second_root=self._mth(0, n),
            proof_hashes=hashes,
        )


def verify_inclusion_proof(
    entry: bytes,
    leaf_index: int,
    tree_size: int,
    audit_path: Sequence[bytes],
    expected_root: bytes,
) -> bool:
    """Verify RFC 6962 / RFC 9162 inclusion proof for entry at leaf_index against expected_root."""
    if tree_size <= 0 or not (0 <= leaf_index < tree_size):
        return False
    fn = leaf_index
    sn = tree_size - 1
    r = hash_leaf(entry)
    for p in audit_path:
        if sn == 0:
            return False
        if (fn & 1) == 1 or fn == sn:
            r = hash_node(p, r)
            while fn != 0 and (fn & 1) == 0:
                fn >>= 1
                sn >>= 1
        else:
            r = hash_node(r, p)
        fn >>= 1
        sn >>= 1
    return sn == 0 and r == expected_root


def verify_consistency_proof(
    first_size: int,
    second_size: int,
    first_root: bytes,
    second_root: bytes,
    proof_hashes: Sequence[bytes],
) -> bool:
    """Verify RFC 6962 / RFC 9162 consistency proof confirming append-only history extension."""
    if first_size <= 0 or second_size < first_size:
        return False
    if first_size == second_size:
        return len(proof_hashes) == 0 and first_root == second_root
    if not proof_hashes:
        return False

    fn = first_size - 1
    sn = second_size - 1
    while (fn & 1) == 1:
        fn >>= 1
        sn >>= 1

    if fn == 0:
        # first_size is a power of 2: first_root itself is the initial subtree root.
        fr = first_root
        sr = first_root
        start_idx = 0
    else:
        fr = proof_hashes[0]
        sr = proof_hashes[0]
        start_idx = 1

    for c in proof_hashes[start_idx:]:
        if sn == 0:
            return False
        if (fn & 1) == 1 or fn == sn:
            fr = hash_node(c, fr)
            sr = hash_node(c, sr)
            while fn != 0 and (fn & 1) == 0:
                fn >>= 1
                sn >>= 1
        else:
            sr = hash_node(sr, c)
        fn >>= 1
        sn >>= 1
    return sn == 0 and fr == first_root and sr == second_root
