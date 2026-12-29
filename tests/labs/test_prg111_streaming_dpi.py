"""Pytest suite for PRG-111 Streaming DPI Sketches & Hash-Collision DoS Defense Lab."""
from __future__ import annotations

import numpy as np

from labs.python.prg111_streaming_dpi import (
    BloomFilter,
    CountMinSketch,
    KeyedFlowTable,
    UnkeyedFlowTable,
    craft_unkeyed_colliding_keys,
)


def test_bloom_filter_zero_false_negatives_and_bounded_fpr() -> None:
    bf = BloomFilter(expected_items=1000, fp_rate=0.02, key=b"chu-prg111-bloom")
    inserted = [f"10.0.{i // 256}.{i % 256}:443" for i in range(1000)]
    for flow in inserted:
        bf.add(flow)

    # Zero false negatives invariant
    assert all(flow in bf for flow in inserted)

    # Empirical false-positive rate stays close to target 2%
    probes = [f"192.168.{i // 256}.{i % 256}:8443" for i in range(4000)]
    fp_count = sum(1 for p in probes if p in bf)
    emp_fpr = fp_count / len(probes)
    assert emp_fpr < 0.04
    assert bf.theoretical_fp_rate() < 0.03


def test_count_min_sketch_bounds_and_heavy_hitters() -> None:
    cms = CountMinSketch(epsilon=0.005, delta=0.01, key=b"chu-prg111-cms00")
    rng = np.random.default_rng(77)

    exact_counts: dict[str, int] = {}
    # Inject 3 heavy-hitter flows + 200 background flows
    heavy = ["flow-heavy-A", "flow-heavy-B", "flow-heavy-C"]
    for h, cnt in zip(heavy, (900, 700, 500)):
        cms.update(h, cnt)
        exact_counts[h] = cnt

    for i in range(200):
        key = f"bg-flow-{i}"
        cnt = int(rng.integers(1, 25))
        cms.update(key, cnt)
        exact_counts[key] = cnt

    # Count-Min Sketch never underestimates true frequency
    for k, true_cnt in exact_counts.items():
        est = cms.query(k)
        assert est >= true_cnt
        assert est - true_cnt <= cms.epsilon * cms.total_count + 5

    top = cms.heavy_hitters(exact_counts.keys(), fraction=0.08)
    top_keys = [k for k, _ in top]
    assert set(heavy).issubset(set(top_keys))


def test_keyed_flow_table_defeats_hash_collision_dos() -> None:
    num_buckets = 128
    colliding_keys = craft_unkeyed_colliding_keys(num_buckets=num_buckets, count=200)

    unkeyed = UnkeyedFlowTable(num_buckets=num_buckets)
    keyed_b2 = KeyedFlowTable(num_buckets=num_buckets, secret_key=b"boot-epoch-key01", mode="blake2b")
    keyed_hmac = KeyedFlowTable(num_buckets=num_buckets, secret_key=b"boot-epoch-key02", mode="hmac_sha256")

    for k in colliding_keys:
        unkeyed.increment_flow(k, 1)
        keyed_b2.increment_flow(k, 1)
        keyed_hmac.increment_flow(k, 1)

    s_unkeyed = unkeyed.bucket_stats()
    s_b2 = keyed_b2.bucket_stats()
    s_hmac = keyed_hmac.bucket_stats()

    # Unkeyed table collapses completely into a single O(N) chain (200 keys -> ~20,100 probes)
    assert s_unkeyed.max_chain == 200
    assert s_unkeyed.total_insert_probes == 200 * 201 // 2

    # Keyed tables preserve near-uniform O(1) bucket distribution on the exact same adversarial keys
    assert s_b2.max_chain <= 10
    assert s_hmac.max_chain <= 10
    assert s_b2.total_insert_probes < s_unkeyed.total_insert_probes / 20
    assert keyed_b2.get_flow(colliding_keys[0]) == 1
    assert keyed_hmac.get_flow(colliding_keys[-1]) == 1
