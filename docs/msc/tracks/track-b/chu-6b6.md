---
code: "CHU-6B6"
title: "Cryptographic Standardization & Migration Studies"
program: "msc"
semester: 2
discipline: "MSC-B"
ects: 5
us_ch: 2.5
contact: "2-1-2"
ai_tier: "Tier 0/1"
labs:
  - "Foundry"
  - "Moot Court"
prerequisites:
  - "CHU-501"
  - "CHU-6B1"
  - "CHU-6B2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
  - "Cybersecurity Implementer"
assessment:
  "Air-Gapped Standardization & Protocol-Migration Exam": 30
  "CBOM Discovery & Hybrid TLS/QUIC Migration Signature Lab": 35
  "Moot Court & Standards-Hearing Oral Defence": 25
  "Weekly RFC/Standard Critiques & Interoperability Studios": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6b6.webp"
last_verified: "2026-12-29"
---

# `CHU-6B6`: Cryptographic Standardization & Migration Studies

![CHU-6B6 Cryptographic Standardization and Migration Studies](../../../assets/images/courses/chu-6b6.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD (Track B) | Semester 2 (Year 1) | `MSC-B` | `5` | `2.5` | `2-1-2` | **Tier 0/1** (Bimodal) | Foundry, Moot Court | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Standardizing a new cryptographic primitive takes nearly a decade; migrating the global Internet, banking rails, hardware security modules, and embedded industrial fleets onto it takes even longer. History offers sobering empirical evidence: as Jean-Philippe Aumasson's protocol autopsies of RC4, SHA-1, and legacy CBC TLS handshakes and Ferguson, Schneier, and Kohno's analyses of evolving security systems demonstrate, organizations routinely spend ten to fifteen years purging broken algorithms after practical attacks appear—not because replacements do not exist, but because invisible hardcoded keys, brittle middleboxes, MTU packet-fragmentation limits, X.509 certificate-chain bloat, HSM firmware lifecycles, and incompatible governance mandates paralyze transition plans.

CyberHeaven University's M.Sc. graduates entering industry and research between 2029 and 2031 will operate directly inside the critical execution window of the global post-quantum cryptographic migration. On August 13, 2024, NIST finalized **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, and **FIPS 205 (`SLH-DSA`)**, followed on March 11, 2025 by the Round 4 selection of code-based **HQC** (**NIST IR 8545**, with final standard publication projected around 2027 in secondary transition trackers) while **FIPS 206 (`FN-DSA` / FALCON)** proceeds through draft specification. **NIST IR 8547** (*Transition to Post-Quantum Cryptography Standards*, Initial Public Draft November 2024) sets out proposed federal transition milestones deprecating quantum-vulnerable 112-bit public-key algorithms after **2030** and disallowing quantum-vulnerable classical RSA, finite-field Diffie-Hellman, and elliptic-curve key establishment and signatures after **2035**—mirroring parallel national and sectoral schedules across **NSA CNSA 2.0** (announced September 2022), **BSI Germany**, **ANSSI France**, **AIVD/NL NCSC**, and the **European Commission PQC Recommendation**.

At the protocol-engineering layer, multi-body standardization is actively resolving the hard operational seams of transition. The **IETF PQUIP** (*Post-Quantum Use In Protocols*) working group published **RFC 9794** (*Terminology for Post-Quantum Traditional Hybrid Schemes*, F. Driscoll, M. Parsons, and B. Hale, June 2025) to eliminate dangerous ambiguity across hybrid key-exchange and composite-signature specifications; **IETF TLS** progressed hybrid ECDHE+ML-KEM key agreement (`draft-ietf-tls-ecdhe-mlkem`, Kwiatkowski, Kampanakis, Westerbaan, and Stebila, defining `X25519MLKEM768`) while **RFC 9370** (Tjhai et al., May 2023) standardized multiple key exchanges for IKEv2; **ETSI CYBER** published **ETSI TR 103 619** (migration strategies, July 2020) and updated **ETSI TS 103 744** (*Quantum-safe Hybrid Key Exchanges*, V1.2.1 March 2025; V1.2.2 February 2026) specifying IND-CCA2-preserving hybrid KEM combiners; and **NIST SP 1800-38** (NCCoE *Migration to Post-Quantum Cryptography*) paired with **OWASP CycloneDX 1.6** **Cryptography Bill of Materials (`CBOM`)** schemas standardized machine-readable cryptographic discovery across enterprise software and network estates.

`CHU-6B6` synthesizes cryptographic science, protocol engineering, geopolitical standards governance, and statutory liability inside the **Formal Verification & Reproducible Build Foundry** and the **Hague-Style Moot Court & Crisis War Room**. Building on geopolitical threat calculus (`CHU-501`), post-quantum mathematics (`CHU-6B1`), and constant-time hardware/software assurance (`CHU-6B2`), students analyze how NIST, IETF, ETSI, ISO/IEC, and national agencies adjudicate security-versus-performance trade-offs, build automated **CycloneDX 1.6 CBOM** discovery pipelines and **hybrid TLS 1.3 / QUIC (`X25519MLKEM768`)** testbeds in the Foundry (diagnosing TCP/UDP MTU amplification, middlebox intolerance, and downgrade attacks), and litigate multi-jurisdictional PQC migration failures and cryptographic-liability disputes in the Moot Court.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) form the NVAO-locked stable academic core of `CHU-6B6` (`>= 84%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Standards-Development Mechanics & Cryptographic Governance):** Compare the institutional processes, formal security-evaluation bars, transparency norms, and geopolitical dynamics of **NIST**, **IETF/IRTF (CFRG, PQUIP, TLS, LAMPS)**, **ETSI CYBER**, **ISO/IEC JTC 1/SC 27**, and European national agencies (**ENISA**, **BSI**, **ANSSI**, **NL NCSC**), tracing multi-decade migration lessons from DES/AES, SHA-1/SHA-3, and TLS 1.0–1.3 to the 2016–2026 NIST PQC process.
2. **ILO-2 (Post-Quantum Traditional Hybrid Terminology & Combiner Proofs):** Apply exact **IETF PQUIP RFC 9794** terminology (distinguishing PQ/T hybrids, dual-PRFs, KEM combiners, and composite vs. non-composite signatures) and formally contrast **ETSI TS 103 744** (`CatKDF`/`CasKDF` ciphertext-bound combiners), **`X-Wing`** (which omits `ct_PQ`/`pk_PQ` by relying on `ML-KEM`'s built-in ciphertext binding while binding `ct_T`/`pk_T`), and TLS 1.3 **`X25519MLKEM768`** (plain `ss_MLKEM || ss_X25519` concatenation rendered safe by the TLS 1.3 handshake transcript hash)—proving why naive shared-secret concatenation fails IND-CCA2 security for a standalone KEM combiner lacking protocol transcript binding when a component lacks ciphertext binding.
3. **ILO-3 (Enterprise Cryptographic Discovery & CycloneDX CBOM Engineering):** Design and deploy automated static, binary, TLS-wire, and PKI discovery pipelines emitting machine-readable **CycloneDX 1.6 Cryptography Bill of Materials (`CBOM`)** inventories that classify algorithm families, key sizes, OIDs, protocol bindings, NIST quantum security categories, and Mosca Harvest-Now-Decrypt-Later (`HNDL`) shelf-life exposure (`x + y > z`).
4. **ILO-4 (Hybrid TLS 1.3, QUIC, X.509 & IKEv2 Wire-Protocol Engineering):** Engineer, benchmark, and fault-test hybrid post-quantum deployments (`X25519MLKEM768` in TLS 1.3 / QUIC, `ML-DSA`/`SLH-DSA` X.509 certificate chains, and `RFC 9370` IKEv2), diagnosing real-world operational failure modes including `ClientHello` TCP segmentation, QUIC initial-packet UDP 1,200-byte anti-amplification stalls, legacy DPI middlebox drops, and silent downgrade to classical ECDHE.
5. **ILO-5 (Crypto-Agility Architecture & Zero-Downtime Transition Engineering):** Architect genuinely **crypto-agile** protocol abstractions, key-management hierarchies, and HSM/KMS migration wrappers capable of hot-swapping between lattice (`ML-KEM`), code-based (`HQC`), and hash-based (`SLH-DSA`) algorithms without breaking wire interoperability, audit trails, or constant-time safety invariants (`CHU-6B2`).
6. **ILO-6 (Multi-Jurisdictional Migration Roadmaps & Statutory Moot-Court Defense):** Construct defensible 2027–2035 enterprise transition blueprints reconciling **NIST IR 8547**, **NSA CNSA 2.0**, **ETSI TR 103 619 / TS 103 744**, **EU CRA**, **NIS2/NL Cbw**, and **DORA (`Del. Reg. (EU) 2025/301`)**, and defend technical migration trade-offs under adversarial cross-examination in the Hague-Style Moot Court.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Air-Gapped Standardization Exam + Weekly RFC Critiques | Cybersecurity Researcher, Cybersecurity Architect |
| `ILO-3`, `ILO-4`, `ILO-5` | CBOM & Hybrid TLS/QUIC Migration Signature Lab (`Build`, `Prove`, `Break`, `Defend`) | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-6` | Moot Court & Standards-Hearing Oral Defence + Signature Lab (`Litigate`) | Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites (Strictly Earlier Semester)

- **`CHU-501` (Frontier Threat Calculus & Geopolitics, Semester 1):** Supplies strategic threat modeling, nation-state HNDL intelligence horizons, sovereign technology-dependency analysis, and multi-jurisdictional regulatory friction required to analyze competing NIST, ETSI, ISO, and national PQC migration mandates.
- **`CHU-6B1` (Advanced Lattice & Code-Based Cryptography, Semester 1):** Supplies the exact parameter sizes, security categories, decryption-failure bounds, and cross-family trade-offs across **FIPS 203 (`ML-KEM`)**, **FIPS 204 (`ML-DSA`)**, **FIPS 205 (`SLH-DSA`)**, **HQC (`NIST IR 8545`)**, and draft **FIPS 206 (`FN-DSA`)** needed to engineer realistic hybrid protocol deployments.
- **`CHU-6B2` (Constant-Time Hardware/Software Cryptography, Semester 1):** Supplies hardware HSM constraints, KyberSlash timing-regression vigilance, and EUCC/FIPS 140-3 side-channel validation awareness ensuring that migration speed never sacrifices constant-time implementation hygiene.

### Math-to-Metal Traceability Chain

`CHU-6B6` closes the loop from post-quantum mathematics down to network packet fragmentation, JSON CBOM schemas, and statutory courtrooms:

1. **Key/Ciphertext Byte Sizes (`CHU-6B1`) $\to$ Network Wire Fragmentation (TLS/QUIC):** An `ML-KEM-768` public key (`1,184 bytes`) plus `X25519` share (`32 bytes`) pushes a TLS 1.3 `ClientHello` above a single 1,460-byte TCP MSS segment or QUIC's 1,200-byte initial UDP packet window, while an `ML-DSA-65` certificate chain adds `~10–15 KB` to the server flight—directly triggering middlebox parsing bugs and handshake latency spikes measured live in the Foundry.
2. **KEM Combiner Theory $\to$ `RFC 9794`, `ETSI TS 103 744` & Protocol Transcript Binding:** Proving that a standalone hybrid KEM remains IND-CCA2 secure if *either* traditional *or* post-quantum component holds (when components lack ciphertext binding or an enclosing protocol transcript hash) requires domain-separated ciphertext/key binding as in **ETSI TS 103 744** (`CatKDF`/`CasKDF`), whereas **`X-Wing`** optimizes away `ct_PQ`/`pk_PQ` by leveraging `ML-KEM`'s ciphertext binding and TLS 1.3 **`X25519MLKEM768`** safely feeds plain `ss_MLKEM || ss_X25519` concatenation into the TLS 1.3 key schedule because the handshake transcript hash already binds both key shares.
3. **Mosca's Inequality ($x + y > z$) $\to$ CycloneDX 1.6 CBOM Prioritization:** Translating Roger Grimes's cryptographic inventory doctrine into automated `CycloneDX 1.6` JSON dependency graphs lets engineers rank every TLS endpoint, code-signing key, and archive-encryption pipeline by data shelf-life ($x$) plus engineering migration time ($y$) against quantum risk horizon ($z$).
4. **Standards Politics & Backdoor History $\to$ Open Governance Rigor:** Studying historical cryptographic controversies (Dual_EC_DRBG, NSA/NIST collaboration governance, export-grade key weakening, and Round 2-to-4 PQC candidate eliminations such as SIKE and Rainbow) trains architects to demand open cryptanalysis, reproducible test vectors, and transparent standards provenance.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6B6` blends two hours of standardization and protocol architecture lectures with a Foundry interoperability studio and a two-hour Moot Court / Standards Seminar:

| Week | Module Topic & Standardization / Protocol Theory | Foundry Interoperability & Moot Court Studio | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Cryptographic Standardization: Historical Lessons (DES/AES, SHA-1/SHA-3, TLS 1.0–1.3 Deprecation, Dual_EC_DRBG Governance) | Compare Grimes's 2020 NIST Round 2 snapshot against the 2024–2026 finalized PQC baseline (`FIPS 203–205`, `HQC`, draft `FIPS 206`); map candidate eliminations | Standards Critique 1 (8-Year NIST PQC Lifecycle) |
| 2 | Global Standards Bodies & Regulatory Alignment: NIST, IETF/IRTF (`PQUIP`, `TLS`, `LAMPS`), **ETSI CYBER**, ISO/IEC SC 27, BSI, ANSSI & ENISA | Build a live cross-agency comparison matrix contrasting **NIST IR 8547** (2030/2035), **NSA CNSA 2.0**, BSI TR-02102, and ANSSI hybrid-mandate stances | Studio Check 1 (Regulatory Matrix) |
| 3 | **IETF PQUIP RFC 9794** (*Terminology for Post-Quantum Traditional Hybrid Schemes*, June 2025): Exact Hybrid Taxonomies & Security Goals | Audit three real-world vendor "quantum-safe" marketing specs against `RFC 9794` definitions; flag conflations of hybrid vs. pure vs. QKD claims | Standards Critique 2 (`RFC 9794` Audit) |
| 4 | Hybrid KEM Combiner Proofs & **ETSI TS 103 744** (V1.2.1 Mar 2025 / V1.2.2 Feb 2026): Dual-PRF Combiners (`CatKDF`/`CasKDF`), `X-Wing` & TLS Transcript Binding | Implement an `ETSI TS 103 744` standalone combiner and `X-Wing` in Rust; contrast them against TLS 1.3 `X25519MLKEM768` plain concatenation + transcript hash | Problem Set 1 (Hybrid KEM Combiner Proof) |
| 5 | Cryptographic Inventory & **CycloneDX 1.6 CBOM** Architecture: Static Source Scanning, Binary ELF/Symbol Probing & Live Wire Telemetry | Build an automated Foundry CBOM discovery scanner emitting valid `CycloneDX 1.6` JSON (`cryptographic-asset`, `cryptoProperties`, NIST security levels) | Lab Milestone 1 (CycloneDX 1.6 CBOM Generator) |
| 6 | **Hybrid TLS 1.3 (`draft-ietf-tls-ecdhe-mlkem`):** `X25519MLKEM768` KeyShare Wire Format, `HelloRetryRequest`, TCP Segmentation & Middlebox Intolerance | Stand up a local Foundry hybrid TLS 1.3 testbed (`OpenSSL`/`rustls`/OQS providers) behind synthetic legacy DPI/MTU-throttling middleboxes; capture PCAPs | Lab Milestone 2 (Hybrid TLS 1.3 Wire Testbed) |
| 7 | **Hybrid QUIC (RFC 9000) & Amplification Limits:** 1,200-Byte Initial Packet Budget, Multi-Packet `ClientHello`, Handshake RTT Inflation & Tuning | Benchmark classical `X25519` vs. `X25519MLKEM768` QUIC handshakes under synthetic 1%–5% packet loss and 80 ms RTT in isolated Foundry netns | Studio Check 2 (QUIC Packet-Loss Telemetry) |
| 8 | Post-Quantum PKI & X.509 Signatures (`IETF LAMPS`): `ML-DSA` / `SLH-DSA` / `FN-DSA` Certificate Chains, Composite Signatures & Merkle-Tree Certificates | Measure TLS server-flight bloat across 3-tier X.509 chains (`ML-DSA-65`, `SLH-DSA-128s`, composite hybrid); prototype Merkle-tree certificate proof sizing | Mid-Term Air-Gapped Standards Exam (Formative) |
| 9 | Network & Infrastructure Protocols: **IKEv2 (`RFC 9370`)**, SSH Hybrid (`sntrup761x25519` / `mlkem768x25519`), DNSSEC Signature Size Limits & BGP/RPKI | Deploy synthetic `RFC 9370` hybrid IKEv2 tunnel and measure UDP fragmentation vs. TCP fallback; analyze DNSSEC 1,232-byte EDNS0 flag-day constraints | Problem Set 2 (Protocol Wire-Budget Analysis) |
| 10 | Crypto-Agility Engineering Patterns: Algorithm Negotiation, Downgrade Resistance (`TLS 1.3` Transcript Binding), Abstraction Layers & `HQC` Swap Readiness | Refactor a brittle hardcoded-RSA synthetic microservice into a crypto-agile abstraction supporting zero-downtime policy switch (`ML-KEM` <-> `HQC`) | Lab Milestone 3 (Crypto-Agile Swap Engine) |
| 11 | Hardware, HSM, Embedded & OT Migration Constraints: PKCS#11 v3.2 Updates, Firmware Signing Anchors (`SLH-DSA`/`LMS`/`XMSS`) & Long-Lived Silicon | Model a 15-year industrial/automotive ECU & HSM upgrade cycle; evaluate stateful (`LMS`/`XMSS`) vs. stateless (`SLH-DSA`) firmware root-of-trust trade-offs | Studio Check 3 (HSM/Firmware Migration Plan) |
| 12 | **NCCoE NIST SP 1800-38** & **ETSI TR 103 619** Enterprise Migration Playbooks: Risk Prioritization via Mosca HNDL, Interoperability Testing & Rollback | Run a full CBOM prioritization pass on a synthetic 40-service European banking microservice twin inside the Foundry, ranking HNDL tier-1 assets | Standards Critique 3 (NCCoE SP 1800-38 Review) |
| 13 | Statutory & Regulatory Liability of Delayed Migration: **EU CRA**, **NIS2 / NL Cbw**, **DORA (`Del. Reg. (EU) 2025/301`)** & Board Accountability | Draft a simulated European CISO/Board PQC capital-allocation and statutory-risk memo linking 2030/2035 deprecation dates to DORA/CRA lifecycles | Moot Court Brief 1 (Statutory Migration Duty) |
| 14 | Standards-Writing Practicum: Authoring IETF Internet-Draft Security Considerations, ACVP Test Vectors & Interoperability Matrixes | Write a concise IETF-style Security Considerations & CBOM extension draft (`RFC 9794`-compliant) reviewed under two-party Foundry peer review | Lab Freeze (`Build` + `Prove` Submission) |
| 15 | **Hybrid Migration & Downgrade Crucible (`Break` & `Defend`):** 72-Hour Foundry Wire-Protocol Attack, Middlebox Chaos & Live Cutover Drill | Break 4 faulted synthetic enterprise migration deployments (silent hybrid downgrade, broken naive combiner, blind CBOM asset, QUIC middlebox deadlock); patch & execute zero-downtime cutover | Crucible Migration-Failure & Hardening Dossier |
| 16 | **Hague-Style Moot Court & Standards Hearing (`Litigate`):** Formal Adversarial Cross-Examination of PQC Migration Architecture & Liability | Present and defend the complete CBOM + hybrid migration dossier before a 3-judge Moot Court panel (Standards Chair, Regulator, Opposing Counsel) | Final Moot Court Oral Defence + Lab Dossier |

*(Weeks 17–20: Week 17 = institutional buffer/recovery and independent review; Weeks 18–20 = Tier 0 Air-Gapped Standardization & Protocol-Migration Exam and individual Moot Court / Standards-Hearing Oral Defence.)*

---

## Five-Phase Signature Lab

The capstone studio of `CHU-6B6` is the **CBOM Discovery & Hybrid TLS/QUIC Migration Signature Lab**, uniting hermetic network/protocol engineering in the **Foundry** with regulatory and standards advocacy in the **Hague-Style Moot Court**.

### Build

Students construct an end-to-end enterprise post-quantum discovery, hybrid transport, and crypto-agility reference stack inside an isolated synthetic multi-service Foundry network topology (`40` synthetic containers emulating an EU clearing bank + API gateway + legacy DPI middlebox + PKI):

1. **Automated `CycloneDX 1.6` CBOM Discovery Pipeline:** A multi-modal discovery engine combining static source/dependency inspection, binary ELF symbol/OID extraction, live TLS/QUIC passive handshake capture, and X.509 certificate-chain scraping to emit schema-validated **`CycloneDX 1.6` JSON CBOMs** tagging every cryptographic asset with algorithm family, key length, `nistQuantumSecurityLevel`, protocol version, and Mosca HNDL priority tier.
2. **Hybrid TLS 1.3 & QUIC Gateway (`X25519MLKEM768` + `ETSI TS 103 744`):** A production-patterned Rust/OpenSSL hybrid gateway implementing `draft-ietf-tls-ecdhe-mlkem` (`X25519MLKEM768`), an `ETSI TS 103 744`-compliant hybrid KEM combiner, and a pluggable crypto-agile configuration layer demonstrating hot-swap readiness between `ML-KEM-768` and `HQC-128` test providers alongside `ML-DSA-65` and `SLH-DSA` X.509 certificate chains.
3. **Wire-Telemetry & Middlebox Compatibility Harness:** Automated `netns` packet-capture and latency profiler measuring handshake bytes, TCP segment counts, QUIC Initial packet flights, `HelloRetryRequest` overhead, and handshake completion rates across synthetic lossy links and legacy middlebox rules.

### Prove

Before launching migration attacks, students submit formal protocol and combiner security arguments (handwritten/LaTeX under Tier 0 honor rules; CBOM schema integrity and downgrade invariants checked programmatically):

1. **IND-CCA2 Hybrid KEM Combiner Proof (`ETSI TS 103 744` / `X-Wing` / `RFC 9794`):** Prove formally that for a **standalone hybrid KEM** lacking an enclosing protocol transcript hash, the ciphertext-bound combiner $K = \mathrm{KDF}(\text{ss}_{\text{PQ}} \| \text{ss}_{\text{T}} \| \text{ct}_{\text{PQ}} \| \text{ct}_{\text{T}} \| \text{pk}_{\text{PQ}} \| \text{pk}_{\text{T}} \| \text{label})$ preserves IND-CCA2 security whenever *at least one* component KEM remains IND-CCA2 secure—and prove via counterexample why omitting `ct` and `pk` allows a CCA2 distinguishing attack in a standalone combiner when a component KEM is malleable or lacks ciphertext binding (explicitly contrasting this against **`X-Wing`**, which relies on `ML-KEM`'s ciphertext binding to omit `ct_PQ`/`pk_PQ`, and TLS 1.3 **`X25519MLKEM768`**, which uses plain `ss_MLKEM || ss_X25519` concatenation safely only because the TLS 1.3 handshake transcript binds both key shares).
2. **TLS 1.3 Hybrid Downgrade-Resistance Proof:** Trace the exact TLS 1.3 handshake transcript hash covering `ClientHello`, `ServerHello`, `EncryptedExtensions`, `Certificate`, and `CertificateVerify` (`Finished` MAC), proving that an active MitM cannot silently downgrade an `X25519MLKEM768`-capable client and server to classical `X25519` without invalidating the authenticated `CertificateVerify` and `Finished` tags (assuming uncompromised authentication or strict policy pinning).
3. **CBOM Completeness & Mosca Prioritization Bound:** Formalize the asset-coverage recall model of the discovery pipeline (distinguishing dynamically loaded shared libraries, statically linked vendored crypto, and transit-only keys) and prove the risk-ordering invariant $R_i = \mathbb{I}(x_i + y_i > z_{\text{CRQC}}) \cdot W_{\text{impact}}$ ranking migration waves ahead of the proposed 2030/2035 `NIST IR 8547` cutoffs.

### Break

During the **72-hour Hybrid Migration & Downgrade Crucible** (Week 15), faculty release four isolated, seeded synthetic Foundry enterprise-migration failures simulating real-world rollout disasters:

1. **Defect 1 — Silent Hybrid-to-Classical Downgrade via Misconfigured Fallback:** A synthetic TLS gateway enables `X25519MLKEM768` alongside permissive fallback retry logic when a legacy firewall drops oversized `ClientHello` packets. Acting as an active on-path adversary inside the isolated Foundry `netns`, students selectively drop multi-segment hybrid `ClientHello` packets, force silent classical-only `X25519` negotiation (recording the ciphertext for synthetic HNDL capture), and prove the migration policy was silently bypassed without triggering a single alert.
2. **Defect 2 — Broken Naive Standalone Hybrid Combiner (No Transcript Binding & Malleable Component):** A synthetic internal microservice exposes a standalone hybrid KEM API outside TLS/IKEv2 (so no protocol transcript hash binds the ciphertexts) and combines a malleable synthetic classical KEM with a PQ KEM as $K = \mathrm{SHA256}(\text{ss}_{\text{T}} \| \text{ss}_{\text{PQ}})$ without binding ciphertexts or public keys. Students construct an explicit CCA2 mauling attack inside the Foundry test harness where mutating the malleable component's ciphertext produces a distinct ciphertext $c^* \neq c$ that decapsulates to the exact same session key $K$.
3. **Defect 3 — Blind-Spot Crypto Asset Evading Naive CBOM Scanning:** A synthetic legacy payment microservice inside the 40-service Foundry twin statically links a vendored `RSA-1024` / `SHA-1` signing routine hidden behind stripped symbols and non-standard TLS port bindings. Students expose why manifest-only package scanning misses the asset, extend their binary-plus-wire CBOM scanner to uncover the hidden primitive, and prove its violation of post-2030 `NIST IR 8547` thresholds.
4. **Defect 4 — QUIC Amplification & Middlebox Deadlock:** A synthetic hybrid QUIC + `ML-DSA-65` server flight exceeds the 3× address-validation amplification cap before client path validation completes, causing silent connection stalls under synthetic mobile packet loss. Students capture and diagnose the exact QUIC packet-number stall in PCAP traces and quantify the throughput collapse.

### Defend

Teams patch all four operational and protocol defects and execute an automated zero-downtime Foundry migration cutover:

- **Strict Hybrid Policy & Anti-Downgrade Telemetry:** Disable silent classical fallback for Tier-1 HNDL services, enforce `RFC 9794`-compliant hybrid policies with `ETSI TS 103 744` ciphertext-bound KDF combiners, and emit structured SOC alerts on any unexpected classical-only negotiation or `HelloRetryRequest` surge.
- **QUIC & Middlebox Resilience Tuning:** Enable QUIC `RETRY` / address-validation tokens and MTU/pacing tuning so multi-packet `X25519MLKEM768` handshakes and `ML-DSA` certificate flights complete cleanly under 3% synthetic packet loss, paired with middlebox-safe TLS record sizing.
- **Continuous Verified CBOM Pipeline:** Integrate the multi-modal `CycloneDX 1.6` CBOM generator directly into hermetic Foundry CI so any pull request introducing forbidden legacy cryptography (`RSA < 2048`, `SHA-1`, non-hybrid long-shelf-life TLS) fails the build automatically—signing every CBOM and gateway container under **SLSA v1.2 Build L3** and **SLSA v1.2 Source L4 (Two-party review)**.

### Litigate

The climax of `CHU-6B6` is a formal **Hague-Style Moot Court & Standards Hearing** in Week 16. Each student defends a comprehensive **Multi-Jurisdictional PQC Migration & Liability Dossier** under hostile panel cross-examination:

- **Cross-Regime Transition Reconciliation:** Reconcile conflicting operational pressures across **NIST IR 8547** (2030 deprecation / 2035 disallowance), **NSA CNSA 2.0**, European national agency hybrid recommendations (**BSI**, **ANSSI**, **AIVD/NL NCSC**), standardized hybrid key-exchange constructions (**ETSI TS 103 744** `CatKDF`/`CasKDF`, which defines technical combiners without itself imposing a legal mandate), and **EU CRA** (Art. 14 active September 11, 2026; full CE conformity December 11, 2027) for a pan-European payment and telecom operator with 10-year hardware lifecycles.
- **DORA & NIS2/NL Cbw Incident-Clock Litigation:** Argue a simulated regulatory hearing triggered when a silent hybrid-downgrade flaw is exploited against a European clearinghouse, proving exact compliance with **DORA RTS (`Del. Reg. (EU) 2025/301` Art. 4(1)(a))** (**within 4 hours from classification as major AND no later than 24 hours from becoming aware**), **NL Cbw (NIS2)** 24-hour early warning (active August 15, 2026), and **EU CRA Art. 14** reporting.
- **Standards-Committee Defense (`IETF` / `ETSI`):** Defend the student's `RFC 9794`-compliant Security Considerations draft against adversarial committee objections regarding bandwidth bloat, `HQC` backup readiness, and embedded-device constraints.

---

## Assessment & Rubric

Grading balances air-gapped standards/combiner theory (`Tier 0`), hermetic Foundry migration engineering (`Tier 0/1`), and live adversarial Moot Court cross-examination. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Air-Gapped Standardization & Protocol-Migration Exam** | `30%` | 3-hour closed-book written exam in RF-shielded Tier 0 hall (`RFC 9794`, `ETSI TS 103 744` combiner proofs, `NIST IR 8547`, TLS/QUIC wire budgets, CBOM modeling) | `>= 60%` |
| **CBOM Discovery & Hybrid TLS/QUIC Migration Signature Lab** | `35%` | Automated `CycloneDX 1.6` CBOM scanner + hybrid TLS/QUIC Foundry testbed + 72h Crucible downgrade/combiner breaks + zero-downtime cutover + SLSA v1.2 provenance | `>= 65%` |
| **Moot Court & Standards-Hearing Oral Defence** | `25%` | 25-minute individual Tier 0 live cross-examination before a faculty Moot Court / Standards panel defending migration architecture, combiner proofs, and statutory compliance (budgeted within CHU's `62.7 examiner-hours/year` viva load) | `>= 65%` |
| **Weekly RFC/Standard Critiques & Interoperability Studios** | `10%` | Weekly structured critiques of NIST/IETF/ETSI specs and verified Foundry PCAP/CBOM checkpoints | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing floor `>= 70%` | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Standards & Combiner Theoretical Rigor** | Exact `RFC 9794` terminology, airtight `ETSI TS 103 744` IND-CCA2 combiner proofs, and nuanced cross-agency reconciliation (`NIST`/`IETF`/`ETSI`/`BSI`/`ANSSI`) | Sound protocol and standards reasoning with minor edge-case omissions in combiner bindings | Confuses hybrid KEMs with composite signatures or cites outdated/vague regulatory deadlines | Conflates PQC with QKD, misses ciphertext-binding necessity, or misstates `NIST IR 8547` timelines |
| **CBOM & Hybrid Protocol Engineering** | Multi-modal `CycloneDX 1.6` CBOM catches 100% of synthetic assets including stripped binaries; hybrid TLS/QUIC testbed runs cleanly with `ML-KEM`/`HQC` agility and SLSA v1.2 signing | Functional CBOM and hybrid TLS/QUIC deployment with minor QUIC tuning or binary-scan gaps | Static manifest scan only (misses hidden binaries) or hybrid TLS works only without packet loss | Broken wire handshakes, invalid `CycloneDX` schema, or missing downgrade protection |
| **Crucible Failure Diagnosis (`Break`)** | Exploits and diagnoses all 4 Foundry migration failures (downgrade, naive combiner, blind-spot binary, QUIC deadlock) cleanly within 72h | Diagnoses 3–4 failures cleanly with accurate PCAP and cryptographic evidence | Diagnoses 2 failures; struggles with QUIC amplification or CCA2 combiner mauling | Diagnoses `< 2` failures or cannot read raw TLS/QUIC PCAP traces |
| **Moot Court & Standards Oral Defence** | Defends combiner proofs, packet budgets, and DORA/CRA/NIS2 clocks incisively under rapid panel cross-examination with zero factual errors | Strong oral advocacy with minor hesitation on cross-jurisdictional regulatory nuances | Over-relies on generic compliance jargon without connecting to concrete packet/key-size constraints | Cannot defend own CBOM/gateway architecture or misstates binding EU statutory clocks |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Moot Court & Standards-Hearing Oral Defence**, faculty examine each student using 10 structured prompts (no notes, no devices):

1. **Exact `RFC 9794` Hybrid Terminology:** *Under **IETF PQUIP RFC 9794** (Driscoll, Parsons, and Hale, June 2025), distinguish a **PQ/T Hybrid** scheme from a **PQ-only** scheme and explain why the IETF moved away from informal marketing terms like "quantum-proof" or "dual-encrypted." What is the exact security goal of a PQ/T hybrid KEM?*
   - *Expected Mastery:* Defines PQ/T hybrid combining at least one traditional (classical) and one post-quantum algorithm so security holds if *either* component remains unbroken; explains why exact terminology prevents interoperability and security-claim ambiguity across TLS, IKEv2, and X.509 specifications.
2. **Standalone Hybrid KEM Combiners vs. Protocol Transcript Binding (`ETSI TS 103 744`, `X-Wing`, `X25519MLKEM768`):** *Suppose a vendor builds a **standalone** hybrid KEM (outside TLS/IKEv2 transcript hashing) by computing $K = \mathrm{SHA3\text{-}256}(\text{ss}_{1} \| \text{ss}_{2})$ without binding ciphertexts or public keys, where one component lacks ciphertext binding or admits malleable ciphertexts. Construct an explicit IND-CCA2 distinguishing attack on the board, fix it with an `ETSI TS 103 744` combiner, and explain why TLS 1.3 `X25519MLKEM768` safely uses plain `ss_MLKEM || ss_X25519` concatenation while `X-Wing` safely omits `ct_PQ`/`pk_PQ`.*
   - *Expected Mastery:* Demonstrates that mutating the malleable component's ciphertext produces a distinct challenge ciphertext $c^* \neq c$ decapsulating to the identical $K$, winning the IND-CCA2 game via one decapsulation query; fixes standalone combiners via ciphertext/public-key KDF binding (`ETSI TS 103 744` `CatKDF`/`CasKDF`); explains that TLS 1.3 binds both key shares via the enclosing handshake transcript hash and `X-Wing` relies on `ML-KEM`'s built-in ciphertext binding.
3. **NIST IR 8547 vs. European National Hybrid Recommendations:** *Compare the proposed **NIST IR 8547** timelines (deprecating 112-bit / quantum-vulnerable schemes after 2030, disallowing after 2035) and **NSA CNSA 2.0** (preferring direct pure-PQC transitions for NSS) against European national agency recommendations (**BSI**, **ANSSI**, **AIVD/NL NCSC**) favoring PQ/T hybrids during transition (supported technically by specifications such as **ETSI TS 103 744**). How do you architect one pan-Atlantic system satisfying both?*
   - *Expected Mastery:* Explains European hedging against early lattice cryptanalysis or implementation bugs (`KyberSlash`) versus U.S. NSS desire to avoid long-term dual-complexity maintenance; architects crypto-agile negotiation supporting `X25519MLKEM768` today and clean policy-switchable pure `ML-KEM`/`HQC` post-maturation.
4. **TLS 1.3 `X25519MLKEM768` Wire Bloat & Middlebox Intolerance:** *Calculate the exact wire-size jump of a TLS 1.3 `ClientHello` key share when upgrading from `X25519` (`32 B`) to `X25519MLKEM768` (`32 + 1,184 = 1,216 B`). Explain why pushing `ClientHello` across two TCP segments triggers legacy middlebox drops—and why silently falling back to classical `X25519` creates an active downgrade vulnerability.*
   - *Expected Mastery:* Exact byte math exceeding ~1,460 B TCP MSS once extensions/SNI/GREASE are included; explains naive stateful DPI boxes expecting the entire `ClientHello` in packet 1; proves an active attacker can drop segment 2 to force classical HNDL interception unless fallback is explicitly prohibited or audited.
5. **QUIC 3× Amplification Limit & Post-Quantum Certificate Chains:** *In QUIC (RFC 9000), a server cannot send more than $3\times$ the bytes received from an unvalidated client IP address. Trace what happens when a server presents a 3-certificate **`ML-DSA-65`** or **`SLH-DSA`** X.509 chain during the first flight, and explain two standards-track mitigations (`RETRY` tokens, Merkle-Tree Certificates / certificate compression).*
   - *Expected Mastery:* Shows `3 × 1,200 B = 3,600 B` ceiling easily exceeded by a single `ML-DSA-65` signature (`3,309 B`) + public key (`1,952 B`) per cert; explains how `RETRY` validates client IP (at +1 RTT cost) while Merkle-Tree Certificates (`draft-ietf-plants-merkle-tree-certs`, IETF PLANTS WG, formerly `draft-davidben-tls-merkle-tree-certs`) replace full intermediate PQ signatures with compact hash inclusion proofs.
6. **Mosca's Theorem & `CycloneDX 1.6` CBOM Prioritization:** *State Mosca's inequality $x + y > z$ and apply it to prioritize three assets inside a European bank's `CycloneDX 1.6` CBOM: (a) ephemeral 5-minute session tokens over TLS, (b) 25-year regulated mortgage/health archives encrypted under RSA-2048 KEM, and (c) 12-year HSM firmware-signing roots using ECDSA P-256.*
   - *Expected Mastery:* Ranks (b) highest for immediate HNDL confidentiality exposure ($x = 25$ yr), (c) urgent for long migration lead time $y$ and catastrophic root-forgery risk (favoring `SLH-DSA`/`LMS` hash-based roots), and (a) lowest confidentiality urgency though still bound by 2030/2035 compliance clocks.
7. **Why Static Package-Manifest Scanning Fails CBOM Completeness:** *Your enterprise runs a package-manager SBOM scanner (`Cargo.lock`/`pom.xml`) and declares 100% PQC readiness. Name three cryptographic blind spots that manifest-only scanning systematically misses, and explain how your Foundry `CHU-6B6` pipeline detects them.*
   - *Expected Mastery:* Identifies (1) statically linked vendored C/assembly primitives, (2) OS/HSM/hardware-appliance TLS configurations outside app repos, and (3) ephemeral wire-negotiated cipher suites / legacy X.509 trust stores; explains combining binary OID/symbol scanning with passive wire-handshake capture.
8. **Code-Based `HQC` (`NIST IR 8545`) & Crypto-Agility Beyond Naming:** *Why does merely swapping an enum string from `ML-KEM-768` to `HQC-128` NOT constitute genuine crypto-agility? Identify three concrete architectural differences between `ML-KEM-768` and `HQC-128` (key/ciphertext size, CPU cycles, memory/constant-time decoder constraints) that break brittle protocol parsers.*
   - *Expected Mastery:* Compares `ML-KEM-768` (`1,184 B` pk, `1,088 B` ct) against current Round 4 **`HQC-1` / `HQC-128`** (`2,241 B` pk, `4,433 B` ct — roughly `2×` pk and `4×` ct; updated from earlier 2020–2023 values of `2,249 B` / `4,481 B`), impacting fixed-buffer protocol parsers, MTU fragmentation, RAM footprints on embedded targets, and constant-time Reed-Muller decoding (`CHU-6B1`/`CHU-6B2`).
9. **Synchronized Statutory Incident Clocks During a Migration Failure:** *Suppose an active downgrade exploit against your hybrid TLS clearing gateway is discovered at 09:00 CET and classified as a major ICT incident at 11:00 CET. State the exact statutory notification deadlines under **DORA RTS (`Del. Reg. (EU) 2025/301` Art. 4(1)(a))**, **NIS2 / NL Cbw**, and **EU CRA Art. 14**.*
   - *Expected Mastery:* DORA initial notification within **4 hours from classification as major (15:00 CET) AND no later than 24 hours from becoming aware (09:00 CET next day)**; NIS2/NL Cbw 24h early warning + 72h notification; EU CRA Art. 14 24h early warning + 72h vulnerability notification via ENISA SRP / NL MijnNCSC.
10. **Live Standards-Draft & CBOM Perturbation:** *Examiner opens the student's `CycloneDX 1.6` CBOM JSON and hybrid TLS gateway config: "Suppose NIST publishes a critical cryptanalytic warning reducing `ML-KEM-512` security margin tomorrow. Trace in real time which exact CBOM fields query all affected services in `< 60 seconds`, and which exact wire/policy toggle pivots your Foundry cluster to `ML-KEM-768` + `HQC-128` without dropping active sessions."*
    - *Expected Mastery:* Points directly to `cryptoProperties.algorithmProperties.parameterSetIdentifier` and `dependencies` graph traversal, graceful dual-group TLS `supported_groups` roll-forward, and zero-downtime HSM key rotation, confirming authentic personal engineering ownership.

---

## AI Policy

`CHU-6B6` enforces CyberHeaven University's **Tier 0/1 Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Mandatory for the Standardization & Protocol-Migration Exam (held in RF-shielded Tier 0 halls), the Mid-Term Checkpoint, the formal IND-CCA2 combiner proofs in the `Prove` phase, and the entire 25-minute live **Moot Court & Standards-Hearing Oral Defence**. Students must master standards mechanics, combiner proofs, and binding EU statutory deadlines personally without hidden real-time wearable-AI aids.
- **Tier 1 (Audited Force-Multiplier):** Permitted during Foundry engineering studios and the `Build`/`Break`/`Defend` phases for generating `CycloneDX 1.6` JSON schema validators, parsing multi-megabyte TLS/QUIC PCAP traces, and cross-checking regulatory clauses across drafts. Every Tier 1 artifact requires cryptographically signed Git provenance, complete prompt/agent audit logs, and direct human verification of every RFC citation, combiner formula, and statutory clock—preventing LLM citation hallucinations (such as misstating `RFC 9794` clauses or pre-Omnibus AI Act dates).
- **EU AI Act Safeguards:** Zero automated AI grading or emotion-recognition proctoring (**EU AI Act Art. 5**). Any optional formative standards-diff assistant complies with **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)** **Art. 50** upfront disclosure (active August 2, 2026), human-only grading, and **Annex III** conformity timelines (**December 2, 2027**).

---

## Safety & Dual-Use Scope

`CHU-6B6` examines protocol downgrade attacks, combiner flaws, and cryptographic discovery exclusively to execute safe, resilient post-quantum migrations:

- **Isolated Synthetic Foundry Network Only:** All `Break` downgrade drills, active middlebox packet-drop simulations, CCA2 combiner tests, and CBOM binary scans run strictly inside air-gapped Foundry `netns` containers against CHU-owned synthetic enterprise twins. Zero external networks, live TLS endpoints, or third-party infrastructure are ever scanned or intercepted.
- **Coordinated Standards & Vulnerability Disclosure:** Any protocol-interoperability or downgrade vulnerability discovered during research in open-source TLS/QUIC stacks or standards drafts follows **IETF responsible disclosure** and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** under the **CHU Adversarial Covenant**.
- **Export-Control & Regulatory Governance:** Cryptographic software migration intersects **EU Dual-Use Regulation (EU) 2021/821** Category 5 Part 2 (Annex I replaced November 20, 2026); all Foundry artifacts operate within open-source public-domain and fundamental scientific research boundaries monitored under CHU's Internal Compliance Programme.

---

## Readings & Resources

### Primary Textbooks & Cryptographic Engineering References
1. **Roger A. Grimes**, *Cryptography Apocalypse: Preparing for the Day When Quantum Computing Breaks Today's Crypto*, John Wiley & Sons, Hoboken, NJ (2020), ISBN 978-1-119-61819-5 — Chapters 4–6 and 9 (Harvest-Now-Decrypt-Later timelines, code-signing root-forgery threat, cryptographic asset discovery preceding modern CBOMs, crypto-agility design, and 2020 Round 2 baseline contrasted with 2024–2026 NIST finals).
2. **Niels Ferguson, Bruce Schneier, and Tadayoshi Kohno**, *Cryptography Engineering: Design Principles and Practical Applications*, Wiley Publishing, Indianapolis, IN (2010), ISBN 978-0-470-47424-2 — Chapters 1 (§1.10.3 security versus evolving systems) and 14 (iterative hardening of key-negotiation protocols against downgrade and reflection attacks).
3. **Jean-Philippe Aumasson**, *Serious Cryptography: A Practical Introduction to Modern Encryption*, No Starch Press, San Francisco, CA (2018), ISBN 978-1-59327-826-7 — Chapters 6 (SHA-3 standardization lifecycle), 13 (TLS evolution and legacy cipher deprecation), and 14 (post-quantum transition).

### Official Standards, RFCs & Government Transition Roadmaps
4. **NIST IR 8547**, *Transition to Post-Quantum Cryptography Standards* (Initial Public Draft, November 2024; proposed 2030 deprecation of 112-bit / quantum-vulnerable algorithms and 2035 disallowance) — [https://csrc.nist.gov/pubs/ir/8547/ipd](https://csrc.nist.gov/pubs/ir/8547/ipd).
5. **Gorjan Alagic, Maxime Bros, Pierre Ciadoux, David Cooper, Quynh Dang, Thinh Dang, John Kelsey, Jacob Lichtinger, Yi-Kai Liu, Carl Miller, Dustin Moody, Rene Peralta, Ray Perlner, Angela Robinson, Hamilton Silberg, Daniel Smith-Tone, and Noah Waller**, *NIST IR 8545: Status Report on the Fourth Round of the NIST Post-Quantum Cryptography Standardization Process* (March 11, 2025; HQC selection) — [https://csrc.nist.gov/pubs/ir/8545/final](https://csrc.nist.gov/pubs/ir/8545/final).
6. **NIST FIPS 203, FIPS 204, and FIPS 205**, *Module-Lattice-Based Key-Encapsulation Mechanism Standard (`ML-KEM`)*, *Module-Lattice-Based Digital Signature Standard (`ML-DSA`)*, and *Stateless Hash-Based Digital Signature Standard (`SLH-DSA`)* (August 13, 2024) — [https://csrc.nist.gov/projects/post-quantum-cryptography](https://csrc.nist.gov/projects/post-quantum-cryptography).
7. **Florence Driscoll, Mark Parsons, and Britta Hale**, *RFC 9794: Terminology for Post-Quantum Traditional Hybrid Schemes* (IETF PQUIP Working Group, June 2025) — [https://www.rfc-editor.org/rfc/rfc9794](https://www.rfc-editor.org/rfc/rfc9794).
8. **Kris Kwiatkowski, Panos Kampanakis, Bas E. Westerbaan, and Douglas Stebila**, *Post-quantum hybrid ECDHE-MLKEM Key Agreement for TLSv1.3* (`draft-ietf-tls-ecdhe-mlkem`, IETF TLS Working Group; defining `X25519MLKEM768`) — [https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/](https://datatracker.ietf.org/doc/draft-ietf-tls-ecdhe-mlkem/).
9. **CJ. Tjhai, M. Tomlinson, G. Bartlett, S. Fluhrer, D. Van Geest, O. Garcia-Morchon, and V. Smyslov**, *RFC 9370: Multiple Key Exchanges in the Internet Key Exchange Protocol Version 2 (IKEv2)* (IETF, May 2023) — [https://www.rfc-editor.org/rfc/rfc9370](https://www.rfc-editor.org/rfc/rfc9370).
10. **ETSI TS 103 744**, *CYBER; Quantum-safe Hybrid Key Exchanges* (V1.1.1 December 2020; V1.2.1 March 2025 incorporating ML-KEM hybrid constructions; V1.2.2 February 2026) — [https://www.etsi.org/standards](https://www.etsi.org/standards).
11. **ETSI TR 103 619**, *CYBER; Migration strategies and recommendations to Quantum Safe schemes* (V1.1.1, July 2020) — [https://www.etsi.org/standards](https://www.etsi.org/standards).
12. **National Cybersecurity Center of Excellence (NCCoE, NIST)**, *NIST SP 1800-38C: Migration to Post-Quantum Cryptography: Quantum Readiness: Testing Draft Standards* (December 2023; part of the SP 1800-38 migration practice guide series) — [https://csrc.nist.gov/pubs/sp/1800/38/c/ipd](https://csrc.nist.gov/pubs/sp/1800/38/c/ipd).
13. **OWASP CycloneDX**, *CycloneDX v1.6 Specification — Cryptography Bill of Materials (`CBOM`)* (2024) — [https://cyclonedx.org/capabilities/cbom/](https://cyclonedx.org/capabilities/cbom/).
14. **U.S. National Security Agency (NSA)**, *Announcing the Commercial National Security Algorithm Suite 2.0 (`CNSA 2.0`)* (September 2022, with subsequent transition milestones) — [https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF](https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF).
15. **Manuel Barbosa, Deirdre Connolly, João Diogo Duarte, Aaron Kaiser, Peter Schwabe, Karolin Varner, and Bas Westerbaan**, *X-Wing: The Hybrid KEM You've Been Looking For*, IACR Communications in Cryptology, Vol. 1, Issue 1 (2024) — [https://eprint.iacr.org/2024/039](https://eprint.iacr.org/2024/039).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6B6` (`volatile_pct: 16`, strictly `<= 18%`, verified `2026-12-29`) covers active international standardization drafts, national transition deadlines, and live interoperability profiles refreshed annually via Git-versioned Curriculum-CI without altering the NVAO-locked stable ILOs:

- **Live Standardization & Timeline Baseline (`2026-12-29`):** Tracks finalized **FIPS 203/204/205** (August 13, 2024), **HQC** Round 4 selection (`NIST IR 8545`, March 11, 2025; final standard expected around 2027 per secondary trackers), draft **FIPS 206 (`FN-DSA`)**, **NIST IR 8547** proposed 2030/2035 deprecation/disallowance schedules, **IETF PQUIP RFC 9794** (June 2025), **ETSI TS 103 744** (V1.2.1 March 2025; V1.2.2 February 2026), and IETF `TLS`/`LAMPS` hybrid drafts (`draft-ietf-tls-ecdhe-mlkem`, composite X.509 signatures, Merkle-Tree Certificates).
- **CBOM Tooling & Ecosystem Maturity:** Updates Foundry discovery labs to current **CycloneDX 1.6 / 1.7 CBOM** extensions, `cbomkit`, OpenSSL/rustls hybrid provider telemetry, and real-world browser/CDN `X25519MLKEM768` adoption measurements.
- **European Statutory Transition Alignment:** Tracks active **EU CRA Art. 14** vulnerability reporting (September 11, 2026) and CE conformity (**December 11, 2027**), **NL Cbw (NIS2)** (active August 15, 2026), and **DORA (`Reg. (EU) 2022/2554` + `Del. Reg. (EU) 2025/301` Art. 4(1)(a))** incident notification rules as national authorities finalize PQC supervisory expectations for 2027–2030.

---

## Diagrams

### Post-Quantum Migration Lifecycle: CBOM Discovery to Hybrid Cutover & Regulatory Assurance

```mermaid
flowchart TB
    subgraph DISC["Phase 1: Continuous Cryptographic Discovery (Foundry)"]
        SRC["Static Code & Dependency Scan"]
        BIN["Stripped Binary ELF / OID Probe"]
        WIRE["Passive TLS / QUIC Wire Capture"]
        SRC & BIN & WIRE --> CBOM["Schema-Validated CycloneDX 1.6 CBOM<br/>(Algorithms, Key Sizes, NIST Levels, Dependencies)"]
    end

    subgraph PRIO["Phase 2: Mosca HNDL Risk Ranking"]
        CBOM --> MOSCA["Evaluate x (Data Shelf-Life) + y (Migration Time) > z<br/>Map Against NIST IR 8547 (2030 / 2035) & ETSI TR 103 619"]
    end

    subgraph DEPLOY["Phase 3: Crypto-Agile Hybrid Execution"]
        MOSCA --> HYB["Deploy RFC 9794 PQ/T Hybrid Gateways<br/>X25519MLKEM768 (TLS 1.3 / QUIC) + ETSI TS 103 744 Combiner<br/>+ HQC-128 Hot-Swap & SLH-DSA/ML-DSA PKI"]
        HYB --> MON["Anti-Downgrade Telemetry + QUIC MTU/RETRY Tuning<br/>+ CI CBOM Gate (SLSA v1.2 Build L3 / Source L4)"]
    end

    subgraph GOV["Phase 4: Statutory & Standards Assurance (Moot Court)"]
        MON --> STAT["Audit Evidence for EU CRA Art. 14 / CE (Dec 2027),<br/>DORA RTS (4h Class. / <=24h Aware) & NIS2/NL Cbw"]
    end
```

### IND-CCA2 Hybrid KEM Combiner (`ETSI TS 103 744` / `RFC 9794`) vs. Naive Concatenation Flaw

```mermaid
flowchart LR
    subgraph COMP["Independent Component Key Exchanges"]
        CL["Traditional ECDHE (X25519)<br/>Outputs (ss_T, ct_T, pk_T)"]
        PQ["Post-Quantum KEM (ML-KEM-768 / HQC)<br/>Outputs (ss_PQ, ct_PQ, pk_PQ)"]
    end

    subgraph GOOD["Secure Ciphertext-Bound Combiner (ETSI TS 103 744)"]
        KDF["Domain-Separated KDF / Dual-PRF<br/>Input: ss_PQ || ss_T || ct_PQ || ct_T || pk_PQ || pk_T || label"]
        OUT1["IND-CCA2 Hybrid Session Key K<br/>(Holds If EITHER X25519 OR PQ Holds)"]
    end

    subgraph BAD["Vulnerable Standalone Naive Combiner (Break Target)"]
        NAIVE["Unbound Standalone Hash: H(ss_T || ss_PQ)<br/>(No Protocol Transcript & Malleable Component)"]
        OUT2["CCA2 Mauling & Substitution Leak!<br/>(Note: TLS 1.3 X25519MLKEM768 Relies on<br/>Transcript Hash; X-Wing Relies on ML-KEM Binding)"]
    end

    CL & PQ --> KDF --> OUT1
    CL & PQ -. "Broken Pattern" .-> NAIVE --> OUT2
```

### `CHU-6B6` Five-Phase Hybrid Migration & Moot Court Crucible

```mermaid
flowchart LR
    B["1. BUILD (Foundry)<br/>Multi-Modal CycloneDX 1.6 CBOM,<br/>X25519MLKEM768 TLS/QUIC Gateway<br/>& HQC-Agile Swap Engine"] --> P["2. PROVE<br/>ETSI TS 103 744 IND-CCA2 Combiner,<br/>TLS 1.3 Anti-Downgrade &<br/>Mosca CBOM Priority Bounds"]
    P --> BR["3. BREAK (72h Crucible)<br/>4 Migration Disasters:<br/>Silent Downgrade · Naive Combiner<br/>Stripped-Binary Blind Spot · QUIC Stall"]
    BR --> D["4. DEFEND<br/>Hardened Hybrid Policy, QUIC RETRY,<br/>CI CBOM Blocking Gate &<br/>SLSA v1.2 Build L3 / Src L4"]
    D --> L["5. LITIGATE (Moot Court)<br/>NIST IR 8547 vs. EU Hybrid Hearing,<br/>DORA (<=4h Class./<=24h Aware) + CRA,<br/>25-Min Panel Cross-Examination"]
```
