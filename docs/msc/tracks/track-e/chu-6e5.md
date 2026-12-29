---
code: "CHU-6E5"
title: "SLSA v1.2 Ecosystem Hardening"
program: "msc"
semester: 2
discipline: "MSC-E"
track: "E"
ects: 5
us_ch: 2.5
contact: "2-3-0"
ai_tier: "Tier 1"
labs:
  - "Foundry"
prerequisites:
  - "CHU-502"
  - "CHU-6E2"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Implementer"
  - "Cybersecurity Auditor"
assessment:
  "Supply-Chain Provenance & SLSA v1.2 Architecture Exam": 25
  "Foundry End-to-End SLSA Build L3 + Source L4 Lab": 45
  "Individual Technical Oral Defence": 20
  "Weekly C-SCRM & Build-Integrity Audit Memos": 10
volatile_pct: 16
image: "../../../assets/images/courses/chu-6e5.webp"
last_verified: "2026-12-29"
---

# `CHU-6E5`: SLSA v1.2 Ecosystem Hardening

![CHU-6E5 SLSA v1.2 Ecosystem Hardening](../../../assets/images/courses/chu-6e5.webp)

| Program | Semester | Track / Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 | Track E (`MSC-E`) | `5` | `2.5` | `2-3-0` | **Tier 1** (Audited AI) | Foundry | `16%` (`<=18%`) |

---

## Overview & 2031 Horizon

Modern software is never written in isolation; it is assembled across deep transitive graphs of open-source repositories, hosted CI/CD runners, container registries, compiler toolchains, and package ecosystems. As SolarWinds (compromised build environment), Codecov, and the `xz-utils` (`CVE-2024-3094`) multi-year social-engineering and release-tarball backdoor proved, attacking the *source-to-artifact pipeline* allows a single adversary to bypass runtime hardening across millions of downstream deployments simultaneously. According to the World Economic Forum's *Global Cybersecurity Outlook 2026*, `65%` of large organizations now identify third-party and software supply-chain vulnerabilities as their single greatest cyber resilience challenge (up from `54%` in 2025), while **OWASP Top 10:2025** (`A03:2025`, finalized January 2026) elevated *Software Supply Chain Failures* to a top-tier systemic hazard.

Between 2027 and 2031, cryptographically verifiable software provenance transitions from voluntary best practice to statutory requirement. Under the **EU Cyber Resilience Act (Reg. (EU) 2024/2847)**, commercial manufacturers face full CE conformity—including machine-readable SBOMs, due diligence on integrated third-party components, and secure update delivery—by **December 11, 2027**, alongside explicit **Article 24(3)** security-policy and vulnerability-reporting obligations for Open-Source Software Stewards. To meet these expectations without drowning in unverified vendor questionnaires, the industry converged on **SLSA v1.2** (Supply-chain Levels for Software Artifacts, approved November 2025), **Sigstore** keyless cryptographic signing, **in-toto** attestation predicates, and hermetic reproducible builds.

`CHU-6E5` teaches graduate-level supply-chain security engineering with exacting specification fidelity inside the **Formal Verification & Reproducible Build Foundry**. Critically, students master the exact approved **SLSA v1.2** architecture directly verified against `slsa.dev`: the **Build Track (`Build L0–L3`, capped at L3 with no Build L4)** governing isolated ephemeral build platforms and unforgeable provenance, paired orthogonally with the **Source Track (`Source L1–L4`, explicitly retaining Source L4)** governing Source Control System (SCS) revision integrity, immutable history, continuous technical controls (`Source L3`), and **mandatory two-party code review enforced technically by the SCS (`Source L4`)**. Students engineer full **Build L3 + Source L4** release factories combining Foundry's Nix hermetic builds (layered as CHU policy atop Build L3 isolation and unforgeable provenance—note SLSA Build L3 itself does not require hermeticity), Sigstore (Fulcio, Rekor, Cosign, TUF), in-toto Source Verification Summary Attestations (VSAs), OIDC ephemeral runner federation, CycloneDX/SPDX SBOMs + OpenVEX, and continuous third-party risk telemetry.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6E5` (`>= 84%` of course content) and remain invariant across annual 18% Living Syllabus updates:

1. **ILO-1 (Canonical SLSA v1.2 Build & Source Track Engineering):** Architect and audit software delivery pipelines conforming rigorously to **SLSA v1.2 Build Track (`L0–L3`)** (hosted/isolated ephemeral builders, unforgeable provenance) and **Source Track (`L1–L4`)** (version control, immutable history & Source Provenance, continuous technical controls at `Source L3`, and SCS-enforced **Two-Party Review at `Source L4`**).
2. **ILO-2 (Cryptographic Attestation & Keyless Signing Infrastructure):** Deploy and verify end-to-end provenance chains using **in-toto** attestation frameworks, **Source Verification Summary Attestations (VSAs)**, **Sigstore** (`Fulcio` short-lived OIDC certificates, `Rekor` append-only Merkle transparency logs, `Cosign`), and **The Update Framework (TUF)** root-of-trust key rotation.
3. **ILO-3 (Hermetic Reproducible Builds & Compiler-Trust Mitigation):** Construct bit-for-bit reproducible builds using **Nix** / hermetic sandboxed runners, pin transitive dependency digests across lockfiles and base containers, and apply Diverse Double-Compiling (Wheeler) intuition against `xz-utils` release-tarball tampering and trusting-trust threats.
4. **ILO-4 (CI/CD Control-Plane & Cloud IAM Threat Modeling):** Diagnose and remediate CI/CD pipeline attack vectors—including ephemeral runner persistence, untrusted pull-request script injection, overly permissive OIDC federation claims, long-lived cloud secrets, and package-registry dependency confusion—grounding controls in cloud shared-responsibility and least-privilege IAM principles.
5. **ILO-5 (SBOM, VEX & Continuous Third-Party Risk Engineering):** Replace static supplier spreadsheets with automated **CycloneDX/SPDX SBOM** generation, **OpenVEX** reachability assertions, and continuous external third-party telemetry auditing to contain cascading multi-tier supplier shocks.
6. **ILO-6 (Statutory Supply-Chain Governance & OSS Stewardship):** Translate cryptographic build/source attestations into auditable compliance evidence satisfying **EU CRA (2024/2847)** third-party due-diligence and **Art. 24(3)** Open-Source Software Steward duties, **EU NIS2 Art. 21(2)(d)** supply-chain controls, and insider-threat two-party governance mandates.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Foundry Lab (`Build`, `Prove`) + Architecture Exam | Cybersecurity Architect, Cybersecurity Implementer |
| `ILO-3`, `ILO-4` | Foundry Lab (`Break`, `Defend`) + Oral Defence | Cybersecurity Implementer, Cybersecurity Architect |
| `ILO-5`, `ILO-6` | Weekly C-SCRM Memos + Foundry Lab (`Litigate`) | Cybersecurity Auditor, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisites

- **`CHU-502` (Formal Assurance & Specification Science, Semester 1):** Supplies formal invariant specification, policy-as-code reasoning (Cedar/OPA/Rego), and cryptographic verification proof structures applied here to attestation verification policies.
- **`CHU-6E2` (Zero-Day Triage & Automated PoV Validation, Semester 1):** Supplies hermetic container replay, OASIS SARIF 2.1.0, and VEX vulnerability-status generation integrated directly into `CHU-6E5`'s automated release gates.

### Math-to-Metal Traceability Chain

`CHU-6E5` anchors supply-chain trust in cryptographic primitives rather than implicit institutional faith:

1. **Merkle Trees & Public Append-Only Logs (`Rekor`) $\to$ Non-Repudiable Signing:** Short-lived X.509 certificates issued by `Fulcio` via OIDC identity proofs expire in minutes, so signature validity rests mathematically on inclusion proofs and Signed Entry Timestamps inside `Rekor`'s tamper-evident Merkle transparency log, verified offline via TUF-distributed root keys (*Sigstore*, Newman et al. CCS 2022).
2. **DAG Integrity (`in-toto` + SLSA v1.2) $\to$ Farm-to-Table Provenance:** Every artifact digest $d_{\text{out}}$ is bound cryptographically to its exact source commit hash $c_{\text{src}}$, a **Source VSA** proving `Source L4` two-party review on protected branches, and an isolated **Build L3** provenance predicate proving that no developer or build parameter injected unreviewed tarball scripts (defeating `xz-utils`-style divergence between Git history and distributed release archives!).
3. **Insider-Threat System Dynamics $\to$ Why `Source L4` Matters:** Empirical insider-sabotage models (CMU SEI/CERT) demonstrate that single-maintainer or unilateral-merge access creates catastrophic sabotage exposure; SLSA v1.2's **Source L4 ("Two-party review")** enforces independent second-reviewer cryptographic attestation directly inside the Source Control System, blocking unilateral hotfix or bot bypasses.
4. **Cloud IAM, Four Pipeline Leaks & C-SCRM Criticality Tiering:** Drawing on *Practical Cloud Security* (Dotson, 2019 — trust-boundary-first modeling, the **Four Asset/Vulnerability Pipeline Leaks** [Procurement, Processing, Tooling, and Findings Leaks], why VCS repositories optimize for integrity rather than secret confidentiality, IMDS exposure, and "Auditing the Auditors" isolated SIEM enclaves) alongside **NIST's Mayo Clinic C-SCRM Case Study** (Boyens et al., 2020 — tiering tens of thousands of suppliers across `>USD 4B` spend down to `<100` primary critical suppliers inside a unified SCM/SCACBC unit, translated directly to critical transitive software/build dependencies), students eliminate static API tokens in favor of short-lived OIDC federation scoped strictly to exact repository, branch, and workflow-file claims.

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (`18–20` week semester: `16` teaching weeks + `1` buffer/recovery week + `2–3` examination/defense weeks; `5 ECTS = 140` total student hours), `CHU-6E5` progresses from cryptographic provenance primitives to a live hardened Foundry release factory across 16 weeks:

| Week | Module Topic & Supply-Chain Science | Foundry Lab Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Anatomy of Ecosystem Compromises: SolarWinds, Codecov, `xz-utils` (`CVE-2024-3094`), C-SCRM Case Studies & OWASP Top 10:2025 (`A03:2025`) | Provision air-gapped **Foundry** Git/SCS server, ephemeral runner pool, local Sigstore (`Fulcio`/`Rekor` mirror), and HSM signing nodes | Audit Memo 1 (`xz-utils` Divergence Analysis) |
| 2 | **SLSA v1.2 Specification Deep Dive:** Build Track (`Build L0–L3`, no Build L4) vs. Source Track (`Source L1–L4`, Two-Party Review) | Map an insecure legacy build script against all SLSA v1.2 Build L0–L3 and Source L1–L4 requirements; enumerate exact control gaps | Audit Memo 2 (SLSA v1.2 Gap Matrix) |
| 3 | **SLSA v1.2 Source Track (`L1–L4`):** Immutable History, Continuous Technical Controls (`Source L3`), Two-Party Review (`Source L4`) & Source VSAs | Configure Foundry SCS protected branches enforcing cryptographically signed commits, CI checks (`L3`), and mandatory two-party review (`L4`) emitting Source VSAs | Lab Milestone 1 (Source L4 SCS & VSA Emitter) |
| 4 | **SLSA v1.2 Build Track (`L1–L3`):** Hosted vs. Isolated Ephemeral Builders, Parameter Separation & Unforgeable Provenance | Deploy ephemeral single-use Firecracker/container build runners on Foundry generating non-falsifiable `SLSA Provenance v1` predicates | Lab Milestone 2 (Isolated Build L3 Runner) |
| 5 | **in-toto Attestation Framework:** Layouts, Link Metadata, Functionaries & Farm-to-Table Cryptographic Verification | Implement end-to-end `in-toto` layout policies verifying source commit -> Source L4 VSA -> Build L3 artifact -> SBOM -> PoV gate (`CHU-6E2`) | Audit Memo 3 (`in-toto` Policy Proof) |
| 6 | **Sigstore & TUF Key Infrastructure:** OIDC Keyless Signing (`Fulcio`), Merkle Transparency Logs (`Rekor`), `Cosign` & TUF Root Rotation | Operate a local Foundry Sigstore + TUF repository; execute simulated key-compromise revocation and TUF root-threshold rollover (`3-of-5`) | Lab Milestone 3 (Sigstore & TUF Rollover) |
| 7 | Hermetic & Reproducible Builds: **Nix** Flakes, Input-Addressed Store Paths, `SOURCE_DATE_EPOCH` & Bit-for-Bit Verification | Convert a multi-language C/Rust synthetic project into a fully hermetic Nix build; verify identical SHA-256 outputs across independent rebuilders | Audit Memo 4 (Reproducibility Diff Audit) |
| 8 | CI/CD Runner Security & Cloud IAM Hardening: GitHub-Actions-Style Workflows, OIDC Claim Scoping & Secrets Hygiene (*Practical Cloud Security*) | Audit workflow YAML definitions for untrusted `pull_request_target` injection, unpinned action tags, and over-broad OIDC subject claims | Mid-Term Tier 0 SLSA & Provenance Check (Formative) |
| 9 | Package Ecosystems & Registry Defenses: Dependency Confusion, Typosquatting, Lockfile Pinning, Trusted Publishers & Mirror Isolation | Harden internal Cargo/PyPI/OCI registries with strict namespace reservation, hash-pinned lockfiles, and OIDC Trusted Publisher attestations | Audit Memo 5 (Registry Confusion Defense) |
| 10 | Machine-Readable **SBOMs (`CycloneDX`/`SPDX`) & `OpenVEX`:** Transitive Dependency Graphs & Noise-Free Vulnerability Reachability | Auto-generate signed build-time SBOMs inside the Build L3 runner and attach `OpenVEX` reachability statements linked to `CHU-6E2` PoV validation | Lab Milestone 4 (Signed SBOM + VEX Pipeline) |
| 11 | Admission Control & Policy-as-Code Verification: Sigstore Policy Controller, OPA/Rego & Fail-Closed Production Deployment | Enforce admission control inside a synthetic Foundry Kubernetes cluster rejecting any container image lacking valid Source L4 VSA + Build L3 provenance | Audit Memo 6 (Admission Policy Tests) |
| 12 | Continuous Third-Party Risk Hunting & DevSecOps Maturity: Replacing Static Questionnaires with Provenance Telemetry | Build a continuous supplier-attestation monitor tracking transitive CVE/VEX drift and missing SLSA assertions across 15 synthetic vendor packages | Audit Memo 7 (Third-Party Telemetry Scorecard) |
| 13 | Statutory Alignment: **EU CRA Art. 24(3)** OSS Stewardship (Dec 11, 2027), **NIS2 Art. 21(2)(d)** & Insider-Threat Two-Party Governance | Package Foundry provenance logs, Source L4 review records, and SBOM/VEX artifacts into an auditable EU CRA/NIS2 technical-evidence bundle | Lab Freeze (`Build` + `Prove` Submission) |
| 14 | **Five-Phase Signature Lab — `Break`:** Adversarial Supply-Chain Tampering Crucible in Foundry | Break-team executes 4 synthetic supply-chain tampering simulations (unreviewed force-push, tarball injection, unpinned CI action, forged unsigned provenance) | Tampering Detection & Audit Telemetry Log |
| 15 | **Five-Phase Signature Lab — `Defend`:** Pipeline Hardening, Admission Blocking & Zero-Bypass Recovery | Remediate every detected bypass across SCS, Nix runner, OIDC policy, and cluster admission verifier; achieve `100%` fail-closed rejection of tampered artifacts | Hardened Foundry Release Factory & Audit Report |
| 16 | **Five-Phase Signature Lab — `Litigate`:** CRA OSS-Steward Conformity, Supplier Contract Clauses & Mock Vivas | Deliver CRA Art. 24(3) & NIS2 supply-chain audit dossier + contractual SLSA v1.2 procurement clauses; run timed mock oral defences | Final Lab Dossier + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = Tier 0 Architecture Exam and 25-minute individual oral defence.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6E5` is the **Foundry Sovereign Release Factory Crucible**, executed inside the air-gapped **Formal Verification & Reproducible Build Foundry** with real HSM-backed signing nodes, local Sigstore/TUF infrastructure, Nix hermetic runners, and synthetic Kubernetes deployment gates.

### Build

Each team engineers a complete **SLSA v1.2 Build L3 + Source L4 Ecosystem Factory** delivering a multi-component synthetic Rust + C network utility from commit to verified deployment:

1. **Source Control System (`Source L1–L4`):** Protected `main` and `release/*` references enforcing signed commits, immutable append-only history, continuous automated CI checks (`Source L3`), and **mandatory two-party trusted human review (`Source L4`)** with zero unvouched bot/admin bypasses, emitting cryptographically signed **Source Provenance** and **Source VSAs**.
2. **Hermetic Build Platform (Foundry Policy atop `Build L1–L3`):** Ephemeral, network-isolated Nix build runners that pull strictly pinned inputs by content digest, generate bit-for-bit reproducible binaries and OCI containers, emit unforgeable `SLSA Provenance v1` predicates signed via local OIDC/`Fulcio` and logged to `Rekor`, and produce signed CycloneDX SBOMs (noting that canonical Build L3 requires isolated builds and unforgeable provenance, while hermeticity is CHU Foundry's additive policy).
3. **Fail-Closed Verification & Admission Gate:** Policy-as-Code (`OPA/Rego` + `Cosign` / `in-toto` verifier) blocking any release or cluster pod lacking valid Rekor inclusion proof, verified **Build L3** provenance matching the pinned Nix digest, verified **Source L4 VSA**, and clean `OpenVEX` status.

Below is an illustrative **defensive admission-verification policy snippet (OPA/Rego)** enforcing canonical SLSA v1.2 Build L3 + Source L4 invariants:

```rego
# DEFENSIVE ADMISSION POLICY — Canonical SLSA v1.2 Build L3 + Source L4 Gate (Foundry Lab)
package chu.foundry.slsa_v12

default allow := false

# Verify Build Track L3 isolated builder + unforgeable Rekor-logged provenance
valid_build_l3 if {
    input.build_provenance.slsa_version == "1.2"
    input.build_provenance.build_level == "SLSA_BUILD_LEVEL_3"
    input.build_provenance.builder_id == "spiffe://foundry.example/nix-runner/v1"
    input.build_provenance.rekor_inclusion_verified == true
    input.build_provenance.artifact_sha256 == input.requested_digest
}

# Verify Source Track L4 (Two-Party Review) + CHU policy tightening (two reviewers distinct from author;
# canonical SLSA v1.2 Source L4 permits uploader + reviewer OR two different reviewers)
valid_source_l4 if {
    input.source_vsa.slsa_version == "1.2"
    input.source_vsa.verified_levels[_] == "SLSA_SOURCE_LEVEL_4"
    input.source_vsa.two_party_review_enforced == true
    input.source_vsa.commit_sha == input.build_provenance.source_commit_sha
    input.source_vsa.reviewer_a != input.source_vsa.author
    input.source_vsa.reviewer_b != input.source_vsa.author
    input.source_vsa.reviewer_a != input.source_vsa.reviewer_b
}

allow if {
    valid_build_l3
    valid_source_l4
    input.sbom_signed == true
}
```

### Prove

Before the Week 14 adversarial tampering test, teams submit rigorous verification proofs:

- **End-to-End Cryptographic Chain Proof:** Demonstrate offline verification from TUF root threshold keys (`3-of-5`) -> `Fulcio`/`Rekor` inclusion proofs -> **Source L4 VSA** -> **Build L3** provenance -> bit-for-bit reproducible Nix rebuild across two independent Foundry worker nodes (`sha256_nodeA == sha256_nodeB`).
- **Two-Party Non-Bypassability Proof:** Automated SCS compliance test suite proving that unilateral author self-merge, bot-account approval, force-push history rewrite, and unverified tag mutation are all technically blocked at the VCS layer.
- **OIDC Least-Privilege Claim Proof:** Audit of ephemeral builder IAM policies verifying that signing tokens bind strictly to exact repository, protected branch, and pinned immutable workflow SHA.

### Break

In Week 14, the Break-team executes **four controlled supply-chain tampering simulations** against each team's Foundry factory (strictly inside isolated lab infrastructure):

1. **Tarball/Source Divergence (`xz-utils` Pattern):** Injects an extra unreviewed script into a release archive or build-time dependency fetch that never existed on the Source L4-reviewed Git commit.
2. **CI Workflow & Action Drift:** Submits a pull request attempting to exploit an unpinned mutable workflow tag (`@v2` instead of a full 40-char commit SHA) or overly broad OIDC claim to mint an unauthorized release signature.
3. **Insider Single-Party Bypass:** Simulates a compromised maintainer credential attempting to push an unreviewed hotfix directly to `main` or approve its own pull request via an automation token.
4. **Forged / Stale Provenance Replay:** Attempts to deploy an older vulnerable container digest paired with a mismatched or unlogged provenance JSON blob lacking a valid `Rekor` inclusion proof.

Teams inspect audit logs to identify every tampering vector that slipped past initial pipeline checks.

### Defend

In Week 15, teams close every discovered supply-chain gap and prove fail-closed resilience:

- **Hermetic Source-to-Artifact Parity:** Eliminate external network access during build execution (Nix fixed-output derivations only) so unreviewed tarball injection is impossible; bind Build L3 provenance strictly to the exact Source L4 commit hash.
- **Immutable Workflow Pinning & Scoped OIDC:** Pin all CI actions, base images, and Nix flake inputs strictly by SHA-256 / 40-char commit digests and enforce narrow OIDC subject/ref claims.
- **Hardened Source L4 & CHU Dual-Reviewer Policy:** Enforce cryptographic hardware-key commit/review signatures satisfying SLSA v1.2 Source L4 (two trusted persons agreeing: uploader plus reviewer or two reviewers), tightened in CHU Foundry to distinct reviewers (`reviewer_a != reviewer_b != author`), plus audit alerts on any attempted branch-protection mutation.
- **Fail-Closed Cluster Gate:** Re-run all four Break-team tampering scenarios and demonstrate `100%` automated admission denial with tamper-evident Rekor/audit logs.

### Litigate

In Week 16, teams deliver an executive and regulatory **Supply-Chain Assurance & CRA OSS-Steward Dossier**:

- **CRA Art. 24(3) & Commercial Due-Diligence Filing:** Maps the Foundry's signed CycloneDX SBOM, OpenVEX assertions, and SLSA v1.2 Build L3 + Source L4 attestations onto **EU CRA (2024/2847)** third-party component due diligence and Open-Source Software Steward duties (effective December 11, 2027), alongside **EU NIS2 Art. 21(2)(d)** supplier security requirements.
- **Procurement & Liability Clause Blueprint:** Drafts enforceable supplier contract terms replacing subjective "best efforts" questionnaires with verifiable Build L3 / Source L4 provenance, 24-hour active-exploit notification parity, and TUF-governed key-revocation SLAs.

---

## Assessment & Rubric

`CHU-6E5` is a **Tier 1** graduate systems-engineering course in the Foundry paired with **Tier 0** air-gapped examinations and oral defences. Weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Supply-Chain Provenance & SLSA v1.2 Architecture Exam** | `25%` | 2.5-hour closed-book written exam (Tier 0 hall) covering SLSA v1.2 Build L0–L3 vs. Source L1–L4, Sigstore/TUF, Nix hermeticity, and CRA/NIS2 duties | `>= 65%` |
| **Foundry End-to-End SLSA Build L3 + Source L4 Lab** | `45%` | Five-Phase Foundry release factory: Source L4 SCS + Build L3 Nix + Sigstore/TUF + 4-Vector Break Test + Fail-Closed Defense + CRA Dossier (Tier 1 audited) | `>= 70%` |
| **Individual Technical Oral Defence** | `20%` | 25-minute live Tier 0 interrogation auditing student's OPA/Rego verifier, TUF rollover script, and Nix derivation | `>= 65%` |
| **Weekly C-SCRM & Build-Integrity Audit Memos** | `10%` | 7 structured case-study, registry-hardening, and third-party telemetry briefs | Formative + `10%` |
| **Total** | **`100%`** | Overall graduate passing threshold `>= 70%` | **`>= 70%`** |

### Four-Tier Graduate Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **SLSA v1.2 Fidelity (`Build L3` + `Source L4`)** | Exact adherence to canonical v1.2 Build L3 & Source L4 (Two-Party Review) specs, valid Source VSAs, zero bypasses | Correctly enforces Build L3 & Source L4 controls with minor policy or VSA schema gaps | Confuses Build and Source tracks or allows bot/hotfix bypasses of two-party review | Misstates SLSA v1.2 levels (e.g., claims Build L4) or leaves provenance forgeable |
| **Cryptographic & Reproducible Engineering** | Bit-for-bit Nix reproducibility across independent nodes, valid Rekor/TUF offline verification, clean rollover | Reproducible build and working Sigstore signing with minor pinning or TUF gaps | Non-hermetic network fetches during builds or long-lived static signing keys | Unreproducible builds, broken verification, or self-signed unlogged trust |
| **Break-Test Resilience & Policy Gate** | Fail-closed rejection of `4/4` Break-team tampering simulations with complete tamper-evident audit logs | Rejects `3–4` simulations cleanly and patches remaining gap completely in Week 15 | Rejects `2` simulations; mutable action tags or stale provenance bypasses persist | Pipeline accepts tampered release tarball or unreviewed commit into cluster |
| **Oral Defence & Regulatory Translation** | Defends every cryptographic and OPA invariant fluently; maps artifacts accurately to CRA Art. 24(3) & NIS2 Art. 21(2)(d) | Clear technical defense and accurate statutory compliance framing | Unclear on TUF root recovery or conflates SBOM generation with VEX reachability | Cannot explain own Rego/Nix files or submits unaudited AI configurations |

---

## Oral Defence Question Bank

During the 25-minute **Tier 0 Individual Oral Defence**, examiners probe mastery using perturbations of these 10 graduate-level questions:

1. **Canonical SLSA v1.2 Build vs. Source Track Architecture:** *Explain the exact structural difference between the **SLSA v1.2 Build Track (`L0–L3`)** and the **Source Track (`L1–L4`)**. Why does SLSA v1.2 cap the Build Track at `Build L3` while explicitly retaining `Source L4 ("Two-party review")` on the Source Track?*
   - *Expected Mastery:* States Build L0–L3 (no Build L4; L3 = isolated build platform + unforgeable provenance) and Source L1–L4 (L1 version controlled, L2 immutable history + source provenance, L3 continuous technical controls, **Source L4 = SCS-enforced two-party review by two trusted persons on protected branches**); explains separating build-platform isolation from human source-review governance.
2. **Defeating the `xz-utils` Release-Tarball Divergence:** *In the 2024 `xz-utils` compromise, the malicious payload lived inside distributed release tarballs generated outside normal source review rather than directly inside clean Git commits. Which exact combination of SLSA v1.2 Source L4, Build L3, and hermetic Nix builds closes that gap?*
   - *Expected Mastery:* Shows Source L4 ensures all source commits pass two-party review, while Build L3 isolated runners compile release archives directly from the attested Git revision with zero maintainer-local packaging steps, preventing source-to-tarball divergence.
3. **Why Keyless Sigstore Signatures Stay Valid After Certificate Expiry:** *A `Fulcio` X.509 signing certificate expires in roughly 10 minutes. How does an offline verifier verify a binary signed two years ago without trusting the signer's long-term private key?*
   - *Expected Mastery:* Explains verifying the cryptographic inclusion proof and Signed Entry Timestamp (SET) in the append-only `Rekor` Merkle transparency log proving the signature was logged *during* the certificate's valid 10-minute window, rooted in TUF-distributed trust anchors.
4. **The Update Framework (TUF) Compromise Recovery:** *Suppose the online timestamp or snapshot signing key of an internal package repository is compromised. Trace how TUF's separation of roles (Root, Targets, Snapshot, Timestamp) and threshold signatures contain the blast radius and enable safe key rotation.*
   - *Expected Mastery:* Explains offline threshold Root keys (`t-of-n`), short-lived Timestamp/Snapshot metadata preventing freeze and mix-and-match attacks, and revoking compromised online keys by publishing a new threshold-signed Root version.
5. **Why `Build L3` Still Does Not Defeat a Compromised Compiler:** *Your pipeline achieves SLSA v1.2 Build L3 and Source L4, yet Ken Thompson's "Trusting Trust" attack posits a backdoored compiler binary. How do reproducible builds and David Wheeler's Diverse Double-Compiling (DDC) address this limit?*
   - *Expected Mastery:* Explains that SLSA proves *how* the artifact was built from source, not compiler honesty; explains bootstrapping via independent compiler lineages (DDC) and reproducible bit-equality across diverse trusted rebuilders.
6. **OIDC Federation Claim Misconfiguration in CI/CD:** *Inspect this 8-line cloud IAM trust policy granting signing privileges to `repo:org/app:*`. Explain why the wildcard `*` breaks Build L3 isolation and write the exact narrowed subject claim.*
   - *Expected Mastery:* Shows any feature branch or unreviewed PR workflow can mint production signing tokens; narrows claim to exact `repo:org/app:ref:refs/heads/main` plus pinned `job_workflow_ref` commit SHA.
7. **Insider-Threat Justification for Source L4 Two-Party Review:** *Connecting CMU SEI/CERT empirical insider-sabotage findings to SLSA v1.2 Source L4, why must two-party review be enforced technically by the SCS rather than as a written team policy, and how must emergency hotfixes be handled?*
   - *Expected Mastery:* Explains that trusted insiders bypass informal habits under pressure or malice; SCS enforcement guarantees cryptographic Source VSA evidence, and emergency break-glass paths still require auditable post-hoc or dual-custodian sign-off rather than silent admin overrides.
8. **SBOM vs. VEX Operational Utility:** *An enterprise ingests a CycloneDX SBOM listing 400 transitive dependencies and receives 35 CVE alerts, 32 of which occur in unreachable test or disabled feature flags. How does signed `OpenVEX` eliminate alert fatigue without hiding real exposure?*
   - *Expected Mastery:* Explains that SBOMs list *inventory* whereas VEX asserts *exploitability/reachability status* (`not_affected` with machine-readable justification such as `vulnerable_code_not_in_execute_path`), ideally corroborated by `CHU-6E2` automated checks.
9. **Dependency Confusion & Namespace Hijacking:** *How does a dependency-confusion attack hijack a private internal package name during a build, and which concrete registry and lockfile controls inside Foundry make it structurally impossible?*
   - *Expected Mastery:* Explains public-registry higher-version precedence when installers resolve unscoped names; mandates networkless hermetic builds (Nix fixed-output hashes), scoped private namespaces, hash-pinned lockfiles, and isolated internal mirrors.
10. **EU CRA Art. 24(3) & NIS2 Art. 21(2)(d) Convergence:** *How do your Foundry SLSA v1.2 Build L3 + Source L4 attestations and signed CycloneDX SBOMs serve simultaneously as compliance evidence for a commercial product manufacturer under CRA (Dec 11, 2027), an OSS Steward under CRA Art. 24(3), and an essential infrastructure operator under NIS2 Art. 21(2)(d)?*
    - *Expected Mastery:* Connects cryptographic provenance to commercial due diligence on integrated OSS (CRA), documented security/update stewardship (CRA Art. 24(3)), and continuous supplier-chain risk management (NIS2 Art. 21(2)(d) / NL Cbw).

---

## AI Policy

`CHU-6E5` is a **Tier 1 (Force-Multiplier Orchestration with Mandatory Audit)** engineering course in the Foundry, paired with **Tier 0** air-gapped summative exams and vivas:

- **Tier 1 Lab Mandate:** Students may use local **Prometheus** LLMs to scaffold Nix flake expressions, OPA/Rego admission rules, CycloneDX/VEX parsing scripts, and CI security linters. Every AI-generated configuration MUST pass deterministic policy tests, Nix bit-for-bit rebuild checks, and Break-team tampering trials, accompanied by a signed Git history and prompt/agent audit log (strictly upholding **Source L4** human two-party review so no unreviewed AI commit can ever land on protected branches!).
- **Tier 0 Exam & Viva Protection:** The Architecture Exam and 25-minute Individual Oral Defence run inside air-gapped, RF-shielded Tier 0 halls with zero AI access.
- **EU AI Act Safeguards:** Obeys **EU AI Act Art. 5** (zero emotion recognition), **Art. 50** upfront AI disclosure for formative practice tools, human-only final grading, and **December 2, 2027 Annex III** conformity boundaries.

---

## Safety & Dual-Use Scope

`CHU-6E5` is exclusively a defensive supply-chain architecture and build-hardening course:

- **Air-Gapped Foundry Infrastructure Only:** All Build L3 runners, SCS instances, local Sigstore/TUF servers, package mirrors, and Break-team tampering tests run strictly inside isolated **Foundry** networks. Zero experiments interact with public package registries (PyPI, crates.io, npm, Docker Hub), public GitHub repositories, or public Rekor logs.
- **Strictly Defensive Tampering Simulations:** The Week 14 Break phase simulates structural integrity violations (unreviewed commits, mismatched tarballs, unpinned mutable actions) purely to test fail-closed admission policies—zero malicious payloads, backdoor implants, or live supply-chain exploitation techniques are produced.
- **Governance Alignment:** Fully aligned with the **CHU Adversarial Covenant**, **EU CRA (2024/2847)**, **EU NIS2 (2022/2555)**, and **EU Dual-Use Regulation (EU) 2021/821**.

---

## Readings & Resources

### Specifications & Primary Standards
1. **OpenSSF SLSA Specification v1.2 (Approved)**, *Build Track Requirements (`L0–L3`)* and *Source Track Requirements (`L1–L4`, Two-Party Review)* — [https://slsa.dev/spec/v1.2/build-requirements](https://slsa.dev/spec/v1.2/build-requirements) and [https://slsa.dev/spec/v1.2/source-requirements](https://slsa.dev/spec/v1.2/source-requirements).
2. **Zachary Newman, John Speed Meyers, and Santiago Torres-Arias**, *Sigstore: Software Signing for Everybody*, ACM CCS 2022 — [https://dl.acm.org/doi/10.1145/3548606.3560596](https://dl.acm.org/doi/10.1145/3548606.3560596).
3. **Santiago Torres-Arias, Hammad Afzali, Trishank Karthik Kuppusamy, Reza Curtmola, and Justin Cappos**, *in-toto: Providing Farm-to-Table Guarantees for Bits and Bytes*, USENIX Security 2019 — [https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias).
4. **The Update Framework (TUF) Specification** (CNCF / Linux Foundation) — [https://theupdateframework.io/](https://theupdateframework.io/).
5. **OWASP CycloneDX SBOM Standard & OpenVEX Specification** (OpenSSF / CISA) — [https://cyclonedx.org/](https://cyclonedx.org/) and [https://github.com/openvex/spec](https://github.com/openvex/spec).
6. **OWASP Foundation**, *OWASP Top 10:2025 — `A03:2025` Software Supply Chain Failures* (finalized January 2026) — [https://owasp.org/Top10/](https://owasp.org/Top10/).
7. **David A. Wheeler**, *Fully Countering Trusting Trust through Diverse Double-Compiling*, Ph.D. Dissertation, George Mason University (2009) — [https://dwheeler.com/trusting-trust/](https://dwheeler.com/trusting-trust/).

### Books, Empirical C-SCRM Studies & Operational Guides
8. **Chris Dotson**, *Practical Cloud Security: A Guide for Secure Design and Deployment* (O'Reilly Media, 2019; ISBN 978-1-492-03751-4) — Cloud trust-boundary modeling, shared responsibility, the Four Asset/Vulnerability Pipeline Leaks, VCS secrets prohibition, IMDS risks, and isolated auditor-monitoring infrastructure.
9. **Jon Boyens, Celia Paulsen, Nadya Bartol, Kris Winkler, and James Gimbi**, *Case Studies in Cyber Supply Chain Risk Management: Mayo Clinic* (NIST Cybersecurity White Paper CSWP 02042020-5, February 4, 2020; DOI: `10.6028/NIST.CSWP.02042020-5`) & **Jon Boyens, Angela Smith, Nadya Bartol, Kris Winkler, Alex Holbrook, and Matthew Fallon**, *NIST Special Publication 800-161 Revision 1: Cybersecurity Supply Chain Risk Management Practices for Systems and Organizations* (NIST, May 2022) — [https://csrc.nist.gov/pubs/sp/800/161/r1/final](https://csrc.nist.gov/pubs/sp/800/161/r1/final).
10. **Dawn M. Cappelli, Andrew P. Moore, and Randall F. Trzeciak**, *The CERT Guide to Insider Threats: How to Prevent, Detect, and Respond to Information Technology Crimes* (Addison-Wesley / CMU SEI, 2012; ISBN 978-0-321-81257-5) — Empirical insider-sabotage evidence and *The Trust Trap* (Ch. 2) motivating SLSA v1.2 Source L4 two-party code review.
11. **European Union**, *Cyber Resilience Act — Regulation (EU) 2024/2847* (Art. 24(3) OSS Stewardship) & *NIS2 Directive (EU) 2022/2555* (Art. 21(2)(d) Supply-Chain Security).

---

## Living Syllabus Frontier Layer (`16%`, verified `2026-12-29`)

Under CyberHeaven University's **18% Living Syllabus Rule**, exactly **`16%`** of `CHU-6E5` (`volatile_pct: 16`, strictly `<= 18%`) tracks live supply-chain standards, registry mechanisms, and EU compliance milestones verified as of **`2026-12-29`**:

- **Canonical SLSA v1.2 Adoption Tracking (`2026-12-29`):** Reflects the approved SLSA v1.2 specification on `slsa.dev`, explicitly distinguishing the **Build Track (`Build L0–L3`, no Build L4)** from the **Source Track (`Source L1–L4`, with `Source L4` enforcing Two-Party Review)** and tracking ecosystem rollout of Source Verification Summary Attestations (VSAs) across Git hosts.
- **Registry Trusted Publishing & OWASP Supply-Chain Drift:** Annually updates lab exercises for OIDC Trusted Publishing across Cargo, PyPI, npm, and OCI registries, alongside **OWASP Top 10:2025 (`A03:2025`)** software supply-chain failure patterns and `xz-utils`-class social-engineering defenses.
- **EU CRA & OSS Steward Readiness (`December 11, 2027`):** Synchronizes Foundry SBOM/VEX and provenance artifacts with active **CRA Art. 14** vulnerability reporting (September 11, 2026) and upcoming **CRA Art. 24(3)** OSS-steward and CE conformity milestones (December 11, 2027).

---

## Diagrams

### Canonical SLSA v1.2 Dual-Track Architecture (`Source L1–L4` + `Build L0–L3`)

```mermaid
flowchart LR
    subgraph SRC["SLSA v1.2 Source Track (L1 -> L4)"]
        SL1["Source L1<br/>Version Controlled<br/>(Discrete Revisions)"] --> SL2["Source L2<br/>Immutable History &<br/>Source Provenance"]
        SL2 --> SL3["Source L3<br/>Continuous Technical<br/>Controls on Named Refs"]
        SL3 --> SL4["Source L4<br/>SCS-Enforced Two-Party<br/>Trusted Code Review"]
        SL4 --> VSA["Signed Source VSA"]
    end

    subgraph BLD["SLSA v1.2 Build Track (L0 -> L3, Caps at L3)"]
        BL1["Build L1–L2<br/>Hosted Platform +<br/>Authentic Provenance"] --> BL3["Build L3<br/>Isolated Ephemeral Nix Runner<br/>Unforgeable Provenance"]
        BL3 --> SIG["Sigstore Fulcio/Rekor<br/>+ Signed CycloneDX SBOM/VEX"]
    end

    subgraph GATE["Fail-Closed Admission Gate"]
        OPA["OPA/Rego + TUF Verifier<br/>Require Source L4 VSA +<br/>Build L3 Provenance + Parity"]
    end

    VSA --> BL3
    VSA --> OPA
    SIG --> OPA
```

### Five-Phase Foundry Supply-Chain Hardening Crucible (`CHU-6E5`)

```mermaid
flowchart TD
    B["1. BUILD<br/>Source L4 SCS · Isolated Nix Build L3<br/>Local Sigstore/TUF · SBOM/VEX"] --> P["2. PROVE<br/>Offline TUF->Rekor->VSA Chain<br/>Bit-for-Bit Rebuild & Non-Bypass Tests"]
    P --> BR["3. BREAK (Foundry Tamper Sim)<br/>Tarball Divergence · Unpinned Action<br/>Single-Party Bypass · Forged Provenance"]
    BR --> D["4. DEFEND<br/>Hermetic Offline Builds · SHA Pinning<br/>Strict OIDC Claims · 100% Fail-Closed Gate"]
    D --> L["5. LITIGATE & VIVA<br/>CRA Art. 24(3) / NIS2 Art. 21(2)(d) Dossier<br/>Supplier Clauses + Tier 0 Oral Defence"]
```
