---
code: "CHU-6S5"
title: "Systems Security Reading Group"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "1-2-2"
ai_tier: "Tier 0/1"
labs:
  - "Tartarus"
  - "Foundry"
prerequisites:
  - "CHU-502"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Paper-to-Kernel Clean-Room Prototype & Assumption Break": 40
  "Shadow Program Committee Reviews & Discussion Leadership": 25
  "Individual Tier 0 Oral Defence": 20
  "Weekly Technical Paper Critiques & Telemetry Lab Checks": 15
volatile_pct: 15
image: "../../assets/images/courses/chu-6s5.webp"
last_verified: "2026-12-29"
---

# `CHU-6S5`: Systems Security Reading Group

![CHU-6S5 Systems Security Reading Group](../../assets/images/courses/chu-6s5.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `1-2-2` | **Tier 0/1** (Hybrid) | Tartarus, Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Every major systems-security breakthrough—and every catastrophic breach—turns on a hidden assumption at a hardware, compiler, operating-system, or runtime trust boundary. Over five decades, the systems-security canon has progressed through recurring cycles of architectural ambition and physical reality: Jerome Saltzer and Michael Schroeder articulated the enduring principles of least privilege, economy of mechanism, and complete mediation in 1975; Ken Thompson shattered compiler-trust assumptions in 1984; Robert Wahbe and colleagues introduced Software-Based Fault Isolation (SFI) in 1993 to sandbox untrusted modules inside a single address space; Gerwin Klein and colleagues proved in 2009 that a production-grade microkernel (`seL4`) can be machine-checked down to C semantics; Robert Watson and colleagues proposed hardware capability pointers (`CHERI`, 2015) to enforce spatial and temporal memory safety in silicon; and Moritz Lipp and Paul Kocher's teams (`Meltdown` 2018, `Spectre` 2019) proved that speculative and out-of-order CPU optimizations can silently shatter logical OS isolation from beneath.

By December 2026—and looking directly toward the 2029–2035 careers of M.Sc. FCAD graduates—this fifty-year arc has converged on four live engineering frontiers. First, memory-safe systems languages have crossed the threshold from academic prototypes to critical production kernels: the Linux Kernel Maintainers Summit formally concluded the Linux Rust experiment in December 2025, Cloudflare's Rust-based FL2 proxy halved CPU and memory utilization over legacy Nginx/LuaJIT, and Android reduced memory-safety bugs below `20%` (including Rust baseband DNS parsing on Pixel 10). Yet the first Linux kernel Rust CVE (`CVE-2025-68260`, a concurrency race condition in `rust_binder`) proved decisively that memory safety alone never eliminates logic races, `unsafe` FFI bugs, or confused-deputy IPC defects. Second, Confidential Computing (`AMD SEV-SNP`, `Intel TDX`, and `Nvidia H200/B200/B300` GPU-CC) has moved into sovereign AI production while simultaneously confronting both inside-out guest exploits (`SGLang` RCE) and outside-in microarchitectural breaks (`Mior` `CVE-2026-0462` and `Skyfall` `CVE-2026-40671`). Third, modern toolchain and maintainer attacks exemplified by `XZ Utils` (`CVE-2024-3094`) have resurrected Ken Thompson's warning at global open-source scale. Fourth, modern top-tier curricula (such as MIT's modernized 6.5660) now integrate systems isolation directly with WebAssembly sandboxing, decentralized key management, and AI-agent capability isolation (`CaMeL`).

`CHU-6S5` serves as the intellectual engine room of the M.Sc. FCAD **Cross-Track Seminar Pool**. Under CyberHeaven University's constitutional credit model, every M.Sc. FCAD candidate selects **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, with **at least one seminar strictly outside their primary specialization Track (`A–F`)** to dismantle disciplinary silos prior to `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). Operating as an adversarial graduate reading group paired with bare-metal **Tartarus** and **Foundry** prototyping studios, `CHU-6S5` forbids passive paper summaries: every student dissects foundational and 2025–2026 frontier systems papers from first principles, translates one paper's trust boundary into a working minimal prototype, breaks unstated assumptions in peer prototypes, and bridges academic isolation theory to production Detection-as-Code operations.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6S5` (`>= 85%` of seminar scope) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (Critical Dissection of Systems-Security Literature):** Analyze seminal and frontier systems-security papers (IEEE S&P, USENIX Security, SOSP, OSDI, ASPLOS, ACM CCS) by isolating their exact Trusted Computing Base (TCB), formal and unstated threat-model assumptions, performance overheads, and failure boundaries.
2. **ILO-2 (OS, Kernel, IPC & Mobile Trust-Boundary Mastery):** Reason rigorously across concrete OS isolation primitives—Linux/POSIX syscalls, virtual memory, capabilities, namespaces, `seccomp-bpf`, eBPF, SELinux MAC policies, Android Binder IPC, and verified boot chains (Kerrisk 2010; Elenkov 2014)—diagnosing privilege-escalation and confused-deputy paths.
3. **ILO-3 (Hardware-Software Isolation & Side-Channel Co-Analysis):** Evaluate competing isolation paradigms—SFI/WebAssembly, formally verified microkernels (`seL4`), hardware capability architectures (`CHERI`/`CHERIoT`), speculative-execution mitigations (`Spectre`/`Meltdown`), Confidential Computing TEEs (`TDX`/`SEV-SNP`/GPU-CC), and passive metadata/timing side-channels (Zalewski 2005).
4. **ILO-4 (Clean-Room Paper-to-Metal Prototyping & Invariant Verification):** Translate a published isolation mechanism or systems-security design into a minimal, auditable clean-room Rust/C prototype inside Foundry/Tartarus, stating and checking its safety invariants against concurrent, FFI, and non-memory-safety faults (`CVE-2025-68260` class).
5. **ILO-5 (Operational Telemetry & Detection-as-Code Translation):** Bridge academic systems-security papers to production defense engineering by contrasting theoretical isolation claims with empirical cloud failure telemetry (Sood 2021/2023) and Deming PDCA Everything-as-Code SOC pipelines (`Detection-as-Code`, `Response-as-Code`, `SOP-as-Code` — handling parser drift, stale exclusion lists, and CISA KEV exposure).
6. **ILO-6 (Shadow Program Committee Reviewing & Responsible Disclosure):** Write authoritative, constructive top-venue Program Committee reviews evaluating novelty, soundness, and deployability, and draft EU CRA Art. 14 / Linux Foundation CVD vulnerability advisories for kernel- or runtime-boundary flaws.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-6` | Shadow PC Reviews + Discussion Leadership + `Litigate` Dossier | Cybersecurity Researcher |
| `ILO-2`, `ILO-3` | Weekly Technical Critiques + Individual Tier 0 Oral Defence | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-4` | Paper-to-Kernel Prototype (`Build`, `Prove`, `Break`) | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-5` | `Defend` Hardening + eBPF/Sigma Detection-as-Code Pipeline | Cybersecurity Implementer, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisite (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies formal invariant modeling, specification refinement, state-machine soundness, and verification methodology needed to dissect TCB boundaries and formally evaluate claims across OS kernels, compilers, and hardware isolation papers.

### Math-to-Metal & Cross-Track Links

`CHU-6S5` embodies CyberHeaven University's **Math-to-Metal Traceability** by refusing to separate abstract security models from CPU pipelines, syscalls, and operational SOC logs:

1. **Protection Models $\to$ Linux & Android Kernel Primitives (`Kerrisk 2010`; `Elenkov 2014`):** Saltzer & Schroeder's access-control matrices and capability models map directly onto Michael Kerrisk's canonical Linux security semantics—the three-table kernel file-descriptor architecture (`dup`/`fork` inheritance, Ch. 5), real/effective/saved set-UID credential traps (Ch. 9), POSIX ACLs/`chroot()` confinement limits and `*at()` directory-descriptor symlink-TOCTOU defenses (Ch. 17–18), and fine-grained Linux Capabilities decomposing monolithic `root` authority (Ch. 39)—alongside `seccomp-bpf` filters, `user_namespaces`, SELinux MAC policies, and Android Binder IPC (`CVE-2025-68260`), revealing exactly where POSIX ambient authority diverges from textbook theory.
2. **Formal Kernel Proofs $\to$ Microarchitectural Physics (`seL4` vs. `Spectre`/`Meltdown` & `Zalewski 2005`):** Comparing Klein et al.'s (2009) machine-checked C-level functional correctness of `seL4` against Lipp et al. (2018), Kocher et al. (2019), and Michal Zalewski's passive clock-skew, PRNG, and traffic side-channels (*Silence on the Wire*, 2005) demonstrates precisely why formal proofs hold *only* up to the hardware abstraction model—motivating time-protection channels, CHERI capabilities, and silicon-level auditing.
3. **Academic Isolation Papers $\to$ Production Drift & Detection-as-Code:** Pairing academic intrusion-detection and cloud-isolation papers with empirical cloud measurement (`Sood 2021/2023`) and practitioner Everything-as-Code SOC lifecycles (Deming PDCA across sensors, Sigma rules, playbooks, and SOPs; `Roddie, Deyalsingh & Katz 2023` & community SOC Detection Engineering practices) reveals why pristine lab prototypes break under real log-parser drift, stale allowlists, and unpatched CISA KEV exposure.
4. **Cross-Track Anti-Silo Bridge (`Tracks A–F`):** Track A AI-security and Track F governance students read real kernel, compiler, and silicon papers directly alongside Track C/D/E engineers, ensuring that future AI guardrails and EU CRA conformity audits reflect how operating systems and CPUs actually execute.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S5` pairs two assigned seminar papers each week (one foundational classic paired with one modern frontier study) with hands-on Tartarus/Foundry dissection studios:

| Week | Seminar Reading Pair (Classic + Frontier) | Tartarus / Foundry Dissection Studio | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Protection Foundations: Saltzer & Schroeder (1975) + CHU Cross-Track Pool Mandate & How to Read a Systems Paper Like a PC Member | Deconstruct TCB diagrams and threat-model gaps across two landmark S&P/SOSP papers; select semester prototype target | Critique 1 + Prototype Charter |
| 2 | Toolchain & Supply-Chain Trust: Ken Thompson (*Trusting Trust*, 1984) + `XZ Utils` (`CVE-2024-3094`) & SLSA v1.2 Build L3 / Source L3–L4 | Inspect compiler/linker hook surfaces and diverse double-compiling concepts inside air-gapped Foundry build containers | Critique 2 (Toolchain Trust Audit) |
| 3 | Linux Kernel & Syscall Trust Boundaries: Kerrisk (*The Linux Programming Interface*, 2010) + Linux `io_uring`/eBPF/Namespace Attack Surfaces | Trace Linux capability inheritance, `seccomp-bpf` TOCTOU hazards, and LSM hooks on a synthetic Tartarus kernel VM | Studio Checkpoint 1 (Syscall Audit) |
| 4 | Mobile OS Isolation & Capability IPC: Elenkov (*Android Security Internals*, 2014) + Android Verified Boot, SELinux MAC & Rust Adoption | Dissect Binder IPC reference-counting, TrustZone KeyStore boundaries, and Android's `<20%` memory-safety transition | Critique 3 (Mobile Trust Boundaries) |
| 5 | Software Fault Isolation & Modern Runtimes: Wahbe et al. (SFI, SOSP 1993) + WebAssembly (`wasmtime`) & MicroVM (`Firecracker`) Sandboxing | Benchmark sandbox boundary-crossing latency vs. isolation strength across `seccomp`, Wasm SFI, and microVM wrappers in Foundry | Studio Checkpoint 2 (Sandbox Benchmark) |
| 6 | Formally Verified Microkernels: Klein et al. (`seL4`, SOSP 2009) + Unverified Hardware/DMA & Information-Flow Channel Assumptions | Audit the exact boundary between `seL4`'s machine-checked C proof and unmodeled assembly, boot, and microarchitectural layers | Critique 4 (Proof-Boundary Audit) |
| 7 | Memory Safety & Beyond: Linux Kernel Rust Graduation (Dec 2025), Cloudflare FL2/Pingora & `CVE-2025-68260` (Rust Binder Race Condition) | Construct a synthetic Rust/C FFI boundary prototype in Foundry demonstrating safe ownership vs. logical concurrency/TOCTOU invariants | Prototype Milestone 1 (`Build` Core) |
| 8 | Hardware Capability Architectures: Watson et al. (`CHERI`, IEEE S&P 2015) + `CHERIoT` Rust Compartmentalization (`≈3%` silicon-area overhead per the CHERIoT project) | Model spatial/temporal pointer provenance bounds and analyze how CHERI compartments contain legacy C library faults | Shadow PC Review 1 (Hardware Isolation) |
| 9 | Microarchitectural Isolation Collapse: Lipp et al. (`Meltdown`, USENIX 2018) & Kocher et al. (`Spectre`, IEEE S&P 2019) | Analyze KPTI, retpoline, and speculation-barrier overheads on synthetic Tartarus workloads; trace transient covert-channel models | Critique 5 (Transient Execution Audit) |
| 10 | Passive Side-Channels & Covert Metadata: Zalewski (*Silence on the Wire*, 2005) + Modern Network, Clock-Skew & PRNG Leakage | Instrument a synthetic Tartarus service to measure passive TCP/clock-skew/timing metadata leaks without sending active probes | Studio Checkpoint 3 (Passive Leak Audit) |
| 11 | Confidential Computing & GPU Enclaves: `AMD SEV-SNP`, `Intel TDX`, `Nvidia H200/B200` GPU-CC + Inside-Out (`SGLang`) vs. Outside-In (`Mior`/`Skyfall`) | Verify remote-attestation quote chains in Foundry and map exact trust-boundary failures on both sides of a Confidential VM | Shadow PC Review 2 (TEE Systems) |
| 12 | Empirical Cloud Control Planes & Agentic Isolation: Sood (*Empirical Cloud Security*, 2021/2023) + `CaMeL` (`Debenedetti et al. 2025`) | Compare multi-tenant cloud IAM isolation failures with capability-based LLM agent sandboxing; freeze clean-room prototype (`Prove`) | Prototype Freeze (`Build` + `Prove`) |
| 13 | **Signature Lab Break Phase:** Adversarial Assumption-Breaking — Race Conditions, Confused Deputies, Side-Channels & Sandbox Bypasses | Attack a peer team's clean-room paper prototype inside air-gapped Tartarus by violating an unstated assumption in the original paper | Adversarial Assumption-Break Report |
| 14 | **Signature Lab Defend Phase:** TCB Minimization, SLSA v1.2 Hardening & Detection-as-Code Translation (`PDCA` + Sigma/eBPF + `SOP-as-Code`) | Patch broken prototype invariants; ship eBPF/Sigma Detection-as-Code rules, paired `SOP-as-Code` runbook & SLSA v1.2 Build L3 / Source L4 release | Hardened Prototype & DaC Bundle |
| 15 | **Signature Lab Litigate Phase:** Shadow Program Committee Meeting & Statutory Vulnerability Disclosure (`EU CRA Art. 14` & `LF CVD`) | Convene a full S&P/USENIX-style Shadow PC decision meeting; draft a CRA Art. 14 / LF CVD advisory for a synthetic kernel-boundary flaw | **Shadow PC & CVD/CRA Dossier** |
| 16 | Systems Frontier Synthesis & Mock Individual Oral Defences: 2031 Trust-Boundary Forecast & Live Prototype Perturbation | Debate open 2031 systems research questions across Tracks A–F; complete timed Tier 0 chalkboard/code practice vivas | Final Systems Synthesis + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = individual 30-minute Tier 0 Oral Defence interrogating paper critiques, prototype invariants, and assumption breaks.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6S5` is **The Trust-Boundary Dissection & Paper-to-Kernel Prototype Crucible**, conducted across HeavenForge's air-gapped **Tartarus** bare-metal range and **Foundry** reproducible-build environment.

### Build

Each student (or cross-track pair) selects one foundational or 2025–2026 systems-security paper from the seminar syllabus and constructs a clean-room, minimal **Trust-Boundary Prototype** (`<= 1,500` LOC of auditable Rust `no_std`/userspace or C17 + eBPF/seccomp) inside Foundry and Tartarus:

1. **Clean-Room Isolation Mechanism:** Implement the core enforcement boundary described in the paper—for example, a capability-scoped `seccomp-bpf` + Landlock sandbox broker, a Rust/C FFI parser isolation wrapper with explicit `unsafe` boundary contracts, a minimal remote-attestation quote verifier for a synthetic TDX/SEV-SNP enclave profile, or a Wasm/SFI module policy gate.
2. **Explicit TCB & Assumption Manifest:** Document every component inside the Trusted Computing Base, every assumed hardware/OS invariant (e.g., atomic lock ordering, non-speculative memory visibility, immutable syscall arguments), and every out-of-scope attacker capability in a machine-readable threat-model spec.
3. **Observability & Telemetry Hooks:** Emit structured eBPF/audit telemetry records from the prototype boundary so operational SOC detection logic can observe policy denials, anomalous IPC transitions, and invariant violations in real time.

### Prove

Before opening the prototype to peer attacks, teams submit formal and property-based checks (building directly on `CHU-502`) proving their prototype enforces its stated boundary under its declared assumptions:

1. **State-Machine & Access-Control Invariants:** Express the prototype's permission transitions as a finite state machine (or Verus/Kani/property-test specification) and prove non-escalation: no unprivileged subject can acquire a capability or write to a protected address range outside authorized transitions.
2. **Concurrency & FFI Memory Hygiene:** Run deterministic concurrency stress harnesses (`loom` / ThreadSanitizer / Miri) over any multi-threaded IPC or `unsafe` FFI glue to verify freedom from data races, use-after-free, and lock-ordering deadlocks (directly contrasting against `CVE-2025-68260`-class bugs).
3. **Minimal-TCB & Build Verification:** Audit dependency closures inside Foundry to confirm zero unpinned crates or hidden dynamic library loads, documenting exact syscall counts and runtime latency overhead.

### Break

In Week 13, teams exchange prototypes inside air-gapped **Tartarus** VMs and act as rigorous systems-security reviewers tasked with breaking the *unstated* assumptions behind the paper and its prototype:

1. **TOCTOU & Concurrency-Boundary Break:** Target user-space pointer re-reads across `seccomp-notify` / FFI boundaries or multi-threaded reference-counting races (modeling the conceptual root cause of `CVE-2025-68260`) to bypass a check that held strictly under single-threaded proofs.
2. **Confused-Deputy & Ambient-Authority Escape:** Abuse inherited file descriptors, environment variables, shared `/proc` mounts, or Binder-style IPC proxies (Kerrisk 2010; Elenkov 2014) to perform an authorized-looking operation on behalf of an untrusted caller.
3. **Passive Side-Channel & Metadata Leakage (`Zalewski 2005`):** Measure execution timing, cache/page-fault latency, or packet/clock-skew metadata across the isolation boundary to extract a synthetic canary bit without violating logical memory protection.
4. **Operational Drift & Telemetry Blind-Spot Break:** Demonstrate how a realistic operational failure—such as an unnormalized log field, dropped audit event under load, or stale exclusion rule—renders the prototype's breach invisible to naive detection logic.

### Defend

Teams patch every broken assumption in Tartarus/Foundry and translate their systems defense into an operational **Everything-as-Code** release:

- **Architectural TCB Hardening:** Eliminate TOCTOU via kernel-copied immutable arguments, close ambient descriptor leaks (`O_CLOEXEC`, `close_range`), enforce strict Rust ownership across concurrency boundaries, and add constant-time or rate-bounded mitigation against measured metadata leaks.
- **Detection-as-Code & PDCA Operations:** Build a Git-versioned defense package following the **Everything-as-Code** SOC triad (`Detection-as-Code` Sigma/eBPF rules, `Response-as-Code` containment hooks, and paired `SOP-as-Code` analyst handling runbooks) governed by a Deming PDCA check loop that verifies schema compliance, exclusion-list freshness, and CISA KEV + confirmed-exposure prioritization—ensuring academic systems defenses survive real-world SOC operational drift.
- **SLSA v1.2 Build L3 & Source L4 Sealing:** Compile and sign the hardened prototype and DaC bundle inside Foundry ephemeral runners with **SLSA v1.2 Build L3** unforgeable provenance, **Source L3** continuous branch controls, and **Source L4** mandatory two-party code review.

### Litigate

In Week 15, students convene a formal **Shadow Program Committee & Statutory Disclosure Hearing**:

- **Shadow PC Peer Review (`IEEE S&P` / `SOSP` Format):** Deliver two comprehensive, constructive Program Committee reviews of peer prototypes and recent 2025–2026 frontier papers—explicitly separating valid research contributions from overstated TCB claims or unverified deployability assumptions.
- **EU CRA Art. 14 & Linux Foundation CVD Dossier:** Treating a discovered synthetic kernel/sandbox assumption break as a live flaw in a shipped European digital product, author a 24-hour early warning and 72-hour technical notification aligned with **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Art. 14** (active September 11, 2026; full CE conformity December 11, 2027) paired with a **Linux Foundation CVD** coordinated upstream patch memo.

---

## Assessment & Rubric

`CHU-6S5` balances critical research scholarship with hands-on bare-metal systems verification. Consistent with CHU's institutional oral-assessment capacity model (`62.7 examiner-hours/year` across `67` examiners at steady state for `800` students), every candidate undergoes an individual 30-minute Tier 0 viva. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Paper-to-Kernel Clean-Room Prototype & Assumption Break** | `40%` | Auditable Rust/C prototype (`Build`, `Prove`, `Break`, `Defend`), Tartarus break dossier, DaC/SOP bundle & SLSA v1.2 Build L3 / Source L4 release | `>= 70%` |
| **Shadow Program Committee Reviews & Discussion Leadership** | `25%` | Two full top-venue PC reviews, one led seminar session & `Litigate` CRA/CVD disclosure brief | `>= 65%` |
| **Individual Tier 0 Oral Defence** | `20%` | 30-minute air-gapped viva interrogating canonical papers, TCB assumptions, prototype code & live boundary perturbation | `>= 70%` |
| **Weekly Technical Paper Critiques & Telemetry Lab Checks** | `15%` | Pre-seminar 1-page analytical critiques (strictly pre-class submission) + Tartarus/Foundry weekly checkpoints | Formative + `15%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; satisfies Cross-Track Seminar Pool credit | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Critical Systems Paper Dissection** | Pinpoints exact TCB boundaries, subtle unstated assumptions, historical lineage (`1975 -> 2026`) & concrete counterexamples across hardware and OS layers | Accurate threat-model and overhead critique with constructive PC-grade evaluation | Summarizes paper abstracts without interrogating assumptions or comparing competing paradigms | Superficial or AI-paraphrased summary missing core technical mechanism |
| **Prototype Engineering & Formal Checks** | Clean minimal-TCB Rust/C prototype with verified state-machine/concurrency invariants, zero memory-safety defects & SLSA v1.2 Build L3 / Source L4 provenance | Compiles cleanly and enforces core isolation boundary with solid tests; minor TCB bloat or incomplete concurrency coverage | Functional toy demo lacking formal invariant checks or omitting explicit TCB accounting | Fails to compile in Foundry, violates isolation trivially, or omits safety checks |
| **Assumption Breaking & DaC Defense** | Demonstrates concrete TOCTOU/confused-deputy/side-channel assumption break in Tartarus and delivers hardened patch + PDCA `DaC`/`SOP-as-Code` package | Executes credible peer break and remediates root cause with basic eBPF/Sigma telemetry | Identifies theoretical flaw without reproducible Tartarus demonstration or operational detection hooks | Fails to test peer assumptions or leaves telemetry blind spots unresolved |
| **Tier 0 Oral Defence & Authorship** | Contrasts `seL4`, `CHERI`, `Spectre`, `Rust`, and `TDX`/`GPU-CC` fluently on the board and debugs live perturbations in own prototype without notes | Solid technical explanations of assigned papers and own prototype with occasional prompting | Confuses memory safety with logic/concurrency safety or conflates TEE attestation with bug-free guest code | Cannot explain own submitted prototype code or paper critiques |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Individual Oral Defence**, examiners draw from and perturb the following 10 questions:

1. **Saltzer & Schroeder (1975) Under Modern Cloud & Kernel Complexity:** *Select two of Saltzer and Schroeder's design principles (e.g., Economy of Mechanism and Complete Mediation) and explain concretely how Linux `seccomp-bpf` or modern cloud IAM architectures violate them in practice.*
   - *Expected Mastery:* Demonstrates why complex multi-layer syscall filtering or nested cloud-policy inheritance inflates TCB complexity (breaking Economy of Mechanism) and how TOCTOU argument dereferencing or cached authorization tokens break Complete Mediation.
2. **Ken Thompson (1984) $\to$ `XZ Utils` (`CVE-2024-3094`) $\to$ SLSA v1.2:** *Compare Ken Thompson's self-reproducing compiler backdoor with the 2024 `XZ Utils` release-tarball backdoor. Explain precisely which layer of SLSA v1.2 (Build L3, Source L3, or Source L4) would have disrupted each stage of `XZ Utils`—and what remains unmitigated.*
   - *Expected Mastery:* Distinguishes invisible compiler binary persistence from source-vs-tarball divergence and social-engineering maintainer takeover; maps Build L3 (hardened builds whose provenance binds artifacts to a specific Git commit, so tarball-only m4 scripts surface as unprovenanced inputs when consumers build from provenance-verified source), Source L3 (continuous technical controls), and Source L4 (two-party review: changes in protected branches agreed by two trusted persons, disrupting unilateral maintainer injection)—while acknowledging that none of these alone detects a long-con maintainer who is a trusted reviewer.
3. **`seL4` Verification Boundary vs. `Meltdown`/`Spectre`:** *Klein et al. (SOSP 2009) formally proved `seL4`'s C implementation functionally correct, yet transient-execution attacks (`Spectre`, `Meltdown`) later broke hardware isolation globally. Did `Spectre` invalidate `seL4`'s mathematical proof? Explain precisely.*
   - *Expected Mastery:* Clarifies that a formal proof is strictly conditional on its hardware semantic model; `seL4`'s ISA abstraction did not model out-of-order speculative cache side-effects—illustrating why time-protection channels and microarchitectural contracts must be co-verified with software.
4. **Why Rust Memory Safety Did Not Prevent `CVE-2025-68260`:** *Linux formally concluded its Rust experiment in December 2025, yet `CVE-2025-68260` emerged as the first Linux kernel Rust CVE (a race condition in `rust_binder`). Explain the exact boundary of Rust's borrow checker vs. logical/concurrency vulnerabilities across `unsafe` kernel interfaces.*
   - *Expected Mastery:* Explains that safe Rust prevents data races and spatial/temporal memory corruption in pure safe code, but `unsafe` linked-list/FFI invariants, cross-thread state-machine logic flaws, and confused-deputy authorization bugs remain fully possible unless formally specified and audited.
5. **SFI (`Wahbe 1993`) vs. WebAssembly vs. `CHERI` (`Watson 2015`):** *Compare Software Fault Isolation (SFI), WebAssembly sandboxing, and hardware capability architectures (`CHERI`/`CHERIoT`) across TCB size, spatial/temporal safety guarantees, compiler trust, and speculative-execution resilience.*
   - *Expected Mastery:* Contrasts software instruction instrumentation (dependent on compiler/verifier soundness and vulnerable to speculative bounds bypasses without masking) against hardware-tagged unforgeable capability pointers enforcing bounds at every load/store instruction with low overhead.
6. **Android Binder IPC & SELinux MAC (`Elenkov 2014`):** *Explain how Android combines Linux UID-per-app sandboxing, SELinux Mandatory Access Control, Verified Boot, and Binder kernel IPC. Why does Binder become a prime confused-deputy and privilege-escalation surface despite strong process isolation?*
   - *Expected Mastery:* Traces privileged system services accepting untrusted parcel inputs over Binder; explains how missing caller-identity checks, reference-count races, or overly permissive SELinux domain transitions defeat process-level UID isolation.
7. **Passive Side-Channels Beyond Active Exploitation (`Zalewski 2005`):** *Drawing on Michal Zalewski's* Silence on the Wire *(2005), explain how a purely passive observer can infer internal OS state, physical hardware identity, or PRNG structure without injecting a single malformed packet—and name two architectural countermeasures.*
   - *Expected Mastery:* Cites TCP timestamp/clock-skew fingerprinting, IP-ID/ephemeral-port PRNG predictability, and packet-size/timing covert channels; prescribes randomized/per-connection offsets (RFC 6528 [incorporated into RFC 9293] / RFC 7323 hygiene), cryptographic CSPRNGs, and constant-rate traffic padding where anonymity matters.
8. **Confidential GPU Trust Boundaries (Inside-Out vs. Outside-In):** *Compare an outside-in Confidential VM break (`Mior` `CVE-2026-0462` / `Skyfall` `CVE-2026-40671` on SEV-SNP) against an inside-out guest compromise (`SGLang` RCE inside a confidential GPU VM). What does remote attestation prove and fail to prove in each case?*
   - *Expected Mastery:* Proves remote attestation certifies initial measured boot/firmware state on genuine hardware, NOT bug-free guest inference code (inside-out) and NOT immunity against unpatched silicon/microarchitectural host attacks (outside-in).
9. **Academic Systems Defenses vs. SOC Operational Drift:** *Why do academic intrusion-detection systems frequently degrade within months of enterprise deployment? Apply the Deming PDCA Everything-as-Code model (`Detection-as-Code`, `Response-as-Code`, `SOP-as-Code`) to prevent alert decay and stale exclusion lists.*
   - *Expected Mastery:* Cites schema changes, broken log parsers, unreviewed exclusion lists, and analyst SOP drift; explains Git-versioned automated replay CI, synchronized `SOP-as-Code`, and CISA KEV + confirmed internal exposure prioritization.
10. **Live Prototype Perturbation:** *Examiner opens the student's clean-room prototype and comments out one lock, capability check, or `O_CLOEXEC` flag: "Describe the exact exploit primitive or invariant violation this single-line removal introduces inside Tartarus, and write the corresponding eBPF/Sigma detection signature."*
    - *Expected Mastery:* Traces exact kernel/runtime state transition and constructs a high-signal detection rule catching the anomaly, verifying full personal mastery of the submitted artifact.

---

## AI Policy

`CHU-6S5` enforces a **Tier 0/1 Hybrid Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly required for all **weekly paper critiques** (students MUST read primary papers personally without LLM summarization, preventing comprehension erosion), Shadow Program Committee decision deliberations, and the **Individual Oral Defence** inside RF-shielded Tier 0 rooms.
- **Tier 1 (Force-Multiplier Orchestration with Audit Log):** Permitted during clean-room prototype scaffolding (`Build`), property-test harness generation (`Prove`), and Sigma/eBPF boilerplate authoring (`Defend`). All Tier 1 contributions require a signed Git history, immutable prompt/agent audit log, and explicit human verification of every `unsafe` block, syscall filter, and concurrency invariant (aligned with ISC2 2026 accountability and VeriContest May 2026 proof-verification limits).
- **EU AI Act Safeguards:** Zero automated emotion-recognition monitoring is permitted (**EU AI Act Art. 5**). Any formative pre-viva practice tool adheres strictly to **EU AI Act (Reg. (EU) 2024/1689)** as amended by the **Digital Omnibus on AI (Reg. (EU) 2026/1744)**: **Art. 50** upfront disclosure (active August 2, 2026), **Art. 50(2)** provenance marking (active December 2, 2026), human-only summative grading, and **Annex III** conformity prior to **December 2, 2027** (with **Annex I** product-embedded conformity due **August 2, 2028**).

---

## Safety & Dual-Use Scope

Studying kernel isolation, transient execution, and firmware/OS boundaries carries real dual-use responsibility. `CHU-6S5` strictly maintains defensive and scientific boundaries:

- **Air-Gapped Tartarus & Foundry Scope Only:** Every prototype build, assumption-breaking test, and passive side-channel measurement executes solely inside isolated, hardware-kill-switched **Tartarus** VMs and offline **Foundry** nodes against intentionally scoped synthetic prototypes—NEVER against production campus networks, cloud providers, or live third-party software.
- **Conceptual & Defender-Framed Systems Analysis:** Transient-execution (`Spectre`/`Meltdown`), kernel-race (`CVE-2025-68260`), and TEE vulnerability discussions analyze architectural root causes, hardware/software invariants, formal verification boundaries, and mitigations—NEVER weaponized zero-day exploit chains, rootkit implants, or covert evasion loaders.
- **Export Control & Coordinated Disclosure:** All seminar projects comply with the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026; strict compliance with public-domain and fundamental scientific research boundaries), and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** protocols.

---

## Readings & Resources

### Canonical & Frontier Systems-Security Papers
1. **Jerome H. Saltzer and Michael D. Schroeder**, *The Protection of Information in Computer Systems*, Proceedings of the IEEE, Vol. 63, No. 9 (September 1975), pp. 1278–1308.
2. **Ken Thompson**, *Reflections on Trusting Trust*, Communications of the ACM, Vol. 27, No. 8 (August 1984), pp. 761–763 (Turing Award Lecture; reprinted in *ACM Turing Award Lectures*, 2007, DOI: `10.1145/1283920.1283940`).
3. **Robert Wahbe, Steven Lucco, Thomas E. Anderson, and Susan L. Graham**, *Efficient Software-Based Fault Isolation*, Proceedings of the 14th ACM Symposium on Operating Systems Principles (SOSP 1993), pp. 203–216.
4. **Gerwin Klein, Kevin Elphinstone, Gernot Heiser, June Andronick, David Cock, Philip Derrin, Dhammika Elkaduwe, Kai Engelhardt, Rafal Kolanski, Michael Norrish, Thomas Sewell, Harvey Tuch, and Simon Winwood**, *seL4: Formal Verification of an OS Kernel*, Proceedings of the 22nd ACM Symposium on Operating Systems Principles (SOSP 2009), pp. 207–220.
5. **Robert N. M. Watson, Jonathan Woodruff, Peter G. Neumann, Simon W. Moore, Jonathan Anderson, David Chisnall, Nirav Dave, Brooks Davis, Khilan Gudka, Ben Laurie, Steven J. Murdoch, Robert Norton, Michael Roe, Stacey Son, and Munraj Vadera**, *CHERI: A Hybrid Capability-System Architecture for Scalable Software Compartmentalization*, Proceedings of the 36th IEEE Symposium on Security and Privacy (IEEE S&P 2015), pp. 20–37.
6. **Moritz Lipp, Michael Schwarz, Daniel Gruss, Thomas Prescher, Werner Haas, Anders Fogh, Jann Horn, Stefan Mangard, Paul Kocher, Daniel Genkin, Yuval Yarom, and Mike Hamburg**, *Meltdown: Reading Kernel Memory from User Space*, Proceedings of the 27th USENIX Security Symposium (2018), pp. 973–990.
7. **Paul Kocher, Jann Horn, Anders Fogh, Daniel Genkin, Daniel Gruss, Werner Haas, Mike Hamburg, Moritz Lipp, Stefan Mangard, Thomas Prescher, Michael Schwarz, and Yuval Yarom**, *Spectre Attacks: Exploiting Speculative Execution*, Proceedings of the 40th IEEE Symposium on Security and Privacy (IEEE S&P 2019), pp. 1–19.
8. **Edoardo Debenedetti et al.**, *Defeating Prompt Injections by Design (CaMeL)*, arXiv:2503.18813 (2025) / IEEE SaTML 2026 — Capability-based control/data separation for AI-agent runtimes.

### Systems Internals, Side-Channels, Cloud & Detection Engineering
9. **Michael Kerrisk**, *The Linux Programming Interface: A Linux and UNIX System Programming Handbook*, No Starch Press (2010) — Definitive reference on Linux/POSIX syscalls, virtual memory, capabilities, namespaces, signals, and IPC trust boundaries.
10. **Michal Zalewski**, *Silence on the Wire: A Field Guide to Passive Reconnaissance and Indirect Attacks*, No Starch Press (2005) — Foundational analysis of passive network fingerprinting, clock-skew/PRNG leakage, and subtle systems side-channels.
11. **Nikolay Elenkov**, *Android Security Internals: An In-Depth Guide to Android's Security Architecture*, No Starch Press (2014) — Deep architectural reference on verified boot, TrustZone/KeyStore, SELinux MAC, Binder IPC, and mobile app sandboxing.
12. **Aditya K. Sood**, *Empirical Cloud Security: Practical Intelligence to Evaluate Risks and Attacks* (1st ed. 2021; 2nd ed. 2023), Mercury Learning and Information — Empirical multi-tenant cloud isolation and misconfiguration measurement framework.
13. **Cyb3rxp / Open Security Operations Community**, *SOC Detection Engineering and Management* (community practitioner handbook, undated) paired with **Megan Roddie, Jason Deyalsingh, and Gary J. Katz**, *Practical Threat Detection Engineering*, Packt Publishing (2023) — Deming PDCA SOC management loops, CISA KEV + exposure prioritization, and Everything-as-Code (`Detection-as-Code`, `Response-as-Code`, `SOP-as-Code`).

### Supply-Chain & Disclosure Standards
14. **OpenSSF / SLSA Specification**, *SLSA v1.2 Build Track (`L0–L3`) and Source Track (`L1–L4`: Source L3 Continuous Technical Controls & Source L4 Two-Party Review)* (Approved November 2025) — [https://slsa.dev/spec/v1.2/source-requirements](https://slsa.dev/spec/v1.2/source-requirements).
15. **European Parliament and Council**, *Regulation (EU) 2024/2847 (Cyber Resilience Act — CRA)* (Art. 14 active September 11, 2026; CE conformity December 11, 2027) and **Linux Foundation**, *Coordinated Vulnerability Disclosure (CVD) Guide*.

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6S5` (`volatile_pct: 15`, strictly `<= 18%`) refreshes the contemporary half of each weekly classic-plus-frontier reading pair as of **`2026-12-29`**:

- **2025–2026 Production Systems Milestones (`2026-12-29`):** Tracks the formal graduation of Linux kernel Rust from experimental status (December 2025), lessons from the first Linux Rust kernel CVE (`CVE-2025-68260`, `rust_binder` concurrency race), Cloudflare FL2/Pingora memory-safe networking, Android's `<20%` memory-safety bug rate and Pixel 10 Rust baseband DNS parser, and `CHERIoT` Rust preview compartments (`≈3%` silicon-area overhead per CHERIoT project figures; verify any runtime-overhead claim per workload).
- **Confidential Computing & Supply-Chain Frontier:** Tracks commercial **AMD SEV-SNP**, **Intel TDX**, and **Nvidia H200/B200/B300** GPU Confidential Computing & Confidential Bare Metal (beta announced October 21, 2026), explicitly examining inside-out guest exploits (`SGLang` RCE), outside-in SEV-SNP attacks (`Mior` `CVE-2026-0462`, `Skyfall` `CVE-2026-40671`), and documented CC-VM constraints (no MIG/MPS/GPUDirect RDMA), alongside **SLSA v1.2** (`Build L0–L3`, `Source L1–L4` retaining `Source L4 = Two-party review`).
- **Regulatory Disclosure Anchor:** Links kernel- and runtime-boundary prototype flaws to live **EU CRA Art. 14** notifications (active September 11, 2026; full CE conformity December 11, 2027) and **EU Dual-Use Reg. (EU) 2021/821** (Annex I replaced November 20, 2026).

---

## Diagrams

### Five-Decade Trust-Boundary Evolution Stack

```mermaid
flowchart TB
    L1["1975–1984: Logical & Toolchain Foundations<br/>Saltzer & Schroeder Principles · Thompson Trusting Trust"] --> L2["1993–2009: Software & Formal Kernel Isolation<br/>Wahbe SFI / Wasm · Kerrisk Linux / Elenkov Android · seL4 Proof"]
    L2 --> L3["2015–2019: Hardware Capabilities vs. Silicon Physics<br/>CHERI Pointers vs. Meltdown & Spectre Transient Leaks"]
    L3 --> L4["2025–2026: Sovereign Frontier Systems<br/>Linux Rust (CVE-2025-68260) · TDX / SEV-SNP / GPU-CC<br/>CaMeL Agent Isolation · SLSA v1.2 Build L3 & Source L4"]
    L4 --> L5["Operational Reality (CHU-6S5)<br/>Deming PDCA Detection-as-Code + SOP-as-Code<br/>+ EU CRA Art. 14 & LF CVD Accountability"]
```

### Seminar Paper Critique, Clean-Room Prototype & Tartarus Assumption-Breaking Loop

```mermaid
flowchart LR
    READ["Classic + Frontier Paper Pair<br/>(Tier 0 Human Critique)"] --> PROTO["Foundry Clean-Room Prototype<br/>(<=1,500 LOC Rust/C + TCB Spec)"]
    PROTO --> PROVE["Formal & Property Checks<br/>(State Machine, Concurrency, Miri)"]
    PROVE --> BREAK["Air-Gapped Tartarus Break<br/>TOCTOU · Confused Deputy<br/>Passive Side-Channel · Drift"]
    BREAK --> DEF["Hardened Minimal-TCB Patch<br/>+ eBPF/Sigma DaC + SOP-as-Code<br/>+ SLSA v1.2 Build L3 / Source L4"]
    DEF --> PC["Shadow PC Consensus Review<br/>+ EU CRA Art. 14 / LF CVD Brief"]
```
