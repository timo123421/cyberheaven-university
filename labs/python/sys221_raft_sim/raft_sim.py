"""Deterministic discrete-event Raft consensus simulator with partition chaos & safety checker (SYS-221).

Verifies four core Raft safety invariants across network partitions, message loss,
and node crashes/restarts:
  1. Election Safety (<= 1 leader per term)
  2. Log Matching (matching index+term implies identical prefixes)
  3. State Machine Safety (no two nodes commit differing commands at the same index)
  4. Leader Completeness (committed entries persist in all future leaders' logs)
"""
from __future__ import annotations

import heapq
import random
from dataclasses import dataclass, field
from enum import Enum
from typing import Any


class NodeRole(str, Enum):
    FOLLOWER = "FOLLOWER"
    CANDIDATE = "CANDIDATE"
    LEADER = "LEADER"


@dataclass(frozen=True)
class LogEntry:
    term: int
    index: int
    command: str | None


@dataclass
class RaftNode:
    node_id: int
    current_term: int = 0
    voted_for: int | None = None
    log: list[LogEntry] = field(default_factory=lambda: [LogEntry(term=0, index=0, command=None)])
    role: NodeRole = NodeRole.FOLLOWER
    commit_index: int = 0
    next_index: dict[int, int] = field(default_factory=dict)
    match_index: dict[int, int] = field(default_factory=dict)
    votes_received: set[int] = field(default_factory=set)
    election_deadline: int = 0
    heartbeat_deadline: int = 0
    crashed: bool = False
    committed_log: dict[int, LogEntry] = field(default_factory=dict)

    @property
    def last_log_index(self) -> int:
        return len(self.log) - 1

    @property
    def last_log_term(self) -> int:
        return self.log[-1].term


@dataclass(frozen=True)
class InvariantReport:
    election_safety: bool
    log_matching: bool
    state_machine_safety: bool
    leader_completeness: bool
    violations: tuple[str, ...]

    @property
    def all_ok(self) -> bool:
        return (
            self.election_safety
            and self.log_matching
            and self.state_machine_safety
            and self.leader_completeness
            and len(self.violations) == 0
        )


class RaftCluster:
    """Seeded discrete-event Raft cluster with partition, drop, and crash chaos injection."""

    HEARTBEAT_INTERVAL = 40
    ELECTION_MIN = 150
    ELECTION_MAX = 300
    NET_LATENCY_MIN = 5
    NET_LATENCY_MAX = 18

    def __init__(self, n_nodes: int = 5, seed: int = 42, drop_rate: float = 0.0) -> None:
        if n_nodes < 3 or n_nodes % 2 == 0:
            raise ValueError("Use an odd cluster size >= 3")
        self.n_nodes = n_nodes
        self.quorum = (n_nodes // 2) + 1
        self.rng = random.Random(seed)
        self.drop_rate = drop_rate
        self.tick = 0
        self._event_seq = 0
        self._queue: list[tuple[int, int, str, dict[str, Any]]] = []

        self.nodes: dict[int, RaftNode] = {i: RaftNode(node_id=i) for i in range(n_nodes)}
        # Blocked directed links (src, dst)
        self.blocked_links: set[tuple[int, int]] = set()
        # Audit trails for formal safety invariant checks
        self.leaders_by_term: dict[int, set[int]] = {}
        self.leader_election_snapshots: list[tuple[int, int, list[LogEntry]]] = []
        self.committed_in_term: list[tuple[int, LogEntry]] = []

        for node in self.nodes.values():
            self._reset_election_timer(node)

    def _next_seq(self) -> int:
        self._event_seq += 1
        return self._event_seq

    def _schedule(self, deliver_tick: int, kind: str, payload: dict[str, Any]) -> None:
        heapq.heappush(self._queue, (deliver_tick, self._next_seq(), kind, payload))

    def _reset_election_timer(self, node: RaftNode) -> None:
        deadline = self.tick + self.rng.randint(self.ELECTION_MIN, self.ELECTION_MAX)
        node.election_deadline = deadline
        self._schedule(deadline, "ELECTION_TIMEOUT", {"node_id": node.node_id, "deadline": deadline})

    def _schedule_heartbeat(self, node: RaftNode) -> None:
        deadline = self.tick + self.HEARTBEAT_INTERVAL
        node.heartbeat_deadline = deadline
        self._schedule(deadline, "HEARTBEAT", {"node_id": node.node_id, "term": node.current_term, "deadline": deadline})

    def _send(self, src: int, dst: int, rpc_type: str, payload: dict[str, Any]) -> None:
        if self.nodes[src].crashed or self.nodes[dst].crashed:
            return
        if (src, dst) in self.blocked_links:
            return
        if self.drop_rate > 0.0 and self.rng.random() < self.drop_rate:
            return
        latency = self.rng.randint(self.NET_LATENCY_MIN, self.NET_LATENCY_MAX)
        msg = dict(payload)
        msg["src"] = src
        msg["dst"] = dst
        self._schedule(self.tick + latency, rpc_type, msg)

    def partition(self, group_a: set[int] | list[int], group_b: set[int] | list[int]) -> None:
        """Sever bidirectional network traffic between group_a and group_b."""
        for a in group_a:
            for b in group_b:
                self.blocked_links.add((a, b))
                self.blocked_links.add((b, a))

    def heal_partitions(self) -> None:
        """Restore full network connectivity across all non-crashed nodes."""
        self.blocked_links.clear()

    def crash_node(self, node_id: int) -> None:
        """Simulate fail-stop node crash preserving persistent state (term, voted_for, log)."""
        self.nodes[node_id].crashed = True

    def restart_node(self, node_id: int) -> None:
        """Restart crashed node as FOLLOWER from its persistent Raft state."""
        node = self.nodes[node_id]
        node.crashed = False
        node.role = NodeRole.FOLLOWER
        node.votes_received.clear()
        node.commit_index = 0
        self._reset_election_timer(node)

    def current_leaders(self) -> list[int]:
        return [n.node_id for n in self.nodes.values() if not n.crashed and n.role == NodeRole.LEADER]

    def submit_command(self, command: str, preferred_leader: int | None = None) -> int | None:
        """Append a client command to a live leader's log; return leader_id or None."""
        leaders = self.current_leaders()
        if preferred_leader is not None:
            if preferred_leader not in leaders:
                return None
            leader = self.nodes[preferred_leader]
        else:
            if not leaders:
                return None
            # Pick highest-term live leader
            leader = max((self.nodes[lid] for lid in leaders), key=lambda n: n.current_term)
        idx = len(leader.log)
        leader.log.append(LogEntry(term=leader.current_term, index=idx, command=command))
        leader.match_index[leader.node_id] = idx
        leader.next_index[leader.node_id] = idx + 1
        self._broadcast_append_entries(leader)
        return leader.node_id

    def _become_follower(self, node: RaftNode, term: int) -> None:
        node.current_term = term
        node.role = NodeRole.FOLLOWER
        node.voted_for = None
        node.votes_received.clear()

    def _record_commit(self, node: RaftNode, new_commit: int) -> None:
        if new_commit <= node.commit_index:
            return
        for idx in range(node.commit_index + 1, new_commit + 1):
            entry = node.log[idx]
            node.committed_log[idx] = entry
            if node.role == NodeRole.LEADER:
                self.committed_in_term.append((node.current_term, entry))
        node.commit_index = new_commit

    def _start_election(self, node: RaftNode) -> None:
        node.current_term += 1
        node.role = NodeRole.CANDIDATE
        node.voted_for = node.node_id
        node.votes_received = {node.node_id}
        self._reset_election_timer(node)
        for peer_id in self.nodes:
            if peer_id != node.node_id:
                self._send(
                    node.node_id,
                    peer_id,
                    "REQUEST_VOTE",
                    {
                        "term": node.current_term,
                        "candidate_id": node.node_id,
                        "last_log_index": node.last_log_index,
                        "last_log_term": node.last_log_term,
                    },
                )

    def _become_leader(self, node: RaftNode) -> None:
        node.role = NodeRole.LEADER
        self.leaders_by_term.setdefault(node.current_term, set()).add(node.node_id)
        self.leader_election_snapshots.append((node.current_term, node.node_id, list(node.log)))
        next_idx = len(node.log)
        for peer_id in self.nodes:
            node.next_index[peer_id] = next_idx
            node.match_index[peer_id] = next_idx - 1 if peer_id == node.node_id else 0
        self._broadcast_append_entries(node)
        self._schedule_heartbeat(node)

    def _broadcast_append_entries(self, leader: RaftNode) -> None:
        for peer_id in self.nodes:
            if peer_id == leader.node_id:
                continue
            ni = min(leader.next_index.get(peer_id, len(leader.log)), len(leader.log))
            prev_idx = max(0, ni - 1)
            prev_term = leader.log[prev_idx].term
            entries = list(leader.log[ni:])
            self._send(
                leader.node_id,
                peer_id,
                "APPEND_ENTRIES",
                {
                    "term": leader.current_term,
                    "leader_id": leader.node_id,
                    "prev_log_index": prev_idx,
                    "prev_log_term": prev_term,
                    "entries": entries,
                    "leader_commit": leader.commit_index,
                },
            )

    def _advance_leader_commit(self, leader: RaftNode) -> None:
        for n in range(len(leader.log) - 1, leader.commit_index, -1):
            # Raft Figure 8 safety rule: only commit entries from current_term directly
            if leader.log[n].term != leader.current_term:
                continue
            replicated = sum(1 for pid in self.nodes if leader.match_index.get(pid, 0) >= n)
            if replicated >= self.quorum:
                self._record_commit(leader, n)
                break

    def _handle_request_vote(self, node: RaftNode, msg: dict[str, Any]) -> None:
        term = msg["term"]
        if term > node.current_term:
            self._become_follower(node, term)
        grant = False
        if term == node.current_term:
            can_vote = node.voted_for is None or node.voted_for == msg["candidate_id"]
            up_to_date = (msg["last_log_term"], msg["last_log_index"]) >= (
                node.last_log_term,
                node.last_log_index,
            )
            if can_vote and up_to_date:
                node.voted_for = msg["candidate_id"]
                grant = True
                self._reset_election_timer(node)
        self._send(
            node.node_id,
            msg["src"],
            "REQUEST_VOTE_REPLY",
            {"term": node.current_term, "vote_granted": grant},
        )

    def _handle_request_vote_reply(self, node: RaftNode, msg: dict[str, Any]) -> None:
        if msg["term"] > node.current_term:
            self._become_follower(node, msg["term"])
            self._reset_election_timer(node)
            return
        if node.role != NodeRole.CANDIDATE or msg["term"] != node.current_term:
            return
        if msg["vote_granted"]:
            node.votes_received.add(msg["src"])
            if len(node.votes_received) >= self.quorum:
                self._become_leader(node)

    def _handle_append_entries(self, node: RaftNode, msg: dict[str, Any]) -> None:
        term = msg["term"]
        if term < node.current_term:
            self._send(
                node.node_id,
                msg["src"],
                "APPEND_ENTRIES_REPLY",
                {"term": node.current_term, "success": False, "match_index": 0},
            )
            return
        if term > node.current_term:
            self._become_follower(node, term)
        elif node.role != NodeRole.FOLLOWER:
            # Preserve voted_for within the same term per Raft Figure 2.
            node.role = NodeRole.FOLLOWER
            node.votes_received.clear()
        self._reset_election_timer(node)

        prev_idx = msg["prev_log_index"]
        prev_term = msg["prev_log_term"]
        if prev_idx >= len(node.log) or node.log[prev_idx].term != prev_term:
            self._send(
                node.node_id,
                msg["src"],
                "APPEND_ENTRIES_REPLY",
                {"term": node.current_term, "success": False, "match_index": 0},
            )
            return

        entries: list[LogEntry] = msg["entries"]
        insert_pos = prev_idx + 1
        for offset, entry in enumerate(entries):
            idx = insert_pos + offset
            if idx < len(node.log):
                if node.log[idx].term != entry.term:
                    node.log = node.log[:idx]
                    node.log.append(entry)
            else:
                node.log.append(entry)

        if msg["leader_commit"] > node.commit_index:
            self._record_commit(node, min(msg["leader_commit"], len(node.log) - 1))

        self._send(
            node.node_id,
            msg["src"],
            "APPEND_ENTRIES_REPLY",
            {
                "term": node.current_term,
                "success": True,
                "match_index": prev_idx + len(entries),
            },
        )

    def _handle_append_entries_reply(self, node: RaftNode, msg: dict[str, Any]) -> None:
        if msg["term"] > node.current_term:
            self._become_follower(node, msg["term"])
            self._reset_election_timer(node)
            return
        if node.role != NodeRole.LEADER or msg["term"] != node.current_term:
            return
        peer = msg["src"]
        if msg["success"]:
            mi = msg["match_index"]
            if mi > node.match_index.get(peer, 0):
                node.match_index[peer] = mi
                node.next_index[peer] = mi + 1
            self._advance_leader_commit(node)
        else:
            node.next_index[peer] = max(1, node.next_index.get(peer, 1) - 1)

    def run_for(self, duration_ticks: int) -> None:
        """Advance discrete-event simulation by duration_ticks."""
        end_tick = self.tick + duration_ticks
        while self._queue and self._queue[0][0] <= end_tick:
            deliver_tick, _seq, kind, payload = heapq.heappop(self._queue)
            self.tick = deliver_tick
            if kind == "ELECTION_TIMEOUT":
                node = self.nodes[payload["node_id"]]
                if node.crashed or node.role == NodeRole.LEADER:
                    continue
                if payload["deadline"] != node.election_deadline:
                    continue
                self._start_election(node)
            elif kind == "HEARTBEAT":
                node = self.nodes[payload["node_id"]]
                if node.crashed or node.role != NodeRole.LEADER:
                    continue
                if payload["term"] != node.current_term or payload["deadline"] != node.heartbeat_deadline:
                    continue
                self._broadcast_append_entries(node)
                self._schedule_heartbeat(node)
            elif kind == "REQUEST_VOTE":
                node = self.nodes[payload["dst"]]
                if not node.crashed:
                    self._handle_request_vote(node, payload)
            elif kind == "REQUEST_VOTE_REPLY":
                node = self.nodes[payload["dst"]]
                if not node.crashed:
                    self._handle_request_vote_reply(node, payload)
            elif kind == "APPEND_ENTRIES":
                node = self.nodes[payload["dst"]]
                if not node.crashed:
                    self._handle_append_entries(node, payload)
            elif kind == "APPEND_ENTRIES_REPLY":
                node = self.nodes[payload["dst"]]
                if not node.crashed:
                    self._handle_append_entries_reply(node, payload)
        self.tick = end_tick

    def check_invariants(self) -> InvariantReport:
        """Verify Election Safety, Log Matching, State Machine Safety, and Leader Completeness."""
        violations: list[str] = []

        # 1. Election Safety: <= 1 leader per term
        elec_ok = True
        for term, leaders in self.leaders_by_term.items():
            if len(leaders) > 1:
                elec_ok = False
                violations.append(f"ElectionSafety violation in term {term}: leaders={sorted(leaders)}")

        # 2. Log Matching: matching (index, term) implies identical prefixes
        log_ok = True
        node_list = list(self.nodes.values())
        for i in range(len(node_list)):
            for j in range(i + 1, len(node_list)):
                na, nb = node_list[i], node_list[j]
                shared = min(len(na.log), len(nb.log))
                for idx in range(1, shared):
                    if na.log[idx].term == nb.log[idx].term:
                        if na.log[: idx + 1] != nb.log[: idx + 1]:
                            log_ok = False
                            violations.append(
                                f"LogMatching violation between nodes {na.node_id} and {nb.node_id} at index {idx}"
                            )
                            break

        # 3. State Machine Safety: identical committed entry per log index across all nodes
        sm_ok = True
        committed_by_idx: dict[int, LogEntry] = {}
        for node in node_list:
            for idx, entry in node.committed_log.items():
                prev = committed_by_idx.get(idx)
                if prev is None:
                    committed_by_idx[idx] = entry
                elif prev != entry:
                    sm_ok = False
                    violations.append(
                        f"StateMachineSafety violation at index {idx}: {prev} vs {entry} on node {node.node_id}"
                    )

        # 4. Leader Completeness: every entry committed in term T appears in every leader for term > T
        lc_ok = True
        for commit_term, entry in self.committed_in_term:
            for leader_term, leader_id, leader_log in self.leader_election_snapshots:
                if leader_term > commit_term:
                    if entry.index >= len(leader_log) or leader_log[entry.index] != entry:
                        lc_ok = False
                        violations.append(
                            f"LeaderCompleteness violation: entry {entry} committed in term {commit_term} "
                            f"missing from leader {leader_id} in term {leader_term}"
                        )

        return InvariantReport(
            election_safety=elec_ok,
            log_matching=log_ok,
            state_machine_safety=sm_ok,
            leader_completeness=lc_ok,
            violations=tuple(violations),
        )
