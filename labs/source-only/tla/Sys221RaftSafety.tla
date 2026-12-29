(* STATUS: Source-only — NOT compiled or mechanically checked on this machine (toolchain not installed) *)
(* Course: SYS-221 (Distributed Systems, Cloud Control Planes & Zero-Trust) *)
(* Target Toolchain: TLA+ / TLC Model Checker *)

--------------------------- MODULE Sys221RaftSafety ---------------------------
EXTENDS Naturals, Sequences, FiniteSets, TLC

CONSTANTS
    Server,         \* Set of server identifiers, e.g. {s1, s2, s3}
    Value,          \* Set of client command values, e.g. {v1, v2}
    MaxTerm,        \* State-space bound on term numbers for finite TLC checking
    MaxLogLen,      \* State-space bound on log length for finite TLC checking
    Nil             \* Model value meaning "no vote cast" (distinct from every Server)

VARIABLES
    currentTerm,    \* [Server -> Nat]
    state,          \* [Server -> {"Follower", "Candidate", "Leader"}]
    votedFor,       \* [Server -> Server \cup {Nil}]
    log,            \* [Server -> Seq([term : Nat, value : Value])]
    commitIndex,    \* [Server -> Nat]
    votesGranted,   \* [Server -> SUBSET Server]
    elections,      \* Historical set of [eterm, eleader, elog, ecommitted] election records
    messages        \* Set of in-flight network RPC messages (lossy, reorderable bag)

vars == <<currentTerm, state, votedFor, log, commitIndex, votesGranted, elections, messages>>

Quorum == {Q \in SUBSET Server : 2 * Cardinality(Q) > Cardinality(Server)}

LastTerm(xlog) == IF Len(xlog) = 0 THEN 0 ELSE xlog[Len(xlog)].term

Min(a, b) == IF a <= b THEN a ELSE b

Max(a, b) == IF a >= b THEN a ELSE b

\* Raft §5.3 conflict-only log merge: preserves existing entries unless an index conflicts
\* in term; stale/reordered prefix or empty heartbeats never truncate committed entries.
MergeLog(curLog, prevIdx, entries) ==
    IF Len(entries) = 0 THEN
        curLog
    ELSE
        LET conflicts == { k \in 1..Len(entries) :
                             /\ prevIdx + k <= Len(curLog)
                             /\ curLog[prevIdx + k].term /= entries[k].term }
        IN
        IF conflicts /= {} THEN
            LET firstConflict == CHOOSE k \in conflicts : \A j \in conflicts : k <= j
            IN SubSeq(curLog, 1, prevIdx + firstConflict - 1) \o
               SubSeq(entries, firstConflict, Len(entries))
        ELSE IF prevIdx + Len(entries) > Len(curLog) THEN
            curLog \o SubSeq(entries, Len(curLog) - prevIdx + 1, Len(entries))
        ELSE
            curLog

\* Every (index, entry) pair that some server has already marked committed.
CommittedEntries ==
    UNION { { [idx |-> k, entry |-> log[s][k]] : k \in 1..commitIndex[s] } : s \in Server }

LogUpToDate(cLastTerm, cLastIdx, sLog) ==
    \/ cLastTerm > LastTerm(sLog)
    \/ /\ cLastTerm = LastTerm(sLog)
       /\ cLastIdx >= Len(sLog)

-----------------------------------------------------------------------------
(* Initial State *)

Init ==
    /\ currentTerm  = [s \in Server |-> 0]
    /\ state        = [s \in Server |-> "Follower"]
    /\ votedFor     = [s \in Server |-> Nil]
    /\ log          = [s \in Server |-> <<>>]
    /\ commitIndex  = [s \in Server |-> 0]
    /\ votesGranted = [s \in Server |-> {}]
    /\ elections    = {}
    /\ messages     = {}

-----------------------------------------------------------------------------
(* Election & Replication Actions *)

Timeout(i) ==
    /\ state[i] \in {"Follower", "Candidate"}
    /\ currentTerm[i] < MaxTerm
    /\ currentTerm'  = [currentTerm EXCEPT ![i] = @ + 1]
    /\ state'        = [state EXCEPT ![i] = "Candidate"]
    /\ votedFor'     = [votedFor EXCEPT ![i] = i]
    /\ votesGranted' = [votesGranted EXCEPT ![i] = {i}]
    /\ messages'     = messages \cup
                       {[mtype        |-> "RequestVoteRequest",
                         mterm        |-> currentTerm[i] + 1,
                         mlastLogTerm |-> LastTerm(log[i]),
                         mlastLogIdx  |-> Len(log[i]),
                         msource      |-> i,
                         mdest        |-> j] : j \in Server \ {i}}
    /\ UNCHANGED <<log, commitIndex, elections>>

HandleRequestVoteRequest(i, m) ==
    /\ m.mtype = "RequestVoteRequest"
    /\ m.mdest = i
    /\ LET stepDown == m.mterm > currentTerm[i]
           effTerm  == IF stepDown THEN m.mterm ELSE currentTerm[i]
           effVote  == IF stepDown THEN Nil ELSE votedFor[i]
           canGrant == /\ m.mterm = effTerm
                       /\ effVote \in {Nil, m.msource}
                       /\ LogUpToDate(m.mlastLogTerm, m.mlastLogIdx, log[i])
       IN
       /\ currentTerm' = [currentTerm EXCEPT ![i] = effTerm]
       /\ state'       = [state EXCEPT ![i] = IF stepDown THEN "Follower" ELSE @]
       /\ votedFor'    = [votedFor EXCEPT ![i] = IF canGrant THEN m.msource ELSE effVote]
       /\ votesGranted' = [votesGranted EXCEPT ![i] = IF stepDown THEN {} ELSE @]
       /\ messages'    = messages \cup
                         {[mtype        |-> "RequestVoteResponse",
                           mterm        |-> effTerm,
                           mvoteGranted |-> canGrant,
                           msource      |-> i,
                           mdest        |-> m.msource]}
       /\ UNCHANGED <<log, commitIndex, elections>>

HandleRequestVoteResponse(i, m) ==
    /\ m.mtype = "RequestVoteResponse"
    /\ m.mdest = i
    /\ IF m.mterm > currentTerm[i] THEN
           /\ currentTerm'  = [currentTerm EXCEPT ![i] = m.mterm]
           /\ state'        = [state EXCEPT ![i] = "Follower"]
           /\ votedFor'     = [votedFor EXCEPT ![i] = Nil]
           /\ votesGranted' = [votesGranted EXCEPT ![i] = {}]
           /\ UNCHANGED <<log, commitIndex, elections, messages>>
       ELSE IF /\ m.mterm = currentTerm[i]
               /\ state[i] = "Candidate"
               /\ m.mvoteGranted THEN
           /\ votesGranted' = [votesGranted EXCEPT ![i] = @ \cup {m.msource}]
           /\ UNCHANGED <<currentTerm, state, votedFor, log, commitIndex, elections, messages>>
       ELSE
           UNCHANGED vars

BecomeLeader(i) ==
    /\ state[i] = "Candidate"
    /\ votesGranted[i] \in Quorum
    /\ state'     = [state EXCEPT ![i] = "Leader"]
    /\ elections' = elections \cup
                       {[eterm      |-> currentTerm[i],
                         eleader    |-> i,
                         elog       |-> log[i],
                         ecommitted |-> IF ~\E e \in elections : e.eterm > currentTerm[i]
                                          THEN CommittedEntries
                                          ELSE {}]}
    /\ UNCHANGED <<currentTerm, votedFor, log, commitIndex, votesGranted, messages>>

ClientRequest(i, v) ==
    /\ state[i] = "Leader"
    /\ Len(log[i]) < MaxLogLen
    /\ log' = [log EXCEPT ![i] = Append(@, [term |-> currentTerm[i], value |-> v])]
    /\ UNCHANGED <<currentTerm, state, votedFor, commitIndex, votesGranted, elections, messages>>

SendAppendEntries(i, j) ==
    /\ state[i] = "Leader"
    /\ i /= j
    /\ \E prevIdx \in 0..Len(log[i]) :
        LET prevTerm == IF prevIdx = 0 THEN 0 ELSE log[i][prevIdx].term
            entries  == SubSeq(log[i], prevIdx + 1, Len(log[i]))
        IN
        messages' = messages \cup
                    {[mtype         |-> "AppendEntriesRequest",
                      mterm         |-> currentTerm[i],
                      mprevLogIdx   |-> prevIdx,
                      mprevLogTerm  |-> prevTerm,
                      mentries      |-> entries,
                      mcommitIndex  |-> commitIndex[i],
                      msource       |-> i,
                      mdest         |-> j]}
    /\ UNCHANGED <<currentTerm, state, votedFor, log, commitIndex, votesGranted, elections>>

HandleAppendEntriesRequest(i, m) ==
    /\ m.mtype = "AppendEntriesRequest"
    /\ m.mdest = i
    /\ IF m.mterm < currentTerm[i] THEN
           /\ messages' = messages \cup
                          {[mtype    |-> "AppendEntriesResponse",
                            mterm    |-> currentTerm[i],
                            msuccess |-> FALSE,
                            mmatch   |-> 0,
                            msource  |-> i,
                            mdest    |-> m.msource]}
           /\ UNCHANGED <<currentTerm, state, votedFor, log, commitIndex, votesGranted, elections>>
       ELSE
           LET logOk == \/ m.mprevLogIdx = 0
                        \/ /\ m.mprevLogIdx <= Len(log[i])
                           /\ log[i][m.mprevLogIdx].term = m.mprevLogTerm
               newLog == IF logOk
                         THEN MergeLog(log[i], m.mprevLogIdx, m.mentries)
                         ELSE log[i]
               lastNewIdx == m.mprevLogIdx + Len(m.mentries)
               newCommit == IF logOk /\ m.mcommitIndex > commitIndex[i]
                            THEN Max(commitIndex[i], Min(m.mcommitIndex, lastNewIdx))
                            ELSE commitIndex[i]
           IN
           /\ currentTerm'  = [currentTerm EXCEPT ![i] = m.mterm]
           /\ state'        = [state EXCEPT ![i] = "Follower"]
           /\ votedFor'     = [votedFor EXCEPT ![i] = IF m.mterm > currentTerm[i] THEN Nil ELSE @]
           /\ votesGranted' = [votesGranted EXCEPT ![i] = IF m.mterm > currentTerm[i] THEN {} ELSE @]
           /\ log'          = [log EXCEPT ![i] = newLog]
           /\ commitIndex'  = [commitIndex EXCEPT ![i] = newCommit]
           /\ messages'     = messages \cup
                              {[mtype    |-> "AppendEntriesResponse",
                                mterm    |-> m.mterm,
                                msuccess |-> logOk,
                                mmatch   |-> IF logOk THEN lastNewIdx ELSE 0,
                                msource  |-> i,
                                mdest    |-> m.msource]}
           /\ UNCHANGED <<elections>>

AdvanceCommitIndex(i) ==
    /\ state[i] = "Leader"
    /\ \E idx \in (commitIndex[i] + 1)..Len(log[i]) :
        /\ log[i][idx].term = currentTerm[i]
        /\ \E Q \in Quorum :
            \A s \in Q :
                /\ Len(log[s]) >= idx
                /\ log[s][idx] = log[i][idx]
        /\ commitIndex' = [commitIndex EXCEPT ![i] = idx]
    /\ UNCHANGED <<currentTerm, state, votedFor, log, votesGranted, elections, messages>>

DropMessage(m) ==
    /\ m \in messages
    /\ messages' = messages \ {m}
    /\ UNCHANGED <<currentTerm, state, votedFor, log, commitIndex, votesGranted, elections>>

-----------------------------------------------------------------------------
(* Next-State Relation & Specification *)

Next ==
    \/ \E i \in Server : Timeout(i)
    \/ \E i \in Server : BecomeLeader(i)
    \/ \E i \in Server, v \in Value : ClientRequest(i, v)
    \/ \E i, j \in Server : SendAppendEntries(i, j)
    \/ \E i \in Server : AdvanceCommitIndex(i)
    \/ \E m \in messages : HandleRequestVoteRequest(m.mdest, m)
    \/ \E m \in messages : HandleRequestVoteResponse(m.mdest, m)
    \/ \E m \in messages : HandleAppendEntriesRequest(m.mdest, m)
    \/ \E m \in messages : DropMessage(m)

Spec == Init /\ [][Next]_vars

StateConstraint ==
    /\ \A s \in Server : currentTerm[s] <= MaxTerm
    /\ \A s \in Server : Len(log[s]) <= MaxLogLen

-----------------------------------------------------------------------------
(* Safety Invariants *)

TypeOK ==
    /\ currentTerm \in [Server -> 0..MaxTerm]
    /\ state \in [Server -> {"Follower", "Candidate", "Leader"}]
    /\ votedFor \in [Server -> Server \cup {Nil}]
    /\ \A s \in Server : commitIndex[s] <= Len(log[s])

\* Invariant 1: At most one leader can be elected in any given term.
ElectionSafety ==
    \A e1, e2 \in elections :
        (e1.eterm = e2.eterm) => (e1.eleader = e2.eleader)

\* Invariant 2: Matching index and term across two logs implies identical prefixes.
LogMatching ==
    \A s1, s2 \in Server :
        \A idx \in 1..Min(Len(log[s1]), Len(log[s2])) :
            (log[s1][idx].term = log[s2][idx].term) =>
                (\A k \in 1..idx : log[s1][k] = log[s2][k])

\* Invariant 3: No two nodes commit different entries at the same log index.
StateMachineSafety ==
    \A s1, s2 \in Server :
        \A idx \in 1..Min(commitIndex[s1], commitIndex[s2]) :
            log[s1][idx] = log[s2][idx]

\* Invariant 4 (Leader Completeness): a leader never takes office with a log that lacks an entry
\* already committed anywhere. An election recorded after a higher-term leader has already taken
\* office (\E e \in elections : e.eterm > currentTerm[i]) is stale (its votes were collected
\* earlier, and any entry committed since was committed by a higher-term leader), so it records
\* no obligation.
LeaderCompleteness ==
    \A e \in elections :
        \A c \in e.ecommitted :
            /\ c.idx <= Len(e.elog)
            /\ e.elog[c.idx] = c.entry

=============================================================================
