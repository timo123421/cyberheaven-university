---
title: "Track C: Silicon, Cyber-Physical Systems & Space Security"
program: "msc"
track: "C"
total_ects: 30
us_ch: 15.0
last_verified: "2026-12-29"
---

# M.Sc. FCAD — Track C: Silicon, Cyber-Physical Systems & Space Security

![Track C Silicon, Cyber-Physical Systems and Space Security](../../../assets/images/institution/track-c-silicon-cps.webp)

| Program | Track | Track Core ECTS | US CH (2:1) | Semester Split | Primary HeavenForge Labs | Signature Capstone Trajectory |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| M.Sc. FCAD | **Track C** | `30 ECTS` (`6 × 5`) | `15.0` | `S1`: `10 ECTS` (`6C1–6C2`) · `S2`: `20 ECTS` (`6C3–6C6`) | Silicon, Prometheus, OT/ICS, RF & Orbital, Foundry | Synthesized FPGA security block, CHERIoT compartment stack, or verified CPS safety-security shield |

---

## Track Mandate & 2031 Frontier Horizon

Software-only abstractions collapse whenever an adversary crosses the boundary into physical silicon, high-speed rack interconnects, industrial power substations, safety-critical vehicle buses, or low-Earth-orbit (LEO) radio links. By the time the 2027–2029 and 2029–2031 cohorts of CyberHeaven University's **M.Sc. in Frontier Cybersecurity & Autonomous Defense (FCAD)** take leadership roles across European semiconductor houses, sovereign AI compute operators, transmission system operators (TSOs), aerospace OEMs, and national defense laboratories, cyber-physical convergence will be the defining security perimeter.

**Track C (`30 ECTS` / `15.0 US CH` at exact `2:1`)** bridges physics-aware hardware engineering, capability-enforced computer architecture, rack-scale confidential AI infrastructure, deterministic industrial and mobility safety-security co-design, and non-terrestrial orbital communications. Rather than isolating hardware fault physics from operating-system memory models or separating IEC 62443 substation engineering from ISO 26262 / DO-326A functional safety, Track C enforces CyberHeaven University's **Math-to-Metal Traceability** and **Five-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`)** across all physical layers—from picosecond photon-induced transistor transients on decapsulated dies up to regenerative 6G Non-Terrestrial Network (NTN) base stations in LEO.

Every module operates strictly within air-gapped, physically shielded **HeavenForge Labs**—the **Silicon/Photonics & Side-Channel Lab**, **Prometheus Sovereign AI Cluster**, **OT/ICS & Autonomous Mobility Micro-Twin**, and **RF/5G-6G & Orbital Ground Station**—governed by CyberHeaven University's **EU Dual-Use Regulation (EU) 2021/821** Internal Compliance Programme (incorporating the November 20, 2026 Annex I replacement via **Commission Delegated Regulation (EU) 2026/2288**) and mandatory physical safety interlocks.

---

## Track C Curriculum Architecture (`30 ECTS`)

Track C accounts for `30 ECTS` of the `120 ECTS` M.Sc. FCAD single-student path (`20` Universal Core `CHU-501..504` + `30` Track C + `20` Cross-Track Seminars including at least one seminar outside Track C + `20` Graduate Residency `CHU-701` + `30` Thesis / Landmark Artifact `CHU-702`). Semester 1 establishes silicon physics and hardware capability foundations (`CHU-6C1`, `CHU-6C2`), unlocking four specialized Semester 2 systems modules (`CHU-6C3..6C6`):

| Sem | Code | Course Title | ECTS | US CH | Contact | AI Tier | HeavenForge Labs | Prerequisites |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :--- | :--- |
| S1 | [`CHU-6C1`](./chu-6c1.md) | Microarchitectural & Optical Fault Injection | 5 | 2.5 | `2-3-0` | **Tier 0** | Silicon | `CHU-500` |
| S1 | [`CHU-6C2`](./chu-6c2.md) | CHERI/CHERIoT Pure-Capability OS Porting | 5 | 2.5 | `2-3-0` | **Tier 0/1** | Silicon, Foundry | `CHU-500` |
| S2 | [`CHU-6C3`](./chu-6c3.md) | Confidential GPU & Rack-Scale Architecture | 5 | 2.5 | `2-3-0` | **Tier 1** | Prometheus, Silicon | `CHU-503`, `CHU-6C1` |
| S2 | [`CHU-6C4`](./chu-6c4.md) | Industrial Control & Energy Grid Security (IEC 62443) | 5 | 2.5 | `2-3-0` | **Tier 0/1** | OT/ICS | `CHU-501`, `CHU-6C2` |
| S2 | [`CHU-6C5`](./chu-6c5.md) | Automotive & Avionics Safety-Security Co-Design | 5 | 2.5 | `2-3-0` | **Tier 0/1** | OT/ICS, Silicon | `CHU-502`, `CHU-6C2` |
| S2 | [`CHU-6C6`](./chu-6c6.md) | 6G Non-Terrestrial & Orbital Networks | 5 | 2.5 | `2-3-0` | **Tier 0/1** | RF & Orbital | `CHU-501`, `CHU-6C1` |

---

## Track Dependency & Progression Graph

```mermaid
flowchart TB
    BRIDGE["CHU-500<br/>Pre-Term Diagnostic Bridge (0 ECTS)"]

    subgraph CORE["M.Sc. Universal Core (S1, 20 ECTS)"]
        C501["CHU-501<br/>Frontier Threat Calculus & Geopolitics"]
        C502["CHU-502<br/>Formal Assurance & Spec Science"]
        C503["CHU-503<br/>Autonomous Cyber Systems & Eval"]
        C504["CHU-504<br/>Research Methods & Dual-Use Gov."]
    end

    subgraph S1["Track C Foundations (S1, 10 ECTS)"]
        C6C1["CHU-6C1<br/>Microarchitectural & Optical Fault Injection<br/>(Tier 0 · Silicon Lab)"]
        C6C2["CHU-6C2<br/>CHERI/CHERIoT Pure-Capability OS Porting<br/>(Tier 0/1 · Silicon & Foundry)"]
    end

    subgraph S2["Track C Frontier Systems (S2, 20 ECTS)"]
        C6C3["CHU-6C3<br/>Confidential GPU & Rack-Scale Arch.<br/>(Tier 1 · Prometheus & Silicon)"]
        C6C4["CHU-6C4<br/>ICS & Energy Grid Security (IEC 62443)<br/>(Tier 0/1 · OT/ICS Micro-Twin)"]
        C6C5["CHU-6C5<br/>Automotive & Avionics Co-Design<br/>(Tier 0/1 · OT/ICS & Silicon)"]
        C6C6["CHU-6C6<br/>6G NTN & Orbital Networks<br/>(Tier 0/1 · RF & Orbital)"]
    end

    subgraph CAP["Seminars & Capstone (S2–S4, 70 ECTS)"]
        SEM["4× Cross-Track Seminars (20 ECTS)<br/>(>=1 outside Track C, e.g. Track D/B/F)"]
        RES["CHU-701 Graduate Residency (20 ECTS)"]
        THESIS["CHU-702 Thesis / Landmark Artifact (30 ECTS)"]
    end

    BRIDGE --> CORE
    BRIDGE --> C6C1
    BRIDGE --> C6C2
    C503 --> C6C3
    C6C1 --> C6C3
    C501 --> C6C4
    C6C2 --> C6C4
    C502 --> C6C5
    C6C2 --> C6C5
    C501 --> C6C6
    C6C1 --> C6C6
    C6C3 --> SEM
    C6C4 --> SEM
    C6C5 --> SEM
    C6C6 --> SEM
    SEM --> RES --> THESIS
```

---

## HeavenForge Physical Infrastructure & Safety Boundaries

Track C makes the heaviest physical-facility demands of any M.Sc. specialization and integrates four physically segmented HeavenForge facilities:

- **Silicon/Photonics & Side-Channel Lab (`CHU-6C1`, `CHU-6C2`, `CHU-6C3`, `CHU-6C5`):** Shielded workbenches for electromagnetic and optical/laser fault injection (EMFI/LFI) with Class-1 interlocked optical enclosures, differential power analysis (DPA/CPA) oscilloscopes, FPGA development platforms synthesizing CHERI/CHERIoT Ibex and OpenTitan-class roots of trust, and hardware security sensor evaluation rigs.
- **Prometheus Sovereign AI & Fuzzing Cluster (`CHU-6C3`):** Local Intel TDX and AMD SEV-SNP confidential-computing hosts paired with NVIDIA Hopper/Blackwell GPU-CC nodes for measuring PCIe/NVLink trust-boundary overhead, remote attestation chains, and host-vs-guest failure modes (including SGLang inside-out and SEV-SNP outside-in threat modeling).
- **OT/ICS & Autonomous Mobility Micro-Twin (`CHU-6C4`, `CHU-6C5`):** Physically isolated industrial PLCs, a scaled IEC 62443 / IEC 61850 electrical substation twin with independent Safety Instrumented System (SIS) hardware interlocks, an ISO 26262 / ISO/SAE 21434 CAN-FD/Automotive Ethernet bench, and an enclosed robotics/avionics HIL rig.
- **RF/5G-6G & Orbital Ground Station (`CHU-6C6`):** Anechoic RF test chamber, software-defined radio (SDR) testbeds, private 5G/6G Standalone (SA) core, and rooftop CubeSat ground station operating strictly within licensed institutional spectrum allocations and Faraday-contained RF paths for adversarial link experiments.

---

## Cross-Track Synergy & Capstone Modalities

To prevent hardware-software-legal silos, Track C students select `20 ECTS` of Cross-Track Seminars (`CHU-6S1..6S6` or cross-track electives from other tracks, with at least one outside Track C). Recommended pairings include **Track D** (`CHU-6D1` seL4 verification or `CHU-6D3` hypervisor/TEE model checking) for formal silicon-to-kernel proofs, **Track B** (`CHU-6B2` constant-time hardware/software PQC) for masked FPGA accelerators, and **Track F** (`CHU-6F1` comparative cyber law) for EU Cyber Resilience Act (CRA), NIS2/Cbw, and UNECE R155 regulatory alignment.

- **Research Modality (`CHU-701` + `CHU-702`):** Targets IEEE S&P, USENIX Security, ACM CCS, CHES, SOSP/OSDI, or NDSS with a reproducible artifact—such as a novel optical fault detector synthesized on FPGA, a verified CHERIoT Rust safety-critical RTOS subsystem, an independent confidential NVLink/B200 telemetry study, or a 3GPP Release 19/20 regenerative NTN handover authentication proof.
- **Principal Engineer Modality (`CHU-701` + `CHU-702`):** Embeds with a European semiconductor supplier, grid TSO, automotive/aerospace Tier-1 OEM, or satellite operator to ship hardened production deliverables audited against IEC 62443, ISO/SAE 21434, DO-326A/ED-202A, EUCC High, EU CRA (CE conformity active December 11, 2027), and SLSA v1.2 (`Build L3` + `Source L3/L4` two-party review).
