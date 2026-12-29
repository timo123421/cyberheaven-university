# CyberHeaven University — Release Audit (v1.0.0, Edition v1.1)

Audit date: 2026-12-29. Scope: the public `main` branch of
<https://github.com/timo123421/cyberheaven-university> and the live site
<https://timo123421.github.io/cyberheaven-university/>.

This document is a factual record of what was built, how it was verified, and what is honestly **not**
claimed. Re-run the whole verification yourself with `python scripts/verify_goal.py`.

> **Status in one sentence:** CyberHeaven University is an open-source founding curriculum blueprint and a
> GitHub-native Open Campus platform. It is **not** an accredited university and does **not** award
> state-accredited degrees or official academic credit.

---

## 1. Deliverable-to-file map

| Deliverable | Count | Where |
| :--- | :-: | :--- |
| B.Sc. ASCE course packs (240 ECTS, 30 per semester) | 47 | `docs/bsc/year-{1..4}/` |
| Qualifying Gates I–IV | 4 | `docs/bsc/gates/` |
| Technical electives `ELC-401..412` | 12 | `docs/bsc/electives/` |
| Optional ABET EAC physics (`PHY-131/231/331`, +16 ECTS) | 3 | `docs/bsc/eac/` |
| M.Sc. FCAD units (bridge, 4 core, 36 track, 6 seminar, residency, thesis) | 49 | `docs/msc/{bridge,core,tracks,seminars,capstone}/` |
| **Registered curriculum units** | **115** | `registry/courses.yaml` (1:1 with pages, enforced by `validate.py`) |
| M.Sc. track index pages (A–F) | 6 | `docs/msc/tracks/track-*/index.md` |
| Program pages (B.Sc., M.Sc., 4+1 honors, EAC) | 4 | `docs/programs/` |
| Institution, assessment and charter pages | 18 | `docs/institution/` (12), `docs/assessment/` (3), `docs/charter/` (3) |
| HeavenForge lab pages | 10 | `docs/heavenforge/` |
| Dual Shadow Transcript reference tool | 1 | `tools/shadow-transcript/` |
| Runnable Python labs | 10 | `labs/python/` (tests in `tests/labs/`) |
| Source-only reference stacks (Rust, Lean 4, Rocq, Verus, TLA+, OpenTofu/K8s/Nix) | 5 | `labs/source-only/` |
| Deterministic SVG charts | 6 | `docs/assets/charts/` |
| WebP cover images | 144 | `docs/assets/images/` (39 AI-generated incl. all 33 institution covers + 6 course covers `MTH-111`, `MTH-112`, `MTH-121`, `PRG-111`, `SYS-111`, `SEC-111`; 105 procedural; each listed with its source in `manifest.json`) |
| Brand SVGs (logo, favicon, seal, certificate frame) | 4 | `docs/assets/brand/` |
| Motion films + posters + caption tracks | 4 MP4, 4 posters, 3 `.vtt` | `docs/assets/video/` |
| Open Campus engine (grader, certificates, revocation, encrypted key store) | — | `tools/campus/`, `.github/workflows/campus-*.yml`, `.github/ISSUE_TEMPLATE/` |
| Public per-course assessment data (answer-free exam items) | 115 + index | `docs/campus/data/` |
| Open Campus course pages | 115 + index | `docs/campus/courses/` |
| Encrypted grading keys (AES-256-GCM + scrypt) | 115 bundles | `assessments/keys.enc` |
| Signed revocation list + issued-certificate index | — | `certificates/` |
| IMS Common Cartridge 1.3 package | 115 courses, 903.6 KB | GitHub Release `v1.0.0` (`chu-open-campus.imscc`) |

Constitution invariants (all machine-checked): B.Sc. = 240 ECTS / 47 units / exact discipline buckets
(MTH 25, STA 14, PRG 32, NET 10, SYS 37, SEC 46, AIS 15, GLP 22, FRG 12, ELC 6, PHX 21); M.Sc. = 120 ECTS
per path; 4+1 honors = 180 + 60 + 60 = 300 distinct ECTS; US credit hours = ECTS / 2; no more than 18% volatile
frontier content per course; the two charter errata (viva capacity 62.7 examiner-hours per year; SLSA v1.2
Build L0–L3 and Source L1–L4) are applied everywhere.

## 2. Verification gates

Run from a clean clone of `main` with `python scripts/verify_goal.py` (adds `validate_assessments.py`
automatically when the private packs are present).

| Gate | Command | Result |
| :--- | :--- | :--- |
| Registry, DAG, 115 pages, hygiene | `python scripts/validate.py --strict` | exit 0 (0 registry / 0 DAG / 0 hygiene / 115 pages, 0 errors) |
| Images | `python scripts/image_audit.py` | exit 0 (144 rasters referenced and in manifest, 6 SVG charts valid) |
| Navigation | `python scripts/check_nav.py` | exit 0 (172 nav entries, 0 missing, 0 duplicate, 0 dead; 115 generated campus pages audited) |
| Tests | `python -m pytest -q labs tests` | 52 passed on the private branch (51 passed, 1 skipped on public `main`, where the private packs are absent) |
| Cartridge | `python scripts/export_imscc.py --check` | exit 0 (115 courses, valid ZIP / manifest / QTI XML, 0 exam leaks) |
| Public export privacy | `python scripts/check_public_export.py --git-tracked` | exit 0 (0 forbidden paths, 0 secrets, 0 personal or local-path leaks, 0 matches against the private source inventory, 0 exam-key leaks) |
| Site build | `python -m mkdocs build --strict` | exit 0 (0 warnings) |
| Assessment packs (private branch only) | `python scripts/validate_assessments.py` | exit 0 across 115 YAML packs: 1,150 practice and 2,300 exam items, 586 numeric problems each independently re-solved, answer-position balance and anti-cueing caps enforced |

Assessment quality controls enforced mechanically: 10 practice MCQs and 20 exam items per unit, pass mark 70%,
the correct option is the longest option in at most 4 of 10 practice and 6 exam MCQs (and the shortest in at
most 12), no throwaway distractors, no example numbers that reveal a graded answer, and no `answer` or
`tolerance` field in any public JSON.

### Exhaustive Forensic Content & Primary-Source Audit (`2026-12-29`)

Following the v1.0.0 launch, a full-corpus forensic audit (`FORENSIC_MISTAKES_AND_SOURCES_LEDGER.md` /
`docs/verification/forensic-audit.md`) verified all `115` curriculum syllabi, `56` institutional/program/lab/campus
pages, `115` YAML assessment packs (`3,450` items + `115` 5-phase assignments), `10` Python labs, `5` source-only
reference stacks, `6` quantitative models, `1,385` bibliography entries, `44` IETF RFCs, `8` CVEs, `28` explicit
CrossRef DOIs (`+ 275` queries), `49` unique deduplicated verified arXiv preprints, `19` GitHub repositories, and
`335` external URLs against primary standards and statutory texts:

| Category | Prefix | Fixes Logged | Summary of Primary-Source Remediations |
| :--- | :-: | :-: | :--- |
| Bibliography & Identifiers | `[BIB]` | **116** | Corrected DOIs, arXiv IDs, dead/stale URLs, author/year/publisher metadata, and RFC/CVE annotations |
| Primary Standards & Statutes | `[STD]` | **229** | Aligned DORA RTS `Del. Reg. (EU) 2025/301` `Art. 5(1)(a)` (`4h`/`24h`), SLSA v1.2 Build `L0–L3` vs. Source `L1–L4`, EU CRA (`Reg. 2024/2847`) `Annex VII`/`Art. 14`/`Art. 24`, Digital Omnibus (`Reg. 2026/1744`), Dual-Use (`Del. Reg. 2026/2288`), NIST `FIPS 203/206` & `IR 8547 Final`, Rocq `9.3.0`, OWASP `2026`, MITRE ATLAS `v2026.12`, VeriContest v2 / Rust-Prover / CaMeL, and seL4 `ExecSpec` |
| Mathematics & Derivations | `[MATH]` | **34** | Verified Viva Q&A derivations, syllabus equations, and numeric exam alignment/precision margins |
| Assessments & Rendering | `[EXAM]` | **40** | Fixed practice/exam MCQ explanations, distractors, anti-cueing option diversity, and inline LaTeX delimiters |
| Code, Labs & Diagrams | `[CODE]` | **10** | Verified Lean 4, Rocq `9.3.0`, TLA+, runnable Python labs, models, Mermaid diagrams, and UI templates |
| **Total** | **All** | **429** | Full itemized record published in `docs/verification/forensic-audit.md` (with zero graded exam keys or tolerances disclosed) |

## 3. Live deployment evidence

- Repository: <https://github.com/timo123421/cyberheaven-university> (public; Discussions on; Pages build type "workflow").
- Site: <https://timo123421.github.io/cyberheaven-university/> (home, `/programs/bsc/`, `/campus/courses/mth-121/`, `/campus/verify/`, `/campus/issuer-key.json` all return HTTP 200).
- Release: <https://github.com/timo123421/cyberheaven-university/releases/tag/v1.0.0> (IMS Common Cartridge 1.3).
- Public history starts from a single root commit ("CyberHeaven University v1.0 — public release"). The private
  working branch, research notes, source assessment packs and source inventories were never pushed.
- Pages runs: `52456575317` (initial release, success) and `52457633701` (after the revocation-workflow fix, success).

### Live end-to-end self-test (course `MTH-121`, learner "CHU Self-Test")

| Step | Evidence | Outcome |
| :--- | :--- | :--- |
| Failing exam | issue `#1` | 0 / 20, not passed, issue closed by the bot |
| Passing exam | issue `#2` | 20 / 20, passed, issue closed by the bot |
| Assignment, first attempt | issue `#3` | rejected: a PowerShell UTF-8 byte-order mark in the *test* issue body hid the first form heading (test artifact; real issue forms do not emit one) |
| Assignment, BOM-free retry | issue `#4` | accepted (1,446 prose words, all five phase headings); certificate `chu-2026-mth-121-timo123421-ebf40aef` issued and committed |
| Verification before revocation | Node 20 + `docs/javascripts/verify.js` against live GitHub files and the live issuer key | `{"valid":true,"signatureValid":true,"statusListSignatureValid":true,"revoked":false,"errors":[]}` |
| Revocation | `campus-revoke.yml`: runs `52457244084` and `52457413992` failed (missing `qrcode` install, fixed in commit `d50db51`); run `52457644747` succeeded | status-list bit 0 set to 1 and re-signed |
| Verification after revocation | same verifier | `{"valid":false,"signatureValid":true,"statusListSignatureValid":true,"revoked":true,"errors":["Credential REVOKED at BitstringStatusList index 0 (bit=1)"]}` |
| Cleanup | fixture repository `timo123421/chu-selftest-mth121-temp` | archived (the token lacks `delete_repo`); safe to delete manually |

Operational note: `raw.githubusercontent.com` is CDN-cached, so a new revocation can take about 5 minutes to appear
there (it is visible immediately through the GitHub Contents API). This is documented in `docs/campus/faq.md` and
`docs/campus/verify.md`. The test learner's record and the revoked demo certificate remain in the public repository.

An independent browser check of the live site found 0 console errors and 0 broken image requests, and the
verifier page rendered the revoked certificate as "REVOKED — Credential Invalidated on Status List".

## 4. Research library integration

A private research library of 770 unique books, papers and standards was inventoried on the maintainer's
private branch only. 238 of the 238 mapped, downloadable sources were turned into original paraphrased
notes and audited clean; 1 file could not be fetched because the storage API returned an authorization error
(skipped without any workaround); 3 scanned PDFs have no text layer and are only noted. **No source file,
file identifier, link or private note is present in the public repository**, and `check_public_export.py`
fails the build if any inventory identifier appears. Curriculum pages cite sources in the usual bibliographic form
and redistribute no copyrighted material.

## 5. Honest disclosures

1. **Not accredited.** Certificates are "Certificate of Completion — CyberHeaven University Open Curriculum" and are
   not academic degrees or official credit. NVAO, ABET, OER and procurement documents are **draft templates**.
2. **Open-book online assessments.** Exams are unproctored and open-book; they do not replicate the Tier 0
   air-gapped conditions described for a future accredited program.
3. **Films are programmatic.** The four motion films are rendered by Python scripts from CHU architectural artwork,
   with neural-voice narration, a synthesized ambient score and WebVTT captions. They are **not** live-action
   footage and **not** generative AI video.
4. **Covers.** 39 of 144 covers are AI-generated and 105 are procedural; every image records its source.
5. **Reference stacks are uncompiled.** The Rust, Lean 4, Rocq 9.3.0, Verus, TLA+ and OpenTofu / Kubernetes / Nix
   sources are reference material and are not compiled or deployed by the verification gates.
6. **Cartridge not import-tested.** The IMS Common Cartridge is structurally validated by `--check` but has not yet
   been imported into Moodle or Canvas.
7. **Offensive topics** (`SEC-211`, `SEC-311`, `SEC-421`, `ELC-402`, `ELC-410`, Track E) are conceptual, defender-framed
   and confined to isolated synthetic lab targets; no weaponized exploit or malware code is included.
8. **Key custody.** The certificate-signing key and the answer-key passphrase live only in GitHub Actions Secrets and
   in an external local backup outside the Git repository. Rotate both if either is ever exposed.
