---
code: "GATE-I"
title: "Qualifying Gate I: Bare-Metal, Algorithms & Proof Crucible"
program: "gate"
semester: 2
discipline: "GATE"
ects: 0
us_ch: 0.0
contact: "0-0-0"
ai_tier: "Tier 0"
labs:
  - "Foundry"
  - "Tartarus"
prerequisites:
  - "MTH-111"
  - "MTH-112"
  - "PRG-111"
  - "SYS-111"
  - "SEC-111"
  - "GLP-111"
corequisites:
  - "MTH-121"
  - "STA-121"
  - "PRG-121"
  - "PRG-122"
  - "NET-121"
  - "GLP-122"
ecsf_profiles:
  - "Cybersecurity Implementer"
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
assessment:
  "Part 1: 4-Hour Air-Gapped Bare-Metal & Network Practical": 45
  "Part 2: Mathematical & Statistical Chalkboard Proof Exam": 30
  "Part 3: 20-Minute PRG-122 Rust & Threat-Model Panel Viva": 25
volatile_pct: 10
image: "../../assets/images/institution/gate-1.webp"
last_verified: "2026-12-29"
---

# `GATE-I`: Qualifying Gate I — Bare-Metal, Algorithms & Proof Crucible

![GATE-I Monumental Air-Gapped Examination Hall with Faraday Copper Acoustic Ribs and Bare-Metal Desks](../../assets/images/institution/gate-1.webp)

| Program | Timing | Credits (`ECTS` / `US CH`) | AI Tier | Examination Venues | Passing Standard | Retake Window |
| :--- | :---: | :---: | :---: | :--- | :---: | :---: |
| B.Sc. ASCE | End of Year 1 (Semester 2) | `0` (`0.0` — Progression Gate) | **Tier 0** (Air-Gapped, RF-Shielded) | Foundry, Tartarus | **`>= 70%` on EACH of 3 parts** | 1 Retake within 6 Weeks |

---

## Overview & Progression Mandate

Qualifying Gate I (`GATE-I`) is the mandatory end-of-Year-1 progression barrier of CyberHeaven University's B.Sc. in Adversarial Systems & Cybersecurity Engineering (ASCE). Under CyberHeaven University's **Spiral Mastery** doctrine, passing twelve individual Year 1 courses (`60 ECTS`) is necessary but *not* sufficient to enter Year 2 (`Semester 3`: OS kernels, offensive/defensive binary auditing, formal verification, and applied cryptography). Before a student is permitted to handle live kernel isolation (`SYS-211`), binary and protocol security auditing (`SEC-211`), post-quantum lattice cryptography (`MTH-221`, `SEC-221`), or `Tier 1` AI orchestration pipelines (`PRG-211`, `SYS-221`, `AIS-221`), the student must prove—**unassisted, air-gapped, and under time pressure**—that foundational Year 1 competencies have fused into integrated, durable personal engineering mastery.

`GATE-I` directly resolves Structural Failure #7 of contemporary cybersecurity education identified in Founding Charter Edition v1.1: the collapse of credential credibility when conventional take-home exams and coursework grades can be silently outsourced to generative AI. Every component of `GATE-I` operates strictly at **Tier 0 (Zero AI Assistance)** inside physically controlled, RF-shielded examination rooms and chalkboard viva panels. Although `GATE-I` carries `0 ECTS` (its academic workload is embedded within the 18–20 week Semester 2 examination and defense window), passing `GATE-I` is an absolute prerequisite for enrolling in Year 2 core engineering courses and triggers issuance of CyberHeaven University's first verifiable **Year 1 Bare-Metal & Proof Milestone Credential** on the Dual Shadow Transcript.

---

## Assessed Competencies & Cumulative Scope

`GATE-I` is strictly cumulative across all **12 Year 1 modules (`60 ECTS`)**—requiring complete passing standing in Semester 1 prerequisites (`MTH-111`, `MTH-112`, `PRG-111`, `SYS-111`, `SEC-111`, `GLP-111`) and concurrent completion of Semester 2 corequisites (`MTH-121`, `STA-121`, `PRG-121`, `PRG-122`, `NET-121`, `GLP-122`). Rather than testing isolated chapter trivia, `GATE-I` assesses five cross-cutting Year 1 synthesis pillars:

1. **Bare-Metal Execution, Memory & Systems Synthesis (`PRG-111`, `SYS-111`, `PRG-121`):** Tracing x86-64 and RISC-V RV64I machine instructions, System V ABI stack frames, virtual-memory page permissions (`W^X`), Kerrisk's three-layer Linux open-file and process/syscall boundary model (`O_CLOEXEC`, `seccomp-bpf`), C23 Undefined Behavior hazards, ELF64 relocations (`PIE`, `Full RELRO`), and manual allocator invariants—including diagnosing and patching synthetic memory-corruption root causes on bare-metal/QEMU targets without external frameworks.
2. **Packet-Level Networking & Adversarial Boundary Reasoning (`NET-121`, `SEC-111`):** Parsing raw binary wire protocols safely, debugging TCP/IP (Fall & Stevens wire state machines), TLS 1.3, QUIC, BGP/RPKI, and DNSSEC state failures directly from live packet captures, executing Shostack's Four-Question DFD/STRIDE and LINDDUN trust-boundary decomposition, and enforcing fail-closed defaults on networked services.
3. **Mathematical Proof, Crypto Algebra & Probabilistic Rigor (`MTH-111`, `MTH-112`, `MTH-121`, `STA-121`):** Constructing live, unassisted chalkboard proofs spanning natural deduction, structural induction, Boolean/cryptographic discrete structures (Kheyfits foundations), finite-field linear algebra ($\mathbb{F}_2$/$\mathbb{F}_q$), modular arithmetic / Montgomery reduction / CRT fault algebra / curve subgroup hygiene, Bayesian base-rate triage, and Shannon vs. cryptographic min-entropy ($H_\infty$, NIST SP 800-90B).
4. **Memory-Safe Rust Engineering & `unsafe` Soundness (`PRG-122`):** Personally defending every architectural decision, ownership lifetime, checked-arithmetic bound, `// SAFETY:` proof, Miri Tree Borrows check, and C FFI boundary inside the student's own archived `PRG-122` codebase—explicitly demonstrating awareness of concurrency and `unsafe` race defects exemplified by Linux kernel Rust `CVE-2025-68260`.
5. **Epistemic, Legal & Economic Accountability (`GLP-111`, `GLP-122`):** Justifying defensive prioritization using non-ordinal quantitative logic (FAIR / Gordon-Loeb intuition), stating proof and threat-model assumptions honestly without hype, and honoring statutory authorization boundaries (Dutch Art. 138ab Sr, CVD proportionality, EU CRA).

| Year 1 Course Cluster | Core Competencies Tested at `GATE-I` | Primary Gate Component |
| :--- | :--- | :--- |
| `PRG-111`, `SYS-111`, `PRG-121`, `NET-121` | Bare-metal x86-64/RV64 build, C/ELF/memory bug diagnosis, socket/wire parsing & hardening | **Part 1 (4-Hour Practical)** |
| `MTH-111`, `MTH-112`, `MTH-121`, `STA-121` | Live symbolic logic, induction, modular/CRT/curve algebra, finite-field linear algebra, Bayes & min-entropy proofs | **Part 2 (Math/Stats Board)** |
| `PRG-122`, `SEC-111`, `GLP-111`, `GLP-122` | Live interrogation of own Rust codebase, `unsafe`/FFI bounds, threat model, legal/CVD scope & risk logic | **Part 3 (20-Min Panel Viva)** |

---

## Examination Architecture & Timing

`GATE-I` is administered across two consecutive examination days during Weeks 19–20 of Semester 2 (May–June primary sitting; September retake sitting), ensuring cognitive fairness and sustainable faculty panel capacity across CyberHeaven University's steady-state **`62.7 examiner-hours/year`** oral-assessment load (`4,200 examiner-hours / 67 examiners`, combining `2,400 h/yr` regular course vivas with `1,800 h/yr` two-examiner Qualifying Gate panels).

### Part 1 — 4-Hour Air-Gapped Bare-Metal, Network & Boundary Crucible (`45%` Weight)

- **Environment:** Physically isolated **Tartarus / Foundry Tier 0 examination hall** on clean, stateless bare-metal Linux workstations with local GCC/Clang, `rustc`/`cargo`, `miri`, `gdb`, `objdump`, `readelf`, `tshark`, QEMU `rv64`, and offline ISA/RFC/POSIX manuals (zero internet, zero LAN outside isolated per-seat synthetic VM targets).
- **Task Architecture (240 Minutes):**
  - *Section 1A — Memory & Network Service Build (`110 min`):* Implement a bounded, panic-free binary frame handler or mini-service in C23 or Rust over raw POSIX sockets / QEMU RV64I, passing deterministic hidden edge-case tests (alignment, integer overflow, descriptor hygiene, malformed packet lengths).
  - *Section 1B — Synthetic Root-Cause Diagnosis & Patch (`90 min`):* Inspect two stripped synthetic x86-64/RV64 educational binaries and a captured `.pcap` slice; diagnose an injected memory/ABI defect (e.g., signed-overflow check erased by `-O2`, missing `O_CLOEXEC`, or unvalidated wire length) conceptually and analytically, verify the exact root cause in `gdb`/`objdump`, and ship a clean, hardened, sanitizer-clean patch (`PIE + NX + Full RELRO`).
  - *Section 1C — Concise Trust-Boundary & Disclosure Note (`40 min`):* Write a 300-word DFD boundary note and minimal CVD root-cause summary identifying the broken invariant and quantifying why the patch resolves it completely.

### Part 2 — Mathematical & Statistical Chalkboard Proof Exam (`30%` Weight)

- **Environment:** Structured closed-book written derivation (`60 min`) immediately followed by a **15-minute live chalkboard proof defence** before a two-examiner mathematics/statistics panel (no calculators, no notes, no devices).
- **Scope:** Candidates draw three unseen proof tasks—one from **Discrete Logic / Induction / Linear Algebra** (`MTH-111`/`MTH-112`), one from **Modular Algebra / CRT / Elliptic Curves / Ring Arithmetic** (`MTH-121`), and one from **Bayesian Base-Rate Inference / Min-Entropy / Decision Theory** (`STA-121`)—and defend one live step-perturbation at the blackboard.

### Part 3 — 20-Minute Live `PRG-122` Rust & Threat-Model Panel Viva (`25%` Weight)

- **Environment:** Closed-room oral interrogation before a **two-examiner panel** (one Systems/Rust Examiner + one Security Architecture/GLP Examiner) inspecting the candidate's cryptographically hashed, read-only **`PRG-122` Zero-Copy Parser & `unsafe`/FFI repository** projected on a clean offline screen.
- **Structure (20 Minutes):**
  - *Minutes 0–5:* Rapid architectural walkthrough by the candidate (ownership hierarchy, `unsafe` boundary minimization, threat model).
  - *Minutes 5–13:* Deep live code perturbation—examiners point directly to specific functions, lifetimes, `// SAFETY:` assertions, and FFI checks, asking the candidate to trace exact memory/compiler consequences if a guard or lock scope is altered (`CVE-2025-68260`-class reasoning).
  - *Minutes 13–20:* Cross-domain stress test linking the parser's threat model (`SEC-111`), protocol framing risks (`NET-121`), economic patch justification (`GLP-122`), and legal/CVD obligations (`GLP-111`).

---

## Scoring Rubric & Passing Thresholds

`GATE-I` enforces a **strict conjunctive passing rule**—strong performance in one part can NEVER compensate for a failure in another:

- **Mandatory Passing Threshold:** Candidate MUST score **`>= 70%` on Part 1**, **`>= 70%` on Part 2**, AND **`>= 70%` on Part 3** independently.
- **Borderline Moderation (`67%–72%`):** Every borderline score triggers independent double-blind review of Part 1/Part 2 artifacts and mandatory consensus verification by both Part 3 viva panel examiners, recorded on standardized uniform rubrics to eliminate grading bias.
- **No Unverifiable Authorship:** If a candidate cannot trace or explain their own submitted `PRG-122` functions during Part 3, Part 3 results in an automatic fail (`0%`) and formal academic-integrity investigation regardless of compilation scores.

| Part & Weight | Exemplary (`90–100%`) | Proficient Pass (`75–89%`) | Marginal Pass (`70–74%`) | Fail (`< 70%` — Retake Required) |
| :--- | :--- | :--- | :--- | :--- |
| **Part 1: 4h Bare-Metal & Network Practical (`45%`)** | Compiles cleanly, passes 100% hidden/adversarial tests, zero sanitizer faults, exact disassembly diagnosis & crisp patch | Passes all core functional and hardening tests; minor edge-case gap in malformed-packet or documentation polish | Working build and valid root-cause patch meeting minimum safety invariants, with minor resource-cap or ABI roughness | Fails compilation, crashes on basic boundary inputs, misses core root cause, or fails sanitizer/hardening verification |
| **Part 2: Math & Stats Chalkboard Proof (`30%`)** | Airtight, complete derivations across all 3 domains; handles live blackboard perturbation immediately without prompting | Sound proof architecture across all 3 problems with minor algebraic slips corrected cleanly at board | Completes 2 proofs cleanly and core structure of 3rd; minor gaps in boundary justification | Fundamental logical fallacy, invalid modular arithmetic, inverted Bayes rule, or conflates Shannon vs. min-entropy |
| **Part 3: 20-Min `PRG-122` Rust & Threat-Model Viva (`25%`)** | Effortless trace of every ownership/lifetime/`unsafe` line, crisp `CVE-2025-68260` & threat-model mastery, strong legal/economic framing | Accurate explanation of own codebase, `// SAFETY:` proofs, and primary STRIDE boundaries with light examiner prompting | Explains safe parser logic and core FFI checks accurately; hesitates on secondary variance or economic trade-offs | Cannot trace own submitted code, fails to spot obvious `unsafe`/null-slice UB, or cannot defend own threat model |

---

## Sample Adversarial Prompts & Viva Bank

To guarantee transparent, uniform evaluation standards (paired with mandatory Week 16 practice vivas), candidates prepare against the following 10 representative `GATE-I` adversarial prompts spanning Parts 1, 2, and 3:

1. **Bare-Metal ABI & Signed-Overflow UB Diagnosis (Part 1):** *In this stripped x86-64 binary compiled at `-O2`, function `alloc_frame(int32_t n)` checks `if (n + 16 < n) return NULL;`, yet `objdump` shows zero conditional jump before `malloc`. Explain why the compiler deleted the check, show the exact hostile `n` that wraps the allocation size, and patch it in strictly conforming C23.*
   - *Mastery Criterion:* Identifies signed-overflow UB erasure; gives `n = INT32_MAX`; patches via `<stdckdint.h>` `ckd_add` or unsigned pre-bound check.
2. **RISC-V RV64I Stack Frame & Link-Register Trace (Part 1):** *Hand-trace this 14-instruction RV64I routine executing a nested call (`jal ra, helper`). Show the exact 16-byte aligned stack layout before and after the prologue, and identify the bug if `helper` modifies `s0` without saving/restoring it.*
   - *Mastery Criterion:* Exact `sp` decrement, `sd ra, 8(sp)`, `sd s0, 0(sp)` tracing; identifies caller state corruption from clobbering callee-saved register `s0`.
3. **Wire-Level Packet Anomaly & TCP/QUIC Triage (Part 1):** *Given a 40-packet synthetic Tartarus `.pcap` showing repeated QUIC Initial packets from spoofed IPs receiving 4,800-byte server flights, identify the RFC 9000 invariant violated and specify the exact sans-IO state-machine fix.*
   - *Mastery Criterion:* Identifies violation of `RFC 9000 §8.1` `3×` anti-amplification limit (`4800 > 3 × 1200`); specifies strict byte-budget tracking plus cryptographic `Retry` address-validation tokens.
4. **Live Chalkboard Induction & Graph Acyclicity Proof (Part 2):** *Prove on the chalkboard by strong induction or contradiction that any finite directed graph admitting a strict topological ranking $r : V \to \mathbb{N}$ contains no directed cycle, and explain how a missing base case breaks induction.*
   - *Mastery Criterion:* Clean contradiction summing strict inequalities around any putative cycle $v_1 \to \dots \to v_k \to v_1 \implies r(v_1) < r(v_1)$.
5. **Montgomery `REDC` & Bellcore CRT Fault Chalkboard Derivation (Part 2):** *Prove that a single transient fault in RSA-CRT branch $s_q' \not\equiv m^{d_q} \pmod q$ with correct $s_p \equiv m^{d_p} \pmod p$ yields $p = \gcd(\tilde{s}^e - m, N)$, and write the verification check plus Shamir/infective defense.*
   - *Mastery Criterion:* Exact congruence proof mod $p$ vs. mod $q$ and immediate verification check $\tilde{s}^e \equiv m \pmod N$ before emitting output.
6. **Bayesian Base-Rate Fallacy & Min-Entropy Gap Derivation (Part 2):** *Compute on the board $P(\text{Breach} \mid \text{Alert})$ for a `99%` TPR, `1%` FPR detector at base rate $10^{-3}$; then construct a 256-symbol distribution with Shannon entropy $> 4$ bits but min-entropy $H_\infty = 1$ bit.*
   - *Mastery Criterion:* Exact posterior $\approx 9.0\%$ (`~91%` false alarms); explicit spike distribution ($P(0)=0.5$, rest uniform) proving why NIST SP 800-90B mandates $H_\infty$.
7. **Live `PRG-122` `unsafe` FFI Perturbation (Part 3):** *Examiner highlights `slice::from_raw_parts(ptr, len)` inside the candidate's `chu-wire-ffi`: "Suppose I remove your `if ptr.is_null()` guard when `len == 0`, OR suppose the C caller passes a buffer freed on another thread mid-parse. State which exact Rust validity invariant breaks in each case and what Miri reports."*
   - *Mastery Criterion:* Identifies non-null slice niche UB even at `len == 0`, and concurrent aliasing/use-after-free UB violating the shared-reference immutability invariant during `'a`.
8. **Lock-Drop Concurrency Audit (`CVE-2025-68260` Analogy) (Part 3):** *Examiner shows a 12-line Rust snippet holding a `MutexGuard` while moving raw linked-list pointers onto the stack, then explicitly calling `drop(guard)` before iterating and unlinking elements in `unsafe`. Diagnose the exact race condition and rewrite the ownership pattern safely.*
   - *Mastery Criterion:* Reconstructs the `rust_binder` `Node::release` two-thread pointer-corruption interleaving cleanly and fixes by retaining lock scope across all link mutations or transferring isolated ownership safely.
9. **Live Threat-Model Expansion on Own Parser (Part 3):** *Examiner asks: "We are deploying your `PRG-122` parser directly in front of an internet-facing edge proxy (`NET-121`) parsing untrusted DNS/TLS headers at 100k req/s. Walk through STRIDE Denial-of-Service and LINDDUN Linking threats on your own code right now."*
   - *Mastery Criterion:* Points directly to compression-pointer loop bounds, zero-allocation slice design, panic-freedom (`unwrap` ban), and telemetry IP/query pseudonymization against user-activity linkage.
10. **Legal Scope & Economic Trade-Off Synthesis (Part 3):** *During testing of your parser against an open-source reference library, you discover a critical crash in that third-party library. State your exact legal/ethical next steps under Dutch law (Art. 138ab Sr / CVD) and explain in FAIR/Gordon-Loeb terms how you would advise a CFO on prioritizing the upstream patch.*
    - *Mastery Criterion:* Cites strict synthetic reproduction, zero unauthorized live-target probing, Linux Foundation CVD disclosure timelines, and marginal risk-reduction prioritization ($\Delta \text{LEF} \times \text{LM}$ vs. patching cost under the Gordon-Loeb framework).

---

## AI Tier & Air-Gapped Integrity Protocol

`GATE-I` is enforced as a flagship **Tier 0 (Air-Gapped, Zero AI Assistance)** summative integrity milestone under CyberHeaven University's Four-Layer Defensible Assessment Architecture:

- **Physical & RF-Shielded Countermeasures:** Recognizing 2026 educational-integrity findings that AI-wearables and covert real-time audio-whisper devices can compromise ordinary exam rooms, all three parts of `GATE-I` take place inside physically monitored, **RF-shielded examination halls and viva rooms** (Faraday-attenuated chambers with zero external cellular/Wi-Fi/Bluetooth ingress). All personal electronics, smart glasses, earbuds, and wearables are stored in sealed exterior lockers prior to entry.
- **Stateless Air-Gapped Workstations:** Part 1 workstations boot read-only immutable Linux images over isolated local boot media containing strictly approved local compilers, debuggers, QEMU, and offline documentation. Every keystroke/build checkpoint commits locally with cryptographic hashes for post-exam integrity auditing; zero external AI models or APIs exist on the exam network.
- **EU AI Act Statutory Safeguards:** CyberHeaven University prohibits automated AI proctoring with emotion recognition (**EU AI Act Art. 5**, eliminating the `~40%` false-positive proctoring failure rates documented across commercial proctoring vendors). All `GATE-I` grading, viva questioning, and progression sanctions are conducted **100% by human faculty examiners**. If optional formative practice-viva pre-screening tools are ever piloted *prior* to `GATE-I`, they strictly enforce upfront **Art. 50** AI-disclosure notices (active August 2, 2026), human review of all transcripts, zero automated sanctions, and full **Annex III** high-risk conformity before **December 2, 2027** (Digital Omnibus Reg. `(EU) 2026/1744`), falling back to 100% human practice vivas if certification is pending.

---

## Remediation & Retake Policy

Qualifying Gate I is designed to uphold uncompromising engineering standards *without* punitive, opaque attrition:

1. **Single Targeted Retake Within 6 Weeks:** A student who scores `< 70%` on one or more of the three `GATE-I` components in the primary May–June sitting receives an itemized, rubric-mapped diagnostic report within 5 working days and is granted **one official retake sitting within 6 weeks** (scheduled in late August / early September prior to Semester 3 launch). Students who passed one or two components at `>= 75%` carry those passing component marks forward and retake *only* the failed component(s); students scoring `70%–74%` on passing parts retain their passing status unless they elect full resit.
2. **Structured 6-Week Remediation Clinics:** Between the primary sitting and the 6-week retake, the **Foundry** and **Tartarus** lab teams run mandatory, human-mentored Tier 0 remediation clinics targeting the exact deficit (bare-metal C/assembly debugging, chalkboard proof coaching, or Rust `unsafe`/ownership mentoring), including at least one full timed mock viva.
3. **Mandatory Remediation Semester After Two Failures:** A candidate who fails any component on *both* the primary sitting and the 6-week retake is **not permitted to enroll in Year 2 (`Semester 3`) engineering courses**. Instead, the student enters a dedicated **one-semester structured Remediation Semester** (focused intensive Tier 0 labs, proof tutorials, and supervised codebase reconstruction) before sitting `GATE-I` a final time. Persistent non-mastery after the Remediation Semester triggers formal academic advising under the Dutch WHW / OER binding study-advice framework, ensuring zero unqualified candidates are pushed forward into unsafe kernel or offensive engineering labs.
4. **Reasonable Accommodations & Appeal Rights:** Documented sensory, motor, or neurodivergent accommodations (such as extended writing/coding time, alternative accessible board media, or ergonomic exam stations) are approved in advance by the Examination Board while preserving the exact Tier 0 unassisted mastery standard. Formal procedural appeals follow the NVAO/WHW Examination Appeals Board (CBE) process within 6 weeks of decision notice.

---

## Shadow Transcript & Dual Credential Issuance

Upon passing all three components of `GATE-I` (`>= 70%` each) alongside all `60 ECTS` of Year 1 coursework, CyberHeaven University automatically issues the student's **Year 1 Bare-Metal, Algorithms & Proof Crucible** attestation across its **Dual Shadow Transcript Architecture**:

1. **Formal European Academic Credential (`ELM / European Digital Credentials (EDC)`):** Issued in full compliance with the **European Learning Model (ELM)** schema, carrying verified EQF Level 6 progress metadata, the `60 ECTS` (`30.0 US CH`) Year 1 course breakdown, explicit `Tier 0` air-gapped examination mode annotations, and NVAO / RIO quality-assurance references—ensuring seamless statutory recognition across European higher education and public authorities (explicitly addressing the legal nuance that Open Badges 3.0 alone lacks built-in ELM fields and does not itself confer eIDAS 2.0 Qualified Electronic Attestation of Attributes [QEAA] status).
2. **Technical Employer Verification Credential (`1EdTech Open Badges 3.0 / CLR 2.0` on `W3C VCDM 2.0`):** Simultaneously issued as a cryptographically signed **Open Badges 3.0** assertion embedded inside the student's cumulative **1EdTech Comprehensive Learner Record (CLR 2.0)**, built on the **W3C Verifiable Credentials Data Model 2.0** (W3C Recommendation, May 15, 2025) and aligned with the W3C VCDM reference pathway noted in **EUDI Wallet Implementing Regulation (EU) 2026/1731 (July 15, 2026)**.
3. **Zero-PII Provenance & Instant Revocation:** Each `GATE-I` Open Badge embeds CyberHeaven University's cryptographic `issuer` DID, machine-readable ENISA ECSF profile links, exact `GATE-I` passing criteria, and the SHA-256 commit digest of the candidate's orally defended `PRG-122` repository—containing **zero unnecessary personal data** in public verification fields and supporting instantaneous revocation via **`BitstringStatusListEntry`** if post-issuance academic misconduct is ever proved.

---

## Diagrams

### Qualifying Gate I — Cumulative Year 1 Architecture & Progression Logic

```mermaid
flowchart TB
    subgraph Y1["Year 1 Cumulative Foundation (60 ECTS)"]
        S1["Semester 1 Prerequisites (30 ECTS)<br/>MTH-111 · MTH-112 · PRG-111<br/>SYS-111 · SEC-111 · GLP-111"]
        S2["Semester 2 Corequisites (30 ECTS)<br/>MTH-121 · STA-121 · PRG-121<br/>PRG-122 · NET-121 · GLP-122"]
    end

    subgraph G1["GATE-I Crucible (Strictly Tier 0, RF-Shielded)"]
        P1["Part 1 (45%): 4h Bare-Metal<br/>& Network Practical<br/>Pass Floor: >= 70%"]
        P2["Part 2 (30%): Math & Stats<br/>Chalkboard Proof Exam<br/>Pass Floor: >= 70%"]
        P3["Part 3 (25%): 20-Min PRG-122<br/>Rust & Threat-Model Viva<br/>Pass Floor: >= 70%"]
    end

    S1 --> P1
    S1 --> P2
    S1 --> P3
    S2 --> P1
    S2 --> P2
    S2 --> P3

    P1 --> DEC{"ALL THREE Parts<br/>>= 70%?"}
    P2 --> DEC
    P3 --> DEC

    DEC -- "YES" --> PASS["Advance to B.Sc. Year 2 (Sem 3) +<br/>Issue Dual Shadow Transcript<br/>(ELM/EDC + Open Badges 3.0 / CLR 2.0)"]
    DEC -- "NO (1st Attempt)" --> RET["6-Week Mentored Remediation Clinic<br/>+ 1 Targeted Retake Sitting"]
    RET -- "PASS (>=70%)" --> PASS
    RET -- "FAIL (2nd Attempt)" --> REM["Mandatory Remediation Semester<br/>(Blocked from Year 2 Until Cleared)"]
```

### Dual Shadow Transcript Cryptographic Issuance & Verification Flow

```mermaid
sequenceDiagram
    participant ExamBoard as CHU Examination Board (Human Faculty)
    participant Issuer as CHU Credential Issuer (HSM / DID)
    participant Student as Student EUDI / CLR Wallet
    participant Verifier as Employer / EU Authority Verifier

    ExamBoard->>Issuer: Signed GATE-I Pass Record (All 3 Parts >= 70% + PRG-122 Commit Hash)
    Issuer->>Student: 1. ELM / EDC Formal Academic Credential (EQF 6, 60 ECTS, NVAO/RIO QA)
    Issuer->>Student: 2. Open Badges 3.0 / CLR 2.0 (W3C VCDM 2.0 + BitstringStatusListEntry)
    Student->>Verifier: Present Zero-PII Verifiable Presentation (GATE-I + Commit Provenance)
    Verifier->>Issuer: Resolve Issuer DID Signature & Check BitstringStatusListEntry Status
    Issuer-->>Verifier: Cryptographic Signature Valid & Status = Active (Not Revoked)
```
