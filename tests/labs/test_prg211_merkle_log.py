"""Pytest suite for PRG-211 Merkle Transparency Log Lab."""
from __future__ import annotations

from labs.python.prg211_merkle_log import (
    MerkleTransparencyLog,
    hash_leaf,
    hash_node,
    verify_consistency_proof,
    verify_inclusion_proof,
)


def test_inclusion_proofs_exhaustive_across_tree_sizes() -> None:
    entries = [f"chu-log-event-{i}".encode("utf-8") for i in range(25)]
    log = MerkleTransparencyLog(entries)

    for size in (1, 2, 3, 4, 5, 7, 8, 9, 15, 16, 17, 25):
        root = log.root(size)
        for idx in range(size):
            proof = log.inclusion_proof(idx, tree_size=size)
            assert proof.root_hash == root
            assert verify_inclusion_proof(entries[idx], idx, size, proof.audit_path, root)


def test_consistency_proofs_exhaustive_all_pairs() -> None:
    entries = [f"record-{i}".encode("utf-8") for i in range(20)]
    log = MerkleTransparencyLog(entries)

    for m in range(1, 21):
        for n in range(m, 21):
            cp = log.consistency_proof(m, n)
            assert verify_consistency_proof(m, n, cp.first_root, cp.second_root, cp.proof_hashes)


def test_domain_separation_and_tamper_detection() -> None:
    entries = [f"sbom-attestation-{i}".encode("utf-8") for i in range(10)]
    log = MerkleTransparencyLog(entries)
    proof = log.inclusion_proof(4)

    # 1. Leaf byte tampering is immediately rejected
    assert not verify_inclusion_proof(
        b"sbom-attestation-4-tampered", 4, len(entries), proof.audit_path, proof.root_hash
    )

    # 2. Index mismatch is rejected
    assert not verify_inclusion_proof(
        entries[4], 5, len(entries), proof.audit_path, proof.root_hash
    )

    # 3. Single-bit flip in proof path is rejected
    corrupted_path = list(proof.audit_path)
    first_h = bytearray(corrupted_path[0])
    first_h[0] ^= 0x01
    corrupted_path[0] = bytes(first_h)
    assert not verify_inclusion_proof(entries[4], 4, len(entries), corrupted_path, proof.root_hash)

    # 4. Second-preimage domain separation: leaf(left || right) != node(left, right)
    left = hash_leaf(entries[0])
    right = hash_leaf(entries[1])
    assert hash_leaf(left + right) != hash_node(left, right)

    # 5. History rewrite (equivocation) causes consistency proof verification to fail
    old_root = log.root(5)
    rewritten_entries = list(entries)
    rewritten_entries[2] = b"sbom-attestation-2-rewritten"
    forked_log = MerkleTransparencyLog(rewritten_entries)
    forked_cp = forked_log.consistency_proof(5, 10)
    # Proof was computed against forked_log's prefix, so verifying against honest old_root fails
    assert not verify_consistency_proof(5, 10, old_root, forked_cp.second_root, forked_cp.proof_hashes)
