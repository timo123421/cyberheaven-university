---
code: "CHU-6C2"
title: "CHERI/CHERIoT Pure-Capability OS Porting"
program: "msc"
semester: 1
discipline: "MSC-C"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 0/1"
labs:
  - "Silicon"
  - "Foundry"
prerequisites:
  - "CHU-500"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
  - "Cybersecurity Researcher"
assessment:
  "Air-Gapped Capability Architecture & ABI Exam": 25
  "Pure-Capability OS & CHERIoT Rust Signature Lab": 45
  "Kernel Compartmentalization Oral Defence": 20
  "Weekly ABI, Provenance & Revocation Studios": 10
volatile_pct: 15
image: "../../../assets/images/courses/chu-6c2.webp"
last_verified: "2026-12-29"
---

# `CHU-6C2`: CHERI/CHERIoT Pure-Capability OS Porting

![CHU-6C2 CHERI and CHERIoT Pure-Capability OS Porting](../../../assets/images/courses/chu-6c2.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track C) | Semester 1 (Year 1) | `MSC-C` | `5` | `2.5` | `2-3-0` | **Tier 0/1** (Hybrid) | Silicon, Foundry | `15%` (`<=18%`) |

---

## Overview & 2031 Horizon

For half a century, operating systems have attempted to enforce memory safety and least privilege atop flat integer pointer architectures using coarse page-table boundaries (4 KiB MMU pages) and bolt-on mitigations such as W^X/DEP, ASLR, stack canaries, and pointer authentication. Yet flat virtual addresses carry zero intrinsic provenance, zero spatial bounds, and zero object-level permissions: once a single C/C++ buffer overflow, use-after-free, or unsafe Foreign Function Interface (FFI) bug corrupts a return address or function pointer inside a process or kernel address space, the entire privilege domain collapses into code-reuse execution (Return-Oriented Programming / Jump-Oriented Programming) or data-only privilege escalation. Even memory-safe languages such as Rust cannot eliminate unsafe blocks, kernel concurrency bugs (exemplified by the first Linux kernel Rust CVE, `CVE-2025-68260`, a race condition in `rust_binder` shortly after Rust exited experimental status in mainline Linux in December 2025), or legacy C/assembly libraries linked into firmware and operating systems.

**CHERI (Capability Hardware Enhanced RISC Instructions)** and its microcontroller specialization **CHERIoT (Capability Hardware Extension to RISC-V for Internet of Things)** replace flat integer pointers directly in silicon with unforgeable, hardware-tagged architectural **capabilities** carrying exact spatial bounds, fine-grained permissions, sealing bits, and monotonic provenance. By 2026, CHERI has moved decisively from academic prototype to deployable industrial architecture: CheriBSD and the Arm Morello prototype proved pure-capability POSIX userspace and kernel compartmentalization (CheriABI), Microsoft Research and the CHERIoT Alliance published **CHERIoT RTOS** at SOSP 2025 targeting low-cost MMU-less microcontrollers (such as the CHERIoT Ibex RISC-V core) with fine-grained memory-safe compartments, **CHERIoT Rust** entered developer preview (`riscv32cheriot-unknown-cheriotrtos`) pairing compile-time borrow checking with hardware-enforced compartment sealing, and CHERIoT project figures report `≈3%` silicon-area overhead for CHERIoT compartmentalization on embedded SoC targets.

`CHU-6C2` trains M.Sc. Track C engineers to port operating-system kernels, system call ABIs, memory allocators, and embedded firmware stacks to pure-capability hardware—covering both full-scale **CHERI-RISC-V / Morello (CheriABI)** and microcontroller-scale **CHERIoT RTOS + CHERIoT Rust**. Operating jointly in CyberHeaven University's **Silicon Lab** (FPGA-synthesized CHERIoT Ibex and QEMU/Morello hardware benches) and **Formal Verification & Reproducible Build Foundry** (hermetic LLVM/CHERI-Clang and CHERIoT Rust builds tightened beyond **SLSA v1.2 `Build L3`**'s isolated-build and unforgeable-provenance baseline alongside **`Source L3/L4`**), students resolve the real-world engineering challenges of pointer provenance, compressed capability bounds alignment, temporal memory safety via shadow-bitmap revocation (Cornucopia / CHERIoT hardware revocation), and zero-trust software compartmentalization for safety-critical CPS and sovereign infrastructure.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6C2` (`>= 85%` of course content) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Architectural Capability Semantics & Monotonicity):** Formally define CHERI/CHERIoT architectural capability invariants—valid tag bit (`1`-bit out-of-band integrity tag), provenance validity, monotonic bounds and permission narrowing, representable-bounds compression (CHERI Concentrate floating-point encoding), and object sealing/unsealing (`otypes`)—and contrast hardware capabilities with MMU page tables, Intel CET, and ARM PAC/MTE.
2. **ILO-2 (Pure-Capability C/C++ & Rust ABI Engineering):** Diagnose and remediate sub-object provenance violations, integer-to-pointer round-trips (`uintptr_t` vs. `size_t` vs. `ptraddr_t`), alignment-induced bounds imprecision, varargs/ioctl marshaling bugs, and FFI boundary violations when porting legacy C/C++ and hybrid Rust/C systems software to pure-capability ABIs (CheriABI and CHERIoT).
3. **ILO-3 (Temporal Memory Safety & Hardware-Assisted Revocation):** Design and analyze capability revocation architectures—load-barrier quarantine, shadow capability-location bitmaps (Cornucopia / Cornucopia Reloaded), and CHERIoT's low-cost hardware temporal-revocation engine—quantifying pause latency, allocator quarantine memory overhead, and sweep throughput.
4. **ILO-4 (Fine-Grained Software Compartmentalization):** Architect multi-compartment OS and RTOS subsystems using sealed sentry/data capabilities, hardware-enforced cross-compartment switcher trampolines, least-privilege MMIO delegation (`cheriot_mmio`), and zero-copy bounded buffer sharing so that compromise of a network parser, driver, or unsafe C codec cannot escalate across compartment boundaries.
5. **ILO-5 (Kernel & Pure-Capability Porting Verification):** Port a non-trivial operating-system subsystem (packet/protocol parser, memory allocator, or embedded RTOS driver suite) to CHERI-RISC-V / CHERIoT RTOS (including Rust/C FFI compartments), validate spatial/temporal safety against synthetic memory-corruption and ROP/JOP attack suites, and ship reproducible SLSA v1.2 build provenance.
6. **ILO-6 (Regulatory Assurance & Architectural Liability Defense):** Quantify how hardware-enforced spatial safety and compartmentalization reduce blast radius and compliance burden under EU Cyber Resilience Act (CRA) secure-by-design essential requirements, IEC 62443 / ISO 26262 freedom-from-interference mandates, and EUCC evaluation criteria, while honestly documenting residual non-memory vulnerability classes (logic, concurrency, and side channels).

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Capability Architecture & ABI Exam + Weekly Studios | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Pure-Capability OS & CHERIoT Rust Signature Lab (`Build`, `Prove`) | Cybersecurity Architect, Cybersecurity Researcher |
| `ILO-5` | Pure-Capability Signature Lab (`Break`, `Defend`) + Oral Defence | Cybersecurity Implementer, Cybersecurity Researcher |
| `ILO-6` | Pure-Capability Signature Lab (`Litigate`) + Oral Defence | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-500` (Pre-Term Diagnostic Bridge, Pre-Term S0):** Verifies graduate competency in C/assembly memory layout, ELF linkers/loaders, Rust ownership/unsafe semantics, and operating-system virtual memory prior to pure-capability porting.

### Math-to-Metal Traceability Chain

`CHU-6C2` connects algebraic capability monotonicity and hardware tag pipelines directly to Track C's cyber-physical defense courses and Track D's formal verification spine:

1. **Lattice Ordering on Capabilities $\to$ Hardware Monotonicity Enforcement:** The set of valid capabilities forms a bounded lattice under bounds inclusion $[b', t'] \subseteq [b, t]$ and permission subsetting $P' \subseteq P$; every non-ambient CHERI instruction (`CSetBounds`, `CAndPerm`, `CSeal`) enforces monotonicity in hardware, turning pointer-forgery prevention into an architectural invariant rather than a compiler heuristic.
2. **Floating-Point Bounds Compression $\to$ Allocator Alignment Geometry:** CHERI Concentrate compresses 64-bit base and length into 14–27 exponent/mantissa bits; deriving representable alignment masks $2^{E}$ directly determines heap allocator chunk sizing (`CRRL` / `CRAM` instructions) so adjacent allocations never share overlapping capability bounds.
3. **Why Bolt-On Mitigations Fail $\to$ Hardware Compartmentalization:** Examining why DEP/W^X and ASLR fail under code-reuse (ROP/JOP) and information-leak primitives motivates hardware-tagged return capabilities (`sentry` sealed links) and pure-capability compartmentalization that deterministically stop control-flow hijacking without probabilistic guessing.
4. **Hardware Isolation $\to$ Industrial & Mobility Freedom-from-Interference (`CHU-6C4`, `CHU-6C5`):** Pure-capability CHERIoT compartments directly power `CHU-6C4` (compartmentalized PLC/substation protocol gateways isolating Modbus/IEC 61850 parsers from control loops) and `CHU-6C5` (mixed-criticality automotive/avionics ECUs satisfying ISO 26262 freedom from interference without heavyweight MMU overhead).

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours), `CHU-6C2` blends architectural theory, bare-metal ABI porting studios, and adversarial compartmentalization testing:

| Week | Module Topic & Capability Systems Theory | Silicon & Foundry Studio Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Memory-Corruption Failure Modes, Code-Reuse Limits (ROP/JOP vs. DEP/ASLR/CET/PAC) & Capability-System History | Boot CHERI-RISC-V (CheriBSD/QEMU) and CHERIoT Ibex simulator in Foundry; inspect architectural capability registers (`PCC`, `DDC`, `CSP`) | Studio 1 (Capability Register Inspection) |
| 2 | CHERI Architecture Semantics: Valid Tags, Provenance Tracking, Monotonicity, Permissions & Sealed Capabilities (`otypes`) | Trace tag-clearing traps on forged pointers and out-of-bounds derivations in bare-metal RISC-V assembly (Tier 0) | Problem Set 1 (Monotonicity Proofs) |
| 3 | Compressed Capability Encoding (CHERI Concentrate), Representability Bounds, Alignment Rounding (`CRRL`/`CRAM`) & Memory Overhead | Calculate exact representable bounds for power-of-two and non-power-of-two heap objects; audit allocator rounding edge cases | Studio 2 (Representability & Alignment) |
| 4 | Pure-Capability C/C++ ABI (CheriABI): `intcap_t`, `uintptr_t` vs. `ptraddr_t`, Sub-Object Bounds & Undefined-Behavior Trap Analysis | Port a synthetic legacy C network-frame parser (`~1.5 kLOC`) to pure-capability CheriABI; diagnose provenance loss across integer casts | Studio 3 (CheriABI Parser Port) |
| 5 | Pure-Capability Dynamic Linking, ELF Relocations (`__cap_relocs`), System Call Marshaling & Kernel-User Capability Passing | Inspect ELF capability relocations via `llvm-readelf`; harden a synthetic kernel `ioctl` boundary against forged user pointers | Problem Set 2 (ELF & Syscall ABI) |
| 6 | Hybrid vs. Pure-Capability OS Kernels: CheriBSD Kernel Architecture, Copyin/Copyout Provenance & Device DMA/IOMMU Interaction | Audit kernel pointer-dereference boundaries in a synthetic pure-capability microkernel module; analyze confused-deputy DMA threats | Studio 4 (Kernel Boundary Audit) |
| 7 | Temporal Memory Safety on CHERI: Use-After-Free Taxonomy, Quarantine Allocators, Load Barriers & Cornucopia Shadow-Bitmap Revocation | Instrument a slab allocator with quarantine queues and bitmap capability sweeping; benchmark revocation pause vs. memory footprint | Signature Lab Milestone 1 (Allocator Core) |
| 8 | CHERIoT Architecture Deep Dive: 64-Bit Compressed Capabilities on 32-Bit RISC-V Ibex, MMU-Less Design & Hardware Temporal Revocation | Synthesize CHERIoT Ibex bitstream on Silicon Lab FPGA (or run cycle-accurate Verilator/CHERIoT simulator); inspect hardware revoker | Mid-Term Tier 0 Capability ABI Exam |
| 9 | CHERIoT RTOS Security Model: Switcher Trampoline, Thread Isolation, Sealed Object Allocator & Deterministic Compartment Fault Recovery | Build a two-compartment CHERIoT RTOS firmware image; verify deterministic unwind and error handler recovery on compartment trap | Signature Lab Milestone 2 (RTOS Switcher) |
| 10 | CHERIoT Rust Preview (`riscv32cheriot-unknown-cheriotrtos`): Combining Borrow Checking with Hardware Compartments (`cheri_compartment`, `cheriot_mmio`, `cheriot_sealed`) | Implement a safe Rust control compartment interfacing via bounded FFI capabilities with an isolated legacy C parser compartment | Signature Lab Milestone 3 (Rust-C FFI) |
| 11 | Hardware-Assisted Compartmentalization Patterns: Zero-Copy Bounded Buffers, Least-Privilege MMIO Delegation & Supply-Chain Containment | Apply CHERIoT compartment isolation to a synthetic CPS telemetry stack; enforce per-compartment heap quotas and MMIO capability scoping | Studio 5 (Least-Privilege MMIO Audit) |
| 12 | Performance, Energy & Silicon-Area Engineering: Tag-Controller Cache Design, Capability Aliasing Overhead & Real-Time WCET Analysis | Measure cycle count, RAM/tag overhead, and cross-compartment call latency on FPGA; validate `≈3%` silicon-area and workload-specific runtime overhead targets | Problem Set 3 (WCET & Tag Overhead) |
| 13 | Residual Threat Classes Beyond Memory Safety: Logic Bugs, Concurrency Races (`CVE-2025-68260` Lesson), Side Channels & Speculative Capability Leaks | Audit multi-threaded CHERIoT compartments for TOCTOU races on shared mutable buffers and capability-dependent timing side channels | Studio 6 (Concurrency & TOCTOU Audit) |
| 14 | Reproducible Cross-Compilation & Formal ABI Assurance: Hermetic CHERI-LLVM/Rust Toolchains, SLSA v1.2 Provenance & Sail Formal ISA Spec | Package complete multi-compartment CHERIoT + CheriABI build inside Nix/Foundry hermetic pipeline with SLSA v1.2 Build L3 / Source L3-L4 attestations | Signature Lab Freeze (`Build` + `Prove`) |
| 15 | **Pure-Capability Crucible (`Break` & `Defend`):** Peer Compartmentalization Red-Teaming, Fault Recovery & ABI Patching | Swap compiled CHERIoT/CheriABI firmware images with peer team; attempt confused-deputy, TOCTOU, bounds-imprecision, and DoS escapes; patch | 48-Hour Compartmentalization Breach & Patch Report |
| 16 | Regulatory Assurance (`Litigate`): EU CRA Secure-by-Design Evidence, Freedom-from-Interference Brief & Mock Oral Defences | Draft CRA Annex I essential-requirements mapping and IEC 62443 / ISO 26262 compartmentalization evidence dossier; conduct practice vivas | Final Signature Lab Dossier + Mock Viva |

*(Weeks 17–20: Week 17 = independent review and porting polish; Weeks 18–20 = Tier 0 Air-Gapped Capability Exam and 30-minute individual Kernel Compartmentalization Oral Defence.)*

---

## Five-Phase Signature Lab

The signature studio of `CHU-6C2` is the **Pure-Capability OS & CHERIoT Rust Compartmentalization Lab**, conducted across the **HeavenForge Silicon Lab** (CHERIoT Ibex FPGA / cycle-accurate simulator) and the **Formal Verification & Reproducible Build Foundry** (hermetic CHERI-LLVM and CHERIoT Rust toolchains).

### Build

Students architect, port, and deploy a **Four-Compartment Cyber-Physical Protocol Gateway** running on **CHERIoT RTOS** (with an accompanying pure-capability **CheriABI** userspace test harness), deliberately mixing legacy C and modern Rust to mirror real 2027–2031 embedded supply chains:

1. **Untrusted Wire-Parser Compartment (Legacy C, Pure-Capability):** Ports a deliberately complex legacy C TLV/ASN.1/industrial-frame decoder onto CHERIoT without rewriting it in Rust, wrapped strictly inside an unprivileged compartment possessing zero MMIO capabilities and a strict bounded heap quota.
2. **Cryptographic Attestation & Key-Vault Compartment (CHERIoT Rust):** Implemented in `#![no_std]` CHERIoT Rust using `cheri_compartment` and `cheriot_sealed` attributes; holds long-term Ed25519/session signing keys strictly inside compartment-private sealed objects never directly addressable by any caller.
3. **Safety-Actuator & MMIO Controller Compartment (CHERIoT Rust):** Uses `cheriot_mmio` to restrict hardware register access solely to the exact memory-mapped peripheral range of the synthetic actuator controller, validating decoded commands against deterministic physical safety invariants before actuation.
4. **Watchdog & Fault-Recovery Supervisor:** Configures the CHERIoT RTOS cross-compartment switcher error handler so that any architectural capability trap (`TagViolation`, `BoundsViolation`, `PermitStoreViolation`) inside the untrusted C parser compartment deterministically unwinds, revokes temporary heap allocations, logs a signed telemetry event, and preserves uninterrupted operation of the actuator and key-vault compartments.

### Prove

Students deliver a structured architectural and formal-invariant assurance proof before peer testing:

1. **Capability-Graph Isolation Invariant:** Construct the static capability-reachability graph (from CHERIoT linker audit JSON / `cheriot-audit` manifest) and prove that no transitive path of reachable capabilities connects the Untrusted Wire-Parser Compartment to either the Key-Vault sealed keys or the Safety-Actuator MMIO region.
2. **Spatial & Representability Proof:** Prove that every heap-allocated cross-compartment message buffer obeys CHERI Concentrate alignment rounding (`CRAM`/`CRRL`) so that passed read-only slice capabilities cannot overlap adjacent control structures by even a single byte.
3. **Temporal Revocation Liveness Bound:** Formally bound the worst-case heap quarantine latency and hardware revocation sweep cycles under sustained adversarial frame arrival rates, ensuring the parser compartment cannot starve the actuator compartment of memory.
4. **No-TOCTOU Cross-Compartment Copy Invariant:** Prove that any input buffer passed from the untrusted C compartment into the Rust actuator compartment is either deeply copied into private compartment memory before validation or passed as an immutable read-only capability whose backing memory is inaccessible for concurrent mutation by the caller.

### Break

In Week 15, peer Break-teams receive full source code and compiled binaries of a competing team's Four-Compartment Gateway and execute a **48-hour defensive stress campaign** strictly inside isolated Foundry/Silicon Lab sandboxes (targeting synthetic vulnerabilities injected or naturally present):

1. **Spatial & Temporal Memory-Corruption Stress:** Feed malformed, overflowing, and dangling-reference TLV frames to the untrusted C parser compartment (simulating classic stack/heap corruption and ROP gadget-chaining scenarios) to confirm whether architectural tag/bounds traps cleanly arrest exploitation—or whether overly wide capability bounds (`DDC` leakage or imprecise sub-object bounds) permit intra-compartment data corruption affecting security decisions.
2. **Confused-Deputy & Sealed-Type Abuse:** Attempt to pass crafted capability arguments across compartment boundaries (e.g., passing a pointer to the Key-Vault's own output buffer as an input pointer, or passing an unvalidated writable capability where a read-only slice is expected) to trigger unauthorized state modification or information disclosure.
3. **Cross-Compartment TOCTOU & Resource-Exhaustion Attacks:** Spawn concurrent threads or rapid malformed bursts attempting to mutate shared buffers between check and use, exhaust the shared allocator quota, or trigger unbounded unwind loops that starve the real-time actuator deadline.
4. **Non-Memory Logic & Side-Channel Probing:** Test whether the Key-Vault compartment exhibits timing variance or logic-authorization flaws independent of memory safety (reinforcing the lesson of `CVE-2025-68260` that memory safety alone never equals security).

### Defend

Teams remediate every verified finding from the Break campaign and prove resilience under automated re-testing:

- **Strict Capability-Argument Validation (`check_pointer`):** Enforce explicit hardware permission, bounds, and non-overlap validation on every capability crossing a compartment entry gate, rejecting any writable or unexpectedly bounded caller capability before dereference.
- **Deterministic Quota & Unwind Bounding:** Enforce per-compartment heap-allocator quotas, non-blocking bounded ring buffers, and rate-limited compartment restarts so parser crashes cannot violate actuator worst-case execution time (WCET).
- **Sub-Object Bounds & Constant-Time Vault Hardening:** Enable strict compiler sub-object bounds where ABI-compatible, zeroize stack frames on compartment exit (preventing stack-residue leaks across calls), and verify constant-time execution in the Key-Vault compartment.
- **Reproducible Provenance Verification:** Rebuild the patched image in Foundry's hermetic pipeline meeting **SLSA v1.2 `Build L3`** (isolated builds + unforgeable provenance) and **`Source L4` (Two-party review)** peer sign-off on all compartment-boundary diffs.

### Litigate

Each team submits a **Hardware-Enforced Assurance & Regulatory Compliance Brief** tailored to a European industrial or automotive CTO:

- **EU CRA Secure-by-Design Evidence Package:** Map architectural capability isolation, `cheriot-audit` reachability proofs, and deterministic fault recovery directly to **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** Annex I essential cybersecurity requirements (active for full CE conformity December 11, 2027), explicitly articulating what residual logic/concurrency risks still require CRA Art. 14 vulnerability handling (active September 11, 2026).
- **Freedom-from-Interference Technical Case:** Compare hardware-enforced CHERIoT compartmentalization against traditional MPU/MMU partitioning for mixed-criticality embedded certification (IEC 62443 / ISO 26262), documenting compiler/hardware TCB assumptions and residual silicon-errata liability.

---

## Assessment & Rubric

`CHU-6C2` uses **Tier 0/1 Hybrid Assessment**: architectural capability semantics, ABI diagnostics, and oral defenses are strictly **Tier 0** (air-gapped, zero AI), while large-scale porting refactors and build automation in the Signature Lab operate under **Tier 1** with mandatory signed Git provenance and agent-verification logs. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Capability Architecture & ABI Exam** | `25%` | 2.5-hour closed-book Tier 0 exam (CHERI Concentrate math, provenance tracing, ABI porting fixes, revocation mechanics) | `>= 60%` |
| **Pure-Capability OS & CHERIoT Rust Signature Lab** | `45%` | Four-compartment CHERIoT/CheriABI build, capability-graph proof, 48h peer Break/Defend cycle, SLSA v1.2 provenance, CRA Litigate brief | `>= 65%` |
| **Kernel Compartmentalization Oral Defence** | `20%` | 30-minute individual Tier 0 live interrogation on own linker audit manifests, assembly ABI trampolines, and Rust/C FFI boundaries | `>= 65%` |
| **Weekly ABI, Provenance & Revocation Studios** | `10%` | Bi-weekly graded CheriABI/CHERIoT hands-on porting checkpoints | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Capability Architecture Mastery** | Exact bounds-compression derivations, airtight provenance reasoning, and crystal-clear comparison of CHERI vs. MMU/CET/PAC/MTE | Solid architectural grasp with minor imprecision on edge-case bounds rounding or revocation states | Understands spatial bounds conceptually but errs on tag monotonicity or compressed alignment rules | Treats capabilities as software fat pointers or confuses virtual addresses with provenance |
| **Pure-Capability & Rust-C Porting** | Clean zero-warning CheriABI + CHERIoT Rust/C four-compartment gateway; passes `cheriot-audit` isolation proof and `≈3%` area-overhead target | Working multi-compartment build with clean fault isolation; minor over-privileged capability or non-optimal quota sizing | Compiles on CHERI/CHERIoT but leaks overly broad capabilities or fails clean fault unwind | Disables pure-capability checks, fails compilation, or breaks compartment isolation |
| **Adversarial Verification (`Break`/`Defend`)** | Uncovers subtle confused-deputy or TOCTOU boundary defects; ships verified SLSA v1.2 Build L3 / Source L4 patch with deterministic WCET | Identifies and patches concrete cross-compartment and bounds flaws with clean reproduction tests | Tests only basic buffer overflows without probing confused-deputy, quota, or concurrency surfaces | Fails to reproduce or patch identified boundary defects |
| **Tier 0 Oral Defence** | Traces cross-compartment switcher stack/register sealing live at whiteboard; audits own AI-assisted refactoring diffs with full technical accountability | Explains own compartment boundaries, ELF relocations, and Rust FFI safety cleanly | Hesitates on `cheriot-audit` capability graphs or revocation sweep invariants | Cannot explain own submitted porting code or Tier 1 verification trail |

---

## Oral Defence Question Bank

During the 30-minute **Tier 0 Kernel Compartmentalization Oral Defence**, examiners probe independent authorship and architectural mastery using questions drawn from (and perturbed from) this 10-question bank:

1. **Tag Monotonicity & Pointer Forgery:** *Suppose an attacker in a pure-capability C program casts a valid `uint8_t *` capability to `uintptr_t`, performs bitwise masking that moves the address outside its representable bounds, and casts it back. At what exact instruction is the 1-bit hardware tag cleared, and why can no sequence of unprivileged instructions restore it?*
   - *Expected Mastery:* Traces CHERI Concentrate representable-region overflow clearing the hardware valid tag on out-of-representable address update (or integer-to-pointer cast without valid authority), explaining that tags live out-of-band in tagged memory/registers and hardware enforces strict monotonicity.
2. **CHERI vs. Intel CET / ARM PAC / ARM MTE:** *Why do hardware control-flow and memory-tagging mitigations such as Intel CET, ARM PAC, and ARM MTE remain probabilistic or partial compared to CHERI's deterministic spatial safety and capability compartmentalization?*
   - *Expected Mastery:* Contrasts probabilistic tag entropy (e.g., 4-bit MTE tags with 1/16 collision chance, PAC signing-oracle/brute-force limits, CET protecting only backward/coarse forward edges without data-pointer bounds) against CHERI's deterministic exact spatial bounds, unforgeable provenance tags, and fine-grained intra-address-space compartments.
3. **CHERI Concentrate Alignment Imprecision:** *A legacy C allocator allocates a `12,345`-byte object at an unaligned base address and attempts to set exact capability bounds via `CSetBounds`. Why does the hardware round bounds outward (or fail an exact-bounds instruction), and what security risk arises if the allocator ignores `CRRL`/`CRAM`?*
   - *Expected Mastery:* Explains floating-point exponent/mantissa encoding of base/top offsets; unaligned large objects yield rounded bounds that spill into adjacent heap metadata or neighbor objects, reintroducing limited adjacent-object corruption unless the allocator aligns base and rounds allocation length using `CRAM`/`CRRL`.
4. **Why `uintptr_t` Differs from `ptraddr_t` in CheriABI:** *In pure-capability C (`CheriABI`), why does storing a pointer in `long` or `size_t` break at runtime while storing it in `uintptr_t` preserves provenance, and when must a developer intentionally choose `ptraddr_t` instead?*
   - *Expected Mastery:* Explains that `uintptr_t` is a full capability-width integer (`__uintcap_t`) carrying bounds and tag, whereas `size_t`/`long` holds only a 64-bit integer address (stripping the tag); `ptraddr_t` is used explicitly for non-dereferenceable address arithmetic, hashing, or serialization where provenance must not be leaked.
5. **Cross-Compartment Confused-Deputy Attack:** *In your Four-Compartment CHERIoT Gateway, Compartment A (untrusted parser) invokes an entry point in Compartment B (Key-Vault) passing a caller-supplied output buffer capability. How could Compartment A trick Compartment B into overwriting Compartment B's own private globals if Compartment B skips capability validation, and what exact check stops it?*
   - *Expected Mastery:* Explains that even though Compartment A cannot forge a pointer to B's globals, B could accidentally accept a mis-scoped or overlapping shared capability or alias an untrusted buffer with internal state; B must enforce `check_pointer` verifying required permissions (e.g., `Store`, no `Global` where prohibited), exact bounds, and non-overlap with B's private address ranges.
6. **Hardware Temporal Revocation Mechanics:** *Trace the complete lifecycle of a `free()` call under Cornucopia / CHERIoT temporal safety. Why must freed memory remain in quarantine until a full capability sweep finishes, and how does CHERIoT's hardware revocation engine avoid stop-the-world pauses on real-time microcontrollers?*
   - *Expected Mastery:* Explains that immediate reuse before clearing dangling capabilities in RAM/registers allows use-after-free aliasing; quarantine holds freed regions while a shadow bitmap marks revoked granules and hardware load barriers/background sweeps clear valid tags on any stale capability loaded into registers.
7. **Why Rust Needs CHERIoT (and Vice Versa):** *If a developer writes an entire firmware application in Rust, why does the CHERIoT Rust project (`riscv32cheriot-unknown-cheriotrtos`) still add measurable security value—citing concrete evidence from `CVE-2025-68260` and real-world FFI stacks?*
   - *Expected Mastery:* Explains that Rust's borrow checker does not verify `unsafe` blocks, inline assembly, compiler bugs, or linked C/C++ libraries, nor does it eliminate non-memory logic/concurrency bugs (`CVE-2025-68260` in Linux `rust_binder`); CHERIoT adds dynamic hardware-enforced compartmentalization containing the blast radius of unsafe Rust, C FFI, and compromised third-party crates.
8. **Deterministic Fault Unwind in CHERIoT RTOS:** *When an untrusted C parser compartment triggers a `BoundsViolation` trap during frame decoding, walk through the exact sequence of actions performed by the CHERIoT RTOS switcher to recover cleanly without leaking registers or crashing the Safety-Actuator compartment.*
   - *Expected Mastery:* Details hardware exception entry to the trusted switcher, invocation of the compartment's registered error handler (or forced unwind to caller's trusted stack frame), zeroization of callee registers/stack residue, revocation of transient allocations, and return of an error code to the caller.
9. **Stack-Residue & Intra-Compartment Information Leakage:** *Why does spatial memory safety alone fail to stop a newly invoked compartment from reading stale cryptographic intermediates left on the shared thread stack by a previous compartment call?*
   - *Expected Mastery:* Explains that reusing thread stack memory without zeroization exposes stale plaintext even when every pointer access is strictly in-bounds; requires hardware-assisted or switcher-enforced stack clearing on compartment transitions (`CHERIoT` switcher zeroing).
10. **Live Linker-Audit & Assembly Perturbation:** *Examiner opens the student's `cheriot-audit` JSON manifest and points to one capability export between the Wire-Parser and Actuator compartments: "If we accidentally add the `LoadGlobal` permission to this sealed capability or remove the read-only restriction on the input slice, trace the exact exploit path a Break-team could execute."*
    - *Expected Mastery:* Accurately traces global-capability capture (retaining a transient buffer reference past call return) or concurrent TOCTOU mutation across threads, demonstrating genuine mastery of their submitted design.

---

## AI Policy

`CHU-6C2` operates under CyberHeaven University's **Tier 0/1 Hybrid AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI):** Strictly enforced for the Capability Architecture & ABI Exam, Week 2 bare-metal assembly capability tracing, the Mid-Term ABI Checkpoint, and the 30-minute Kernel Compartmentalization Oral Defence. Students must independently diagnose CHERI tag-clearing traps, alignment rounding, and switcher assembly without LLM assistance.
- **Tier 1 (Force-Multiplier Orchestration with Mandatory Verification):** Permitted during Weeks 4–15 Signature Lab porting (e.g., accelerating mechanical C-to-CheriABI type refactoring, generating synthetic fuzz inputs for the Break phase, and writing `cheriot-audit` policy queries). Every Tier 1 artifact MUST include a signed Git commit trail, complete prompt/agent audit log, independent compilation/disassembly/audit verification, and explicit human accountability (consistent with ISC2 2026 findings that `64%` of professionals bear personal accountability for faulty AI output).
- **EU AI Act Safeguards:** Zero emotion-recognition or automated biometric proctoring (**EU AI Act Art. 5**). Any optional formative practice-viva tool adheres to **Art. 50** upfront disclosure (active August 2, 2026), human-only final grading, and **Digital Omnibus Reg. (EU) 2026/1744** Annex III conformity (`2 Dec 2027`).

---

## Safety & Dual-Use Scope

`CHU-6C2` is fundamentally a defensive computer-architecture and operating-systems engineering course:

- **Conceptual Motivation Only for Memory-Corruption Attacks:** Classic memory-corruption and code-reuse models (buffer overflows, UAF, ROP/JOP) are analyzed strictly conceptually—highlighting root causes and architectural failure modes—to motivate and validate hardware-enforced spatial safety, temporal revocation, and compartmentalization. Zero weaponized exploits targeting production kernels or commercial devices are constructed.
- **Isolated Foundry & Silicon Lab Scope:** All Break-phase stress tests execute strictly against peer-authored synthetic CHERIoT/CheriABI Four-Compartment Gateways inside air-gapped HeavenForge sandboxes and local FPGA rigs.
- **Export & Open-Source Disclosure Governance:** Open-source CHERI/CHERIoT toolchain contributions follow **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**, the **CHU Adversarial Covenant**, and **EU Dual-Use Regulation (EU) 2021/821** (November 20, 2026 Annex I baseline via **Commission Delegated Regulation (EU) 2026/2288**) screening for any dual-use embedded cryptography modules integrated into student capstones.

---

## Readings & Resources

### Core Papers, Technical Specifications & Textbooks
1. **Robert N. M. Watson, Jonathan Woodruff, Peter G. Neumann, Simon W. Moore, Jonathan Anderson, David Chisnall, Nirav Dave, Brooks Davis, Khilan Gudka, Ben Laurie, Steven J. Murdoch, Robert Norton, Michael Roe, Stacey Son, and Munraj Vadera**, *CHERI: A Hybrid Capability-System Architecture for Scalable Software Compartmentalization*, IEEE Symposium on Security and Privacy (S&P 2015), pp. 20–37 (DOI `10.1109/SP.2015.9`) — Foundational paper defining the CHERI architectural capability model and compartmentalization invariants.
2. **Brooks Davis, Robert N. M. Watson, Alexander Richardson, Peter G. Neumann, Simon W. Moore, John Baldwin, David Chisnall, Jessica Clarke, Nathaniel Wesley Filardo, Khilan Gudka, Alexandre Joannou, Ben Laurie, A. Theodore Markettos, J. Edward Maste, Alfredo Mazzinghi, Edward Tomasz Napierala, Robert M. Norton, Michael Roe, Peter Sewell, Stacey Son, and Jonathan Woodruff**, *CheriABI: Enforcing Valid Pointer Provenance and Minimizing Pointer Privilege in the POSIX C Run-time Environment*, ACM ASPLOS 2019, pp. 379–393 — Authoritative reference on pure-capability POSIX ABI engineering, ELF relocations, and syscall provenance.
3. **Saar Amar, David Chisnall, Tony Chen, Nathaniel Wesley Filardo, Ben Laurie, Kunyan Lu, Robert Norton, Simon Moore, Yucong Tao, Robert N. M. Watson, and Hongyan Xia**, *CHERIoT: Complete Memory Safety for Embedded Devices*, IEEE/ACM MICRO 2023 (DOI `10.1145/3613424.3614266`; Microsoft Technical Report MSR-TR-2023-6) — Defines the 64-bit capability encoding, low-cost Ibex hardware revoker, and embedded compartmentalization model — [https://cheriot.org/](https://cheriot.org/).
4. **David Chisnall, Nathaniel Wesley Filardo, Kunyan Lu, Robert Norton, Hongyan Xia, et al.**, *CHERIoT RTOS: An OS for Fine-Grained Memory-Safe Compartments on Low-Cost Embedded Devices*, ACM SOSP 2025 (DOI `10.1145/3731569.3764844`) — Canonical OS design for deterministic cross-compartment switching, fault recovery, and formal capability auditing (`cheriot-audit`) — [https://cheriot.org/](https://cheriot.org/).
5. **Jonathan Woodruff, Alexandre Joannou, Hongyan Xia, Anthony Fox, Robert M. Norton, David Chisnall, Brooks Davis, Khilan Gudka, Nathaniel W. Filardo, A. Theodore Markettos, Michael Roe, Peter G. Neumann, Robert N. M. Watson, and Simon W. Moore**, *CHERI Concentrate: Practical Compressed Capabilities*, IEEE Transactions on Computers, Vol. 68, No. 10 (2019), pp. 1455–1469 — Exact floating-point compressed bounds arithmetic and alignment rounding.
6. **Nathaniel Wesley Filardo, Brett F. Gutstein, Jonathan Woodruff, Sam Ainsworth, Lucian Paul-Trifu, Brooks Davis, Hongyan Xia, Edward Tomasz Napierala, Alexander Richardson, John Baldwin, David Chisnall, Jessica Clarke, Khilan Gudka, Alexandre Joannou, A. Theodore Markettos, Alfredo Mazzinghi, Robert M. Norton, Michael Roe, Peter Sewell, Stacey Son, Timothy M. Jones, Simon W. Moore, Peter G. Neumann, and Robert N. M. Watson**, *Cornucopia: Temporal Safety for CHERI Heaps*, IEEE Symposium on Security and Privacy (S&P 2020) — Shadow-bitmap asynchronous revocation architecture for CHERI heaps.
7. **CHERI Alliance & University of Cambridge**, *CHERI C/C++ Programming Guide* and *CHERIoT Rust Developer Preview (`CHERIoT-Platform/cheri-rust`)* — Practical guidance on `uintptr_t`/`ptraddr_t`, sub-object bounds, and `riscv32cheriot-unknown-cheriotrtos` Rust compartment primitives — [https://cheri-alliance.org/](https://cheri-alliance.org/).
8. **Hovav Shacham**, *The Geometry of Innocent Flesh on the Bone: Return-into-libc without Function Calls (on the x86)*, ACM CCS 2007, pp. 552–561 (DOI `10.1145/1315245.1315313`) — Seminal paper on code-reuse execution used strictly at the conceptual, defender-framed level to contrast legacy W^X/DEP and ASLR limitations against hardware-enforced CHERI capability provenance.
9. **Martín Abadi, Mihai Budiu, Úlfar Erlingsson, and Jay Ligatti**, *Control-Flow Integrity*, ACM CCS 2005, pp. 340–353 (DOI `10.1145/1102120.1102165`) — Foundational software CFI paper contrasted against hardware-enforced sealed return sentries.
10. **SLSA Community (OpenSSF)**, *Supply-chain Levels for Software Artifacts (SLSA) Specification v1.2* (Build Track L0–L3 and Source Track L1–L4, Approved November 2025) — [https://slsa.dev/spec/v1.2/](https://slsa.dev/spec/v1.2/).

---

## Living Syllabus Frontier Layer (`15%`, verified `2026-12-29`)

In accordance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`15%`** of `CHU-6C2` (`volatile_pct: 15`, strictly `<= 18%`) tracks live CHERI/CHERIoT silicon tape-outs, Rust compiler previews, and kernel memory-safety milestones, refreshed annually via Git-versioned Curriculum-CI as of **`2026-12-29`**:

- **CHERIoT Rust & Embedded Ecosystem Tracking (`2026-12-29`):** Weeks 9–11 track the evolving **CHERIoT Rust** developer preview (`riscv32cheriot-unknown-cheriotrtos`, `cheri_compartment`, `cheriot_mmio`, `cheriot_sealed`), the **SOSP 2025** CHERIoT RTOS architectural baseline, and CHERIoT project figures (`≈3%` silicon-area overhead on embedded SoCs; runtime execution overhead measured per workload).
- **Memory-Safe Kernel Reality Check:** Week 13 incorporates lessons from Linux kernel Rust's transition out of experimental status (Linux Kernel Maintainers Summit, December 2025) alongside the first mainline Linux Rust vulnerability (**`CVE-2025-68260`**, a concurrency race condition in `rust_binder`), demonstrating why hardware compartmentalization remains essential even for memory-safe languages.
- **Provenance & Regulatory Alignment:** Weeks 14 and 16 track **SLSA v1.2** (`Build L0–L3` plus `Source L1–L4` where `Source L4` enforces two-party code review) and **EU CRA** essential security-by-design conformity deadlines (`Art. 14` active September 11, 2026; full CE conformity December 11, 2027).

---

## Diagrams

### CHERIoT Pure-Capability Four-Compartment Gateway Architecture

```mermaid
flowchart TB
    WIRE["Untrusted Network / Field Frame Input"]

    subgraph SW["CHERIoT RTOS Hardware-Enforced Switcher & Revoker"]
        SWT["Trusted Cross-Compartment Switcher<br/>(Sealed Sentries · Stack Zeroing · Fault Unwind)"]
        REV["Hardware Temporal Revocation Engine<br/>(Shadow Bitmap + Quarantine Sweep)"]
    end

    subgraph C1["Compartment 1: Untrusted Wire Parser (Legacy C)"]
        P1["Pure-Cap C TLV/Frame Decoder<br/>Strict Heap Quota · Zero MMIO Caps"]
    end

    subgraph C2["Compartment 2: Key Vault (CHERIoT Rust)"]
        P2["#![no_std] Rust · cheriot_sealed Keys<br/>Private Signing State · Constant-Time"]
    end

    subgraph C3["Compartment 3: Safety Actuator (CHERIoT Rust)"]
        P3["#![no_std] Rust · cheriot_mmio Scoped<br/>Deep-Copy Validation · Physical Safety Limits"]
    end

    subgraph C4["Compartment 4: Watchdog Supervisor"]
        P4["Trap Telemetry · Deterministic Restart<br/>SLSA v1.2 Attested Image Manifest"]
    end

    WIRE --> P1
    P1 -- "Bounded RO Slice Cap" --> SWT
    SWT -- "Checked Call" --> P2
    SWT -- "Checked Call" --> P3
    P1 -. "Bounds/Tag Trap" .-> SWT
    SWT -. "Deterministic Unwind" .-> P4
    REV -. "Revoke Dangling Caps" .-> P1
```

### Pure-Capability OS Porting — Five-Phase Lab Pipeline

```mermaid
flowchart LR
    B["1. BUILD (Tier 0/1)<br/>4-Compartment CHERIoT Rust+C<br/>Gateway + CheriABI Harness"] --> P["2. PROVE<br/>cheriot-audit Reachability,<br/>CRAM/CRRL Bounds &<br/>No-TOCTOU Invariants"]
    P --> BR["3. BREAK (48h Crucible)<br/>Peer Memory-Corruption,<br/>Confused-Deputy, TOCTOU &<br/>Quota-Starvation Stress"]
    BR --> D["4. DEFEND<br/>check_pointer Gates, Stack<br/>Zeroing & SLSA v1.2 Build L3<br/>/ Source L4 Foundry Patch"]
    D --> L["5. LITIGATE & VIVA<br/>EU CRA Annex I Evidence,<br/>FFI Freedom-from-Interference<br/>& 30-Min Tier 0 Viva"]
```
