---
title: "OT/ICS & Autonomous Mobility Micro-Twin"
last_verified: "2026-12-29"
---

# 3. OT/ICS & Autonomous Mobility Micro-Twin

**Industrial Control Systems (`IEC 62443`), Safety Instrumented Systems, Automotive CAN/ECU Testbenches (`ISO 26262`), and Shielded Robotics Containment.**

![OT ICS Electrical Substation Automotive Bench and Shielded Drone Cage](../assets/images/institution/lab-ot-ics.webp)

In cyber-physical systems, traditional enterprise security priorities invert completely: **Physical Safety and Deterministic Availability outrank Confidentiality** (NIST SP 800-82 Rev. 3). An IT security engineer who runs aggressive active vulnerability scans against a 15-year-old substation relay or triggers an automated firewall lockout on an emergency Human-Machine Interface (HMI) can induce equipment destruction or kinetic injury. The **OT/ICS & Autonomous Mobility Micro-Twin** gives students in `SYS-322`, `ELC-406`, `ELC-407`, `CHU-6C4`, and `CHU-6C5` direct physical experience defending industrial control networks, vehicle buses, and autonomous drones without exposing external power grids, public roads, or airspace to risk.

---

## Three Integrated Cyber-Physical Testbeds

| Testbed | Physical Hardware & Protocol Stack | Standards & Safety Context | Indicative CapEx Share |
| :--- | :--- | :--- | :--- |
| **1. Electrical Substation & Plant Micro-Twin** | Commercial industrial PLCs & RTUs (Modbus/TCP, DNP3, IEC 61850 GOOSE/SV, OPC UA), low-voltage scaled transformer/breaker relays, engineering workstation, local HMI, process historian, and physically segregated **Safety Instrumented System (SIS)** | Purdue Enterprise Reference Architecture (`L0–L5` + `L3.5` DMZ), **IEC 62443** zone/conduit segmentation *(2026 exact edition status unverified in baseline)*, **NIST SP 800-82 Rev. 3**, **NISTIR 8428** OT DFIR | Core lab infrastructure |
| **2. Automotive & Mobility CAN Bench** | Non-road hardware-in-the-loop (HIL) automotive chassis rig with real ECUs, segmented **CAN / CAN-FD, LIN, FlexRay, and Automotive Ethernet** buses, OBD-II / UDS diagnostic gateway, simulated ADAS sensor feeds | **ISO 26262** functional safety & **UN R155 / ISO/SAE 21434** cybersecurity co-design context *(2026 exact ISO 26262 version unverified in baseline)*, STPA-Sec safety-security analysis | Integrated mobility bay |
| **3. Shielded Drone & Robotics Cage** | Netted + RF-attenuated geodesic flight/ground-robotics containment arena, PX4/ROS 2 autonomous UAV/UGV research platforms, optical motion-capture ground truth, independent hardware emergency-stop (E-stop) power cutoff | Physical-kinetic safety boundary, **Simplex / Bounded Deterministic Safety Architecture (BDSA)** fallback verification | Integrated kinetics bay |
| **Combined Lab CapEx (Q4 2026)** | **`$1.8M`** Launch (`200–400` students) / **`$3.4M`** Full Scale (`800–1,200` students) | Equipment & micro-twin fit-out only (building/MEP excluded) | **Illustrative estimate** |

---

## Purdue / IEC 62443 Zone-and-Conduit & Safety Architecture

Directly operationalizing **NIST SP 800-82 Rev. 3** (Stouffer et al., 2023) and **NISTIR 8428** (Salfati & Pease, 2022), the substation micro-twin implements strict hierarchical zoning, Level 3.5 historian mirroring, a physically independent Safety Instrumented System (SIS) island that cannot be overwritten across enterprise conduits, and passive **hardware Network TAPs** feeding telemetry to [Aegis Commons](aegis-soc.md):

```mermaid
flowchart TB
    subgraph L45["Simulated Enterprise IT (Purdue L4-L5 — Isolated Tartarus Bridge)"]
        CORP["Simulated Utility Corporate ERP & Patch Staging"]
    end

    subgraph DMZ["Level 3.5 — IT/OT Demilitarized Zone (Zero Direct Routing Across)"]
        JUMP["Hardened Bastion / MFA Jump Host"]
        HIST_M["Mirrored Process Historian Replica"]
        DIODE["Unidirectional Data Diode (OT -> IT Only)"]
    end

    subgraph OT_CORE["OT Operational Enclave (Purdue L0-L3 — Zero Active IT Scanners)"]
        L3["L3 Site Operations: Master Historian & Engineering Workstation"]
        L2["L2 Supervisory Control: SCADA Master & Local HMI"]
        L1["L1 Basic Control: Industrial PLCs & Substation Protection Relays<br/>(Modbus / DNP3 / IEC 61850 / OPC UA)"]
        L0["L0 Physical Micro-Twin: Low-Voltage Breakers, Relays & Sensors"]
        L3 <--> L2 <--> L1 <--> L0
    end

    subgraph SIS_ZONE["Physically Segregated Safety Instrumented System (SIS Island)"]
        SIS["Hardwired Safety PLC & Mechanical Failsafe Relays<br/>(Key-Locked Run Mode; Independent of L1-L3 Compromise)"]
    end

    subgraph MOB["Co-Located Mobility & Kinetic Testbenches"]
        CAN["Automotive HIL Bench<br/>(CAN-FD / UDS Gateway / ECU Isolation)"]
        CAGE["Shielded Drone & Robotics Cage<br/>(Simplex Fallback Core + Perimeter E-Stop)"]
    end

    subgraph MON["Out-of-Band Passive Telemetry (NISTIR 8428)"]
        TAP["Dedicated Hardware Network TAPs<br/>(Zero Packet Loss, Zero Injection)"]
        AEGIS["Aegis Commons SOC & OT DFIR Historian Analytics"]
    end

    CORP <--> JUMP
    HIST_M --> CORP
    L3 -->|"One-Way Export"| DIODE --> HIST_M
    JUMP -. "Audited Maintenance Session Only" .-> L3
    L0 <-->|"Hardwired Physical Trip Loop"| SIS
    L1 & L2 -->|"Passive Inline Tap"| TAP --> AEGIS
    CAN & CAGE -->|"Isolated Telemetry Feed"| TAP
```

---

## Core Engineering & Pedagogical Workflows

### 1. Safe-Failure Verification & Safety-Security Co-Design (`SYS-322`, `CHU-6C4`, `CHU-6C5`)
- **SIS Non-Interference Gate:** Following NIST SP 800-82r3 Ch. 4.2.2, students must prove experimentally that proposed cybersecurity controls (e.g., OPC UA mutual TLS, firewall deep-packet inspection, or intrusion-prevention inline drops) do **not** introduce latency jitter exceeding millisecond protection-relay budgets or disable emergency HMI operator access.
- **STPA-Sec & Mechanical Failsafes:** Pairing the *Handbook of System Safety and Security* (Griffor, 2017) with non-digital failsafe engineering, teams perform Systems-Theoretic Process Analysis for Security (**STPA-Sec**) to prove that even under full Level 2 SCADA compromise, the segregated SIS island and hardwired mechanical limits hold the mini-substation inside safe voltage/thermal envelopes.
- **Bounded Deterministic Safety for Autonomous Drones:** Inside the shielded robotics cage, students test **Simplex / Bounded Deterministic Safety Architecture (BDSA)** patterns—wrapping an untrusted stochastic AI/vision navigation planner behind a deterministic flight-envelope verification monitor that triggers bumpless handover to a certified safe-hover/land controller upon sensor spoofing or hallucinated waypoints.

### 2. Automotive Bus Hardening & Intrusion Detection (`SYS-322`, `CHU-6C5`)
- Grounded in automotive bus fundamentals (Smith, 2016) strictly framed for defensive architecture, students instrument the hardware-in-the-loop CAN/CAN-FD testbench to demonstrate why unauthenticated broadcast arbitration allows bus-off and spoofed-frame injection, then build and benchmark **hardware gateway segmentation**, **SecOC (Secure Onboard Communication) MAC authentication**, and **timing-based CAN intrusion detection** that operates within strict real-time ECU memory and cycle budgets.

### 3. Six-Role OT Digital Forensics & Incident Response (`NISTIR 8428`)
- Rather than applying destructive IT containment ("isolate host immediately"), students rehearse the **NISTIR 8428** five-phase escalation model (*Routine -> Initial Identification -> Event Handling -> Cyber Incident Analysis & Response -> Post-Incident / Supervised Routine*) across six separated roles: `SOC`, `FCR` (Facility Control Room), `FMT` (Field Maintenance), `TST` (Technical Support), `MGT` (Management), and `IRT` (Incident Response Team).
- Forensic triage relies on **passive Network TAP packet captures**, **process-historian setpoint correlation** (detecting covert physical parameter drift), and **non-disruptive PLC ladder-logic checksum verification** rather than intrusive memory-dumping agents that crash real-time controllers.

---

## Physical Safety Interlocks & Containment Protocol

1. **Low-Voltage Scaled Electrics:** The electrical substation micro-twin operates strictly at extra-low/scaled safe laboratory voltages (`<= 48 V DC` / isolated instrument-transformer current loops) with arc-flash elimination and locked circuit breakers.
2. **Drone Cage Mechanical E-Stop:** Every entrance to the shielded drone/robotics cage features redundant palm-button Emergency Stops wired directly to safety relays and RF kill-transmitters, plus mandatory eye protection and propeller-guard requirements during flight tests.
3. **Zero External Connectivity:** No PLC, automotive CAN gateway, or drone telemetry transceiver is permitted to bridge onto campus Wi-Fi, public cellular networks, or external industrial control facilities.

---

## References & Bibliography

- Ackerman, P. (2021). *Industrial Cybersecurity: Efficiently Monitor the Cybersecurity Posture of Your ICS Environment* (2nd ed.). Packt Publishing, Birmingham, UK.
- Griffor, E. (Ed.). (2017). *Handbook of System Safety and Security: Cyber Risk and Risk Management, Cyber Security, Threat Analysis, Functional Safety, Software Systems, and Cyber Physical Systems*. Syngress / Elsevier, Cambridge, MA.
- Knapp, E. D., & Langill, J. T. (2014). *Industrial Network Security: Securing Critical Infrastructure Networks for Smart Grid, SCADA, and Other Industrial Control Systems* (2nd ed.). Syngress / Elsevier, Waltham, MA.
- Salfati, E., & Pease, M. (2022). *Digital Forensics and Incident Response (DFIR) Framework for Operational Technology (OT)* (NISTIR 8428). National Institute of Standards and Technology, Gaithersburg, MD. DOI: `10.6028/NIST.IR.8428`.
- Smith, C. (2016). *The Car Hacker's Handbook: A Guide for the Penetration Tester*. No Starch Press, San Francisco, CA.
- Stouffer, K., Pease, M., Tang, C., Zimmerman, T., Pillitteri, V., & Lightman, S. (2023). *Guide to Operational Technology (OT) Security* (NIST Special Publication 800-82 Rev. 3). National Institute of Standards and Technology, Gaithersburg, MD.
- Wolffenbuttel, T. (2026). *Operationalizing Epistemic Bifurcation: The Mathematical, Physical, and Psychological Synthesis of the Universal Sovereign Standard for Safety-Critical Cyber-Kinetic Systems* [Unpublished research manuscript]. Tiel, Netherlands. *(Cited as frontier conceptual reference alongside Sha's Simplex architecture.)*
