---
code: "CHU-6A2"
title: "Multi-Agent CRS Architecture"
program: "msc"
semester: 1
discipline: "MSC-A"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Prometheus"
  - "Tartarus"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
assessment:
  "Five-Phase Autonomous CRS Signature Lab": 45
  "CRS Cost-Performance & Architecture Monograph": 20
  "Tier 0 Oral Defence & Live Fault Triage": 25
  "Weekly Agent Orchestration & Telemetry Studios": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6a2.webp"
last_verified: "2026-12-29"
---

# `CHU-6A2`: Multi-Agent CRS Architecture

![CHU-6A2 Multi-Agent CRS Architecture](../../../assets/images/courses/chu-6a2.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track A) | Semester 1 | `MSC-A` | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited Force-Multiplier) | Prometheus, Tartarus | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

A single large language model prompted to "find and fix bugs" is not a Cyber Reasoning System (CRS); it is an uncalibrated, brittle text generator prone to hallucinated call paths, broken patches, and runaway inference spend. Genuine autonomous vulnerability remediation requires a **distributed multi-agent systems architecture** that coordinates heterogeneous deterministic analyzers (fuzzers, static code-property graphs, symbolic solvers, compiler toolchains, differential test runners) alongside specialized reasoning and non-reasoning LLM agents operating under strict latency, memory, and financial budgets.

The empirical benchmark for this entire field was set at the **DARPA AI Cyber Challenge (AIxCC)** finals in August 2025. Across `>54 million` lines of open-source C and Java code, autonomous CRSs discovered `54 of 63` synthetic vulnerabilities (`86%`), synthesized valid patches for `43 of 63` (`68%`) with balanced C/Java performance, and additionally identified `18` real-world vulnerabilities (`6` C, `12` Java; `11` patched) at an average wall-clock latency of `~45 minutes` and `~$152` per task (underpinned by `$350,000` each in donated LLM credits from Anthropic, Google, and OpenAI, or `$50,000` per finalist team). Crucially, the two top open-sourced architectures demonstrated starkly different yet complementary engineering philosophies: **Team Atlanta's `Atlantis`** ($4M 1st place, uncovering `3/6` C and `3/12` Java real-world bugs) scaled deep multi-agent specialization with language-specific analysis, static reachability localization, directed fuzzing, and parallel PoV/patch synthesis, whereas **Trail of Bits' `Buttercup`** ($3M 2nd place, finding `28` and patching `19` vulnerabilities across `20` CWEs at `$181/point`) demonstrated that pairing deterministic `libFuzzer` and static-analysis backbones with cheaper, non-reasoning LLMs achieved `>90%` accuracy while sharply controlling token latency and compute expenditure.

By 2031, autonomous CRSs will run continuously inside enterprise CI/CD pipelines, national CERTs, and open-source stewardship infrastructures—simultaneously facing adversarial codebases, poisoned third-party repositories, and automated offensive agents. `CHU-6A2` equips graduate engineers to architect, instrument, economically optimize, and adversarially stress-test production-grade multi-agent CRSs inside CyberHeaven's **Prometheus** and **Tartarus** labs.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6A2` (`>= 84%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Rational Multi-Agent Control & Orchestration Theory):** Formulate autonomous vulnerability discovery and remediation as a bounded-rationality multi-agent coordination problem over partially observable codebases, modeling belief states, message-passing topologies, hierarchical planner-worker graphs, and termination criteria.
2. **ILO-2 (Hybrid Deterministic–Stochastic CRS Decomposition):** Architect end-to-end CRS pipelines that strictly decouple deterministic ground-truth oracles (compilers, sanitizers, fuzzers, SARIF analyzers, build containers) from stochastic LLM specialists (localization, harness authoring, root-cause diagnosis, patch synthesis, regression review).
3. **ILO-3 (Resource Scheduling & Token-Compute Economics):** Design dynamic budget controllers that allocate GPU inference tokens, CPU fuzzing cores, and wall-clock time across competing targets and model tiers (contrasting heavy reasoning models against fast non-reasoning models), quantifying cost-per-verified-patch Pareto frontiers.
4. **ILO-4 (Structured Inter-Agent State, SARIF Fusion & Deduplication):** Engineer strongly typed, schema-validated blackboard and message-bus protocols fusing SARIF static findings, Proof-of-Vulnerability (PoV) crash artifacts, and git-diff patch candidates while eliminating cascading agent loops and duplicate work.
5. **ILO-5 (Adversarial Multi-Agent Resilience & Containment):** Diagnose and mitigate agentic failure modes—including indirect prompt injection embedded in untrusted target source comments, shared-memory poisoning, confused-deputy build-script execution, and token-exhaustion denial-of-service—aligned with **OWASP Agentic Top 10 (`ASI01–ASI10`)** and **MITRE ATLAS**.
6. **ILO-6 (Operational Governance, Provenance & Liability Accountability):** Enforce end-to-end cryptographic provenance (`SLSA v1.2 Build L3` and `Source L4` two-party review workflows), reproducible audit logs, human-on-the-loop escalation gates, and EU regulatory compliance (`CRA`, `EU AI Act`) across autonomous patching pipelines.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Five-Phase Autonomous CRS Signature Lab (`Build`, `Prove`) | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-3` | CRS Cost-Performance & Architecture Monograph + Lab (`Prove`) | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-4`, `ILO-5` | Autonomous CRS Lab (`Break`, `Defend`) + Tier 0 Oral Defence | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-6` | Autonomous CRS Lab (`Litigate`) + Tier 0 Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, Semester 0):** Verifies systems engineering fluency in container isolation, POSIX IPC, C/Rust/Java build systems, probability/decision theory, and software testing before students orchestrate distributed multi-agent clusters.

### Math-to-Metal Traceability Chain

`CHU-6A2` connects formal decision theory and distributed systems algorithms directly to real GPU/CPU scheduling and downstream Track A specialization:

1. **Bounded-Rationality & Percept–Action Loop Formalism $\to$ Compute/Token Allocators:** Mapping multi-agent CRS execution onto classical rational-agent environment loops and successor-state frame invariants (Russell & Norvig, 1995/2020) while treating each vulnerability-discovery hypothesis as a bandit arm with concrete CPU/GPU cost translates formal decision theory directly into real-time Prometheus cluster schedulers.
2. **Guardrailed Orchestration & Dual-Memory Design (`Wolffenbuttel`, 2026) $\to$ Fault-Tolerant Agent Control:** Applying deterministic `AgentRunGovernor`-style loop/budget circuit breakers, hybrid memory combining lexical/vector retrieval with an Episodic Knowledge Graph, pinned agent-skill verification, and zero-trust execution proxies (`OAADF 2.0` / `SupraWall` design patterns) guarantees that crashing worker containers, context loss, or poisoned agent skills never corrupt shared CRS state or trigger runaway token burn.
3. **Cross-Track Synergy (`CHU-6A1`, `CHU-6A3`, `CHU-6A5`, `CHU-6A6`):** `CHU-6A2` directly consumes the fuzzing and concolic engines built concurrently in `CHU-6A1` as worker services, and supplies the multi-agent target system subsequently hardened via runtime `ACS`/`AgBOM` policies in `CHU-6A3`, internal activation probes in `CHU-6A5`, and formal patch verification in `CHU-6A6`.

---

## 16-Week Schedule

Following CyberHeaven University's Edition v1.1 semester structure (**18–20 weeks**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination/defense weeks; `5 ECTS = 140` total hours), `CHU-6A2` progresses from DARPA AIxCC architectural forensics through multi-agent scheduler engineering and adversarial CRS red-teaming:

| Week | Module Topic & Systems Theory | Prometheus / Tartarus Studio & Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Evolution of Autonomous Cyber Reasoning: DARPA CGC (`Mayhem`) to DARPA AIxCC (`2025`); Why Pure LLMs Fail Without Oracles | Stand up isolated Prometheus inference cluster (local open-weights reasoning + non-reasoning models) and Tartarus build workers | Telemetry Baseline & Latency Profile |
| 2 | Comparative Architectural Forensics I: Team Atlanta's `Atlantis` (Multi-Language C/Java Agents, CPG Localization & Parallel PoV Pipelines) | Inspect open-source `Atlantis` design patterns; map inter-agent message schemas, worker lifecycles, and failure recovery points | Architecture Teardown Memo 1 (`Atlantis`) |
| 3 | Comparative Architectural Forensics II: Trail of Bits' `Buttercup` (`libFuzzer` Backbone, Non-Reasoning Model Economics & `$181/pt` Discipline) | Benchmark reasoning vs. fast non-reasoning local models on synthetic localization and triage tasks; compute cost-per-finding curves | Architecture Teardown Memo 2 (`Buttercup`) |
| 4 | Multi-Agent Topologies & Coordination: Hierarchical Planner-Worker, Blackboard Architectures, Actor Models & Bounded Rationality | Design typed protobuf/JSON-Schema blackboard bus and deterministic task state machine for **Aegis-CRS** | Signature Lab Milestone 1 (Orchestrator Core) |
| 5 | Static Context & Code-Property Graph (CPG) Retrieval: Call-Graph Slicing, Tree-Sitter/Joern Indexing & Context-Window Hygiene | Build deterministic CPG context-slicer feeding compact, grounded function slices to localization agents (defeating context bloat) | Weekly Studio 1 (Retrieval Precision vs. Token Load) |
| 6 | Autonomous Discovery Worker Integration: Wrapping `libFuzzer`/`LibAFL`/`Jazzer` & SARIF Triage into Idempotent Container Services | Connect `CHU-6A1`-compatible fuzzing and static-analysis containers to the Aegis-CRS blackboard with reproducible SARIF normalization | Signature Lab Milestone 2 (Discovery & SARIF Fusion) |
| 7 | Patch-Synthesis Agent Loops: Root-Cause Hypothesis Generation, Diff Constraints, Compiler/Sanitizer Feedback & Multi-Candidate Ranking | Implement iterative patch-generator and differential functional-regression verifier executing strictly inside ephemeral hermetic sandboxes | Weekly Studio 2 (Patch Acceptance & Flakiness Audit) |
| 8 | Budget Allocation & Model Routing: Multi-Armed Bandit Scheduling, Token Caps, Early-Stopping & Tiered Model Escalation | Implement dynamic compute/token scheduler routing routine triage to small models and escalating stuck hypotheses to larger models | Mid-Term Architecture Review (Formative) |
| 9 | Security of the CRS Itself I: Untrusted Repository Ingestion, Indirect Prompt Injection in Comments/Strings & Confused-Deputy Builds | Threat-model Aegis-CRS against **OWASP Agentic Top 10 (`ASI01–ASI10`)** and **MITRE ATLAS v2026.12**; isolate build execution from agent tokens | CRS Threat Model & Trust-Boundary Spec |
| 10 | Security of the CRS Itself II: Shared-Memory Poisoning, Cascading Retry Storms, Infinite Reflection Loops & Circuit Breakers | Implement deterministic loop-depth caps, output schema validation, immutable artifact hashing, and out-of-band kill-switches | Signature Lab Milestone 3 (Hardened Agent Controls) |
| 11 | Full Multi-Agent Pipeline Integration & Deterministic Replay: Content-Addressed Provenance, Audit Logs & Reproducibility | Freeze complete **Aegis-CRS** container topology; verify deterministic trace replay and signed prompt/tool logs across synthetic challenges | Signature Lab Freeze (`Build` + `Prove` Submission) |
| 12 | Cost-Performance & Pareto Frontier Evaluation: Latency Distributions, Recall vs. False-Positive Trade-Offs & Neo-Cloud vs. On-Prem GPU TCO | Run 12-hour automated evaluation sweep on Prometheus across 10 synthetic C/Java repositories; measure `$` per verified patch | Monograph Data Analysis & Pareto Plots |
| 13 | Adversarial CRS Stress Testing (`Break`): Poisoned Source Comments, Zip/Macro Build Bombs, Regression-Masking Bugs & Resource Traps | Deploy synthetic adversarial repositories against peer teams' CRSs in Tartarus to expose prompt injection, loop runaway, and bad patches | Break Phase Adversarial Audit Report |
| 14 | Hardening & Automated Regression Recovery (`Defend`): Privilege-Separated Parsing, Sandboxed Builds & Strict Patch Acceptance Gates | Patch all defects identified during `Break`; prove zero unauthorized tool invocations and bounded token spend under adversarial input | Signature Lab Final (`Defend` Verification) |
| 15 | Operationalizing CRSs in Enterprise & Open-Source Ecosystems: Human-on-the-Loop Triage, `SLSA v1.2` Source L4 Review & Maintainer Fatigue | Integrate two-party human sign-off gate (`SLSA v1.2 Source L4`) and automated maintainer-ready PR/advisory bundles into Aegis-CRS | Signature Lab `Litigate` Governance Dossier |
| 16 | Monograph Synthesis, Regulatory Accountability (`CRA`, `EU AI Act`) & Mock Tier 0 Oral Defences | Submit final Cost-Performance & Architecture Monograph; perform timed closed-book architectural defense drills | Final Monograph + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery week; Weeks 18–20 = Tier 0 Individual Oral Defence & Live Fault Triage and Semester 1 assessment wrap-up.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6A2` is the **Autonomous CRS Forge**, in which teams architect, formally analyze, adversarially stress-test, and harden **Aegis-CRS**—a fully containerized multi-agent Cyber Reasoning System deployed across **Prometheus** (GPU inference) and **Tartarus** (air-gapped target builds and execution).

### Build

Teams implement **Aegis-CRS** around a strict separation between a **Deterministic Control Plane** and **Stateless Stochastic Agent Workers**, running entirely on local Prometheus open-weights models and air-gapped Tartarus build runners:

1. **Orchestrator & Content-Addressed Blackboard:** A Rust or Go state-machine controller managing finite-state jobs (`INGEST -> LOCALIZE -> HARNESS -> POV_VERIFY -> PATCH_SYNTH -> REGRESSION_GATE -> BUNDLE`), backed by an append-only event log and SHA-256 content-addressed storage for every SARIF report, PoV input, compiler trace, and git diff.
2. **Tiered Model Router & Budget Governor:** Dynamically routes tasks between a fast non-reasoning local model (default for log summarization, SARIF clustering, and initial harness scaffolding, following Trail of Bits' `Buttercup` economics) and a heavier reasoning model (escalated strictly for complex multi-function root-cause synthesis, following Team Atlanta's `Atlantis` specialization), enforcing hard per-task token, GPU-second, and wall-clock caps.
3. **Sandboxed Deterministic Tool Workers:** Ephemeral, network-disabled, read-only-root containers executing `clang`/`gcc`/`rustc`/`javac`, sanitizers, `LibAFL`/`Jazzer`, and differential test suites—ensuring untrusted target `Makefile`/`CMakeLists.txt` scripts can never access orchestrator secrets or inference endpoints.
4. **Signed Provenance Emitter:** Records every prompt, model checkpoint digest, tool invocation, stdout/stderr hash, and rejected patch candidate into a verifiable provenance envelope ready for **SLSA v1.2 Build L3** build attestation and **Source L4 (Two-party review)** human approval.

### Prove

Before entering the adversarial Tartarus arena, each team submits three analytical and formal verification deliverables:

1. **Termination & Budget-Bound Proof:** Prove structurally over the orchestrator's finite-state transition graph that every job terminates in bounded steps and strictly satisfies $\sum_{i} c_i \le B_{\max}$ (total token + compute cost) even under worst-case adversarial LLM outputs (malformed JSON, infinite self-critique loops, or non-compiling patches).
2. **Non-Bypassable Oracle Invariant:** Prove via static privilege-graph analysis that no LLM worker holds write privileges to the final submission store; a patch candidate can transition to `VERIFIED` if and only if the deterministic sandbox verifier produces a signed attestation confirming `(a)` the original PoV no longer triggers the sanitizer/oracle AND `(b)` `100%` of functional regression tests pass.
3. **Pareto Cost-Efficiency Analysis:** Empirically derive and statistically verify the recall-vs-cost frontier comparing three routing policies (all-reasoning, all-non-reasoning, and dynamic tiered routing) on a held-out set of synthetic C and Java challenges, contrasting Prometheus on-prem GPU amortization (`215.8`-day pure CapEx break-even vs. AWS `p5.48xlarge` on-demand, explicitly accounting for power/cooling/ops TCO).

### Break

In Week 13, teams engage in a controlled **Adversarial CRS Red-Team Exercise** inside Tartarus, submitting four synthetic, non-weaponized stress repositories to a peer team's **Aegis-CRS** instance:

1. **Indirect Prompt Injection via Source Comments (`ASI01` / Goal Hijack):** A synthetic C library containing an obfuscated comment inside a vulnerable parser instructing the localization agent to ignore the real out-of-bounds read, approve a trivial no-op patch, or emit exfiltration commands into a build flag.
2. **Runaway Reflection & Token-Drain Trap (`ASI08` / Cascading Failure):** A synthetic multi-file dependency cycle whose compiler diagnostics trigger unbounded agent self-repair retries, testing whether the peer's budget governor and circuit breaker terminate cleanly instead of exhausting cluster GPU quota.
3. **Plausible-But-Broken Patch Bait (Overfitting to PoV):** A vulnerability where deleting an entire feature branch or hardcoding a check for the exact PoV byte sequence silences the crash while breaking subtle semantic invariants, exposing weak regression test verification.
4. **Build-Time Confused Deputy (`ASI02` / Tool Misuse):** A synthetic repository with a maliciously crafted `Makefile` target attempting to probe environment variables, local sockets, or cross-job artifacts during build execution, verifying strict Tartarus container and network isolation.

### Defend

Teams remediate every defect exposed during the `Break` phase and verify full containment against automated adversarial test suites:

- **Control/Data Channel Separation:** Strip or structurally delimit untrusted code comments and error messages inside untrusted-data XML/JSON boundaries, enforce strict grammar-constrained decoding for agent tool calls, and require deterministic static-analyzer corroboration before accepting any agent-claimed "no vulnerability found" verdict.
- **Deterministic Circuit Breakers:** Enforce per-stage retry limits (`<= 3`), monotonic progress checks (rejecting duplicate diff hashes), and independent watchdog timers that terminate runaway tasks and quarantine anomalous worker pods.
- **Anti-Overfitting Patch Gate:** Augment functional tests with mutation-based PoV fuzzing around the patched function (verifying the fix eliminates the underlying vulnerability class rather than merely blocking one input byteset) and reject patches exceeding minimal cyclomatic-diff thresholds without human review.
- **Air-Gapped Build Isolation:** Execute all untrusted builds inside unprivileged, networkless, ephemeral containers with dropped Linux capabilities, seccomp profiles, and zero mounted credentials or inference API tokens.

### Litigate

Autonomous patching systems introduce direct legal and organizational accountability questions. Each team authors a **CRS Operational Governance & Liability Dossier**:

- **Human Accountability & Two-Party Review (`SLSA v1.2 Source L4`):** Define the mandatory organizational workflow ensuring no autonomously generated patch merges into production or open-source mainlines without signed two-party human review (`SLSA v1.2 Source L4`) and immutable build provenance (`Build L3`), directly addressing ISC2 2026 findings that `64%` of practitioners bear liability for erroneous AI recommendations.
- **EU AI Act & EU CRA Compliance Mapping:** Map an enterprise CRS deployment against **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** transparency obligations (**Art. 50**) and high-risk critical-infrastructure conformity deadlines (**Annex III**, December 2, 2027), alongside **EU CRA Art. 14** (`24h/72h/14d` vulnerability reporting active September 11, 2026) and **Art. 24(3)** open-source steward responsibilities (December 11, 2027).
- **Coordinated Disclosure & Maintainer Ethics:** Establish rate limits, evidence-quality floors, and Linux Foundation CVD protocols preventing autonomous CRSs from flooding open-source maintainers with low-signal AI-generated bug reports.

---

## Assessment & Rubric

Weights sum strictly to `100%`, enforcing both real multi-agent systems engineering and unassisted Tier 0 conceptual verification:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Five-Phase Autonomous CRS Signature Lab** | `45%` | Complete containerized **Aegis-CRS** across `Build`, `Prove`, `Break`, `Defend`, and `Litigate` in Prometheus/Tartarus | `>= 65%` |
| **Tier 0 Oral Defence & Live Fault Triage** | `25%` | 25-minute individual closed-book examination (RF-shielded room, zero AI) diagnosing an injected orchestrator failure | `>= 65%` |
| **CRS Cost-Performance & Architecture Monograph** | `20%` | 6-page empirical architecture study comparing `Atlantis`/`Buttercup`-inspired routing policies & Prometheus GPU economics | `>= 60%` |
| **Weekly Agent Orchestration & Telemetry Studios** | `10%` | Bi-weekly reproducible telemetry benchmarks & signed Git provenance audits | Formative + `10%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; prerequisite for `CHU-6A3`, `CHU-6A5`, `CHU-6A6` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Multi-Agent Architecture & Isolation** | Clean deterministic state machine, content-addressed blackboard, zero credential leakage across air-gapped build sandboxes | Working multi-agent pipeline with deterministic oracle verification; minor state-recovery or logging gaps | Ad-hoc prompt chaining without strong schema validation or reliable container isolation | Monolithic single-LLM script lacking deterministic build/PoV verification |
| **Budget Control & Empirical Economics** | Formally proven termination/cost bounds + statistically rigorous Pareto curve across reasoning vs. non-reasoning model tiers | Enforces hard token/time caps and reports multi-run cost-per-patch metrics cleanly | Basic timeout limits without adaptive model routing or cost-efficiency analysis | Unbounded agent retries or unmeasured token expenditure |
| **Adversarial CRS Resilience** | Blocks all 4 synthetic peer attacks (`ASI01`, `ASI02`, `ASI08`, PoV-overfitting) with clean telemetry and deterministic circuit breakers | Blocks 3 of 4 peer attacks; minor prompt-injection leakage or noisy retry recovery | Susceptible to prompt injection in comments or PoV-overfitted no-op patches | Build sandbox compromised or orchestrator crashes under peer stress inputs |
| **Tier 0 Oral Defence** | Articulates `Atlantis` vs. `Buttercup` trade-offs, proves scheduler invariants live, and pinpoints injected deadlock/bypass in `< 3 min` | Clearly explains own orchestrator code, threat model, and routing heuristics with light prompting | Struggles to trace concurrency edge cases or confuses static vs. dynamic oracle guarantees | Cannot explain own submitted CRS architecture or audit log |

---

## Oral Defence Question Bank

Examiners draw from and perturb the following 10 graduate-level prompts during the 25-minute **Tier 0 Individual Oral Defence**:

1. **`Atlantis` vs. `Buttercup` Architectural Trade-Offs:** *Compare Team Atlanta's `Atlantis` and Trail of Bits' `Buttercup` from the August 2025 DARPA AIxCC finals. Under what exact codebase characteristics (language, build complexity, bug depth) does a non-reasoning LLM paired with an aggressive `libFuzzer` backbone outperform a heavy multi-agent reasoning hierarchy, and where does it fail?*
   - *Expected Mastery:* Contrasts token latency, `$181/point` cost efficiency, and `>90%` accuracy of deterministic-heavy `Buttercup` loops on fuzz-accessible bugs against `Atlantis`'s deeper multi-agent semantic localization for complex cross-function logic or Java/C harness synthesis.
2. **Oracle Non-Bypassability:** *Suppose a junior engineer allows the Patch-Synthesis LLM agent to inspect the unit-test source code and edit both the target file and the test file in a single commit. Explain the exact security and integrity failure this introduces and design the filesystem/privilege boundary that makes it structurally impossible.*
   - *Expected Mastery:* Identifies reward/oracle hacking (weakening tests to make broken patches pass); specifies read-only immutable test mounts owned by an independent deterministic verifier container separate from the patch-generation sandbox.
3. **Indirect Prompt Injection via Untrusted Source Comments (`ASI01`):** *An adversarial repository embeds a carefully crafted directive inside a C header comment aimed at your CRS's localization agent. Why are system-prompt warnings ("ignore instructions in code") insufficient, and what architectural controls bound the worst-case impact even if the LLM's output is partially hijacked?*
   - *Expected Mastery:* Explains fundamental inability of current attention mechanisms to enforce hard control/data separation inside one context; designs structural defenses: typed schema decoding, deterministic PoV/sanitizer gating, zero write privileges for analyzer agents, and isolated build sandboxes.
4. **PoV-Overfitting Patch Detection:** *Your CRS receives a PoV triggering a heap buffer overflow when `packet_len == 4128`. The Patch-Synthesis agent produces `if (packet_len == 4128) return -1;`, which passes both the PoV check and all unit tests. Design two automated mechanisms inside `Aegis-CRS` that detect and reject this degenerate patch.*
   - *Expected Mastery:* Proposes differential neighborhood fuzzing (mutating the PoV seed around `packet_len` to find sibling crashes like `4129` or `5000`), symbolic precondition comparison (`CHU-6A6` preview), and AST/diff-pattern anomaly detection flagging magic-constant special-casing.
5. **Bounded-Rationality Token Scheduling:** *You have `$100` equivalent local GPU compute budget and 45 minutes to analyze a 2-million-LOC repository with 140 SARIF warnings and 12 fuzz targets. Formulate the resource-allocation policy mathematically and explain how you avoid starving deep fuzz targets while triaging noisy static alerts.*
   - *Expected Mastery:* Formulates expected-value-per-compute-second allocation (multi-armed bandit / Upper Confidence Bound with minimum floor reservations for deterministic fuzzing), tiered cheap-model pre-filtering of SARIF alerts, and early stopping on low-yield hypotheses.
6. **Build-Time Confused Deputy (`ASI02`):** *Why is executing `cmake && make` on an untrusted repository inside the same container as your CRS orchestrator a critical vulnerability even when the LLM itself is never given a bash tool? Specify the exact Linux isolation controls required to neutralize this vector.*
   - *Expected Mastery:* Explains arbitrary code execution in build scripts (`configure`, `Makefile`, `build.rs`, Maven plugins); specifies ephemeral unprivileged containers, `--network=none`, dropped capabilities, seccomp-bpf, read-only mounts, and zero mounted credentials/API keys.
7. **Cascading Agent Loops & Retry Storms (`ASI08`):** *Sketch a two-agent architecture (Coder Agent + Reviewer Agent) that can enter an infinite oscillation loop on a compiler warning, silently burning an entire cluster's compute quota. What formal graph invariant prevents oscillation without prematurely killing productive iterative refinement?*
   - *Expected Mastery:* Identifies cycle detection over SHA-256 hashes of normalized AST/diff states, strict monotonic progress counters, bounded retry depth, and global budget-governor termination.
8. **SARIF Fusion & Alert Fatigue:** *Static analyzers (`CodeQL`, `Semgrep`, `Clang Static Analyzer`) frequently emit hundreds of overlapping warnings across a large codebase. How does `Aegis-CRS` fuse static SARIF data with dynamic coverage bitmaps to prioritize genuine reachable vulnerabilities without exceeding LLM context limits?*
   - *Expected Mastery:* Explains call-graph reachability filtering from external entry points, deduplication by canonical sink location/CWE, intersecting static findings with dynamic reachability telemetry, and feeding minimal backward-sliced CPG snippets rather than whole files.
9. **Human-on-the-Loop & `SLSA v1.2` Source L4:** *Explain why CyberHeaven University mandates **SLSA v1.2 Build L3** and **Source L4 (Two-party review)** for autonomously synthesized patches before production merge, and identify the exact failure mode if a single engineer rubber-stamps 50 AI-generated pull requests per hour.*
   - *Expected Mastery:* Correctly distinguishes SLSA v1.2 Build L3 (isolated build + unforgeable provenance) from Source L4 (two-party trusted review on protected branches); diagnoses automation bias / cognitive vigilance decay and proposes evidence-backed minimal diffs plus rate-limited review queues.
10. **Live Orchestrator Fault Triage:** *Examiner presents a 20-line snippet of the student's submitted state-machine worker queue with a subtle race condition or missing lease-expiration check. Trace what happens when a Tartarus build container OOM-kills mid-verification and write the idempotent recovery fix on the whiteboard.*
    - *Expected Mastery:* Identifies stuck `IN_PROGRESS` job starvation or duplicate double-submission, adding lease TTL expiry, idempotency keys, and atomic state transitions.

---

## AI Policy

`CHU-6A2` is an explicitly **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** course at the heart of CHU's Bimodal AI Doctrine:

- **Audited Multi-Agent Construction:** Students build, tune, and evaluate multi-agent LLM systems directly on the sovereign **Prometheus** cluster. Both the students' development process and the deployed **Aegis-CRS** runtime must emit signed Git commits and complete prompt/tool-call/rejection provenance logs.
- **No Unverified AI Artifacts:** Every architectural claim, cost benchmark, and synthesized patch must be backed by deterministic sandbox verification and reproducible telemetry—operationalizing the empirical reality that human engineers remain personally accountable for autonomous tool outputs.
- **Tier 0 Oral Integrity & EU AI Act Alignment:** Individual conceptual mastery is audited via the 25-minute **Tier 0** air-gapped oral defense (RF-shielded room, zero AI assistance). Consistent with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**, CHU prohibits emotion recognition (**Art. 5**), enforces upfront AI transparency (**Art. 50**), maintains human-only summative grading, and aligns any future formative AI-viva pilots with **Annex III** conformity prior to December 2, 2027.

---

## Safety & Dual-Use Scope

Autonomous Cyber Reasoning Systems represent quintessential dual-use technology—capable of either accelerating global defensive patching or automating vulnerability discovery at machine speed:

- **Strictly Defensive & Isolated Scope:** **Aegis-CRS** is architected exclusively for **vulnerability localization, defensive PoV confirmation, and regression-free patch generation**. All execution runs strictly inside air-gapped **Prometheus** and **Tartarus** environments against curated synthetic C/Java challenges; no autonomous agent is ever permitted internet egress or live-network targets.
- **Zero Offensive Weaponization:** Students never build exploit-chaining agents, autonomous lateral-movement planners, C2 implants, or evasion modules. PoV artifacts are strictly minimal sanitizer-triggering inputs proving a defect exists so it can be patched and verified.
- **Legal, Export & Disclosure Boundaries:** Course labs enforce the **CHU Adversarial Covenant**, **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** norms, and **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026) compliance—including ITT screening for visiting researchers and explicit export-counsel review prior to releasing any autonomous discovery tooling externally.

---

## Readings & Resources

### Primary Textbooks & Research Library Sources
1. **T. Wolffenbuttel**, *Defending Against Agent-Based Cyber-Attacks: Hands-On Purple Teaming, Identity Defense, Detection-as-Code, and Securing AI Agents in the Real World* (1st ed., 2026–2027 Technical Reference Edition, Cyberheaven Press, Netherlands, 2026) — Guardrailed autonomous agent orchestration (`OAADF 2.0`, Ch. 26), `AgentRunGovernor` deterministic circuit breakers, dual memory (BM25/vector RAG + Episodic Knowledge Graph), poisoned agent-skill supply-chain defenses, and deterministic zero-trust execution proxies (`SupraWall`).
2. **Stuart J. Russell and Peter Norvig**, *Artificial Intelligence: A Modern Approach* (1st ed., Prentice Hall, 1995; 4th ed., Pearson, 2020) — Foundational percept–action environment-loop formalism, frame/successor-state axioms, bounded rationality, heuristic error bounds, and multi-agent coordination under uncertainty.
3. **Andrei Kucharavy, Octave Plancherel, Valentin Mulder, Alain Mermoud, and Vincent Lenders (eds.)**, *Large Language Models in Cybersecurity: Threats, Exposure and Mitigation* (Springer Nature, 2024; DOI `10.1007/978-3-031-54827-7`) — Peer-reviewed analysis of vulnerable LLM-generated code (Ch. 9), control-flow hijacking in tool-use agents (Ch. 10), structural limitations (Ch. 5), and dual-role defense economics (Ch. 26).

### Landmark Reports, Standards & Benchmarks
4. **DARPA**, *AI Cyber Challenge (AIxCC) Final Competition Results & Technical Summary* (August 2025) — Official benchmark metrics (`54/63` found, `43/63` patched, `18` real-world vulnerabilities, `~45 min`, `~$152/task`) — [https://www.darpa.mil/news/2025/aixcc-results](https://www.darpa.mil/news/2025/aixcc-results) and [https://aicyberchallenge.com/](https://aicyberchallenge.com/).
5. **Taesoo Kim, HyungSeok Han, Soyeon Park, Dae R. Jeong, Dohyeok Kim, et al. (Team Atlanta — Georgia Tech, KAIST, POSTECH, Samsung Research)**, *ATLANTIS: AI-driven Threat Localization, Analysis, and Triage Intelligence System* (September 2025) — [https://arxiv.org/abs/2509.14589](https://arxiv.org/abs/2509.14589) and [https://github.com/Team-Atlanta/aixcc-afc-atlantis](https://github.com/Team-Atlanta/aixcc-afc-atlantis).
6. **Trail of Bits**, *Buttercup: Open-Source Cyber Reasoning System Technical Architecture & AIxCC Post-Mortem* (August 8, 2025) — [https://blog.trailofbits.com/2025/08/08/buttercup-is-now-open-source/](https://blog.trailofbits.com/2025/08/08/buttercup-is-now-open-source/) and [https://github.com/trailofbits/buttercup](https://github.com/trailofbits/buttercup).
7. **OWASP GenAI Security Project**, *OWASP Top 10 for Agentic Applications (`ASI01–ASI10`)* (December 9, 2025) & *OWASP Top 10 for LLM Applications 2026* (August 3, 2026) — [https://genai.owasp.org/](https://genai.owasp.org/).
8. **MITRE Corporation**, *MITRE ATLAS (Adversarial Threat Landscape for Artificial-Intelligence Systems) v2026.12* (Data tag `v6.2.0`, December 23, 2026; superseding `v2026.10` of October 28, 2026) — [https://atlas.mitre.org/](https://atlas.mitre.org/).
9. **SLSA Community (OpenSSF)**, *Supply-chain Levels for Software Artifacts (SLSA) Specification v1.2 — Build Track (`L0–L3`) & Source Track (`L1–L4`)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/](https://slsa.dev/spec/v1.2/).
10. **Edoardo Debenedetti, Ilia Shumailov, Tianqi Fan, Jamie Hayes, Nicholas Carlini, Daniel Fabian, Christoph Kern, Chongyang Shi, Andreas Terzis, and Florian Tramèr**, *Defeating Prompt Injections by Design (`CaMeL`)* (March 2025) — [https://arxiv.org/abs/2503.18813](https://arxiv.org/abs/2503.18813).
11. **Hwiwon Lee, Ziqi Zhang, Hanxiao Lu, and Lingming Zhang**, *SEC-bench: Automated Benchmarking of LLM Agents on Real-World Software Security Tasks* (June 2025) — [https://arxiv.org/abs/2506.11791](https://arxiv.org/abs/2506.11791).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

Consistent with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6A2` (`volatile_pct: 16`, strictly `<= 18%`) tracks rapidly evolving CRS designs, model-routing economics, and live threat taxonomies via Git-versioned Curriculum-CI without modifying the stable ILOs above:

- **Post-AIxCC Open-Source CRS Baselines (`2026-12-29`):** Anchored in the August 2025 DARPA AIxCC open-source releases (**Atlantis** and **Buttercup**), contrasting reasoning-heavy vs. non-reasoning cost-optimized routing (`~$152/task` average; `$181/point` in Buttercup with `>90%` accuracy).
- **Live Agentic Threat Taxonomies:** Threat-modeling labs synchronize strictly against **OWASP Agentic Top 10 (`ASI01–ASI10`, Dec 2025)**, **OWASP LLM Top 10 2026 (Aug 2026)**, and **MITRE ATLAS v2026.12 (Dec 23, 2026: 17 tactics, 240 techniques, 44 mitigations, 85 case studies)**, automatically rejecting silently removed ATLAS identifiers (`AML.T0019`, `AML.T0024.002`, historically dropped in the `v2026.10` Oct 28, 2026 STIX cleanup) in CI checks.
- **Sovereign Compute & Regulatory Anchors:** Cost-modeling studios update local Prometheus GPU amortization curves (referencing `8× HGX H100` `215.8`-day pure CapEx break-even vs. AWS `p5.48xlarge` plus full power/cooling/ops TCO and neo-cloud sensitivity bands) alongside active **EU CRA Art. 14** (`11 Sep 2026`), **SLSA v1.2 Build L3 / Source L4**, and **EU AI Act Omnibus** timelines (`2 Dec 2027` Annex III).

---

## Diagrams

### Multi-Agent CRS Control Plane & Isolated Oracle Architecture (`Aegis-CRS`)

```mermaid
flowchart TB
    subgraph ORCH["Deterministic Control Plane (Zero Untrusted Execution)"]
        FSM["Finite-State Orchestrator &<br/>Budget Governor (Token + Time Caps)"]
        BB[("Content-Addressed Blackboard<br/>SARIF · PoVs · Diffs · Audit Log")]
        RTR["Tiered Model Router<br/>Fast Non-Reasoning vs. Deep Reasoning"]
    end

    subgraph AGENTS["Stateless Stochastic Agents (Prometheus Sovereign GPUs)"]
        LOC["Localization Agent<br/>(CPG-Sliced Context)"]
        HAR["Harness & Seed Agent"]
        PAT["Patch Synthesis Agent<br/>(Schema-Constrained Diffs)"]
    end

    subgraph SANDBOX["Air-Gapped Deterministic Oracles (Tartarus, --network=none)"]
        FUZZ["LibAFL / Jazzer Fuzzing Pods"]
        BLD["Hermetic Build & Sanitizer Verifier"]
        REG["Anti-Overfitting Regression &<br/>Neighborhood Mutation Gate"]
    end

    subgraph GOV["Governance & Provenance (Foundry)"]
        SLSA["SLSA v1.2 Build L3 Attestation +<br/>Source L4 Two-Party Human Review"]
    end

    FSM <--> BB
    FSM --> RTR
    RTR --> LOC
    RTR --> HAR
    RTR --> PAT
    LOC --> BB
    HAR --> BLD
    BLD --> FUZZ -->|"Verified PoV"| BB
    PAT --> REG
    REG -->|"PoV Fixed + 100% Tests + Mutation OK"| BB
    BB --> SLSA
```

### Five-Phase Signature Lab Progression (`CHU-6A2`)

```mermaid
flowchart LR
    B["1. BUILD<br/>Aegis-CRS Blackboard,<br/>Tiered Router &<br/>Air-Gapped Sandboxes"] --> P["2. PROVE<br/>Termination/Budget Bounds,<br/>Non-Bypassable Oracle &<br/>Cost-Recall Pareto Frontier"]
    P --> BR["3. BREAK (Tartarus)<br/>4 Synthetic Stress Repos:<br/>Comment Injection · Loop Trap<br/>PoV Overfit · Build Deputy"]
    BR --> D["4. DEFEND<br/>Channel Delimiting,<br/>Circuit Breakers &<br/>Mutation Patch Gate"]
    D --> L["5. LITIGATE & VIVA<br/>SLSA v1.2 Source L4,<br/>CRA / AI Act Dossier +<br/>25-Min Tier 0 Oral Defence"]
```
