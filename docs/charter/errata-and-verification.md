---
title: "Edition v1.1 Verification Matrix, Audit Corrections & Errata Log"
edition: "1.1"
last_verified: "2026-12-29"
---

# Edition v1.1 Verification Matrix, Audit Corrections & Errata Log

**Verification Baseline Date:** `2026-12-29`  
**Canonical Source Audited:** `docs/charter/source/v1.1-nl.md` (with historical reference to `docs/charter/source/v1.0-en.md`)  
**Policy:** Every factual, statutory, arithmetic, and technical claim in the CyberHeaven University (`CHU`) monorepo is classified explicitly as **Primary-Verified**, **Corrected via Audit**, **Secondary-Source Qualified**, or **Unverified / Pending Primary Confirmation**. No unverified figure is presented as primary fact.

---

## 1. Seven Formal Edition v1.1 Audit Corrections (Applied from Draft v1.0 -> v1.1)

The December 29, 2026 Charter audit identified **seven structural corrections** mandatory before filing with NVAO, ABET, or European export/compliance authorities:

| # | Audit Finding in Draft v1.0 | Edition v1.1 Resolution | Enforcement Point in Monorepo |
| :-: | :--- | :--- | :--- |
| **1** | Unqualified citation of "SLSA Level 4" as a monolithic build tier. | Updated to **SLSA `v1.2`** (approved Nov 2025), separating Build Track (`L0–L3`) and Source Track — further refined by **Erratum (b)** below via verbatim verification on `slsa.dev`. | `PRG-211`, `SEC-321`, `CHU-6E5`, Formal Verification Foundry |
| **2** | Pre-Omnibus EU AI Act compliance dates (Aug 2026 / Aug 2027 for high-risk systems). | Updated to **EU Digital Omnibus on AI (`Reg. (EU) 2026/1744`, in force 27 Jul 2026)**: Annex III high-risk deadline **2 Dec 2027**, Annex I deadline **2 Aug 2028**; **Art. 50** transparency active since **2 Aug 2026**, **Art. 50(2)** legacy watermark transition ended **2 Dec 2026** (active). | `GLP-221`, `CHU-6F1`, `CHU-6F6`, `docs/assessment/index.md` |
| **3** | Assumed direct ABET EAC alignment without accounting for the `30 US CH` basic-science floor. | Audited exact **`21-ECTS` dedicated shortfall** (`39` `MTH+STA` ECTS = `19.5 US CH` at `2:1`, or `15–17 ECTS` net after `~4–6 ECTS` embedded physics). Positioned **ABET CAC** as primary fit and engineered an optional **`+16 ECTS` EAC Physics Dual-Track** (`PHY-131/231/331` -> `55 + 5 = 60 ECTS` / `30.0 US CH`). | `docs/programs/eac-track.md`, `docs/institution/accreditation/abet-cac-eac.md`, `docs/bsc/eac/` |
| **4** | Inconsistent US Credit Hour ratios (`1.875:1` / `128 CH` for B.Sc. & `160 CH` for 4+1 vs. `2:1` / `60 CH` for M.Sc.). | Standardized primary conversion across all credentials to **`2:1`** (`us_ch = ects / 2.0`: `120.0` B.Sc., `60.0` M.Sc., `150.0` 4+1), retaining `1.875:1` strictly as a historical footnote. | `scripts/validate.py`, `registry/courses.yaml` |
| **5** | `15+1`-week semester compressing `30 ECTS` (`840 h` at `28 h/ECTS`) into `52.5–56.0 h/wk` (`>1.3 FTE`). | Extended academic calendar to **18–20 week semesters** (`16` teaching + `1` buffer/recovery + `2–3` exam/defense weeks; `~42` active weeks/yr), achieving exact **`40.0 h/wk`** 4-year Dutch WO norm (`42–44 h/wk` peak; `21–28 h/wk` Summer Forges). | `docs/institution/accreditation/oer-draft.md`, `docs/programs/bsc.md` |
| **6** | Two arithmetic errors: B.Sc. unit count stated as `46` (actually `47`) and `4+1` 300-ECTS math claimed `30 ECTS` overlap (which yields `330 ECTS`). | Locked exact **`47` B.Sc. units** (`240 ECTS`, `30/sem`) and verified `4+1` accounting: **`180` excl. B.Sc. + `60` dual Y4 + `60` excl. M.Sc. = `300 distinct ECTS`** (`60 ECTS` savings vs. `360`). | `scripts/validate.py`, `docs/programs/honors-4plus1.md` |
| **7** | Overstated novelty vs. global peers (treating AI agent security and `seL4` as absent elsewhere). | Added explicit, fair peer calibration acknowledging **MIT `6.5660`** (Spring 2026: *CaMeL* AI agent security, Russ Cox supply chain, *FOKS*, Wasm) and **UNSW `COMP9242`** (`seL4` microkernels). Anchored CHU's moat in **Semester-1 system-wide curricular integration**. | `docs/institution/benchmarking.md`, `docs/charter/v1.1-en.md` |

---

## 2. Two Additional Verified Errata Caught During Repository Audit (29 Dec 2026)

Beyond the seven `v1.1` corrections above, our automated verification pass against `docs/charter/source/v1.1-nl.md` caught **two additional defects** that apply uniformly across every document, syllabus, lab, and dossier in `cyberheaven-university/`:

### Erratum (a) — Steady-State Viva Capacity Annual Load (`62.7` vs. `44.8 examiner-hours/year`)

- **What `v1.1-nl.md` stated (Section 8):** At steady state (`800` students = `600 B.Sc. + 200 M.Sc.`; `67` examiners at `11.94:1` ratio), regular vivas cost `1,200 h/semester` (`17.9 h/examiner/semester`) and annual two-examiner Qualifying Gate panels cost `1,800 h/year` (`26.9 h/examiner/year`), summing to *"~44.8 examinator-uur/jaar"*.
- **Exact Mathematical Error:** `17.9 + 26.9 = 44.8` summed only **one** semester of regular course vivas with annual Qualifying Gate hours, omitting the second semester (`+1,200` examiner-hours = `+17.9 h/examiner`).
- **Authoritative Corrected Value:**
  $$\frac{2 \times 1{,}200\text{ h (regular vivas across 2 semesters)} + 1{,}800\text{ h (Qualifying Gate panels)}}{67\text{ examiners}} = \frac{4{,}200}{67} = 62.69 \approx \mathbf{62.7\text{ examiner-hours/year}}$$
- **Operational Impact:** `62.7 examiner-hours/year` equals `~1.57` standard 40-hour work-weeks per examiner annually—fully viable when regular vivas are distributed across Weeks 6, 12, and 18–20 of each 18–20 week semester and Qualifying Gates are phased across **May–June** (first sit) and **September** (retakes). Full scheduling model in [Viva Capacity Model](../assessment/viva-capacity.md).

### Erratum (b) — Canonical SLSA `v1.2` Build Track (`L0–L3`) vs. Source Track (`L1–L4`)

- **What `v1.1-nl.md` stated (Intro, Matrix & Sections 5–6):** Claimed that SLSA `v1.2` (Nov 2025) abolished Level 4 altogether and folded two-party review into `Source L3` with a separate review policy.
- **Verbatim Verification on `slsa.dev` (29 Dec 2026):** Direct inspection of the officially **Approved** SLSA `v1.2` specifications at `https://slsa.dev/spec/v1.2/build-requirements` and `https://slsa.dev/spec/v1.2/source-requirements` establishes that SLSA `v1.2` splits supply-chain assurance into **two independent tracks**:

| SLSA `v1.2` Track | Level | Official Specification Title & Requirement Summary | CHU Applicability |
| :--- | :---: | :--- | :--- |
| **Build Track** *(caps at L3; no Build L4)* | `Build L0` | No guarantees. | Baseline unhardened student prototype only |
| | `Build L1` | Provenance exists (consistent build process, provenance distributed). | `PRG-211` introductory CI labs |
| | `Build L2` | Hosted build platform + authentic provenance. | Standard course CI runners |
| | **`Build L3`** | **Hardened/isolated build platform + unforgeable provenance** (tenant build steps cannot forge output digests or escape control plane). | **Target baseline for Foundry, `SEC-321`, `FRG-421`, `CHU-6E5`** |
| **Source Track** *(retains L4!)* | `Source L1` | **Version controlled:** use VCS generating discrete Source Revisions. | All Year 1 repositories |
| | `Source L2` | **History & Provenance:** preserve change history and generate Source Provenance. | Year 2–4 signed Git provenance |
| | `Source L3` | **Continuous technical controls:** SCS enforces organizational technical controls on Named References. | Protected branch policy gates across CHU repos |
| | **`Source L4`** | **Two-party review:** *"The SCS requires two trusted persons to review all changes to protected branches."* | **Enforced on production Foundry releases, `SEC-321`, `CHU-6E5`, & public-goods repos** |

- **Authoritative CHU Standard:** Always cite **SLSA `v1.2` Build L3** and **Source L3 / Source L4 (Two-party review)** across syllabi, labs, and accreditation dossiers.

---

## 3. Master December 29, 2026 Verification Matrix

| Domain / Claim | Verified Evidence & Anchor Dates (as of `2026-12-29`) | Source Class & Caveats |
| :--- | :--- | :--- |
| **Linux Kernel Rust & Memory Safety** | Linux Kernel Maintainers Summit (Tokyo, Dec 2025) concluded Rust's experimental phase; Miguel Ojeda submitted `rust: conclude the Rust experiment` on **13 Dec 2025** (mainline since `v6.1`). First Linux Rust CVE: **`CVE-2025-68260`** (race condition in `rust_binder`). | Primary (`lwn.net`/kernel mailing list) + Phoronix nuance (Rust not yet compiled by default in all builds). |
| **Production Rust Telemetry (Cloudflare / Android)** | Cloudflare FL2 (Rust/Oxy) consumes `<50%` RAM and `~50%` CPU vs. Nginx/LuaJIT FL1. External Rust coverage (`rustify.rs`) reports Pingora at `35M+ req/s`, `70%` less RAM, `0` memory-safety CVEs. Android `<20%` memory-safety bugs (`223` in 2019 -> `<50` in 2024; `0.2` vs. `1,000` bugs/MLOC) + Pixel 10 Rust DNS parser in baseband. | Mixed: primary Cloudflare blog + **secondary trade press/forums** for Android/Pingora details. |
| **DARPA AIxCC Finals (Aug 2025)** | Revised official DARPA tally: **`54/63`** synthetic bugs found (`86%`), **`43/63`** patched (`68%`), `>54M` LoC analyzed, avg `~45 min` & `~$152/task`; `18` real-world bugs (`6` C, `12` Java; `11` patches). Open-source winners: *Atlantis* (`$4M`, Team Atlanta) & *Buttercup* (`$3M`, Trail of Bits: `28` found, `19` patched, `$181/pt`, `20` CWEs, `>90%` accuracy with non-reasoning LLMs). `$350K` LLM credits donated each by Anthropic, Google, OpenAI (`$50K/team`). | Primary (`darpa.mil` & team blogs); note early press (`77%`/`61%`) used an initial `~70` denominator. |
| **NIST Post-Quantum Standards** | `FIPS 203` (`ML-KEM`), `FIPS 204` (`ML-DSA`), `FIPS 205` (`SLH-DSA`) published **13 Aug 2024**. `HQC` selected **11 Mar 2025** (`NIST IR 8545`). `FIPS 206` (`FN-DSA`/FALCON) is **forthcoming / in development** as of `2026-12-29` (no published IPD draft or final yet). `NIST IR 8547` (**Final, October 2026**, `csrc.nist.gov/pubs/ir/8547/final`) establishes `112-bit` deprecation post-2030 & quantum-vulnerable disallowance post-2035 (`ML-KEM-768` default recommendation is in `FIPS 203` §8). | Primary (`csrc.nist.gov`); **secondary expectation** (`Wikipedia`) for 2027 `HQC` finalization date. |
| **OWASP GenAI/Agentic & MITRE ATLAS** | OWASP Agentic Top 10 (`ASI01–ASI10`): **9 Dec 2025**. OWASP LLM Top 10 2026: **3 Aug 2026** (`Excessive Agency` `#3` on `25%` weighting of `6,639` incidents; `ACS`/`AgBOM` presented 1–2 Sep 2026). **MITRE ATLAS `v2026.12`** (`v6.2.0`, **23 Dec 2026**, 40th release): `17` tactics, `240` techniques, `44` mitigations, `85` case studies, `50` entities, `41` software — superseding the Charter `v1.1` **`v2026.10`** (`v6.1.0`, **28 Oct 2026**: `1` matrix, `16` tactics, `129` techniques, `92` subtechniques, `44` mitigations, `77` case studies, `44` entities) snapshot, which had silently dropped `AML.T0019` and `AML.T0024.002` without revocation flags. | Primary (`genai.owasp.org`, `atlas.mitre.org`, MITRE ATLAS GitHub STIX, CSA). |
| **EU Statutory Stack (`CRA`, `NIS2/Cbw`, `DORA`, `AI Act`, `Dual-Use`, `EUDI`, `EUCC`)** | **CRA `Reg. (EU) 2024/2847`**: `Art. 14` active **11 Sep 2026** (`24h/72h/14d` or `1 mo`; NL `MijnNCSC`); CE + `Art. 24(3)` OSS Steward **11 Dec 2027** (zero NANDO CABs early Nov 2026; RvA pre-accredited BSI NL **3 Nov 2026**); **`Annex VII` (*Content of the Technical Documentation*) primary-source verified on EUR-Lex**. **NL Cbw (NIS2)**: active **15 Aug 2026** (`8,000+` NL entities; `Art. 20` director liability). **DORA `Reg. (EU) 2022/2554`**: active **17 Jan 2025** (initial notice within `4h` from major-incident classification and no later than `24h` from becoming aware under `Del. Reg. (EU) 2025/301` Art. 5(1)(a); `TIBER-EU`). **AI Act Digital Omnibus `Reg. (EU) 2026/1744`**: in force **27 Jul 2026**; Annex III **2 Dec 2027**, Annex I **2 Aug 2028**, `Art. 50` active **2 Aug 2026**, `Art. 50(2)` watermark transition ended **2 Dec 2026**. **Dual-Use `Reg. (EU) 2021/821`**: Annex I replaced by **Commission Delegated Regulation `(EU) 2026/2288`** (OJ L 19 Nov 2026, in force **20 Nov 2026**). **EUDI Wallet `Impl. Reg. (EU) 2026/1731`**: **15 Jul 2026**. **EUCC `Impl. Reg. (EU) 2024/482`**: adopted **31 Jan 2024**, applicable **27 Feb 2025** (`Substantial`/`High` certificates under CSA `Basic`/`Substantial`/`High` tiers). | Primary EU Official Journal / EUR-Lex / ENISA / Dutch statutory records; secondary compliance note (`ecocomply.ai`) on legacy-product CRA Art. 14 scope. |
| **Confidential Computing & GPU-CC** | Intel TDX, AMD SEV-SNP, Nvidia H100/H200/B200/B300 CC commercially available; Confidential Bare Metal (`CBM`) beta at GTC Berlin (**21 Oct 2026**). Nvidia claims up to `98%` throughput (Jul 2026); independent arXiv study (Aug 2026) examines B200+TDX/NVLink overhead. CSA (Nov 2026) reports `SGLang` RCE (inside-out) and `Mior` (`CVE-2026-0462`) / `Skyfall` (`CVE-2026-40671`) (outside-in on SEV-SNP; GPU-CC inheritance undemonstrated). `MIG`/`MPS`/`GPUDirect RDMA` unsupported in documented CC-VMs. | Mixed: vendor blog + independent arXiv + CSA advisory. |
| **Formal Methods, Credentials & Provenance** | **Rocq `9.0.0`** (Coq rename) **12 Mar 2025**; latest on `rocq-prover.org`: **`Rocq 9.3.0`** (**19 Sep 2026**). *VeriContest* (`arXiv:2605.08553v2`, NeurIPS 2026 Evaluations & Datasets Track, `1,006` problems): strongest model (`GPT-5.5`) `pass@1` `97.51%` `nl2code` vs. `57.16%` `SpecGen` vs. `13.82%` `ProofGen` vs. `6.76%` end-to-end (`v1` May 2026, `946` problems: `92.18%`/`48.31%`/`13.95%`/`5.29%`); counter-point *Rust-Prover* (`arXiv:2610.03994v2`, Oct 2026) proved all `1,325` theorems across `1,007` problems using a Lean-4-backed agent pipeline. `CHERIoT` Rust in preview (2026; `~3%` area overhead per CHERIoT project). **W3C VCDM 2.0**: W3C Rec **15 May 2025**. **Open Badges 3.0**: announced 29 May 2024, doc `v1.4.5` **29 Jun 2026**. **C2PA**: `2.2` (May 2025), `2.3` (+ Conformance Program late 2025), `2.5` (provenance != truth). | Primary (`rocq-prover.org`, W3C, 1EdTech, C2PA, arXiv). |
| **Dutch NVAO Accreditation** | Revised Framework effective **1 Apr 2024**; `Uitvoeringsregels 2026` effective **1 Sep 2026**; `LEO ho` portal live **3 Dec 2024** (`15–20 pp` dossier + first `60 EC` + final specimens + language policy + draft `OER`). New institution without ITK requires `verzwaarde TNO` + mandatory 3-year review (`Standards 10 & 11`) + `RIO` registration. | Primary (`nvao.net`); no statutory domestic turnaround guarantee found (only 3–6 mo for foreign transnational filings). |
| **Workforce & Integrity Surveys** | **ISC2 2026** (Dec 2026): `95%` skills gap (`59%` critical/sig.), `63%` staff shortage, `25%` layoffs, `38%` freeze, `28%` expected layoffs, AI/ML `41%`, Cloud `31%`, SecOps `28%`, `51%` junior learning erosion / more AI verification time, `64%` liability for AI errors, `58%` AI social engineering `#1` challenge. **WEF Global Cybersecurity Outlook 2026** (Jan 2026): `94%` AI top change driver, `87%` AI vulns fastest growing, `64%` pre-securing AI (up from `37%`), `65%` supply chain top challenge, `91%` geopolitical strategy shift, `73%` cyber-fraud affected. | Primary industry reports (ISC2, WEF/Accenture). **Secondary/vendor estimate:** Integrity Advocate (`73%` 2024 student AI use, `~40%` proctoring false positives). |

---

## 4. Explicit Registry of Unverified & Secondary-Source Claims

No CHU author, syllabus, or accreditation filing may present any item in the table below as primary-verified without completing the specified verification gate first:

| Item / Domain | Current Status (`2026-12-29`) | Qualification Required in CHU Docs | Action Gate Before Binding Use |
| :--- | :--- | :--- | :--- |
| **EU CRA Annex VII (*Content of the Technical Documentation*)** | **Primary-Source Verified (`2026-12-29`)** via `eur-lex.europa.eu/eli/reg/2024/2847/oj` *(resolved prior draft caveat)* | Cite exact EUR-Lex title (`ANNEX VII: Content of the Technical Documentation`) alongside `ANNEX I–VIII` titles, `Art. 14`, `Art. 24`, and `Art. 71` dates | Legal counsel Phase 0 product-class mapping for *Project Phoenix* / OSS deliverables |
| **ARM CCA (Confidential Compute Architecture) 2026 status** | **Unverified** in available 2026 sources | Flag as *"monitoring item; 2026 production status not primary-verified"* | Verify Arm RMM/CCA hardware availability in Q1 2027 Phase 0 audit |
| **2026 release versions of `Kani`, `TLA+`, `Z3`, `CVC5`, `Bitwuzla`, `IEC 62443`, `ISO 26262`** | **No 2026 primary version check performed** | Cite as established instructional/industrial standards without asserting unverified 2026 minor version numbers | Lock pinned Nix/toolchain lockfile versions during Phase 0 Foundry bring-up |
| **US CIRCIA final rule effective date** | **Unclear / unverified** as of late 2026 | Explicitly note US federal reporting timing remains unconfirmed at Dec 2026 baseline | Track CISA Federal Register publication in `GLP-221` Living Syllabus CI |
| **Official Dutch CAO `H1`/`H2` full-professor pay scales** | **Absent from verified CAO excerpts**; table uses **secondary aggregators** (`academicjobs.com`, recruiter guides) | Label all NL 2026 salary figures explicitly as **secondary aggregator estimates** (`28–32%` employer charges) | Obtain current **CAO Nederlandse Universiteiten** salary tables directly from UNL before binding HR offers |
| **Vendor lab hardware quotes** (`ChipWhisperer`, `10 GHz` scopes, MPW shuttles, non-GPU lab fit-outs, B200/H200 OEM bands) | **Illustrative estimates / secondary pricing guides** (Nvidia publishes no list prices) | Tag all CapEx figures as **illustrative Q4 2026 estimates**, separating Building/MEP (`~$40M–$120M`) | Issue formal RFPs to hardware OEMs, EDA/MPW brokers, and MEP engineers in Phase 0 |
| **Wassenaar 29th Plenary (Dec 2025) "intrusion software" exemptions** | **Unverified** in available verification sources | State explicitly that formal outside export-counsel opinion is mandatory prior to Track E / *Tartarus* commissioning | Retain licensed EU/NL dual-use export counsel in Phase 0 (`Q1 2027`) |
| **Exact tuition of MIT, TU Delft, KU Leuven, UNSW & secondary tuition of CMU/ETH/Saarland/Berkeley/GaTech/NUS** | **Missing or secondary aggregator portals** (`collegedunia.com`, `nbyula.com`, `msingermany.com`, `programs.com`) | Label secondary tuition portals explicitly; leave unverified tuitions blank (*"Not in verified source"*) | Re-verify directly against institutional bursar pages prior to public prospectus |
| **NIST `HQC` 2027 finalization date** | **Secondary expectation** (`Wikipedia` summary; primary 2026 NIST deck lists draft in progress) | Label 2027 as an expected/projected date rather than a binding NIST publication date | Track `csrc.nist.gov` FIPS draft announcements in quarterly Living Syllabus CI |

---

## 5. Verification & Errata Governance Workflow

```mermaid
flowchart TD
    SRC["Source Claims & External Specs<br/>(v1.1-nl.md + EUR-Lex + NIST + slsa.dev + ATLAS)"] --> CHK{"Primary Source<br/>Verified?"}
    CHK -- "Yes (Exact Match)" --> LOCK["Lock in Canonical Registry<br/>& Syllabi (last_verified: 2026-12-29)"]
    CHK -- "Yes (Discrepancy Found)" --> ERR["Log Formal Erratum<br/>(e.g. Viva 62.7 h/yr, SLSA Source L4)"]
    ERR --> PROP["Propagate Across All Docs<br/>& Enforce via scripts/validate.py"]
    CHK -- "Secondary Aggregator" --> QUAL["Retain with Mandatory<br/>Secondary/Illustrative Tag"]
    CHK -- "Unverified" --> GATE["Add to Unverified Registry<br/>& Assign Phase 0 Legal/RFP Gate"]
```
