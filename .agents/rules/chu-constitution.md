---
trigger: always_on
---
# CyberHeaven University (CHU) — Agent Contribution & Edition v1.1 Constitution

**Canonical Baseline:** Founding Charter Editie `v1.1` (`docs/charter/source/v1.1-nl.md`, peildatum `2026-12-29`) + Orchestration Framework `v1.1` (`docs/framework/orchestration-framework.md`).
**Enforcement:** Deterministically checked by `scripts/validate.py` and `scripts/image_audit.py`.

---

## 1. Edition v1.1 Constitutional Invariants (Zero Exceptions)

Every document, syllabus, program specification, lab, and script inside `cyberheaven-university/` MUST uphold the following constitutional invariants:

1. **Canonical v1.1 Course Codes Only:**
   - Use **only** the 115 canonical codes registered in `registry/courses.yaml`:
     - B.Sc. ASCE: `MTH-111..221`, `STA-121..311`, `PRG-111..321`, `NET-121..211`, `SYS-111..421`, `SEC-111..421`, `AIS-221..411`, `GLP-111..421`, `FRG-251`, `FRG-351`, `ELC-4xx-A`, `ELC-4xx-B`, `FRG-412`, `FRG-421` (`47` units).
     - Qualifying Gates: `GATE-I`, `GATE-II`, `GATE-III`, `GATE-IV` (`4` gates).
     - B.Sc. Elective Bank: `ELC-401..ELC-412` (`12` electives).
     - Optional ABET EAC Physics Track: `PHY-131`, `PHY-231`, `PHY-331` (`3` courses, `+16 ECTS` outside the `240 ECTS` core).
     - M.Sc. FCAD: `CHU-500` (Bridge), `CHU-501..504` (Core), `CHU-6A1..6F6` (Tracks A–F), `CHU-6S1..6S6` (Cross-Track Seminars), `CHU-701` (Residency), `CHU-702` (Thesis) (`49` units).
   - **STRICTLY FORBIDDEN** outside `docs/charter/source/` and `docs/charter/v1.0-to-v1.1-crosswalk.md`: legacy v1.0 codes `FRG-311`, `FRG-411`, `CHU-511`, `CHU-512`, `CHU-513`, `CHU-514`, `CHU-515`, `CHU-521`, `CHU-611..666`, `CHU-711`, `CHU-721`.

2. **Exact Credit & Workload Arithmetic:**
   - **B.Sc. ASCE:** Exact **240 ECTS** across **47 units**, **30 ECTS per semester** (S1–S8), exact discipline buckets:
     `MTH 25, STA 14, PRG 32, NET 10, SYS 37, SEC 46, AIS 15, GLP 22, FRG 12, ELC 6, PHX 21`.
   - **M.Sc. FCAD:** Exact **120 ECTS** per student path: `20` Core (`CHU-501..504`) + `30` Track (`6×5` in Track A–F; `10` in S1 + `20` in S2) + `20` Cross-Track Seminars (`4×5` from `CHU-6S1..6S6` or cross-track pool, `>= 1` outside own track) + `20` Graduate Residency (`CHU-701`) + `30` Thesis / Landmark Artifact (`CHU-702`).
   - **5-Year Integrated Honors Fast-Track (4+1):** Exact **300 distinct ECTS** = `180` exclusive B.Sc. (Y1–Y3) + `60` dual-qualified Year 4 + `60` exclusive M.Sc. (Y5); requires `Gate II >= 85%`.
   - **US Credit Hour Conversion:** Primary ratio is **2:1** (`us_ch = ects / 2.0`), yielding `120.0 US CH` (B.Sc.), `60.0 US CH` (M.Sc.), and `150.0 US CH` (4+1). Legacy v1.0 `1.875:1` (`128 CH` / `160 CH`) may appear only as an explicit historical comparison footnote.
   - **Academic Calendar (1 ECTS = 28 h WHW/Bologna):** **18–20 week semesters** (`16` teaching weeks + `1` buffer/recovery week + `2–3` exam/defense weeks; `~42` active weeks/year). Average 4-year workload = `40.0 h/wk` (`42–44 h/wk` peak; Summer Forges `6–8` weeks at `21–28 h/wk`).

3. **Five-Phase Course Loop:**
   - Every course implements **Build -> Prove -> Break -> Defend -> Litigate** with concrete, graded deliverables in its Signature Lab.

4. **18% Living Syllabus Separation:**
   - Every course strictly separates **NVAO-locked stable Intended Learning Outcomes (ILOs/ELOs)** from its dated **Living Syllabus Frontier Layer** (`volatile_pct <= 18%`).
   - Every referenced external taxonomy ID (e.g., MITRE ATLAS v2026.10, OWASP LLM/Agentic 2026) must be live and non-removed (never cite silently removed ATLAS IDs `AML.T0019` or `AML.T0024.002` as active techniques).

5. **Bimodal AI Doctrine & EU AI Act Safeguards:**
   - **Tier 0 (Air-Gapped, Zero AI):** Foundations, Gates I–II, core viva interrogations, bare-metal/proof exams (RF-shielded halls against AI-wearables where required).
   - **Tier 1 (Force-Multiplier Orchestration):** Advanced labs, CRS engineering, fuzzing, M.Sc. research — mandatory signed Git provenance + prompt/agent audit log + explicit human verification & accountability.
   - Any AI viva pre-screening MUST obey **EU AI Act (Reg. (EU) 2024/1689 + Digital Omnibus Reg. (EU) 2026/1744)**: **Art. 50** transparency disclosure (active 2 Aug 2026; Art. 50(2) watermark transition ended 2 Dec 2026), **Art. 5** prohibition on emotion recognition in education, human-only final sanctions, and **Annex III** conformity by **2 Dec 2027** (Annex I by **2 Aug 2028**).

6. **Dual Shadow Transcript:**
   - Formal EU academic recognition via **ELM / European Digital Credentials (EDC)** paired with technical employer verification via **1EdTech Open Badges 3.0 / CLR 2.0** built on **W3C VCDM 2.0** (Recommendation, 15 May 2025) with `BitstringStatusListEntry` revocation (aligned with EUDI Wallet Impl. Reg. (EU) 2026/1731).

7. **Zero Stubs / Zero Unchecked Placeholders:**
   - Forbidden tokens across all docs and code: `TODO`, `TBD`, `FIXME`, `lorem` / `lorem ipsum`, and bare proof placeholders `sorry` or `admit` in Lean 4 / Rocq code.

---

## 2. Authoritative Fact Policy & Two Verified Errata

`docs/charter/source/v1.1-nl.md` (verified as of `2026-12-29`) is the authoritative institutional fact base, subject to **two verified errata** that ALL agents MUST apply uniformly:

### Erratum (a) — Viva Capacity Annual Load (`62.7 examiner-hours/year`, NOT `44.8 h/yr`)
- At steady state (`800` students = `600` B.Sc. + `200` M.Sc.; `67` examiners at `11.94:1` ratio):
  - Regular vivas: `800 students × 3 vivas/semester × 0.5 h = 1,200 examiner-hours/semester` = **`2,400 examiner-hours/year`** across 2 semesters (`17.9 h/examiner/semester`, `35.8 h/examiner/year`).
  - Qualifying Gate panels (2 examiners): `600 B.Sc. × 1.5 h × 2 = 1,800 examiner-hours/year` (`26.9 h/examiner/year`).
  - **Corrected Annual Total:** `(2 × 1,200 + 1,800) / 67 = 4,200 / 67 =` **`62.7 examiner-hours/year`** per examiner.
- *Why `v1.1-nl.md` differed:* `v1.1-nl.md` summed one semester of regular vivas (`17.9 h`) with annual Gate hours (`26.9 h`) to print `44.8 h/yr`. Always state **`62.7 examiner-hours/year`** (still operational at `~1.5` work-weeks/year when Gates are spread across May–June & September).

### Erratum (b) — Canonical SLSA v1.2 Build Track vs. Source Track L3/L4 Wording
Verified directly against the official approved SLSA v1.2 specification on `slsa.dev` (`https://slsa.dev/spec/v1.2/build-requirements` and `https://slsa.dev/spec/v1.2/source-requirements`, Status: **Approved**):
- **SLSA v1.2 Build Track (`L0–L3`, no Build L4):**
  - **Build L0:** No guarantees.
  - **Build L1:** Provenance exists (consistent build process, provenance distributed).
  - **Build L2:** Hosted build platform + authentic provenance.
  - **Build L3:** Isolated build platform + unforgeable provenance.
- **SLSA v1.2 Source Track (`Source L1–L4`, DOES retain Source L4!):**
  - **Source L1 — Version controlled:** *"Use a version control system. Generation of discrete Source Revisions for precise consumption."*
  - **Source L2 — History & Provenance:** *"Preserve Change History and generate Source Provenance. Reliable history through enforced controls and evidence."*
  - **Source L3 — Continuous technical controls:** *"Enforce organizational technical controls. Consumer knowledge of guaranteed technical controls. The SCS is configured to enforce the Organization's technical controls for specific Named References within the Source Repository."*
  - **Source L4 — Two-party review:** *"Require code review. Improved code quality and resistance to insider threats. The SCS requires two trusted persons to review all changes to protected branches."*
- *Why `v1.1-nl.md` differed:* `v1.1-nl.md` stated that SLSA v1.2 eliminated L4 altogether and merged two-party review under Source L3. The canonical v1.2 spec removes L4 from the **Build Track** (which caps at `Build L3`), while explicitly defining **Source L4 ("Two-party review")** on the **Source Track** above **Source L3 ("Continuous technical controls")**. Across all CHU syllabi (`PRG-211`, `SEC-321`, `CHU-6E5`, Foundry specs), cite **SLSA v1.2 Build L3** and **Source L3 / Source L4 (Two-party review)** accurately!

### Citation, Unverified Claims & Personnel Naming Rules
- **Verified URL or Explicit `"illustrative"` Tag:** Any new statistic, date, benchmark, or reading not already in `v1.1-nl.md` MUST include a verified URL (checked via web search) OR be explicitly tagged `(illustrative)`.
- **Unverified Secondary Claims from `v1.1-nl.md`:** Never present these as primary-verified without noting their status: exact CRA Annex VII checklist, ARM CCA 2026 status, 2026 exact release versions of Kani/TLA+/Z3/CVC5/Bitwuzla/IEC 62443/ISO 26262, US CIRCIA final rule date, official Dutch CAO H1/H2 professor scales, and vendor hardware quotes (ChipWhisperer, 10 GHz scopes, MPW shuttles).
- **No Real Person Names for Future Faculty:** NEVER invent appointments of real living individuals as CHU faculty, deans, trustees, or advisors. Use role titles (e.g., *"Chair of Cryptographic Engineering"*, *"Resident Principal Kernel Architect"*). Real authors of published textbooks, standards, RFCs, and peer-reviewed papers belong strictly in citations and Readings & Resources.

---

## 3. Safety & Dual-Use Scope Boundary

Offensive and vulnerability-research modules — specifically **`SEC-211`**, **`SEC-311`**, **`SEC-421`**, **`ELC-402`**, **`ELC-410`**, and **M.Sc. Track E (`CHU-6E1..6E6`)** — MUST adhere strictly to the following boundary:
1. **Conceptual & Defender-Framed:** Explain vulnerability classes, root causes, detection invariants, patching, formal verification, and coordinated disclosure from a defensive and scientific perspective.
2. **Isolated Synthetic Tartarus Scope Only:** All hands-on labs operate strictly inside air-gapped, synthetic HeavenForge / Tartarus ranges or Faraday-shielded RF chambers with hardware kill-switches.
3. **Permitted Code Examples:** Only toy, intentionally-vulnerable educational programs (explicitly labelled synthetic/vulnerable) paired with analysis harnesses, proofs, unit tests, and defensive patches.
4. **Strictly Prohibited:** Weaponized exploits, functional malware, C2 implants, evasion loaders, shellcode targeting real software, exploit chains against production systems, or instructions for scanning/attacking real external infrastructure.
5. **Legal & Export Oversight:** Anchor every dual-use module in **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced `20 Nov 2026`, Intangible Technology Transfers), **Linux Foundation Coordinated Vulnerability Disclosure (CVD)**, and the **CHU Adversarial Covenant**.

---

## 4. Exclusive Directory Ownership Table (Wave 0 & Wave 1)

Every swarm worker owns **strictly disjoint** paths. Never edit files outside your assigned ownership row.

| Worker | Exclusive Ownership (Write Scope) | Deliverables Summary |
| :--- | :--- | :--- |
| **`platform`** | `requirements.txt`, `mkdocs.yml`, `CONTRIBUTING-AGENTS.md`, `.agents/rules/chu-constitution.md`, `registry/`, `scripts/`, `docs/index.md`, `docs/programs/`, `docs/catalog/`, `docs/verification/`, `docs/bsc/year-1/mth-121.md` | Wave 0 foundation, 115-unit registry, validators, catalog/DAG builders, program specs, `MTH-121` exemplar |
| **`art`** | `docs/assets/images/**`, `docs/assets/style-guide.md` | Unified visual style guide, WebP image library (`<=1600px`, zero text), `manifest.json` |
| **`bsc-1`** | `docs/bsc/year-1/` *(excl. `mth-121.md`)*, `docs/bsc/gates/gate-1.md` | 11 Year 1 B.Sc. courses (`S1–S2`) + `GATE-I` |
| **`bsc-2`** | `docs/bsc/year-2/`, `docs/bsc/gates/gate-2.md` | 12 Year 2 B.Sc. courses (`S3–S4`) + `GATE-II` |
| **`bsc-3`** | `docs/bsc/year-3/`, `docs/bsc/gates/gate-3.md` | 12 Year 3 B.Sc. courses (`S5–S6`, incl. `FRG-251`) + `GATE-III` |
| **`bsc-4`** | `docs/bsc/year-4/`, `docs/bsc/gates/gate-4.md` | 11 Year 4 B.Sc. courses (`S7–S8`, incl. `FRG-351`, `ELC-4xx-A/B`, `FRG-412/421`) + `GATE-IV` |
| **`electives`** | `docs/bsc/electives/`, `docs/bsc/eac/` | 12 B.Sc. technical electives (`ELC-401..412`) + 3 optional ABET EAC physics (`PHY-131/231/331`) |
| **`msc-core`** | `docs/msc/bridge/`, `docs/msc/core/`, `docs/msc/seminars/`, `docs/msc/capstone/` | `CHU-500`, `CHU-501..504`, `CHU-6S1..6S6`, `CHU-701`, `CHU-702` (13 pages) |
| **`tracks-1`** | `docs/msc/tracks/track-a/`, `docs/msc/tracks/track-b/` | Track A (`CHU-6A1..6A6`) + Track B (`CHU-6B1..6B6`) (12 pages) |
| **`tracks-2`** | `docs/msc/tracks/track-c/`, `docs/msc/tracks/track-d/` | Track C (`CHU-6C1..6C6`) + Track D (`CHU-6D1..6D6`) (12 pages) |
| **`tracks-3`** | `docs/msc/tracks/track-e/`, `docs/msc/tracks/track-f/` | Track E (`CHU-6E1..6E6`) + Track F (`CHU-6F1..6F6`) (12 pages) |
| **`heavenforge`** | `docs/heavenforge/` | All 8 HeavenForge Lab architecture pages, CapEx/MEP split, GPU TCO narrative, Dual-Use ICP |
| **`labs`** | `labs/` | Executable Python/Rust/Lean/Rocq lab artifacts, Broken-Glass Lab, GPU TCO script, Shadow Transcript VC verifier |
| **`institution`** | `docs/charter/` *(excl. `docs/charter/source/`)*, `docs/governance/`, `docs/accreditation/`, `docs/assessment/`, `docs/faculty/`, `docs/roadmap/`, `docs/benchmarking/` | `v1.0-to-v1.1-crosswalk.md`, manifesto, pedagogy, NVAO/ABET/ECSF dossiers, viva model, faculty/roadmap/benchmarks |
| **`library`** | `research/drive-library/**` *(not published on MkDocs site)*, `.cache/drive/**` *(gitignored temporary downloads)* | Google Drive research inventory (`inventory.json`), `course-map.md`, paraphrased topic notes (`notes/*.md`) |
| *(Protected)* | `docs/charter/source/`, `docs/framework/` | **Read-only immutable sources** — NO worker may edit |

> **Hooks Notice:** Do NOT create an active `.agents/hooks.json` during multi-agent swarm waves (it would intercept worker turns).

---

## 5. Image Naming & Relative Path Convention

- **Course headers:** `docs/assets/images/courses/<code-lowercase>.webp` (e.g., `docs/assets/images/courses/mth-121.webp`, `docs/assets/images/courses/elc-4xx-a.webp`, `docs/assets/images/courses/chu-6a1.webp`).
- **Institution, labs, tracks & gates:** `docs/assets/images/institution/<name>.webp` (e.g., `hero-campus.webp`, `lab-tartarus.webp`, `track-a-ai-crs.webp`, `gate-1.webp`..`gate-4.webp`).
- **Relative `image:` paths in YAML front matter** (resolved relative to the Markdown file's directory):
  - `docs/bsc/year-{1..4}/*.md`, `docs/bsc/electives/*.md`, `docs/bsc/eac/*.md`, `docs/msc/{bridge,core,seminars,capstone}/*.md` → `../../assets/images/courses/<code-lowercase>.webp`
  - `docs/bsc/gates/gate-{1..4}.md` → `../../assets/images/institution/gate-{1..4}.webp`
  - `docs/msc/tracks/track-{a..f}/*.md` → `../../../assets/images/courses/<code-lowercase>.webp`
- **Visual Rules & Manifest (`docs/assets/images/manifest.json`):** `<= 1600px` max side, WebP format, strictly ZERO embedded text/letters/numbers/logos. Every image MUST be registered in `docs/assets/images/manifest.json` with `{path, width, height, size_kb, prompt, category, source, verified}`, where `source` is strictly `"procedural"` (deterministic editorial geometric WebP cover rendered via `docs/assets/images/_pipeline/procedural_cover.py`) or `"ai"` (AI-generated illustration ingested at the exact same path via `docs/assets/images/_pipeline/ingest_ai.py`). `scripts/image_audit.py` accepts both `"procedural"` and `"ai"`, reports counts by source, and fails only on missing, oversized (`>1600px`), unlisted, invalid-source, or unreferenced images.

---

## 6. Canonical Course-Pack Template (`bsc`, `msc`, `elective`, `eac`)

Every course Markdown page MUST satisfy all requirements below (enforced by `scripts/validate.py`):
- **Minimum Length:** **`>= 2,000` prose words** (excluding YAML front matter and fenced code blocks).
- **Required YAML Front Matter:**

```yaml
---
code: "MTH-121"
title: "Number Theory, Abstract Algebra & Applied Crypto Math"
program: "bsc"                    # bsc | msc | elective | eac | gate
semester: 2                       # int (1..8, 0 for CHU-500) or list [7, 8] / [2, 3]
discipline: "MTH"                 # matches registry/courses.yaml
ects: 5
us_ch: 2.5                        # MUST equal ects / 2
contact: "3-1-1"                  # L-Lab-S hours/week
ai_tier: "Tier 0"                 # "Tier 0" | "Tier 1" | "Tier 0/1"
labs:
  - "Foundry"
  - "Tartarus"
prerequisites:                    # exact registry codes from strictly earlier semester
  - "MTH-111"
  - "MTH-112"
corequisites: []                  # optional; same-semester co-reqs go here (or "CODE (co-req)")
ecsf_profiles:
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
assessment:                       # integer/float weights summing to EXACTLY 100
  "Air-Gapped Analytic Proof Exam": 35
  "Algebraic Broken-Glass Signature Lab": 35
  "Chalkboard Oral Defence": 20
  "Weekly Problem Sets & Formal Checks": 10
volatile_pct: 12                  # MUST be <= 18
image: "../../assets/images/courses/mth-121.webp"
last_verified: "2026-12-29"
---
```

- **Required H2 Sections (Exact Order):**
  1. `## Overview & 2031 Horizon`
  2. `## Intended Learning Outcomes (stable)`
  3. `## Prerequisites & Math-to-Metal Links`
  4. `## 16-Week Schedule` — Markdown table containing **exact 16 data rows** (Weeks 1–16; for 6–8 wk Summer Forges `FRG-251`/`FRG-351`, 4-wk Bridge `CHU-500`, Capstone `CHU-701`/`CHU-702`, or Elective Slot pages `ELC-4xx-A/B`, map prep, milestones, deliverables, checkpoints, and defense across exactly 16 structured rows so schema validation is uniform!)
  5. `## Five-Phase Signature Lab` — MUST contain explicit H3 subsections:
     - `### Build`
     - `### Prove`
     - `### Break`
     - `### Defend`
     - `### Litigate`
  6. `## Assessment & Rubric`
  7. `## Oral Defence Question Bank` — **`>= 8` top-level numbered questions** (`1.` .. `8.` or `### Q1` .. `### Q8` anchored at column 0; indented sub-lists are not counted) with expected mastery criteria
  8. `## AI Policy`
  9. `## Safety & Dual-Use Scope`
  10. `## Readings & Resources`
  11. `## Living Syllabus Frontier Layer` *(subtitle or parenthetical `(<=18%, dated)` allowed; MUST explicitly state the page's front-matter `volatile_pct` percentage `<= 18%` and its `last_verified` ISO date `>= 2026-12-29`)*
  12. `## Diagrams` — **`>= 1` fenced `mermaid` code block**

*(Additional strict checks enforced by `scripts/validate.py`: `ai_tier` MUST be in `{"Tier 0", "Tier 1", "Tier 0/1"}` and match `registry/courses.yaml`; `last_verified` MUST be a valid ISO date `>= 2026-12-29`; page `prerequisites` and `corequisites` sets MUST match `registry/courses.yaml` exactly; forbidden tokens and legacy v1.0 codes are scanned across `docs/`, `labs/`, `registry/`, and `scripts/`.)*

---

## 7. Canonical Qualifying Gate Template (`gate`: `GATE-I..IV`)

Every Qualifying Gate page (`docs/bsc/gates/gate-{1..4}.md`) MUST satisfy:
- **Minimum Length:** **`>= 1,200` prose words** (excluding YAML front matter and fenced code blocks).
- **Required YAML Front Matter:** Same schema as courses, with `program: "gate"`, `discipline: "GATE"`, `ects: 0`, `us_ch: 0.0`, `contact: "0-0-0"`, `semester: 2|4|6|8`, `volatile_pct: <= 18`, `assessment` weights summing to `100`, and `image: "../../assets/images/institution/gate-{1..4}.webp"`.
- **Required H2 Sections (Exact Order):**
  1. `## Overview & Progression Mandate`
  2. `## Assessed Competencies & Cumulative Scope`
  3. `## Examination Architecture & Timing`
  4. `## Scoring Rubric & Passing Thresholds`
  5. `## Sample Adversarial Prompts & Viva Bank` — **`>= 8` numbered questions/prompts**
  6. `## AI Tier & Air-Gapped Integrity Protocol`
  7. `## Remediation & Retake Policy`
  8. `## Shadow Transcript & Dual Credential Issuance`
  9. `## Diagrams` — **`>= 1` fenced `mermaid` code block**

---

## 8. Drive Library Integration & Copyright Policy

The `@library` worker maintains a curated, paraphrased research library in `research/drive-library/` (`inventory.json`, `course-map.md`, and `notes/<slug>.md`, committed to the repository but **not** published on the MkDocs site; raw temporary downloads live strictly inside gitignored `.cache/drive/`). All Wave 1 authors and verifiers MUST follow these rules:

1. **Mandatory Pre-Authoring Lookup:** Before writing each course, lab, or institutional pack, read `research/drive-library/course-map.md` for your course code(s) or institutional topic and consult any available notes under `research/drive-library/notes/`.
2. **Paraphrased Integration & Clean Bibliographic Citations:** Integrate useful frameworks, empirical models, case studies, and notable diagrams (redrawn cleanly in **Mermaid**) in your own words. Cite every used Drive source in `Readings & Resources` strictly as a standard bibliographic reference (`Author(s), Title, Publisher/Organization, Year/Edition`) — **NEVER** include Google Drive links, Drive file IDs, or raw PDF filenames.
3. **Targeted Enrichment Pass:** When `@library` later posts new notes covering your course codes, perform one targeted enrichment pass on the affected packs to incorporate the newly distilled insights and citations.
4. **Strict Copyright, Privacy & Safety Rules:**
   - **Paraphrase only:** Any verbatim quotation MUST be **`<= 2` sentences** accompanied by an exact page reference.
   - **Zero exam/quiz reproduction:** NEVER reproduce exam questions, practice tests, or quiz banks from certification study guides (e.g., CySA+, CEH, CISSP).
   - **Zero personal or real-organization private data:** NEVER copy personal files, interview prep documents, or private third-party vulnerability reports into notes or course docs.
   - **No raw PDFs in repo or site:** NEVER commit PDFs/EPUBs or place them in `docs/` (all raw downloads stay strictly inside gitignored `.cache/drive/`).
   - **Offensive material framing:** Any offensive reference books summarized in `research/drive-library/notes/` MUST remain strictly conceptual, defender-framed, and aligned with Section 3 (Safety & Dual-Use Scope).
5. **Verifier Audit Duty:** Independent verifiers sample authored packs against `research/drive-library/course-map.md` to confirm that mapped Drive sources were meaningfully integrated where relevant and that copyright, citation hygiene, privacy, and dual-use safety rules are strictly respected.

---

## 9. Validation & Build Commands

Before marking any deliverable ready for review, run:

```powershell
# Validate specific modified files (before @art generates images)
python scripts/validate.py --paths docs/bsc/year-1/mth-121.md --skip-images

# Full strict repository validation (with images & report)
python scripts/validate.py --strict --report

# Regenerate catalog tables and prerequisite DAGs
python scripts/build_catalog.py
python scripts/build_dag.py

# Audit images against manifest and 1600px / WebP rules
python scripts/image_audit.py

# Build MkDocs site in strict mode (zero broken links or warnings)
python -m mkdocs build --strict
```
