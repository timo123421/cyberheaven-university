---
code: "CHU-6C1"
title: "Microarchitectural & Optical Fault Injection"
program: "msc"
semester: 1
discipline: "MSC-C"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0"
labs:
  - "Silicon"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Silicon Fault Physics & Countermeasure Exam": 30
  "Dual-Domain Fault-Hardening Signature Lab": 40
  "Oscilloscope & RTL Oral Defence": 20
  "Weekly Microarchitectural & Fault-Model Problem Sets": 10
volatile_pct: 14
image: "../../../assets/images/courses/chu-6c1.webp"
last_verified: "2026-12-29"
---

# `CHU-6C1`: Microarchitectural & Optical Fault Injection

![CHU-6C1 Microarchitectural and Optical Fault Injection](../../../assets/images/courses/chu-6c1.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track C) | Semester 1 (Year 1) | `MSC-C` | `5` | `2.5` | `2-3-0` | **Tier 0** (Air-Gapped) | Silicon | `14%` (`<=18%`) |

---

## Overview & 2031 Horizon

Cryptographic proofs, memory-safe programming languages, and hardware-enforced privilege boundaries all share a quiet physical premise: that silicon gates faithfully evaluate the deterministic Boolean transitions defined in their instruction set architecture (ISA). When an adversary violates that physical abstraction—either remotely through microarchitectural contention, speculative execution, and dynamic voltage/frequency scaling (DVFS) side channels, or locally through voltage crowbars, electromagnetic pulses (EMFI), or focused near-infrared photon beams (optical/laser fault injection, LFI)—the deterministic execution model collapses. A single skipped branch instruction defeats secure-boot signature verification; a single flipped bit during modular exponentiation or lattice polynomial arithmetic recovers a root signing key; and a modulated photodiode channel quietly bridges an air-gapped facility.

Graduates entering European semiconductor, defense, confidential-computing, and critical-infrastructure engineering teams in 2029–2031 confront a hardware threat environment where physical fault attacks and software-induced microarchitectural attacks have merged. Historically, optical fault induction—first demonstrated by Skorobogatov and Anderson in 2002 using inexpensive flashlamps to flip SRAM cells—was treated as a smartcard-only concern confined to Common Criteria EAL5+/EUCC High certification laboratories. By 2026, software-triggered voltage and frequency manipulation (Plundervolt/VoltJockey/Hertzbleed classes), speculative transient execution (Spectre, Downfall, Zenbleed), optical air-gap covert channels (LaserShark), and precision backside near-infrared laser rigs threaten embedded roots of trust, post-quantum cryptographic (PQC) accelerators, automotive electronic control units (ECUs), and confidential-computing servers alike. Simultaneously, the EU Cyber Resilience Act (Reg. (EU) 2024/2847; Art. 14 reporting active September 11, 2026, full CE conformity December 11, 2027) and the EUCC Common Criteria scheme (`High` assurance level, VAN.5 resistance to high-attack-potential physical manipulation) make rigorous fault-injection hardening a statutory market-entry gate rather than an optional niche specialty.

`CHU-6C1` is the physical-layer cornerstone of Track C and runs strictly under **Tier 0** air-gapped laboratory discipline inside CyberHeaven University's **Silicon/Photonics & Side-Channel Lab**. Students trace physical faults end to end from semiconductor junction physics and CMOS setup-time violations through register-transfer-level (RTL) datapaths, out-of-order speculative pipelines, and firmware control flow. Rather than teaching ad-hoc glitch recipes, `CHU-6C1` establishes quantitative fault models (instruction skip, bit-set/reset, random-byte corruption, multi-fault spatial correlation), formal red-blue bench characterization, and scalable hardware/software fault countermeasures—including dual-rail logic, redundant instruction encoding, tunable replica circuits (TRCs), and control-flow integrity (CFI) state machines—evaluated against both physical bench injection and microarchitectural contention on open-source RISC-V / FPGA silicon targets.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6C1` (`>= 86%` of syllabus content) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (Semiconductor & Optical Fault Physics):** Derive the physical mechanisms by which transient power-rail droop (voltage glitching), clock-period compression, inductive eddy currents (EMFI), and photoelectric carrier generation in reverse-biased p-n junctions (optical/LFI at visible and near-infrared wavelengths) violate CMOS setup/hold timing margins and induce deterministic or stochastic bit flips, framing threats systematically across the **Bits-vs-Atoms matrix** and **five-tier hardware attack taxonomy** (software-on-hardware, PCB-level, logical/debug, noninvasive SCA/FI, and chip-invasive decapsulation/LFI/FIB).
2. **ILO-2 (Microarchitectural & Transient-Execution Side Channels):** Analyze modern out-of-order superscalar pipelines, branch target buffers, store-to-load forwarding, cache-set eviction, vector gather units, and DVFS power/frequency throttling to formally model covert and side-channel leakage paths across architectural isolation domains.
3. **ILO-3 (Algebraic & Control-Flow Fault Modeling):** Formalize Differential Fault Analysis (DFA), Safe-Error attacks, ineffective-fault analysis, and control-flow hijack fault models against symmetric ciphers (AES), public-key schemes (RSA-CRT, EdDSA), post-quantum lattice modules (ML-KEM / ML-DSA NTT and rejection loops), and secure-boot state machines.
4. **ILO-4 (Optical Air-Gap & Physical Instrumentation Engineering):** Design repeatable, shielded experimental testbeds using oscilloscopes, precision trigger delays, EM probes, optical sensors, and interlocked laser/LED benches to characterize fault sensitivity maps and evaluate optical covert-channel risks (such as bidirectional LED/photodiode signaling) in air-gapped environments.
5. **ILO-5 (Scalable Silicon & Firmware Countermeasure Architecture):** Synthesize and verify multi-layer fault countermeasures spanning RTL hardware (lockstep dual-core comparison, error-detecting state encodings, tunable replica timing-violation sensors, active optical/voltage mesh detectors) and firmware (double-glitch-resistant branch hardening, control-flow signature accumulation, infective cryptographic computation) while quantifying area, latency, and power overhead.
6. **ILO-6 (High-Assurance Evaluation, Export Governance & Liability):** Produce an EUCC High / Common Criteria vulnerability-analysis (AVA_VAN) fault-resistance dossier, navigate EU Dual-Use Regulation (EU) 2021/821 intangible technology transfer boundaries for hardware fault research, and articulate statutory CRA Art. 14 vulnerability-handling duties for unpatchable silicon errata.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Silicon Fault Physics Exam + Weekly Problem Sets | Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Dual-Domain Signature Lab (`Break`, `Prove`) + Oral Defence | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-5` | Dual-Domain Signature Lab (`Build`, `Defend`) + RTL/Firmware Audit | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-6` | Dual-Domain Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-500` (Pre-Term Diagnostic Bridge, Pre-Term S0):** Verifies graduate readiness in C/Rust systems memory layouts, computer organization (caches, pipelines, virtual memory), modular arithmetic, and probability/statistical hypothesis testing prior to entering Track C's Tier 0 Silicon Lab.

### Math-to-Metal Traceability Chain

`CHU-6C1` connects physical electronics and statistical signal processing directly to Track C's downstream architecture and verification modules:

1. **CMOS Timing Equations & Carrier Drift $\to$ Fault-Sensitivity Surfaces:** Static timing slack $T_{\text{clk}} \ge t_{\text{cq}} + t_{\text{comb}} + t_{\text{setup}} - t_{\text{skew}}$ maps directly onto empirical voltage/clock/laser glitch parameter sweeps $(V_{\text{drop}}, \Delta t, x, y, E_{\text{pulse}})$, explaining why late-arriving critical-path bits flip reproducibly before shorter register paths.
2. **Statistical Signal Detection $\to$ Side-Channel & Fault Localization:** Welch's $t$-test, Pearson correlation power analysis (CPA), and spatial chi-squared heatmaps translate raw gigasample-per-second oscilloscope traces into exact gate-level vulnerability coordinates inside open-source FPGA softcores.
3. **Fault-Model Invariants $\to$ Confidential Computing & Space Systems (`CHU-6C3`, `CHU-6C6`):** Physical glitch and microarchitectural leakage models mastered in `CHU-6C1` serve as direct formal prerequisites for evaluating CPU/GPU confidential-computing trust boundaries (`CHU-6C3`: SEV-SNP/TDX outside-in fault classes such as CacheWarp, Mior, and Skyfall) and radiation-plus-adversarial single-event upset (SEU) hardening in orbital 6G payloads (`CHU-6C6`).
4. **Hardware Hardening $\to$ Verified Silicon & Constant-Time PQC (`CHU-6B2`, `CHU-6D3`):** RTL fault detectors and redundant state encodings link directly to Track B's masked post-quantum hardware (`CHU-6B2`) and Track D's formal hardware/TEE verification (`CHU-6D3`).

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, `~8.75 h/wk` across 16 teaching weeks), `CHU-6C1` progresses systematically from microarchitectural foundations through physical fault physics, optical injection, and scalable silicon/firmware hardening:

| Week | Module Topic & Physical/Microarchitectural Theory | Silicon Lab Studio & Experimental Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Silicon Threat Taxonomy, CMOS Switching Physics, Setup/Hold Timing Margins & Attack-Potential Rating (AVA_VAN) | Silicon Lab safety certification (ESD, Class-1 interlocked laser enclosure protocol); baseline open-source RISC-V FPGA synthesis | Lab Safety Clearance + Problem Set 1 |
| 2 | Modern Out-of-Order Microarchitecture: Pipelines, ROB, Speculation Windows, Cache Hierarchies & Memory Disambiguation | Characterize cache-set associativity, branch-predictor latency, and microarchitectural contention on synthetic lab workstation | Problem Set 2 (Pipeline Leakage Model) |
| 3 | Transient Execution Classes: Spectre (PHT/BTB/RSB), Meltdown, MDS, Vector Gather (Downfall) & Register-File Leakage (Zenbleed) | Reproduce conceptual synthetic transient-execution covert channel on isolated unmitigated lab VM; evaluate LFENCE/retpoline/IBRS costs | Studio Checkpoint 1 (Transient Audit) |
| 4 | Power, Thermal & Frequency Side Channels: DVFS Throttling (Hertzbleed Class), Software Power Telemetry & Undervolting | Measure instruction-dependent frequency scaling and software-observable power deltas on isolated lab target; model mitigation bounds | Problem Set 3 (DVFS Signal-to-Noise) |
| 5 | Embedded Hardware Interfaces & Physical Threat Surface: 5-Layer Boot Chain (ROM/Bootloader/TEE/Peripherals/OS), UART/SPI/I2C, JTAG/SWD Disablement Ladder & OTP Fuses | Audit synthetic FPGA SoC boot ROM and debug-port lifecycle states (comparing open, SW-disabled, password, cryptographic challenge-response, and eFuse controls) | Studio Checkpoint 2 (Boot-Chain Map) |
| 6 | Power Analysis Refresher & Trigger Synchronization: SPA, CPA, TVLA Welch's $t$-Test & Jitter-Free Glitch Alignment | Capture synchronized power traces of FPGA AES/EdDSA/ML-KEM cores; build pattern-matched trigger module in SystemVerilog | Problem Set 4 (TVLA & Trigger Jitter) |
| 7 | Voltage & Clock Fault Injection Mechanics: Crowbar MOSFET Circuits, Decoupling Capacitor Removal & Delay/Width Sweeps | Execute controlled voltage/clock fault sweeps on synthetic unprotected RISC-V boot-verify loop on FPGA target; map fault space | Signature Lab Milestone 1 (Baseline FI) |
| 8 | Electromagnetic Fault Injection (EMFI): Near-Field Loop Probes, Faraday Induction, Spatial X-Y Scanning & Package Penetration | Perform X-Y spatial EMFI sensitivity scan over synthetic FPGA board inside shielded bench; compare EM vs. VCC fault signatures | Mid-Term Tier 0 Analytic Checkpoint |
| 9 | Optical & Laser Fault Injection (LFI) Physics: Photoelectric Effect, Frontside vs. Backside NIR (1064 nm), Spot Size & Multi-Spot Faults | Conduct interlocked Class-1 optical stimulation on open-die educational test chip / synthetic optical fault simulator; map sensitive regions | Problem Set 5 (Optical Carrier Physics) |
| 10 | Optical Air-Gap Covert Channels & Physical Facility Containment: Photodiode/LED Bidirectional Signaling (LaserShark Model) | Measure optical modulation bandwidth across simulated air-gap boundary; engineer optical-baffle & telemetry-filter mitigations | Studio Checkpoint 3 (Air-Gap Containment) |
| 11 | Cryptographic Differential Fault Analysis (DFA), Safe-Error Attacks & Post-Quantum (ML-KEM / ML-DSA) Fault Sensitivity | Formally derive AES round-9 DFA, RSA-CRT Bellcore fault, and ML-DSA signing-loop fault equations; test against synthetic simulator | Problem Set 6 (DFA & PQC Fault Math) |
| 12 | Software-Based Fault Countermeasures at Scale: Double-Glitch Resistance, Multi-Bit Booleans, Control-Flow Signature Checks & Compilers | Implement hardened C/Rust secure-boot verifier with double-glitch-resistant macros; inspect `objdump` for compiler optimization removal | Signature Lab Milestone 2 (SW Hardening) |
| 13 | Silicon-Level Hardware Countermeasures at Scale: Dual-Rail Logic, Lockstep Redundancy, Digital Tunable Replica Circuits (TRCs), HVM Per-Die Fuse Calibration & Margin Registers | Synthesize RTL lockstep watchdog, Hamming-distance FSM encoding, and digital TRC timing-slack canary with tunable delay-code calibration & margin-register readout | Signature Lab Milestone 3 (RTL Sensors) |
| 14 | Active Shields, Optical Detectors, Zeroization State Machines & Countermeasure Composition (Preventing Countermeasure-Induced Side Channels) | Integrate RTL sensors with hardened firmware; verify via TVLA that fault redundancy does not introduce new power/EM leakage | Signature Lab Freeze (`Build` + `Prove`) |
| 15 | **Dual-Domain Silicon Crucible (`Break` & `Defend`):** Peer-Team Voltage/EM/Optical & Microarchitectural Stress Campaign | Swap hardened FPGA SoC bitstreams with peer Break-team inside Silicon Lab; execute 48h fault-injection & mitigation patching cycle | 48-Hour Fault Characterization & Patch Dossier |
| 16 | EUCC High (`AVA_VAN.5`), EU CRA Hardware Errata Liability (`Litigate`), EU 2021/821 Export Screening & Mock Oral Defences | Draft EUCC AVA_VAN fault-resistance claim, CRA Art. 14 silicon advisory, and Dual-Use ICP memo; run practice oscilloscope vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = independent review and bench calibration buffer; Weeks 18–20 = Tier 0 Air-Gapped Silicon Fault Physics Exam and 30-minute individual Oscilloscope & RTL Oral Defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6C1` is the **Dual-Domain Fault-Hardening Lab**, executed strictly inside the air-gapped **HeavenForge Silicon/Photonics & Side-Channel Lab** on open-source FPGA SoC hardware (an Ibex-class RISC-V softcore plus a synthetic cryptographic verification accelerator) and an interlocked Class-1 educational optical test fixture.

### Build

Students construct an end-to-end, synthesizable **Hardware Root-of-Trust Secure-Boot & Signature Engine** in SystemVerilog and bare-metal C/Rust (`no_std`) consisting of four coupled components:

1. **Synthetic Boot-ROM Verifier & Lifecycle FSM:** Implements a multi-stage signature check (verifying a synthetic Ed25519 or didactic ML-DSA image manifest) with sparse Hamming-distance-encoded lifecycle states (`LOCKED`, `VERIFYING`, `AUTHORIZED`, `ALERT_ZEROIZE`) instead of naive `0`/`1` Booleans.
2. **Hardened Software Verification Layer:** Implements double-glitch-resistant comparison loops, randomized execution order, control-flow accumulator checks (`cfi_token` updated across every basic block and validated before commit), and volatile compiler barriers preventing LLVM/GCC dead-store elimination of redundant checks.
3. **RTL Fault-Detection Fabric:** Synthesizes a shadow-pipeline lockstep comparator, a digital **Tunable Replica Circuit (TRC)** canary (modeled on production high-volume manufacturing architectures such as Intel CSME/PCH TRCs, exposing both a tunable per-device delay-code register and a **TRC margin register** for false-positive vs. false-negative guardband calibration under static voltage-droop stress), and an optical-and-voltage alert latching register that enforces the **Protect -> Detect -> Respond** triad via immediate key-register zeroization.
4. **Instrumented Testbench & Trigger Harness:** Builds a deterministic bench harness capturing synchronized oscilloscope waveforms, fault-injection coordinates (delay, pulse width, amplitude, spatial X-Y position), and target response codes (`NORMAL`, `RESET`, `ALERT_DETECTED`, `EXPLOITED_BYPASS`).

### Prove

Before physical fault injection begins, students submit a rigorous analytical and simulation proof package:

1. **Minimum Fault-Multiplicity Bound:** Formally prove over the compiled assembly control-flow graph (CFG) that no single instruction skip (`k = 1`) and no pair of non-adjacent instruction skips (`k = 2`) can transition the boot verifier from `VERIFYING` to `AUTHORIZED` without tripping either the sparse Hamming-distance FSM invariant or the CFI accumulator check.
2. **Static Timing Slack Margin Analysis:** Using FPGA static timing analysis (STA) reports, prove that the synthesized TRC canary path exhibits strictly tighter setup-time margin ($\Delta t_{\text{canary}} < \Delta t_{\text{crit}}$) than the critical functional datapath, establishing the physical envelope in which voltage/clock glitches trigger `ALERT_DETECTED` before silent data corruption occurs.
3. **Fault-Algebra Soundness Proof:** Prove formally how an unprotected single-fault corruption in the didactic signing path enables deterministic key recovery (CRT $\gcd$ extraction or ML-DSA biased-signature equation solving) and prove that dual-execution comparison plus infective state mixing eliminates single-fault leakage.
4. **Non-Interference with Side-Channel Hygiene:** Prove analytically (and verify empirically via TVLA) that redundant check execution does not amplify secret-dependent power consumption beyond the baseline detection threshold (`|t| < 4.5`).

### Break

During Week 15's controlled 48-hour **Silicon Crucible**, each team receives a peer team's compiled FPGA bitstream and firmware binary (loaded onto identical isolated Silicon Lab target boards with zero host network connectivity) and executes a disciplined red-team characterization campaign:

1. **Automated Voltage/Clock & EMFI Parameter Sweeps:** Execute structured grid sweeps across trigger offset, pulse duration, and near-field EM probe coordinates to locate residual fault windows where the target bypasses authentication, emits corrupted cryptographic output without raising `ALERT_DETECTED`, or exhibits silent lockup rather than clean zeroization.
2. **Interlocked Optical Fault & Covert-Channel Evaluation:** Inside the Class-1 interlocked optical fixture (or calibrated synthetic backside-NIR fault simulator for multi-spot scenarios), test whether localized bit flips in the alert-latch register or redundant comparison register defeat software-only countermeasures, and evaluate whether diagnostic LEDs leak internal verification states via an optical photodiode channel (LaserShark-class boundary check).
3. **Microarchitectural Timing/Contention Stress:** Against a companion software-isolated enclave harness on a dedicated lab CPU, measure whether microarchitectural cache or DVFS contention correlates with fault-retry counters or error-handling branches.
4. **Quantitative Fault-Sensitivity Map:** Produce a reproducible heat map and statistical failure rate report comparing baseline unprotected silicon against the peer team's hardened design, explicitly identifying every bypass or unflagged silent fault.

### Defend

Teams ingest the Break-team's empirical fault coordinates and patch both RTL and firmware to close every demonstrated window:

- **Closing Single-Point Alert Latches:** Replace single-register `ALERT_DETECTED` flags with dual-rail complementary alert buses and asynchronous hardware latching so an optical/EM pulse cannot simultaneously suppress the fault sensor and corrupt the branch target.
- **Compiler-Resistant Hardening Verification:** Inspect post-optimization assembly (`objdump`) after every build to prove LLVM/GCC did not hoist, merge, or elide redundant checks; integrate automated CI disassembly assertions into the Foundry build script.
- **Optical & Physical Containment Controls:** Specify opaque epoxy/backside metallization requirements, active mesh shielding, light-sensor interlocks, and disabled optical telemetry indicators to defeat both backside LFI and optical air-gap covert channels.
- **Post-Patch Re-Verification:** Re-run the exact failing Break-team coordinate grid across `>= 10,000` injection attempts per vector, verifying `0` silent bypasses and `>= 99%` deterministic `ALERT_DETECTED` or fail-closed reset transitions.

### Litigate

Physical hardware vulnerabilities cannot be patched silently via over-the-air updates once masks are taped out. Each team authors a **Silicon Assurance, Export & Statutory Liability Dossier** containing:

- **EUCC High (`AVA_VAN.5`) & JIL Attack-Potential Calculation:** Score the residual fault vectors using Common Criteria and Joint Interpretation Library (**JIL**) point dimensions (elapsed time, expertise, TOE knowledge, window of opportunity, equipment), explicitly critiquing JIL's classic blind spot regarding *attack scalability* (where a high one-time discovery cost replays cheaply across millions of fielded units) and justifying whether the hardened SoC meets EUCC High thresholds.
- **EU CRA Art. 14 & Silicon Errata Disclosure Plan:** Draft an incident-handling and customer-advisory protocol addressing an unpatchable ROM/silicon fault erratum discovered post-deployment under EU CRA (Reg. (EU) 2024/2847; Art. 14 active September 11, 2026; CE conformity December 11, 2027), detailing compensating firmware mitigations and hardware recall thresholds.
- **EU Dual-Use Reg. (EU) 2021/821 Screening Memo:** Evaluate whether the team's automated EMFI/LFI characterization scripts, RTL fault-sensor designs, or optical covert-channel measurements trigger Intangible Technology Transfer (ITT) controls under the November 20, 2026 Annex I replacement (Commission Delegated Regulation (EU) 2026/2288) when collaborating with visiting non-EU researchers, explicitly documenting basic-research exemptions and escalation to CHU's Export Compliance Officer.

---

## Assessment & Rubric

`CHU-6C1` enforces strict **Tier 0** independent mastery of hardware physics, oscilloscope diagnostics, and RTL synthesis. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Silicon Fault Physics & Countermeasure Exam** | `30%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (circuit/timing derivations, DFA equations, RTL countermeasure critique; zero AI) | `>= 60%` |
| **Dual-Domain Fault-Hardening Signature Lab** | `40%` | Synthesizable RTL + hardened firmware (`Build`), timing/CFG proofs (`Prove`), 48h peer fault campaign (`Break`), zero-bypass patch (`Defend`), EUCC/CRA/Dual-Use dossier (`Litigate`) | `>= 65%` |
| **Oscilloscope & RTL Oral Defence** | `20%` | 30-minute individual live bench interrogation in Silicon Lab (live trace diagnosis, RTL fault-sensor walkthrough, assembly inspection) | `>= 65%` |
| **Weekly Microarchitectural & Fault-Model Problem Sets** | `10%` | Bi-weekly graded analytical derivations and RTL/simulation verification checks | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Fault Physics & Timing Rigor** | Derives exact CMOS setup/hold slack, photoelectric carrier dynamics, and microarchitectural contention models with quantitative bounds | Correctly applies timing and optical fault models with minor analytical simplifications | Qualitative understanding of glitching but errors in timing slack or fault-model equations | Confuses physical fault mechanisms or relies on trial-and-error without physics |
| **RTL & Firmware Hardening** | Synthesizes clean SystemVerilog TRC/lockstep sensors + double-glitch-resistant firmware; zero silent bypasses across 10k+ sweeps and zero TVLA regression | Implements solid hardware and software countermeasures closing primary bypass windows; minor area/latency inefficiency | Software-only redundancy vulnerable to compiler elision or single-point alert-latch bypass | Unprotected control flow, broken synthesis, or fails to detect single faults |
| **Experimental Bench Rigor** | Synchronized low-jitter triggering, statistically valid sensitivity maps, reproducible parameter logs, strict lab safety compliance | Clean reproducible sweeps covering voltage/EM/optical models with minor noise characterization gaps | Sporadic fault observations without controlled parameter grids or statistical reporting | Unreproducible results, unsafe bench handling, or fabricated traces |
| **Oscilloscope & RTL Oral Defence** | Diagnoses live scope trigger jitter and spots compiler-elided check in `< 2 min`; defends EUCC/CRA/Dual-Use analysis fluently | Explains own RTL, assembly, and waveforms accurately with minimal prompting | Struggles to connect STA slack reports to physical voltage-glitch windows | Cannot explain own RTL or firmware hardening (triggers academic integrity review) |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Oscilloscope & RTL Oral Defence**, examiners examine the student live at a Silicon Lab bench and whiteboard using questions drawn from (and perturbed from) this 10-question bank:

1. **Setup-Time Violation vs. Bit-Flip Polarity:** *Using the static timing inequality $T_{\text{clk}} \ge t_{\text{cq}} + t_{\text{comb}} + t_{\text{setup}} - t_{\text{skew}}$, explain why a brief VCC voltage droop slows combinational gate propagation and causes critical paths to latch stale or reset states while short paths remain unaffected. Why does this make instruction-skip behavior depend sharply on opcode bit positions?*
   - *Expected Mastery:* Derives $t_{\text{comb}} \propto C_L V_{DD} / (V_{DD} - V_{th})^2$, showing increased delay as $V_{DD}$ drops; explains differential path slack causing partial bus corruption or NOP/skip effects.
2. **Backside Near-Infrared Optical Fault Physics:** *Why can a 1064 nm near-infrared laser penetrate the silicon substrate from the backside of a flip-chip package to induce faults without removing top-layer metal interconnects, whereas a 532 nm green laser cannot?*
   - *Expected Mastery:* Compares photon energy $E = hc/\lambda$ against silicon's room-temperature indirect bandgap ($E_g \approx 1.12\text{ eV}$, cutoff $\lambda \approx 1107\text{ nm}$): 1064 nm photons sit near the absorption edge, penetrating hundreds of microns of bulk silicon before generating electron-hole pairs via linear or two-photon absorption near active depletion zones, whereas 532 nm is absorbed within microns at the surface.
3. **Compiler Elision of Software Fault Countermeasures:** *Inspect this redundant C check (`if (auth == OK && auth == OK)`). Explain why `-O2` in LLVM/Clang collapses this into a single branch instruction, and write a verified double-glitch-resistant alternative using sparse Hamming-distance constants and opaque barriers.*
   - *Expected Mastery:* Explains dead-code elimination / common subexpression elimination under the C abstract machine; writes multi-bit high-Hamming-distance constants (e.g., `0xA55A3CC3`), independent re-evaluation, volatile/inline-asm optimization barriers, and post-build `objdump` verification.
4. **Tunable Replica Circuit (TRC) HVM Guardband Calibration:** *Why does a production digital Tunable Replica Circuit (such as Intel's CSME/PCH TRC) outperform separate analog voltage and clock monitors across process nodes, and how do engineers resolve the High-Volume Manufacturing (HVM) false-positive versus false-negative guardband trade-off using per-die delay-code fuses (e.g., shifting delay codes from Pass-1 to Pass-2) and TRC margin registers?*
   - *Expected Mastery:* Explains that digital TRCs unify voltage, clock, and thermal timing-violation detection in smaller, process-portable silicon area; shows that overly tight thresholds trigger field crashes under benign heavy-load voltage droops (audited via static droop stress + margin register), while loose guardbands leave undetected "red X" glitch bands caught during external fault-injection scans (e.g., Riscure-style characterization).
5. **Single-Point Alert Latch Bypass (Double-Fault Model):** *Suppose your firmware checks a signature twice and your RTL includes a lockstep comparator driving a single 1-bit `alert_o` wire. Show how a spatial dual-spot laser fault or synchronized VCC+EM fault defeats this architecture, and redesign the alert fabric.*
   - *Expected Mastery:* Identifies single-bit `alert_o` suppression as a single point of failure; specifies dual-rail complementary encoding (`2'b01` normal, `2'b10` alert, `2'b00`/`2'b11` immediate hardware fault), spatially separated latches, and fail-closed default authorization.
6. **Microarchitectural DVFS Side Channels (Hertzbleed Class):** *Why does a mathematically constant-time cryptographic implementation—zero secret-dependent branches and zero secret-dependent memory accesses—still leak secret bits through wall-clock timing on modern CPUs with power-capped DVFS?*
   - *Expected Mastery:* Explains Hamming-weight / Hamming-distance switching power differences across data operands triggering CPU power-budget throttling, converting data-dependent power into measurable frequency and execution-time differences.
7. **Post-Quantum Lattice Fault Injection vs. Classical RSA-CRT:** *Contrast a Bellcore CRT fault against RSA with a fault injected into the rejection-sampling loop or NTT butterfly of FIPS 204 ML-DSA. Why is skipping a rejection check in lattice signatures catastrophic for long-term signing-key confidentiality?*
   - *Expected Mastery:* Explains that ML-DSA rejection sampling hides the dependence of signature vector $\mathbf{z} = \mathbf{y} + c\mathbf{s}_1$ on secret $\mathbf{s}_1$; bypassing rejection leaks statistical boundary correlations of $c\mathbf{s}_1$ across faulted signatures, enabling linear-algebraic or lattice key recovery.
8. **Optical Air-Gap Covert Channels (LaserShark Threat Model):** *In an air-gapped Tier 0 hall or hardware enclave facility, how can commodity status LEDs act simultaneously as optical transmitters and photosensitive receivers without hardware modification, and what physical and architectural controls eliminate this channel?*
   - *Expected Mastery:* Explains reverse-biased LED photodiode behavior enabling bidirectional optical signaling across meters of line-of-sight; specifies opaque physical enclosures, removal/disabling of outward-facing status LEDs, windowless or IR-filtered baffles, and kernel/firmware telemetry suppression.
9. **Countermeasure-Induced Side-Channel Regression:** *Your team adds masked dual-rail redundancy and randomized dummy loops to resist EMFI. During TVLA verification, the Welch $t$-statistic jumps from `|t| = 2.1` to `|t| = 14.8`. Diagnose how fault countermeasures can inadvertently create power side channels.*
   - *Expected Mastery:* Explains glitch propagation between coupled rails, early-evaluation timing differences in dual-rail logic, or deterministic error-branch power spikes leaking secret intermediate state; explains why fault and side-channel testing must be co-verified.
10. **Live Oscilloscope & Bitstream Diagnosis:** *Examiner presents a live oscilloscope capture from the student's Silicon Lab rig showing a `12 ns` trigger-to-glitch jitter spread and a single-cycle `V_DD` undershoot ringing into the next clock edge. Diagnose the root cause of the jitter and explain how the student's RTL fault sensor should respond.*
    - *Expected Mastery:* Identifies clock-domain unsynchronized trigger capture or switching-regulator ringing; recommends synchronous target-clock trigger alignment, damped low-inductance injection paths, and fail-closed RTL watchdog zeroization.

---

## AI Policy

`CHU-6C1` is strictly designated **Tier 0 (Air-Gapped Mastery — Zero AI Assistance)** across all examinations, Silicon Lab RTL synthesis, firmware hardening, bench characterization, and oral defenses:

- **Rationale:** Physical fault-injection engineering requires direct, unmediated command of timing waveforms, assembly control-flow graphs, and hardware safety interlocks. Relying on LLM-generated HDL or C hardening macros routinely introduces silent synthesis bugs, compiler-elided checks, or non-constant-time regressions (consistent with VeriContest v2 findings, `arXiv:2605.08553v2`, 1,006 problems, where the strongest evaluated model GPT-5.5 `pass@1` drops from `97.51%` CodeGen to `57.16%` SpecGen, `13.82%` ProofGen, and `6.76%` end-to-end).
- **Physical Enforcement:** All exams and graded Silicon Lab checkpoints operate on air-gapped local workstations inside RF-shielded bays (eliminating external network access and hidden AI-wearable audio assistance) provisioned exclusively with offline vendor datasheets, open-source EDA/FPGA synthesis toolchains, `objdump`, and oscilloscope capture software.
- **EU AI Act Compliance:** Zero automated AI grading or emotion-recognition proctoring is permitted (**EU AI Act Reg. (EU) 2024/1689 Art. 5** prohibition in education). All summative assessments and viva determinations are conducted exclusively by human faculty, aligned with **Digital Omnibus Reg. (EU) 2026/1744** timelines (`2 Dec 2027` Annex III, `2 Aug 2028` Annex I) and **Art. 50** transparency rules (active `2 Aug 2026`).

---

## Safety & Dual-Use Scope

`CHU-6C1` deals directly with physical hardware-attack instrumentation and therefore enforces CyberHeaven University's strictest dual-use and laboratory safety perimeter:

- **Physical & Laser Safety Interlocks:** All optical stimulation experiments operate exclusively inside Class-1 light-tight interlocked enclosures with automatic beam shutter cutoffs, laser safety officer (LSO) sign-off, and mandatory personal protective eyewear protocols. No open-beam Class 3B/4 operation is permitted in student coursework.
- **Synthetic Open-Source Targets Only:** All voltage, clock, EMFI, optical, and microarchitectural break campaigns target exclusively CHU-owned open-source FPGA softcores (Ibex/RISC-V) and intentionally unprotected educational test dies inside the air-gapped Silicon Lab. Commercial smartcards, proprietary production HSMs, third-party consumer silicon, or live infrastructure are strictly out of scope.
- **Defender-Framed Hardware Assurance:** Fault-injection sweeps serve strictly to verify, stress-test, and improve silicon and firmware countermeasures (EUCC High / CRA resilience). No automated exploit kits targeting commercial hardware products are developed or distributed.
- **EU Dual-Use Export Governance:** Hardware fault-injection apparatus, custom optical/EM probing scripts, and cryptographic-analysis tools are screened under CyberHeaven University's Internal Compliance Programme pursuant to **EU Dual-Use Regulation (EU) 2021/821** (incorporating the November 20, 2026 Annex I replacement via **Commission Delegated Regulation (EU) 2026/2288**) covering Intangible Technology Transfers (ITT) for visiting researchers, alongside the **CHU Adversarial Covenant** and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** for any incidental open-source toolchain findings.

---

## Readings & Resources

### Core Textbooks & Industry Technical Guidance
1. **Jasper van Woudenberg and Colin O'Flynn**, *The Hardware Hacking Handbook: Breaking Embedded Security with Hardware Attacks* (No Starch Press, 2022) — Definitive engineering reference on embedded threat modeling, power analysis (SPA/DPA/CPA), and voltage/EM/optical fault injection bench methodology.
2. **Jim Ledin**, *Modern Computer Architecture and Organization* (2nd ed., Packt Publishing, 2022) — Architectural foundations spanning RISC-V/ARM/x86 pipelines, cache hierarchies, speculative execution, and accelerator datapaths.
3. **Jean-Georges Valle**, *Practical Hardware Pentesting* (Packt Publishing, 2021) — Conceptual reference on embedded debug interfaces (UART, SPI, I2C, JTAG/SWD), physical bus inspection, and defensive board-level hardening.
4. **Daniel Nemiroff and Carlos Tokunaga (Intel Corporation)**, *Fault-Injection Countermeasures, Deployed at Scale* (Intel Corporation Technical White Paper, Santa Clara, CA, August 2022; IEEE Physical Assurance and Inspection of Electronics (PAINE) 2024, DOI `10.1109/PAINE62042.2024.10792790`) — Production-scale digital Tunable Replica Circuit (TRC) architecture in Intel CSME/PCH, HVM per-die fuse calibration, margin-register false-positive verification, and independent Riscure fault-injection validation — [https://www.intel.com/](https://www.intel.com/).
5. **Marc Witteman (Riscure / Keysight)**, *Fault Mitigation Patterns* (Technical Whitepaper, Keysight / Riscure) and **Jeremy Boone and Sultan Qasim Khan (NCC Group)**, *Software-Based Fault Injection Countermeasures (Parts 1–3)* (NCC Group Research Technical Series) — Structured software fault mitigation patterns (Resist, Recover, Respond), double-glitch-resistant C programming, compiler-barrier hygiene, and build-time scaling — [https://www.keysight.com/](https://www.keysight.com/) and [https://www.nccgroup.com/](https://www.nccgroup.com/).

### Seminal Peer-Reviewed Papers & Standards
6. **Sergei P. Skorobogatov and Ross J. Anderson**, *Optical Fault Induction Attacks*, CHES 2002 (LNCS 2523, Springer, 2002, pp. 2–12; DOI `10.1007/3-540-36400-5_2`) — Foundational demonstration of photoelectric bit flips in CMOS SRAM and microcontroller logic.
7. **Alessandro Barenghi, Luca Breveglieri, Israel Koren, and David Naccache**, *Fault Injection Attacks on Cryptographic Devices: Theory, Practice, and Countermeasures*, Proceedings of the IEEE, Vol. 100, No. 11 (2012), pp. 3056–3076 (DOI `10.1109/JPROC.2012.2188769`) — Canonical taxonomy of physical fault models, DFA mathematics, and hardware/software countermeasures.
8. **Paul Kocher, Jann Horn, Anders Fogh, Daniel Genkin, Daniel Gruss, Werner Haas, Mike Hamburg, Moritz Lipp, Stefan Mangard, Thomas Prescher, Michael Schwarz, and Yuval Yarom**, *Spectre Attacks: Exploiting Speculative Execution*, IEEE Symposium on Security and Privacy (S&P 2019), pp. 1–19 — Foundational microarchitectural transient-execution attack model.
9. **Yingchen Wang, Riccardo Paccagnella, Elizabeth Tang He, Hovav Shacham, Christopher W. Fletcher, and David Kohlbrenner**, *Hertzbleed: Turning Power Side-Channel Attacks Into Remote Timing Attacks on x86*, USENIX Security Symposium 2022 — Demonstrates DVFS power-to-frequency leakage breaking constant-time software assumptions.
10. **Daniel Moghimi**, *Downfall: Exploiting Speculative Data Gathering*, USENIX Security Symposium 2023 — Transient execution leakage across SIMD gather instructions and microcode mitigations — [https://www.usenix.org/conference/usenixsecurity23/presentation/moghimi](https://www.usenix.org/conference/usenixsecurity23/presentation/moghimi).
11. **Niclas Kühnapfel, Stefan Preußler, Maximilian Noppel, Thomas Schneider, Konrad Rieck, and Christian Wressnegger**, *LaserShark: Establishing Fast, Bidirectional Communication into Air-Gapped Systems*, ACSAC 2021, pp. 796–811, DOI `10.1145/3485832.3485911` — Empirical optical covert-channel analysis using commodity LEDs and photodiodes across air-gapped perimeters.
12. **ENISA / European Commission**, *EUCC — European Cybersecurity Certification Scheme on Common Criteria* (Commission Implementing Regulation (EU) 2024/482, January 31, 2024; two assurance levels: `Substantial` for `AVA_VAN.1–2`, `High` for `AVA_VAN.3–5`, with `AVA_VAN.5` denoting resistance to high attack potential such as physical fault manipulation) — [https://certification.enisa.europa.eu/](https://certification.enisa.europa.eu/).

---

## Living Syllabus Frontier Layer (`14%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`14%`** of `CHU-6C1` (`volatile_pct: 14`, strictly `<= 18%`) tracks rapidly evolving silicon errata, post-quantum hardware fault models, and certification baselines, updated annually via Git-versioned Curriculum-CI as of **`2026-12-29`**:

- **Post-Quantum Accelerator Fault Watchlist (`2026-12-29`):** Week 11 integrates active fault-injection cryptanalysis targeting newly standardized **NIST FIPS 203 (ML-KEM)** and **FIPS 204 (ML-DSA)** implementations (finalized August 13, 2024), specifically rejection-loop skipping, NTT twiddle-factor perturbation, and dual-fault bypasses of masked FPGA accelerators, plus early fault-sensitivity analysis of code-based **HQC** (selected March 11, 2025 under NIST IR 8545).
- **Modern Microarchitectural Errata Refresh:** Weeks 3–4 incorporate recent speculative-execution, register-file, and DVFS leakage disclosures (Downfall, Zenbleed, Hertzbleed, and successor microcode/silicon errata) alongside open-source silicon root-of-trust hardening patterns (OpenTitan Earlgrey / Ibex fault-hardened alert handlers). *(Note: specific vendor lab equipment quotes such as oscilloscopes, ChipWhisperer kits, or MPW shuttle costs remain illustrative planning figures and are never presented as fixed procurement quotes.)*
- **Statutory Certification & Export Watchlist:** Week 16 reflects active **EU CRA Art. 14** vulnerability reporting (live September 11, 2026; CE conformity December 11, 2027), **EUCC High** physical-resistance guidance, and the **November 20, 2026** Annex I replacement of **EU Dual-Use Regulation (EU) 2021/821** via **Commission Delegated Regulation (EU) 2026/2288**.

---

## Diagrams

### Multi-Layer Fault Physics to Silicon Countermeasure Stack

```mermaid
flowchart TB
    subgraph PHYS["Physical & Microarchitectural Fault Vectors"]
        V1["Voltage & Clock Glitching<br/>(Setup/Hold Slack Violation)"]
        V2["EMFI Near-Field Pulse<br/>(Eddy-Current Bit Flip)"]
        V3["Optical / Backside NIR LFI<br/>(Photoelectric Carrier Injection)"]
        V4["Microarchitectural Contention<br/>(Speculation, Cache, DVFS)"]
    end

    subgraph TARGET["Open-Source RISC-V FPGA Root-of-Trust Target"]
        RTL["RTL Datapath & Boot FSM<br/>(Sparse Hamming-Distance States)"]
        CAN["Tunable Replica Circuit (TRC)<br/>& Dual-Rail Alert Mesh"]
        LOCK["Shadow Lockstep Comparator<br/>& Key Zeroization Controller"]
        FW["Hardened Firmware Layer<br/>(Double-Glitch Checks + CFI Token)"]
    end

    subgraph ASSURE["Verification & Statutory Assurance"]
        STA["STA Slack Margin Proof<br/>(t_canary < t_crit)"]
        TVLA["Co-Verified TVLA Check<br/>(|t| < 4.5 No SC Regression)"]
        EUCC["EUCC High (AVA_VAN.5) &<br/>EU CRA Art. 14 Dossier"]
    end

    V1 --> CAN
    V2 --> CAN
    V3 --> CAN
    V4 --> FW
    CAN --> LOCK
    RTL --> LOCK
    FW --> RTL
    LOCK --> STA
    LOCK --> TVLA
    STA --> EUCC
    TVLA --> EUCC
```

### Dual-Domain Fault-Hardening Five-Phase Lab Workflow

```mermaid
flowchart LR
    B["1. BUILD (Tier 0)<br/>SystemVerilog Boot RoT,<br/>TRC Canary, Lockstep &<br/>Double-Glitch Firmware"] --> P["2. PROVE<br/>CFG k<=2 Non-Bypass,<br/>STA Margin Proof &<br/>DFA/TVLA Bounds"]
    P --> BR["3. BREAK (48h Silicon Lab)<br/>Peer Voltage/EM/Interlocked<br/>Optical Sweeps + LaserShark<br/>Air-Gap Boundary Audit"]
    BR --> D["4. DEFEND<br/>Dual-Rail Alert Latches,<br/>objdump Barrier CI &<br/>10k-Sweep Zero-Bypass Check"]
    D --> L["5. LITIGATE & VIVA<br/>EUCC AVA_VAN.5 Claim,<br/>CRA Art. 14 Errata Plan &<br/>30-Min Oscilloscope Viva"]
```
