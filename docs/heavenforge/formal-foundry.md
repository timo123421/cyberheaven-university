---
title: "Formal Verification & Reproducible Build Foundry"
last_verified: "2026-12-29"
---

# 7. Formal Verification & Reproducible Build Foundry

**Air-Gapped HSM Signing Vaults, Isolated Nix Runners (Targeting SLSA v1.2 `Build L0–L3` + `Source L1–L4`), and Parallel Rocq 9.3.0 / Lean 4 / Verus Proof Servers.**

![Formal Verification Proof Cluster and Air Gapped SLSA HSM Foundry](../assets/images/institution/lab-foundry.webp)

Empirical evidence from **VeriContest (`arXiv:2605.08553v2`, NeurIPS 2026 Evaluations & Datasets Track, 1,006 problems)** exposes the sharpest fault line in modern software engineering: while the strongest evaluated frontier LLM (`GPT-5.5`) reached `97.51%` `pass@1` on `nl2code`, accuracy plunged to `57.16%` on `SpecGen`, `13.82%` on `ProofGen`, and `6.76%` end-to-end (with *Rust-Prover*, `arXiv:2610.03994v2`, Oct 2026, demonstrating that Lean-4-kernel-backed agents can close the proof gap, shifting the bottleneck to specification integrity). Simultaneously, **XZ Utils (`CVE-2024-3094`)** and cascading build-system compromises proved that even memory-safe source code delivers zero assurance if compilers, package registries, or release signing keys can be silently subverted. The **Formal Verification & Reproducible Build Foundry** unites machine-checked mathematical proof with end-to-end cryptographic supply-chain provenance across `MTH-111/121/221`, `PRG-111..321`, `SEC-221/321/322`, `FRG-412/421`, `CHU-502`, Track B, Track D (`CHU-6D1..6D6`), and `CHU-6E5`.

---

## Core Foundry Compute & Cryptographic Subsystems

| Subsystem | Architecture & Tooling Baseline (`2026-12-29`) | Assurance Role | Indicative CapEx Basis |
| :--- | :--- | :--- | :--- |
| **Air-Gapped HSM Signing Vault** | FIPS-validated Hardware Security Modules inside a physically separated glass-walled signing cage (`m-of-n` smartcard quorum); root CA for internal **Sigstore** (`Fulcio` / `Cosign` / `Rekor` transparency log), **Shadow Transcript** Ed25519 issuer keys, and **C2PA `2.2 / 2.3 / 2.5`** media-provenance signing *(noting C2PA proves origin/edits, never truth!)* | Prevents single-administrator key compromise and unlogged artifact signing | Core vault hardware |
| **Isolated Reproducible Build Fleet** | Ephemeral, network-isolated **Nix** & OCI rootless builders enforcing hermeticity (CHU Foundry tightening beyond SLSA `v1.2` Build L3's isolated-build + unforgeable-provenance baseline) and bit-for-bit reproducible builds, automated **SPDX / CycloneDX SBOM & CBOM** generation, and **in-toto / SLSA v1.2** Verification Summary Attestations (VSAs) | Eliminates persistent CI runner compromise and "works-on-my-machine" drift (`PRG-211`, `SEC-321`, `CHU-6E5`) | Illustrative estimate |
| **Parallel Formal Proof Checking Cluster** | High-core-count, high-RAM SMP compute servers executing deterministic zero-trust proof checking for **Rocq `9.3.0`** *(renamed from Coq 12 Mar 2025; `Corelib`/`Stdlib`, `rocq.theory`)*, **Lean 4**, and **Verus** (`RefinedRust 2` / `seL4` Isabelle/HOL builds in Track D), supplemented by **Kani, TLA+, Z3, CVC5, and Bitwuzla** *(noting exact 2026 point-release versions of Kani/TLA+/SMT solvers are not primary-verified in baseline)* | Provides fast, deterministic CI proof-kernel checking with strict **zero `sorry` / `admit`** enforcement | Illustrative estimate |
| **Indicative CapEx (Q4 2026)** | **`$1.1M`** Launch (`200–400` students) / **`$2.1M`** Full Scale (`800–1,200` students) | Hardware & HSM fit-out only (building/MEP excluded) | **Illustrative estimate** |

---

## Canonical SLSA v1.2 Architecture (`Build L0–L3` & `Source L1–L4`)

In strict alignment with the approved **SLSA v1.2** specification (`https://slsa.dev/spec/v1.2/build-requirements` and `https://slsa.dev/spec/v1.2/source-requirements`, applying Constitutional **Erratum (b)** uniformly across CHU), the Foundry separates **Build Track** guarantees from **Source Track** guarantees — explicitly retaining **Source L4 ("Two-party review")** while recognizing that the **Build Track caps at Build L3**:

| SLSA v1.2 Track | Level | Canonical Requirement Summary | Foundry Enforcement Mechanism |
| :--- | :---: | :--- | :--- |
| **Build Track** | `Build L0` | No build provenance guarantees | Rejected by Foundry admission gates |
| **Build Track** | `Build L1` | Consistent build process; provenance exists & distributed | Minimum baseline in Year 2 (`PRG-211`) |
| **Build Track** | `Build L2` | Hosted build platform + authentic signed provenance | Internal Git + signed CI attestation |
| **Build Track** *(Max)* | **`Build L3`** | **Isolated ephemeral build platform + unforgeable provenance** *(hermeticity is NOT required by SLSA Build L3)* | **Isolated ephemeral Nix microVM runners (with CHU optional hermetic zero-egress tightening) + out-of-band HSM-backed Fulcio/Cosign signing** |
| **Source Track** | `Source L1` | Version controlled (discrete Source Revisions) | Protected Git Forge repositories |
| **Source Track** | `Source L2` | Immutable change history + Source Provenance | Signed Git commits (SSH/GPG/Sigstore) + append-only history |
| **Source Track** | **`Source L3`** | **Continuous technical controls enforced by Source Control System (SCS)** | **SCS-enforced protected branches, automated CI proof/SAST/SBOM gates, no force-push** |
| **Source Track** *(Max)* | **`Source L4`** | **Two-party review enforced technically by the SCS** *(uploader + different reviewer, or two different reviewers)* | **Mandatory approval by two distinct trusted persons on protected branches (CHU Foundry policy tightens to two separate reviewers) + `SLSA_SOURCE_TWO_PARTY_REVIEWED` VSA** |

---

## End-to-End Formal Proof & SLSA v1.2 Artifact Pipeline

```mermaid
flowchart LR
    subgraph SCS["1. Source Control System (SLSA v1.2 Source L3 -> Source L4)"]
        DEV["Author Signed Commit<br/>(Rust / C / Rocq 9.3.0 / Lean 4 / Verus)"]
        REV["SCS-Enforced Two-Party Review<br/>(SLSA Source L4: 2 Distinct Trusted Approvals)"]
        SVSA["Signed Source Provenance &<br/>SLSA_SOURCE_TWO_PARTY_REVIEWED VSA"]
        DEV --> REV --> SVSA
    end

    subgraph PROOF["2. Zero-Trust Proof-Checking Cluster (Deterministic Gate)"]
        PK["Rocq 9.3.0 / Lean 4 / Verus Kernel Verifiers<br/>(Zero 'sorry' / 'admit' Gate + SpecGen Audit)"]
        SMT["Complementary Model Checkers & SMT<br/>(Kani / TLA+ / Z3 / CVC5 / Bitwuzla)"]
        PK & SMT --> P_DIGEST["Signed Proof-Check Digest"]
    end

    subgraph BUILD["3. Ephemeral Isolated Builders (SLSA v1.2 Build L3 + CHU Hermeticity)"]
        NIX["Air-Gapped Ephemeral Nix Runner<br/>(No Internet Egress; Pinned Inputs)"]
        REPRO["Double-Build Bit-for-Bit Reproducibility Check"]
        SBOM["SPDX / CycloneDX SBOM + CBOM Generator"]
        NIX --> REPRO --> SBOM
    end

    subgraph HSM["4. Air-Gapped HSM Vault & Transparency Log"]
        SIGN["m-of-n Quorum HSM Signing Cage<br/>(Cosign / Fulcio + Shadow Transcript Keys)"]
        REKOR["Append-Only Internal Rekor Log &<br/>Signed Verification Summary Attestation (VSA)"]
        SIGN --> REKOR
    end

    SVSA --> PROOF
    SVSA --> NIX
    P_DIGEST --> SIGN
    SBOM --> SIGN
    REKOR -->|"Verified Artifact Release"| OUT["Project Phoenix / M.Sc. Artifact /<br/>CRA Art. 24(3) OSS Steward Package"]
```

---

## Organizational Supply-Chain Governance (C-SCRM Concentration)

Technical SLSA attestations alone do not prioritize limited engineering review capacity. Drawing on NIST's empirical Cyber Supply Chain Risk Management case study of the Mayo Clinic (Boyens et al., 2020) — where an institution managing tens of thousands of suppliers across `>$4B` in annual spend concentrated continuous audit, controls, and joint-IR resources onto **fewer than 100 primary critical suppliers** selected by operational/safety impact rather than raw spend — the Foundry teaches students to apply the identical **criticality-concentration principle** to software dependency graphs (`SEC-321`, `CHU-6E5`):

1. **Transitive Criticality Tiering:** Generate complete dependency trees (`SPDX`/`CycloneDX`), identify the `<5%` Tier-0 cryptographic, parser, kernel, and build-toolchain crates whose compromise triggers systemic failure, and require **SLSA v1.2 Source L4 (two-party review)** plus formal verification (`Verus`/`Rocq`) on those chokepoints.
2. **EU CRA Open-Source Software Steward Readiness (`Art. 24(3)`, effective `11 Dec 2027`):** Every public artifact released from Project Phoenix (`FRG-421`) or CHU's open-source public goods ships with a complete SBOM, SLSA v1.2 Build L3 / Source L4 VSA, reproducible Nix flake, and Linux Foundation CVD policy so CHU models compliant European open-source stewardship from day one.
3. **Zero-Trust Proof Kernel Separation (`CHU-6D5`):** Even when students use Tier 1 AI orchestration on [Prometheus](prometheus-ai.md) to synthesize candidate lemmas or Rust invariants, the **trusted computing base (TCB)** remains strictly the small, independent proof-checking kernel running on Foundry servers. Unverified LLM output carries zero grading credit.

---

## References & Bibliography

- Andriesse, D. (2018). *Practical Binary Analysis: Build Your Own Linux Tools for Binary Instrumentation, Analysis, and Disassembly*. No Starch Press, San Francisco, CA.
- Boyens, J., Paulsen, C., Bartol, N., Winkler, K., & Gimbi, J. (2020, February 4). *Case Studies in Cyber Supply Chain Risk Management: Mayo Clinic* (NIST Cybersecurity White Paper CSWP 02042020-5). National Institute of Standards and Technology, Gaithersburg, MD. DOI: `10.6028/NIST.CSWP.02042020-5`.
- Coalition for Content Provenance and Authenticity (C2PA). (2025–2026). *C2PA Technical Specification (Versions 2.2, 2.3 & 2.5) and Conformance Program*. Available at `https://c2pa.org/`.
- Kohnfelder, L. (2021). *Designing Secure Software: A Guide for Developers*. No Starch Press, San Francisco, CA.
- OpenSSF / SLSA Community. (2025, November). *SLSA Specification v1.2 — Build Track Requirements (`L0–L3`) and Source Track Requirements (`L1–L4`, Two-Party Review)* [Approved Specification]. Available at `https://slsa.dev/spec/v1.2/build-requirements` and `https://slsa.dev/spec/v1.2/source-requirements`.
- Rocq Prover Team. (2025–2026). *The Rocq Prover (Releases 9.0.0 through 9.3.0; Corelib/Stdlib & `rocq.theory`)*. Inria / Rocq Consortium. Available at `https://rocq-prover.org/`.
- Șerbănuță, T., Xu, J., Ștefănescu, A., & Radoi, C. (2026, October). *Solving VeriContest with a Lean-Backed Rust Verifier (Rust-Prover)*. `arXiv:2610.03994`.
- Shostack, A. (2014). *Threat Modeling: Designing for Security*. John Wiley & Sons, Indianapolis, IN.
- Xie, Z., Pawagi, M., Liu, Y., Rai, A., Shao, L., Berberian, J., Che, S., & Wang, W. (2026, May). *VeriContest: A Competitive-Programming Benchmark for Verifiable Code Generation*. `arXiv:2605.08553` (v2, NeurIPS 2026 Evaluations & Datasets Track).
