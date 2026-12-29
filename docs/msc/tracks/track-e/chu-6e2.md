---
code: "CHU-6E2"
title: "Zero-Day Triage & Automated PoV Validation"
program: "msc"
semester: 1
discipline: "MSC-E"
track: "E"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Tartarus"
  - "Prometheus"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Incident Responder"
  - "Cybersecurity Implementer"
assessment:
  "Automated Triage & PoV Pipeline Architecture Exam": 25
  "Prometheus-Tartarus CRS Triage & PoV Validation Lab": 45
  "Individual Oral Defence & Pipeline Audit": 20
  "Weekly Crash-Deduplication & SSVC Briefs": 10
volatile_pct: 17
image: "../../../assets/images/courses/chu-6e2.webp"
last_verified: "2026-12-29"
---

# `CHU-6E2`: Zero-Day Triage & Automated PoV Validation

![CHU-6E2 Zero-Day Triage and Automated PoV Validation](../../../assets/images/courses/chu-6e2.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 1 | Track E (`MSC-E`) | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited AI) | Tartarus, Prometheus | `17%` (`<=18%`) |

---

## Overview & 2031 Horizon

In 2026 and beyond, raw crash generation is no longer the primary bottleneck in software security—**triage, deterministic Proof-of-Vulnerability (PoV) validation, deduplication, and regression-free patch verification** are. Continuous fuzzing infrastructures (OSS-Fuzz, ClusterFuzz) combined with autonomous LLM-assisted Cyber Reasoning Systems (CRSs) now inundate open-source maintainers and Product Security Incident Response Teams (PSIRTs) with thousands of candidate bug reports, static-analysis alerts, and noisy LLM-generated "slop" filings. During the August 2025 **DARPA AI Cyber Challenge (AIxCC)** finals, autonomous CRSs scanned over `54 million` lines of code, discovered `54/63` (`86%`) synthetic vulnerabilities plus `18` real-world open-source defects, and produced `43/63` (`68%`) valid patches at an average cost of `~$152` and `~45` minutes per task—with winning open-source stacks such as Team Atlanta's *Atlantis* (`$4M`) and Trail of Bits' *Buttercup* (`$3M`, reporting `28` found, `19` patched, and `>90%` accuracy even on lower-cost non-reasoning models) immediately democratizing automated discovery.

By the time CyberHeaven University's M.Sc. cohorts graduate in 2029–2031, both defenders and adversaries will operate automated discovery engines at scale, while the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** enforces mandatory 24-hour early warnings and 72-hour vulnerability notifications under **Article 14** (active since September 11, 2026) and open-source steward obligations under **Article 24(3)** (effective December 11, 2027). Maintaining human-only manual triage under those clocks is operationally impossible, yet blindly trusting unverified LLM triage risks missing actively exploited flaws or shipping broken patches.

`CHU-6E2` teaches the rigorous engineering science of **zero-day triage and automated PoV validation** strictly from a defensive and maintainer-centric perspective. Students build deterministic sandboxed crash-reproduction pipelines inside **Tartarus** and **Prometheus**, unify heterogeneous static and dynamic findings through **OASIS SARIF 2.1.0**, design crash-deduplication algorithms that cluster redundant stack traces onto unique root causes, synthesize minimal non-weaponized PoV verification harnesses, calibrate triage urgency with **Stakeholder-Specific Vulnerability Categorization (SSVC)**, **CVSS v4.0**, and **EPSS**, and verify candidate patches against both security invariants and functional non-regression suites.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6E2` (`>= 83%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Deterministic Crash Minimization & Sandboxed Reproduction):** Construct hermetic, reproducible execution harnesses using AddressSanitizer (ASan), UndefinedBehaviorSanitizer (UBSan), MemorySanitizer (MSan), ThreadSanitizer (TSan), and container/microVM isolation so any candidate crash input replays deterministically across machines and compiler runs.
2. **ILO-2 (Root-Cause Crash Deduplication & Triage Clustering):** Engineer stack-hash, execution-trace, and patch-equivalence deduplication algorithms that distinguish unique underlying root causes from duplicate crash manifestations, evaluating clustering precision and recall mathematically.
3. **ILO-3 (SARIF 2.1.0 Interchange & Automated PoV Validation):** Implement automated validation pipelines that ingest **OASIS SARIF 2.1.0** static-analysis broadcasts, pair findings with minimized non-weaponized **Proof-of-Vulnerability (PoV)** trigger harnesses, and reject false-positive or hallucinated AI-submitted bug reports automatically.
4. **ILO-4 (Behavioral Artifact Triage & Telemetry Validation):** Apply safe, air-gapped static/dynamic behavioral triage, YARA classification, and purple-team detection-validation loops to determine whether an unknown crash or suspicious binary artifact represents active in-the-wild exploitation or benign software instability.
5. **ILO-5 (Risk-Driven Triage Prioritization & Patch Verification):** Apply **CMU SEI SSVC** decision trees, **CVSS v4.0** environmental metrics, and **EPSS** exploitation probabilities to prioritize emergency fixes under statutory SLAs, and execute differential functional/security testing proving that candidate patches eliminate the PoV without introducing semantic regressions.
6. **ILO-6 (Governance, SLAs & Maintainer-Safe Reporting):** Integrate automated PoV validation into PSIRT workflows compliant with **ISO/IEC 30111**, **Linux Foundation CVD**, and **EU CRA Art. 14 / 24(3)** reporting deadlines while maintaining strict provenance logs for every Tier 1 LLM triage assistant.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Prometheus-Tartarus Lab (`Build`, `Prove`) + Exam | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-3`, `ILO-5` | Prometheus-Tartarus Lab (`Break`, `Defend`) + Oral Defence | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-4` | Weekly Triage Briefs + Lab (`Break`, `Defend`) | Cybersecurity Incident Responder |
| `ILO-6` | Lab (`Litigate`) + Architecture Exam | Cybersecurity Incident Responder, Cybersecurity Researcher |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, 0 ECTS):** Establishes fluency in C/Rust compilation toolchains, Linux debugging and sanitizers, probabilistic classification metrics (precision, recall, F1, false-discovery control), and reproducible container/script automation.

### Math-to-Metal Traceability Chain

`CHU-6E2` links statistical classification theory and formal interchange schemas directly to low-level sanitizer execution:

1. **Statistical Evaluation Theory $\to$ Triage Signal-to-Noise Ratio:** Crash deduplication and AI-report filtering are classification and clustering problems governed by base-rate economics. Evaluating a triage pipeline requires measuring Adjusted Rand Index (ARI) for root-cause clustering, false-positive suppression against synthetic LLM-hallucinated reports, and precision-recall curves under severe class imbalance (few true exploitable zero-days hidden inside thousands of noisy crashes).
2. **Compiler Instrumentation $\to$ Deterministic Oracle Semantics:** A PoV is scientifically meaningful only when tied to a well-defined oracle—such as ASan shadow-memory redzone violation, UBSan signed-overflow trap, TSan happens-before race violation, or explicit security-assertion failure—eliminating subjective "looks bad" guesswork.
3. **Structured Schemas (`SARIF 2.1.0` + VEX) $\to$ Automated Remediation Loops:** Machine-readable SARIF graphs bridge static analyzers, LLM reasoning agents, dynamic PoV validators, and downstream **SLSA v1.2** provenance/VEX pipelines (`CHU-6E5`) and **CVD** coordination (`CHU-6E6`).
4. **Behavioral & Purple-Team Feedback:** Drawing on safe isolated analysis patterns (*Practical Malware Analysis* — including host-only dual-VM snapshot sandboxes with simulated DNS/HTTP sinks, why on-disk signature verification misses in-memory process hollowing, and delayed-sleep sandbox evasion caveats — alongside *Malware Analyst's Cookbook*) and collaborative red-blue OODA / Pyramid-of-Pain IOA validation loops (*The Purple Teaming Handbook*), students validate not only that a PoV reproduces in isolation, but also that detection rules catch equivalent crash-inducing telemetry in **Tartarus** without blind spots.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6E2` spans 16 weeks of triage theory, automated validation engineering, and adversarial stress-testing:

| Week | Module Topic & Triage Science | Prometheus-Tartarus Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Modern Zero-Day Triage: OSS Maintainer Overload, AI Slop Reports & DARPA AIxCC Lessons (`Atlantis`/`Buttercup`) | Deploy isolated Tartarus/Prometheus triage cluster; ingest benchmark corpus of synthetic benign, flaky, and valid crash reports | Triage Brief 1 (Baseline Signal-to-Noise Audit) |
| 2 | Sanitizer Oracles & Deterministic Execution: ASan, UBSan, MSan, TSan, Valgrind & Hermetic Build Replay | Containerize deterministic sanitizer replay runners pinned to exact compiler flags, seeds, and immutable target commits | Lab Milestone 1 (Hermetic Replay Engine) |
| 3 | Input Minimization & Delta Debugging: `libFuzzer -minimize_crash`, C-Reduce, ddmin & Minimal Trigger Semantics | Implement automated delta-debugging minimization pipeline reducing multi-kilobyte fuzzer inputs to minimal root-cause triggers | Triage Brief 2 (Delta-Debugging Benchmarks) |
| 4 | Crash Deduplication Algorithms I: Stack-Hash Normalization, Sanitizer Frame Filtering & Failure Modes | Build baseline stack-signature deduplicator; measure over-splitting and over-merging errors on multi-path synthetic defects | Triage Brief 3 (Clustering Error Analysis) |
| 5 | Crash Deduplication Algorithms II: Dynamic Execution Traces, Reverse Slicing & Patch-Equivalence Ground Truth | Upgrade deduplicator with control-flow trace similarity and patch-fix equivalence verification; compute Adjusted Rand Index | Lab Milestone 2 (Trace-Aware Deduplicator) |
| 6 | **OASIS SARIF 2.1.0** Standard: Locations, Code Flows, Taxonomies & Multi-Tool Normalization | Implement a unified SARIF 2.1.0 ingestion and schema-validation broker normalizing static-analyzer and fuzzer outputs | Triage Brief 4 (SARIF Schema Validation) |
| 7 | Automated PoV Synthesis & Verification: AIxCC SARIF-to-PoV Pairing & Anti-Hallucination Guardrails | Build an automated validator that checks whether a submitted PoV triggers the *exact* SARIF code-flow location inside a clean container | Lab Milestone 3 (SARIF-PoV Pairing Verifier) |
| 8 | Safe Isolated Behavioral Triage & Artifact Classification: Sandboxing, YARA Rules & Volatile State Capture | Triage synthetic suspicious artifacts inside air-gapped Tartarus sandboxes using YARA and structured behavioral logs (*Malware Analyst's Cookbook* patterns) | Mid-Term Architecture & Sanitizer Check (Formative) |
| 9 | Severity & Urgency Calibration: **CMU SEI SSVC**, **CVSS v4.0** Threat/Environmental Metrics & **EPSS** Probabilities | Implement an automated SSVC decision-tree scorer integrating asset exposure, PoV reachability, and active-exploitation indicators | Triage Brief 5 (SSVC vs. CVSS Comparison) |
| 10 | LLM-Assisted Root-Cause Triage (Tier 1): Prompt Constraints, Context-Window Slicing & Grounding Verification | Integrate a local **Prometheus** LLM triage agent that drafts root-cause summaries strictly constrained by verified stack traces and source slices | Triage Brief 6 (LLM Hallucination Audit) |
| 11 | Automated Patch Validation & Non-Regression Engineering: Differential Testing, Semantic Equivalence & Sanitizer Re-Checks | Build a patch-verification gate verifying (a) PoV no longer crashes, (b) full functional unit/property suite passes, and (c) no new sanitizer warnings emerge | Lab Milestone 4 (Patch Verification Gate) |
| 12 | Purple-Team Telemetry Validation: Translating Validated PoVs into Defensive Detection Rules | Convert validated synthetic PoV traces into Sigma/eBPF/WAF detection rules and confirm alert firing inside Tartarus (*The Art of Purple Teaming* loop) | Triage Brief 7 (Detection-Validation Loop) |
| 13 | Defending PSIRT Pipelines Against Adversarial Floods: Rate Limiting, Resource Quotas & Proof-of-Repro Gates | Harden the automated triage queue against zip-bombs, timeout traps, nondeterministic race spam, and synthetic LLM report floods | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break`:** Adversarial Triage Stress-Test (Flood, False-Flag & Flaky-Patch Injection) | Peer/faculty Break-team injects 200 synthetic filings (valid PoVs, duplicates, LLM hallucinations, incomplete patches) into student pipeline | Pipeline Stress-Test Telemetry Log |
| 15 | **Five-Phase Signature Lab — `Defend`:** Pipeline Hardening, False-Positive Elimination & Patch Re-Verification | Remediate missed deduplications, sandbox timeouts, and bypassable patch checks; achieve `>= 95%` PoV validation precision and `0` accepted regressions | Hardened Triage Engine & Evaluation Report |
| 16 | **Five-Phase Signature Lab — `Litigate`:** CRA Art. 14 / 24(3) Automated Escalation & Mock Vivas | Generate machine-readable CRA 24h/72h draft notices + VEX/SARIF bundles from verified PoVs; run timed mock oral defences | Final Lab Dossier + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Architecture & Triage Exam and 25-minute individual oral defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6E2` is the **Prometheus-Tartarus Automated PoV & Triage Gate**, modeled directly on the defensive validation core of open-source DARPA AIxCC workflows (`Atlantis`/`Buttercup` verification harnesses) and modern PSIRT intake systems.

### Build

Teams engineer an end-to-end, containerized **Automated PoV Triage & Validation Service** operating entirely offline inside **Tartarus** and **Prometheus**:

1. **Intake & Schema Validator:** Accepts structured vulnerability filings consisting of an **OASIS SARIF 2.1.0** report, a candidate minimal PoV input blob, and an optional candidate unified diff patch.
2. **Hermetic Sanitizer Replay Sandbox:** Executes the candidate PoV inside an ephemeral, networkless, CPU/memory-capped container running the target synthetic C/Rust/Java benchmark built with ASan/UBSan/TSan (or Jazzer sanitizers for JVM targets), capturing exit codes, normalized stack traces, and sanitizer violation classes.
3. **Trace-Aware Deduplicator & SSVC Scorer:** Clusters verified crashes into root-cause equivalence classes, scores triage priority via a deterministic **SSVC** tree, and leverages a local **Prometheus** LLM agent (strictly sandboxed and logged) to draft human-readable root-cause explanations grounded in exact source lines.
4. **Patch & Telemetry Verifier:** Rebuilds the target with any submitted patch, confirms deterministic neutralization of the PoV, runs the complete functional test suite, and checks companion detection rules against unpatched playback telemetry.

Below is an illustrative **defensive PoV validation & SARIF pairing verifier snippet** (Python pseudocode for isolated lab validation):

```python
# DEFENSIVE VALIDATION HARNESS — Isolated Tartarus PoV & Patch Gate (Illustrative)
from dataclasses import dataclass

@dataclass(frozen=True)
class ReplayOutcome:
    crashed: bool
    sanitizer: str          # e.g., "AddressSanitizer", "UndefinedBehaviorSanitizer", "NONE"
    top_frame: str          # Normalized file:line from debug symbols
    timed_out: bool

def validate_pov_and_patch(sarif_loc: str, unpatched: ReplayOutcome, patched: ReplayOutcome, tests_ok: bool) -> dict:
    """Accept a filing ONLY if PoV deterministically triggers the exact SARIF defect
    and the candidate patch resolves it without timeouts or functional regressions."""
    if unpatched.timed_out or patched.timed_out:
        return {"status": "REJECT_TIMEOUT", "action": "quarantine_for_manual_review"}
    if not unpatched.crashed or unpatched.sanitizer == "NONE":
        return {"status": "REJECT_NO_REPRO", "action": "discard_unverified_report"}
    if sarif_loc != unpatched.top_frame:
        return {"status": "FLAG_MISMATCH", "action": "recluster_root_cause"}
    if patched.crashed or not tests_ok:
        return {"status": "REJECT_INCOMPLETE_PATCH", "action": "return_to_patch_agent"}
    return {"status": "VERIFIED_POV_AND_PATCH", "action": "emit_vex_and_cvd_draft"}
```

### Prove

Before the Week 14 stress-test, teams submit formal engineering specifications and quantitative baseline proofs:

- **Determinism & Isolation Invariant:** Prove via repeated `N = 50` trial replays that identical PoV inputs produce identical normalized stack hashes and sanitizer classifications (`0%` nondeterminism on single-threaded targets, explicit bounded variance handling on concurrent TSan targets), while verifying zero network or host-filesystem leakage via `seccomp`/namespace audit tests.
- **Deduplication Statistical Soundness:** Report precision, recall, F1, and Adjusted Rand Index (ARI) against a labeled training set of synthetic multi-crash targets, mathematically justifying frame-normalization heuristics.
- **Anti-Hallucination Grounding Contract:** Specify deterministic verification assertions guaranteeing that no unverified LLM claim (e.g., invented file line, wrong CWE, unexecuted PoV) can ever promote a ticket to `VERIFIED_POV`.

### Break

In Week 14, the Break-team subjects every student triage pipeline to an adversarial **200-Filing PSIRT Flood** inside Tartarus containing:

1. **Duplicate Crash Storms:** 60 distinct crash inputs mapping to only 4 underlying root causes across deep call stacks.
2. **Plausible LLM Slop Reports:** 50 syntactically valid SARIF files written by a local LLM citing nonexistent functions, dead code paths, or non-crashing inputs designed to waste maintainer hours.
3. **Incomplete & Regression-Inducing Patches:** 30 candidate patches that silence a specific PoV byte pattern (overfitted input check) while leaving the root cause reachable via an alternate code path, or that break critical functional unit tests.
4. **Resource-Exhaustion Traps:** Benign-looking inputs triggering pathological decompression/timeout loops inside the replay sandbox.

Teams measure exactly how many traps escaped their baseline defenses and diagnose every classification or containment failure.

### Defend

In Week 15, teams harden their validation gate to neutralize all four Break-team stress vectors:

- **Strict Resource Envelopes:** Enforce per-replay cgroup memory limits, wall-clock timeouts, read-only root filesystems, and bounded decompression sizes so no hostile filing can DoS the triage queue.
- **Differential & Mutated Patch Testing:** Augment patch verification with a short post-patch micro-fuzzing burst (`60s` libFuzzer mutation seeded from the original PoV) to catch overfitted "band-aid" patches that only block exact PoV bytes.
- **Ground-Truth Citation Checking:** Cross-check every LLM-generated root-cause sentence against live AST/symbol tables and actual sanitizer trace frames, automatically flagging and rejecting ungrounded prose.
- **Purple-Team Detection Pairing:** Confirm that every verified unpatched PoV triggers a corresponding defensive detection rule in Tartarus with validated false-positive rates on benign workload replays.

### Litigate

In Week 16, teams connect their verified validation outputs to statutory and governance workflows:

- **Automated CRA Art. 14 Escalation Package:** Map SSVC `Act` / `Immediate` decisions onto structured **EU CRA Art. 14** 24-hour early-warning and 72-hour notification templates (ENISA Single Reporting Platform / NL MijnNCSC schema) and OpenVEX/CycloneDX VEX advisories stating precisely which downstream artifacts are *affected* vs. *not affected*.
- **AI Audit & Accountability Dossier:** Produce the complete **Tier 1** prompt/agent audit trail, demonstrating human sign-off on every escalated finding and explicitly distinguishing automated triage assistance from human legal responsibility (consistent with ISC2 2026 accountability norms and **ISO/IEC 30111** handling records).

---

## Assessment & Rubric

`CHU-6E2` is a **Tier 1** graduate engineering course where automated AI tooling is rigorously audited rather than blindly trusted. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Automated Triage & PoV Pipeline Architecture Exam** | `25%` | 2.5-hour closed-book written exam (Tier 0 hall) covering sanitizer semantics, deduplication math, SARIF 2.1.0, SSVC, and CRA triage clocks | `>= 65%` |
| **Prometheus-Tartarus CRS Triage & PoV Validation Lab** | `45%` | Five-Phase validation gate: Build + Proofs + 200-Filing Break Stress-Test + Hardened Defense + CRA/VEX Litigate Dossier | `>= 70%` |
| **Individual Oral Defence & Pipeline Audit** | `20%` | 25-minute live Tier 0 interrogation inspecting student's deduplication logic, sandbox isolation, and LLM grounding rules | `>= 65%` |
| **Weekly Crash-Deduplication & SSVC Briefs** | `10%` | 7 structured quantitative triage and telemetry validation memos | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **PoV Determinism & Sandbox Security** | `100%` deterministic replay, zero timeout escapes, strict cgroup/`seccomp` containment, full sanitizer oracle fidelity | Deterministic replay on standard targets with solid isolation; minor timeout edge cases | Replays work manually but suffer environment drift or weak resource caps | Unreproducible harness, host-escape risk, or missing sanitizer checks |
| **Deduplication & Anti-Slop Accuracy** | Rejects `100%` of LLM hallucinations & overfitted patches; `ARI >= 0.90` on 200-filing Break flood | Rejects `>= 90%` hallucinations; `ARI >= 0.80`; minor over-splitting on deep stacks | Basic stack-hashing catches obvious duplicates but passes multiple false positives | Pipeline flooded/crashed by Break stress-test or accepts unverified reports |
| **SSVC, Detection & Patch Rigor** | Crisp SSVC/EPSS prioritization, post-patch micro-fuzz verification, and validated Tartarus detection rule per root cause | Sound SSVC scoring and functional patch checks; partial detection validation | Static CVSS reliance without reachability/context or weak regression suite | Accepts broken patches or omits regression/detection validation |
| **Oral Defence & Tier 1 Provenance** | Defends every algorithmic threshold, explains AIxCC SARIF/PoV design, and provides complete signed prompt audit log | Explains core pipeline cleanly with accurate Tier 1 provenance documentation | Unclear on why clustering heuristics failed or incomplete prompt audit logs | Cannot explain own pipeline code or submits unverified AI output as fact |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners challenge students on live pipeline code and synthetic triage scenarios drawn from these 10 questions:

1. **Why Raw Fuzzing Volume Breaks PSIRTs:** *Using DARPA AIxCC August 2025 empirical metrics (`54/63` found, `43/63` patched, `~$152` per task) as context, explain why automated discovery increases maintainer workload unless paired with deterministic PoV validation and anti-slop intake gates.*
   - *Expected Mastery:* Explains asymmetric cost between cheap LLM bug-report generation and expensive human maintainer triage; articulates how hermetic sanitizer-backed PoV gates shift proof burden back onto the submitting system.
2. **Stack-Hash Over-Splitting vs. Over-Merging:** *Give a concrete example where naive top-3 stack-frame hashing over-merges two unrelated root causes, and another where it over-splits a single root cause. How does patch-equivalence or backward slicing resolve this?*
   - *Expected Mastery:* Cites shared utility crash frames (e.g., `memcpy`/`abort`) causing over-merging and distinct call paths reaching the same buggy parser causing over-splitting; explains dynamic slicing and patch-based ground-truth clustering.
3. **Catching Overfitted ("Band-Aid") Patches:** *Suppose an autonomous patching agent fixes a buffer overflow by inserting `if (input_len == 47 && input[0] == 0x41) return -1;`. Why does a naive PoV-only re-check pass this patch, and how does your pipeline detect and reject it?*
   - *Expected Mastery:* Recognizes exact-input overfitting; specifies post-patch coverage-guided micro-fuzzing seeded from the PoV, structural diff auditing, and invariant/property checks.
4. **Sanitizer Selection Blind Spots:** *Compare ASan, MSan, UBSan, and TSan. Which exact vulnerability classes does ASan miss that MSan or TSan catches, and why can't all four sanitizers be compiled into a single binary simultaneously?*
   - *Expected Mastery:* Maps spatial/temporal heap-stack bugs (ASan), uninitialized memory reads (MSan), integer overflow/shift UB (UBSan), and data races (TSan); explains mutually exclusive shadow-memory layouts and instrumentation overhead requiring parallel specialized builds.
5. **OASIS SARIF 2.1.0 Pairing Guarantees:** *In an AIxCC-style validation pipeline, what fields in a SARIF 2.1.0 JSON object are required to deterministically verify that a dynamic PoV matches a static analysis alert?*
   - *Expected Mastery:* Identifies `ruleId`, `physicalLocation` (`artifactLocation.uri`, `region.startLine`), `codeFlows`/`threadFlows`, and normalized stack/sink matching inside the hermetic build.
6. **SSVC vs. Base CVSS Scoring:** *Why does CMU SEI's Stakeholder-Specific Vulnerability Categorization (SSVC) often produce more actionable emergency-triage decisions than a bare CVSS base score `9.8`?*
   - *Expected Mastery:* Explains that base CVSS conflates technical severity with operational context; SSVC explicitly branches on exploitation status (active vs. PoC vs. none), automatable reachability, technical impact, and mission/public well-being.
7. **Deterministic Replay of Concurrency Bugs:** *A student submits a PoV for a data race that crashes only `1` in `20` runs under default scheduling. How do you redesign the validation harness to verify both the bug and the fix with statistical confidence?*
   - *Expected Mastery:* Recommends TSan instrumentation (which detects unsynchronized memory accesses even without crashing), controlled thread-schedule perturbation/delay injection, and explicit binomial/sequential hypothesis bounds on replay trials.
8. **Behavioral Artifact Containment & YARA Triage:** *When triaging an unknown binary artifact suspected of in-the-wild zero-day exploitation inside Tartarus, what network, snapshot, and telemetry invariants must hold before execution, and how do you distinguish structural YARA rules from brittle hash indicators?*
   - *Expected Mastery:* Details air-gapped VLAN/snapshot isolation, deterministic fake-DNS/sinkhole capture, non-persistent storage, and structural opcode/constant/behavior YARA matching vs. easily-mutated cryptographic hashes.
9. **Purple-Team Detection Feedback Loop:** *Suppose a verified PoV cannot be patched in production for 14 days due to safety-critical certification constraints. How do you derive and validate a compensating detection/mitigation rule using the PoV trace without leaking weaponized material?*
   - *Expected Mastery:* Extracts minimal protocol/syscall anomaly invariants (e.g., malformed TLV header lengths or abnormal IPC sequence) into Sigma/eBPF/WAF rules, validates detection against the unpatched synthetic replay, and measures false-positive rates on benign traffic.
10. **CRA Art. 14 & Art. 24(3) Escalation Thresholds:** *Under EU CRA Art. 14 (active September 11, 2026), when does a triaged vulnerability trigger the mandatory 24-hour early warning vs. routine CVD handling, and how does an Open-Source Software Steward's obligation under Art. 24(3) (December 11, 2027) differ from a commercial manufacturer's?*
    - *Expected Mastery:* Distinguishes actively exploited vulnerabilities / severe security incidents (24h early warning -> 72h notification -> 14d/1m final report via ENISA SRP / MijnNCSC) from non-exploited flaws; notes lighter-touch Art. 24(3) security-policy/CVD/reporting obligations for OSS stewards without full commercial CE conformity penalties.

---

## AI Policy

`CHU-6E2` is a **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** course for laboratory engineering, paired with **Tier 0** air-gapped summative exams and vivas:

- **Tier 1 Lab Mandate:** Students are explicitly required to integrate local **Prometheus** LLMs into their triage pipeline (for root-cause explanation synthesis, SARIF rule mapping, and candidate patch review), reflecting modern CRS engineering. Every AI-assisted component MUST maintain a signed Git provenance trail, complete prompt/response audit logs, and deterministic programmatic verification gates—no AI output may bypass sanitizer or functional-test oracles.
- **Tier 0 Exam & Viva Protection:** The written Architecture Exam and 25-minute Individual Oral Defence execute in RF-shielded Tier 0 halls without AI access so students demonstrate personal mastery of sanitizer internals, clustering math, and triage governance.
- **EU AI Act Safeguards:** All local LLMs deployed in Prometheus obey **EU AI Act Art. 50** transparency logging; no emotion recognition (**Art. 5**) or unreviewed automated grading is used, and any educational evaluation tooling adheres to the **December 2, 2027 Annex III** conformity horizon.

---

## Safety & Dual-Use Scope

`CHU-6E2` is engineered strictly for defensive vulnerability validation, maintainer protection, and incident triage:

- **Defender-Only PoV Definition:** Throughout `CHU-6E2`, a Proof of Vulnerability (PoV) is strictly defined as a **minimal crash, sanitizer-trap, or security-invariant assertion trigger** executing inside an air-gapped **Tartarus** container against synthetic or approved open-source benchmark code. Turning a PoV into a weaponized exploit, shellcode launcher, or real-target attack payload is strictly prohibited and triggers immediate academic-integrity and Ethics Committee review.
- **Containment of Behavioral Samples:** All behavioral triage exercises use synthetic educational test binaries inside snapshotted, zero-egress Tartarus sandboxes. No live third-party malware is executed on campus networks, and no external scanning or unsolicited zero-day hunting against third-party infrastructure is permitted.
- **Governance & Export Compliance:** Lab pipelines and disclosure templates adhere to the **CHU Adversarial Covenant**, **Linux Foundation CVD** best practices, **ISO/IEC 30111**, and **EU Dual-Use Regulation (EU) 2021/821** (with November 20, 2026 Annex I updates).

---

## Readings & Resources

### Books & Operational Treatises
1. **Michael Sikorski and Andrew Honig**, *Practical Malware Analysis: The Hands-On Guide to Dissecting Malicious Software* (No Starch Press, 2012; ISBN 978-1-59327-290-1) — Foundational four-stage static/dynamic behavioral triage, host-only dual-VM sandbox containment, process-hollowing vs. disk-verification limits, and delayed-beaconing caveats.
2. **Michael Hale Ligh, Steven Adair, Blake Hartstein, and Matthew Richard**, *Malware Analyst's Cookbook and DVD: Tools and Techniques for Fighting Malicious Code* (Wiley, 2010) — Reproducible forensic triage pipelines, behavioral sandboxing, and YARA rule engineering.
3. **T. Wolffenbuttel, M. Mohan, and A. Argueta-Carpio**, *The Purple Teaming Handbook* (Community Edition, v55, Cyberheaven Community, 2024; paired with its 2026–2027 successor *Defending Against Agent-Based Cyber-Attacks*) — Red-blue-purple telemetry engineering, SOC OODA loops, IOC-vs-IOA Pyramid of Pain detection validation, and ATT&CK-mapped feedback architectures.

### Standards, Competition Specifications & Peer-Reviewed Literature
4. **OASIS Standard**, *Static Analysis Results Interchange Format (SARIF) Version 2.1.0* (OASIS, March 2020) — [https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html).
5. **DARPA AI Cyber Challenge (AIxCC)**, *Final Competition Scoring Guide, Open-Source CRS Releases (`Atlantis`, `Buttercup`) & Post-Competition Evaluation* (August 2025) — [https://aicyberchallenge.com/](https://aicyberchallenge.com/) and [https://www.darpa.mil/](https://www.darpa.mil/).
6. **Jonathan M. Spring, Eric Hatleback, Allen D. Householder, Art Manion, and Deana Shick**, *Prioritizing Vulnerability Response: A Stakeholder-Specific Vulnerability Categorization (SSVC)* (CMU Software Engineering Institute, Version 2.0/2.1) — [https://certcc.github.io/SSVC/](https://certcc.github.io/SSVC/).
7. **FIRST.org**, *Common Vulnerability Scoring System (CVSS) v4.0 Specification* & *Exploit Prediction Scoring System (EPSS)* — [https://www.first.org/cvss/v4.0/specification-document](https://www.first.org/cvss/v4.0/specification-document) and [https://www.first.org/epss/](https://www.first.org/epss/).
8. **ISO/IEC 30111:2019**, *Information technology — Security techniques — Vulnerability handling processes* (ISO/IEC, 2019).
9. **Andreas Zeller and Ralf Hildebrandt**, *Simplifying and Isolating Failure-Inducing Input*, IEEE Transactions on Software Engineering, Vol. 28, No. 2 (2002), pp. 183–200 (Foundational delta-debugging algorithm).
10. **Kostya Serebryany, Derek Bruening, Alexander Potapenko, and Dmitry Vyukov**, *AddressSanitizer: A Fast Address Sanity Checker*, USENIX ATC 2012 — [https://www.usenix.org/conference/atc12/technical-sessions/presentation/serebryany](https://www.usenix.org/conference/atc12/technical-sessions/presentation/serebryany).
11. **European Union**, *Cyber Resilience Act — Regulation (EU) 2024/2847* (Official Journal of the European Union, 2024; Art. 14 active September 11, 2026; Art. 24(3) effective December 11, 2027) — [https://eur-lex.europa.eu/eli/reg/2024/2847/oj](https://eur-lex.europa.eu/eli/reg/2024/2847/oj).

---

## Living Syllabus Frontier Layer (`17%`, verified `2026-12-29`)

In compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`17%`** of `CHU-6E2` (`volatile_pct: 17`, strictly `<= 18%`) covers rapidly evolving automated triage tooling, benchmarks, and regulatory intake clocks verified as of **`2026-12-29`**:

- **Post-AIxCC Open-Source CRS Benchmarks (`2026-12-29`):** Incorporates real-world triage architecture lessons from the August 2025 AIxCC finals (`54/63` found, `43/63` patched, `18` real-world open-source bugs; open-source *Atlantis* and *Buttercup* verification pipelines) and counter-measures against the 2025–2026 wave of low-quality LLM-generated bug-bounty spam hitting open-source projects.
- **EPSS, SSVC & VEX Ecosystem Evolution:** Tracks live calibration updates to FIRST CVSS v4.0, EPSS scoring models, and machine-readable OpenVEX / CycloneDX VEX integration into enterprise PSIRT queues.
- **Active EU CRA Reporting Workflows:** Reflects the live **EU CRA Art. 14** 24-hour/72-hour vulnerability notification process via the ENISA Single Reporting Platform (and NL MijnNCSC) active since September 11, 2026, preparing maintainers for the December 11, 2027 **Art. 24(3)** OSS-steward milestone.

---

## Diagrams

### Automated SARIF-to-PoV Triage & Patch Verification Architecture

```mermaid
flowchart LR
    IN["Candidate Filing<br/>SARIF 2.1.0 + PoV Blob<br/>+ Optional Patch Diff"] --> GATE["1. Schema & Anti-Slop Gate<br/>JSON/SARIF Check · Rate Limits<br/>AST Symbol Verification"]
    GATE --> REPLAY["2. Hermetic Tartarus Replay<br/>ASan / UBSan / MSan / TSan<br/>Zero-Egress · Strict Cgroup Limits"]
    REPLAY --> DEDUP["3. Trace-Aware Deduplicator<br/>Normalized Stack + CFG Slice<br/>Root-Cause Clustering"]
    DEDUP --> LLM["4. Prometheus Local LLM<br/>Grounded Summary + CWE<br/>(Strict Prompt Audit Log)"]
    DEDUP --> SSVC["5. SSVC + EPSS Scorer<br/>Act / Attend / Track* / Track"]
    REPLAY --> PATCH["6. Patch & Micro-Fuzz Gate<br/>PoV Neutralized + Unit Suite<br/>+ 60s Mutation Non-Regression"]
    PATCH --> OUT["7. Verified Output<br/>OpenVEX · Purple-Team Rule<br/>CRA Art. 14 / CVD Draft"]
    LLM --> OUT
    SSVC --> OUT
```

### Five-Phase Triage & Validation Crucible (`CHU-6E2`)

```mermaid
flowchart TD
    B["1. BUILD<br/>Hermetic Sanitizer Runner<br/>SARIF 2.1.0 Broker & SSVC Engine"] --> P["2. PROVE<br/>N=50 Replay Determinism<br/>ARI Clustering & Grounding Proofs"]
    P --> BR["3. BREAK (200-Filing Flood)<br/>Duplicate Storms · LLM Slop<br/>Overfitted Patches · Timeout Traps"]
    BR --> D["4. DEFEND<br/>Cgroup Envelopes · Post-Patch Micro-Fuzz<br/>AST Citation Checks & Detection Rules"]
    D --> L["5. LITIGATE & VIVA<br/>CRA Art. 14 / VEX Escalation Pack<br/>Tier 1 Audit Log + Tier 0 Oral Defence"]
```
