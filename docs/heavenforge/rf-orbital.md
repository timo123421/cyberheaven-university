---
title: "RF / 5G–6G & Orbital Ground Station"
last_verified: "2026-12-29"
---

# 4. RF / 5G–6G & Orbital Ground Station

**Faraday-Shielded Anechoic Chamber, Software-Defined Radio (SDR), Private 5G/6G Standalone Core, and Licensed Rooftop CubeSat Ground Station.**

![RF Anechoic Chamber 5G 6G Core and Rooftop CubeSat Ground Station](../assets/images/institution/lab-rf-orbital.webp)

Modern defense, logistics, energy synchronization, and civilian telecommunications rely on wireless, cellular, GNSS timing, and non-terrestrial orbital links whose security cannot be taught purely at Layer 3+. Yet transmitting spoofed GNSS timing frames, rogue cellular base-station beacons, or uncoordinated satellite commands into open European spectrum is both illegal and hazardous to aviation, maritime, and emergency communications. The **RF / 5G–6G & Orbital Ground Station** resolves this tension by combining a **certified Faraday-shielded RF anechoic chamber** for active adversarial wireless testing with a **legally licensed rooftop CubeSat ground station** for passive telemetry reception and authorized orbital experimentation (`NET-211`, `SYS-322`, `PHY-231`, `ELC-401`, `ELC-407`, `CHU-6C6`).

---

## Facility & RF Instrumentation Specification

| Subsystem | Technical Specification | Regulatory & Containment Regime | Indicative CapEx Basis |
| :--- | :--- | :--- | :--- |
| **RF Anechoic Chamber** | Welded steel/copper Faraday enclosure (`>= 100 dB` RF shielding effectiveness target across `100 MHz–40 GHz`, illustrative) lined with carbon-loaded pyramidal RF absorber wedges; filtered power & fiber-only waveguide penetrations; door-interlock RF power cutoff | **Zero radiated egress** — mandatory enclosure for all active jamming, GNSS spoofing, and rogue-gNodeB protocol resilience experiments | Core chamber fit-out *(structural slab & HVAC excluded)* |
| **Software-Defined Radio (SDR) & Signal Analysis Benches** | Multi-channel coherent SDR transceivers (USRP-class / full-duplex IQ capture), vector signal generators, spectrum analyzers, precision rubidium/OCXO timing references, optical covert-channel rigs | Conducted coaxial attenuator loops for benchtop labs; radiated tests strictly inside closed anechoic chamber | Illustrative estimate |
| **Private 5G / 6G Standalone (SA) Core** | Containerized open-source 3GPP 5G SA Service-Based Architecture (`AMF`, `SMF`, `AUSF`, `UDM`, `UPF`) + SDR/small-cell gNodeB testbed + 6G Non-Terrestrial Network (NTN) channel-delay/Doppler emulators | Strictly private experimental PLMN IDs inside shielded chamber or conducted RF cables; zero leakage to public MNO bands | Illustrative estimate |
| **Rooftop CubeSat Ground Station** | Motorized azimuth/elevation tracking rotators, VHF/UHF Yagi & S/X-band parabolic dish array, LNA/filtering front-ends, hardware RF patch panel enforcing physical TX/RX lockouts | **Dutch Telecom / Spectrum Licensing:** Operates strictly under **Rijksinspectie Digitale Infrastructuur (RDI)** experimental/amateur-satellite licenses and ITU coordination; receive-only default unless physical TX key authorized | Illustrative estimate |
| **Indicative CapEx (Q4 2026)** | **`$2.4M`** Launch (`200–400` students) / **`$4.6M`** Full Scale (`800–1,200` students) | Equipment & RF fit-out only (building/rooftop civil works excluded) | **Illustrative estimate** |

---

## Shielded Chamber vs. Licensed Rooftop Architecture

The critical safety invariant of the RF & Orbital Lab is an **unbridgeable physical separation** between active adversarial RF experimentation (strictly inside the interlocked Faraday anechoic chamber or cabled coaxial loops) and external rooftop transmissions (governed by RDI spectrum permits and receive-only hardware interlocks):

```mermaid
flowchart TB
    subgraph CHAMBER["Zone A1 — Faraday-Shielded RF Anechoic Chamber (Interlocked Active Test Enclave)"]
        DOOR["Door Interlock Switch<br/>(Instant RF Amp Power-Off if Opened)"]
        GNB["Private 5G/6G SA Core + gNodeB<br/>(SUPI/SUCI, 5G-AKA, Network Slicing)"]
        GNSS_SIM["Synthetic GNSS / Timing Channel Emulator<br/>(Controlled Spoofing & Anti-Spoof Receiver Tests)"]
        NTN["6G NTN Doppler / Delay Channel Emulator &<br/>CubeSat Flatsat Engineering Model"]
        SDR["Coherent SDR Benches & Spectrum Analyzers"]
        DOOR ==>|"Hard RF Kill"| GNB & GNSS_SIM & NTN
        SDR <-->|"Contained Chamber Waveguides"| GNB & GNSS_SIM & NTN
    end

    subgraph CONSOLE["Fiber-Optic Control Room (Zero Copper RF Feedthroughs)"]
        CTRL["Air-Gapped RF Orchestration & IQ Telemetry Capture"]
        KEY["Physical TX Authorization Keyswitch<br/>(RDI License Officer Co-Sign Required)"]
    end

    subgraph ROOF["Zone R — Licensed Rooftop CubeSat Ground Station (External Spectrum)"]
        RX["Receive-Only Telemetry Path (Default)<br/>(Passive LEO Weather / Open Amateur CubeSat Downlinks)"]
        TX["Authorized Uplink Path (Key-Locked)<br/>(Licensed CHU Experimental CubeSat Only — RDI / ITU Permit)"]
        DISH["Motorized Az/El VHF/UHF & S/X-Band Tracking Dish"]
        RX <--> DISH
        TX -. "Physically Disconnected Unless Licensed Pass" .-> DISH
    end

    CTRL <-->|"Optical Fiber Waveguide Only"| CHAMBER
    CTRL --> RX
    KEY -. "Explicit Permit Window + Frequency Guard" .-> TX
```

---

## Core Curricular & Research Experiments

### 1. Signal Physics, SDR & Wireless Protocol Hardening (`NET-211`, `PHY-231`)
- Grounded in Fourier analysis and complex IQ baseband processing, undergraduate students build deterministic digital demodulators in Rust/Python, examine physical-layer modulation vulnerabilities across Wi-Fi, Bluetooth, and low-power wireless sensor networks, and validate authenticated hopping and cryptographic frame-integrity defenses inside cabled coaxial rigs and the anechoic chamber.

### 2. Private 5G/6G Standalone (SA) Core & Network Slicing Security (`NET-211`, `CHU-6C6`)
- Drawing on 3GPP 5G security architecture (Liyanage et al., 2018), students deploy and audit a full private 5G SA core—verifying **SUPI/SUCI** asymmetric subscriber-identifier concealment against legacy IMSI-catcher downgrade vectors, inspecting **5G-AKA** mutual authentication state machines, and testing mutual-TLS + OAuth 2.0 token isolation across **Service-Based Architecture (SBA)** network functions and Multi-Access Edge Computing (MEC) slices.
- Graduate teams in `CHU-6C6` extend the testbed with **6G Non-Terrestrial Network (NTN)** latency and Doppler emulators to study handover authentication and post-quantum key-exchange overhead (`FIPS 203` ML-KEM / `HQC`) over constrained satellite links.

### 3. GNSS Resilience & CubeSat Link Security (`SYS-322`, `ELC-407`, `CHU-6C6`)
- **Contained GNSS Anti-Spoofing:** Inside the closed anechoic chamber (zero external radiation), students feed synthetic multi-constellation GNSS signals into maritime/aviation timing receivers to test clock-drift detection, multi-antenna angle-of-arrival verification, and **Galileo OSNMA** cryptographic navigation-message authentication.
- **CubeSat Flatsat & Rooftop Ground Station:** Students first validate CCSDS Space Data Link Security (**SDLS**) authenticated telecommand encryption, replay counters, and radiation-tolerant command safing on a tabletop CubeSat **Flatsat** inside the lab before receiving passive downlinks (or, under formal RDI/ITU licensing, communicating with an authorized CHU university CubeSat mission) from the rooftop ground station.

---

## Spectrum Licensing, Physical Interlocks & Export Compliance

1. **Strict Dutch & EU Spectrum Compliance:** Any external transmission from the rooftop ground station requires an active frequency authorization from the Dutch **Rijksinspectie Digitale Infrastructuur (RDI)** and ITU satellite coordination. Unauthorized radiation outside the Faraday chamber is physically prevented by air-gapped RF routing, door-interlocked amplifier cutoffs, and continuous exterior spectrum-leakage monitors.
2. **Zero Active Interference Against Real Satellites or Cellular Networks:** All active jamming-resilience, rogue-base-station, and GNSS-spoofing labs are **strictly prohibited** from connecting to external antennas and occur exclusively over shielded coaxial cables or inside the locked anechoic chamber.
3. **EU Dual-Use Screening (`Reg. (EU) 2021/821` & `Del. Reg. (EU) 2026/2288`):** High-performance wideband SDR firmware, space-qualified cryptographic telecommand modules, and phased-array beamforming software touch **Annex I Categories 5, 7, and 9**; all international collaborations and visiting researchers undergo pre-entry screening under CHU's [Dual-Use Export Compliance ICP](export-compliance.md).

---

## References & Bibliography

- European Union Agency for the Space Programme (EUSPA). (2023). *Galileo Open Service Navigation Message Authentication (OSNMA) Signal-in-Space Interface Control Document*. Publications Office of the European Union, Luxembourg.
- Liyanage, M., Ahmad, I., Abro, A. B., Gurtov, A., & Ylianttila, M. (Eds.). (2018). *A Comprehensive Guide to 5G Security*. John Wiley & Sons, Hoboken, NJ.
- Kühnapfel, N., Preußler, S., Noppel, M., Schneider, T., Rieck, K., & Wressnegger, C. (2021). *LaserShark: Establishing Fast Bidirectional Communication into Air-Gapped Systems*. *Proceedings of the 37th Annual Computer Security Applications Conference (ACSAC '21)*, pp. 796–811. DOI: `10.1145/3485832.3485911`.
- Sauter, M. (2021). *From GSM to LTE-Advanced Pro and 5G: An Introduction to Mobile Networks and Mobile Broadband* (4th ed.). John Wiley & Sons, Chichester, UK.
- Consultative Committee for Space Data Systems (CCSDS). (2020, February). *Space Data Link Security Protocol — Extended Procedures* (CCSDS 355.1-B-1). CCSDS Secretariat, Washington, DC.
- Zheng, J., & Jamalipour, A. (2009). *Wireless Sensor Networks: A Networking Perspective*. Wiley-IEEE Press, Hoboken, NJ. ISBN `978-0-470-16763-2`.
