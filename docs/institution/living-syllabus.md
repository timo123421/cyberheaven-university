---
title: "The 18% Living Syllabus Rule & Quarterly Curriculum-CI"
section: "institution"
last_verified: "2026-12-29"
---

# The 18% Living Syllabus Rule & Quarterly Curriculum-CI

Traditional universities update curricula on 3-to-5-year accreditation cycles. In adversarial systems engineering, a 36-month lag is fatal: cryptographic standards transition (`FIPS 203–206`, `HQC`, `NIST IR 8547`), European statutes take force on fixed calendar dates (`CRA Art. 14` 11 Sep 2026; `AI Act Annex III` 2 Dec 2027; `CRA CE/Art. 24(3)` 11 Dec 2027), and external threat taxonomies mutate monthly (**MITRE ATLAS** publishes `YYYY.MM` releases, creating `63` new techniques/subtechniques across 2026 alone by `v2026.09`).

Yet reckless ad-hoc syllabus rewriting violates European higher-education law: Dutch **NVAO** accreditation and **RIO** registration legally bind an institution to its approved Intended Learning Outcomes (ILOs/ELOs). CyberHeaven University resolves this tension through **constitutional architectural separation** enforced in code: the **18% Living Syllabus Rule**.

---

## 1. Strict Separation: `>= 82%` NVAO-Locked Core vs. `<= 18%` Volatile Frontier Layer

Every single one of CHU's `115` registered units in `registry/courses.yaml` enforces a hard two-layer schema:

| Curriculum Layer | Annual Budget | Legal / Governance Authority | Examples of Permitted Content | Revision Cadence |
| :--- | :---: | :--- | :--- | :--- |
| **Layer 1: NVAO-Locked Timeless Core (Stable ELOs)** | **`>= 82%`** of module weight | **Academic Senate + NVAO/RIO** *(substantive changes require formal program-modification notification)* | Formal mathematical foundations (discrete logic, lattices, EVT, Bayesian inference), systems fundamentals (assembly, OS isolation, memory safety, consensus), formal proof invariants (`Hoare`/`Separation Logic`), statutory reasoning methodology, Five-Phase Loop structure | Locked across the 6-year NVAO accreditation cycle |
| **Layer 2: Volatile Frontier Instantiation Layer** | **`<= 18%`** per academic year (`volatile_pct <= 18`) | **Quarterly Syllabus Council** under **Academic Senate** oversight *(zero change to underlying ELOs)* | Active CVE case studies (e.g., `CVE-2025-68260` Linux kernel `rust_binder` concurrency race, `CVE-2026-0462` AMD SEV MMIO access-control granularity, `CVE-2026-40671` SEV-SNP `VMRUN` register-state cleanup), external taxonomy IDs (**MITRE ATLAS `v2026.12`**, **OWASP LLM/Agentic 2026**, `ACS`/`AgBOM`), pinned proof/compiler tool versions (`Rocq 9.3.0`, `Verus`, `Lean 4`), live statutory effective dates, current *Tartarus* scenarios | Refreshed quarterly in Git CI; locked annually prior to semester launch |

### Why This Preserves Statutory NVAO Compliance
When `AIS-311` updates its case study from one multi-agent exploit class to a newly cataloged MITRE ATLAS technique, or when `GLP-221` transitions from pre-enforcement CRA readiness to live ENISA SRP reporting analytics, the **NVAO-approved learning outcome**—*"design, evaluate, and formally bound autonomous defense mechanisms against adversarial manipulation"*—remains untouched. Only the concrete empirical instantiation within the `<= 18%` frontier envelope rotates.

---

## 2. The Silent Taxonomy Removal Problem (`MITRE ATLAS v2026.10 -> v2026.12` Case Study)

A major empirical finding of CHU's December 2026 Charter audit demonstrated why human syllabus reviews alone fail against modern threat taxonomies:

- In **MITRE ATLAS `v2026.10`** (`format v6.1.0`, released **28 October 2026** — `1` matrix, `16` tactics, `129` techniques, `92` subtechniques, `44` mitigations, `77` case studies, `44` entities; now superseded by **`v2026.12`**, data tag `v6.2.0`, released **23 December 2026**: `17` tactics, `240` techniques, `44` mitigations, `85` case studies, `50` entities, `41` software), two previously cited technique identifiers—**`AML.T0019`** and **`AML.T0024.002`**—**disappeared silently from the upstream STIX bundle without carrying `revoked: true` or `x_mitre_deprecated: true` metadata flags**.
- Any university syllabus or automated rubric citing those IDs manually would continue referencing phantom techniques for years without realizing the upstream STIX graph no longer contains them.

CHU therefore treats syllabi as **Curriculum-as-Code** verified continuously by deterministic CI pipelines.

---

## 3. Quarterly Git Curriculum-CI Architecture

```mermaid
flowchart LR
    UP["Quarterly Upstream Feeds<br/>MITRE ATLAS STIX · OWASP LLM/Agentic<br/>NIST FIPS/IR · slsa.dev · EUR-Lex · ENISA ECSF"] --> DIFF["Automated Taxonomy-Drift CI<br/>(Diff Live IDs vs. All 115 Course Packs)"]
    DIFF --> SILENT{"Silent Removal or<br/>Statute Drift?<br/>(e.g. AML.T0019)"}
    SILENT -- "Detected" --> PR["Open Automated Drift Issue / PR<br/>Flagging Affected Course Packs"]
    SILENT -- "Clean" --> OK["Update last_verified Timestamp"]
    PR --> GATE{"Deterministic CI Checks<br/>(scripts/validate.py)"}
    GATE -- "1. NVAO ELO Diff == 0?<br/>2. volatile_pct <= 18?<br/>3. Zero Legacy v1.0 Codes?<br/>4. Zero Stubs?" --> PASS{"All Invariants<br/>Pass?"}
    PASS -- "Fail" --> REJ["CI Blocks Merge<br/>(Escalates to Academic Senate)"]
    PASS -- "Pass" --> EED["Dual-Use Pre-Check<br/>(if Track E / Tartarus / Silicon)"]
    EED --> SEN["Academic Senate Quarterly Sign-Off<br/>& Signed Git Release Tag (SLSA Source L4)"]
```

### Four Deterministic Guards Enforced on Every Curriculum Pull Request

1. **Automated Cap Verification (`scripts/validate.py`):** Every course Markdown file declares `volatile_pct` (`0 <= volatile_pct <= 18`) and `last_verified` (`>= 2026-12-29`) in YAML front matter AND echoes both values explicitly inside its `## Living Syllabus Frontier Layer` section. Any edit pushing `volatile_pct > 18` fails CI immediately.
2. **NVAO-Locked ELO Guard:** Changes to `## Intended Learning Outcomes (stable)` trigger a protected-path CODEOWNERS lock requiring formal **Academic Senate** resolution and accreditation-impact review rather than routine quarterly refresh approval.
3. **STIX & Statute Integrity Sweeps:** Quarterly automated scans cross-check every `AML.T*` / `AML.M*` / `ASI*` / `CWE-*` / `FIPS` / `SLSA` / `EU Reg.` citation against live canonical registries, rejecting dead identifiers (`AML.T0019`, `AML.T0024.002`), pre-Omnibus AI Act dates, or legacy `v1.0` course codes.
4. **Two-Party Source Review (`SLSA v1.2 Source L4`):** Every production syllabus release branch requires two independent trusted approvals (Spine Chair + Examination Board / CI maintainer) recorded as signed Git commits, ensuring students and accreditors can inspect the exact historical diff of any course semester by semester.

---

## 4. Annual Refresh Calendar Synchronized with `18–20` Week Semesters

| Quarter | CI & Governance Activity | Deliverable |
| :--- | :--- | :--- |
| **Q1 (Jan–Mar)** | Upstream STIX/OWASP/NIST/EUR-Lex drift scan; draft next-year `<= 18%` frontier updates | Draft PRs tagged by discipline spine |
| **Q2 (Apr–Jun)** | Adversarial Advisory Board realism review + Ethics/Export Committee pre-screening + Student Co-Governance workload check | Pre-cleared candidate syllabus release |
| **Q3 (Jul–Aug)** | Academic Senate formal freeze ahead of Fall term; `scripts/validate.py --strict` green; `Tartarus` & `Foundry` lab image rebuild | Signed annual Curriculum-as-Code release tag (frozen for Fall–Spring cohort stability!) |
| **Q4 (Oct–Dec)** | Mid-year statutory watch (e.g., `2 Dec 2027` AI Act Annex III, `11 Dec 2027` CRA CE, late-2026 ENISA ECSF revision); log hot-patch errata for Spring frontier slots | Quarterly Verification Matrix update (`docs/charter/errata-and-verification.md`) |

> **Student Predictability Guarantee:** Once a semester begins, grading weights, stable ELOs, and Qualifying Gate rubrics are **frozen for the entire 18–20 week term**. Quarterly CI updates roll into the *next* academic year's release tag—never shifting goalposts mid-semester.
