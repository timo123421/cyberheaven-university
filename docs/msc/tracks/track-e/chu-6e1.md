---
code: "CHU-6E1"
title: "Kernel, Browser & Baseband Vulnerability Research"
program: "msc"
semester: 1
discipline: "MSC-E"
track: "E"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Tartarus"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Researcher"
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Root-Cause & Mitigation Analysis Exam": 30
  "Tartarus Multi-Domain Vulnerability & Hardening Lab": 40
  "Individual Technical Oral Defence": 20
  "Weekly Binary & Architecture Audit Memos": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6e1.webp"
last_verified: "2026-12-29"
---

# `CHU-6E1`: Kernel, Browser & Baseband Vulnerability Research

![CHU-6E1 Kernel Browser and Baseband Vulnerability Research](../../../assets/images/courses/chu-6e1.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 1 | Track E (`MSC-E`) | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Hybrid) | Tartarus | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

High-assurance computing rests on three foundational trust boundaries that expose vast, complex attack surfaces to untrusted inputs: operating system kernels (mediating hardware privileges, IPC, and driver interfaces), modern web browsers (executing hostile JavaScript, WebAssembly, and media parsers inside multi-process sandboxes), and cellular baseband processors (parsing untrusted 3GPP air-interface protocol frames directly inside real-time operating systems with direct access to device memory). When a subtle lifetime bug, type-confusion flaw, lock-ordering race, or ASN.1 length-miscalculation breaches any of these boundaries, higher-layer application defenses lose their isolation assumptions instantaneously.

Students graduating from CyberHeaven University's M.Sc. FCAD between 2029 and 2031 enter a landscape transformed by partial memory-safety adoption and hardware-assisted compartmentalization. In December 2025, the Linux Kernel Maintainers Summit formally concluded the Rust-in-Linux experiment, establishing Rust as a permanent mainline kernel language; Cloudflare migrated its edge proxy to Rust (FL2/Oxy); Android drove memory-safety vulnerabilities below `20%` of annual defects (down from `223` in 2019 to under `50` in 2024 per secondary industry reporting) and shipped a Rust DNS parser inside Pixel 10 baseband firmware. Yet the defensive problem is far from solved. The Linux kernel's first Rust CVE (`CVE-2025-68260`, a concurrency/race-condition flaw in `rust_binder`), unsafe Foreign Function Interface (FFI) shims, speculative-execution side channels, Bring-Your-Own-Vulnerable-Driver (BYOVD) abuse of signed kernel drivers, JIT compiler optimization soundness bugs, and legacy C/C++ cellular protocol stacks prove that memory safety alone eliminates only one slice of systemic risk.

`CHU-6E1` approaches vulnerability research strictly as a **defensive empirical science**. Rather than teaching weaponized exploitation, students study the exact architectural invariants, compiler/JIT lowering semantics, memory-allocator internals, and protocol state machines across kernels, browsers, and emulated basebands—diagnosing why historic and synthetic vulnerabilities arise, constructing minimal non-weaponized crash triggers inside isolated **Tartarus** containers, engineering structural mitigations (Rust boundary rewrites, Pointer Authentication / Memory Tagging, Site Isolation hardening, driver blocklist policies), and measuring residual attack surfaces quantitatively.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6E1` (`>= 84%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (OS Kernel Isolation & Concurrency Root-Cause Analysis):** Diagnose memory-lifetime, reference-counting, race-condition, and privilege-boundary defects across Linux and Windows kernel subsystems—including syscall argument validation, page-table isolation, IPC (e.g., Binder/io_uring patterns), and signed-driver trust boundaries—and analyze kernel memory artifacts forensically.
2. **ILO-2 (Browser Engine & Sandbox Architecture):** Analyze the trust boundaries of modern multi-process browsers, including Same-Origin Policy enforcement, DOM/IPC serialization, JIT compiler optimization assumptions (range analysis, type speculation, garbage collection invariants), WebAssembly linear-memory isolation, and OS-level renderer sandboxes.
3. **ILO-3 (Cellular Baseband & Protocol-Parser Security):** Model the real-time execution environment, memory layout, and untrusted parsing surfaces of cellular baseband processors (3GPP NAS/RRC/ASN.1 parsers), using transparent full-system emulation inside isolated ranges to identify state-machine and bounds-checking failures without RF transmission.
4. **ILO-4 (Binary Analysis, Reverse Engineering & Instrumentation):** Apply static disassembly, intermediate-representation lifting (Ghidra P-Code), control-flow graph recovery, dynamic binary instrumentation, and taint analysis to trace untrusted input propagation from external interfaces to fault sites in compiled C/C++ and mixed Rust/FFI binaries.
5. **ILO-5 (Structural Mitigation & Hardware-Assisted Hardening):** Design, implement, and empirically evaluate layered defenses—including memory-safe Rust boundary refactoring, `unsafe`/FFI invariant auditing, hardware mitigations (PAC, MTE, CFI, HVCI/VBS, IOMMU DMA isolation), allocator hardening, and parser compartmentalization—quantifying both security coverage and performance overhead.
6. **ILO-6 (Ethical Restraint & Coordinated Remediation Engineering):** Construct strictly non-weaponized minimal root-cause reproducers, comprehensive regression tests, and coordinated-disclosure vulnerability reports compliant with the CHU Adversarial Covenant, Linux Foundation CVD practices, and EU Dual-Use Regulation `(EU) 2021/821`.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Root-Cause Exam + Weekly Audit Memos | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-3`, `ILO-4` | Tartarus Lab (`Build`, `Prove`, `Break`) + Oral Defence | Cybersecurity Researcher |
| `ILO-5` | Tartarus Lab (`Defend`) + Air-Gapped Exam | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-6` | Tartarus Lab (`Litigate`) + Oral Defence | Cybersecurity Researcher, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-500` (Pre-Term Diagnostic Bridge, 0 ECTS):** Verifies graduate readiness in C/C++ undefined behavior, Rust ownership and `unsafe` contracts, x86-64/ARM64 calling conventions and virtual memory paging, OS process/kernel isolation, and binary disassembly fundamentals.

### Math-to-Metal Traceability Chain

`CHU-6E1` grounds graduate vulnerability research in explicit structural invariants rather than ad-hoc trial-and-error:

1. **Type Systems & Compiler Semantics $\to$ JIT & Rust/C FFI Soundness:** Reasoning about why a speculative JIT optimization removes a bounds check or why a Rust `unsafe` linked-list primitive breaks aliasing under concurrent access (`CVE-2025-68260` class) reduces directly to violations of operational semantics, lifetime preconditions, and concurrent lock invariants.
2. **Hardware Privilege & Memory Layout $\to$ Kernel & Baseband Containment:** Virtual address translation, Supervisor Mode Access Prevention (SMAP/PAN), IOMMU page tables, ARM Pointer Authentication (PAC), and Memory Tagging Extension (MTE) translate hardware security boundaries into concrete containment invariants checked during both static auditing and live forensic memory inspection—including cross-view verification comparing userland/linked-list OS views (`_EPROCESS`, `PEB`) against independent kernel `VAD` trees and pool-tag scans (*The Art of Memory Forensics*), four-layer kernel interception auditing (*Rootkits and Bootkits*), and Windows IRQL/MDL and ARMv7/Thumb-2 idioms (*Practical Reverse Engineering*).
3. **Formal Grammars & Binary Lifting $\to$ Attack-Surface Minimization:** Browser DOM Same-Origin Policy `(scheme, host, port)` vs. HTTP cookie scoping asymmetries and `about:blank`/`data:` origin-inheritance quirks (*The Tangled Web*), linear-sweep vs. recursive-traversal disassembly limits and ELF64 PLT/GOT lazy-binding / `PT_GNU_RELRO` mechanics (*Practical Binary Analysis*), and Ghidra's fundamental epistemic caveat that decompilation has no canonical inverse (*The Ghidra Book*) prove that analysts must verify C pseudocode against underlying P-Code/assembly while migrating fragile C protocol and 3GPP ASN.1 baseband decoders to formally bounded Rust crates.
4. **Track E Progression:** Root-cause analysis mastered in `CHU-6E1` directly feeds automated PoV validation in `CHU-6E2`, bare-metal firmware rehosting in `CHU-6E3`, and dual-use disclosure architecture in `CHU-6E6`.

---

## 16-Week Schedule

Aligned with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` exam/defense weeks; `5 ECTS = 140` total student hours), `CHU-6E1` sequences kernel, browser, baseband, and cross-domain mitigation science across 16 structured weeks:

| Week | Module Topic & Theoretical Foundations | Tartarus Lab Studio & Defensive Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Vulnerability Research as Defensive Science: Taxonomies, Threat Models, CHU Adversarial Covenant & Dual-Use Boundaries | Provision air-gapped Tartarus workspaces; verify zero external egress, snapshot rollback, and sanitizer toolchains | Covenant Attestation & Lab Environment Check |
| 2 | Binary Internals, ELF/PE Loaders, Control-Flow Graph Recovery & Ghidra P-Code IR Lifting | Script headless Ghidra P-Code data-flow slices across synthetic C/C++ binaries to flag unchecked length arithmetic | Audit Memo 1 (IR-Level Slicing) |
| 3 | Dynamic Binary Instrumentation (DBI), Taint Propagation & Coverage-Guided Harness Design | Build isolated DBI taint monitors tracking untrusted packet fields into heap allocation sites inside synthetic targets | Audit Memo 2 (Taint Boundary Map) |
| 4 | OS Kernel Architecture I: Syscall Boundaries, User/Kernel Copy Invariants, TOCTOU & Race Conditions | Audit a synthetic Linux kernel module (`ioctl` + shared ring buffer) in QEMU/Tartarus using KASAN and KCSAN | Lab Milestone 1 (Synthetic Kernel Target Build) |
| 5 | OS Kernel Architecture II: Allocator Internals (SLUB/Slab), Reference Counting, UAF Root Causes & Rust-in-Kernel Lessons (`CVE-2025-68260`) | Compare identical toy IPC queue implementations in C vs. Rust (`unsafe` FFI shim); trigger concurrency invariant failure under KCSAN | Audit Memo 3 (Memory-Safe Concurrency Analysis) |
| 6 | Kernel Trust Boundaries, Signed Drivers, BYOVD Root Causes, HVCI/VBS & Memory Forensics | Inspect synthetic kernel memory dumps to detect unverified driver hooks, token anomalies, and missing IOMMU/HVCI isolation | Audit Memo 4 (Kernel Forensic Invariants) |
| 7 | Browser Architecture I: Multi-Process Isolation, Same-Origin Policy, Site Isolation & IPC Serialization | Map trust boundaries in a toy multi-process browser renderer/broker pair; audit IPC message validation schemas | Lab Milestone 2 (Toy Browser IPC Spec) |
| 8 | Browser Architecture II: JavaScript/Wasm JIT Optimization Pipelines, Range Analysis & Type-Confusion Root Causes | Analyze a deliberately simplified toy bytecode-to-IR optimizer; construct a minimal non-weaponized assertion trigger showing range-check elision | Mid-Term Tier 0 Air-Gapped Root-Cause Quiz (Formative) |
| 9 | Browser Hardening & Security-Scanner Isolation: PartitionAlloc/Oilpan Concepts, Sandboxing (`seccomp-bpf`) & AV/EDR Parser Containment | Audit a toy content-scanner parser (drawing defensive lessons from security-scanner attack-surface studies) and isolate it inside a Wasm/`seccomp` sandbox | Audit Memo 5 (Parser Compartmentalization) |
| 10 | Mobile OS & Hardware-Backed Isolation: Verified Boot, SELinux MAC, Binder IPC & Trusted Execution Boundaries | Audit synthetic SELinux policy rules and Binder transaction descriptors for confused-deputy privilege escalation | Audit Memo 6 (MAC & IPC Policy Audit) |
| 11 | Cellular Baseband Architecture I: Real-Time OS Internals, Memory Maps, Shared-Memory AP-BP IPC & Threat Surfaces | Configure isolated baseband firmware emulation (FirmWire conceptual workflow) on a synthetic educational RTOS image inside Tartarus | Lab Milestone 3 (Emulated Baseband Harness) |
| 12 | Cellular Baseband Architecture II: 3GPP Protocol Parsing (ASN.1/TLV/NAS/RRC) & Memory-Safe Parser Migration (Pixel 10 Rust DNS Lesson) | Inject malformed synthetic TLV frames into the emulated toy baseband parser; measure crash root causes under ASan/UBSan | Audit Memo 7 (Protocol-Parser Root Cause) |
| 13 | Hardware-Assisted Mitigations & Side-Channel Boundaries: ARM PAC, MTE, Intel CET/CFI, SMAP/PAN & Speculative-Execution Defenses | Benchmark CFI, MTE-emulated tagging, and Rust safe-parser wrappers against synthetic defect suites; measure latency/memory delta | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break` & Root-Cause Attribution:** Peer-Audited Multi-Domain Synthetic Crucible | Receive peer-team hardened synthetic kernel/browser/baseband stack in Tartarus; uncover residual root causes via fuzzing/IR slicing | Root-Cause Trigger & Forensic Trace Pack |
| 15 | **Five-Phase Signature Lab — `Defend` & Structural Remediation:** Patch Engineering, Regression Suites & Defense Verification | Ship minimal, memory-safe patches, `seccomp`/IOMMU policies, and automated sanitizer regression tests; pass peer & automated re-audit | Hardened Patch & Benchmark Report |
| 16 | **Five-Phase Signature Lab — `Litigate`:** Coordinated Disclosure Engineering, CRA Art. 14 Framing & Mock Vivas | Draft Linux Foundation CVD advisories and dual-use screening memos for all synthetic findings; conduct timed mock oral defences | Final Lab Dossier + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Tier 0 Air-Gapped Root-Cause & Mitigation Exam and 25-minute individual technical oral defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6E1` is the **Tartarus Tri-Boundary Isolation & Hardening Crucible**, executed strictly inside air-gapped **Tartarus Tier-4** virtualization pods against synthetic educational components. No external binaries, live cellular basebands, or production browsers are targeted.

### Build

Each student team implements and instruments a compact, deliberately scoped **Tri-Boundary Reference Stack** compiled with full debug symbols and sanitizers (`ASan`, `UBSan`, `KASAN`, `KCSAN`) inside an isolated QEMU/Tartarus harness:

1. **Synthetic Kernel IPC Module (C + Rust FFI):** A minimal virtual character device and ring-buffer IPC broker exposing user-to-kernel message passing, reference-counted session objects, and a Rust-backed validation helper invoked across an `unsafe` FFI boundary.
2. **Toy Browser Broker & Bytecode Optimizer:** A two-process HTML/IPC broker paired with a miniature typed bytecode optimizer that performs constant folding and array-bounds check elimination inside a `seccomp-bpf`-sandboxed worker process.
3. **Synthetic Baseband TLV/ASN.1 Frame Decoder:** A bare-metal RTOS-style binary protocol parser (running under QEMU user/system emulation) that decodes synthetic 3GPP-inspired Type-Length-Value signaling headers and nested DNS/configuration options.

Below is an illustrative **toy deliberately-vulnerable lab snippet** (C) paired with its **defensive Rust mitigation** demonstrating the exact boundary transition analyzed in Week 5 and Week 12:

```c
/* TOY SYNTHETIC LAB SNIPPET — DELIBERATELY VULNERABLE (Tartarus Isolated Scope Only)
 * Root cause: missing destination-capacity bound on untrusted TLV length against fixed 64-byte stack buffer. */
#include <stdint.h>
#include <string.h>

int parse_synthetic_tlv_vuln(const uint8_t *frame, size_t frame_len, uint8_t *out_buf) {
    if (frame_len < 4) return -1;
    uint16_t claimed_len = ((uint16_t)frame[2] << 8) | frame[3];
    /* Defect: fails to bound claimed_len against BOTH frame_len - 4 and caller buffer capacity (64). */
    if (claimed_len > frame_len - 4) return -1;
    memcpy(out_buf, frame + 4, claimed_len); /* Stack/heap OOB write if claimed_len > 64 */
    return (int)claimed_len;
}
```

```rust
/* DEFENSIVE MITIGATION — Memory-Safe Bounded Parser (No unsafe, Zero OOB) */
#[derive(Debug, PartialEq, Eq)]
pub enum ParseError { TruncatedFrame, LengthExceedsPayload, ExceedsMaxCapacity }

pub fn parse_synthetic_tlv_safe(frame: &[u8]) -> Result<[u8; 64], ParseError> {
    if frame.len() < 4 { return Err(ParseError::TruncatedFrame); }
    let claimed_len = u16::from_be_bytes([frame[2], frame[3]]) as usize;
    let payload = &frame[4..];
    if claimed_len > payload.len() { return Err(ParseError::LengthExceedsPayload); }
    if claimed_len > 64 { return Err(ParseError::ExceedsMaxCapacity); }
    let mut out = [0u8; 64];
    out[..claimed_len].copy_from_slice(&payload[..claimed_len]);
    Ok(out)
}
```

### Prove

Prior to adversarial peer exchange, students author explicit **trust-boundary invariant specifications** and static/dynamic audit proofs covering:

- **Kernel Lock & Lifetime Invariants:** Lock-ordering graph proving absence of AB-BA deadlocks, strict reference-count monotonicity rules across error paths, and explicit `// SAFETY:` contracts on every Rust FFI boundary.
- **Browser Sandbox & Optimizer Soundness Conditions:** Formal pre- and post-conditions for every range-analysis rewrite rule in the toy optimizer, plus a `seccomp-bpf` allowlist proof enumerating every permitted syscall and verifying that no filesystem/network escape primitives are reachable from the worker process.
- **Parser Totality & Boundedness:** Grammar specification (ABNF/state-machine table) proving total parsing over arbitrary byte sequences with strict upper bounds on recursion depth, memory allocation, and CPU cycles.

### Break

In Week 14, teams swap hardened Tri-Boundary Reference Stacks inside air-gapped Tartarus pods (supplemented by faculty-seeded synthetic defects mirroring real architectural failure classes: lock-free race conditions, optimizer range-widening bugs, IPC integer truncations, and nested TLV length overflows). Teams must:

1. Apply headless Ghidra P-Code slicing, DBI taint analysis, and coverage-guided fuzzing harnesses to locate **at least three distinct root-cause defects** across the kernel, browser, and baseband layers.
2. Produce **strictly non-weaponized minimal crash/assertion reproducers** (`ASan`/`KASAN`/`KCSAN` logs + minimized input bytes) alongside a forensic call-stack and memory-state reconstruction demonstrating *which exact invariant failed*—never weaponizing a crash into code execution or privilege-escalation payloads.

### Defend

In Week 15, teams remediate every discovered defect in their own Tri-Boundary Reference Stack and verify defense-in-depth resilience:

- **Memory-Safe Refactoring:** Replace vulnerable C protocol/IPC decoders with safe Rust crates audited with zero unjustified `unsafe` blocks and bounded allocation policies.
- **Compiler & Hardware Hardening:** Enable Clang/LLVM Control Flow Integrity (CFI), stack-clash protection, strict kernel allocator hardening flags, emulated ARM PAC/MTE tagging checks, and tightened `seccomp-bpf` filters.
- **Kernel Forensic & Driver Controls:** Implement synthetic signed-driver policy verification and memory-integrity baseline checks modeling Windows HVCI/VBS and Linux kernel lockdown defenses against BYOVD-class abuse.
- **Regression Verification:** Deliver automated CI fuzzing/sanitizer suites proving `0` crashes across `>= 10^6` mutated inputs per boundary and documenting CPU/memory overhead tradeoffs.

### Litigate

In Week 16, each team converts its verified findings into a regulator- and maintainer-ready **Coordinated Disclosure & Assurance Package**:

- **Linux Foundation CVD Advisory:** Structured vulnerability notice specifying affected synthetic component versions, exact CWE classification, root-cause technical summary, minimal sanitizer test vector, fixed commit diff, and proposed disclosure embargo window.
- **CRA Art. 14 & Dual-Use Screening Memo:** Assesses whether each finding would trigger the 24-hour/72-hour reporting clock under **EU Cyber Resilience Act (Reg. (EU) 2024/2847) Art. 14** if discovered actively exploited in a commercial EU product, and documents export-control classification screening under **EU Dual-Use Regulation (EU) 2021/821** (including the November 20, 2026 Annex I update) demonstrating that defensive root-cause analysis and patches remain strictly outside controlled weaponized intrusion-software transfer.

---

## Assessment & Rubric

`CHU-6E1` combines **Tier 0** air-gapped conceptual mastery with **Tier 1** audited instrumentation inside Tartarus. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Root-Cause & Mitigation Analysis Exam** | `30%` | 3-hour closed-book written/disassembly exam in RF-shielded Tier 0 hall (zero AI, offline manuals only) | `>= 65%` |
| **Tartarus Multi-Domain Vulnerability & Hardening Lab** | `40%` | Five-Phase Tri-Boundary stack: Build + Invariant Proofs + Minimal Reproducers + Hardened Patches + CVD/CRA Dossier (Tier 1 with mandatory prompt/tool audit log) | `>= 70%` |
| **Individual Technical Oral Defence** | `20%` | 25-minute live Tier 0 technical interrogation on student's own P-Code scripts, crash traces, and Rust/C patches | `>= 65%` |
| **Weekly Binary & Architecture Audit Memos** | `10%` | 7 concise root-cause & mitigation audit briefs across kernel, browser, mobile, and baseband domains | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Root-Cause Precision** | Pinpoints exact instruction/IR invariant breach, lifetime/lock semantics, and minimal trigger across all 3 domains | Identifies accurate root causes in 2–3 domains with minor omissions in edge-case triggers | Locates crashes via fuzzing but confuses symptom (segfault) with underlying invariant failure | Fails to isolate root causes or attempts prohibited weaponization |
| **Structural Mitigation Quality** | Ships idiomatic zero-`unsafe` Rust/hardened boundaries, passes `10^6`-input regression, quantifies overhead accurately | Patches all reported flaws cleanly with working regression tests and reasonable hardening | Applies superficial input checks without addressing architectural trust-boundary weakness | Patch breaks core functionality, introduces regressions, or leaves defect reachable |
| **Binary & Forensic Methodology** | Reproducible Ghidra P-Code/DBI scripts and clean kernel-memory artifact traces with zero manual guesswork | Sound static and dynamic analysis workflows with clear documentation | Heavy manual reversing without repeatable instrumentation or clear trace evidence | Unreproducible analysis or unverified AI-generated explanations |
| **Oral Defence & Ethical Rigor** | Traces live disassembly and lock graphs fluently; articulates CVD, CRA Art. 14, and EU 2021/821 boundaries crisply | Explains own code, patches, and disclosure duties accurately with minor prompting | Hesitates on JIT/baseband trust boundaries or export-control distinctions | Cannot defend submitted artifacts or violates safety/AI disclosure rules |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners probe understanding without AI assistance using perturbations of the following 10 graduate-level questions:

1. **Memory Safety vs. Concurrency Defects (`CVE-2025-68260` Lesson):** *Why did migrating a Linux kernel IPC driver such as `rust_binder` to Rust fail to prevent `CVE-2025-68260`? Distinguish clearly between defects eliminated by Rust's borrow checker and defects that survive across `unsafe` abstractions or concurrent lock-ordering errors.*
   - *Expected Mastery:* Explains that safe Rust prevents data races and temporal/spatial memory unsafety in safe code, whereas interior mutability inside `unsafe` intrusive linked lists, FFI invariants, and logical race conditions remain possible if synchronization invariants are mis-specified.
2. **Kernel User-Pointer Double-Fetch (TOCTOU):** *Inspect this 12-line synthetic `ioctl` handler that validates a length field directly from user-mapped memory twice. Trace the exact race window, explain how SMAP/PAN interacts with it, and specify the canonical single-copy kernel defense.*
   - *Expected Mastery:* Shows concurrent user-thread mutation between check and use; notes SMAP blocks accidental direct dereference but does not stop two separate `copy_from_user()` calls; requires copying once into a private kernel struct before validation.
3. **BYOVD & Driver Signing Limits:** *Why does mandatory kernel code signing alone fail to stop Bring-Your-Own-Vulnerable-Driver (BYOVD) abuse as documented in state-actor intrusions? How do HVCI/VBS, Microsoft's vulnerable-driver blocklist, and IOMMU isolation address different layers of this threat?*
   - *Expected Mastery:* Explains that legitimately signed legacy drivers exposing arbitrary physical-memory/MSR primitives pass signature checks; details how HVCI enforces hypervisor-protected code integrity, blocklists revoke known-bad hashes/certificates, and IOMMU restricts DMA.
4. **Browser Site Isolation & Renderer Compromise Containment:** *Explain the architectural threat model of Chromium-style Site Isolation. If a renderer process is compromised by a hypothetical JIT type-confusion bug, what exact cross-origin data should remain inaccessible, and which IPC validation failures in the browser broker can undermine that guarantee?*
   - *Expected Mastery:* Articulates process-per-site isolation, CORB/ORB filtering, and why the broker must treat every renderer IPC message as untrusted (validating origin locks, handle ownership, and integer bounds server-side).
5. **JIT Range-Analysis Soundness:** *In a speculative JIT compiler, why can an off-by-one error in integer range modeling (e.g., mishandling `-0`, `NaN`, or signed overflow) lead to unsafe bounds-check elimination? How do formal verifier passes or runtime hardening mitigate this failure class?*
   - *Expected Mastery:* Traces how an unsound static range causes the compiler to elide a downstream array bounds check; discusses IR verification passes, sandboxed pointer cages, and trap-based bounds checks.
6. **Security-Scanner Attack Surface Paradox:** *Drawing on the architectural dissection of antivirus and EDR engines, why do complex file-format parsers running inside privileged kernel drivers or `SYSTEM`/`root` daemons expand the attack surface, and how do you architect a zero-privilege scanning pipeline?*
   - *Expected Mastery:* Explains parsing untrusted hostile files at maximum privilege; specifies moving all format parsing/decompression into unprivileged, memory-safe, `seccomp`/Wasm-sandboxed workers communicating over strictly typed IPC.
7. **Cellular Baseband Threat Boundary & Emulation Fidelity:** *Why is dynamic vulnerability analysis of cellular basebands historically harder than user-space Linux binaries? Explain how full-system rehosting frameworks like FirmWire overcome missing hardware peripherals while keeping testing isolated from live RF spectrum.*
   - *Expected Mastery:* Details proprietary RTOS formats, undocumented memory-mapped I/O peripherals, and RF regulatory hazards; explains peripheral stubbing, snapshot fuzzing, and deterministic protocol frame injection in software emulation.
8. **Baseband Parser Hardening Trade-Offs:** *Why did shipping a Rust DNS parser inside Pixel 10 baseband firmware represent an architectural milestone rather than a trivial library swap? Discuss `no_std` constraints, real-time latency budgets, and FFI boundary risks.*
   - *Expected Mastery:* Addresses deterministic memory footprint (no unbounded heap/GC), strict interrupt latency, static binary size, and guarding the C-to-Rust FFI boundary with explicit slice/length contracts.
9. **Ghidra P-Code IR vs. Architecture-Specific Disassembly:** *Why do graduate vulnerability auditors write automated static-slicing rules against Ghidra's P-Code intermediate representation rather than raw x86-64 or ARM64 instruction strings?*
   - *Expected Mastery:* Explains ISA-independence, explicit SSA/varnode data-flow representation, uniform modeling of flags/side effects, and scalability across heterogeneous kernel and baseband architectures.
10. **Minimal Non-Weaponized PoV vs. Dual-Use Controlled Technology:** *How do you distinguish an educational, non-weaponized sanitizer crash trigger and patch diff from controlled "intrusion software" or weaponized exploit material under CHU policy and EU Dual-Use Regulation `(EU) 2021/821`?*
    - *Expected Mastery:* Distinguishes demonstrating an invariant breach (minimal input + sanitizer trace + patch) from payload delivery, mitigation bypass, or unauthorized target execution; cites public-domain/basic scientific research carve-outs and mandatory Ethics Committee pre-screening.

---

## AI Policy

`CHU-6E1` operates under a **Tier 0/1 Hybrid AI Policy**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly enforced for the Air-Gapped Root-Cause & Mitigation Exam, the Mid-Term Quiz, and the 25-minute Individual Technical Oral Defence inside RF-shielded halls (protecting against hidden AI wearables). Students must trace disassembly, lock graphs, and trust boundaries independently.
- **Tier 1 (Audited Force-Multiplier Orchestration):** Permitted in the Tartarus Signature Lab and Weekly Audit Memos for automating Ghidra P-Code scripts, summarizing complex codebase call graphs, drafting Rust parser scaffolding, and generating fuzzing seed corpora. Every Tier 1 usage requires a signed Git provenance history, a complete prompt/agent audit log documenting accepted vs. rejected outputs, and independent human verification via sanitizers and differential tests (reflecting ISC2 2026 findings that `64%` of practitioners remain personally accountable for AI failures).
- **EU AI Act Compliance:** No emotion recognition or automated punitive grading is permitted (**EU AI Act Art. 5**). Any optional formative viva practice tool displays upfront **Art. 50** AI transparency notices (active August 2, 2026), preserves human-only summative grading, and remains subject to **Annex III** conformity prior to **December 2, 2027**.

---

## Safety & Dual-Use Scope

`CHU-6E1` enforces CyberHeaven University's strictest Track E safety boundary:

- **Strictly Conceptual, Analytical & Defender-Framed:** All lectures, audit memos, and lab exercises study root causes, invariant failures, detection artifacts, and architectural mitigations. No weaponized exploits, return-oriented programming (ROP) chains targeting real software, shellcode, persistence implants, or evasion recipes are taught, generated, or accepted for credit.
- **Air-Gapped Tartarus Scope Only:** Every dynamic analysis and fuzzing exercise runs exclusively inside isolated Tartarus virtualization pods against synthetic educational stacks or explicitly designated open-source lab snapshots. Zero RF transmission, zero cellular network interaction, and zero external IP connectivity exist inside lab pods.
- **Export Control & Governance Veto:** Course materials and student lab artifacts are governed by the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (incorporating the **November 20, 2026** Annex I replacement under Delegated Regulation `(EU) 2026/2288`), and **Linux Foundation CVD** guidelines. Any student proposing thesis follow-up work touching real-world kernel, browser, or baseband targets must obtain prior written clearance from the **Ethics & Dual-Use Export Compliance Committee**.

---

## Readings & Resources

### Core Books & Technical Treatises
1. **Dennis Andriesse**, *Practical Binary Analysis: Build Your Own Linux Tools for Binary Instrumentation, Analysis, and Disassembly* (No Starch Press, 2019; ISBN 978-1-59327-912-7) — Foundations of ELF64 PLT/GOT internals, linear-sweep vs. recursive disassembly, DBI, taint analysis, and symbolic execution.
2. **Bruce Dang, Alexandre Gazet, Elias Bachaalany, and Sébastien Josse**, *Practical Reverse Engineering: x86, x64, ARM, Windows Kernel, Reversing Tools, and Obfuscation* (Wiley, 2014; ISBN 978-1-118-78731-1) — Multi-architecture disassembly (x86-64/ARMv7/Thumb-2), Windows kernel IRQL/MDL internals, and deobfuscation.
3. **Chris Eagle and Kara Nance**, *The Ghidra Book: The Definitive Guide* (No Starch Press, 2020; ISBN 978-1-71850-102-7) — P-Code intermediate representation, decompiler epistemic limits, and headless scripting automation.
4. **Chris Eagle**, *The IDA Pro Book* (2nd ed., No Starch Press, 2011) — Control-flow graph reconstruction, cross-reference analysis, and binary type recovery.
5. **Michael Hale Ligh, Andrew Case, Jamie Levy, and AAron Walters**, *The Art of Memory Forensics: Detecting Malware and Threats in Windows, Linux, and Mac Memory* (Wiley, 2014; ISBN 978-1-118-82509-9) — OS kernel memory structures, cross-view `psxview`/VAD verification, and forensic integrity analysis.
6. **Alex Matrosov, Eugene Rodionov, and Sergey Bratus**, *Rootkits and Bootkits: Reversing Modern Malware and Next Generation Threats* (No Starch Press, 2019; ISBN 978-1-59327-716-1) — Conceptual four-layer kernel interception, KMCS boundaries, early-boot asymmetry, and UEFI integrity defense models.
7. **Michal Zalewski**, *The Tangled Web: A Guide to Securing Modern Web Applications* (No Starch Press, 2012; ISBN 978-1-59327-388-0) — Browser security architecture, DOM SOP vs. cookie scoping asymmetry, `about:blank`/`data:` origin inheritance, and HTTP/URL parser differentials.
8. **Nikolay Elenkov**, *Android Security Internals: An In-Depth Guide to Android's Security Architecture* (No Starch Press, 2014) — Mobile verified boot, SELinux MAC, Binder IPC, and sandbox architecture.
9. **James Forshaw**, *Attacking Network Protocols: A Hacker's Guide to Capture, Analysis, and Exploitation* (No Starch Press, 2017) — Conceptual protocol framing/parsing defect taxonomies and defensive protocol engineering.
10. **Joxean Koret and Elias Bachaalany**, *The Antivirus Hacker's Handbook* (Wiley, 2015) — Used strictly for architectural lessons on hardening and sandboxing privileged security-scanner parsers.
11. **Allen Harper, Ryan Linn, Stephen Sims, Michael Baucom, Huáscar Tejeda, Daniel Fernandez, and Moses Frost**, *Gray Hat Hacking: The Ethical Hacker's Handbook* (6th ed., McGraw-Hill, 2022) — Coverage-guided fuzzing concepts, crash triage, and coordinated defensive mitigation.

### Peer-Reviewed Papers, Advisories & Standards
12. **Grant Hernandez, Marius Muench, Dominik Maier, Alyssa Milburn, Shinjo Park, Tobias Scharnowski, Tyler Tucker, Patrick Traynor, and Kevin R. B. Butler**, *FirmWire: Transparent Dynamic Analysis for Cellular Baseband Firmware*, NDSS 2022 — [https://www.ndss-symposium.org/ndss-paper/auto-draft-244/](https://www.ndss-symposium.org/ndss-paper/auto-draft-244/).
13. **Charles Reis, Alexander Moshchuk, and Nasko Oskov**, *Site Isolation: Process Separation for Web Sites within the Browser*, USENIX Security 2019 — [https://www.usenix.org/conference/usenixsecurity19/presentation/reis](https://www.usenix.org/conference/usenixsecurity19/presentation/reis).
14. **Linux Kernel Mailing List (Miguel Ojeda)**, *rust: conclude the Rust experiment* (December 13, 2025) & **Linux CVE Announcement `CVE-2025-68260`** (`rust_binder` race condition) — Primary references on memory-safe kernel adoption and residual concurrency risks.
15. **Peter Kálnai (ESET Research)**, *Amazon-themed campaigns of Lazarus in the Netherlands and Belgium* (WeLiveSecurity, September 30, 2022 — first documented in-the-wild abuse of Dell DBUtil `CVE-2021-21551`) & **Peter Kálnai and Matěj Havránek**, *Lazarus & BYOVD: Evil to the Windows core* (Virus Bulletin VB2022; paired with Avast/Gen Threat Labs 2024 analysis of `CVE-2024-21338` in `appid.sys`) — [https://www.welivesecurity.com/](https://www.welivesecurity.com/) — Defender reference on kernel driver blocklists, PPL protection, and HVCI/VBS hardening.

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6E1` (`volatile_pct: 16`, strictly `<= 18%`) tracks live annual shifts in kernel, browser, and baseband mitigations as of **`2026-12-29`** without modifying the NVAO-locked ILOs:

- **Kernel Memory Safety & Concurrency Watchlist (`2026-12-29`):** Integrates the December 2025 formal conclusion of the Linux Rust experiment alongside lessons from `CVE-2025-68260` (`rust_binder`), evaluating how Rust kernel abstractions interact with locking primitives and unsafe FFI boundaries.
- **Baseband & Mobile Hardening Evolution:** Tracks production memory-safe parser migrations (such as Google's Pixel 10 Rust DNS parser inside baseband firmware and Android's drop below `20%` memory-safety defects per secondary reporting) and evolving ARM PAC/MTE/CHERIoT hardware compartmentalization.
- **Browser Sandbox & Hardware Isolation Tracking:** Refreshes annual case studies covering V8/SpiderMonkey JIT hardening, WebAssembly sandbox isolation models, and Confidential VM guest-kernel attack surfaces (e.g., 2026 CPU-TEE boundary findings such as Mior `CVE-2026-0462` and Skyfall `CVE-2026-40671`).

---

## Diagrams

### Tri-Boundary Attack-Surface & Defensive Containment Model

```mermaid
flowchart LR
    subgraph EXT["Untrusted Inputs (Synthetic Tartarus Streams)"]
        U1["User-Space Syscalls /<br/>Signed Driver IOCTLs"]
        U2["Hostile HTML, JS, Wasm<br/>& Media Payloads"]
        U3["Malformed 3GPP ASN.1 /<br/>TLV Signaling Frames"]
    end

    subgraph BOUND["Three High-Assurance Trust Boundaries"]
        K["OS Kernel Boundary<br/>Single-Copy Validation · Rust IPC<br/>HVCI/VBS · IOMMU · KCSAN"]
        B["Browser Sandbox Boundary<br/>Site Isolation · seccomp-bpf<br/>Hardened JIT · Broker Checks"]
        BB["Baseband RTOS Boundary<br/>FirmWire Emulation · Rust Parsers<br/>Bounds-Checked TLV · AP-BP Isolation"]
    end

    subgraph OUT["Defensive Engineering Outputs"]
        O1["Minimal Sanitizer Trigger<br/>(Zero Weaponization)"]
        O2["Memory-Safe Patch &<br/>10^6-Input Regression Suite"]
        O3["Linux Foundation CVD &<br/>CRA Art. 14 Dossier"]
    end

    U1 --> K
    U2 --> B
    U3 --> BB
    K --> O1
    B --> O1
    BB --> O1
    O1 --> O2
    O2 --> O3
```

### Five-Phase Defensive Vulnerability Research Lifecycle (`CHU-6E1`)

```mermaid
flowchart TD
    B["1. BUILD<br/>Tri-Boundary Synthetic Stack<br/>(Kernel C/Rust · Toy Browser · Baseband TLV)"] --> P["2. PROVE<br/>Lock/Lifetime Graphs · Optimizer Preconditions<br/>seccomp Allowlist & ABNF Bounds"]
    P --> BR["3. BREAK (Tartarus Peer Swap)<br/>Ghidra P-Code Slicing · DBI Taint<br/>Minimal Sanitizer Reproducers Only"]
    BR --> D["4. DEFEND<br/>Zero-unsafe Rust Parsers · CFI/PAC/MTE<br/>Driver Blocklists · Regression CI"]
    D --> L["5. LITIGATE & VIVA<br/>Linux Foundation CVD Advisory<br/>EU 2021/821 & CRA Art. 14 Memo + Tier 0 Oral"]
```
