---
title: "Silicon / Photonics & Side-Channel Lab"
last_verified: "2026-12-29"
---

# 2. Silicon / Photonics & Side-Channel Lab

**Physical Hardware Assurance, Side-Channel Analysis (DPA/CPA), Fault Injection (EMFI/LFI), and CHERI/PQC FPGA Synthesis.**

![Silicon Photonics and Side-Channel Hardware Security Lab](../assets/images/institution/lab-silicon.webp)

Cryptographic proofs and memory-safe source code both rest on physical assumptions about transistors, power rails, clock trees, and cache hierarchies. A mathematically sound lattice-cryptography implementation (`FIPS 203` ML-KEM or `FIPS 204` ML-DSA) collapses instantly if its physical execution leaks secret polynomials through power consumption or skips a bounds check under a nanosecond voltage glitch. The **Silicon / Photonics & Side-Channel Lab** operationalizes CHU's **Math-to-Metal Traceability** down to the physical CMOS die, bridging hardware foundations (`SYS-111`, `PHY-231/331`) through side-channel and CHERI engineering (`SYS-321`, `ELC-412`, `CHU-6B2`, `CHU-6C1/6C2`).

---

## Instrumentation & Cleanroom Bench Architecture

| Subsystem | Core Capabilities & Instruments | Primary Courses | Cost Basis Transparency |
| :--- | :--- | :--- | :--- |
| **Power & EM Side-Channel Benches** | Open-source **ChipWhisperer** capture/target platforms, shunt-resistor current probes, near-field magnetic (EM) H-field/E-field probes, low-noise preamplifiers, high-sample-rate digital storage oscilloscopes | `SYS-321`, `CHU-6B2`, `CHU-6C1` | Illustrative *(no primary verified 2026 vendor quotes for ChipWhisperer kits or 10 GHz oscilloscopes)* |
| **Electromagnetic & Optical/Laser Fault Injection (EMFI / LFI)** | XYZ precision motorized stages, localized EM pulse injectors, pulsed near-infrared laser fault-injection (LFI) microscope gantries on vibration-isolated granite optical tables, Class-4 laser interlock enclosures | `SYS-321`, `PHY-331`, `CHU-6C1` | Illustrative estimate |
| **Chip Decapsulation & Optical Probing** | Wet-chemical fume hood (acid decapsulation) & mechanical backside milling/polishing stations for exposing CMOS silicon dies and bond wires; photonic emission microscopy for hardware root-of-trust inspection | `PHY-331`, `CHU-6C1`, `CHU-6E3` | Illustrative *(fume exhaust & cleanroom MEP excluded from `$3.2M/$6.1M` equipment CapEx)* |
| **FPGA & Open-Silicon Prototyping Benches** | High-capacity FPGA development boards (RISC-V softcores, **CHERI / CHERIoT** pure-capability compartments, hardware **PQC** polynomial-multiplier accelerators, constant-time RTL verification), JTAG/SWD/UART/SPI logic analyzers | `SYS-111`, `SYS-321`, `ELC-412`, `CHU-6B2`, `CHU-6C2` | Illustrative *(no verified 2026 MPW shuttle pricing quotes; shuttle tape-outs for `ELC-412` budgeted per cohort grant)* |
| **Indicative CapEx (Q4 2026)** | **`$3.2M`** Launch (`200–400` students) / **`$6.1M`** Full Scale (`800–1,200` students) | All hardware & EAC physics tracks | Illustrative equipment & bench fit-out only (cleanroom civil/MEP excluded) |

---

## Hardware Trust Stack & Evaluation Bench Architecture

Following van Woudenberg and O'Flynn's five-tier hardware attack taxonomy (2022) and Intel's production fault-injection validation methodology (Intel Corporation, 2022), every evaluation exercise maps physical experiments against the layered SoC trust chain and verifies hardware countermeasures across a closed measurement loop:

```mermaid
flowchart LR
    subgraph HOST["Air-Gapped Bench Controller (Zone A — Zero Campus Connectivity)"]
        CTRL["Experiment Orchestrator<br/>(Python / TVLA / CPA / Glitch-Space Sweeper)"]
        SCOPE["High-Speed Oscilloscope &<br/>Logic Analyzer Capture"]
    end

    subgraph ACT["Precision Physical Stimulus & Sensing Rig (Faraday & Laser-Interlocked Table)"]
        CW["ChipWhisperer / Voltage & Clock Glitcher"]
        EMFI["XYZ Motorized Stage + EMFI / Pulsed NIR LFI Gantry"]
        PROBE["Differential Power Shunt & Near-Field EM Probes"]
    end

    subgraph DUT["Device Under Test (Synthetic Educational Silicon / FPGA)"]
        ROM["Boot ROM -> Bootloader -> TEE / CHERIoT Core"]
        PQC["FPGA PQC Accelerator (ML-KEM / ML-DSA / HQC)"]
        TRC["Digital Fault Sensor (Tunable Replica Circuit / Dual-Rail Logic)"]
    end

    subgraph VERIFY["Countermeasure Validation & HVM Calibration Loop"]
        TVLA["Welch's t-Test (TVLA) Leakage Check<br/>(|t| < 4.5 Constant-Time Pass)"]
        MAP["Glitch Response Classifier<br/>(Normal / Reset / Fault-Caught / Undetected)"]
    end

    CTRL --> CW & EMFI
    CW & EMFI -->|"Controlled Glitch / Pulse"| DUT
    DUT --> PROBE --> SCOPE --> CTRL
    CTRL --> TVLA & MAP
    TRC -. "Hardware Alarm / Lockdown" .-> MAP
```

---

## Core Scientific & Engineering Workflows

### 1. Side-Channel Key Recovery & Constant-Time Verification (`SPA / DPA / CPA / TVLA`)
- Students synthesize both naive and masked implementations of AES, Curve25519 (`MTH-121` follow-on), and **ML-KEM / ML-DSA** Number Theoretic Transform (NTT) arithmetic onto FPGA and microcontroller targets.
- Using Differential Power Analysis (**DPA**) and Correlation Power Analysis (**CPA**), teams recover secret keys from unhardened educational targets, then apply Boolean/arithmetic masking, shuffling, and constant-time assembly (`CHU-6B2`), verifying leakage suppression through Test Vector Leakage Assessment (**TVLA**).
- Students also critique static Common Criteria / EUCC **Joint Interpretation Library (JIL)** attack-potential ratings (van Woudenberg & O'Flynn, 2022), analyzing the gap between high one-time laboratory discovery cost and low per-unit exploit replay cost across deployed silicon fleets.

### 2. Multi-Modal Fault Injection & Production Countermeasure Calibration (`EMFI / LFI / TRC`)
- Drawing directly on Intel's High-Volume Manufacturing (**HVM**) **Tunable Replica Circuit (TRC)** methodology (Intel Corporation, 2022), students model how voltage under-volting, clock glitches, and thermal shifts manifest as CMOS setup/hold timing violations.
- In `SYS-321` and `CHU-6C1`, teams characterize the core semiconductor engineering tradeoff between **false positives** (benign workload voltage droops causing field crashes when guardbands are too tight) and **false negatives** (undetected glitch windows when guardbands are too wide—paralleling Intel's iterative delay-code tuning from `84` to `92` validated by independent Riscure testing).
- Lab benches classify every injected pulse across four deterministic buckets—*Normal*, *Crash/Reset*, *TRC/Sensor-Caught*, and *Faulted-Undetected*—requiring zero *Faulted-Undetected* outcomes across a swept voltage/width/XY-coordinate parameter space to pass the **Defend** phase.

### 3. CHERI / CHERIoT Pure-Capability Compartmentalization & Open Silicon (`SYS-321`, `ELC-412`, `CHU-6C2`)
- Memory-safe languages eliminate broad classes of spatial and temporal errors in application code, yet `unsafe` blocks, FFI boundaries, and legacy C firmware remain vulnerable. Students instantiate **CHERI** and **CHERIoT** capability-hardware softcores on lab FPGAs (evaluating architectural spatial-memory safety and fine-grained compartmentalization, reported by the CHERI Alliance at `<3%` performance overhead in CHERIoT contexts, paired with 2026 CHERIoT Rust preview toolchains).
- In `ELC-412` (*Open-Source Silicon Tape-Out Studio*), senior teams harden open-source RISC-V RTL, integrate JTAG/debug cryptographic authentication or permanent eFuse lockouts, verify side-channel resistance in pre-silicon simulation, and prepare GDSII submissions for open-silicon shuttle runs.

---

## Physical, Chemical, Laser & Export Safety Controls

1. **Class-4 Laser & Chemical Safety:** All optical fault-injection gantries sit inside interlocked opaque enclosures that cut laser diode power immediately upon door opening; laser safety eyewear matched to wavelength is mandatory. Acid decapsulation operates strictly inside certified chemical fume hoods under Lab Safety Officer supervision (never solo student access).
2. **Faraday & Cleanroom Containment:** High-energy EMFI pulse generators operate inside localized RF shielding to prevent interference with adjacent precision oscilloscopes or campus electronics.
3. **Export Control Governance (`EU 2021/821`):** Advanced fault-injection methodologies, decapsulation recipes for radiation-hardened/dual-use components, and cryptographic silicon RTL fall under CHU's [EU Dual-Use Export Compliance Programme](export-compliance.md) (Category 3 Electronics & Category 5 Part 2 Information Security); visiting non-EU researchers undergo mandatory pre-entry ICP screening.

---

## References & Bibliography

- CHERI Alliance & Microsoft Research. (2026). *CHERIoT Platform & CHERIoT Rust Compartment Architecture Overview*. Available at `https://rust.cheriot.org/`.
- Huang, A. "bunnie". (2017). *The Hardware Hacker: Adventures in Making and Breaking Hardware*. No Starch Press, San Francisco, CA.
- Intel Corporation. (2022, August). *Fault-Injection Countermeasures, Deployed at Scale* [Technical White Paper]. Intel Corporation, Santa Clara, CA.
- Mano, M. M., & Kime, C. R. (2015). *Logic and Computer Design Fundamentals* (5th ed.). Pearson, Boston, MA.
- National Institute of Standards and Technology (NIST). (2024, August 13). *FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), and FIPS 205 (SLH-DSA)*. U.S. Department of Commerce, Gaithersburg, MD.
- van Woudenberg, J., & O'Flynn, C. (2022). *The Hardware Hacking Handbook: Breaking Embedded Security with Hardware Attacks*. No Starch Press, San Francisco, CA.
