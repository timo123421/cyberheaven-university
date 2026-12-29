---
code: "CHU-6C6"
title: "6G Non-Terrestrial & Orbital Networks"
program: "msc"
semester: 2
discipline: "MSC-C"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "RF & Orbital"
prerequisites:
  - "CHU-501"
  - "CHU-6C1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped 5G/6G NTN Protocol & Space Security Exam": 25
  "Orbital Link, Regenerative NTN & Ground-Station Lab": 45
  "RF Chamber & Orbital Architecture Oral Defence": 20
  "Weekly 3GPP/CCSDS Protocol & SDR Telemetry Studios": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6c6.webp"
last_verified: "2026-12-29"
---

# `CHU-6C6`: 6G Non-Terrestrial & Orbital Networks

![CHU-6C6 6G Non-Terrestrial and Orbital Networks](../../../assets/images/courses/chu-6c6.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track C) | Semester 2 (Year 1) | `MSC-C` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Hybrid) | RF & Orbital | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Space infrastructure has ceased to be an isolated aerospace enclave operated behind proprietary waveforms and security-by-obscurity. By 2029–2031, Low-Earth-Orbit (LEO) mega-constellations, Medium- and Geostationary-Earth-Orbit (MEO/GEO) backhaul relays, High-Altitude Platform Systems (HAPS), and direct-to-device **5G-Advanced and 6G Non-Terrestrial Networks (NTN)** will form a unified **Space-Air-Ground Integrated Network (SAGIN)** carrying sovereign European communications, maritime and aviation safety telemetry, autonomous mobility positioning, and critical energy-grid timing synchronization (GNSS/Galileo). Yet empirical security audits reveal a stark vulnerability chasm: landmark research such as *Space Odyssey* (Willbold et al., IEEE S&P 2023) demonstrated that real-world operational satellite firmware frequently lacks basic access control, memory protection, and authenticated telecommand verification, relying instead on fragile obscurity assumptions that commodity Software-Defined Radios (SDRs) and low-cost ground dishes have permanently invalidated.

At the cellular standards frontier, **3GPP Releases 17 through 20** are fundamentally rewriting orbital trust boundaries under **3GPP TS 33.501** (*Security Architecture and Procedures for 5G System*):
- **Release 17 & Release 18 (5G-Advanced Transparent NTN):** Satellites initially operated as transparent "bent-pipe" RF repeaters forwarding signals between User Equipment (UE) and terrestrial NTN Gateways, allowing standard 5G-AKA / EAP-AKA' authentication and SUPI/SUCI privacy directly with the terrestrial 5G Core (3GPP SA3 `TR 33.700-28`), while Release 18 expanded Ka-band operation, TN-NTN mobility, and post-quantum cryptographic flexibility.
- **Release 19 (Regenerative Payloads & Store-and-Forward):** Placing an actual **gNB base station onboard the satellite** moves Access Stratum (`AS`) termination, \(K_{gNB}\) key material, radio resource scheduling, and inter-satellite link (ISL) routing directly into physically exposed, radiation-stressed, power-constrained orbital silicon—shattering the terrestrial assumption that base stations sit behind controlled physical perimeters.
- **Release 20 & 6G SAGIN:** Introduces native AI/ML-assisted beam management and positioning security, multi-orbit LEO/MEO/GEO/HAPS seamless roaming under extreme Doppler shift (`+-40 kHz` in Ka/S-band LEO passes) and high round-trip propagation latency (`25–600 ms`), virtualized NFV/cloud-native orbital edge slices, and post-quantum key-agreement resilience against long-horizon "harvest-now, decrypt-later" RF interception.

`CHU-6C6` trains M.Sc. Track C engineers to secure non-terrestrial cellular cores, orbital Telemetry, Tracking, and Command (**TT&C**) links (**CCSDS 355.0-B Space Data Link Security**), resilient GNSS/timing receivers (**Galileo OSNMA**), and radiation-plus-adversary-hardened flight software. Executed strictly inside CyberHeaven University's **RF/5G-6G & Orbital Ground Station Lab** (Faraday-shielded RF anechoic chamber, cabled SDR testbeds, private 5G/6G Standalone SA core, and rooftop passive/licensed CubeSat ground station), students build authenticated NTN and CCSDS SDLS link stacks, formally analyze handover and downgrade attacks, stress-test physical/protocol resilience inside shielded chambers, and design compliance dossiers spanning **NIST IR 8270**, **EU NIS2**, **EU Space security governance**, and **EU Dual-Use Reg. (EU) 2021/821**.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable graduate core of `CHU-6C6` (`>= 84%` of course content) and remain invariant across annual `<= 18%` Living Syllabus refreshes:

1. **ILO-1 (5G/6G Core & NTN Security Architecture):** Formally analyze cellular authentication evolution (`1G` cleartext -> `2G` GSM one-way auth -> `3G` UMTS mutual AKA -> `4G` LTE EPS-AKA -> **3GPP TS 33.501** 5G-AKA / EAP-AKA' and hierarchical key tree $K \to K_{AUSF} \to K_{SEAF} \to K_{AMF} \to K_{gNB}$), SUPI/SUCI subscriber privacy, Service-Based Architecture (`SBA`) TLS/OAuth2 isolation, **Cloud-RAN / RANaaS**, SDN/NFV end-to-end network slicing (`eMBB` / `URLLC` / `mMTC`), heterogeneous WiFi/LiFi/5G–NTN roaming mutual authentication, and legacy `2G/3G/4G -> 5G` bidding-down/downgrade surfaces.
2. **ILO-2 (Transparent vs. Regenerative Orbital Trust Boundaries):** Compare security models of **3GPP Release 17/18 transparent payloads** against **Release 19/20 regenerative onboard gNBs**, store-and-forward relays, and optical/RF Inter-Satellite Links (ISLs), formally deriving key-isolation, rapid LEO beam-handover authentication, and onboard compromise containment invariants.
3. **ILO-3 (Space Data Link Security & Orbital Flight-Software Hardening):** Implement and verify **CCSDS 355.0-B Space Data Link Security (SDLS)** authenticated encryption (AES-GCM / authenticated telecommand framing, anti-replay sequence numbers, and ground-to-orbit key-management protocols) while remediating real-world satellite firmware failure modes (unauthenticated TT&C, missing command-access control, and Single-Event Upset `SEU` fault interactions from `CHU-6C1`).
4. **ILO-4 (RF Physical-Layer Security & Resilient PNT/GNSS):** Analyze physical-layer security techniques (wiretap channels, artificial noise, massive-MIMO/beamforming spatial secrecy complementing upper-layer cryptography), jamming, narrowband/chirp interference, rogue base-station/IMSI-catcher mechanics, Doppler/latency impacts on cryptographic handshakes, and Positioning, Navigation, and Timing (**PNT**) spoofing—engineering multi-constellation consistency checks and cryptographic **Galileo OSNMA** authentication.
5. **ILO-5 (Shielded SDR & Private 5G/6G NTN Experimental Verification):** Construct, instrument, and red-team a cabled/anechoic-chamber private 5G/6G SA NTN link emulator paired with a CubeSat SDLS TT&C ground-station loop, measuring handover latency, authenticated telecommand overhead, and physical-layer anomaly detection accuracy under strict RF containment and spectrum law.
6. **ILO-6 (Space Risk Governance, Spectrum Law & Dual-Use Export Control):** Apply **NIST IR 8270** commercial-satellite risk management, ITU/national RF licensing law, European critical-infrastructure resilience (**EU NIS2 / Dutch Cbw** telecom and space-ground-station obligations), and **EU Dual-Use Regulation (EU) 2021/821** controls governing satellite encryption, propulsion/TT&C telemetry, and space-qualified hardware.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped 5G/6G NTN & Space Security Exam + Weekly Studios | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-3`, `ILO-4` | Orbital Link & NTN Signature Lab (`Build`, `Prove`) + Exam | Cybersecurity Implementer, Cybersecurity Researcher |
| `ILO-5` | Orbital Link & NTN Signature Lab (`Break`, `Defend`) + Oral Defence | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-6` | Orbital Link & NTN Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-501` (Frontier Threat Calculus & Geopolitics, Semester 1):** Supplies geopolitical conflict calculus, counter-space strategic deterrence analysis, and critical-infrastructure dependency modeling essential to orbital network defense.
- **`CHU-6C1` (Microarchitectural & Optical Fault Injection, Semester 1):** Supplies physical fault-injection physics and radiation/optical bit-flip countermeasure engineering directly bridging terrestrial LFI/EMFI fault models to orbital Single-Event Upsets (SEUs) and onboard tamper resistance.

### Math-to-Metal Traceability Chain

`CHU-6C6` links orbital mechanics, RF link-budget physics, and cellular key-derivation algebra directly to SDR waveforms and flight-computer C/Rust code:

1. **Orbital Mechanics & Relativistic Doppler Calculus $\to$ Handover & Crypto Timing:** A LEO satellite at `550 km` altitude orbits at `v ~ 7.59 km/s`, producing maximum S/Ka-band Doppler shifts $\Delta f = \pm (v/c) f_c \cos\theta$ and `5–10 minute` pass durations; frequent gNB-to-gNB handovers across multi-millisecond propagation delays dictate fast 3GPP key-derivation ($K_{gNB}^*$) and pre-authentication state machines so handovers neither drop sessions nor permit replay.
2. **Friis Link Budget & Jamming-to-Signal Ratio ($J/S$) $\to$ Physical-Layer Detection:** Computing $P_r = P_t + G_t + G_r - L_{\text{FSPL}} - L_{\text{atm}}$ and spreading processing gain quantifies exactly how much terrestrial jamming power overwhelms an LEO uplink/downlink—driving spread-spectrum, adaptive nulling, and SNR/C/N0 anomaly detectors on ground receivers.
3. **3GPP Key-Derivation Trees & CCSDS SDLS Nonce Space $\to$ Replay-Free Orbital Commands:** Formalizing 5G-AKA / SUCI ECIES (and PQC hybrid ML-KEM evolution) alongside CCSDS 355.0-B AES-GCM 32/64-bit anti-replay sequence counters prevents both passive subscriber tracking and replayed de-orbit/safe-mode telecommands across multi-year mission lifetimes.
4. **SEU Radiation Faults + Adversarial Fault Models (`CHU-6C1`) $\to$ Space-Qualified Recovery:** Combining `CHU-6C1` triple-modular/Hamming-distance FSM hardening with CCSDS authenticated safe-mode recovery guarantees that neither cosmic-ray bit flips nor adversarial malformed frames permanently brick an unserviceable orbital asset.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours), `CHU-6C6` integrates cellular 5G/6G security, space data links, RF chamber experiments, and space governance across 16 weeks:

| Week | Module Topic & Orbital/6G Security Theory | RF & Orbital Lab Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Evolution of Cellular & Space Networks (`2G/3G/4G -> 5G/6G` Sauter Progression), SAGIN Architecture & Legal RF Spectrum Safety Mandate | RF Anechoic Chamber & spectrum-compliance clearance; baseline passive SDR capture of authorized synthetic/beacon test signals | Lab RF Compliance Clearance + Studio 1 |
| 2 | 3GPP TS 33.501 Core Security Architecture: 5G-AKA / EAP-AKA', Key Hierarchy, SUPI/SUCI Privacy & Bidding-Down / Downgrade Surfaces | Bring up isolated private 5G Standalone (SA) core (Open5GS/srsRAN or equivalent) over cabled RF attenuators; capture NAS/AS handshakes | Studio 2 (5G SA Cabled Trace) |
| 3 | Service-Based Architecture (SBA), Cloud-RAN / RANaaS, SDN/OpenFlow & ETSI NFV MANO Isolation, Multi-Tenant Slicing (`eMBB`/`URLLC`/`mMTC`) & Heterogeneous Roaming | Audit SBA mTLS/OAuth2 token boundaries and NFV/URLLC slice isolation inside the private 5G/6G SA lab core; verify zero cross-slice leakage & WiFi/NTN handoff auth | Problem Set 1 (SBA & Slice Isolation) |
| 4 | 3GPP Release 17 & 18 Transparent NTN Architecture: Channel Delay, Doppler Compensation, TN-NTN Mobility & SA3 `TR 33.700-28` | Configure RF channel emulator with synthetic LEO propagation delay (`25–40 ms`) and Doppler profile on cabled 5G SA link; measure AKA stability | Studio 3 (LEO Channel Emulation) |
| 5 | 3GPP Release 19 Regenerative Payloads (Onboard gNB): Shifted \(K_{gNB}\) Trust Boundaries, Store-and-Forward & Inter-Satellite Links (ISL) | Model onboard gNB compromise containment and rapid LEO beam-handover key-refresh state machine in isolated lab testbed | Signature Lab Milestone 1 (Regen NTN) |
| 6 | 3GPP Release 20 & 6G SAGIN Frontier: Multi-Orbit LEO/MEO/GEO/HAPS Roaming, AI/ML Beam-Security & Post-Quantum SUCI/AKA Evolution | Prototype hybrid ML-KEM (`FIPS 203`) key-encapsulation profile for SUCI/ISL session setup; benchmark frame-size & handover overhead | Problem Set 2 (PQC Handover Budget) |
| 7 | Satellite Bus & Firmware Security (*Space Odyssey* IEEE S&P 2023 Lessons): Flat Bus Architectures, Missing Access Control & Safe-Mode Recovery | Audit an intentionally vulnerable synthetic CubeSat On-Board Computer (OBC) firmware image in isolated Foundry/RF-Lab simulator | Studio 4 (Synthetic CubeSat Audit) |
| 8 | CCSDS Space Data Link Security (`CCSDS 355.0-B` SDLS): TC/TM/AOS Framing, AES-GCM Security Associations, Anti-Replay & Extended Procedures | Implement CCSDS 355.0-B SDLS authenticated encryption and anti-replay state machine in Rust/C for the synthetic CubeSat TT&C loop | Mid-Term Tier 0 5G/6G & Space Exam |
| 9 | Orbital Key Management & Ground-Station Security: Re-Keying Across Blackout Windows, HSM Ground Bridges & Zero-Trust Mission Control | Build split-custody ground-station command-signing workflow (two-party command approval) with deterministic key-rollover protocol | Signature Lab Milestone 2 (SDLS & Keying) |
| 10 | Constrained Wireless & IoT-over-NTN Security: Low-Power MAC Constraints, Sybil/Replay Threats & CubeSat Swarm Authentication | Evaluate lightweight authenticated telemetry protocols for constrained IoT-over-NTN endpoints under packet-loss & power budgets | Problem Set 3 (Constrained NTN Crypto) |
| 11 | RF Physical-Layer Security & Threats (Shielded Chamber Only): Wiretap Channels, Beamforming/MIMO Spatial Secrecy, Jamming ($J/S$ Calculus), Rogue gNB & Signal-Anomaly Detection | Inside Faraday-cabled testbed, inject synthetic broadband/narrowband interference & rogue-cell beacons; evaluate beamforming spatial secrecy & calibrate C/N0 + timing-advance IDS | Signature Lab Milestone 3 (RF IDS) |
| 12 | Resilient PNT & GNSS Security: Spoofing/Meaconing Physics, Multi-Constellation Consistency & Cryptographic **Galileo OSNMA** Verification | Implement Galileo OSNMA cryptographic navigation-message verifier + clock-drift / Doppler consistency check on synthetic GNSS IQ captures | Studio 5 (GNSS/OSNMA Verification) |
| 13 | Radiation Single-Event Upsets (SEU) & Adversarial Fault Intersection (`CHU-6C1`): Watchdog Timers, EDAC Memory & Fault-Safe Telecommand | Inject synthetic bit-flips into the simulated CubeSat OBC state machine during SDLS command reception; verify fail-safe recovery without lockout | Studio 6 (SEU & Safe-Mode Drill) |
| 14 | Commercial Space Risk Management (`NIST IR 8270`), Ground-Segment Supply Chain (`SLSA v1.2`) & Pre-Launch Flight-Software Attestation | Complete NIST IR 8270 risk profile and SLSA v1.2 Build L3 / Source L4 provenance package for the CubeSat OBC + NTN gateway stack | Signature Lab Freeze (`Build` + `Prove`) |
| 15 | **Orbital & 6G NTN Crucible (`Break` & `Defend`):** Peer Cabled-RF Rogue-Cell, Telecommand Replay, GNSS Spoof & Handover Stress | Swap synthetic NTN/CubeSat stacks with peer Break-team inside shielded RF chamber/cabled testbed; execute 48h stress & patching cycle | 48-Hour Orbital Link Breach & Patch Report |
| 16 | Space Governance, Spectrum Law & Dual-Use Controls (`Litigate`): ITU/National Licensing, EU NIS2 Telecom/Space, EU 2021/821 & Mock Vivas | Draft NIST IR 8270 mission-assurance sign-off, EU NIS2 telecom/ground-station incident notice, and EU 2021/821 export memo; run practice vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = independent review and chamber calibration; Weeks 18–20 = Tier 0 Air-Gapped 5G/6G NTN Exam and 30-minute individual RF Chamber & Orbital Architecture Oral Defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6C6` is the **Orbital Link, Regenerative NTN & Ground-Station Security Lab**, conducted strictly inside CyberHeaven University's Faraday-shielded **RF/5G-6G & Orbital Ground Station Lab** using cabled RF channel emulators, anechoic-chamber antennas, an isolated private 5G/6G SA core, and a synthetic CubeSat flatsat/OBC emulator (zero unlicensed over-the-air emissions and zero interaction with live satellites).

### Build

Students architect and deploy a unified **Hardened 6G-NTN & CubeSat Mission Stack** spanning ground segment, emulated LEO RF link, and orbital payload:

1. **CCSDS 355.0-B SDLS Telecommand/Telemetry Engine:** Implemented in memory-safe Rust (`#![no_std]`-compatible for OBC flight software), providing AES-256-GCM authenticated encryption for Telecommand (`TC`) and Telemetry (`TM`) frames, strict 64-bit monotonic anti-replay sequence counters, cryptographic command-privilege tiers (routine telemetry vs. two-party signed orbital/re-keying commands), and authenticated fail-safe safe-mode entry.
2. **Emulated Regenerative NTN 5G/6G Link & Core Slice:** Configures a cabled private 5G/6G SA testbed routed through a hardware/SDR LEO channel emulator (injecting `30 ms` RTT and synthetic Doppler profiles), enforcing **3GPP TS 33.501** SUCI privacy, strict SBA mTLS/OAuth2 slice isolation, and a prototype hybrid **FIPS 203 ML-KEM** post-quantum key-establishment extension for ISL/re-keying sessions.
3. **Physical-Layer RF & Resilient PNT Monitor:** Builds an SDR-backed passive receiver monitoring $C/N_0$, Doppler-curve linearity, timing-advance anomalies (detecting rogue terrestrial/aerial base stations and synthetic GNSS spoofing), and cryptographic **Galileo OSNMA** TESLA key-chain verification on recorded/emulated GNSS IQ files.

### Prove

Before adversarial chamber testing, students deliver four formal and analytical proofs:

1. **CCSDS SDLS Anti-Replay & Nonce-Exhaustion Proof:** Prove that under maximum mission telecommand rates and unexpected OBC cold-reboots (preserving high-order boot-epoch counters in radiation-hardened FRAM/NVM simulation), AES-GCM `(key, IV)` pairs can never repeat across a 7-year LEO mission lifetime, eliminating catastrophic nonce-reuse forgery.
2. **Regenerative-gNB Compromise Containment Proof:** Model a compromised onboard Release 19 regenerative gNB in an adversarial key-hierarchy graph, proving that forward/backward secrecy and core-network slice isolation prevent compromise of one orbital node from exposing NAS credentials (\(K_{AMF}\)/\(K_{NAS}\)) or unrelated terrestrial slices.
3. **Doppler-Bounded Handover & PQC Latency Proof:** Analytically bound total LEO beam-handover authentication latency (including propagation RTT, hybrid ML-KEM encapsulation, and signaling frames) to prove seamless connectivity before radio-link failure timers expire.
4. **GNSS Spoofing Residual Proof:** Derive the joint detection boundary combining cryptographic Galileo OSNMA authentication with physical Doppler/clock-drift kinematic consistency, quantifying time-to-detect against both naive signal-power overpowering and covert time-aligned meaconing.

### Break

In Week 15's 48-hour **Orbital & 6G NTN Crucible**, peer Break-teams evaluate a competing team's stack strictly over cabled/anechoic-chamber links inside the shielded RF Lab:

1. **Telecommand Replay, Downgrade & Reboot-Counter Attack:** Capture valid synthetic CubeSat TC frames on the cabled downlink/uplink tap, trigger a simulated SEU OBC reboot, and attempt to replay pre-reboot commands or inject unauthenticated legacy clear-mode frames (testing against *Space Odyssey*-class fallback flaws).
2. **Rogue Base-Station & Bidding-Down Probe (Cabled RF Only):** Introduce a synthetic rogue SDR cell on the cabled testbed broadcasting higher signal strength and advertising unprotected legacy cipher/null-encryption profiles (`EEA0`/`NEA0` misuse) to verify whether UE/NTN policy rejects downgrade and triggers RF IDS alarms.
3. **Synthetic GNSS Spoofing & Jamming Stress:** Inject calibrated synthetic IQ spoofing trajectories and narrowband interference inside the cabled channel emulator to test whether the PNT monitor flags spoofed timing/position before mission scheduling accepts corrupted ephemeris or timestamps.
4. **NFV/SBA Slice Boundary & DoS Handover Flood:** Flood the emulated regenerative NTN gateway with malformed attach/handover signaling bursts to test whether signaling exhaustion starves high-priority emergency telemetry slices.

### Defend

Teams remediate every verified finding across flight software, NTN core, and SDR detection layers:

- **Zero Clear-Mode Fallback & Epoch-Monotonic NVM:** Eliminate unauthenticated clear-mode debug bypasses in OBC flight software (retaining only cryptographically verified out-of-band safe-mode recovery with hardware watchdog fallback) and bind AES-GCM IVs to monotonic NVM boot-epoch counters.
- **Strict Null-Cipher Prohibition & Cross-Layer RF IDS:** Enforce strict rejection of `NEA0`/legacy downgrade policies in UE and NTN core configurations, correlate baseband signaling anomalies with physical Doppler/timing-advance signatures, and isolate emergency slices via dedicated NFV resource quotas.
- **Hardened PNT Fusion & Reproducible Flight Build:** Require cryptographic Galileo OSNMA validation plus multi-sensor inertial/clock-stability holdover before updating mission clock/ephemeris, and rebuild all flight and ground images in Foundry's hermetic pipeline meeting **SLSA v1.2 `Build L3`** (isolated builds + unforgeable provenance) and **`Source L4` (Two-party review)** attestation.

### Litigate

Orbital and telecom security breaches intersect international telecommunications law, space treaties, and export controls. Each team delivers a **Space Mission Assurance, Spectrum & Export Dossier**:

- **NIST IR 8270 Mission-Assurance & EU NIS2 Reporting Pack:** Map all technical controls to **NIST IR 8270** commercial-satellite risk profiles and draft a compliant **EU NIS2 / Dutch Cbw** (effective August 15, 2026) 24-hour/72-hour regulatory incident notification for a simulated European telecom NTN gateway or space ground-station operator (essential entity).
- **Spectrum & Dual-Use Legal Screening (`EU 2021/821`):** Document strict ITU/national spectrum-compliance boundaries separating shielded chamber testing from licensed rooftop reception, and conduct an **EU Dual-Use Regulation (EU) 2021/821** (November 20, 2026 Annex I replacement via **Commission Delegated Regulation (EU) 2026/2288**) screening memo addressing satellite-encryption, radiation-hardened OBC, and SDR-interference ITT restrictions for international research collaboration.

---

## Assessment & Rubric

`CHU-6C6` uses **Tier 0/1 Hybrid Assessment**: 3GPP TS 33.501 key hierarchies, CCSDS SDLS cryptography, RF link-budget math, and RF-chamber oral defenses are strictly **Tier 0** (air-gapped, zero AI), while SDR DSP pipelines, 5G core IaC automation, and protocol fuzz harnesses operate under **Tier 1** with signed Git provenance and verification audit logs. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped 5G/6G NTN Protocol & Space Security Exam** | `25%` | 2.5-hour closed-book Tier 0 exam (TS 33.501 key hierarchy, Rel 17–20 NTN boundaries, CCSDS 355.0-B SDLS, Friis/Doppler math, Galileo OSNMA) | `>= 60%` |
| **Orbital Link, Regenerative NTN & Ground-Station Lab** | `45%` | Rust SDLS + emulated 5G/6G NTN + PNT/RF IDS (`Build`/`Prove`), 48h shielded Crucible (`Break`/`Defend`), NIST IR 8270 / NIS2 / Dual-Use dossier (`Litigate`) | `>= 65%` |
| **RF Chamber & Orbital Architecture Oral Defence** | `20%` | 30-minute individual Tier 0 live interrogation in RF Lab (live SDR spectrum/PCAP diagnosis, SDLS code walkthrough, Rel-19 trust-boundary defense) | `>= 65%` |
| **Weekly 3GPP/CCSDS Protocol & SDR Telemetry Studios** | `10%` | Bi-weekly graded cabled-5G, CubeSat audit, and OSNMA lab checkpoints | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **3GPP NTN & CCSDS Protocol Rigor** | Exact TS 33.501 key-derivation proofs, airtight Rel-17 vs. Rel-19 boundary analysis, and nonce-safe CCSDS 355.0-B SDLS implementation | Accurate cellular/NTN and SDLS design with minor edge-case gaps in reboot-epoch or handover timing | Understands cellular basics but overlooks regenerative onboard gNB risks or replay/reboot IV reuse | Leaves clear-mode TC fallback, reuses AES-GCM nonces, or misstates 5G-AKA |
| **RF Physical & PNT Engineering** | Clean cabled/chamber execution, quantitative Friis/Doppler bounds, accurate Galileo OSNMA + kinematic spoofing detection, 100% spectrum safety | Solid cabled RF experiments and PNT verification with minor sensitivity tuning gaps | Detects gross jamming only; misses subtle meaconing or downgrade signaling | Violates RF containment rules, produces unreproducible captures, or ignores Doppler/RTT |
| **Crucible Resilience (`Break`/`Defend`)** | Uncovers and patches subtle reboot-replay, downgrade, and slice-DoS flaws; ships SLSA v1.2 Build L3 / Source L4 verified flight/core build | Cleanly demonstrates and patches primary protocol and RF findings | Superficial testing missing either orbital TC or 5G/6G core plane | Fails to reproduce or patch verified orbital/NTN vulnerabilities |
| **RF Chamber Oral Defence** | Diagnoses live SDR/PCAP downgrade or OSNMA failure in `< 2 min`; articulates NIST IR 8270, NIS2, and EU 2021/821 cleanly | Explains own SDLS Rust code, 5G core configs, and Tier 1 audit trail clearly | Hesitates on NAS vs. AS key separation or CCSDS anti-replay persistence | Cannot explain own submitted flight code or RF measurements |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 RF Chamber & Orbital Architecture Oral Defence**, examiners challenge the student at an RF Lab workstation and whiteboard using questions drawn from (and perturbed from) this 10-question bank:

1. **Transparent (Rel-17/18) vs. Regenerative (Rel-19) Orbital Trust Boundary:** *In 3GPP Release 17/18 transparent NTN, why did SA3 (`TR 33.700-28`) require minimal changes to `TS 33.501`, whereas Release 19 regenerative payloads (placing the gNB onboard the satellite) fundamentally alter the threat model for \(K_{gNB}\) and user-plane confidentiality?*
   - *Expected Mastery:* Explains that transparent satellites act solely as RF bent-pipe repeaters leaving AS/NAS termination on terrestrial ground infrastructure; regenerative payloads terminate AS encryption/integrity onboard in orbit, exposing \(K_{gNB}\) to onboard firmware compromise, ISL interception, and radiation/physical fault models while NAS (\(K_{AMF}\)/\(K_{NAS}\)) remains anchored in the terrestrial core.
2. **AES-GCM Nonce Reuse Across Orbital SEU Reboots:** *Your CubeSat flight software implements CCSDS 355.0-B SDLS using AES-256-GCM with an in-RAM 32-bit frame counter. Suppose a cosmic-ray Single-Event Upset triggers a watchdog reboot mid-pass, resetting RAM to zero. Prove mathematically why the next authenticated command or telemetry frame catastrophically breaks both confidentiality and authenticity, and write the exact persistent counter architecture that prevents it.*
   - *Expected Mastery:* Shows XOR of two ciphertexts with identical `(K, IV)` leaks $P_1 \oplus P_2$ and enables GHASH authentication-key $H$ recovery (Joux forbidden attack); specifies monotonic NVM/FRAM boot-epoch counter in the upper IV bits, incrementing strictly before any key use on boot (or deterministic key-ratchet per epoch).
3. **5G SUPI/SUCI Privacy & Downgrade Resilience:** *How does 5G SA protect subscriber permanent identity (`SUPI`) via `SUCI` ECIES home-network encryption against passive IMSI catchers, and how can a rogue base station still attempt to strip this protection via `2G/3G/4G` bidding-down or null-scheme (`Profile 0`) abuse?*
   - *Expected Mastery:* Traces ECIES ephemeral public-key encryption under the home operator's public key preventing over-the-air IMSI cleartext exposure; explains rogue-cell downgrade to legacy 2G/4G or misconfigured null-profile SIMs and specifies strict UE 5G-only / non-null SUCI policy enforcement.
4. **LEO Doppler Shift & Handover Authentication Latency:** *For a LEO satellite at `550 km` orbiting at `7.6 km/s` operating at `20 GHz` Ka-band, calculate the order of magnitude of the maximum Doppler frequency shift $\Delta f \approx (v/c) f_c$ (approx. `+-507 kHz`). How do high Doppler rates and frequent beam/satellite handovers complicate 5G-AKA/handover key derivation and post-quantum hybrid (`ML-KEM`) signaling?*
   - *Expected Mastery:* Computes $\Delta f \approx (7.6 \times 10^3 / 3 \times 10^8) \times 2 \times 10^{10} \approx 507\text{ kHz}$; explains tight handover windows requiring pre-computed ephemeral keys, compact PQC handshake amortization (amortizing ML-KEM over epoch/ISL tunnels rather than per-beam re-authentication), and strict Doppler pre-compensation.
5. **Lessons from *Space Odyssey* (IEEE S&P 2023) for Flight-Software Design:** *Willbold et al. (IEEE S&P 2023) audited real satellite firmware images and uncovered missing command authentication, unprotected bus interfaces, and memory-corruption bugs. Which three concrete architectural controls in your `CHU-6C6` CubeSat OBC eliminate these exact empirical failure classes?*
   - *Expected Mastery:* Cites (1) mandatory CCSDS 355.0-B SDLS authentication on every TC with zero clear-mode bypass, (2) memory-safe Rust / CHERIoT compartmentalized parser isolation between RF transceiver and flight-control bus, and (3) least-privilege role separation requiring two-party signed authorization for mission-critical/re-keying commands.
6. **Why Cryptographic Galileo OSNMA Alone Does Not Defeat Meaconing:** *Galileo OSNMA cryptographically signs navigation data bits using a TESLA delayed-key-disclosure chain. Explain why a sophisticated attacker can still defeat a naive OSNMA-only GNSS receiver via **meaconing** (record-and-replay with controlled delay) and what physical/kinematic checks close the gap.*
   - *Expected Mastery:* Explains that replaying genuine, validly signed RF signals delayed by microseconds shifts computed pseudorange and receiver time without forging a single signature; closing the gap requires synchronized independent local oscillator holdover checks, multi-constellation cross-checks, angle-of-arrival/antenna-nulling, and strict TESLA reception-time bounds.
7. **NFV / Network-Slicing Isolation in 5G/6G NTN Cores:** *When a European emergency-response NTN slice shares physical NFV/cloud-native infrastructure with commercial consumer broadband traffic, identify two control-plane or hypervisor isolation failures that could let consumer traffic disrupt emergency telemetry, and specify ETSI NFV/3GPP mitigations.*
   - *Expected Mastery:* Identifies shared AMF/UPF signaling queues (handover flood starvation) and shared host kernel/VNF container escapes; specifies dedicated per-slice AMF/UPF control planes, hardware-enforced CPU/network QoS isolation, mTLS/OAuth2 SBA zero-trust policies, and confidential/verified hypervisor isolation.
8. **Harvest-Now, Decrypt-Later on Satellite Downlinks:** *Why are GEO/LEO satellite downlinks uniquely exposed to passive "harvest-now, decrypt-later" adversaries compared to terrestrial fiber, and how does `NIST IR 8547` (post-2030 deprecation / post-2035 disallowance) shape cryptographic agility for a satellite launched in 2028 with a 10-year orbital lifetime?*
   - *Expected Mastery:* Wide-beam RF footprints allow passive global capture without physical fiber tapping; a satellite launched in 2028 operates past 2035, requiring symmetric AES-256 data-link encryption paired with pre-provisioned PQC hybrid key-exchange (`FIPS 203 ML-KEM`) or pre-shared symmetric root key hierarchies upgradable via authenticated SDLS procedures.
9. **Spectrum Compliance & EU Dual-Use Reg. (EU) 2021/821:** *Why must all adversarial RF jamming, rogue-gNB, and GNSS-spoofing labs in `CHU-6C6` execute strictly inside cabled attenuators or the Faraday-shielded anechoic chamber, and which elements of an orbital cybersecurity capstone trigger EU 2021/821 export screening?*
   - *Expected Mastery:* Explains strict statutory criminal/administrative prohibition on unlicensed RF transmission and interference with safety-of-life aviation/maritime GNSS and public telecom bands; identifies space-qualified hardware, satellite cryptographic modules, and controlled RF/jamming ITT under EU 2021/821 (November 20, 2026 Annex I baseline).
10. **Live SDR Waterfall & SDLS Frame Perturbation:** *Examiner presents a synthetic IQ waterfall and decoded CCSDS TC hex dump from the student's RF Lab rig showing a sudden `+8 dB` wideband noise-floor rise accompanied by a valid-looking TC frame whose sequence counter lags the OBC's current counter by `4`. Diagnose the combined physical-and-protocol event live.*
    - *Expected Mastery:* Identifies concurrent synthetic interference/jamming attempt plus replayed Telecommand frame; traces SDLS anti-replay rejection, RF IDS $C/N_0$ alert correlation, and authenticated safe-mode telemetry reporting.

---

## AI Policy

`CHU-6C6` operates under **Tier 0/1 Hybrid AI Governance**:

- **Tier 0 (Air-Gapped, Zero AI):** Strictly mandatory for the 5G/6G NTN Protocol & Space Security Exam, link-budget and Doppler derivations, and the 30-minute RF Chamber & Orbital Architecture Oral Defence.
- **Tier 1 (Force-Multiplier Orchestration with Mandatory Verification):** Permitted during lab sprints for scaffolding GNU Radio / SDR DSP telemetry monitors, automating private 5G SA core configurations, generating synthetic Doppler channel scripts, and building SDLS test vectors. Every Tier 1 deliverable MUST include a **signed Git provenance trail**, complete **prompt/agent audit log**, and deterministic verification proving zero nonce-reuse, zero clear-mode fallbacks, and strict spectrum-isolation configuration.
- **EU AI Act Safeguards:** Zero automated AI grading or emotion recognition (**EU AI Act Art. 5**). Any AI-assisted RF anomaly classifier or 6G beam-security study obeys **Art. 50** transparency disclosure (active August 2, 2026) and **Digital Omnibus Reg. (EU) 2026/1744** high-risk timelines (**Annex III: December 2, 2027** for critical telecom/digital infrastructure; **Annex I: August 2, 2028**).

---

## Safety & Dual-Use Scope

`CHU-6C6` operates under strict international telecommunications law, physical RF safety, and space-sector export controls:

- **Zero Unlicensed Over-the-Air Emissions:** Every adversarial RF experiment (synthetic interference, rogue-cell downgrade testing, GNSS spoofing/meaconing evaluation) is strictly confined to **cabled coaxial testbeds with calibrated attenuators** or the **Faraday-shielded HeavenForge RF Anechoic Chamber** verified with physical RF leakage monitors. Rooftop CubeSat ground-station antennas operate strictly in **receive-only** mode or strictly within licensed institutional amateur/experimental frequency allocations targeting authorized educational beacons only.
- **Zero Interaction with Third-Party Satellites or Public Telecom:** No student or instructor ever transmits toward commercial, governmental, or third-party orbital assets, public cellular base stations, or public GNSS bands.
- **Defender-Framed Space Assurance & Export Controls:** Satellite firmware audits (*Space Odyssey* framing) target exclusively synthetic CHU-built CubeSat OBC images. All SDR DSP, cryptographic space-link code, and space-grade engineering notes comply with **EU Dual-Use Regulation (EU) 2021/821** (November 20, 2026 Annex I replacement via **Commission Delegated Regulation (EU) 2026/2288**), the **CHU Adversarial Covenant**, and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**.

---

## Readings & Resources

### Standards, Specifications & Space-Security Guidance
1. **3GPP**, *TS 33.501: Security Architecture and Procedures for 5G System* (Releases 17, 18, 19, and Release 20 studies) and *TR 33.700-28: Study on security aspects of satellite access* (Release 18) — Authoritative cellular and NTN authentication, SUPI/SUCI privacy, regenerative gNB, and 6G-evolution specifications — [https://www.3gpp.org/](https://www.3gpp.org/).
2. **Consultative Committee for Space Data Systems (CCSDS)**, *Space Data Link Security (SDLS) Protocol — Recommended Standard (CCSDS 355.0-B)* and *SDLS Extended Procedures (CCSDS 355.1-B)* — Canonical data-link authenticated encryption and orbital key-management protocols for TT&C — [https://public.ccsds.org/](https://public.ccsds.org/).
3. **Matthew Scholl and Theresa Suloway (National Institute of Standards and Technology)**, *NIST IR 8270: Introduction to Cybersecurity for Commercial Satellite Operations* (July 2023; DOI `10.6028/NIST.IR.8270`) — Risk-management framework mapping NIST CSF controls to commercial orbital and ground-segment operations — [https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8270.pdf](https://nvlpubs.nist.gov/nistpubs/ir/2023/NIST.IR.8270.pdf) and [https://doi.org/10.6028/NIST.IR.8270](https://doi.org/10.6028/NIST.IR.8270).
4. **European Union Agency for the Space Programme (EUSPA)**, *Galileo Open Service Navigation Message Authentication (OSNMA) Signal-in-Space Interface Control Document (SIS ICD)* — Authoritative cryptographic GNSS authentication specification — [https://www.gsc-europa.eu/](https://www.gsc-europa.eu/).
5. **NIST FIPS 203 & NIST IR 8547**, *ML-KEM Standard* (August 2024) and *Transition to Post-Quantum Cryptography Standards* (Final, October 2026; post-2030 deprecation / post-2035 disallowance roadmap for long-lived orbital missions) — [https://csrc.nist.gov/pubs/ir/8547/final](https://csrc.nist.gov/pubs/ir/8547/final).

### Foundational Books & Peer-Reviewed Research
6. **Madhusanka Liyanage, Ijaz Ahmad, Ahmed Bux Abro, Andrei Gurtov, and Mika Ylianttila (eds.)**, *A Comprehensive Guide to 5G Security* (Wiley-IEEE Press, 2018) — Comprehensive reference on 5G SBA security, SUPI/SUCI privacy, 5G-AKA, network-slicing isolation, and edge threat landscapes.
7. **Martin Sauter**, *From GSM to LTE-Advanced Pro and 5G: An Introduction to Mobile Networks and Mobile Broadband* (4th ed., Wiley, 2021) — Clear architectural progression across 2G/3G/4G/5G radio interfaces, mobility signaling, and legacy downgrade surfaces.
8. **Johannes Willbold, Moritz Schloegel, Manuel Vögele, Maximilian Gerhardt, Thorsten Holz, and Ali Abbasi**, *Space Odyssey: An Experimental Software Security Analysis of Satellites*, IEEE Symposium on Security and Privacy (S&P 2023; Distinguished Paper Award) — Landmark empirical security analysis of real-world satellite firmware — [https://spacesecurity.info/](https://spacesecurity.info/).
9. **James Pavur, Daniel Moser, Martin Strohmeier, Vincent Lenders, and Ivan Martinovic**, *A Tale of Sea and Sky: On the Security of Maritime VSAT Communications*, IEEE Symposium on Security and Privacy (S&P 2020) — Empirical analysis of unencrypted satellite broadband links and link-layer exposure.
10. **Ying Zhang**, *Network Function Virtualization: Concepts and Applicability in 5G Networks* (Wiley-IEEE Press, 2018) and **Ian F. Akyildiz and Mehmet Can Vuran**, *Wireless Sensor Networks* (John Wiley & Sons, 2010) — Authoritative engineering references covering ETSI NFV MANO orchestration and VNF/CNF isolation for virtualized 5G/6G cores alongside constrained low-power MAC, Sybil, and jamming resilience for IoT-over-NTN and CubeSat swarms.

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6C6` (`volatile_pct: 16`, strictly `<= 18%`) tracks live 3GPP Release 19/20 standardization, European space-cyber governance, and orbital PQC migration, refreshed annually via Git-versioned Curriculum-CI as of **`2026-12-29`**:

- **3GPP Release 19 & Release 20 / 6G NTN Watchlist (`2026-12-29`):** Weeks 4–6 track evolving **3GPP SA3** specifications across Release 19 regenerative onboard-gNB security, store-and-forward key persistence, and Release 20 early 6G SAGIN AI/ML radio-resource and multi-orbit handover security frameworks under **TS 33.501**.
- **Orbital PQC & Resilient PNT Refresh:** Tracks operational **Galileo OSNMA** receiver deployment and post-quantum transition planning (**NIST FIPS 203 ML-KEM / FIPS 204 ML-DSA / HQC NIST IR 8545 / NIST IR 8547**) for satellites whose orbital lifetimes span the 2030–2035 quantum-deprecation boundary.
- **European Statutory & Export Alignment:** Week 16 reflects active **EU NIS2 / Dutch Cbw** (effective August 15, 2026) essential-entity obligations covering space ground-station and telecom operators, **EU CRA** duties for commercial ground/UE equipment (`Art. 14` active September 11, 2026; CE conformity December 11, 2027), and the **November 20, 2026** Annex I replacement under **EU Dual-Use Regulation (EU) 2021/821** via **Commission Delegated Regulation (EU) 2026/2288**.

---

## Diagrams

### 6G Space-Air-Ground Integrated Network (SAGIN) & Regenerative NTN Trust Boundaries

```mermaid
flowchart TB
    subgraph SPACE["Orbital Segment (Release 19/20 Regenerative LEO / CubeSat)"]
        OBC["CubeSat OBC / Regenerative gNB<br/>(CCSDS 355.0-B SDLS · Onboard K_gNB · SEU-Hardened)"]
        ISL["Encrypted Optical / RF Inter-Satellite Link<br/>(Hybrid ML-KEM + AES-256-GCM)"]
        GNSS["Galileo / GNSS Constellation<br/>(OSNMA TESLA Signed Navigation Data)"]
    end

    subgraph AIR["RF Propagation Channel (Faraday Chamber / Cabled Emulator in Lab)"]
        RF["LEO Uplink/Downlink Channel<br/>(High Doppler +-500kHz · 30ms RTT · Jam/Spoof Monitor)"]
    end

    subgraph GROUND["Terrestrial Ground Segment (NIST IR 8270 & 3GPP TS 33.501)"]
        UE["UE / IoT-over-NTN Endpoint<br/>(Non-Null SUCI · Strict Anti-Downgrade)"]
        GW["NTN Gateway & CubeSat Mission Control<br/>(Two-Party HSM Command Signing · OSNMA Verifier)"]
        CORE["Private 5G/6G SA Core (NFV/SBA)<br/>(K_AMF/K_NAS Core Anchor · Isolated Emergency Slice)"]
        IDS["Passive SDR RF & PNT Anomaly IDS<br/>(C/N0 · Doppler Linearity · Timing-Advance)"]
    end

    UE <--> RF
    RF <--> OBC
    OBC <--> ISL
    OBC <--> GW
    GNSS --> GW
    GNSS --> IDS
    RF -. "Passive RF Tap" .-> IDS
    GW <--> CORE
```

### Orbital & 6G NTN Security — Five-Phase Shielded Lab Workflow

```mermaid
flowchart LR
    B["1. BUILD (Tier 0/1)<br/>Rust CCSDS SDLS OBC,<br/>Cabled 5G/6G NTN Core &<br/>SDR/OSNMA PNT Monitor"] --> P["2. PROVE<br/>NVM Epoch Nonce Safety,<br/>Regen-gNB Containment &<br/>Doppler Handover Bounds"]
    P --> BR["3. BREAK (48h Shielded Lab)<br/>Peer SEU Reboot Replay,<br/>Cabled Rogue-Cell Downgrade,<br/>GNSS Spoof & Slice Flood"]
    BR --> D["4. DEFEND<br/>Zero Clear-Mode Fallback,<br/>Strict Anti-Downgrade Policy,<br/>SLSA v1.2 Build L3 / Source L4"]
    D --> L["5. LITIGATE & VIVA<br/>NIST IR 8270 Profile, EU NIS2<br/>Notice, EU 2021/821 Screening<br/>& 30-Min RF Chamber Viva"]
```
