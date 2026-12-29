"""Pytest suite for SYS-221 Deterministic Discrete-Event Raft Consensus Simulation Lab."""
from __future__ import annotations

from labs.python.sys221_raft_sim import LogEntry, RaftCluster


def test_raft_normal_election_and_replication() -> None:
    cluster = RaftCluster(n_nodes=5, seed=42)
    cluster.run_for(500)
    leaders = cluster.current_leaders()
    assert len(leaders) == 1

    for idx in range(1, 6):
        lid = cluster.submit_command(f"set x={idx}")
        assert lid is not None
        cluster.run_for(120)

    cluster.run_for(300)
    for node in cluster.nodes.values():
        assert node.commit_index >= 5
        assert [e.command for e in node.log[1:6]] == [f"set x={i}" for i in range(1, 6)]

    report = cluster.check_invariants()
    assert report.all_ok, report.violations


def test_raft_network_partition_chaos_and_reconciliation() -> None:
    cluster = RaftCluster(n_nodes=5, seed=101)
    cluster.run_for(500)
    old_leaders = cluster.current_leaders()
    assert len(old_leaders) == 1
    old_leader = old_leaders[0]

    # Commit initial baseline command before partition
    assert cluster.submit_command("init-policy") is not None
    cluster.run_for(250)

    # Split cluster into minority [old_leader, partner] vs majority (3 nodes)
    others = [nid for nid in cluster.nodes if nid != old_leader]
    minority = [old_leader, others[0]]
    majority = others[1:]
    cluster.partition(minority, majority)

    # Old leader in minority receives client command but CANNOT commit it
    old_commit_before = cluster.nodes[old_leader].commit_index
    cluster.submit_command("stale-minority-cmd", preferred_leader=old_leader)
    cluster.run_for(600)
    assert cluster.nodes[old_leader].commit_index == old_commit_before

    # Majority partition elects a new leader in a strictly higher term and commits new commands
    maj_leaders = [nid for nid in cluster.current_leaders() if nid in majority]
    assert len(maj_leaders) == 1
    new_leader = maj_leaders[0]
    assert cluster.nodes[new_leader].current_term > cluster.nodes[old_leader].current_term

    assert cluster.submit_command("maj-cmd-1", preferred_leader=new_leader) == new_leader
    cluster.run_for(200)
    assert cluster.submit_command("maj-cmd-2", preferred_leader=new_leader) == new_leader
    cluster.run_for(300)
    assert cluster.nodes[new_leader].commit_index >= 3

    # Heal network: old leader steps down, discards uncommitted stale entry, and converges
    cluster.heal_partitions()
    cluster.run_for(500)
    canonical_cmds = [e.command for e in cluster.nodes[new_leader].log[1:]]
    assert "stale-minority-cmd" not in canonical_cmds
    assert "maj-cmd-1" in canonical_cmds and "maj-cmd-2" in canonical_cmds
    for node in cluster.nodes.values():
        assert [e.command for e in node.log[1:]] == canonical_cmds

    report = cluster.check_invariants()
    assert report.all_ok, report.violations


def test_raft_multi_seed_crash_drop_chaos_and_negative_checker_test() -> None:
    for seed in (7, 19, 31):
        cluster = RaftCluster(n_nodes=5, seed=seed, drop_rate=0.05)
        cluster.run_for(500)
        cluster.submit_command(f"cmd-a-{seed}")
        cluster.run_for(250)
        cluster.crash_node(0)
        cluster.partition([1, 2], [3, 4])
        cluster.run_for(400)
        cluster.heal_partitions()
        cluster.restart_node(0)
        cluster.run_for(600)
        cluster.submit_command(f"cmd-b-{seed}")
        cluster.run_for(400)
        report = cluster.check_invariants()
        assert report.all_ok, report.violations

    # Negative check: invariant checker catches artificially injected Election Safety + Log Matching faults
    bad = RaftCluster(n_nodes=3, seed=5)
    bad.leaders_by_term[1] = {0, 1}
    bad.nodes[0].log.append(LogEntry(term=1, index=1, command="A"))
    bad.nodes[0].log.append(LogEntry(term=2, index=2, command="X"))
    bad.nodes[1].log.append(LogEntry(term=1, index=1, command="B"))
    bad.nodes[1].log.append(LogEntry(term=2, index=2, command="X"))
    bad_report = bad.check_invariants()
    assert not bad_report.election_safety
    assert not bad_report.log_matching
    assert not bad_report.all_ok
