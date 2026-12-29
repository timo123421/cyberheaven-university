---
code: "GATE-II"
title: "Qualifying Gate II: Integrated Build-Prove-Break-Litigate & 4+1 Honors Gate"
program: "gate"
semester: 4
discipline: "GATE"
ects: 0
us_ch: 0.0
contact: "0-0-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Tartarus"
  - "Moot Court"
prerequisites:
  - "GATE-I"
  - "MTH-211"
  - "STA-211"
  - "PRG-211"
  - "SYS-211"
  - "NET-211"
  - "SEC-211"
corequisites:
  - "MTH-221"
  - "PRG-221"
  - "SYS-221"
  - "SEC-221"
  - "AIS-221"
  - "GLP-221"
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
  - "Cybersecurity Researcher"
  - "Cyber Legal, Policy & Compliance Officer"
assessment:
  "Part 1 — Tier 0 Kernel/Memory Audit & Rocq/Verus Specification": 30
  "Part 2 — Tartarus Synthetic PoV-to-Patch & Hardening Crucible": 30
  "Part 3 — Moot Court EU CRA Art. 14 / DORA Regulatory Dossier": 15
  "Part 4 — 30-Minute Two-Examiner Panel Viva": 25
volatile_pct: 12
image: "../../assets/images/institution/gate-2.webp"
last_verified: "2026-12-29"
---

# `GATE-II`: Qualifying Gate II: Integrated Build-Prove-Break-Litigate & 4+1 Honors Gate

![GATE-II Integrated Build-Prove-Break-Litigate Crucible and 4+1 Honors Selection](../../assets/images/institution/gate-2.webp)

| Program | Timing | Discipline | ECTS | US CH (2:1) | AI Tier | HeavenForge Labs | Progression / Honors Bars |
| :--- | :---: | :---: | :---: | :---: | :---: | :--- | :--- |
| B.Sc. ASCE | End of Year 2 (Semester 4) | `GATE` | `0` *(Milestone)* | `0.0` | **Tier 0/1** (Strict Split) | Foundry, Tartarus, Moot Court | **`>= 70%`** (Year 3) · **`>= 85%`** (4+1 Honors `300 ECTS`) |

---

## Overview & Progression Mandate

**Qualifying Gate II (`GATE-II`)** is the structural midpoint watershed of CyberHeaven University's B.Sc. in Adversarial Systems & Cybersecurity Engineering (ASCE). Administered at the conclusion of Semester 4 (after `120 ECTS` of foundational mathematics, statistics, systems programming, kernel isolation, formal verification, applied post-quantum cryptography, adversarial AI, and European cyber regulation), `GATE-II` verifies that every candidate can integrate CHU's complete **Five-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`)** under live time pressure before entering operational Summer Forge residencies (`FRG-251`) and upper-division frontier engineering (Years 3–4).

`GATE-II` serves **two distinct constitutional mandates** in CyberHeaven University Edition v1.1:

1. **Upper-Division Progression Mandate (`>= 70%`):** No student may enroll in **Summer Forge I (`FRG-251`)** or Semester 5–6 upper-division systems/adversarial modules without achieving at least **`70%`** on *each* of the four examination components and an overall weighted score `>= 70%`. Passing confirms that the student is safe, mathematically disciplined, and technically trustworthy to handle live enterprise telemetry (Aegis Commons) or upstream open-source hardening residencies.
2. **5-Year Integrated Honors Fast-Track Selection Mandate (`>= 85%` Cumulative):** `GATE-II` is the sole meritocratic selection gateway into CHU's flagship **5-Year Integrated Honors Fast-Track (4+1)**—combining the **B.Sc. ASCE (`240 ECTS`)** and **M.Sc. FCAD (`120 ECTS`)** into **`300` distinct ECTS** (`150.0 US CH` at CHU's primary `2:1` conversion; `60 ECTS` savings vs. `360 ECTS`). Consistent with Edition v1.1's verified arithmetic audit (`docs/programs/honors-4plus1.md`), students earning **`>= 85%` cumulative mastery on `GATE-II`** (with no individual part below `80%` and clean academic integrity standing) qualify for the **`180 + 60 + 60 = 300`** honors trajectory: `180` exclusive B.Sc. ECTS (Years 1–3) + `60` dual-qualified graduate-rigor ECTS in Year 4 (`CHU-501..504` universal M.Sc. core, `CHU-6x1..6x4` track core, and upgraded Honors Project Phoenix) + `60` exclusive M.Sc. ECTS in Year 5 (`CHU-6x5..6x6`, `CHU-701` Residency, `CHU-702` Thesis).

---

## Assessed Competencies & Cumulative Scope

`GATE-II` is strictly cumulative across all 24 courses completed in Years 1 and 2 (`S1–S4`, `120 ECTS`), testing cross-disciplinary synthesis rather than isolated course recall. Candidates must hold `GATE-I` plus all six Semester 3 prerequisites (`MTH-211`, `STA-211`, `PRG-211`, `SYS-211`, `NET-211`, `SEC-211`) and complete (or concurrently sit) all six Semester 4 corequisites (`MTH-221`, `PRG-221`, `SYS-221`, `SEC-221`, `AIS-221`, `GLP-221`):

| Synthesis Domain | Integrated Year 1–2 Course Foundations | Verified Mastery Expected at `GATE-II` |
| :--- | :--- | :--- |
| **Memory, Kernel & Microkernel Audit** | `SYS-111`, `PRG-121`, `PRG-122`, `SYS-211`, `SEC-211` | Diagnose C/Rust memory layouts, `unsafe` concurrency races (`CVE-2025-68260`-class), TOCTOU double-fetch bugs, and capability confinement boundaries (conceptual root-cause framing; Erickson; Kerrisk; seL4 model). |
| **Formal Specification & Proof Discipline** | `MTH-111`, `MTH-211`, `PRG-211`, `PRG-221` | Write non-vacuous, machine-checkable specifications and short inductive/SMT proofs in **Rocq `9.3.0`** or **Verus** without hidden axioms, proof holes, or spec gaming (closing the VeriContest SpecGen/ProofGen gap). |
| **Applied Crypto, Lattices & Statistical Rigor** | `MTH-121`, `STA-121`, `STA-211`, `MTH-221`, `SEC-221` | Audit hybrid **FIPS 203/204/205 + HQC** protocol bindings, detect constant-time/nonce-reuse flaws, evaluate Welch's $t$-test/FDR telemetry bounds, and apply **NIST IR 8547** migration cutoffs. |
| **Cloud, RF & Adversarial ML Boundaries** | `NET-121`, `NET-211`, `SYS-221`, `AIS-221` | Audit Kubernetes/SPIFFE zero-trust policies, Raft partition safety, 3GPP SUPI/SUCI assumptions, and live **MITRE ATLAS v2026.12** (v6.2.0, 23 Dec 2026: 17 tactics, 240 techniques) ML robustness/poisoning threats. |
| **European Statutory & Supply-Chain Law** | `GLP-111`, `GLP-122`, `PRG-211`, `GLP-221` | Synchronize **EU CRA Art. 14** (`24h/72h`), **DORA** (`<=4h` from classification as major and `<=24h` from becoming aware, `Del. Reg. (EU) 2025/301` Art. 5(1)(a)), and **NL Cyberbeveiligingswet / NIS2** (`24h/72h`) crisis filings, map **SLSA v1.2 Build L3 / Source L4** provenance, and apply **EU AI Act Digital Omnibus (`Reg. (EU) 2026/1744`)** rules accurately. |

---

## Examination Architecture & Timing

`GATE-II` consists of a **6-hour integrated practical & legal crucible** (split cleanly into three timed blocks with mandatory 15-minute hydration/ergonomic breaks between blocks, totaling `6.0` active examination hours) followed within 48 hours by an individual **30-minute two-examiner Panel Viva**:

| Block | Duration | Environment & AI Tier | Deliverable & Technical Scope | Weight |
| :--- | :---: | :--- | :--- | :---: |
| **Part 1: Kernel/Memory Audit & Formal Spec** | `2.0 hours` | **Foundry (Tier 0 — Air-Gapped)** | Audit a faculty-authored synthetic 250-line Rust/C kernel-boundary module (identifying an `unsafe` concurrency/bounds defect) and author + mechanically verify a compact non-vacuous **Rocq `9.3.0`** or **Verus** specification + proof (`0` placeholders, `0` extra axioms). | `30%` |
| **Part 2: Synthetic PoV-to-Patch Crucible** | `2.5 hours` | **Tartarus (Tier 0/1 Audited)** | Inside an isolated synthetic Tartarus container running a toy protocol/web/K8s microservice (e.g., synthetic HTTP/2 UAF + hybrid TLS downgrade or SPIFFE policy bypass), isolate a minimal **non-weaponized sanitizer/assertion PoV**, ship a clean memory-safe/constant-time patch, pass `100%` regression tests, and emit a verified **SLSA v1.2 Build L3** build digest + CycloneDX SBOM diff. | `30%` |
| **Part 3: Regulatory Crisis Dossier** | `1.5 hours` | **Moot Court (Tier 0 — Offline Statutes)** | Treating the Part 2 vulnerability as an actively exploited flaw affecting an EU financial-cloud and connected-device vendor, draft an internally consistent **DORA initial major-incident report** (within `4` hours from classification as major and no later than `24` hours from becoming aware, `Del. Reg. (EU) 2025/301` Art. 5(1)(a)), **EU CRA Art. 14 `24h/72h`** filing (`MijnNCSC`/ENISA SRP format), **Linux Foundation CVD** advisory summary, and **NIS2 Art. 20** executive risk note. | `15%` |
| **Part 4: Two-Examiner Panel Viva** | `30 min` | **Tier 0 RF-Shielded Viva Room** | Live two-examiner interrogation (one Systems/Formal-Methods faculty + one Crypto/Law/Security faculty) probing the student's submitted Part 1–3 code, proof invariants, AI audit log (if used in Part 2), and cumulative Year 1–2 conceptual mastery. | `25%` |

### Institutional Viva Capacity Alignment (Edition v1.1 Verified Math)

Consistent with CyberHeaven University's verified steady-state examiner capacity model (`800` students = `600` B.Sc. + `200` M.Sc.; `67` examiners at `11.94:1` ratio): regular vivas (`2,400 examiner-hours/year` across two semesters) combined with two-examiner Qualifying Gate panels (`600 B.Sc. × 1.5 h average × 2 examiners = 1,800 examiner-hours/year`) total **`4,200 / 67 = 62.7 examiner-hours/year`** per examiner (applying the verified `62.7 h/yr` correction over early single-semester summation typos). To keep examination load humane and grading rigor uniform, `GATE-II` sessions are staggered across the late-May to mid-June exam window, with remediation retakes scheduled in early September.

---

## Scoring Rubric & Passing Thresholds

Every candidate is scored independently across all four parts using standardized institutional rubrics calibrated across examiner pairs (any `> 10%` inter-examiner divergence on Part 4 triggers automatic third-examiner audio-transcript moderation):

### Progression & Honors Threshold Matrix

| Outcome Tier | Cumulative Score | Per-Part Floor | Academic & Career Consequence |
| :--- | :---: | :---: | :--- |
| **Honors Distinction (4+1 Eligible)** | **`>= 85%`** | `>= 80%` on every part | Advances to Year 3 AND unlocks formal admission to the **5-Year Integrated Honors Fast-Track (`300` distinct ECTS: `180 + 60 + 60`)**. |
| **Standard Pass (Upper-Division Eligible)** | **`70% – 84.9%`** | `>= 70%` on every part | Advances to Year 3 (`FRG-251` Summer Forge I and Semester 5–6 courses) on the standard `240 ECTS` B.Sc. ASCE trajectory. |
| **Conditional / Single-Part Fail** | `< 70%` overall OR `< 70%` on 1–2 parts | Fails 1–2 parts (`50–69%`) | Eligible for targeted **6-week remediation retake** (September window) covering failed part(s) + viva verification; `FRG-251` deferred if unresolved. |
| **Full Gate Failure** | `< 70%` on `>= 3` parts OR integrity breach | `< 50%` on any part | Mandatory full-Gate retake after structured remediation; two consecutive failures trigger a dedicated remediation semester under Academic Senate review. |

### Four-Tier Performance Rubric

| Part | Exemplary (`90–100%`) | Honors / Proficient (`75–89%`) | Standard Pass (`70–74%`) | Fail (`< 70%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Part 1 (Kernel + Formal Proof)** | Pinpoints exact `unsafe`/race root cause; zero-axiom, non-vacuous Rocq `9.3.0`/Verus proof compiles cleanly with satisfiability witness | Correct root cause and compiling proof with minor specification verbosity | Identifies core memory bug and proves core safety lemma with small edge-case slack | Vacuous spec, unverified `external_body`/axiom cheat, proof fails to check, or misses memory bug |
| **Part 2 (Tartarus PoV-to-Patch)** | Deterministic non-weaponized PoV, minimal idiomatic patch, `100%` tests + timing pass, verified SLSA Build L3 + SBOM diff | Clean PoV and solid patch passing regressions; minor SBOM/provenance detail gap | Working PoV and functional fix with minor non-idiomatic edge-case risk | Fails to reproduce or patch defect, introduces regressions, or violates Tartarus safety rules |
| **Part 3 (CRA / DORA Dossier)** | Exact statutory sync (DORA `<=4h` from classification / `<=24h` from awareness; CRA/NIS2 `24h/72h`), accurate *lex specialis*, Art. 23(1) safe harbor, Art. 20 board brief, clean LF CVD | Accurate clocks and statutory classifications with minor citation imprecision | Meets primary CRA/DORA windows with small overlap or formatting omissions | Wrong deadlines, pre-Omnibus AI Act errors, fabricated legal articles, or contradictory timelines |
| **Part 4 (30-Min Panel Viva)** | Defends every proof step, assembly/memory invariant, and legal citation live; diagnoses live code perturbation in `< 2 min` | Solid, accurate defense across technical and legal questions with light prompting | Explains submitted work faithfully but hesitates on cross-domain connections | Cannot explain own submitted code/proof (triggers integrity investigation) |

---

## Sample Adversarial Prompts & Viva Bank

To prevent ambiguity and promote equitable preparation (matching CHU's uniform-rubric assessment doctrine), students receive practice mock prompts drawn from the following 10 representative `GATE-II` scenarios and viva questions:

1. **Part 1 — Rust `unsafe` Concurrency & FFI Audit (`SYS-211` / `SEC-211`):** *Inspect this 80-line synthetic `no_std` Rust IPC ring buffer interacting with a C callback struct. Identify the exact locking/aliasing race analogous to `CVE-2025-68260` that safe borrow checking missed inside the `unsafe` block, and specify the minimal lock-ordering invariant that repairs it.*
2. **Part 1 — Non-Vacuous Verus Parser Specification (`PRG-221`):** *Write a Verus `spec` and `exec` function for a 4-byte-header TLV frame decoder proving zero out-of-bounds panics AND bijective round-trip completeness—plus a 4-line `proof fn` satisfiability witness proving your `requires` clause is non-vacuous.*
3. **Part 2 — Synthetic Protocol UAF PoV-to-Patch (`SEC-211` / `PRG-211`):** *Inside the isolated Tartarus sandbox, the toy C17 stream multiplexer crashes under `ASan` when a `RST_STREAM` frame arrives ahead of a queued timer flush. Capture the minimal deterministic `PoV` input, patch the object lifetime cleanly, verify zero `ASan` hits over `100k` fuzzing inputs, and emit an updated CycloneDX SBOM + SLSA v1.2 Build L3 provenance record.*
4. **Part 2 — Hybrid PQC Downgrade & Timing Remediation (`SEC-221` / `MTH-221`):** *The Tartarus service negotiates `X25519 + ML-KEM-768` (`FIPS 203`) but omits the PQ ciphertext from the HKDF transcript hash and compares HMAC tags with an early-exit loop. Demonstrate the synthetic transcript mismatch and timing variance (`|t| > 4.5`), then deploy a transcript-bound combiner and constant-time comparison.*
5. **Part 3 — Simultaneous CRA Art. 14 & DORA Two-Limb Escalation (`GLP-221`):** *At 10:00 CET, an actively exploited flaw in a commercial library embedded inside both a Dutch bank's payment microservice and a sold EU connected sensor is detected and immediately classified as a major ICT incident. Draft the synchronized DORA initial notification (due within `4` hours from classification—`14:00` CET—and no later than `24` hours from becoming aware per `Del. Reg. (EU) 2025/301` Art. 5(1)(a)) and `24-hour` CRA Art. 14 early warning (`MijnNCSC`/ENISA SRP), resolving DORA vs. NIS2/Cbw *lex specialis* cleanly.*
6. **Viva — Bridging the VeriContest `SpecGen` vs. `ProofGen` Gap (`PRG-221`):** *Your Part 1 Verus proof compiled with zero errors. Explain to the two-examiner panel how an adversarial reviewer could still find a bug in your verified parser—and prove live on the board that your specification avoided vacuity and unchecked `external_body` escapes.*
7. **Viva — Statistical Base-Rate vs. Causal Attribution (`STA-211` / `AIS-221`):** *During your Part 2 triage, an anomaly classifier flags `400` endpoints simultaneously at `p < 0.05`. Explain why applying raw `p < 0.05` triggers alert collapse, how Benjamini-Yekutieli FDR fixes correlated bursts, and why an ML classifier claiming `99%` PGD accuracy via input quantization fails Carlini-Wagner adaptive sanity checks.*
8. **Viva — Cloud Quorum & SPIFFE Blast-Radius Containment (`SYS-221`):** *If the Part 2 microservice ran inside a 3-node Raft-backed Kubernetes cluster and one worker node were compromised alongside a network partition isolating one `etcd` member, prove why the minority control-plane node cannot commit forged RBAC policies and how `15-minute` SPIRE SVIDs limit lateral blast radius.*
9. **Viva — SLSA v1.2 Build L3 vs. Source L4 Accountability (`PRG-211`):** *You delivered a valid **SLSA v1.2 Build L3** provenance file for your Part 2 patch. Explain to the panel what threat **Source L4 ("Two-party review")** on the SLSA v1.2 Source Track blocks that Build L3 alone can never catch.*
10. **Viva — 4+1 Honors Trajectory Readiness (`GATE-II >= 85%`):** *For candidates scoring in the Honors band: articulate how your technical mastery across `MTH-221`, `PRG-221`, and `SEC-221`/`AIS-221` aligns to your intended M.Sc. FCAD Track (`A–F`) and how the `60 ECTS` dual-qualified Year 4 bridge maintains graduate rubric rigor while completing Project Phoenix.*

---

## AI Tier & Air-Gapped Integrity Protocol

`GATE-II` enforces CyberHeaven University's four-layer anti-LLM assessment architecture with strict physical separation between **Tier 0** and **Tier 1**:

- **Strict Tier 0 Blocks (Parts 1, 3, and 4):** Executed inside physically controlled, **RF-shielded examination halls** (blocking wireless/cellular signals against hidden AI-wearables and real-time audio-prompting devices) on locked air-gapped Foundry/Moot Court workstations containing local compilers, `Rocq 9.3.0`, `Verus`, `Lean 4`, `Ghidra`, offline manpages, and official EU/NL statutory texts ONLY. Zero AI models, zero internet access, zero personal electronics.
- **Controlled Tier 0/1 Split (Part 2 — Tartarus Crucible):** Candidates may work purely Tier 0 OR opt into CHU's sandboxed, locally logged **Tier 1** coding assistant inside the air-gapped Tartarus range strictly for boilerplate test-harness or SBOM scripting—subject to **mandatory signed Git provenance, immutable real-time prompt/diff audit logging, and heightened Part 4 viva interrogation** verifying personal comprehension of every AI-touched line. Any undisclosed AI assistance or prompt tampering constitutes an automatic Gate failure and Academic Senate integrity referral.
- **EU AI Act Safeguards (`Reg. (EU) 2024/1689 + Reg. (EU) 2026/1744`):** `GATE-II` employs **100% human examiners** for all summative grading and panel vivas. Emotion-recognition monitoring and opaque automated proctoring flags are strictly prohibited (**EU AI Act Art. 5**). Optional pre-Gate formative practice-viva simulators display upfront **Art. 50** AI-interaction disclosure (active August 2, 2026) and satisfy **Annex III** conformity prior to **December 2, 2027** (falling back exclusively to human mock vivas if any conformity requirement is unmet).

---

## Remediation & Retake Policy

CyberHeaven University pairs uncompromising mastery thresholds with transparent, structured remediation:

1. **First-Attempt Conditional Failure (`1–2` Parts `< 70%`):** The candidate receives an itemized diagnostic rubric report within `5` business days, is assigned a faculty/PhD-TA mentor for a **6-week structured remediation clinic** (targeting exact weak domains—e.g., Verus loop invariants, constant-time patching, or CRA/DORA clock alignment), and sits a single **Targeted September Retake** covering the failed part(s) plus a mandatory 20-minute verification viva.
2. **Maximum Honors Eligibility Rule:** A candidate passing `GATE-II` via a remediation retake is capped at a **Standard Pass** (eligible for Year 3 B.Sc. progression) and is not eligible for initial 4+1 Honors entry via `GATE-II`—ensuring the `>= 85%` Honors bar reflects integrated first-attempt mastery (exceptional Year 3 performers may still apply separately for standard 2-year M.Sc. FCAD admission upon B.Sc. completion).
3. **Second Failure & Academic Senate Remediation Semester:** Failing a targeted retake (or failing `>= 3` parts on Attempt 1) triggers a structured **Remediation Semester** (`1` semester auditing targeted Year 2 core labs without advancing to Year 3) followed by one final full `GATE-II` attempt. Consistent with Dutch WHW/OER fairness principles, documented medical/personal extenuating circumstances approved by the Examination Board defer an attempt without penalty.

---

## Shadow Transcript & Dual Credential Issuance

Upon passing `GATE-II`, CyberHeaven University issues a dual, cryptographically verifiable milestone credential anchoring both statutory European recognition and technical employer trust:

1. **Formal EU Academic Milestone (`ELM / European Digital Credentials — EDC`):** Recorded in CHU's official registry aligned with the **European Learning Model (ELM)**, specifying EQF Level 6 midpoint status (`120 ECTS` verified), exact examination modality, NVAO quality-assurance reference, and official **4+1 Honors Qualification Flag** (for `>= 85%` distinction holders). Dual issuance explicitly recognizes that Open Badges 3.0 alone lacks native ELM statutory fields and does not confer eIDAS 2.0 Qualified Electronic Attestation of Attributes (QEAA) status—while remaining forward-compatible with **Implementing Regulation (EU) 2026/1731** (July 15, 2026) referencing W3C VCDM for future EUDI Wallet educational attestations.
2. **Technical Shadow Transcript Assertion (`1EdTech Open Badges 3.0 / CLR 2.0`):** Signed with CHU's Ed25519 institutional DID key using **W3C Verifiable Credentials Data Model (VCDM) 2.0** (W3C Recommendation, May 15, 2025) and published into the student's Comprehensive Learner Record (`CLR 2.0`). The credential binds: (a) cryptographic SHA-256 digests of the candidate's anonymized Part 1 proof transcript and Part 2 SLSA Build L3 patch provenance, (b) verified Tier 0/1 AI compliance status, (c) zero unnecessary PII in public assertion fields, and (d) instant cryptographic revocation capability via **`BitstringStatusListEntry`** (e.g., in the event of a post-hoc proven academic integrity violation).

### References Anchoring `GATE-II` Design
- **Jon Erickson**, *Hacking: The Art of Exploitation* (2nd ed., No Starch Press, 2008) — Conceptual memory-layout root-cause baseline underpinning Part 1 kernel/memory safety audits (strictly defender-framed, zero weaponized shellcode).
- **W3C Recommendation**, *Verifiable Credentials Data Model v2.0* (May 15, 2025) & *Bitstring Status List v1.0* — [https://www.w3.org/TR/vc-data-model-2.0/](https://www.w3.org/TR/vc-data-model-2.0/).
- **1EdTech Consortium**, *Open Badges v3.0 & Comprehensive Learner Record (CLR) Standard v2.0* (v1.4.5, June 29, 2026) — [https://www.imsglobal.org/spec/ob/v3p0/](https://www.imsglobal.org/spec/ob/v3p0/).
- **European Commission**, *European Learning Model (ELM v3, Europass Decision (EU) 2018/646)* and *Commission Implementing Regulation (EU) 2026/1731* (July 15, 2026; EUDI Wallet technical standards update amending Implementing Regulations (EU) 2024/2977, 2024/2979, 2024/2980, and 2024/2982).

---

## Diagrams

### Qualifying Gate II Examination Flow & 4+1 Honors Decision Tree

```mermaid
flowchart TB
    PRE["Completed Y1-Y2 Scope (120 ECTS)<br/>GATE-I + S3 Prereqs + S4 Coreqs"] --> P1["Part 1 (2.0h · Foundry · Tier 0)<br/>Kernel/Memory Audit +<br/>Rocq 9.3 / Verus Proof (30%)"]
    P1 --> P2["Part 2 (2.5h · Tartarus · Tier 0/1)<br/>Synthetic PoV-to-Patch +<br/>SLSA Build L3 & SBOM (30%)"]
    P2 --> P3["Part 3 (1.5h · Moot Court · Tier 0)<br/>Synchronized CRA Art. 14 +<br/>DORA (<=4h classif./<=24h aware) + CVD (15%)"]
    P3 --> P4["Part 4 (30m · RF-Shielded Tier 0)<br/>Two-Examiner Panel Viva (25%)"]
    P4 --> DEC{"Cumulative Score<br/>& Per-Part Floors"}

    DEC -->|">= 85% (All Parts >= 80%)"| HON["4+1 Integrated Honors Eligible<br/>300 Distinct ECTS (180 + 60 + 60)<br/>Dual ELM/EDC + OB 3.0 Distinction"]
    DEC -->|"70% - 84.9% (All >= 70%)"| STD["Standard B.Sc. Year 3 Progression<br/>Unlocks FRG-251 & S5-S6<br/>Dual ELM/EDC + OB 3.0 Milestone"]
    DEC -->|"< 70% (1-2 Parts)"| REM["6-Week Remediation Clinic -> September Targeted Retake"]
    DEC -->|"< 70% (>=3 Parts / <50%)"| FULL["Structured Remediation Semester -> Full Gate Retake"]
```

### Dual Shadow Transcript Issuance & Revocation Architecture (`GATE-II`)

```mermaid
flowchart LR
    PASS["Verified GATE-II Pass /<br/>Honors Distinction<br/>(2-Examiner Signed Rubric)"] --> ELM["Formal EU Academic Track<br/>ELM / European Digital Credentials (EDC)<br/>EQF L6 · 120 ECTS · NVAO QA Ref"]
    PASS --> OB["Technical Employer Track<br/>1EdTech Open Badges 3.0 / CLR 2.0<br/>W3C VCDM 2.0 · Ed25519 Issuer DID<br/>Proof & SLSA Build Hashes (Minimal PII)"]
    OB --> REV["BitstringStatusListEntry<br/>(Instant Cryptographic Revocation Check)"]
    ELM --> WAL["Student Portable Wallet<br/>(EUDI Wallet Aligned: Reg. EU 2026/1731)"]
    OB --> WAL
```
