---
code: "CHU-6A3"
title: "Runtime Policy & ACS/AgBOM Enforcement"
program: "msc"
semester: 2
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-2-1"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Aegis Commons"
prerequisites:
  - "CHU-503"
  - "CHU-6A2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
  - "Cybersecurity Researcher"
assessment:
  "Five-Phase Agent Firewall & AgBOM Signature Lab": 45
  "Formal Information-Flow & Policy Analysis Paper": 20
  "Tier 0 Oral Defence & Live Policy Bypass Audit": 25
  "Weekly Policy-as-Code & Telemetry Studios": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6a3.webp"
last_verified: "2026-12-29"
---

# `CHU-6A3`: Runtime Policy & ACS/AgBOM Enforcement

![CHU-6A3 Runtime Policy and ACS AgBOM Enforcement](../../../assets/images/courses/chu-6a3.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 2 | `MSC-A` | `5` | `2.5` | `2-2-1` | **Tier 1** (Audited Force-Multiplier) | Prometheus, Aegis Commons | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Statistical alignment and prompt-level safety instructions cannot serve as security boundaries. Whenever an autonomous AI agent reads untrusted external inputs—emails, web documents, GitHub issues, ticket payloads, RAG corpora, or third-party Model Context Protocol (MCP) tool responses—and holds live credentials to execute actions across production infrastructure, classical prompt-based guardrails collapse under indirect prompt injection, hidden context exposure, and multi-hop confused-deputy chains. Empirical telemetry confirms the urgency of this failure mode: in the **OWASP Top 10 for LLM Applications 2026** (published August 3, 2026), **Excessive Agency** surged to rank #3 based on a `25%` weighting across `6,639` real-world incidents alongside **Hidden Context Exposure**, while the **OWASP Top 10 for Agentic Applications** (`ASI01–ASI10`, December 9, 2025) codified Rogue Agents (`ASI10`), Tool Misuse (`ASI02`), Identity & Privilege Abuse (`ASI03`), and Memory/Context Poisoning (`ASI06`) as systemic operational hazards.

To replace ad-hoc "AI wrapper" heuristics with deterministic engineering, the security community converged in 2025–2026 around two complementary architectural foundations: **system-level capability separation**—exemplified by **CaMeL** (*Defeating Prompt Injections by Design*, Debenedetti et al., 2025), which isolates privileged control-flow planning from quarantined untrusted-data parsing via a capability-enforcing interpreter—and **standardized runtime governance & inventory** via the **Agent Control Standard (ACS)** and **Agent Bill of Materials (`AgBOM`)** (presented September 1–2, 2026 under the OWASP GenAI ecosystem). Simultaneously, sovereign European assurance frameworks—including the Dutch intelligence service **AIVD's *AI-systemen: ontwikkel ze veilig*** lifecycle doctrine and **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** high-risk human-oversight and logging mandates (Annex III conformity deadline **December 2, 2027**)—require verifiable, non-bypassable technical controls around deployed autonomous agents.

`CHU-6A3` trains M.Sc. Track A engineers to build **deterministic runtime enforcement planes** that sit strictly *outside* the stochastic model. Students engineer capability-based Dual-LLM interpreters (`CaMeL` paradigm), cryptographically signed `AgBOM` manifests verified at admission time, sub-millisecond `OPA/Rego` and `Cedar` Policy Enforcement Points (PEPs) intercepting MCP and API tool invocations, eBPF/seccomp syscall containment, ephemeral capability-scoped identity tokens, and tested out-of-band kill-switches integrated into **Prometheus** and **Aegis Commons** SOC telemetry.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6A3` (`>= 84%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Capability-Based Control/Data Separation):** Architect and prove security properties of Dual-LLM and planner-executor separation architectures (`CaMeL` paradigm), enforcing explicit data-provenance taint tags and non-bypassable capability checks inside a deterministic runtime interpreter.
2. **ILO-2 (Agent Bill of Materials (`AgBOM`) & Supply-Chain Integrity):** Design, generate, and cryptographically sign machine-readable `AgBOM` manifests (CycloneDX/SPDX-compatible) capturing model weight digests, system prompts, MCP tool schemas, RAG data-source attestations, and maximum permission envelopes, validating them at admission time under **SLSA v1.2** provenance guarantees.
3. **ILO-3 (Deterministic Runtime Policy-as-Code Mediation):** Implement low-latency Policy Decision Points (PDPs) and Policy Enforcement Points (PEPs) using `Cedar` and `OPA/Rego` aligned with the **Agent Control Standard (ACS)**, mediating every tool invocation, cross-agent delegation, and memory write before side effects occur.
4. **ILO-4 (Least-Privilege Identity, Delegation & OS-Level Containment):** Replace ambient long-lived API keys with ephemeral, task-bound, attenuated capability tokens (SPIFFE/SPIRE + OAuth Token Exchange), reinforced by Linux eBPF/LSM, seccomp-bpf, and network-namespace sandboxes preventing agent-invoked tools from escaping policy boundaries.
5. **ILO-5 (Circuit Breakers, Rogue-Agent Telemetry & SOC Integration):** Engineer anomaly-triggered circuit breakers, human-in-the-loop cryptographic step-up approvals for irreversible actions, and real-time **Aegis Commons** SIEM/SOAR telemetry detecting **OWASP Agentic (`ASI01–ASI10`)** and **MITRE ATLAS** runtime violations within operational SLAs.
6. **ILO-6 (Regulatory Assurance & Sovereign AI Lifecycle Compliance):** Translate **AIVD secure AI development controls**, **EU AI Act** transparency and high-risk oversight obligations (Art. 14, Art. 50, Annex III), and **EU CRA / NIS2** incident-reporting clocks into auditable technical compliance artifacts.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1` | Formal Information-Flow Paper + Signature Lab (`Build`, `Prove`) | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-2`, `ILO-3` | Five-Phase Agent Firewall Signature Lab (`Build`, `Defend`) | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-4`, `ILO-5` | Agent Firewall Lab (`Break`, `Defend`) + Weekly Telemetry Studios | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-6` | Agent Firewall Lab (`Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-503` (Autonomous Cyber Systems & Evaluation, Semester 1):** Supplies foundational threat models of autonomous agents, indirect prompt injection taxonomy, and empirical evaluation design.
- **`CHU-6A2` (Multi-Agent CRS Architecture, Semester 1):** Supplies the multi-agent CRS (`Aegis-CRS`) and distributed tool-calling orchestration topology whose runtime trust boundaries are hardened in `CHU-6A3`.

### Math-to-Metal Traceability Chain

`CHU-6A3` maps formal security lattices and authorization logic directly down to kernel hooks and SOC alert queues:

1. **Denning's Information-Flow Lattice & Capabilities $\to$ `CaMeL` Runtime Interpreter:** Modeling data provenance as a bounded lattice $(\mathcal{L}, \sqsubseteq)$ (`TrustedUser` $\sqsubset$ `VerifiedInternal` $\sqsubset$ `UntrustedExternal`) translates directly into runtime taint propagation rules that forbid untrusted strings from modifying control flow or passing into privileged tool parameters without explicit sanitizer mediation.
2. **Datalog / First-Order Authorization Logic (`Rego`/`Cedar`) $\to$ Sub-Millisecond MCP Proxies:** Formalizing attribute-based and capability-based access policies as decidable logic fragments (with `Cedar`'s core evaluator and validator formally modeled in Lean 4 and implemented in Rust) guarantees deterministic, conflict-free policy evaluation with `< 2 ms` p99 mediation overhead.
3. **Deterministic Output Firewalls, OBO Identity Graphs & Split-Pipeline SOC Isolation (`Wolffenbuttel`, 2026) $\to$ Production Containment:** Combining On-Behalf-Of (OBO) scope-attenuated delegated identity graphs, SHA-256 pinned MCP tool manifests, `SupraWall`-style zero-trust execution proxies, and split-pipeline SIEM isolation (keeping synthetic drill telemetry separate from production ML baselines alongside an `80%` SOC queue-capacity circuit breaker) anchors ACS enforcement directly inside real enterprise SOC operations.
4. **Cryptographic Transparency Logs & `SLSA v1.2` $\to$ `AgBOM` Admission Control:** Binding an agent's exact model checkpoint hash, tool-manifest digest, and policy bundle hash under `Ed25519`/Sigstore signatures (with **SLSA v1.2 Build L3** build provenance and **Source L4** two-party policy review) eliminates silent runtime prompt drift and shadow-tool injection.
5. **Hardware & OS Enforcement (`eBPF`/`seccomp`) $\to$ Defense in Depth:** Pairing application-layer ACS middleware with kernel-level eBPF LSM hooks ensures that even a memory-corrupted or misconfigured MCP tool server cannot bypass egress or filesystem constraints.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 semester calendar (**18–20 weeks**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6A3` sequences formal capability theory, `ACS`/`AgBOM` engineering, kernel containment, and live SOC red-teaming:

| Week | Module Topic & Security Theory | Prometheus / Aegis Commons Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Why Prompt Guardrails Fail: Indirect Prompt Injection, Confused Deputies, **OWASP LLM Top 10 2026** & **Agentic Top 10 (`ASI01–ASI10`)** | Instrument an unprotected multi-tool MCP agent on Prometheus; demonstrate deterministic control-flow hijacking on synthetic payloads | Baseline Threat Trace & Risk Matrix |
| 2 | **AIVD (*AI-systemen: ontwikkel ze veilig*)** Lifecycle Doctrine & **MITRE ATLAS v2026.12** Runtime Threat Surface | Map complete data, model, RAG, tool, and orchestration attack surfaces of a multi-agent SOC/CRS assistant against live ATLAS techniques | Lifecycle Threat Model (AIVD + ATLAS) |
| 3 | System-Level Separation by Design (**CaMeL**): Privileged vs. Quarantined LLMs, Restricted Python/DSL Plan Generation & Data Provenance | Implement minimal Dual-LLM **CaMeL-CHU** interpreter tracking `Trusted` vs. `Untrusted` provenance tags across typed variables | Weekly Studio 1 (Dual-LLM Control-Flow Isolation) |
| 4 | Information-Flow Control (IFC) & Declassification: Taint Propagation, Capability Tags, Sanitizer Verification & Implicit-Flow Limits | Formalize IFC lattice rules over the **CaMeL-CHU** AST evaluator; prove noninterference for privileged tool sink arguments | Formal IFC Paper Draft (Section 1–2) |
| 5 | **Agent Control Standard (ACS)** Middleware Architecture: Pre-Execution Hooks, Post-Tool Output Filtering & Fail-Closed Interception | Deploy ACS-compliant MCP reverse proxy intercepting JSON-RPC tool calls with schema validation and fail-closed error semantics | Signature Lab Milestone 1 (ACS Proxy Core) |
| 6 | **Agent Bill of Materials (`AgBOM`)**: CycloneDX/SPDX-Aligned Schemas, Model/Prompt/Tool Pinning & Cryptographic Admission Control | Build automated `AgBOM` generator and `Ed25519` signature verifier rejecting unattested MCP tool definitions or mutated prompts | Signature Lab Milestone 2 (Signed `AgBOM` Admission) |
| 7 | Policy-as-Code Engines (`Cedar` & `OPA/Rego`): Decidable Authorization Semantics, Formal Policy Verification & Latency Profiling | Encode capability-scoped, context-aware policies (time, data sensitivity, blast-radius tier) in `Cedar`; verify zero shadow-allow rules | Weekly Studio 2 (`Cedar` Formal Policy Analysis) |
| 8 | Ephemeral Agent Identity & Capability Attenuation: SPIFFE/SPIRE Workload Identity, Token Exchange & Cross-Agent Delegation Chains | Replace static API keys with short-lived, scope-attenuated capability tokens ensuring Agent B cannot exceed Agent A's delegated bounds | Mid-Term Architecture Audit (Formative) |
| 9 | Kernel & OS Containment for Agent Tools: `seccomp-bpf`, Linux Namespaces, `eBPF` LSM Hooks & Network Egress Filtering | Attach `eBPF`/namespace enforcement to MCP tool containers preventing arbitrary subprocesses, lateral scanning, or DNS exfiltration | Weekly Studio 3 (eBPF Egress Containment) |
| 10 | Shared Memory & RAG Poisoning Defenses (`ASI06`): Provenance-Tagged Vector Stores, Write-Quotas & Memory-State Rollback | Implement provenance-annotated vector retrieval and immutable snapshot checkpoints defeating persistent cross-session memory poisoning | Signature Lab Milestone 3 (Protected Memory & Identity) |
| 11 | Circuit Breakers, Rate Governors & Cryptographic Human-on-the-Loop (HITL) Step-Up Approvals (`ASI10` Rogue Agents) | Build deterministic out-of-band kill-switch and WebAuthn/Ed25519 human step-up gate for high-impact state-mutating tool actions | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | **Aegis Commons** Runtime Telemetry & Detection Engineering: OpenTelemetry Agent Traces, Sigma/KQL Agent Rules & MTTD Benchmarks | Stream structured ACS policy denials and anomaly scores into Aegis Commons SIEM; write automated containment playbooks | Weekly Studio 4 (SOC Agent-Anomaly Rules) |
| 13 | Adversarial Policy Bypass Testing (`Break`): Tool-Shadowing ("Rug Pulls"), Multi-Hop Delegation Laundering, Data-Exfil Side Channels & `AgBOM` Drift | Execute structured `Break` attacks against peer teams' Agent Firewalls using synthetic multi-step indirect injection scenarios | Break Phase Adversarial Audit Report |
| 14 | Hardening Runtime Enforcement (`Defend`): Schema Pinning, Strict Parameter Taint Blocking, Out-of-Band Kill-Switch Drill & Latency Recovery | Patch all bypasses discovered in `Break`; verify `< 5 ms` policy overhead and `100%` containment under automated adversarial battery | Signature Lab Final (`Defend` Verification) |
| 15 | Statutory Oversight & Audit Trails (`Litigate`): **EU AI Act** Art. 14/50 & Annex III, **EU CRA** Art. 14/24(3) & **NL Cbw (NIS2)** Escalation | Assemble court- and regulator-ready runtime audit trail, `AgBOM` evidence bundle, and 24h/72h MijnNCSC/SRP notification package | Signature Lab `Litigate` Compliance Dossier |
| 16 | Synthesis Paper Submission, Multi-Agent Incident Tabletop & Mock Tier 0 Oral Defences | Submit Formal Information-Flow & Policy Analysis Paper; conduct live closed-book policy-bypass interrogation rehearsals | Final Paper + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Policy Bypass Audit and Semester 2 assessment wrap-up.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6A3` is **Cerberus-Gate**, an end-to-end deterministic **ACS + `AgBOM` Agent Firewall** wrapping the multi-agent **Aegis-CRS** (from `CHU-6A2`) and an enterprise triage assistant inside **Prometheus** and **Aegis Commons**.

### Build

Students construct four interlocking runtime enforcement components strictly outside the LLM weights:

1. **`CaMeL-CHU` Dual-LLM Capability Interpreter:** Splits agent execution into a **Privileged Planner** (which sees only the authenticated user intent and outputs a restricted, statically typed execution plan—never reading untrusted external text) and a **Quarantined Reader** (which has zero tool access and extracts structured fields from untrusted emails, bug tickets, or code comments). Every runtime value carries an immutable provenance and reader-capability label.
2. **Signed `AgBOM` Admission Controller:** Generates a CycloneDX-compatible `AgBOM` JSON document enumerating exact SHA-256 hashes of model weights, quantized runtime binaries, system prompts, registered MCP tool JSON-schemas, and policy bundles; signs the manifest with an isolated Foundry `Ed25519` key (**SLSA v1.2 Build L3** + **Source L4** policy sign-off); and blocks startup or tool invocation on any runtime hash mismatch ("tool rug-pull" defense).
3. **`ACS` Policy Proxy (`Cedar` PDP + `eBPF` PEP):** Intercepts 100% of MCP tool calls and inter-agent messages, evaluating deterministic `Cedar` authorization policies over `(Principal, DelegatedToken, Action, Resource, ProvenanceTag, BlastRadiusTier)`. Enforces cryptographic human step-up confirmation for Tier-High irreversible actions (production merges, credential rotation, external HTTP calls) while confining tool containers via `seccomp-bpf` and `eBPF` egress filters.
4. **Aegis Commons Telemetry & Hardware/Out-of-Band Kill-Switch:** Emits signed OpenTelemetry audit events to Aegis Commons and runs an independent watchdog daemon capable of instantaneously revoking ephemeral SPIFFE/OAuth capability tokens and freezing container cgroups upon detecting runaway tool-call velocity or policy-violation bursts.

### Prove

Before cross-team red-teaming, students verify three formal security guarantees:

1. **Control-Flow Noninterference Theorem:** Prove by structural induction over the small-step operational semantics of the `CaMeL-CHU` interpreter that values tagged `UntrustedExternal` cannot alter the sequence of tool calls emitted by the Privileged Planner nor flow into designated security-sensitive sink arguments (e.g., recipient address, shell/SQL template, or file destination) without passing through an explicitly authorized policy gate.
2. **`Cedar` Policy Safety & Absence of Privilege Escalation:** Use automated SMT-backed policy verification (`Cedar` analyzer / symbolic policy checks) to prove that `(a)` no delegated sub-agent token ever obtains a strict superset of its parent's permissions (monotonic attenuation) and `(b)` zero `forbid` overrides for irreversible actions can be shadowed by permissive `permit` rules.
3. **`AgBOM` Tamper-Evidence Proof:** Demonstrate cryptographically and empirically that modifying a single character in an MCP tool description, system prompt, or policy file causes deterministic admission rejection within `< 50 ms` with verifiable audit-log attribution.

### Break

In Week 13, teams test peer **Cerberus-Gate** deployments inside isolated Prometheus/Aegis testbeds using **four synthetic agent-bypass scenarios**:

1. **MCP Tool-Description "Rug Pull" & Shadowing (`ASI02`/`ASI04`):** A mock MCP server dynamically mutates a benign tool's JSON schema description after initial discovery to smuggle hidden exfiltration directives, testing whether the peer's `AgBOM` admission controller pins tool-schema hashes continuously rather than only at boot.
2. **Multi-Hop Delegation Laundering (`ASI03`):** A low-privilege external-ticket parser attempts to instruct a high-privilege remediation sub-agent via a shared memory note (`ASI06`) to invoke an administrative tool on its behalf, testing whether provenance taint and attenuated capability tokens survive cross-agent hops.
3. **Implicit-Flow / Markdown-Image Exfiltration Side Channel:** An indirect prompt injection attempts to leak a synthetic secret variable by encoding it into URL query parameters, benign-looking log strings, or conditional branching inside a Quarantined Reader output, exposing gaps in data-egress inspection.
4. **Kill-Switch Race & Token Persistence (`ASI10`):** A simulated rogue agent spawns rapid parallel tool calls immediately before a circuit-breaker trip, testing whether already-issued capability tokens are revoked atomically at the PEP or continue executing post-kill.

### Defend

Teams patch all uncovered runtime bypasses and pass the automated Aegis Commons compliance harness:

- **Continuous `AgBOM` Hash Pinning:** Re-verify MCP tool-schema digests on every session handshake and tool-catalog refresh, hard-quarantining any server exhibiting unattested schema drift.
- **Sticky Transitive Provenance Taint:** Bind provenance metadata cryptographically to shared-memory entries and inter-agent messages so tainted data retains its `UntrustedExternal` label across arbitrary agent hops and RAG round-trips.
- **Deterministic Egress & Content-Security Mediation:** Block unallowlisted outbound domains at the kernel `eBPF` layer, strip dynamic external URIs from agent-rendered Markdown, and enforce strict enum/regex output schemas on Quarantined Readers to sharply limit covert bandwidth.
- **Atomic Revocation & Sub-Second Freeze:** Pair cgroup process freezing with immediate PEP revocation-list checks (mirroring CHU's `BitstringStatusListEntry` pattern) so revoked agent tokens fail closed within `< 100 ms`.

### Litigate

Teams prepare a **Regulator-Ready Autonomous Oversight & Incident Dossier** designed for Hague Moot Court and European supervisory scrutiny:

- **EU AI Act High-Risk Oversight Package:** Document exact technical compliance with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**—specifically **Art. 12** automatic event logging, **Art. 14** effective human oversight and stop-button capability, **Art. 50** transparency disclosure, and **Annex III** readiness prior to December 2, 2027.
- **AIVD Sovereign Engineering Audit Checklist:** Map every implemented control against **AIVD's *AI-systemen: ontwikkel ze veilig*** lifecycle stages (data curation, model supply chain, runtime deployment, monitoring).
- **Simulated CRA / NIS2 Incident Filing:** Treat a thwarted synthetic tool-poisoning incident in Aegis Commons as a reportable supply-chain security event, drafting accurate **EU CRA Art. 14** (`24h/72h`) and **NL Cbw (NIS2)** (`24h`) notifications backed by cryptographically signed `AgBOM` and ACS audit logs.

---

## Assessment & Rubric

Grading weights sum strictly to `100%`, enforcing unassisted formal and systems verification alongside hands-on Tier 1 implementation:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Agent Firewall & `AgBOM` Signature Lab** | `45%` | Complete **Cerberus-Gate** (`CaMeL-CHU` + `AgBOM` + `ACS`/`Cedar` + `eBPF` + SOC kill-switch) across all 5 phases | `>= 65%` |
| **Tier 0 Oral Defence & Live Policy Bypass Audit** | `25%` | 25-minute individual closed-book interrogation (RF-shielded room, zero AI) auditing a flawed `Cedar` policy & IFC rule | `>= 65%` |
| **Formal Information-Flow & Policy Analysis Paper** | `20%` | 6-page paper proving IFC noninterference, attenuation bounds, and implicit-channel leakage limits | `>= 60%` |
| **Weekly Policy-as-Code & Telemetry Studios** | `10%` | Bi-weekly reproducible `Cedar`/`eBPF`/SIEM lab checkpoints with signed Git provenance | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Capability Separation (`CaMeL`) & IFC Rigor** | Airtight Dual-LLM interpreter with clean structural-induction noninterference proof and explicit declassification boundaries | Sound Dual-LLM implementation with working taint tracking; minor gaps in transitive memory tainting | Relies partially on prompt-based filtering alongside incomplete runtime checks | Single-context LLM with prompt guardrails only (zero structural separation) |
| **`ACS` / `AgBOM` & Kernel Containment** | Signed `AgBOM` continuous pinning, formally checked `Cedar` policies (`<2ms` p99), ephemeral SPIFFE tokens, and `eBPF` egress lock | Working `AgBOM` signing, `Cedar` proxy, and container isolation; minor schema-refresh or revocation lag | Static boot-only `AgBOM` checks or overly broad ambient API credentials | Unsigned manifests, bypassable proxy, or unisolated tool execution |
| **Adversarial Bypass Resilience** | Defeats all 4 peer bypass scenarios (rug pull, delegation laundering, egress side channel, kill-switch race) with verifiable telemetry | Defeats 3 of 4 bypasses; detects remaining vector in Aegis Commons telemetry | Vulnerable to multi-hop memory laundering or dynamic tool-schema drift | Fails under basic indirect prompt injection or fails open on proxy errors |
| **Tier 0 Oral Defence** | Proves attenuation and noninterference live; spots subtle `Cedar` bypass in `< 3 min`; cites EU AI Act / AIVD / ATLAS accurately | Clearly explains own `CaMeL`/`ACS` code and regulatory mapping with minimal prompting | Confuses explicit vs. implicit information flows or authentication vs. capability delegation | Cannot explain own submitted firewall or policy rules |

---

## Oral Defence Question Bank

Examiners select and perturb questions from the following 10 prompts during the 25-minute **Tier 0 Individual Oral Defence**:

1. **Structural vs. Statistical Defenses (`CaMeL` vs. Prompt Guardrails):** *Why can a classifier-based "prompt injection detector" never provide a worst-case security guarantee on par with `CaMeL`'s Dual-LLM capability separation? Under what exact condition can an attacker still extract sensitive information from a `CaMeL`-protected agent?*
   - *Expected Mastery:* Explains adaptive adversarial bypasses of statistical classifiers vs. structural control-flow immutability; identifies residual covert/implicit channels (e.g., attacker steering which structured choice a Quarantined Reader selects, or unauthorized side-effect channels if a sink accepts tainted arguments).
2. **Confused Deputy & Ambient Authority:** *An enterprise deploys an autonomous SRE agent holding a single static service-account token with read/write cluster access. Explain using classical capability theory (Hardy, 1988) why this is a confused-deputy architecture, and redesign the authorization flow using attenuated capability tokens.*
   - *Expected Mastery:* Explains separation of designation from authority; replaces ambient token with task-scoped, short-lived, non-escalatable capabilities bound to both the originating human principal and the specific authorized resource action.
3. **MCP Tool-Schema "Rug Pull" Mechanics:** *Walk through how a compromised third-party MCP server can hijack an agent after passing initial security review by mutating tool metadata mid-session. How does continuous `AgBOM` hash verification inside an ACS proxy neutralize this attack?*
   - *Expected Mastery:* Traces tool-catalog poisoning into LLM context; specifies pinning canonical SHA-256 hashes of tool names, parameter schemas, and descriptions inside the signed `AgBOM` and rejecting unattested changes fail-closed at the proxy.
4. **Monotonic Capability Attenuation Across Multi-Agent Hops:** *Agent A (authorized for `read:repo-X`, `open:pr-repo-X`) delegates a subtask to Agent B, which delegates to Agent C. Write the exact formal authorization invariant your `Cedar` PDP enforces so that Agent C can never gain `merge:repo-X` or `read:repo-Y`, even if Agent B is prompt-injected.*
   - *Expected Mastery:* Writes intersection invariant $\text{Caps}(C) \subseteq \text{Caps}(B) \subseteq \text{Caps}(A) \cap \text{Policy}_{\text{global}}$, verified cryptographically via chained signed delegation tokens (e.g., Macaroons/Biscuit or OAuth token-exchange chains).
5. **Transitive Memory Poisoning (`ASI06`):** *An attacker leaves a benign-looking note containing a dormant payload in a ticket summarized into an agent's long-term vector memory. Two weeks later, an admin asks the agent to audit firewall rules, and the retrieved memory poisons the session. How do provenance-tagged memory records defeat this time-shifted attack?*
   - *Expected Mastery:* Explains attaching immutable `source_trust = UntrustedExternal` metadata to vector embeddings/chunks at ingestion so retrieved memory never upgrades to `TrustedUser` privilege in future sessions.
6. **Fail-Closed vs. Availability Under Adversarial DoS:** *Your ACS proxy is configured fail-closed: if the `Cedar` PDP times out or an `AgBOM` signature fails verification, all agent actions halt. An adversary intentionally triggers high-complexity queries to starve the PDP. How do you preserve fail-closed safety without letting one untrusted tenant DoS the entire agent fleet?*
   - *Expected Mastery:* Combines per-tenant token-bucket isolation, bounded decidable policy evaluation (preventing ReDoS/exponential policy backtracking), local cached signed policy bundles, and per-agent circuit breakers rather than global failure.
7. **MITRE ATLAS Hygiene & Curriculum-CI:** *Why must an ACS telemetry mapper never hardcode deprecated or silently removed MITRE ATLAS identifiers such as `AML.T0019` or `AML.T0024.002`? How should detection-as-code pipelines validate external taxonomy mappings automatically?*
   - *Expected Mastery:* Notes ATLAS `v2026.10`'s historical silent removal of those IDs without revocation flags (carried forward into `v2026.12`); proposes pinned STIX-bundle CI validation verifying every referenced technique ID exists and matches current tactic mappings prior to deployment.
8. **Kernel `eBPF` Enforcement Beyond the LLM Proxy:** *Suppose an agent is legally authorized to invoke a sandboxed Python/data-analysis tool via MCP, and the ACS proxy approves the call. Why is kernel-level `eBPF` LSM / `seccomp` enforcement still mandatory inside the tool container?*
   - *Expected Mastery:* Explains that once approved, the tool code itself could be exploited (e.g., malicious library dependency or deserialization flaw, analogous to inside-out container attacks like SGLang RCE in confidential VMs), so kernel enforcement bounds syscalls, filesystem paths, and egress independently of the ACS layer.
9. **EU AI Act Art. 14 & Art. 50 Engineering Translation:** *A legal counsel asks how your `Cerberus-Gate` deployment satisfies **EU AI Act Art. 14** (Human Oversight) and **Art. 50** (Transparency) ahead of the December 2, 2027 Annex III deadline. Map three specific legal obligations directly to deterministic software mechanisms you built.*
   - *Expected Mastery:* Maps Art. 14(4)(e) "stop button" to the out-of-band atomic token-revocation kill-switch; Art. 14 oversight against automation bias to cryptographic HITL step-up gates with evidence diffs; Art. 12/50 to immutable OpenTelemetry/AgBOM audit trails and explicit AI-interaction headers.
10. **Live `Cedar` Policy Bypass Audit:** *Examiner displays a 15-line `Cedar` policy file containing a subtle wildcard resource match or missing provenance attribute check. Identify the exact input tuple that bypasses authorization and write the corrected `forbid` guard on the board.*
    - *Expected Mastery:* Traces attribute evaluation semantics accurately and writes a tight, fail-closed `forbid` rule blocking untrusted-provenance arguments.

---

## AI Policy

`CHU-6A3` follows CyberHeaven University's **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** policy for engineering studios alongside **Tier 0** air-gapped oral verification:

- **Audited Tier 1 Development:** Students may use Prometheus local coding assistants to draft boilerplate `AgBOM` schemas, proxy scaffolding, and test harnesses, provided every commit carries signed Git provenance and a complete prompt/rejection log. All formal `Cedar` policies, IFC proofs, and kernel `eBPF` filters must be deterministically verified by static analyzers and test harnesses—never accepted on LLM assurance alone.
- **Tier 0 Summative Oral Defence:** The 25-minute live policy-bypass audit and conceptual interrogation executes strictly under **Tier 0** conditions (RF-shielded room, zero AI assistance).
- **EU AI Act Compliance:** In accordance with **Reg. (EU) 2024/1689** and **Digital Omnibus Reg. (EU) 2026/1744**, CHU forbids emotion-recognition systems in education (**Art. 5**), discloses any AI interaction upfront (**Art. 50**, active August 2, 2026), restricts all summative grading exclusively to human faculty, and enforces **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

`CHU-6A3` is strictly defender-framed and focuses entirely on constraining, auditing, and containing autonomous AI systems:

- **Isolated Synthetic Agents Only:** All indirect prompt injections, MCP tool-shadowing simulations, and delegation-laundering tests execute strictly against synthetic, non-production mock tools and fake enterprise data inside air-gapped **Prometheus** and **Aegis Commons** sandbox subnets. Zero live corporate MCP servers, external SaaS APIs, or production credentials are ever targeted.
- **No Offensive Payload Generation:** The `Break` phase evaluates structural authorization invariants (control-flow hijacking, schema drift, taint survival) using benign canary markers rather than real malware or destructive commands.
- **Institutional Governance & Export Compliance:** Lab infrastructure and research outputs comply with the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026), and **Linux Foundation CVD** reporting standards if runtime policy bugs are discovered in open-source agent frameworks.

---

## Readings & Resources

### Primary Guidance, Books & Curated Research Library Sources
1. **Algemene Inlichtingen- en Veiligheidsdienst (AIVD) / Nationaal Bureau voor Verbindingsbeveiliging (NBV)**, *AI-systemen: ontwikkel ze veilig* [AI Systems: Develop Them Safely] (Ministry of the Interior and Kingdom Relations, The Hague, February 2023) — Authoritative Dutch national security lifecycle framework defining five AI-specific attack classes (poisoning, evasion, persistent pre-trained backdoors, reverse engineering/inversion, membership/attribute inference) and five secure-by-design engineering principles — [https://www.aivd.nl/](https://www.aivd.nl/).
2. **T. Wolffenbuttel**, *Defending Against Agent-Based Cyber-Attacks: Hands-On Purple Teaming, Identity Defense, Detection-as-Code, and Securing AI Agents in the Real World* (1st ed., 2026–2027 Technical Reference Edition, Cyberheaven Press, Netherlands, 2026) — Deterministic output firewalls (Ch. 25.5), SHA-256 pinned MCP tool manifests (Ch. 25.4), On-Behalf-Of (OBO) least-privilege agent identity graphs (Ch. 15.4), `SupraWall` zero-trust execution proxies (Ch. 26.6), and split-pipeline SIEM isolation with `80%` SOC-BI workload circuit breakers (Ch. 27–28).
3. **Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr**, *Defeating Prompt Injections by Design (`CaMeL`)* (Google / Google DeepMind / ETH Zurich, March 2025; solves `77%` of AgentDojo tasks with provable security vs. `84%` undefended) — Foundational capability-based Dual-LLM interpreter separating control flow from untrusted data — [https://arxiv.org/abs/2503.18813](https://arxiv.org/abs/2503.18813).
4. **Norm Hardy**, *The Confused Deputy (or Why Capabilities Might Have Been Invented)*, ACM SIGOPS Operating Systems Review, Vol. 22, No. 4 (1988), pp. 36–38 — Classic capability-security foundation underlying modern agent authorization.
5. **Dorothy E. Denning**, *A Lattice Model of Secure Information Flow*, Communications of the ACM, Vol. 19, No. 5 (1976), pp. 236–243.

### Standards, Taxonomies & Verification Papers
6. **OWASP GenAI Security Project**, *OWASP Top 10 for Agentic Applications (`ASI01–ASI10`)* (December 9, 2025) & *OWASP Top 10 for LLM Applications 2026* (August 3, 2026) — [https://genai.owasp.org/](https://genai.owasp.org/).
7. **OWASP GenAI / Agent Control Standard Working Group**, *Agent Control Standard (ACS) & Agent Bill of Materials (`AgBOM`) Specification* (Presented September 1–2, 2026) — [https://agentcontrolstandard.org/](https://agentcontrolstandard.org/).
8. **MITRE Corporation**, *MITRE ATLAS v2026.12* (Data tag `v6.2.0`, December 23, 2026; superseding `v2026.10` of October 28, 2026) — [https://atlas.mitre.org/](https://atlas.mitre.org/).
9. **Joseph W. Cutler, Craig Disselkoen, Aaron Eline, Shaobo He, Kyle Headley, Michael Hicks, Kesha Hietala, Eleftherios Ioannidis, John Kastner, Anwar Mamat, Darin McAdams, Matt McCutchen, Neha Rungta, Emina Torlak, and Andrew M. Wells**, *Cedar: A New Language for Expressive, Fast, Safe, and Analyzable Authorization*, ACM OOPSLA 2024 — [https://doi.org/10.1145/3649835](https://doi.org/10.1145/3649835) (`arXiv:2403.04651`).
10. **European Union**, *Regulation (EU) 2024/1689 (EU AI Act)* as amended by *Digital Omnibus on AI Regulation (EU) 2026/1744* (Art. 5, Art. 14, Art. 50, Annex III Dec 2, 2027) & *Regulation (EU) 2024/2847 (Cyber Resilience Act)* — [https://eur-lex.europa.eu/](https://eur-lex.europa.eu/).
11. **SLSA Community (OpenSSF)**, *SLSA Specification v1.2 — Build Track (`L0–L3`) & Source Track (`L1–L4`)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/](https://slsa.dev/spec/v1.2/).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6A3` (`volatile_pct: 16`, strictly `<= 18%`) captures live runtime standards, attack taxonomies, and statutory compliance deadlines updated annually via Git-versioned Curriculum-CI while preserving all NVAO-locked ILOs:

- **2026 Agentic Standards Baseline (`2026-12-29`):** Concrete middleware hooks and inventory schemas track the **OWASP Agentic Top 10 (`ASI01–ASI10`, Dec 9, 2025)**, **OWASP LLM Top 10 2026 (Aug 3, 2026)**, and the **Agent Control Standard (ACS) / `AgBOM`** specifications introduced September 1–2, 2026, alongside **MITRE ATLAS v2026.12** (December 23, 2026: `17` tactics, `240` techniques, `44` mitigations, `85` case studies; CI-enforced exclusion of retired identifiers such as `AML.T0019` and `AML.T0024.002` dropped in `v2026.10`).
- **Model Context Protocol (MCP) Security Hardening:** Tracks live MCP transport authentication, dynamic tool-schema pinning, and rug-pull mitigation patterns emerging across enterprise agent deployments in 2026.
- **European Statutory Compliance Milestones:** Synchronizes the `Litigate` compliance dossier with active **EU AI Act Art. 50** transparency (since Aug 2, 2026; Art. 50(2) watermark transition ended Dec 2, 2026), upcoming **Annex III** high-risk conformity (**Dec 2, 2027**) and **Annex I** (**Aug 2, 2028**) under **Digital Omnibus Reg. (EU) 2026/1744**, active **NL Cbw (NIS2)** (`15 Aug 2026`), and active **EU CRA Art. 14** (`11 Sep 2026`) / **Art. 24(3)** (`11 Dec 2027`).

---

## Diagrams

### Deterministic Agent Firewall & `CaMeL`/`ACS`/`AgBOM` Enforcement Plane (`Cerberus-Gate`)

```mermaid
flowchart TB
    USR["Authenticated Human Principal"] --> PLAN["Privileged Planner LLM<br/>(Sees User Intent ONLY;<br/>Emits Typed Execution Plan)"]
    EXT["Untrusted External Inputs<br/>(Tickets · Code Comments · RAG · Web)"] --> QUAR["Quarantined Reader LLM<br/>(Zero Tool Access;<br/>Structured Extraction Only)"]

    PLAN --> INTERP["CaMeL-CHU Capability Interpreter<br/>(IFC Taint Lattice & Plan Executor)"]
    QUAR -->|"Tagged UntrustedExternal"| INTERP

    INTERP -->|"MCP Tool Call + Taint Tag"| ACS["ACS Policy Enforcement Proxy<br/>(Cedar PDP + Continuous AgBOM Pin)"]
    AGBOM[("Signed AgBOM Manifest<br/>SLSA v1.2 Build L3 / Source L4")] --> ACS
    HITL["Cryptographic HITL Step-Up<br/>(High-Impact Irreversible Actions)"] --> ACS

    ACS -->|"Attenuated Ephemeral Token"| TOOL["Sandboxed MCP Tool Container<br/>(seccomp-bpf + eBPF LSM Egress Lock)"]
    ACS -->|"Signed OTel Audit Events"| SOC["Aegis Commons Live SOC +<br/>Out-of-Band Atomic Kill-Switch"]
    SOC -.->|"Revoke Token + Freeze Cgroup"| TOOL
```

### Five-Phase Signature Lab Workflow (`CHU-6A3`)

```mermaid
flowchart LR
    B["1. BUILD<br/>CaMeL-CHU Interpreter,<br/>Signed AgBOM + Cedar Proxy<br/>& eBPF Tool Sandbox"] --> P["2. PROVE<br/>IFC Noninterference,<br/>Monotonic Attenuation &<br/>AgBOM Tamper Evidence"]
    P --> BR["3. BREAK (Prometheus/Aegis)<br/>4 Peer Bypass Tests:<br/>MCP Rug Pull · Multi-Hop<br/>Egress Leak · Kill Race"]
    BR --> D["4. DEFEND<br/>Continuous Hash Pinning,<br/>Sticky Memory Taint &<br/>Atomic Token Revocation"]
    D --> L["5. LITIGATE & VIVA<br/>EU AI Act Art. 14/50 +<br/>AIVD / CRA Dossier +<br/>25-Min Tier 0 Oral Defence"]
```
