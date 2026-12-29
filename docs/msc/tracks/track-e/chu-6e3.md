---
code: "CHU-6E3"
title: "Firmware Reverse Engineering"
program: "msc"
semester: 2
discipline: "MSC-E"
track: "E"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Tartarus"
  - "Silicon"
prerequisites:
  - "CHU-504"
  - "CHU-6E1"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Firmware Internals & Boot-Chain Exam": 30
  "Silicon-Tartarus Firmware Rehosting & Hardening Lab": 40
  "Individual Technical Oral Defence": 20
  "Weekly Firmware Teardown & SBOM Audit Briefs": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6e3.webp"
last_verified: "2026-12-29"
---

# `CHU-6E3`: Firmware Reverse Engineering

![CHU-6E3 Firmware Reverse Engineering](../../../assets/images/courses/chu-6e3.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 | Track E (`MSC-E`) | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Hybrid) | Tartarus, Silicon | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

Beneath every cloud hypervisor, industrial controller, medical pump, automotive ECU, server baseboard management controller (BMC), and edge router runs opaque, tightly coupled firmware—UEFI/SMM bootloaders, ARM Trusted Firmware, embedded Linux squashfs images, and bare-metal Real-Time Operating Systems (RTOS) executing directly on microcontrollers without an MMU. Because firmware operates below the operating system kernel and often controls the hardware root of trust, a single unchecked update signature, unrevoked debug interface, or memory-corruption defect inside a boot stage or embedded network daemon can survive OS reinstallation and subvert higher-layer cryptographic attestation.

By 2027–2031, defensive firmware reverse engineering moves from a niche specialty to a mandatory statutory and supply-chain assurance discipline. Under the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)**—with **Article 14** vulnerability reporting active since September 11, 2026 and full CE conformity entering into force on **December 11, 2027**—manufacturers of connected hardware products must deliver machine-readable Software Bills of Materials (SBOMs), cryptographically signed secure updates, and verifiable vulnerability handling across the entire support lifecycle. Simultaneously, complex global electronics supply chains (as chronicled in Andrew "bunnie" Huang's *The Hardware Hacker*) frequently ship third-party binary blobs whose provenance, cryptographic hygiene, and debug-port lockouts must be audited independently without source-code access.

`CHU-6E3` teaches **defensive firmware reverse engineering, transparent rehosting, and boot-chain hardening** strictly inside isolated **Silicon** and **Tartarus** lab benches. Students extract firmware images cleanly from synthetic educational hardware boards (SPI/NOR flash, UART/JTAG/SWD bus inspection), reconstruct memory maps and MMIO layouts for bare-metal ARM Cortex-M and RISC-V images, automate binary type recovery and cross-reference analysis via headless **Ghidra P-Code** and IDA-style CFG reconstruction, rehost Linux-based and RTOS firmware into QEMU/Tartarus using **FirmAE** and **FirmWire** methodologies, audit UEFI/SMM secure-boot chains and TPM measurements (*Rootkits and Bootkits* defense models), and re-engineer hardened firmware builds with signed OTA updates, debug-interface lockouts, and CRA-ready CycloneDX SBOMs.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6E3` (`>= 85%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Embedded Acquisition & Bus-Interface Security Analysis):** Safely inspect and acquire firmware images from authorized synthetic embedded hardware targets over SPI/I2C/UART/JTAG/SWD interfaces inside the Silicon Lab, diagnosing missing readout-protection fuses, exposed consoles, and unencrypted external flash storage.
2. **ILO-2 (Firmware Unpacking, Memory-Map Recovery & Static Disassembly):** Unpack monolithic and filesystem-based firmware images (SquashFS, UBIFS, JFFS2, U-Boot FIT, UEFI Firmware Volumes), determine base load addresses and vector tables for headerless bare-metal binaries, and recover peripheral MMIO maps across ARM, MIPS, and RISC-V ISAs.
3. **ILO-3 (Automated Headless Reversing & Binary Triage):** Author reproducible **Ghidra** headless P-Code scripts and signature-matching workflows to identify embedded cryptographic constants, statically linked vulnerable third-party libraries (e.g., outdated `mbedTLS`/`lwIP`/`BusyBox`), hardcoded credentials, and unchecked parser sinks across stripped binaries.
4. **ILO-4 (Firmware Rehosting & Isolated Dynamic Analysis):** Construct transparent QEMU-based rehosting environments (applying **FirmAE** Linux-IoT and **FirmWire** RTOS peripheral-stubbing methodologies) inside air-gapped **Tartarus** pods to execute, instrument, and fuzz synthetic firmware network/update parsers without live RF or physical-plant hazards.
5. **ILO-5 (UEFI/SMM & Hardware Root-of-Trust Verification):** Analyze multi-stage verified boot chains (ROM bootloader -> TF-A/UEFI SEC/PEI/DXE -> SMM -> OS loader), verify cryptographic signature-chain and anti-rollback counter invariants, and detect unauthorized firmware persistence via SPI flash integrity and TPM PCR attestation checks.
6. **ILO-6 (Defensive Firmware Hardening & CRA Compliance Engineering):** Engineer hardened embedded firmware configurations enforcing secure boot, signed anti-rollback OTA updates, JTAG/SWD production lockout, MPU/CHERIoT-style memory compartmentalization, and binary-verified SBOMs compliant with **EU CRA (2024/2847)** and **EU Dual-Use Regulation (EU) 2021/821**.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Firmware Exam + Weekly Audit Briefs | Cybersecurity Researcher, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Silicon-Tartarus Lab (`Build`, `Prove`, `Break`) + Oral Defence | Cybersecurity Researcher |
| `ILO-5`, `ILO-6` | Silicon-Tartarus Lab (`Defend`, `Litigate`) + Exam | Cybersecurity Architect, Cybersecurity Implementer |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-504` (Research Methods, Ethics & Dual-Use Governance, Semester 1):** Grounds students in EU Dual-Use Regulation `(EU) 2021/821` classification, responsible disclosure ethics, and reproducible experimental design required before inspecting low-level hardware and firmware artifacts.
- **`CHU-6E1` (Kernel, Browser & Baseband Vulnerability Research, Semester 1):** Supplies ELF/PE binary internals, Ghidra P-Code slicing, kernel/RTOS memory models, and baseband protocol-parsing fundamentals generalized in `CHU-6E3` to physical flash images, bootloaders, and embedded hardware peripherals.

### Math-to-Metal Traceability Chain

`CHU-6E3` maps cryptographic integrity and hardware state machines directly onto raw flash bytes and silicon pins:

1. **Cryptographic Hash Chains & Signatures $\to$ Measured & Verified Boot:** Every stage $S_i$ of a secure boot sequence computes $H(S_{i+1})$ and verifies $\mathrm{Verify}_{pk_i}(S_{i+1}, \sigma_{i+1})$ (plus monotonic fuse version $v_{i+1} \ge v_{\text{fuse}}$) before transferring control; a single TOCTOU gap between flash verification and execution (reading unverified SPI flash twice) collapses the entire root of trust.
2. **Graph & Entropy Analysis $\to$ Headerless Binary Recovery:** Determining base addresses of stripped ARM Thumb-2 or RISC-V blobs leverages Shannon entropy profiling (separating compressed/encrypted payloads from code), vector-table pointer clustering, and string-reference offset optimization.
3. **Peripheral State-Machine Abstraction $\to$ Scalable Rehosting:** Because real microcontrollers stall waiting on undocumented MMIO status bits, **FirmAE** and **FirmWire** model hardware registers as symbolic/pattern-driven state machines, allowing deterministic dynamic analysis inside software-only **Tartarus** containers.
4. **Hardware Supply-Chain Provenance & Embedded Assurances:** Bridging *The Hardware Hacking Handbook* (van Woudenberg & O'Flynn — specifically its 5-tier hardware attack taxonomy, JTAG disablement control matrix, Protect-Detect-Respond triad, and JIL Common Criteria rating scalability caveat), *Rootkits and Bootkits* (Matrosov, Rodionov & Bratus — UEFI Secure Boot `PK/KEK/db/dbx` key hierarchies and SPI flash golden-image forensic diffing), *The Ghidra Book* (Eagle & Nance — Raw Binary Loader, custom Loaders, and SLEIGH ISA modules for proprietary MCUs), and *The Hardware Hacker* (Huang) directly into `CHU-6E5` (SLSA v1.2) and `CHU-6E6` (CVD & Dual-Use), students verify whether shipped hardware binaries actually match declared source builds and CRA SBOM inventories.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6E3` pairs Silicon-Lab hardware benches with Tartarus rehosting studios across 16 weeks:

| Week | Module Topic & Firmware Theory | Silicon & Tartarus Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Embedded & Boot-Chain Threat Models: Silicon Root of Trust, Flash Layouts & Ethics/Dual-Use Boundaries | Provision Silicon bench testboards (synthetic educational MCU + SPI flash) and isolated Tartarus QEMU pods | Audit Brief 1 (Target Threat Surface Map) |
| 2 | Hardware Debug & Storage Interfaces: UART, SPI, I2C, JTAG, SWD, Logic Analyzers & Readout-Protection Fuses | Extract raw SPI flash image from synthetic educational board using bus reader; document unprotected debug signals (*Hardware Hacking Handbook* workflow) | Audit Brief 2 (Flash Acquisition & Bus Hygiene) |
| 3 | Firmware Container Formats & Unpacking: U-Boot, FIT, SquashFS, UBIFS, JFFS2, Entropy Analysis & Extraction Pipelines | Build automated Python/Binwalk-style unpacker inspecting partition boundaries, Shannon entropy blocks, and embedded ELF/config files | Lab Milestone 1 (Synthetic Firmware Unpacker) |
| 4 | Bare-Metal ARM Cortex-M & RISC-V Memory Maps: Vector Tables, Linker Scripts, Base-Address Inference & MMIO Regions | Recover exact load base address, interrupt vector table, and peripheral register map of a stripped synthetic RTOS blob | Audit Brief 3 (Bare-Metal Memory Reconstruction) |
| 5 | Static Reverse Engineering & CFG Recovery: Function Identification, FLIRT-Style Signatures & Calling Conventions | Apply signature matching and cross-reference recovery across stripped synthetic firmware to catalog third-party static libraries | Audit Brief 4 (Binary SBOM Recovery) |
| 6 | Automated Headless Ghidra & P-Code Auditing: Decompiler Scripting, Taint Sinks & Embedded Cryptographic Audits | Write headless Ghidra P-Code scripts detecting hardcoded keys, weak PRNG seeds, and unchecked `memcpy`/format sinks across 10 synthetic builds | Lab Milestone 2 (Headless Ghidra Auditor) |
| 7 | Embedded Linux Firmware Rehosting: QEMU System Emulation, NVRAM Stubbing & **FirmAE** Failure-Mode Taxonomy | Rehost a synthetic embedded Linux gateway image in Tartarus QEMU; resolve NVRAM, network-interface, and init-script boot failures | Lab Milestone 3 (Linux Firmware Rehosting) |
| 8 | Bare-Metal & RTOS Rehosting: Peripheral Modeling, MMIO Stubbing & **FirmWire**-Style Snapshot Fuzzing | Emulate a synthetic RTOS telemetry/update daemon in QEMU with deterministic MMIO stubs and coverage-guided fuzzing harness | Mid-Term Tier 0 Disassembly & Boot Quiz (Formative) |
| 9 | UEFI & SMM Security Architecture: SEC/PEI/DXE/BDS Phases, SMI Handlers, SPI Flash Protections (`BIOS_CNTL`/`PRx`) & Bootkits | Inspect a synthetic EDK2/OVMF UEFI firmware image in Tartarus; audit SMI pointer-validation invariants and SPI write-protect bits (*Rootkits and Bootkits* defense) | Audit Brief 5 (UEFI/SMM Invariant Check) |
| 10 | Verified Boot, Measured Boot & Anti-Rollback: BootROM Keys, TPM PCR Chains, eFuse Monotonic Counters & OTA Update Security | Audit a synthetic two-stage bootloader + OTA updater; verify signature-check TOCTOU absence and rollback-version enforcement | Audit Brief 6 (Secure-Boot & OTA Audit) |
| 11 | Embedded Network & IoT Protocol Security: CoAP, MQTT, Lightweight BLE/Zigbee Stacks & Isolated Parser Hardening | Audit synthetic embedded network/OTA frame parsers inside QEMU (zero RF transmission); identify length and authentication defects (*Practical IoT Hacking* defensive lens) | Lab Milestone 4 (Protocol Parser Audit) |
| 12 | Hardware Supply-Chain Verification & Open Silicon Transparency: Binary-to-Source Diffing & Counterfeit/Tamper Detection | Perform reproducible-build comparison between source-compiled firmware and extracted flash binary; detect an injected unauthorized binary delta (*Hardware Hacker* lessons) | Audit Brief 7 (Binary Provenance & Tamper Diff) |
| 13 | Embedded Hardening Patterns: Memory Protection Units (MPU), Rust `no_std`, CHERIoT Preview Concepts & Debug Lockouts | Build hardened synthetic MCU/Linux firmware with signed Ed25519 OTA, MPU region isolation, disabled UART/JTAG shells, and CycloneDX SBOM | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break`:** Blind Black-Box Firmware Audit of Peer Synthetic Device Image | Receive stripped peer firmware binary (plus synthetic flash dump); unpack, rehost in Tartarus, locate `>= 3` root-cause defects & verify via minimal sanitizer/emulator triggers | Blind Firmware Reversing & Triage Report |
| 15 | **Five-Phase Signature Lab — `Defend`:** Boot-Chain, OTA & Reproducible-Build Hardening | Patch all peer-reported firmware flaws, seal simulated debug fuses, enforce signed anti-rollback OTA, and pass automated Ghidra + Tartarus re-audit | Hardened Firmware Release & Verification Log |
| 16 | **Five-Phase Signature Lab — `Litigate`:** CRA Connected-Device Technical File, Binary SBOM & Mock Vivas | Deliver CRA-aligned vulnerability-handling & SBOM conformity dossier + Linux Foundation CVD advisory; conduct timed mock oral defences | Final Lab Dossier + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Tier 0 Air-Gapped Firmware Internals Exam and 25-minute individual technical oral defence.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6E3` is the **Silicon-Tartarus Blind Firmware Assurance Crucible**. All hardware extraction uses dedicated, non-commercial **CHU educational evaluation boards** inside the Silicon Lab, and all dynamic execution runs inside air-gapped **Tartarus** QEMU emulators.

### Build

Each team constructs and flashes a complete, synthetic **Connected Industrial Gateway Firmware Stack** targeting both an emulated embedded Linux rootfs and a companion ARM Cortex-M/RISC-V bare-metal telemetry co-processor:

1. **Two-Stage Verified Bootloader & OTA Updater:** Implements an Ed25519 signature verification check, version monotonic counter check, and dual-bank A/B firmware update parser.
2. **Embedded Device Telemetry & Management Service:** Exposes a synthetic configuration/diagnostics protocol over a virtualized serial/Ethernet interface inside QEMU, plus an embedded filesystem (`SquashFS`) bundling minimal utilities.
3. **Headless Analysis & Rehosting Toolkit:** A reproducible Python + headless Ghidra P-Code auditing suite paired with a QEMU rehosting launcher and CycloneDX SBOM generator.

Below is an illustrative **toy deliberately-vulnerable bootloader OTA check** paired with its **defensive TOCTOU-free, anti-rollback verified-boot fix**:

```c
/* TOY SYNTHETIC FIRMWARE SNIPPET — DELIBERATELY VULNERABLE (Isolated Tartarus/Silicon Lab Only)
 * Defects: (1) missing monotonic anti-rollback check; (2) double-read TOCTOU against external flash. */
int verify_ota_header_vuln(const flash_ops_t *spi, uint32_t addr, const uint8_t *pubkey) {
    ota_hdr_t hdr;
    spi->read(addr, &hdr, sizeof(hdr));
    /* Defect 1: verifies hash over external flash, then later boot stage reads flash again (TOCTOU). */
    if (!ed25519_verify_flash_stream(spi, addr + sizeof(hdr), hdr.len, hdr.sig, pubkey)) {
        return -1;
    }
    /* Defect 2: accepts any validly signed older vulnerable version (rollback attack). */
    return 0;
}
```

```c
/* DEFENSIVE MITIGATION — Copy-to-RAM Once + Strict Monotonic Anti-Rollback Enforcement */
int verify_ota_into_sram_safe(const flash_ops_t *spi, uint32_t addr, uint8_t *sram_dst,
                              size_t sram_cap, uint32_t min_fuse_ver, const uint8_t *pubkey) {
    ota_hdr_t hdr;
    spi->read(addr, &hdr, sizeof(hdr));
    if (hdr.version < min_fuse_ver) return -2;                 /* Anti-rollback guard */
    if (hdr.len == 0 || hdr.len > sram_cap) return -3;         /* Strict SRAM bounds check */
    spi->read(addr + sizeof(hdr), sram_dst, hdr.len);          /* Single copy into protected SRAM */
    /* Verify signature strictly over the immutable SRAM buffer that will actually execute. */
    if (!ed25519_verify_buf(sram_dst, hdr.len, hdr.version, hdr.sig, pubkey)) {
        memset(sram_dst, 0, hdr.len);
        return -4;
    }
    return 0;
}
```

### Prove

Before exchanging stripped binaries with peer teams, students submit formal firmware-assurance invariants:

- **Chain-of-Trust & Anti-Rollback Proof:** Diagram and state-transition proof establishing that no unverified byte can execute from SRAM/flash, that every image is verified in-memory once (eliminating flash TOCTOU), and that version counters monotonically dominate simulated eFuse floors.
- **Rehosting Fidelity & Isolation Verification:** Automated test harness confirming that the QEMU rehosted firmware boots to an active service state deterministically inside zero-egress Tartarus pods without touching host devices or real RF interfaces.
- **Binary-to-Source SBOM Equivalence:** Reproducible build manifest proving exact cryptographic hash correspondence between declared CycloneDX SBOM components and the extracted flash partitions.

### Break

In Week 14, teams receive a **stripped, symbol-free peer firmware image** (augmented with faculty-injected realistic embedded defects inside synthetic partitions: an unrevoked debug backdoor flag, a missing rollback version check, a statically linked vulnerable parser library, or an unchecked UEFI/SMI-style pointer dereference). Working strictly in the air-gapped Tartarus/Silicon environment, teams must:

1. Extract and unpack the raw flash image, infer bare-metal load addresses and MMIO maps, and recover the hidden component inventory without source access.
2. Run their headless Ghidra P-Code scripts and FirmAE/FirmWire-style rehosting harness to isolate **at least three verified root-cause defects**, producing strictly non-weaponized emulator/sanitizer crash traces or cryptographic-verification bypass proofs (e.g., demonstrating rollback acceptance of an older signed synthetic build).

### Defend

In Week 15, teams harden their own firmware stack to defeat every discovered issue:

- **Root-of-Trust & OTA Hardening:** Enforce single-copy SRAM verification, strict anti-rollback fuse comparison, domain-separated Ed25519 signatures, and authenticated encrypted storage where confidential keys reside.
- **Hardware & Memory Compartmentalization:** Disable production UART consoles and JTAG/SWD debug interfaces via simulated readout-protection flags, enforce ARM MPU non-executable data regions (`XN`), and migrate exposed network/TLV parsers to memory-safe `no_std` Rust.
- **Re-Audit Verification:** Re-run headless Ghidra P-Code scanners and Tartarus rehosting fuzzers confirming zero high-severity sinks, exact reproducible-build binary matching, and zero unexpected third-party binary blobs.

### Litigate

In Week 16, teams assemble a **Connected-Product Assurance & CRA Technical File**:

- **EU CRA Conformity & Support-Period Brief:** Maps the hardened firmware architecture onto **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** essential cybersecurity requirements (secure by default, signed security updates, machine-readable CycloneDX SBOM verified against the actual binary, and **Art. 14** vulnerability reporting readiness ahead of the **December 11, 2027** CE conformity deadline).
- **CVD & Hardware Supply-Chain Advisory:** Drafts a Linux Foundation CVD report for an upstream embedded-library flaw discovered in the stripped binary, alongside a procurement clause requiring suppliers to deliver reproducible builds and signed provenance rather than opaque undocumented blobs.

---

## Assessment & Rubric

`CHU-6E3` enforces **Tier 0** air-gapped evaluation on core binary/hardware disassembly and boot-chain invariants, paired with **Tier 1** audited scripting and rehosting in the lab. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Firmware Internals & Boot-Chain Exam** | `30%` | 3-hour closed-book written/disassembly exam in RF-shielded Tier 0 hall (ARM/RISC-V snippets, flash maps, UEFI/SMM invariants) | `>= 65%` |
| **Silicon-Tartarus Firmware Rehosting & Hardening Lab** | `40%` | Five-Phase blind firmware crucible: Build + Proofs + Blind Reversing/Rehosting + Hardened Firmware + CRA/CVD Technical File (Tier 1 logged) | `>= 70%` |
| **Individual Technical Oral Defence** | `20%` | 25-minute live Tier 0 interrogation walking examiners through student's Ghidra P-Code script, QEMU MMIO stubs, and verified-boot code | `>= 65%` |
| **Weekly Firmware Teardown & SBOM Audit Briefs** | `10%` | 7 structured reversing, UEFI/SMM, and binary provenance briefs | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Acquisition & Base-Address Recovery** | Clean SPI extraction, accurate entropy/partition parsing, mathematically justified base-address & MMIO recovery | Correctly unpacks image and recovers load map with minor manual adjustments | Unpacks filesystem layers cleanly but struggles on stripped bare-metal blobs | Cannot extract or correctly map stripped firmware binaries |
| **Headless Reversing & Rehosting** | Reusable Ghidra P-Code scripts + deterministic FirmAE/FirmWire-style QEMU boot exposing `>= 3` real root causes | Working headless scripts and QEMU rehosting identifying 2–3 valid defects | Relies primarily on manual GUI clicking or fails to boot rehosted daemon reliably | Scripts fail to run or produce unverified/hallucinated findings |
| **Boot-Chain & Firmware Hardening** | Eliminates flash TOCTOU, enforces anti-rollback + MPU + `no_std` Rust parser + reproducible binary-SBOM parity | Patches reported defects and implements signed OTA + debug lockout properly | Partial patching leaving rollback, TOCTOU, or unprotected debug ports open | Hardened firmware fails boot verification or introduces regressions |
| **Oral Defence & CRA Rigor** | Traces live ARM/RISC-V assembly and UEFI/SMM boundaries fluently; produces accurate CRA/CVD technical file | Solid explanation of own reversing scripts, boot invariants, and CRA duties | Superficial recall of UEFI/SMM phases or incomplete binary-to-SBOM mapping | Cannot explain submitted scripts/patches or violates safety/lab boundaries |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners draw from (and perturb) these 10 graduate-level questions:

1. **Headerless Bare-Metal Base-Address Recovery:** *You are handed a raw `256 KB` stripped ARM Cortex-M flash dump with no ELF headers or symbols. Walk through the exact mathematical and structural cues (vector table, initial stack pointer, reset handler, literal-pool pointer alignment) you use to determine its true load address.*
   - *Expected Mastery:* Identifies word 0 = initial MSP (SRAM range), word 1 = Reset_Handler (odd Thumb bit set, flash range), and minimizing unresolved string/table pointer offsets across candidate base addresses.
2. **External SPI Flash TOCTOU in Verified Boot:** *Why is verifying a cryptographic signature over external SPI NOR flash and then letting the CPU execute-in-place (XIP) or re-read that same flash vulnerable even when Ed25519 is mathematically unbroken?*
   - *Expected Mastery:* Explains physical bus-interposer / dual-flash TOCTOU (serving valid bytes during verification and altered bytes during subsequent read/execution); requires single-copy into internal protected SRAM before verification and execution.
3. **Anti-Rollback Counter Enforcement:** *Suppose a vendor signs every firmware image properly with Ed25519 but forgets to check a hardware monotonic fuse counter. Describe the exact rollback threat and explain why software-only flash counters are insufficient.*
   - *Expected Mastery:* Explains downgrading to an older, legitimately signed vulnerable image; explains that rewritable flash counters can be reverted alongside the image, requiring one-time-programmable eFuses or TPM NV monotonic counters.
4. **FirmAE Rehosting Failure Modes:** *When rehosting an embedded Linux IoT firmware image in QEMU, what are the four most common reasons the image fails to initialize its network services (as categorized in FirmAE), and how does automated NVRAM/device-node arbitration resolve them?*
   - *Expected Mastery:* Identifies missing NVRAM keys, missing hardware `/dev/` nodes, mismatched network interface naming/bridge configuration, and kernel/architecture mismatches; explains instrumented NVRAM shims and boot-stage arbitration.
5. **UEFI SMM Pointer-Validation Invariants:** *In x86 UEFI firmware, why is System Management Mode (SMM) an extraordinarily sensitive trust boundary, and what exact pointer validation must every SMI handler perform on caller-supplied communication buffers (`CommBuffer`)?*
   - *Expected Mastery:* Explains Ring -2 privilege isolation (SMRAM); specifies checking that the entire `[CommBuffer, CommBuffer + Size)` range (without integer overflow!) lies strictly *outside* SMRAM to defeat confused-deputy writes into SMRAM.
6. **Hardware Debug Interface Lockouts & Lifecycle Trade-Offs:** *Compare permanent JTAG/SWD fuse blowing against cryptographically authenticated debug unlock. What operational failure modes arise during RMA/forensics if an enterprise chooses permanent lockout without measured-boot telemetry?*
   - *Expected Mastery:* Contrasts irreversible physical lockout against challenge-response signed debug tokens bound to per-chip UIDs; discusses RMA diagnostics, incident-response acquisition, and key-escrow risks.
7. **Binary-to-Source Supply-Chain Verification:** *A hardware supplier delivers a signed firmware update and a CycloneDX SBOM claiming `mbedTLS 3.6.x`. How do you empirically test via reverse engineering whether the actual binary matches the declared SBOM and contains no undeclared components?*
   - *Expected Mastery:* Describes unpacking, constant/version-string/CFG-signature matching (Ghidra BSim / FLIRT-style matching), hashing embedded libraries, and verifying reproducible-build bit-equivalence where source is available.
8. **MPU & CHERIoT Compartmentalization on MMU-Less MCUs:** *Microcontrollers such as Cortex-M lack full virtual-memory page tables. How do ARM Memory Protection Units (MPUs) and emerging hardware capability designs like CHERIoT Rust contain a parser defect inside a flat physical address space?*
   - *Expected Mastery:* Explains MPU region permissions (read-only code, non-executable SRAM/stack guard zones, unprivileged thread mode) and CHERIoT fine-grained hardware capability bounds/compartment switching.
9. **Ghidra P-Code Automated Auditing Limits:** *Your headless Ghidra script scans firmware binaries for unchecked `memcpy` lengths via intra-procedural P-Code slicing. Name two compiler optimizations or embedded idioms that cause false negatives in your script and explain how you extend the analysis.*
   - *Expected Mastery:* Identifies inlined custom copy loops (no `memcpy` symbol), indirect function-pointer tables / RTOS message-queue indirection, and inter-procedural length validation; discusses call-graph lifting, decompiler AST matching, and dynamic rehosting confirmation.
10. **EU CRA Connected-Device Obligations (`December 11, 2027`):** *Which concrete engineering artifacts produced during `CHU-6E3` directly map onto EU Cyber Resilience Act compliance for an embedded hardware manufacturer, and how does CRA Art. 14 change firmware vulnerability-handling timelines?*
    - *Expected Mastery:* Maps verified binary SBOMs, signed anti-rollback OTA updates, secure-by-default debug lockouts, and vulnerability-handling files to CRA essential requirements (CE deadline Dec 11, 2027) and 24h/72h active-exploit notification clocks (active Sept 11, 2026).

---

## AI Policy

`CHU-6E3` operates under a **Tier 0/1 Hybrid AI Policy**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Mandatory for the Air-Gapped Firmware Internals & Boot-Chain Exam, the Week 8 Mid-Term Disassembly Quiz, and the 25-minute Individual Technical Oral Defence inside RF-shielded halls. Students must read raw ARM/RISC-V disassembly and trace boot/SMM invariants without AI assistance.
- **Tier 1 (Audited Force-Multiplier Orchestration):** Permitted in the Silicon-Tartarus Lab and Weekly Audit Briefs for accelerating Ghidra Python/Java scripting, generating QEMU peripheral-stub boilerplate, summarizing decompiled C pseudocode, and scaffolding CycloneDX SBOM parsers. All Tier 1 usage requires a signed Git commit trail, prompt/agent logs, and independent verification against actual binary bytes and emulator execution traces.
- **EU AI Act Safeguards:** Zero emotion recognition or automated punitive scoring (**EU AI Act Art. 5**); upfront **Art. 50** disclosure on any optional formative practice tool; human-only summative grading and full **Annex III** conformity prior to **December 2, 2027**.

---

## Safety & Dual-Use Scope

`CHU-6E3` adheres strictly to CyberHeaven University's defensive and hardware-containment boundaries:

- **Synthetic & Authorized Hardware Only:** Physical bus inspection (UART/SPI/JTAG/SWD) occurs exclusively on CHU-owned synthetic educational evaluation boards inside the **Silicon Lab**. Students are strictly prohibited from extracting, bypassing, or tampering with commercial third-party devices, telecom modems, medical devices, vehicles, or campus infrastructure without formal written vendor authorization and Ethics Committee clearance.
- **Defender-Framed Reversing & Zero Weaponization:** All firmware reversing, UEFI/SMM auditing, and rehosting exercises focus exclusively on root-cause verification, boot-chain attestation, binary SBOM validation, and defensive hardening. Bootkit/implant development, DRM circumvention, and weaponized exploit payloads are strictly prohibited.
- **Export Control & Governance:** Hardware-probing and firmware-analysis materials are screened under **EU Dual-Use Regulation (EU) 2021/821** (incorporating the **November 20, 2026** Annex I replacement under Delegated Regulation `(EU) 2026/2288`) and the **CHU Adversarial Covenant**, with binding oversight by the **Ethics & Dual-Use Export Compliance Committee**.

---

## Readings & Resources

### Books & Authoritative Technical References
1. **Jasper van Woudenberg and Colin O'Flynn**, *The Hardware Hacking Handbook: Breaking Embedded Security with Hardware Attacks* (No Starch Press, 2022; ISBN 978-1-59327-874-8) — Five-tier hardware attack taxonomy, embedded boot-chain layers, UART/SPI/I2C/JTAG bench security & lockout matrices, JIL rating scalability limits, and silicon/firmware hardening.
2. **Alex Matrosov, Eugene Rodionov, and Sergey Bratus**, *Rootkits and Bootkits: Reversing Modern Malware and Next Generation Threats* (No Starch Press, 2019; ISBN 978-1-59327-716-1) — UEFI Secure Boot (`PK/KEK/db/dbx`), SPI flash acquisition & golden-image diffing, and hardware root-of-trust forensics (strictly defender-framed).
3. **Chris Eagle and Kara Nance**, *The Ghidra Book: The Definitive Guide* (No Starch Press, 2020; ISBN 978-1-71850-102-7) — Raw Binary Loader memory-mapping, custom Loaders, SLEIGH processor modules, headless scripting, and P-Code IR analysis.
4. **Dennis Andriesse**, *Practical Binary Analysis* (No Starch Press, 2019; ISBN 978-1-59327-912-7) — ELF internals, disassembly algorithms, and binary instrumentation pipelines.
5. **Bruce Dang, Alexandre Gazet, Elias Bachaalany, and Sébastien Josse**, *Practical Reverse Engineering* (Wiley, 2014; ISBN 978-1-118-78731-1) — ARMv7/Thumb-2 disassembly, kernel/RTOS internals, and systematic code deobfuscation.
6. **Chris Eagle**, *The IDA Pro Book* (2nd ed., No Starch Press, 2011) — CFG reconstruction, FLIRT signature matching, and cross-reference automation.
7. **Andrew "bunnie" Huang**, *The Hardware Hacker: Adventures in Making and Breaking Hardware* (No Starch Press, 2017) — Global semiconductor supply chains, hardware provenance, and open-silicon transparency.
8. **Fotios Chantzis, Ioannis Stais, Paulino Calderon, Evangelos Deirmentzoglou, and Beau Woods**, *Practical IoT Hacking: The Definitive Guide to Attacking the Internet of Things* (No Starch Press, 2021) — Used strictly for defender-framed firmware security invariants and CRA device-compliance test cases.
9. **Michael Sikorski and Andrew Honig**, *Practical Malware Analysis* (No Starch Press, 2012) — Isolated static/dynamic binary triage methodology.

### Peer-Reviewed Papers & Standards
10. **Mingeun Kim, Dongkwan Kim, Eunsoo Kim, Suryeon Kim, Yeongjin Jang, and Yongdae Kim**, *FirmAE: Towards Large-Scale Emulation of IoT Firmware for Dynamic Analysis*, ACSAC 2020 — [https://dl.acm.org/doi/10.1145/3427228.3427294](https://dl.acm.org/doi/10.1145/3427228.3427294).
11. **Grant Hernandez et al.**, *FirmWire: Transparent Dynamic Analysis for Cellular Baseband Firmware*, NDSS 2022 — [https://www.ndss-symposium.org/ndss-paper/auto-draft-244/](https://www.ndss-symposium.org/ndss-paper/auto-draft-244/).
12. **NIST SP 800-193**, *Platform Firmware Resiliency Guidelines* (NIST, May 2018) — [https://csrc.nist.gov/pubs/sp/800/193/final](https://csrc.nist.gov/pubs/sp/800/193/final).
13. **European Union**, *Cyber Resilience Act — Regulation (EU) 2024/2847* (Official Journal of the European Union, 2024) — [https://eur-lex.europa.eu/eli/reg/2024/2847/oj](https://eur-lex.europa.eu/eli/reg/2024/2847/oj).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6E3` (`volatile_pct: 15`, strictly `<= 18%`) tracks live firmware architectures, rehosting engines, and hardware-security standards as of **`2026-12-29`**:

- **CHERIoT & Embedded Rust Compartmentalization (`2026-12-29`):** Integrates current preview advances in **CHERIoT Rust** hardware capability compartmentalization (reported `<3%` overhead by the CHERI Alliance) alongside `no_std` Rust adoption across embedded bootloaders and cellular baseband DNS parsers.
- **EU CRA Connected-Hardware Conformity Readiness:** Aligns binary SBOM verification and signed anti-rollback OTA lab requirements with active **EU CRA Art. 14** vulnerability reporting (September 11, 2026) and the approaching **December 11, 2027** CE conformity deadline (noting that as of November 2026 NANDO listed zero finalized CRA notified bodies, while Dutch RvA pre-accredited BSI NL on November 3, 2026).
- **Automated Firmware Rehosting & UEFI Attestation Tooling:** Annually refreshes open-source QEMU/FirmAE/FirmWire rehosting baselines, Ghidra P-Code BSim signature databases, and NIST SP 800-193 / Platform Firmware Resiliency attestation test suites.

---

## Diagrams

### Firmware Extraction, Rehosting & Root-of-Trust Assurance Pipeline

```mermaid
flowchart LR
    HW["Synthetic Silicon Lab Board<br/>SPI NOR Flash · UART · SWD/JTAG"] --> EXT["1. Acquisition & Unpacking<br/>Bus Readout · Entropy Profile<br/>SquashFS / U-Boot / UEFI FV"]
    EXT --> MAP["2. Static Recovery<br/>Base-Address Inference<br/>Vector Table & MMIO Map"]
    MAP --> GH["3. Headless Ghidra P-Code<br/>Library/SBOM Matching<br/>Crypto & Sink Slicing"]
    MAP --> REH["4. Tartarus QEMU Rehosting<br/>FirmAE / FirmWire Stubs<br/>Zero-Egress Dynamic Harness"]
    GH --> VER["5. Root-of-Trust & Hardening<br/>Single-Copy SRAM Verify · Anti-Rollback<br/>Debug Lockout · MPU / no_std Rust"]
    REH --> VER
    VER --> CRA["6. CRA & CVD Outputs<br/>Verified Binary CycloneDX SBOM<br/>Reproducible Build & CVD Advisory"]
```

### Multi-Stage Verified Boot & Anti-Rollback Invariant Chain

```mermaid
flowchart TD
    ROM["Immutable Silicon BootROM<br/>Hardware Root Public Key Hash + eFuse Floor"] -->|"Single-Copy to SRAM + Verify(S1) + ver >= fuse"| S1["Stage 1 Bootloader (TF-A / UEFI SEC-PEI)<br/>Extend TPM PCR0 · Lock SPI Protections"]
    S1 -->|"Verify(S2) + Anti-Rollback Check"| S2["Stage 2 Bootloader (UEFI DXE / U-Boot)<br/>Enforce SMI Buffer Outside SMRAM · Lock Debug"]
    S2 -->|"Verify(App/OS) + Measure PCR"| APP["RTOS / Embedded Linux Runtime<br/>MPU / CHERIoT Compartments + Signed A/B OTA"]
    APP -->|"Rejected Signature or Downgrade"| FAIL["Fail-Closed Recovery Bank<br/>Zero Unverified Execution"]
```
