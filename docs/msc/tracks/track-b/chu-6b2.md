---
code: "CHU-6B2"
title: "Constant-Time Hardware/Software Cryptography"
program: "msc"
semester: 1
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Silicon"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Implementer"
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
assessment:
  "Air-Gapped Side-Channel & Leakage-Model Exam": 30
  "Constant-Time & Masked Silicon Signature Lab": 40
  "Chalkboard & Oscilloscope Oral Defence": 20
  "Weekly Assembly, TVLA & Formal Verification Studios": 10
volatile_pct: 14
image: "../../../assets/images/courses/chu-6b2.webp"
last_verified: "2026-12-29"
---

# `CHU-6B2`: Constant-Time Hardware/Software Cryptography

![CHU-6B2 Constant-Time Hardware and Software Cryptography](../../../assets/images/courses/chu-6b2.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 1 (Year 1) | `MSC-B` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Bimodal) | Foundry, Silicon | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

A cryptosystem proven IND-CCA2 secure against a quantum computer can still be broken in milliseconds on real silicon if a single compiler pass inserts a secret-dependent branch, replaces a Barrett shift-multiply with an early-exit hardware division instruction, spills an intermediate mask share across a shared pipeline register, or ignores electromagnetic power consumption and voltage glitches. This failure mode is not theoretical: **KyberSlash** (disclosed in 2023–2024 and published in *IACR TCHES 2025*, receiving the CHES 2025 Best Paper Award) demonstrated full secret-key recovery against widely deployed reference and production implementations of CRYSTALS-Kyber / ML-KEM strictly because integer division instructions (`udiv` / `div`) executed in variable cycle counts on secret-derived polynomial coefficients during message compression and decoding—even where developers had written branch-free high-level source code.

As Niels Ferguson, Bruce Schneier, and Tadayoshi Kohno emphasize in their engineering doctrine of cryptographic failure, and as Jean-Philippe Aumasson documents across cache-timing autopsies of table-based AES and unhardened elliptic-curve ladders, the semantic boundary between high-level programming languages (C, Rust, and managed runtimes with garbage collection and unpredictable memory pinning) and physical microarchitectures is adversarial. Compilers optimize solely for functional equivalence on an abstract machine that has no concept of execution time, cache lines, branch predictors, or CMOS switching current. Consequently, aggressive LLVM or GCC optimization passes routinely introduce secret-dependent branches (`cmov` converted back into jumps), strip key-zeroization calls via dead-store elimination, or reorder masked arithmetic instructions so two shares of the same secret overwrite one another inside a single register—collapsing first-order masking security instantaneously.

At the physical silicon layer, the 2027–2031 post-quantum migration expands hardware attack surfaces across embedded microcontrollers, Hardware Security Modules (HSMs), and confidential-computing roots of trust. Post-quantum schemes such as **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, and **HQC (`NIST IR 8545`)** introduce large polynomial states, rejection-sampling loops, Number Theoretic Transform (NTT) butterflies, and non-linear arithmetic-to-Boolean conversions (`A2B`/`B2A`) that leak heavily under Differential Power Analysis (DPA), Correlation Power Analysis (CPA), single-trace template attacks, and electromagnetic or voltage fault injection (EMFI/VFI). Productized semiconductor defenses—exemplified by **Intel's Tunable Replica Circuit (TRC)** deployed inside 12th-Generation Intel Core CSME/PCH platforms and independently evaluated by **Riscure**—reveal that industrial fault-injection resistance is fundamentally a high-volume calibration engineering problem balancing zero field false positives against zero undetected glitch windows.

`CHU-6B2` sits at the exact junction of mathematical cryptography, compiler internals, x86-64/ARM/RISC-V assembly engineering, and physical side-channel physics. Operating jointly inside the **Formal Verification & Reproducible Build Foundry** and the **Silicon/Photonics & Side-Channel Lab**, students construct cycle-exact constant-time cryptographic kernels using `AVX2`/`ADX`/`BMI2` and ARM/RISC-V vector pipelines, verify absence of timing leakage via `dudect` and formal `Jasmin`/information-flow proofs, implement and attack first- and higher-order Boolean/arithmetic masking (ISW, Strong Non-Interference `SNI`, masked `ML-KEM` gadgets), capture live power traces on ChipWhisperer and FPGA hardware benches for Test Vector Leakage Assessment (**TVLA**), and engineer closed-loop hardware/software fault-injection countermeasures modeled on Intel TRC calibration and redundant cryptographic execution.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B2` (`>= 86%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Constant-Time Execution Semantics & Compiler Hazards):** Formally define cryptographic constant-time security (program-counter and memory-access non-interference), prove how compiler optimizations (dead-store elimination, value-range branch synthesis, `div`/`idiv` generation, and managed-runtime GC/paging) break source-level constant-time invariants, and systematically inspect compiled binaries (`objdump`, LLVM IR, `binsec`/`ct-verif`) for leakage.
2. **ILO-2 (High-Speed Branchless Assembly & SIMD Engineering):** Engineer production-grade, constant-time cryptographic primitives—Montgomery multi-limb arithmetic using x86-64 **`ADX` (`adcx`, `adox`)** dual carry chains and **`BMI1`/`BMI2`** branchless bit operations, bit-sliced symmetric ciphers, and **`AVX2`** vectorized `ML-KEM` / `ML-DSA` NTT butterflies—with verified zero secret-dependent branches, memory indices, or variable-time arithmetic instructions.
3. **ILO-3 (Statistical Timing & Physical Side-Channel Evaluation):** Design and execute statistically rigorous leakage detection campaigns using **`dudect`** (Welch's $t$-test with trace cropping and non-parametric checks) for timing channels and **Test Vector Leakage Assessment (TVLA)** (fixed-vs.-random first-order and higher-order statistical moments on real oscilloscope power/EM traces) inside the Silicon Lab, avoiding common false-positive and alignment pitfalls.
4. **ILO-4 (Provable Masking, Shuffling & Compositional Security):** Derive and prove probing security under the Ishai-Sahai-Wagner (**ISW**) $t$-probing model, **Non-Interference (NI)**, **Strong Non-Interference (SNI)**, and **Probing-Isolating Non-Interference (PINI)**; implement masked Boolean/arithmetic conversions (`A2B`/`B2A`), masked `ML-KEM` compression/CBD gadgets, and randomized operation shuffling; and diagnose physical glitch/transition-leakage breakdowns on hardware.
5. **ILO-5 (Physical Fault-Injection Physics & Multi-Layer Countermeasures):** Analyze Differential Fault Analysis (DFA), Safe-Error attacks, and abort-loop glitch attacks on classical and post-quantum schemes; combine software algebraic redundancy (Shamir/infective CRT checks, dual-rail redundancy, randomized verify-after-sign) with hardware timing-margin fault detectors modeled on **Intel's Tunable Replica Circuit (TRC)** and its High-Volume Manufacturing (HVM) false-positive versus false-negative guardband calibration loop.
6. **ILO-6 (Formally Verified & Leakage-Resilient Cryptographic Delivery):** Write and verify high-assurance constant-time implementations in **`Jasmin`** (or verified Rust/assembly with machine-checked leakage annotations), package reproducible hardware/software artifacts under **SLSA v1.2 Build L3 / Source L4**, and deliver EUCC/FIPS 140-3/CRA-aligned side-channel assurance dossiers.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Constant-Time & Masked Silicon Signature Lab (`Build`) + Studios | Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Air-Gapped Leakage-Model Exam + Signature Lab (`Prove`, `Break`) | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5`, `ILO-6` | Signature Lab (`Defend`, `Litigate`) + Chalkboard & Scope Viva | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, Semester 0):** Establishes graduate baseline proficiency in C/Rust bare-metal systems programming, x86-64/ARM assembly inspection, modular and polynomial ring arithmetic, elementary probability and hypothesis testing ($t$-tests, correlation), and foundational logic/verification workflows. Students taking `CHU-6B1` concurrently in Semester 1 directly apply `ML-KEM` and `ML-DSA` algebraic specifications inside `CHU-6B2`'s hardware-software labs.

### Math-to-Metal Traceability Chain

`CHU-6B2` embodies CyberHeaven University's **Math-to-Metal Traceability** down to individual clock cycles, transistor switching currents, and silicon fuse registers:

1. **Abstract Algebra $\to$ Dual-Carry & SIMD Silicon (`CHU-6B1` $\leftrightarrow$ `CHU-6B2`):** Negacyclic NTT butterflies over $R_q = \mathbb{Z}_{3329}[x]/(x^{256}+1)$ and Montgomery reduction (`REDC`) map directly onto x86-64 `AVX2` 16-lane 16-bit vector instructions (`vpmullw`/`vpmulhw`), `ADX` (`adcx`/`adox`) independent carry flags (`CF`/`OF`), and `BMI2` (`mulx`) widening multiplies, achieving both massive throughput and constant-time execution.
2. **Probing Proofs $\to$ CMOS Glitch & Register Transitions (`Silicon Lab`):** Mathematical `SNI` security proofs in the abstract $t$-probing model must be bridged to hardware **robust probing** (accounting for combinational logic glitches and register bit-flip transitions); students verify empirically on ChipWhisperer/FPGA boards why an algebraically valid ISW gadget fails TVLA (`|t| > 4.5`) if two shares hit a shared register bus on consecutive cycles.
3. **Timing Margin Physics $\to$ Platform Root-of-Trust Defense (`CHU-6C1` Cross-Track Link):** Intel's Tunable Replica Circuit (TRC) demonstrates that voltage droop, clock glitching, and thermal stress converge onto a single physical observable—CMOS setup/hold propagation delay. Students calibrate synthetic FPGA delay-line monitors mirroring Intel's delay-code tuning (`84 -> 92` guardband elimination) and Riscure's glitch-scan classification (`normal`, `crash`, `undetected fault`, `TRC-caught`).
4. **Side-Channel Certification $\to$ Post-Quantum Migration Governance (`CHU-6B6`):** Real-world deployment of FIPS 203/204/205 and HQC inside European financial HSMs and sovereign cloud hardware requires FIPS 140-3 Level 3/4 and EUCC Substantial/High side-channel assurance; `CHU-6B2` produces the empirical TVLA/fault-test evidence referenced during migration compliance audits in `CHU-6B6`.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B2` integrates two hours of formal leakage/hardware lectures with three hours of intensive Foundry and Silicon Lab engineering each week:

| Week | Module Topic & Theoretical Foundation | Foundry / Silicon Lab Engineering Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Formal Constant-Time Security Model: Program-Counter & Memory-Access Non-Interference, Microarchitectural Leakage Taxonomy | Audit synthetic C, Rust, and managed-runtime (`.NET`/JVM GC pinning) crypto snippets; catalog dead-store zeroization stripping via `objdump` | Assembly Studio 1 (Compiler Leakage Audit) |
| 2 | Compiler Adversaries & **KyberSlash**: Variable-Time Division (`div`/`udiv`), Branch Re-Introduction, Speculative Execution & Data-Independent Timing (`DIT`/`DOITM`) | Reproduce KyberSlash-class `udiv` leakage in an isolated synthetic Foundry harness; replace division with verified Barrett multiply-shift constants | Lab Milestone 1 (Division-Free `ML-KEM` Core) |
| 3 | High-Speed Constant-Time x86-64 Engineering: `RIP`-Relative PIE, **`ADX` (`adcx`/`adox`)**, **`BMI1`/`BMI2`** & **`AVX2`** Cryptographic Pipelines | Implement branchless 256-bit Montgomery multiplication (`adcx`/`adox`/`mulx`) and `AVX2` vectorized `ML-KEM` NTT butterfly without lookup tables | Assembly Studio 2 (`ADX`/`AVX2` Benchmarks) |
| 4 | Statistical Timing Verification (`dudect`): Welch's $t$-Test, Trace Cropping, Outlier Handling, Sample-Size Power & False-Negative Traps | Run 1M-trace `dudect` campaigns in isolated core-pinned Foundry nodes; engineer intentional `1`-cycle secret branch to calibrate detection floor | TVLA/Timing Studio 1 (`dudect` Calibration) |
| 5 | Formally Verified Constant-Time Compilation: **`Jasmin`**, `ct-verif`, `Binsec/Rel` & Speculative Constant-Time (`Spectre-v1`) | Write and formally verify a constant-time Poly1305/ChaCha20 or `ML-KEM` NTT kernel in `Jasmin`, checking both functional equivalence and CT safety | Verification Studio 1 (`Jasmin` CT Proof) |
| 6 | Physical Side-Channel Physics: CMOS Dynamic Power Consumption, Hamming Weight / Distance Leakage Models & EM Emanations | Set up Silicon Lab ChipWhisperer + oscilloscope acquisition pipeline; capture synchronized power traces for unhardened software AES & `ML-KEM` | Silicon Studio 1 (Trace Acquisition & Alignment) |
| 7 | Attacking Unhardened Silicon: Simple Power Analysis (SPA), Differential Power Analysis (DPA), Correlation Power Analysis (CPA) & Template Attacks | Execute CPA key recovery on synthetic ChipWhisperer AES target and single-trace template recovery on unmasked `ML-KEM` message decoding | Lab Milestone 2 (Unhardened CPA/Template Report) |
| 8 | **Test Vector Leakage Assessment (TVLA):** Fixed-vs.-Random Non-Specific $t$-Tests (ISO/IEC 17825), First- and Higher-Order Statistical Moments | Build automated first- and second-order TVLA pipeline (`|t| < 4.5` threshold across 100k traces); diagnose clock-jitter and alignment artifacts | Mid-Term Air-Gapped Leakage Exam (Formative) |
| 9 | Provable Masking Theory: Ishai-Sahai-Wagner (**ISW**) $t$-Probing Model, Boolean vs. Arithmetic Masking & Freshness Complexity | Implement first-order masked AES S-box (bitsliced ISW) and analyze randomness-consumption versus throughput overhead on ARM Cortex-M4/FPGA | Verification Studio 2 (ISW Probing Proof) |
| 10 | Compositional Masking Security: **Non-Interference (NI)**, **Strong Non-Interference (SNI)**, **PINI** & Automated Verification (`maskVerif`) | Prove composition failure of naive NI gadgets; upgrade gadgets to `SNI` and machine-check probing security using automated verification tooling | Problem Set (SNI Composition & Refresh Gadgets) |
| 11 | Masking Post-Quantum Cryptography: Arithmetic-to-Boolean (`A2B`/`B2A`) Conversions, Masked `ML-KEM` Compression, CBD Sampling & Decapsulation (`Bos et al.`) | Implement first-order masked `ML-KEM` polynomial decoding and centered binomial sampling on embedded Silicon Lab target; inspect TVLA traces | Lab Milestone 3 (Masked `ML-KEM` Hardware Build) |
| 12 | Physical Breakdowns of Theoretical Masking: Hardware Glitches, Register Transitions, Coupling Leakage, Domain-Oriented Masking (DOM) & Shuffling | Demonstrate first-order TVLA failure caused by microarchitectural register-overwrite transition leakage on Cortex-M4/FPGA; fix via share clearing & shuffling | Silicon Studio 2 (Transition-Leakage Mitigation) |
| 13 | Physical Fault-Injection Attacks: Clock/Voltage Glitching, Electromagnetic & Optical Faults (EMFI/LFI), DFA, Safe-Error & `ML-DSA` Fault Key Recovery | Simulate safe-error and loop-skip faults on synthetic Silicon Lab MCU/FPGA targets; prove how skipping one `ML-DSA` rejection/bounds check leaks $\mathbf{s}_1$ | Silicon Studio 3 (Fault Vulnerability Analysis) |
| 14 | Fault-Injection Countermeasures at Scale: Redundant Execution, Infective Computation & **Intel Tunable Replica Circuit (TRC)** HVM Calibration | Implement FPGA digital delay-line glitch monitor + software redundant verification; run guardband sweeps balancing benign voltage droop vs. glitch scans | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **Silicon & Software Leakage Crucible (`Break` & `Defend`):** 72-Hour Side-Channel & Fault Audit on Synthetic Masked Targets | Break four faulted synthetic implementations (KyberSlash regression, transition-leaking masked gadget, uncalibrated TRC guardband, safe-error signature); ship hardened fixes | Crucible Break-and-Defend Engineering Dossier |
| 16 | Formal Leakage-Resilient Cryptography (Dziembowski-Pietrzak / Bounded Retrieval), FIPS 140-3 / EUCC Assurance & Mock Oscilloscope Vivas | Compile EUCC/CRA side-channel evaluation dossier for hardened library; run timed chalkboard + live trace-interpretation mock vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Side-Channel & Leakage-Model Exam and 25-minute individual Chalkboard & Oscilloscope Oral Defence.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6B2` is the **Constant-Time & Masked Silicon Signature Lab**, executed across the **Foundry** (x86-64/Jasmin formal toolchain) and the **Silicon/Photonics & Side-Channel Lab** (ChipWhisperer MCU and Artix-7/Kintex-7 FPGA benches).

### Build

Students engineer a dual-platform, side-channel-hardened cryptographic kernel targeting both server-class CPUs and constrained hardware roots of trust:

1. **Server-Class Constant-Time `ML-KEM` & BigInt Kernel (`Foundry`):** Write a constant-time x86-64 implementation combining `ADX`/`BMI2` branchless multi-limb modular arithmetic and `AVX2` vectorized `ML-KEM-768` NTT, compression, and implicit-rejection decapsulation—plus a **`Jasmin`**-compiled core module verified free of secret-dependent control flow, secret-dependent memory indexing, and hardware division instructions (`div`/`idiv`). Zeroization of all stack/register key intermediates uses compiler-opaque volatile scrubbing verified in final disassembly.
2. **First-Order Masked Embedded `ML-KEM` & Hardware Fault Monitor (`Silicon Lab`):** Implement a first-order Boolean/arithmetic masked `ML-KEM` decapsulation core (incorporating masked `A2B` conversion, masked polynomial comparison, and operation shuffling following Bos et al.) on a ChipWhisperer STM32/ARM Cortex-M4 or open-source RISC-V FPGA softcore, paired with a synthesized digital **Tunable Replica Circuit (TRC)-style delay-line glitch detector** exposing a readable **margin register** and fault-lockdown interrupt line.

### Prove

Students submit formal mathematical and mechanized proofs establishing software and hardware non-interference invariants prior to attack testing:

1. **Mechanized Constant-Time Non-Interference (`Jasmin` / `ct-verif`):** Produce a machine-checked proof (zero proof stubs) demonstrating that every public observable (instruction pointer trace and memory address trace) of the `Foundry` `ML-KEM` NTT and decapsulation kernel is strictly independent of secret key bytes and decrypted message bits.
2. **Strong Non-Interference (`SNI`) Composition Proof:** Prove mathematically that the first-order masked `A2B` and masked ciphertext-comparison gadgets satisfy $t$-SNI (for $t = 1$ probing security, any single internal probe can be simulated without accessing secret inputs, and any single output probe requires at most one input share), and formally verify freshness-randomness bounds to prevent mask-reuse collisions across successive NTT butterflies.
3. **Fault-Detection Coverage & Guardband Model:** Formally model the setup-time slack equation $T_{\text{clk}} - T_{\text{prop}}(V, T) < \Delta_{\text{TRC}}(c_{\text{fuse}})$ for the FPGA delay-line monitor, proving analytically how delay-code calibration $c_{\text{fuse}}$ partitions the `(voltage_droop, glitch_width)` plane into benign operation, caught faults, and residual undetected zones—mirroring Intel's pass-1 to pass-2 HVM calibration refinement (`delay code 84 -> 92`).

### Break

During the **72-hour Silicon & Software Crucible** (Week 15), faculty distribute four isolated, seeded synthetic target artifacts inside air-gapped Foundry and Silicon Lab benches:

1. **Defect 1 — Compiler-Injected KyberSlash Timing Oracle:** A seemingly branchless C/Rust `ML-KEM` message-compression routine compiled with `-O2` emits a variable-time hardware division instruction (`udiv`/`div`). Students detect the timing signal via `dudect` (`|t| > 4.5`), confirm the instruction in `objdump`, and extract secret message/key bits on the synthetic Foundry harness using timing-oracle queries.
2. **Defect 2 — Register-Transition Mask Collapse on Embedded Silicon:** A mathematically sound first-order masked polynomial gadget on the Silicon Lab ARM/FPGA target suffers microarchitectural transition leakage because the compiler schedules share $x_0$ and share $x_1$ into the same architectural register back-to-back (`x_0 \oplus x_1` Hamming-distance switching leak). Students capture 50,000 ChipWhisperer power traces, pinpoint the exact leaky cycle via first-order TVLA (`|t| \gg 4.5`), and recover the synthetic secret coefficient via CPA.
3. **Defect 3 — Over-Generous TRC Glitch Guardband:** The synthetic FPGA delay-line fault monitor uses an uncalibrated loose delay code leaving an exploitable `(glitch_width, offset)` band ("red-X window" analogous to Intel Pass-1 silicon). Using the Silicon Lab's isolated clock/voltage glitcher, students map the response surface (`normal`, `crash`, `undetected fault`, `TRC-caught`) and trigger an undetected loop-counter skip in a synthetic verification routine.
4. **Defect 4 — Safe-Error / Unverified `ML-DSA` Fault Target:** A synthetic signing engine performs no post-signature verification and contains an unhardened rejection-sampling branch. By injecting a controlled synthetic fault into the rejection counter on the isolated Silicon Lab bench, students observe abort-versus-output safe-error behavior and algebraically narrow secret key coordinates.

### Defend

Teams patch all four failure classes across software, assembly, and hardware and pass the automated Foundry + Silicon Lab acceptance gate:

- **Zero-Leakage Software Verification:** Eliminate all variable-time instructions and secret-dependent memory accesses; verify `objdump` hygiene, `Jasmin` CT proof pass, volatile stack scrubbing, and `|t| < 4.5` across `1,000,000` `dudect` traces on isolated cores.
- **Transition-Safe Masking & Shuffling:** Insert explicit register-clearing dummy instructions (`mov rX, #0`) between share loads, isolate share memory lanes, add random Fisher-Yates operation shuffling across polynomial coefficients, and pass first-order fixed-vs.-random **TVLA** (`|t| < 4.5` across `100,000` ChipWhisperer power traces at all sample points).
- **Closed-Loop TRC Calibration & Redundant Signing:** Sweep the FPGA delay-line calibration code under synthetic worst-case benign power-droop stress (checking margin-register headroom for zero false positives) while closing the Riscure-style glitch-scan undetected band, combined with software redundant verify-after-sign and infective error propagation so a single skipped instruction cannot emit a faulty signature.
- **Provenance & Release Integrity:** Package the verified assembly, RTL bitstream constraints, and TVLA verification scripts under **SLSA v1.2 Build L3** build provenance and **SLSA v1.2 Source L4 (Two-party review)** inside the Foundry.

### Litigate

Physical side-channel and fault-injection failures directly affect European hardware certification and product-liability regimes. Each team compiles an **EUCC & CRA Side-Channel Assurance Dossier**:

- **EUCC / FIPS 140-3 Evidence Package:** Structure the empirical TVLA plots, `dudect` statistical logs, `Jasmin` proof certificates, and TRC glitch-scan response matrices into an evaluation package aligned with **EUCC (Common Criteria) Substantial/High** (first adopted EU certification scheme, January 31, 2024) and ISO/IEC 17825 non-invasive testing methodology.
- **EU CRA Art. 14 Hardware-Crypto Vulnerability Briefing:** Draft an Art. 14 (`24h/72h/14d` ENISA SRP / NL MijnNCSC) notification and customer advisory for a KyberSlash-class firmware timing flaw discovered post-shipment in an EU-marketed cryptographic gateway, contrasting patchable software timing fixes against non-patchable ROM/silicon mask-order limitations ahead of the **December 11, 2027** CE-conformity deadline.
- **HVM Calibration Risk Memo:** Present a concise board-level engineering memo quantifying the operational trade-off between TRC false-positive field crashes and physical fault-injection exposure in high-volume European edge devices.

---

## Assessment & Rubric

Grading balances air-gapped theoretical rigor (`Tier 0`) with empirical Silicon Lab and Foundry engineering (`Tier 0/1`). Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Side-Channel & Leakage-Model Exam** | `30%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (CT semantics, ISW/SNI proofs, TVLA statistics, fault models) | `>= 60%` |
| **Constant-Time & Masked Silicon Signature Lab** | `40%` | `Jasmin`/`AVX2` CT kernel + masked `ML-KEM` + FPGA TRC monitor + 72h Crucible breaks + TVLA-clean Defend build + EUCC/CRA dossier | `>= 65%` |
| **Chalkboard & Oscilloscope Oral Defence** | `20%` | 25-minute Tier 0 live interrogation combining chalkboard `SNI`/leakage proofs with real-time diagnosis of an unlabelled TVLA/assembly capture (2 examiners on borderlines; within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly Assembly, TVLA & Formal Verification Studios** | `10%` | Verified weekly Foundry disassembly checks, ChipWhisperer trace labs, and `Jasmin` proof checks | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Constant-Time Code & Formal Proofs** | `Jasmin` CT proof passes with zero stubs; `objdump` clean of `div`/secret branches; `|t| < 4.5` on 1M `dudect` traces; volatile zeroization verified | Clean assembly and `|t| < 4.5` on `dudect`; minor gaps in mechanized proof coverage | Eliminates obvious `if` branches but leaves subtle compiler `div` or lookup-table cache leaks | Fails functional vectors, leaks blatantly in `dudect`, or skips disassembly inspection |
| **Masking Theory & Silicon TVLA** | Airtight `SNI` proofs; masked `ML-KEM` passes 100k-trace first-order TVLA (`|t| < 4.5`) with transition-leakage and shuffling fixes verified | Passes TVLA after fixing primary transition leaks; sound `SNI` intuition with minor proof omission | Implements algebraic masking in C but fails hardware TVLA due to unaddressed register transitions or glitches | Masked implementation functionally broken or exhibits severe first-order TVLA spikes (`|t| > 10`) |
| **Fault Calibration & Crucible Breaks** | Breaks all 4 Crucible targets cleanly; calibrates TRC delay line to zero false positives under stress and zero undetected glitch band | Breaks 3–4 targets and closes primary glitch window with minor margin-register headroom gaps | Breaks 2 targets; struggles to separate timing alignment jitter from genuine fault/TVLA signals | Breaks `< 2` targets or cannot interpret oscilloscope/glitch-scan results |
| **Chalkboard & Scope Oral Defence** | Proves `SNI` live, identifies hidden register-transition or `udiv` leak in an unseen snippet within `< 3 min`, explains TRC & EUCC clearly | Accurately interprets TVLA plots and defends submitted assembly/RTL with occasional prompting | Confuses NI vs. SNI, misinterprets Welch's $t$-test p-values, or hesitates on own `AVX2` code | Cannot explain submitted assembly or Verilog/masking code (integrity escalation) |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Chalkboard & Oscilloscope Oral Defence**, faculty examine each student using 10 structured prompts (and unseen disassembly/TVLA snippets):

1. **Formal Constant-Time Non-Interference vs. Speculative Execution:** *Write the operational semantics definition of cryptographic constant-time security in terms of leakage traces $\mathcal{L}(P, \text{pub}, \text{sec}_1) = \mathcal{L}(P, \text{pub}, \text{sec}_2)$. Why can a program that satisfies sequential constant-time non-interference still leak secrets under speculative execution (`Spectre-v1`), and how does hardware `DIT`/`DOITM` differ from speculative-load hardening?*
   - *Expected Mastery:* Exact trace-equivalence formulation over PC and memory addresses; explains transient mispredicted execution reading out-of-bounds secrets into cache state before rollback; distinguishes data-independent instruction latency (`DIT`/`DOITM`) from speculative control-flow fences (`lfence`/masking).
2. **KyberSlash Root Cause & Barrett Replacement:** *Given a 16-bit secret-derived coefficient $x \in [0, 3328]$ in `ML-KEM` compression computing $\lfloor (2^d \cdot x + q/2) / q \rfloor$, explain why writing `/ 3329` in C/Rust can remain vulnerable even on modern CPUs. Derive exact integer constants $(M, k)$ such that $\lfloor (x \cdot M) / 2^k \rfloor = \lfloor x / 3329 \rfloor$ for all $x$ in range without division.*
   - *Expected Mastery:* Explains early-exit divider hardware microarchitecture; computes $M = \lceil 2^k / 3329 \rceil$ with exact error bound check confirming zero off-by-one rounding across the full input domain.
3. **`ADX` Dual Carry Chains & Constant-Time Multi-Limb Arithmetic:** *How do x86-64 `adcx` and `adox` instructions (paired with `mulx`) eliminate data-dependent branching and serial carry bottlenecks in big-integer Montgomery multiplication?*
   - *Expected Mastery:* Explains independent carry chains using `CF` (`adcx`) and `OF` (`adox`) while `mulx` leaves all arithmetic flags untouched, enabling two interleaved accumulation pipelines with strictly fixed latency.
4. **Statistical Power & Pitfalls of `dudect` and TVLA:** *Welch's $t$-test flags leakage when $|t| > 4.5$. Explain what $|t| = 4.5$ means statistically for a single time point versus across $100,000$ oscilloscope trace samples (multiple-hypothesis testing), and explain why passing a first-order fixed-vs.-random TVLA (`|t| < 4.5`) does NOT prove security against second-order DPA or horizontal single-trace attacks.*
   - *Expected Mastery:* Computes two-sided $p \approx 10^{-5}$ per sample; explains family-wise false-positive inflation across $N$ samples (requiring repeatability across independent acquisitions); explains why first-order TVLA tests only mean differences and misses variance/higher-moment leakage in masked shares and intra-trace horizontal correlation.
5. **Why `NI` Fails Composition While `SNI` Succeeds:** *Construct a small concrete two-gadget example on the board where Gadget A and Gadget B are each $1$-Non-Interferent (`1-NI`), yet their composition leaks a secret bit to a single probe. Then show how upgrading the refresh or multiplication gadget to $1$-Strong Non-Interference (`1-SNI`) restores composability.*
   - *Expected Mastery:* Demonstrates classic $a \cdot a$ or $(x \oplus r) \cdot (x \oplus r)$ without fresh mask refresh where probing the output product exposes correlation across shares; shows `SNI` strictly separates output probe dependencies from internal probes, bounding input share count by $|\mathcal{I}|$ rather than $|\mathcal{I}| + |\mathcal{O}|$.
6. **Hardware Transition Leakage Breaking Software Masking:** *You proved your first-order masked `ML-KEM` gadget `1-SNI` in the abstract probing model, compiled it for an ARM Cortex-M4, and TVLA explodes to $|t| = 28$. Give two concrete microarchitectural root causes (register overwrite and memory-bus/barrel-shifter reuse) and write the exact assembly remediation.*
   - *Expected Mastery:* Explains Hamming-distance leakage $HW(x_0 \oplus x_1) = HW(x)$ when share $x_1$ overwrites $x_0$ in the same register, ALU pipeline latch, or SRAM read bus; specifies zeroing/random-dummy register clearing and share lane separation.
7. **Masking `ML-KEM` Decapsulation & Ciphertext Comparison:** *Why is masking `ML-KEM` decapsulation substantially harder than masking AES? Specifically trace why comparing the re-encrypted ciphertext $c'$ against received ciphertext $c$ (`FO^\perp` check) is a critical side-channel target and how Bos et al. mask polynomial compression and comparison.*
   - *Expected Mastery:* Explains non-linear interaction between arithmetic shares mod $q=3329$ and Boolean/bit-level `SHAKE`/compression operations requiring expensive `A2B`/`B2A` conversions; explains how leaking the comparison result turns implicit rejection back into a plaintext-checking oracle unless comparison itself is masked/randomized.
8. **Intel Tunable Replica Circuit (TRC) Guardband Physics:** *Explain why a single digital Tunable Replica Circuit detects voltage droop, fast-clock glitches, and thermal stress simultaneously without analog voltage comparators. Using Intel's HVM calibration example (delay code 84 vs. 92), trace the exact trade-off between field false positives and undetected glitch bands.*
   - *Expected Mastery:* Connects all three physical perturbations to CMOS propagation-delay increases causing setup-time violations in the tunable delay path; explains static worst-case droop stress + margin-register checking to avoid field crashes while tightening delay codes to eliminate Riscure "red-X" undetected windows.
9. **Safe-Error & Abort-Loop Fault Attacks on `ML-DSA`:** *Suppose an adversary injects a single clock glitch during `ML-DSA` signing inside the rejection-sampling loop or the `HighBits` hint computation. Explain how observing whether a signature is emitted or aborted (or comparing one faulted signature against an unfaulted one) compromises signing keys, and specify a dual hardware-software defense.*
   - *Expected Mastery:* Explains safe-error leakage (fault changes behavior only when a secret-dependent condition holds) and loop-skip bypass of rejection checks; specifies TRC hardware glitch detection paired with deterministic hedged redundancy (verify-after-sign and infective masking).
10. **Live Disassembly & Trace Triage:** *Examiner presents a 12-line x86-64/ARM assembly block and a 2-panel TVLA trace plot from an unseen synthetic implementation: "Identify the exact instruction violating constant-time semantics or register-transition isolation, explain why the compiler emitted it, and patch it on the board without breaking functional correctness."*
    - *Expected Mastery:* Immediate identification of `div`/`udiv`, secret-indexed memory load, dead-store-eliminated zeroization, or back-to-back share register reuse, proving authentic personal engineering mastery.

---

## AI Policy

`CHU-6B2` enforces **Tier 0/1 Bimodal Governance**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Mandatory for the written Side-Channel & Leakage-Model Exam (held in RF-shielded Tier 0 halls), the Chalkboard & Oscilloscope Oral Defence, and manual disassembly / `SNI` security proofs. Because frontier models frequently hallucinate subtle compiler flags, overlook register-transition microarchitectural hazards, and achieve only `13.82%` `pass@1` on formal `ProofGen` (`6.76%` end-to-end across `1,006` problems in **VeriContest** v2, John Berberian, Zichen Xie et al., `arXiv:2605.08553`), students must independently master assembly auditing and probing proofs.
- **Tier 1 (Audited Force-Multiplier):** Permitted in the Foundry and Silicon Lab for automating oscilloscope trace preprocessing scripts, plotting multi-order TVLA confidence bands, scaffolding `dudect` harnesses, and assisting with boilerplate `Jasmin`/Rust test vectors. All Tier 1 assistance requires signed Git commits, full prompt/agent audit logs, and direct human verification of every security-critical instruction and hardware constraint.
- **EU AI Act Compliance:** Zero automated AI grading or emotion-recognition proctoring is used (**EU AI Act Art. 5**). Any optional formative code-linting assistant adheres to **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** **Art. 50** upfront disclosure (active August 2, 2026), human-only summative grading, and **Annex III** conformity timelines (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B2` operates under rigorous physical, electrical, and legal safeguards:

- **Isolated Synthetic Silicon & Foundry Targets Only:** Every timing, CPA, TVLA, and clock/voltage glitch experiment runs strictly against CHU-owned synthetic ChipWhisperer MCUs, student-synthesized FPGA bitstreams, and air-gapped Foundry nodes inside the physically access-controlled **Silicon/Photonics & Side-Channel Lab**. Commercial HSMs, third-party smartcards, consumer payment silicon, and external networked endpoints are strictly out of scope.
- **Electrical & Hardware Safety Interlocks:** Voltage and electromagnetic glitch benches operate under current-limited lab supplies, ESD protection, and lab-supervisor safety sign-off; optical/laser fault setups belong strictly to `CHU-6C1` with Class-1 optical interlocks.
- **Dual-Use Export Controls & CVD:** Physical side-channel analysis and fault-injection apparatus touch **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026) and Intangible Technology Transfer rules. All `CHU-6B2` hardware designs and software defenses remain within CHU's Internal Compliance Programme, anchored in fundamental defensive research, the **CHU Adversarial Covenant**, and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** for any implementation bugs uncovered in open-source cryptographic stacks.

---

## Readings & Resources

### Primary Textbooks & Industry Technical Whitepapers
1. **Niels Ferguson, Bruce Schneier, and Tadayoshi Kohno**, *Cryptography Engineering: Design Principles and Practical Applications*, Wiley Publishing, Indianapolis, IN (2010), ISBN 978-0-470-47424-2 — Chapters 1 and 8 (weakest-link cryptographic engineering, compiler dead-store elimination wiping key zeroization, timing/cache hazards, and secret memory hygiene).
2. **Jean-Philippe Aumasson**, *Serious Cryptography: A Practical Introduction to Modern Encryption*, No Starch Press, San Francisco, CA (2018), ISBN 978-1-59327-826-7 — Chapters 1, 4, and 12 (side-channel oracle gaps, table-based AES cache-timing attacks vs. bit-slicing/AES-NI, and constant-time Curve25519 scalar ladders).
3. **Daniel Kusswurm**, *Modern X86 Assembly Language Programming: Covers x86 64-bit, AVX, AVX2, and AVX-512* (2nd ed.), Apress / Springer Nature, New York, NY (2018), ISBN 978-1-4842-4062-5, DOI `10.1007/978-1-4842-4063-2` — Chapters 1, 2, 8 (Table 8-5), and 11 (`RIP`-relative addressing, `ADX` `adcx`/`adox` dual carry chains, `BMI1`/`BMI2` branchless bit operations, and `AVX2`/`AVX-512` SIMD vector pipelines).
4. **Intel Corporation**, *Fault-Injection Countermeasures, Deployed at Scale* [Technical White Paper], Intel Corporation, Santa Clara, CA (August 2022) — Digital Tunable Replica Circuit (TRC) architecture in CSME/PCH, High-Volume Manufacturing (HVM) delay-code calibration (`84 -> 92`), static droop margin-register validation, and independent **Riscure** glitch-scan verification.
5. **Marius Iulian Mihailescu and Stefania Loredana Nita**, *Pro Cryptography and Cryptanalysis: Creating Advanced Algorithms with C# and .NET*, Apress / Springer Nature, New York, NY (2021), ISBN 978-1-4842-6366-2, DOI `10.1007/978-1-4842-6367-9` — Chapters 5, 8, and 10 (contrasting managed-runtime cryptographic providers and garbage-collected memory-pinning hazards against bare-metal constant-time systems code).
6. **Stefan Mangard, Elisabeth Oswald, and Thomas Popp**, *Power Analysis Attacks: Revealing the Secrets of Smart Cards*, Springer (2007), ISBN `978-0-387-30857-9`.

### Seminal Peer-Reviewed Research Papers & Standards
7. **Daniel J. Bernstein, Karthikeyan Bhargavan, Shivam Bhasin, Anupam Chattopadhyay, Tee Kiah Chia, Matthias J. Kannwischer, Franziskus Kiefer, Thales B. Paiva, Prasanna Ravi, and Goutam Tamvada**, *KyberSlash: Exploiting Secret-Dependent Division Timings in Kyber Implementations*, IACR Transactions on Cryptographic Hardware and Embedded Systems (TCHES), 2025, Issue 2, pp. 209–234 (CHES 2025 Best Paper Award; preprint June 2024) — [https://kyberslash.cr.yp.to/](https://kyberslash.cr.yp.to/).
8. **Oscar Reparaz, Josep Balasch, and Ingrid Verbauwhede**, *Dude, Is My Code Constant Time?* (`dudect`), Proceedings of the Design, Automation & Test in Europe Conference & Exhibition (DATE 2017), pp. 1697–1702.
9. **Gilbert Goodwill, Benjamin Jun, Josh Jaffe, and Pankaj Rohatgi**, *A Testing Methodology for Side-Channel Resistance Validation* (TVLA), NIST Non-Invasive Attack Testing Workshop (2011) — [https://csrc.nist.gov/csrc/media/events/non-invasive-attack-testing-workshop/documents/08_goodwill.pdf](https://csrc.nist.gov/csrc/media/events/non-invasive-attack-testing-workshop/documents/08_goodwill.pdf).
10. **José Bacelar Almeida, Manuel Barbosa, Gilles Barthe, Arthur Blot, Benjamin Grégoire, Vincent Laporte, Tiago Oliveira, Hugo Pacheco, Benedikt Schmidt, and Pierre-Yves Strub**, *Jasmin: High-Assurance and High-Speed Cryptography*, Proceedings of the 2017 ACM SIGSAC Conference on Computer and Communications Security (CCS '17), pp. 1807–1823.
11. **Yuval Ishai, Amit Sahai, and David Wagner**, *Private Circuits: Securing Hardware against Probing Attacks* (`ISW`), Advances in Cryptology – CRYPTO 2003, LNCS 2729, pp. 463–481.
12. **Gilles Barthe, Sonia Belaïd, François Dupressoir, Pierre-Alain Fouque, Benjamin Grégoire, Pierre-Yves Strub, and Rébecca Zucchini**, *Strong Non-Interference and Type-Directed Higher-Order Masking* (`SNI`), Proceedings of the 2016 ACM SIGSAC Conference on Computer and Communications Security (CCS '16), pp. 116–129, DOI `10.1145/2976749.2978427`.
13. **Joppe W. Bos, Marc Gourjon, Joost Renes, Tobias Schneider, and Christine van Vredendaal**, *Masking Kyber: First- and Higher-Order Implementations*, IACR Transactions on Cryptographic Hardware and Embedded Systems (TCHES), 2021, Issue 4, pp. 173–214.
14. **Dan Boneh, Richard A. DeMillo, and Richard J. Lipton**, *On the Importance of Checking Cryptographic Protocols for Faults*, EUROCRYPT 1997, LNCS 1233, pp. 37–51.
15. **Eli Biham and Adi Shamir**, *Differential Fault Analysis of Secret Key Cryptosystems*, CRYPTO 1997, LNCS 1294, pp. 513–525.

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6B2` (`volatile_pct: 14`, strictly `<= 18%`, verified `2026-12-29`) consists of live compiler-regression advisories, post-quantum masking benchmarks, and hardware fault-countermeasure updates refreshed annually via Git-versioned Curriculum-CI without altering the NVAO-locked stable ILOs:

- **Compiler & Microarchitectural Regression Watchlist (`2026-12-29`):** Tracks **KyberSlash** (TCHES 2025 Best Paper) variants and ongoing LLVM/GCC backend regressions that re-introduce secret-dependent branches or `udiv` instructions into Rust/C implementations of **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, and round-4 selected **HQC** (`NIST IR 8545`), alongside evolving hardware data-independent timing ISA extensions (`Intel DOITM`, `ARM DIT`, `RISC-V Zkt`).
- **Masked PQC Hardware Benchmarks:** Updates Silicon Lab target implementations with state-of-the-art masked `ML-KEM`, masked `ML-DSA` rejection-sampling, and masked `HQC` decoder benchmarks published at CHES 2025–2026, evaluated under robust-probing formal tools (`maskVerif` / `SILVER` / `PROLEAD`).
- **Hardware Certification & CRA Alignment:** Tracks **EUCC** (adopted January 31, 2024) side-channel evaluation guidance for post-quantum hardware modules alongside active **EU CRA Art. 14** vulnerability disclosure rules (September 11, 2026) and CE conformity (**December 11, 2027**).

---

## Diagrams

### Compiler-to-Silicon Side-Channel & Masking Verification Architecture

```mermaid
flowchart TB
    SRC["Cryptographic Source<br/>(Jasmin / Rust no_std / C17)<br/>ML-KEM, ML-DSA, HQC Kernels"] --> FORMAL["Formal Foundry Checks<br/>Jasmin CT Proof + SNI Probing Check<br/>(Zero Secret Branches / Indices)"]
    SRC --> COMP["Optimizing Compiler<br/>(LLVM / GCC / Jasminc)"]
    COMP --> BIN["Compiled Machine Code<br/>x86-64 ADX/BMI2/AVX2<br/>ARM Cortex-M4 / RISC-V"]
    BIN --> AUDIT["Static & Dynamic Timing Audit<br/>objdump div/branch Scan<br/>dudect 1M-Trace Welch t-Test"]
    BIN --> SIL["Physical Silicon Lab Bench<br/>ChipWhisperer MCU & FPGA<br/>Masked Shares + Shuffling"]
    SIL --> TVLA["Oscilloscope Power/EM Capture<br/>1st & 2nd-Order TVLA (|t| < 4.5)<br/>Transition & Glitch Detection"]
    AUDIT & TVLA -->|"Leak Detected"| FIX["Hardening Feedback<br/>Barrett Multiply-Shift · Volatile Scrub<br/>Register Clearing · SNI Refresh"]
    FIX --> SRC
```

### Digital Tunable Replica Circuit (TRC) & HVM Calibration Feedback Loop

```mermaid
flowchart LR
    subgraph CHIP["Protected Silicon Die (CSME / Root of Trust / FPGA)"]
        RAIL["Supply Rail (Vdd)<br/>& System Clock"] --> DELAY["Tunable Delay Line<br/>(Calibrated Fuse Code c_fuse)"]
        RAIL --> REF["Reference Logic Path"]
        DELAY & REF --> COMP["Setup/Hold Timing<br/>Violation Comparator"]
        COMP --> MARG["Margin Register<br/>& Fault Alarm Latch"]
        MARG --> LOCK["Hardware Security Lockdown<br/>+ Redundant Verify-After-Sign"]
    end

    subgraph CAL["High-Volume Calibration & Attack-Lab Loop"]
        STRESS["Static Worst-Case Droop Stress<br/>Verify Zero Field False Positives<br/>via Margin Register"]
        GLITCH["Riscure-Style Glitch Scan<br/>Map Normal / Crash /<br/>Undetected / TRC-Caught Bands"]
        TUNE["Iterative Delay-Code Refinement<br/>(e.g., Code 84 -> 92 Eliminating<br/>Undetected Glitch Window)"]
    end

    MARG --> STRESS & GLITCH
    STRESS & GLITCH --> TUNE
    TUNE -->|"Updated Fuse Recipe"| DELAY
```

### `CHU-6B2` Five-Phase Hardware/Software Crucible Flow

```mermaid
flowchart LR
    B["1. BUILD (Foundry + Silicon)<br/>AVX2/ADX/Jasmin CT ML-KEM<br/>+ First-Order Masked MCU/FPGA<br/>+ Digital TRC Glitch Monitor"] --> P["2. PROVE<br/>Mechanized CT Non-Interference,<br/>1-SNI Gadget Composition &<br/>TRC Slack Guardband Model"]
    P --> BR["3. BREAK (72h Crucible)<br/>KyberSlash udiv · Register-Transition<br/>TVLA Spike · Loose TRC Band<br/>· Safe-Error Signing Fault"]
    BR --> D["4. DEFEND<br/>dudect & TVLA |t| < 4.5,<br/>Zero-FP/Zero-FN TRC Calibration,<br/>SLSA v1.2 Build L3 / Src L4"]
    D --> L["5. LITIGATE & VIVA<br/>EUCC/ISO 17825 Dossier,<br/>CRA Art. 14 Firmware Advisory,<br/>25-Min Chalkboard & Scope Viva"]
```
