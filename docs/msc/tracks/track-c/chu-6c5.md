---
code: "CHU-6C5"
title: "Automotive & Avionics Safety-Security Co-Design"
program: "msc"
semester: 2
discipline: "MSC-C"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "OT/ICS"
  - "Silicon"
prerequisites:
  - "CHU-502"
  - "CHU-6C2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
  - "Cybersecurity Researcher"
assessment:
  "Air-Gapped Safety-Security Standards & STPA-Sec Exam": 25
  "Mixed-Criticality Vehicle & IMA Co-Design Signature Lab": 45
  "Certification & Safety-Case Oral Defence": 20
  "Weekly TARA, Bus-Protocol & Co-Design Studios": 10
volatile_pct: 12
image: "../../../assets/images/courses/chu-6c5.webp"
last_verified: "2026-12-29"
---

# `CHU-6C5`: Automotive & Avionics Safety-Security Co-Design

![CHU-6C5 Automotive and Avionics Safety-Security Co-Design](../../../assets/images/courses/chu-6c5.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track C) | Semester 2 (Year 1) | `MSC-C` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Hybrid) | OT/ICS, Silicon | `12%` (`<=18%`) |

---

## Overview & 2031 Horizon

Software-defined vehicles (SDVs), autonomous shuttles, commercial fly-by-wire airliners, and unmanned aerial systems collapse the century-old boundary between **functional safety** (protecting human life from random hardware faults and systematic engineering errors) and **cybersecurity** (protecting control loops from intentional, intelligent adversaries). Historically, safety engineers and security engineers worked in mutually antagonistic silos: safety architectures demanded deterministic bounded execution times, fail-operational redundancy, and certified static software builds, while cybersecurity teams introduced cryptographic verification latency, frequent over-the-air (OTA) patches, key-revocation failure modes, and runtime intrusion blocks. When those two disciplines collide uncoordinated—for example, when an expired security certificate bricks an autonomous braking actuator, when a diagnostic CAN/UDS service bypasses brake-by-wire interlocks (as first exposed experimentally by Koscher et al. in 2010 and Checkoway et al. in 2011), or when a shared multicore processor allows a low-criticality infotainment or cabin-connectivity partition to starve or corrupt a flight-control partition—the result is catastrophic physical risk.

By 2029–2031, harmonized safety-security co-design is no longer an academic elective; it is a mandatory type-approval and airworthiness gate across Europe and global markets. In the automotive domain, **ISO 26262** (Functional Safety, Automotive Safety Integrity Levels `ASIL A–D`, Freedom from Interference) operates directly alongside **ISO/SAE 21434** (Road Vehicles — Cybersecurity Engineering, Threat Analysis and Risk Assessment `TARA`), **UNECE Regulation No. 155** (Cyber Security Management System, `CSMS`), and **UNECE Regulation No. 156** (Software Update Management System, `SUMS`), while the **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** places safety components of vehicles and aircraft under **Annex I** high-risk product conformity by **August 2, 2028**. In civil aviation, **DO-178C** (software), **DO-254** (hardware), and **ARINC 653** (Integrated Modular Avionics time-and-space partitioning) are coupled directly to **RTCA DO-326A / EUROCAE ED-202A** (*Airworthiness Security Process Specification* guarding against Intentional Unauthorized Electronic Interaction, `IUEI`), **DO-356A / ED-203A** (security methods and assurance verification), and **DO-355 / ED-204** (continuing airworthiness security).

`CHU-6C5` unifies automotive and avionics safety-security engineering through systems-theoretic control modeling (**STPA-Sec**, derived from Nancy Leveson's STPA), hardware-enforced mixed-criticality partitioning (building directly on `CHU-6C2` CHERI/CHERIoT compartments and ARINC 653 / hypervisor isolation), authenticated real-time vehicle and avionics buses (**CAN-FD + AUTOSAR SecOC**, **Automotive Ethernet / MACsec**, **ARINC 429 / AFDX**), and **Cyber-Informed Engineering (CIE)** physical fail-operational design. Operating inside CyberHeaven University's air-gapped **OT/ICS & Autonomous Mobility Micro-Twin** (CAN-FD/Automotive Ethernet ECU bench and enclosed HIL avionics/drone test rig) and **Silicon Lab**, students build mixed-criticality controller stacks, construct machine-traceable combined safety-security assurance cases, red-team co-design contradictions, and defend type-approval and airworthiness dossiers.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6C5` (`>= 88%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Unified Safety-Security Co-Design Theory & STPA-Sec):** Formulate joint safety-security hazard models using **STPA-Sec** (identifying Losses, System Hazards, Unsafe Control Actions `UCAs`, and Intentional/Accidental Loss Scenarios), **Semantic Backplane** compositional interface modeling (preventing semantic loss across heterogeneous control/software/security domain models), **tabular formal requirements** (explicitly separating verifiable completeness-checked requirements from executable Simulink/Stateflow design models), weighted connected-subsystem **Adaptive Online (`AO`) adversary graphs**, and **NIST SP 800-82 Rev. 3** safety-system non-interference principles to resolve conflicts between security enforcement (`fail-closed`) and physical safety (`fail-operational` / `fail-safe`).
2. **ILO-2 (Automotive Cybersecurity & Functional Safety Standards):** Conduct end-to-end **ISO/SAE 21434 TARA** (asset identification, damage scenarios, attack-path feasibility, risk treatment) co-engineered with **ISO 26262 HARA / ASIL A–D** decomposition, Freedom from Interference (FFI) partitioning, and **UNECE R155 (CSMS) / R156 (SUMS)** lifecycle evidence.
3. **ILO-3 (Avionics Airworthiness Security & IMA Partitioning):** Architect civil avionics electronics domains integrating **DO-178C / DO-254**, **ARINC 653** deterministic time-and-space partitioning, **RTCA DO-326A / EUROCAE ED-202A** security perimeter definition against IUEI, **DO-356A / ED-203A** Security Assurance Levels (`SAL`), and **DO-355 / ED-204** operational key/patch management.
4. **ILO-4 (Real-Time Mobility Bus Security & Cryptographic Constraints):** Analyze protocol-level vulnerabilities and deterministic latency budgets across **CAN / CAN-FD**, **LIN**, **FlexRay**, **UDS (ISO 14229)** diagnostics, **Automotive Ethernet (SOME/IP, DoIP, MACsec)**, **ARINC 429**, and **AFDX (ARINC 664 Part 7)**, implementing **AUTOSAR SecOC** truncated MAC + freshness-counter authentication and bus-level intrusion detection without violating control-loop worst-case execution time (WCET).
5. **ILO-5 (Hardware-Enforced Mixed-Criticality Isolation & Secure OTA):** Design and verify a mixed-criticality zonal controller / IMA node combining **CHERIoT/hardware compartmentalization (`CHU-6C2`)**, Hardware Security Module (`HSM` / `EVITA`) key isolation, authenticated rollback-resistant OTA updates (Uptane framework), and Cyber-Informed Engineering (CIE) mechanical/analog safety supervisors.
6. **ILO-6 (Certification Evidence, Product Liability & EU Regulatory Synthesis):** Construct a structured Goal Structuring Notation (GSN) joint safety-security assurance case defending type-approval compliance across UNECE R155/R156, EU CRA (for non-exempt embedded mobility components), EU AI Act Annex I embedded safety-component rules, and EASA Part-IS aviation cybersecurity governance.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Standards & STPA-Sec Exam + Weekly Studios | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Mixed-Criticality Signature Lab (`Build`, `Prove`) + Exam | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-5` | Mixed-Criticality Signature Lab (`Break`, `Defend`) + Oral Defence | Cybersecurity Implementer, Cybersecurity Researcher |
| `ILO-6` | Mixed-Criticality Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies formal temporal invariants, assurance-case structuring (GSN), and specification verification discipline applied to proving Freedom from Interference and STPA-Sec control-loop safety properties.
- **`CHU-6C2` (CHERI/CHERIoT Pure-Capability OS Porting, Semester 1):** Supplies hardware-enforced compartmentalization, deterministic fault unwind, and pure-capability Rust/C isolation applied directly to mixed-criticality automotive zonal ECUs and avionics IMA partitions.

### Math-to-Metal Traceability Chain

`CHU-6C5` links control-theoretic stability, real-time scheduling calculus, and truncated cryptographic authentication directly to embedded vehicle and flight-control silicon:

1. **Real-Time Schedulability & Bus Arbitration Math $\to$ AUTOSAR SecOC Frame Budgeting:** Classic CAN 2.0B carries only `64 bits` of payload per frame; adding an `AUTOSAR SecOC` `24-bit` truncated CMAC + `8-bit` freshness value consumes half the frame and shifts worst-case response time $R_i = C_i + B_i + \sum_{j \in hp(i)} \lceil \frac{R_i + J_j}{T_j} \rceil C_j$ on lower-priority arbitration IDs—forcing exact schedulability proofs before enabling authentication on safety-critical CAN/CAN-FD buses.
2. **STPA-Sec Control-Loop Constraints $\to$ Formal State-Machine Monitors:** Each Unsafe Control Action (`UCA`: not provided, provided unsafely, wrong timing/order, stopped too soon / applied too long) translates directly into a deterministic runtime safety-envelope monitor inside a CHERIoT/ARINC-653 high-assurance partition.
3. **Fault-Tree & Attack-Tree Algebra $\to$ Joint Risk Quantification:** Combining random hardware failure rates $\lambda_{\text{HW}}$ (ISO 26262 PMHF $< 10^{-8}/\text{h}$ for ASIL D) with adversary attack-feasibility graphs (ISO/SAE 21434 Attack Potential) exposes common-cause failures where a single unauthenticated diagnostic gateway collapses redundant braking or flight-control channels simultaneously.
4. **Hardware Compartmentalization (`CHU-6C2`) $\to$ ISO 26262 / DO-178C Freedom from Interference:** Pure-capability CHERIoT memory bounds plus deterministic ARINC 653 time-partitioning prevent a compromised connectivity or telemetry partition (`QM` / `DAL D`) from corrupting memory, stack, or CPU deadlines of an `ASIL D` / `DAL A` control loop.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours), `CHU-6C5` weaves automotive, avionics, and systems-theoretic co-design across 16 weeks:

| Week | Module Topic & Safety-Security Co-Design Theory | OT/ICS & Silicon Lab Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | The Safety-Security Collision: Fail-Safe vs. Fail-Operational vs. Fail-Closed; NIST SP 800-82r3 Ch. 4.2.2 Safety Non-Interference & CIE Philosophy | Mobility Micro-Twin & shielded HIL cage safety clearance; baseline inspection of synthetic CAN-FD zonal ECU bench and avionics HIL simulator | Lab Safety Clearance + Studio 1 |
| 2 | Systems-Theoretic Safety & Security Modeling: STPA, Hierarchical Control Structures, Unsafe Control Actions (UCAs) & STPA-Sec | Construct a complete STPA-Sec hierarchical control structure and UCA matrix for a synthetic steer-by-wire / flight-control actuation loop | Studio 2 (STPA-Sec Control Model) |
| 3 | Automotive Functional Safety (`ISO 26262`): HARA, ASIL A–D Decomposition, Hardware Metrics (SPFM/LFM/PMHF) & Freedom from Interference | Perform joint HARA + Freedom-from-Interference (spatial, temporal, I/O) decomposition on a mixed-criticality zonal controller | Problem Set 1 (ASIL & FFI Proof) |
| 4 | Automotive Cybersecurity Engineering (`ISO/SAE 21434`, `UNECE R155/R156`): TARA, Attack-Path Feasibility, CAL, CSMS & SUMS Governance | Execute a formal ISO/SAE 21434 TARA for the synthetic vehicle bench covering telematics, OBD-II/UDS, gateway, and braking ECU | Studio 3 (ISO/SAE 21434 TARA) |
| 5 | In-Vehicle Networks & Three-Level Threat Modeling (`Level 0` External Inputs -> `Level 1` Gateways -> `Level 2` OS/Driver Internals): CAN 2.0B, CAN-FD, LIN, FlexRay (`254 B`), UDS (`ISO 14229`) & `OBD-III` Privacy Risks | Capture and decode synthetic CAN-FD + UDS traffic on isolated Linux `SocketCAN` (`vcan0`) & lab ECU bench; execute 3-level attack-surface decomposition | Studio 4 (CAN-FD/UDS Dissection) |
| 6 | Real-Time Bus Authentication & IDS: AUTOSAR SecOC (Truncated CMAC, Freshness Counters, Desync Recovery), Automotive Ethernet & MACsec | Implement AUTOSAR SecOC-style authenticated CAN-FD messaging on synthetic ECUs; verify worst-case bus schedulability & freshness resync | Signature Lab Milestone 1 (SecOC Bus) |
| 7 | Secure Over-the-Air (OTA) Updates & Supply-Chain Integrity: Uptane Architecture, Multi-Role Signing, Anti-Rollback & Hardware HSM/EVITA | Build an Uptane-inspired dual-repository OTA verifier with anti-rollback counters and SLSA v1.2 Build L3 / Source L4 firmware provenance | Signature Lab Milestone 2 (Uptane OTA) |
| 8 | Avionics Safety Architecture (`DO-178C`, `DO-254`, `ARP4754A`, `ARINC 653`): DAL A–E, Deterministic Time/Space Partitioning & AFDX | Configure a two-partition synthetic IMA scheduler (DAL A flight-envelope monitor + DAL D telemetry gateway) with strict WCET budgets | Mid-Term Tier 0 Standards & STPA-Sec Exam |
| 9 | Avionics Airworthiness Security (`RTCA DO-326A / ED-202A`, `DO-356A / ED-203A`, `DO-355 / ED-204`): IUEI Perimeters, SAL & Security Assessment | Define the Security Scope and Airworthiness Security Risk Assessment (ASRA) for a synthetic connected cockpit / autonomous UAV HIL stack | Studio 5 (DO-326A/ED-202A ASRA) |
| 10 | Mixed-Criticality Hardware Isolation (`CHU-6C2` Integration): CHERIoT Compartments, Hypervisor Separation Kernels & Multicore Cache Interference | Port the synthetic zonal ECU's untrusted UDS/Ethernet parser into a CHERIoT compartment isolated from the ASIL-D actuation loop | Signature Lab Milestone 3 (CHERIoT ECU) |
| 11 | Sensor-Spoofing Resilience & Cyber-Informed Physical Failsafes (CIE): IMU/LiDAR/Radar/Air-Data Plausibility Voting & Analog Watchdogs | Implement multi-sensor physical-consistency voting (triple-modular redundancy + kinematic bounds) and independent hardware watchdog interlock | Studio 6 (Kinematic Plausibility Voting) |
| 12 | Security-Induced Safety Failures: Certificate Expiry, Key-Desync Lockouts, Bus-Off DoS & Intrusion-Detection False-Positive Mitigation | Stress-test SecOC freshness desync and expired-key scenarios on the bench; prove safe degraded-mode (limp-home) transition without hazard | Problem Set 2 (Degraded-Mode Proofs) |
| 13 | Avionics & Defense Embedded Mission Assurance: MIL-STD-1553 / ARINC 429 Integrity, Air-Gapped Ground Loaders & Supply-Chain Verification | Audit synthetic avionics data-loader workflow (`ARINC 615A` conceptual model) for signed load-image provenance and tamper detection | Problem Set 3 (Data-Loader Assurance) |
| 14 | Machine-Traceable Joint Assurance Cases: Goal Structuring Notation (GSN) Unifying ISO 26262, ISO/SAE 21434, DO-326A & Formal Evidence | Compile complete GSN safety-security assurance case linking STPA-Sec UCAs, TARA mitigations, WCET proofs, and Uptane/CHERIoT tests | Signature Lab Freeze (`Build` + `Prove`) |
| 15 | **Safety-Security Co-Design Crucible (`Break` & `Defend`):** Peer Bus Injection, SecOC Desync, Partition Starvation & Degraded-Mode Stress | Swap mixed-criticality benches with peer Break-team inside isolated HIL lab; test bus-off DoS, UDS misuse, key desync & OTA rollback; patch | 48-Hour Co-Design Breach & Patch Dossier |
| 16 | Type Approval, Airworthiness & EU AI Act (`Litigate`): UNECE R155/R156, EASA Part-IS, EU AI Act Annex I (2 Aug 2028) & Mock Oral Defences | Defend joint GSN safety-security certification package before mock type-approval / airworthiness assessors; conduct practice vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = independent review and bench calibration; Weeks 18–20 = Tier 0 Air-Gapped Safety-Security Exam and 30-minute individual Certification & Safety-Case Oral Defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6C5` is the **Mixed-Criticality Vehicle & IMA Co-Design Lab**, executed strictly inside CyberHeaven University's isolated **OT/ICS & Autonomous Mobility Micro-Twin** (bench-mounted CAN-FD/Automotive Ethernet ECUs and enclosed HIL flight-control simulator—zero road vehicles or outdoor airspace).

### Build

Students design and implement a **Dual-Domain Mixed-Criticality Zonal Controller** (modeled simultaneously for an `ASIL D` automotive steer/brake-by-wire zone and a `DAL A` synthetic UAV flight-envelope supervisor):

1. **Hardware-Partitioned Mixed-Criticality Compute Core:** Separates a low-criticality connectivity/diagnostic partition (`QM`/`DAL D`, handling synthetic UDS diagnostic sessions and OTA staging inside a CHERIoT compartment or strictly bounded ARINC 653 time/space partition) from a high-criticality control partition (`ASIL D`/`DAL A`, executing deterministic PID actuation and kinematic plausibility checks).
2. **Authenticated Real-Time Bus, Virtual `SocketCAN` Twin & Freshness-Resync Engine:** Implements **AUTOSAR SecOC**-aligned CAN-FD frame authentication (AES-128-CMAC truncated tag + monotonic freshness counter + deterministic freshness-synchronization protocol) backed by a hardware-free Linux `SocketCAN` (`vcan0`) regression twin alongside a passive bus-timing/entropy Intrusion Detection System (IDS) flagging spoofed arbitration IDs or bus-off attempts.
3. **Uptane-Class Rollback-Resistant OTA Verifier:** Implements dual-role cryptographic manifest verification (Director + Image Repository separation), hardware-monotone anti-rollback counters, and atomic A/B bank fallback so interrupted or tampered updates always revert cleanly to a verified safe image.
4. **Fail-Operational Degraded Mode & CIE Supervisor:** Couples the digital controller to an independent hardware watchdog and kinematic-bounds safety envelope that transitions gracefully into a deterministic limp-home / safe-hover degraded state if security verification desynchronizes or primary sensors conflict.

### Prove

Before adversarial evaluation, students deliver four formal co-design proofs:

1. **STPA-Sec UCA-to-Control Traceability Matrix:** Formally trace every identified Unsafe Control Action (`UCA`) and its intentional adversarial triggers to deterministic software, cryptographic, or hardware-interlock mitigations, verifying zero unmitigated catastrophic loss scenarios.
2. **Real-Time Bus & Partition Schedulability Proof:** Prove mathematically (using Response Time Analysis for CAN-FD arbitration and ARINC 653 major/minor frame budgets) that adding SecOC MAC computation, freshness checks, and passive IDS monitoring preserves worst-case execution and transmission deadlines with `>= 15%` safety margin.
3. **Freedom from Interference (FFI) Proof:** Prove spatial, temporal, and I/O non-interference between the low-criticality diagnostic/OTA partition and the high-criticality actuation partition (referencing CHERIoT linker audit / ARINC 653 partition table configuration).
4. **Security-Control Safety Non-Interference Proof:** Prove explicitly that neither a cryptographic freshness desynchronization, nor an expired non-critical diagnostic certificate, nor an OTA download failure can lock out safety-critical actuation or trigger an unsafe sudden torque/control-surface step.

### Break

In Week 15's 48-hour **Co-Design Crucible**, peer Break-teams evaluate a competing team's isolated mobility bench strictly under laboratory HIL containment:

1. **Bus-Arbitration & SecOC Desynchronization Stress:** Inject synthetic high-priority CAN-FD frames, replay captured valid frames, and inject burst frame drops to test whether SecOC freshness counters desynchronize into a permanent denial-of-actuation failure (`security breaks safety` defect) or accept replayed actuator commands (`safety without security` defect).
2. **Diagnostic & OTA Rollback Abuse:** Send malformed synthetic UDS (`ISO 14229`) routine-control/security-access requests and attempt to feed a validly signed but older vulnerable firmware image (rollback/freeze attack) to test Uptane repository verification and diagnostic session gating (e.g., rejecting programming sessions while simulated vehicle speed `> 0`).
3. **Mixed-Criticality Resource Starvation:** Flood the low-criticality connectivity/diagnostic partition with synthetic malformed Ethernet/UDS payloads to test whether shared memory bandwidth, interrupt storms, or cache thrashing cause the `ASIL D`/`DAL A` actuation partition to miss a real-time deadline.
4. **Kinematic Sensor Conflict Injection:** Inject subtly divergent synthetic wheel-speed / IMU / airspeed values into one sensor channel to test whether the kinematic plausibility voter cleanly isolates the spoofed channel and engages the fail-operational degraded envelope.

### Defend

Teams patch every exposed safety-security contradiction and validate fixes across automated HIL regression runs:

- **Deterministic Freshness Recovery & Bus-Off Containment:** Implement bounded automatic freshness resynchronization with authenticated challenge-response plus hardware CAN transceiver rate-limiting/gateway filtering preventing single-node bus-off starvation.
- **State-Gated Diagnostics & Strict Uptane Verification:** Enforce physical-state preconditions (e.g., zero-velocity / weight-on-wheels hardware interlocks) before allowing UDS programming/bootloader transitions, and verify full Uptane timestamp/snapshot/targets metadata expiration and version monotonicity.
- **Strict Interrupt & Memory-Bandwidth Partitioning:** Move connectivity polling into deterministic time-sliced polling slots (eliminating unbounded interrupt floods against the high-criticality core) and verify `0` missed control deadlines across 100,000 HIL cycles.
- **Reproducible Provenance:** Sign all patched firmware images via Foundry with **SLSA v1.2 `Build L3`** and **`Source L4` (Two-party review)** dual safety-and-security engineer approval.

### Litigate

Mobility and aviation defects trigger statutory recalls, grounding directives, and regulatory enforcement. Each team submits a **Type-Approval & Airworthiness Assurance Package**:

- **Goal Structuring Notation (GSN) Joint Assurance Case:** Present an auditable graphical/structured argument proving simultaneous compliance with **ISO 26262**, **ISO/SAE 21434**, **UNECE R155/R156** (automotive track) and **DO-326A / ED-202A + DO-356A / ED-203A + EASA Part-IS** (avionics track).
- **EU AI Act Annex I & Statutory Recall Liability Memo:** Analyze how embedded ML perception/decision components inside autonomous mobility platforms fall under **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744) Annex I** harmonized product-safety conformity due **August 2, 2028**, contrasting vehicle/aircraft regulatory exemptions under **EU CRA** with supplier component liability and mandatory incident reporting clocks.

---

## Assessment & Rubric

`CHU-6C5` enforces **Tier 0/1 Hybrid Assessment**: standards mastery, STPA-Sec derivations, real-time schedulability proofs, and certification oral defenses are strictly **Tier 0** (air-gapped, zero AI), while HIL testbench scripting, SecOC/Uptane reference coding, and GSN diagram generation operate under **Tier 1** with signed Git provenance and verification audit logs. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Safety-Security Standards & STPA-Sec Exam** | `25%` | 2.5-hour closed-book Tier 0 exam (ISO 26262, ISO/SAE 21434, DO-326A/ED-202A, STPA-Sec UCA derivations, CAN/SecOC schedulability math) | `>= 60%` |
| **Mixed-Criticality Vehicle & IMA Co-Design Signature Lab** | `45%` | Dual-domain controller + SecOC + Uptane + CIE (`Build`/`Prove`), 48h HIL Crucible (`Break`/`Defend`), GSN/UNECE/DO-326A dossier (`Litigate`) | `>= 65%` |
| **Certification & Safety-Case Oral Defence** | `20%` | 30-minute individual Tier 0 viva acting as Chief Safety-Security Architect before mock certification assessors | `>= 65%` |
| **Weekly TARA, Bus-Protocol & Co-Design Studios** | `10%` | Bi-weekly graded STPA-Sec, TARA, ASRA, and HIL bench milestones | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **STPA-Sec & Standards Mastery** | Seamless co-engineered STPA-Sec + ISO 26262/21434 + DO-326A traceability resolving fail-safe vs. fail-closed tensions rigorously | Accurate TARA/ASRA and STPA-Sec models with minor gaps in cross-standard traceability | Treats safety and security as parallel checklists without modeling mutual interference | Confuses ASIL/DAL/SAL metrics or creates security controls that break safety |
| **Real-Time Bus & Partition Engineering** | Verified CAN-FD SecOC + Uptane + CHERIoT/ARINC-653 isolation with formal WCET margin `>=15%` and zero missed HIL deadlines | Working authenticated bus and partitioning with minor tuning gaps in freshness recovery or timing margin | Functional cryptography but violates deterministic latency bounds or lacks rollback protection | Drops real-time deadlines, allows unauthenticated actuation, or leaks partition isolation |
| **HIL Crucible (`Break`/`Defend`)** | Exposes and remediates subtle security-induced safety hazards (desync lockout, interrupt flood, rollback) with SLSA v1.2 Build L3 / Source L4 sign-off | Cleanly reproduces and patches bus/OTA/partition defects with reproducible HIL tests | Tests only naive spoofed frames without evaluating degraded-mode safety behavior | Triggers unsafe bench state or fails to patch verified co-design flaws |
| **Certification Oral Defence** | Defends GSN assurance case, derives CAN schedulability live, and distinguishes UNECE/EASA/AI Act Annex I obligations authoritatively | Accurately explains own bench code, safety case, and Tier 1 verification logs | Hesitates on Freedom-from-Interference proofs or Uptane role separation | Cannot defend own assurance case or explain submitted ECU/IMA code |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Certification & Safety-Case Oral Defence**, examiners challenge the student using questions drawn from (and perturbed from) this 10-question bank:

1. **Security-Induced Safety Failure (Fail-Closed vs. Fail-Operational):** *Your automotive brake-by-wire ECU implements AUTOSAR SecOC on CAN-FD. Suppose an electromagnetic transient drops three consecutive frames, causing freshness-counter desynchronization while the vehicle is traveling at 120 km/h. Why is a naive "drop all invalid MAC frames and halt actuation" security policy an unacceptable `ASIL D` safety violation, and how does your architecture resolve it?*
   - *Expected Mastery:* Explains that silent actuation drop causes loss of braking (`UCA-1`); specifies bounded authenticated resynchronization window, redundant independent backup channel / kinematic plausibility check, and deterministic fail-operational transition with driver/cockpit warning.
2. **STPA-Sec vs. Component-Reliability FTA/FMEA:** *Why can traditional bottom-up Failure Mode and Effects Analysis (FMEA) miss a catastrophic safety-security accident even when every individual ECU hardware component operates within its reliability specification, and how does STPA-Sec expose it?*
   - *Expected Mastery:* Explains that STPA-Sec models accidents as inadequate control enforcement across interacting loops (unsafe interactions between working components, e.g., valid but maliciously timed diagnostic/OTA transitions or spoofed sensor state driving a working controller into a hazardous UCA).
3. **CAN 2.0B vs. CAN-FD Cryptographic Trade-Offs & Schedulability:** *Given a `500 kbps` CAN bus carrying safety-critical frames every `10 ms`, show mathematically why adding a full 128-bit MAC to standard 8-byte CAN 2.0B frames fails, why AUTOSAR SecOC uses truncated MACs (`>= 24 bits`) + freshness values, and how brute-force online guessing against a 24-bit MAC is prevented.*
   - *Expected Mastery:* Calculates payload overhead (`16 bytes > 8 bytes` on CAN 2.0B; viable on 64-byte CAN-FD); explains `2^{-24}` per-frame forge probability is bounded in practice only when paired with strict freshness-counter monotonicity, rate limiting, bus-level IDS alerting on consecutive MAC failures, and safe fallback.
4. **Uptane Two-Repository Architecture vs. Single-Key OTA:** *Why does the Uptane automotive OTA standard separate the **Image Repository** (offline root/targets keys) from the **Director Repository** (online vehicle-specific manifest), and what specific attack succeeds if an OEM collapses both into a single TLS-protected server?*
   - *Expected Mastery:* Explains compromise of a single online server allows arbitrary malicious firmware signing across the entire fleet; Uptane's split ensures a compromised online Director alone cannot forge arbitrary firmware binaries (preventing fleet-wide arbitrary RCE) while preventing freeze/rollback/mix-and-match attacks.
5. **ISO 26262 Freedom from Interference (FFI) on Multicore SoCs:** *Your zonal ECU runs an `QM` infotainment/diagnostic stack and an `ASIL D` actuation loop on the same multicore SoC. Even if CHERIoT/MMU hardware enforces perfect spatial memory isolation, identify two microarchitectural interference channels that can still violate ISO 26262 temporal FFI, and specify their hardware/OS mitigations.*
   - *Expected Mastery:* Identifies shared last-level cache (LLC) eviction, DRAM bus/memory-controller contention, and unbounded external interrupt storms; specifies cache coloring/way partitioning, memory-bandwidth throttling, and deterministic ARINC 653/polling-based I/O scheduling.
6. **RTCA DO-326A / ED-202A Airworthiness Security Scope:** *Distinguish the roles of `DO-326A / ED-202A`, `DO-356A / ED-203A`, and `DO-355 / ED-204` across an aircraft's lifecycle. Why does civil aviation explicitly separate the Aircraft Control Domain (ACD) from the Passenger Information and Entertainment Services Domain (PIESD)?*
   - *Expected Mastery:* Maps process specification (`DO-326A`), assurance methods/SAL verification (`DO-356A`), and continuing operational security/ground-loader management (`DO-355`); explains unidirectional/strictly mediated domain boundaries blocking IUEI propagation from untrusted passenger networks to flight-critical ARINC 429/AFDX buses.
7. **Weight-on-Wheels & Zero-Velocity Physical Interlocks (CIE):** *Explain how a hardwired physical precondition (such as a vehicle zero-speed mechanical interlock or aircraft Weight-on-Wheels discrete signal) embodies Cyber-Informed Engineering (CIE) when protecting UDS diagnostic programming or ARINC 615A airborne software loading.*
   - *Expected Mastery:* Demonstrates that gating flash-memory write-enable lines on an independent physical sensor prevents remote in-flight or highway-speed firmware reprogramming even if diagnostic authentication keys are compromised.
8. **Comparing UNECE R155/R156 vs. EU AI Act Annex I Timelines:** *An autonomous European shuttle manufacturer uses a deep neural perception module driving an `ASIL D` emergency-braking controller. Map the overlapping statutory obligations under UNECE R155/R156 and the EU AI Act (incorporating Digital Omnibus Reg. (EU) 2026/1744).*
   - *Expected Mastery:* Maps ongoing UNECE R155 CSMS + R156 SUMS type-approval duties alongside EU AI Act **Annex I** high-risk embedded product-safety conformity due **August 2, 2028** (noting that standalone Annex III systems have the earlier **December 2, 2027** deadline), requiring unified safety-security-AI technical documentation.
9. **Kinematic Plausibility Voting Against Compromised Sensors:** *Suppose an attacker spoofs an automotive wheel-speed sensor (or UAV pitot airspeed tube) by injecting gradually drifting values within legal range bounds. How does multi-sensor kinematic plausibility voting detect the drift before an unsafe control action occurs, and what is its failure threshold?*
   - *Expected Mastery:* Explains cross-checking independent physical modalities (e.g., wheel speed vs. IMU integration vs. steering angle/GPS; pitot vs. AoA/IMU/GNSS) using residual thresholds and triple-modular/analytical redundancy, identifying Byzantine fault tolerance floor ($n \ge 3f + 1$ or $2f + 1$ with trusted kinematic model).
10. **Live GSN Assurance-Case Perturbation:** *Examiner points to a single leaf evidence node in the student's GSN diagram (e.g., `E4: SecOC MAC Latency <= 1.2 ms`): "Suppose a Tier-1 supplier updates the HSM firmware and doubles cryptographic latency to `2.6 ms`. Trace upward through your GSN goals to show which safety and security claims are invalidated and what re-verification is legally required under UNECE R156 / DO-355."*
    - *Expected Mastery:* Traces exact parent goals (schedulability claim -> FFI claim -> UCA mitigation -> top-level safe-and-secure operation claim), demonstrating genuine architectural ownership and lifecycle change-impact mastery.

---

## AI Policy

`CHU-6C5` enforces **Tier 0/1 Hybrid AI Governance** aligned with safety-critical engineering standards:

- **Tier 0 (Air-Gapped, Zero AI):** Strictly mandatory for the Standards & STPA-Sec Exam, real-time schedulability proofs, and the 30-minute Certification & Safety-Case Oral Defence.
- **Tier 1 (Force-Multiplier with Mandatory Formal/HIL Verification):** Permitted during lab implementation for scaffolding HIL test harnesses, fuzzing synthetic UDS/SecOC parsers, and generating structured GSN templates. **Safety-Critical Rule:** Every AI-assisted line of code destined for an `ASIL D`/`DAL A` synthetic partition requires signed Git provenance, complete prompt/agent audit log, independent static analysis/WCET verification, and manual code inspection (**SLSA v1.2 `Source L4` two-party review** equivalent)—mirroring real DO-178C / ISO 26262 tool-qualification discipline where unverified tool output carries zero certification credit.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion recognition (**EU AI Act Art. 5**). All human-assessment and embedded safety-AI case studies comply strictly with **Art. 50** transparency (active August 2, 2026) and **Digital Omnibus Reg. (EU) 2026/1744** conformity dates (`2 Dec 2027` Annex III; `2 Aug 2028` Annex I).

---

## Safety & Dual-Use Scope

`CHU-6C5` prioritizes physical human safety and strictly isolates all experimental mobility and avionics hardware:

- **Bench & Shielded HIL Containment Only:** All automotive CAN-FD/Ethernet and avionics IMA/UAV exercises run strictly on bench-mounted synthetic ECU boards and enclosed, interlocked Hardware-in-the-Loop (HIL) simulators inside the **HeavenForge OT/ICS & Autonomous Mobility Lab**. Zero experiments are ever conducted on public road vehicles, operational aircraft, or live airspace.
- **Conceptual & Defender-Framed Threat Analysis:** Automotive and avionics attack surfaces (such as Koscher/Checkoway experimental findings and vehicle bus/UDS weaknesses) are studied strictly at the architectural root-cause, protocol-hardening, and safety-security co-design level—zero weaponized vehicle/avionics exploit tools are authored or shared.
- **Export & Responsible Disclosure Compliance:** Avionics/aerospace embedded security artifacts are screened under **EU Dual-Use Regulation (EU) 2021/821** (incorporating the November 20, 2026 Annex I update via **Commission Delegated Regulation (EU) 2026/2288**); any vulnerability discovered in open-source automotive/avionics simulation or AUTOSAR/Uptane reference code follows **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** and the **CHU Adversarial Covenant**.

---

## Readings & Resources

### Core Standards & Safety-Security Co-Design Frameworks
1. **ISO**, *ISO 26262: Road Vehicles — Functional Safety* (Parts 1–12; ASIL A–D, HARA, Freedom from Interference) and **ISO / SAE**, *ISO/SAE 21434:2021 Road Vehicles — Cybersecurity Engineering* (TARA, CSMS, Cybersecurity Assurance Levels) — [https://www.iso.org/standard/70918.html](https://www.iso.org/standard/70918.html).
2. **UNECE World Forum for Harmonization of Vehicle Regulations**, *UN Regulation No. 155 (Cyber Security Management System — CSMS)* and *UN Regulation No. 156 (Software Update Management System — SUMS)* — Mandatory type-approval cybersecurity regulations — [https://unece.org/transport/vehicle-regulations](https://unece.org/transport/vehicle-regulations).
3. **RTCA / EUROCAE**, *DO-326A / ED-202A (Airworthiness Security Process Specification)*, *DO-356A / ED-203A (Airworthiness Security Methods and Considerations)*, and *DO-355 / ED-204 (Information Security Guidance for Continuing Airworthiness)* — Authoritative civil aviation airworthiness security trilogy paired with **DO-178C**, **DO-254**, and **ARINC 653** — [https://www.rtca.org/](https://www.rtca.org/).
4. **AUTOSAR Consortium**, *Specification of Secure Onboard Communication (SecOC)* — Canonical real-time CAN/CAN-FD/FlexRay message authentication and freshness-management specification — [https://www.autosar.org/](https://www.autosar.org/).
5. **Uptane Alliance (Linux Foundation / Joint Development Foundation)**, *Uptane Standard for Design and Implementation* — Compromise-resilient over-the-air software update framework for automotive and mobility ECUs — [https://uptane.github.io/](https://uptane.github.io/).

### Foundational Books, Government Guidance & Seminal Papers
6. **Edward Griffor (ed.)**, *Handbook of System Safety and Security: Cyber Risk and Risk Management, Cyber Security, Threat Analysis, Functional Safety, Software Systems, and Cyber Physical Systems* (Syngress / Elsevier, Cambridge, MA, 2017) — Core interdisciplinary reference integrating Semantic Backplane CPS composition (`OpenMETA`), tabular requirements vs. Simulink design models, adaptive online (`AO`) connected-subsystem risk graphs, and logic of assurance across automotive and aerospace systems.
7. **Nancy G. Leveson**, *Engineering a Safer World: Systems Thinking Applied to Safety* (MIT Press, 2011) and **William Young and Nancy G. Leveson**, *An Integrated Approach to Safety and Security Based on Systems Theory*, Communications of the ACM, Vol. 57, No. 2 (2014), pp. 31–35 — Foundational mathematical and control-theoretic basis of STPA and STPA-Sec.
8. **Craig Smith**, *The Car Hacker's Handbook: A Guide for the Penetration Tester* (No Starch Press, 2016) — Used strictly at the conceptual and defender-framed architectural level for CAN, LIN, FlexRay, MOST, UDS/OBD-II diagnostics, and automotive bus intrusion-detection modeling.
9. **Keith Stouffer, Michael Pease, CheeYee Tang, Timothy Zimmerman, Victoria Pillitteri, and Suzanne Lightman**, *Guide to Operational Technology (OT) Security* (NIST SP 800-82 Rev. 3, September 2023; Ch. 2.3.7 & 4.2.2) and **U.S. DOE / INL**, *National Cyber-Informed Engineering Strategy* (2022) — Mandatory safety-system non-interference verification and consequence-driven physical failsafes.
10. **Karl Koscher, Alexei Czeskis, Franziska Roesner, Shwetak Patel, Tadayoshi Kohno, Stephen Checkoway, Damon McCoy, Brian Kantor, Danny Anderson, Hovav Shacham, and Stefan Savage**, *Experimental Security Analysis of a Modern Automobile*, IEEE Symposium on Security and Privacy (S&P 2010; DOI `10.1109/SP.2010.34`), and **Stephen Checkoway et al.**, *Comprehensive Experimental Analyses of Automotive Attack Surfaces*, USENIX Security Symposium 2011 ([https://www.usenix.org/conference/usenixsecurity11/comprehensive-experimental-analyses-automotive-attack-surfaces](https://www.usenix.org/conference/usenixsecurity11/comprehensive-experimental-analyses-automotive-attack-surfaces)) — Seminal empirical studies motivating modern automotive security engineering.
11. **U.S. Government Accountability Office (GAO)**, *Weapon Systems Cybersecurity: DOD Just Beginning to Grapple with Scale of Vulnerabilities* (GAO-19-128, U.S. GAO, October 2018) — Empirical systems-engineering analysis of embedded avionics/defense mission-assurance vulnerabilities, acquisition risk controls, and lifecycle testing complementing civil DO-326A/ED-202A standards — [https://www.gao.gov/products/gao-19-128](https://www.gao.gov/products/gao-19-128).

---

## Living Syllabus Frontier Layer (`12%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`12%`** of `CHU-6C5` (`volatile_pct: 12`, strictly `<= 18%`) tracks live regulatory conformity dates, evolving software-defined vehicle zonal architectures, and post-quantum embedded OTA migration, refreshed annually via Git-versioned Curriculum-CI as of **`2026-12-29`**:

- **European Regulatory & Aviation Baseline (`2026-12-29`):** Week 16 tracks active **UNECE R155/R156** fleet compliance, **EASA Part-IS** aviation cybersecurity management rollout, and the **EU AI Act Digital Omnibus Reg. (EU) 2026/1744** embedded safety-component conformity deadline (**Annex I: August 2, 2028**, alongside **Annex III: December 2, 2027**), clearly demarcating **EU CRA** sector exemptions versus non-exempt supplier component obligations (`Art. 14` active September 11, 2026; CE conformity December 11, 2027).
- **Standards Revision Honesty:** Canonical **ISO 26262**, **ISO/SAE 21434**, and **DO-326A/ED-202A** workflows form the stable spine; any post-2025 committee revisions to ISO 26262 or ISO/SAE 21434 are incorporated only upon primary ISO/RTCA publication rather than speculative 2026 draft numbering.
- **Post-Quantum Embedded OTA Watchlist:** Tracks migration of Uptane and avionics ARINC 615A firmware-signing chains toward **NIST FIPS 204 (ML-DSA)** and **FIPS 205 (SLH-DSA)** / LMS-XMSS stateful hash signatures (`NIST IR 8547`, Final, October 2026, post-2030 deprecation horizon) within tight ECU flash and boot-time constraints.

---

## Diagrams

### Mixed-Criticality Safety-Security Co-Design Architecture (Automotive Zonal ECU / Avionics IMA)

```mermaid
flowchart TB
    subgraph EXT["Untrusted External & Diagnostic Interfaces"]
        OTA["OTA / Ground Data Loader<br/>(Uptane / ARINC 615A)"]
        DIAG["UDS Diagnostics / Cabin / V2X<br/>(IUEI Perimeter)"]
    end

    subgraph LOW["Low-Criticality Partition (QM / DAL D — CHERIoT / ARINC 653)"]
        PARS["Untrusted Protocol & Update Parser<br/>(Strict Memory Bounds · Bounded Polling Slot)"]
        UPT["Uptane Dual-Role Verifier<br/>(Director + Image Repo + Anti-Rollback)"]
    end

    subgraph HIGH["High-Criticality Partition (ASIL D / DAL A — Hardware Isolated)"]
        SECOC["AUTOSAR SecOC / MACsec Engine<br/>(CMAC + Freshness + Bounded Resync)"]
        VOTE["Kinematic Plausibility Voter<br/>(Multi-Sensor Residual Isolation)"]
        CTRL["Deterministic Control Loop<br/>(Verified WCET Margin >=15%)"]
    end

    subgraph CIE["Hardware Root & CIE Physical Safety Supervisor"]
        HSM["HSM / EVITA Key Vault<br/>(Sealed Keys · Monotonic Counter)"]
        INTER["Physical Interlocks<br/>(Zero-Speed / Weight-on-Wheels + Analog Watchdog)"]
    end

    OTA --> PARS
    DIAG --> PARS
    PARS --> UPT
    UPT -- "Verified Signed Image + Physical Interlock" --> INTER
    PARS -- "Checked Bounded IPC (Zero Interference)" --> SECOC
    HSM --> UPT
    HSM --> SECOC
    SECOC --> VOTE --> CTRL
    INTER -- "Fail-Operational / Limp-Home Override" --> CTRL
```

### Safety-Security Co-Design — Five-Phase HIL Crucible

```mermaid
flowchart LR
    B["1. BUILD (Tier 0/1)<br/>CHERIoT/ARINC-653 Node,<br/>CAN-FD SecOC, Uptane OTA<br/>& CIE Physical Supervisor"] --> P["2. PROVE<br/>STPA-Sec UCA Traceability,<br/>CAN/IMA WCET Proof &<br/>Safety Non-Interference"]
    P --> BR["3. BREAK (48h HIL Lab)<br/>Peer SecOC Desync, UDS/<br/>Rollback Abuse, Partition<br/>Flood & Sensor Spoofing"]
    BR --> D["4. DEFEND<br/>Bounded Freshness Resync,<br/>Physical-State Gating,<br/>Zero Missed Deadlines"]
    D --> L["5. LITIGATE & VIVA<br/>GSN Joint Assurance Case,<br/>UNECE/DO-326A/AI Act Annex I<br/>& 30-Min Assessor Viva"]
```
