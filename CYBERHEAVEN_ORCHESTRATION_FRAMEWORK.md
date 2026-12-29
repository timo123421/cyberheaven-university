# CyberHeaven University (CHU) — Master Multi-Agent Orchestration Framework (`v1.1`)
## Building the World's Best Cybersecurity & IT University with Google Antigravity (`Gemini 4 Carbon`, `Gemini 4 Neon`, `Orchestrator`, `/teamwork`, `/swarm`, `/boost`, `/run-workflow` & `/goal`)

**Document Version:** `v1.1` *(Synchronized with **Editie v1.1** Founding Charter & Blueprint, verified as of `2026-12-29`)*  
**Target Institution:** CyberHeaven University (`CHU`, Netherlands/EU reference jurisdiction) — **B.Sc. ASCE (`240 ECTS` / `47 units` / `120 US CH` at 2:1)**, **M.Sc. FCAD (`120 ECTS` / `60 US CH`)**, and **5-Year Integrated Honors Fast-Track (`300 distinct ECTS` / `150 US CH` at 2:1)**  
**Target Timeline:** Phase 0–1 Launch **Fall 2027** (`max. 80 B.Sc. + 40 M.Sc.`, *Joint Degree fallback if NVAO `verzwaarde TNO` extends past Q3 2027*) | First M.Sc. Graduation **Summer 2029** | First B.Sc. Graduation **Summer 2031**  
**Primary Objective:** Drive Google Antigravity multi-agent teams to convert the **v1.1 Founding Charter** into a **complete, mathematically verified, legally compliant, SLSA v1.2-attested, infrastructure-as-code-backed, and open-source university monorepo (`cyberheaven-university/`)**.

> [!IMPORTANT]
> **What Changed from `v1.0` → `v1.1`:** This edition absorbs **all seven formal audit corrections** from `Editie v1.1` (plus **two additional catches** surfaced by our automated verification: SLSA v1.2 Source Track L3 vs. L4 ambiguity check, and the 800-student viva annual total `62.7 h` vs. `44.8 h`!). Every course code (`FRG-251/351`, `CHU-501..504`, `CHU-6A1..6F6`, `CHU-701/702`), calendar (`18–20 wk` semesters), faculty mix (`35/30/20/15`), CapEx (`USD 20.6M` launch / `USD 39.1M–39.3M` full scale excl. building/MEP), Shadow Transcript (`ELM/EDC` + `Open Badges 3.0 / CLR 2.0` on `W3C VCDM 2.0`), and EU/NL law (`CRA`, `Cbw/NIS2`, `DORA`, `AI Act Digital Omnibus (EU) 2026/1744`, `EU 2021/821` Dual-Use) has been unified below. Never mix `v1.0` codes into `v1.1` builds.

---

## Table of Contents

1. [Executive Five-Layer Orchestration Stack](#1-executive-five-layer-orchestration-stack)
2. [Antigravity Model & Primitive Specification (`Carbon`, `Neon`, `Helium`, `Hydrogen`, `Orchestrator`)](#2-antigravity-model--primitive-specification)
3. [Edition `v1.1` Delta Audit, Verification Matrix & Extra Catches](#3-edition-v11-delta-audit-verification-matrix--extra-catches)
4. [The "CHU-Factory" Multi-Agent Organization (Teams, Swarms, Governance & Model Pinning)](#4-the-chu-factory-multi-agent-organization)
5. [Target Monorepo Layout & Exclusive File-Ownership Map](#5-target-monorepo-layout--exclusive-file-ownership-map)
6. [Deployable Antigravity Config Blueprints (Rules, Hooks, Agents, Skills & Workflows)](#6-deployable-antigravity-config-blueprints)
7. [Phase-by-Phase Execution Playbook (Copy-Paste Prompts for Phases 0–6)](#7-phase-by-phase-execution-playbook)
8. [Quality Gates, Adversarial Verification, Anti-LLM Viva Engine & Dual-Use/Export Safety](#8-quality-gates-adversarial-verification--safety)
9. [Context Hygiene, Token/Quota Governance & Plan-Aware Operations](#9-context-hygiene-tokenquota-governance--plan-aware-operations)
10. [18% Living Syllabus CI, 2027–2031 Institutional Sync & Master KPI Dashboard](#10-18-living-syllabus-ci-20272031-sync--kpis)
11. [Appendix A — Complete `v1.1` Master Course & Asset Registry (47 B.Sc. Units, M.Sc. Core, Tracks A–F, 4+1)](#appendix-a--complete-v11-master-course--asset-registry)
12. [Appendix B — `v1.0` → `v1.1` Renumbering Crosswalk & Critical Legal/Spec Checklist](#appendix-b--v10--v11-renumbering-crosswalk--checklist)

---

## 1. Executive Five-Layer Orchestration Stack

Building CyberHeaven University (`v1.1`) requires simultaneously producing **47 B.Sc. units** (`240 ECTS`), **120 ECTS M.Sc.** across **6 tracks (`A`–`F`)**, **4+1 300-ECTS mapping**, **optional `+16 ECTS` ABET EAC physics dual-track**, **8 HeavenForge labs** (`USD 20.6M` launch / `USD 39.1M–39.3M` full scale fit-out), **`Tartarus-Lite` & `Aegis Commons` IaC/SOC**, **dual `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` Shadow Transcript**, **Dutch `NVAO verzwaarde TNO` (`LEO ho` / `RIO` / `OER`) & `EU 2021/821` Dual-Use export dossiers**, and **4 open-source public-goods repositories**.

```mermaid
flowchart TB
    subgraph L1["Layer 1: Autonomy & Verification Gate (/goal + Stop Hook)"]
        G["/goal Objective + .agents/hooks.json -> verify_chu_goal.py"]
    end

    subgraph L2["Layer 2: Multi-Day Program Governance (/teamwork)"]
        SEN["Sentinel (Carbon High - Scope, Approvals, Final Gate)"]
        PO["Project Orchestrator (Carbon High - Fresh Successor per Milestone)"]
        SUA["Success Auditor (Carbon High - End-to-End Release Verification)"]
        SEN --> PO
        SEN --> SUA
    end

    subgraph L3["Layer 3: Dynamic Session Pairing (Orchestrator Mode)"]
        PLAN["Planner: Gemini 4 Carbon (High) or Neon (High/Extra)"]
        EXEC["Executor: Gemini 4 Helium (High) or Hydrogen Fallback"]
        PLAN <-->|"Plan -> Edit/Build/Test -> Re-plan on 2x Friction"| EXEC
    end

    subgraph L4["Layer 4: Parallel Breadth (/swarm + Shared Board + Git Worktrees)"]
        W1["Named Workers in branch/share Worktrees (Strict Disjoint Paths)"]
        VER["Independent @verifier per 2-4 Workers (Read-Only inherit)"]
        BRD["Shared Message Board (@mentions, Zero Private Silos)"]
        W1 <--> BRD
        VER <--> BRD
    end

    subgraph L5["Layer 5: Deep Escalation & Continuous CI"]
        BST["/boost (Hard Proofs, CT Crypto, CRS, TLA+, Dual VC Verifier)"]
        WF["/run-workflow (Bounded Python Fan-Out Audits + Taxonomy Drift)"]
        SCH["Scheduled Tasks / /schedule (Quarterly 18% Living Syllabus CI)"]
    end

    G --> L2
    PO --> L3
    PO --> L4
    L4 --> L5
    L4 -->|"Critic -> Challenger -> Auditor"| PO
```

### Core Architectural Rule

> **Separate *judgment*, *breadth*, *depth*, and *verification*:**
> - **Gemini 4 Carbon (`High` / `Medium`)** holds deepest formal, cryptographic, statistical, legal (`CRA`/`Cbw`/`DORA`/`AI Act Omnibus`/`EU 2021/821`/`NVAO`), and adversarial judgment.
> - **Gemini 4 Neon (`High` / `Extra` `xhigh`)** leads Orchestrator engineering turns, Rust/C/SystemVerilog/Terraform/K8s/Wasm/Mini-CRS builds, `xhigh` verifier gates, and viva/portal engineering.
> - **Gemini 4 Helium (`High`)** (or **Hydrogen** fallback) drives fast edits, JSON/YAML/ELM schema normalization, link/taxonomic drift checks, and test runs.
> - **No author grades itself.** Every worktree passes `@verifier` (in `/swarm`) or `Critic` → `Challenger` → `Auditor` (in `/teamwork`), deterministically enforced by `.agents/hooks.json`.

---

## 2. Antigravity Model & Primitive Specification

*(Verified against `antigravity.google/docs/models.md`, `swarm.md`, `teamwork.md`, `commands/goal.md`, `hooks.md`, `dynamic-workflows.md`, `plans.md`, and `workspace.md` on `2026-12-29`.)*

### 2.1 Gemini 4 Model Matrix

| Model | Effort Levels & CLI Flags | Context Window | Primary CHU Role | Plan Availability |
| :--- | :--- | :--- | :--- | :--- |
| **Gemini 4 Carbon** | `Low`, `Medium` *(default)*, `High` *(no `Extra`/`xhigh`)* | Frontier long-horizon | **Chief Scientist, Legal Architect & Proof Lead:** `MTH`/`STA`, `Rocq 9.3`/`Lean 4`/`Verus`, `PQC`/`PETs`, `NVAO`/`ABET`/`EU AI Act Omnibus`/`EU 2021/821`, `Track B/D/E/F`, `Critic`/`Challenger`/`Success Auditor` | Paid Google AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Gemini Enterprise |
| **Gemini 4 Neon** | `Low`, `Medium`, `High` *(default)*, `Extra` (`--model gemini-4-neon-xhigh`, `--effort xhigh`) | Up to `512K` tokens | **Default Orchestrator Planner & Principal Builder:** Rust/`unsafe` FFI, `CHERIoT`, `wasmtime`, `eBPF`, `SLSA v1.2` Nix foundry, `Mini-CRS`, `Tartarus` IaC, `Open Badges 3.0 / ELM` CLI, `HeavenCommons` portal, `xhigh` verifiers | Paid Google AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Gemini Enterprise |
| **Gemini 4 Helium** | `Low`, `Medium`, `High` *(default)*, `Extra` (`--model gemini-helium-xhigh`) | Up to `512K` tokens | **Default Orchestrator Executor & Rapid Worker:** File writes, JSON/ELM/OB3 schema checks, `MITRE ATLAS` STIX diff sweeps, LaTeX/table fixes, link verification | All plans |
| **Gemini 4 Hydrogen** | `Low`, `Medium`, `High`, `Extra` (`xhigh`) | Fast-tier | **Fallback Executor:** Automatic Orchestrator executor fallback when Helium is unavailable in a region/plan | All plans |
| **Orchestrator** *(hybrid mode)* | App: `Settings > Models & Usage > Orchestrator Settings`; CLI: `/model` | Dual-model single turn | **Connected multi-file execution:** Planner explores read-only & sets re-plan triggers; Executor edits/builds/tests; control returns to Planner after 2× verification failures | Paid Google AI Pro†, AI Ultra, Team Standard/Premium, Workspace PAYG, Gemini Enterprise‡ |

*†Paid Google AI Pro (or eligible premium-device trial). ‡On Gemini Enterprise, GCP PAYG, ADC, Gemini Team plans, and Workspace PAYG, custom Orchestrator selection requires local **App `v2.40.0+`** / **CLI `v1.5.28+`** (not hosted Remote Agents). `Gemini Helium` regional support covers `global` and `us` on App `v2.41.1+` / CLI `v1.5.32+`.*

### 2.2 Orchestrator Presets & Primitive Routing

- **Preset A — `Academic, Proof & Legal Preset`:** Planner = **Carbon (`High`)** | Executor = **Helium (`High`)** *(fallback: Hydrogen `High`)*.
- **Preset B — `Systems, Lab & Range Preset`:** Planner = **Neon (`High` / `Extra`)** | Executor = **Helium (`High`)** *(or `Neon (Low)` — never pair `Neon` at identical effort on both slots, or hand-off is bypassed!)*.
- **Reserve `Extra` (`xhigh`)** strictly for: `MTH-121` Broken-Glass cryptanalysis, `PRG-221`/`Track D` stubborn proofs, `SEC-221`/`Track B` constant-time checks, `AIS-311`/`Track A` CRS security, `Track E` containment audits, and final release auditing.

| Primitive | Best CHU Use Case | Isolation / Coordination | Horizon |
| :--- | :--- | :--- | :--- |
| **Single Thread** | Single syllabus edit or JSON patch | 1 chat | Seconds–min |
| **`Orchestrator`** | One course pack, one CLI tool, validator suite | Planner ↔ Executor inside 1 turn | Min–hours |
| **Custom Subagents** | Focused citation, legal, or `/browser` portal checks | Isolated context → parent report | Seconds–min |
| **`/boost`** | One deep, tangled problem (proof, CT crypto, CRS, BFT, Dual VC) | Adversarial try → challenge → re-test | Min–hours |
| **`/swarm`** | Parallel slices (B.Sc. year, Tracks A–F, 8 labs, 4 public goods) | Shared board + `@verifier` + `branch`/`share` worktrees | Min–hours |
| **`/teamwork`** | Multi-milestone build (`~/teamwork_projects/cyberheaven-university/`) | `Sentinel` → `Project Orchestrator` → `Critic`/`Challenger`/`Auditor` → `Success Auditor` | Hours–days |
| **`/run-workflow`** | 47-unit + 36-track audits, `MITRE ATLAS` STIX drift CI, 18% refresh | Python `phase`/`parallel`/`pipeline`/`with_budget` + JSON schemas | Min–hours |
| **`/goal`** | Autonomous overnight execution to strict exit-0 evidence | `Stop` hook blocks premature exit until checks pass | Variable |

---

## 3. Edition `v1.1` Delta Audit, Verification Matrix & Extra Catches

### 3.1 Exact Verified Arithmetic of `Editie v1.1`

| Audit Check | Python-Verified Result | Status | Framework Action |
| :--- | :--- | :---: | :--- |
| **B.Sc. ASCE Total & Units** | `S1–S7` = `6` units × `30 ECTS`, `S8` = `5` units × `30 ECTS` → **`240 ECTS` across `47` units** (`MTH 25, STA 14, PRG 32, NET 10, SYS 37, SEC 46, AIS 15, GLP 22, FRG 12, ELC 6, PHX 21`) | ✅ Exact | Lock in `curriculum/schema/program.json` |
| **M.Sc. FCAD Total** | `4×5 (20) Core + 6×5 (30) Track + 4×5 (20) Cross-Track + 20 Residency + 30 Thesis` = **`120 ECTS` (`60.0 US CH`, exact `2:1`)** | ✅ Exact | Enforce `30 ECTS/track` (`CHU-6A1..6F6`) + `>= 1` seminar outside own track |
| **4+1 Integrated Honors** | `180` excl. B.Sc. (Y1–Y3) + `60` dual Y4 + `60` excl. M.Sc. (Y5) = **`300 distinct ECTS`** (`150 US CH` at 2:1; exact `60 ECTS` savings vs. `360`; `Gate II >= 85%`) | ✅ Exact | Build exact Y4 dual-credit mapping table (`charter/honors-4plus1-map.md`) |
| **US CH Conversion Policy** | Standardize **`2:1`** (`B.Sc. = 120.0 CH`, `M.Sc. = 60.0 CH`, `4+1 = 150.0 CH`), retaining `v1.0` `1.875:1` (`128 CH` / `160 CH`) only as annotated appendix note | ✅ Resolved | Enforce `us_ch = ects / 2.0` in `validate_curriculum.py` |
| **Calendar & Workload** | Shift from `15+1 wk` (`52.5–56.0 h/wk`, unsustainable) → **`18–20 wk` semesters** (`16` teach + `1` recovery + `2–3` exam/defense ≈ `42` active wks/yr → **`40.0 h/wk` avg**, `42–44 h/wk` peak; Summer Forges `6–8 wks`, `21–28 h/wk`) | ✅ Resolved | Encode exact calendar weeks inside `ops/academic-calendar-2027-2031.json` |
| **ABET EAC Physics Gap** | `39` dedicated `MTH+STA ECTS` = `19.5 US CH` (2:1) → **`21 ECTS` shortfall** (`15–17 ECTS` w/ 4–6 embedded physics). Solution: optional **`+16 ECTS` EAC Dual-Track** (`55` dedicated + `5` embedded = `60 ECTS` / `30 US CH`) | ✅ Resolved | Build `curriculum/bsc/eac-physics-track/` (`256 ECTS` opt-in dual degree path!) |
| **CapEx (USD, Q4 2026)** | Launch fleet (`200–400` students): **`USD 20.6M`**. Full scale (`800–1,200` students): **`USD 39.14M`** (`1.9×`) vs. rounded row sum **`USD 39.3M`**. *Excludes building/land/cleanroom-MEP (`~USD 40M–120M` extra).* | ✅ Verified | Reconcile exact rounding + keep building/MEP as separate line item in `governance/finance/` |
| **AWS H100 Break-Even** | `p5.48xlarge` (`$55.04/h × 24 × 365 = USD 482,150/yr`). Own 8× HGX H100 (`~USD 285K` median OEM) = **`215.8 days (~7.1 mo)`** pure CapEx break-even vs. on-demand (longer vs. neo-cloud `$1.88–$3.99/GPU-h` + power/cooling/ops) | ✅ Exact | Model full TCO (power, cooling, colo, staffing, H100 resale, B200 cloud burst) in `governance/finance/gpu-tco-model.py` |

### 3.2 Two Extra Catches Found During This `v1.1` Verification Pass

> [!WARNING]
> **Catch #1 — Viva Capacity Annual Total (`62.7 h` vs. `44.8 h` in `v1.1` text):**  
> - Regular vivas: `800 students × 3 vivas/sem × 0.5 h = 1,200 h/semester` → `17.9 h/examiner/semester` across `67` staff (`11.94:1` ratio).  
> - Qualifying Gate panels: `600 B.Sc. × 1.5 h × 2 examiners = 1,800 h/year` → `26.9 h/examiner/year`.  
> - **Arithmetic catch:** `17.9 + 26.9 = 44.8 h` counts **only ONE semester** of regular vivas! Over a full **2-semester academic year**, total load is **`(2 × 1,200 + 1,800) / 67 = 4,200 / 67 = 62.7 examiner-hours/year`** (still very manageable—`~1.5` work-weeks/yr per examiner—once Gates are spread across May–June & Sept!). Update `ops/viva-capacity-model.md` accordingly.

> [!WARNING]
> **Catch #2 — SLSA `v1.2` Source Track L3 vs. L4 Verification:**  
> Live search against `slsa.dev` on `2026-12-29` still surfaces `Source L4` ("Two-Party Review") terminology on public summaries alongside `v1.2` Source Track L3 (continuous technical controls) and Build Track L3 (hardened isolated build platform). **Action for Phase 0 (`@accred-legal` / `@rust-formal`):** Fetch `https://slsa.dev/spec/v1.2/source-requirements` verbatim before locking wording inside `SEC-321`, `PRG-211`, `CHU-6E5`, and the Formal Verification Foundry spec, and document the exact v1.2 level table without guessing.

### 3.3 Live-Verified Late-2026 Regulatory & Technical Anchor Dates

| Domain / Statute | Key Verified Date / Fact (`2026-12-29`) | CHU Impact Module(s) |
| :--- | :--- | :--- |
| **EU Digital Omnibus on AI (`Reg. (EU) 2026/1744`)** | Entered into force **27 Jul 2026**. Shifts high-risk deadlines to **2 Dec 2027 (Annex III: education, critical infra)** and **2 Aug 2028 (Annex I: safety components)**. **Art. 50** transparency unchanged (**2 Aug 2026**); **Art. 50(2)** legacy watermark transition ended **2 Dec 2026** (now active!). **Art. 5** bans emotion recognition in education. | `GLP-221`, `GLP-321`, `GLP-411`, `CHU-6F6`, AI viva pre-screening |
| **EU Cyber Resilience Act (`Reg. (EU) 2024/2847`)** | **Art. 14** reporting (`24h/72h/14d` or `1 mo`) live **11 Sep 2026** via ENISA SRP (`NL: MijnNCSC`). Full **CE compliance & Art. 24(3) OSS Steward obligations**: **11 Dec 2027**. *Verify Annex VII + NANDO notified-body list quarterly (RvA pre-accredited BSI NL Nov 3, 2026).* | `GLP-221`, `SEC-321`, `SEC-312`, `Gate III`, `FRG-421` |
| **NL `Cyberbeveiligingswet` (Cbw / NIS2)** | Entered into force **15 Aug 2026** (8,000+ NL entities, NCSC registration, supply-chain duty of care, 24h/72h reporting, **Art. 20 management liability**). | `GLP-221`, `GLP-421`, `Aegis Commons`, `CHU-6F1` |
| **DORA (`Reg. (EU) 2022/2554`)** | Live since **17 Jan 2025** (`4h` major incident reporting, `TIBER-EU` TLPT, ICT third-party concentration risk). | `GLP-221`, `SEC-312`, `SEC-411`, `CHU-6F1` |
| **EU Dual-Use (`Reg. (EU) 2021/821`)** | **Annex I fully replaced 20 Nov 2026**. Governs ITT (Intangible Technology Transfers) to non-EU researchers; requires formal **Internal Compliance Programme (ICP)** + outside export-counsel review on Wassenaar "intrusion software" exemptions! | `GLP-321`, `CHU-504`, `CHU-6E6`, `HeavenForge`, **Ethics & Export Committee** |
| **EUDI Wallet (`Impl. Reg. (EU) 2026/1731`)** | Adopted **15 Jul 2026** (SD-JWT VC / ISO mdoc core; W3C VCDM educational attestation alignment noted in recitals, not yet QEAA). Drives **dual issuance**: `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` (`W3C VCDM 2.0` Rec, 15 May 2025, `BitstringStatusListEntry`). | `Shadow Transcript`, `transcript/shadow-ledger/` |
| **Dutch `NVAO` / `LEO ho` / `RIO`** | Framework effective **1 Apr 2024**; `Uitvoeringsregels 2026` effective **1 Sep 2026**. Digital filing via `LEO ho` (`15–20 pp` dossier + first `60 EC`, final work, language policy, draft `OER`). New institution = **`verzwaarde TNO` + mandatory 3-year review (Standards 10 & 11)** + `RIO` registration. *(No fixed statutory domestic turnaround → keep Joint Degree fallback!)* | `accreditation/nvao/`, Phase 0–5 roadmap |
| **Linux Kernel Rust / DARPA AIxCC / PQC / ATLAS / OWASP / Rocq / C2PA** | Linux Rust ended experimental **Dec 2025** (`CVE-2025-68260` race in `rust_binder`); AIxCC (`54/63`, `43` patched, `18` real: 6C/12J, 11 patches, `~45 min`, `~$152/task`, `Atlantis` $4M / `Buttercup` $3M); `FIPS 203/204/205` (13 Aug 2024), `HQC` (11 Mar 2025, `NIST IR 8545`), `FN-DSA / FIPS 206` draft, `NIST IR 8547` (112-bit post-2030, quantum-vuln post-2035); `OWASP Agentic Top 10` (9 Dec 2025), `LLM Top 10 2026` (3 Aug 2026 + `ACS`/`AgBOM`); `MITRE ATLAS v2026.10` (28 Oct 2026, `16/129/92/44/77/44`; silently removed `AML.T0019` & `AML.T0024.002` — motivates CI drift check!); `Rocq 9.3.0`; `C2PA 2.2/2.3/2.5` (provenance ≠ truth!); `VeriContest` (May 2026: GPT-5.5 pass@1 `92.18%` CodeGen vs `48.31%` SpecGen vs `13.95%` ProofGen). | Global syllabus & 18% CI baseline |

> **Unverified Secondary Claims Flag (Must Verify in Phase 0/5):** Do NOT blindly cite unverified figures without primary source tags: `CRA Annex VII` exact checklist, `ARM CCA` 2026 status, `2026` release versions of `Kani`/`TLA+`/`Z3`/`CVC5`/`Bitwuzla`/`IEC 62443`/`ISO 26262`, `US CIRCIA` final rule date, official NL `CAO` H1/H2 professor scales (currently secondary aggregators), vendor quotes for `ChipWhisperer`/10 GHz scopes/MPW shuttles, and exact `MIT`/`TU Delft`/`KU Leuven`/`UNSW` tuition figures.

---

## 4. The "CHU-Factory" Multi-Agent Organization

### 4.1 Five CHU Governance Bodies Mapped to Agent Supervision

| CHU Real-World Governance Body | Mirror Role in Antigravity Factory | Binding Authority |
| :--- | :--- | :--- |
| **Board of Trustees** | Human Operator (User) | Final funding, Fall 2027 Joint Degree fallback decision, release sign-off |
| **Academic Senate** | `sentinel` + `project-orchestrator` (`Carbon High`) | Approves Gates I–IV, `OER`, `18%` Living Syllabus ceiling, `300 ECTS` 4+1 mapping |
| **Adversarial Advisory Board** | `critic` + `challenger` + `verifier-*` (`Neon xhigh` / `Carbon High`) | Attacks lab realism, `Tartarus` scenarios, AI/CRS benchmarks, `Track A–F` rigor |
| **Ethics & Dual-Use Export Compliance Committee** | `export-ethics-auditor` (`Carbon High`, **binding veto!**) | Vetoes uncontained offensive code, `EU 2021/821` Annex I / ITT gaps, `AI Act Art. 5` violations |
| **Student Co-Governance** | `workload-ux-auditor` (`Neon High` + `/browser`) | Audits `42–44 h/wk` cap, humane viva/SOC schedules, `HeavenCommons` portal usability |

### 4.2 Team Topology & Model Pinning Roster

| Handle | Layer | Pinned Model & Effort | Workspace | Exclusive Write Scope | Primary Deliverables (`v1.1`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`sentinel`** | `/teamwork` | `Gemini 4 Carbon (High)` | `inherit` | `teamwork_projects/cyberheaven-university/` | Phase 1 scoping, milestone gates, spawns `success-auditor` |
| **`project-orchestrator`** | `/teamwork` | `Gemini 4 Carbon (High)` | `inherit` | `project_plan.md`, `progress.md` | Milestone dispatch; swaps fresh successor every milestone |
| **`@charter-editor`** | `/swarm` (T0) | `Gemini 4 Carbon (High)` | `branch` | `charter/`, `curriculum/schema/` | `v1.1-master-charter.md`, `credit-policy.md` (2:1), `honors-4plus1-map.md`, JSON schemas |
| **`@accred-legal`** | `/swarm` (T0) | `Gemini 4 Carbon (High)` | `branch` | `accreditation/`, `governance/legal/`, `curriculum/**/glp-*` | `NVAO LEO ho` 15–20pp dossier + `OER`, `ABET CAC` (+opt. `EAC`), `ECSF`/`NICE v2.2.0`/`CS2023`/`EUCC`, `CRA`/`Cbw`/`DORA`/`AI Act Omnibus`, `EU 2021/821` ICP, Covenant |
| **`@ops-finance`** | `/swarm` (T0) | `Gemini 4 Neon (High)` | `branch` | `governance/finance/`, `ops/` | `USD 20.6M/39.1–39.3M` CapEx (excl. MEP!), H100 TCO script, NL 2026 `35/30/20/15` hiring/salary model, `18–20 wk` calendar, `62.7 h/yr` viva schedule, Cohort 1 (`80+40`) |
| **`@math-stats`** | `/swarm` (T1) | `Gemini 4 Carbon (High)` | `branch` | `curriculum/**/mth-*`, `curriculum/**/sta-*`, `curriculum/bsc/eac-physics-track/`, `labs/proofs/lean4/` | `MTH-111..221` (incl. *Algebraic Broken-Glass Lab*), `STA-121..311`, `+16 ECTS` EAC physics track, Lean 4 (`0 sorry`) |
| **`@rust-formal`** | `/swarm` (T2) | `Gemini 4 Carbon (High)` | `branch` | `curriculum/**/prg-*`, `curriculum/msc/tracks/track-d-formal-os/`, `labs/formal/` | `PRG-111..321`, `CHU-6D1..6D6`, `Rocq 9.3.0`/`Verus`/`Lean 4`/`RefinedRust 2`/`wasmtime`/`SLSA v1.2` Foundry specs |
| **`@sys-hw-net`** | `/swarm` (T3) | `Gemini 4 Neon (High)` | `branch` | `curriculum/**/sys-*`, `curriculum/**/net-*`, `curriculum/msc/tracks/track-c-silicon-cps/`, `labs/systems-hw/` | `SYS-111..421`, `NET-121..211`, `CHU-6C1..6C6`, `seL4`/`CHERIoT`, GPU-CC (`SGLang`/`Mior`/`Skyfall`), `OT/IEC 62443`, `ISO 26262`, `6G NTN/CubeSat` |
| **`@sec-pqc-pet`** | `/swarm` (T4) | `Gemini 4 Carbon (High)` | `branch` | `curriculum/**/sec-*`, `curriculum/msc/tracks/track-b-pqc-pets/`, `curriculum/msc/tracks/track-e-offensive-cti/`, `labs/crypto/` | `SEC-111..421`, `CHU-6B1..6B6`, `CHU-6E1..6E6`, `FIPS 203–206`/`HQC`/`IR 8547`, `SLSA v1.2`, `EUCC`, `C2PA`, authorized RE/CVD |
| **`@ai-crs`** | `/swarm` (T5) | `Gemini 4 Neon (xhigh)` | `branch` | `curriculum/**/ais-*`, `curriculum/msc/core/CHU-503`, `curriculum/msc/tracks/track-a-ai-crs/`, `labs/mini-crs/` | `AIS-221/311/411`, `CHU-6A1..6A6`, `OWASP ASI01–10`/`LLM 2026`/`ACS`/`AgBOM`/`ATLAS v2026.10`, `Atlantis`/`Buttercup` Mini-CRS, `VeriContest` anti-contamination |
| **`@tartarus-iac`** | `/swarm` (T6) | `Gemini 4 Neon (High)` + `Helium (High)` | `branch` | `labs/tartarus-lite/`, `labs/heavenforge/`, `labs/soc-aegis/` | 8 HeavenForge labs, hardware kill-switches, `Tartarus` Terraform/K8s/BGP/OT-twin, `Prometheus` TDX/SEV-SNP/GPU-CC, `Aegis` (`DORA 4u`/`Cbw 24u`/`CRA 24u-72u-14d` `MijnNCSC`/SRP sim) |
| **`@shadow-exams`** | `/swarm` (T6) | `Gemini 4 Neon (High)` | `branch` | `transcript/shadow-ledger/`, `labs/eval-generators/` | Dual `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` (`W3C VCDM 2.0` + `BitstringStatusListEntry`), air-gapped RF-shielded Tier 0 exam OS, AI pre-viva `Art. 50` compliance & rubric bank |
| **`@portal-builder`** | `/swarm` (T7) | `Gemini 4 Neon (High)` | `branch` | `portal/` | `HeavenCommons` site (Curriculum-as-Code explorer, `MITRE ATLAS` drift badge, dual VC viewer, public reports) |
| **`@verifier-*` / `critic`** | QA | `Gemini 4 Neon (xhigh)` | `inherit` (read-only) | None (posts defects on board) | 1 per 2–4 writers; checks math, `v1.1` codes, 5-phase loop, viva/EU law, `validate_curriculum.py` |
| **`export-ethics-auditor`** | QA | `Gemini 4 Carbon (High)` | `inherit` (read-only) | `governance/legal/export-veto-log.md` | Binding veto on `EU 2021/821`, `ITT`, dual-use, `AI Act Art. 5` |
| **`challenger`** | QA | `Gemini 4 Carbon (High)` | `inherit` (test-only) | `tests/adversarial/` | Breaks student specs, tests taxonomy-drift CI with deleted `AML.T0019` mock, tampers VCs |
| **`browser`** | Subagent | `flash` *(default)* | Sandboxed | None | Live visual inspection of `HeavenCommons` portal |
| **`success-auditor`** | QA | `Gemini 4 Carbon (High)` | `inherit` (read-only) | `RELEASE_AUDIT.md` | End-to-end verification before release tag |

---

## 5. Target Monorepo Layout & Exclusive File-Ownership Map

```text
cyberheaven-university/
├── .agents/
│   ├── rules/chu-constitution.md          # [always_on] v1.1 invariants, 5-phase loop, EU/NL law, dual-use veto
│   ├── agents/*.md                        # 7 reusable subagent specs (incl. export-ethics-auditor)
│   ├── skills/chu-course-author/SKILL.md  # Canonical v1.1 syllabus + viva + dual-badge template
│   └── hooks.json                         # Deterministic Stop verification gate for /goal
├── charter/                               # @charter-editor
│   ├── v1.0-archive.md
│   ├── v1.1-master-charter.md             # Cleaned bilingual/EN canonical v1.1 charter + verification matrix
│   ├── credit-policy.md                   # 2:1 US CH std, 18-20 wk calendar, 40 h/wk WO norm
│   ├── honors-4plus1-map.md               # Exact 180 + 60 dual Y4 + 60 = 300 distinct ECTS
│   └── living-syllabus-manifest.json      # 82% stable NVAO ELOs / <=18% volatile CVE/ATLAS/OWASP layer
├── curriculum/
│   ├── schema/                            # course.schema.json, program.json, taxonomy-registry.json
│   ├── bsc/
│   │   ├── year-1/ (S1-S2, 12 units + gate-1/)
│   │   ├── year-2/ (S3-S4, 12 units + gate-2/)
│   │   ├── year-3/ (S5-S6, FRG-251 + 11 units + gate-3/)
│   │   ├── year-4/ (S7-S8, FRG-351 + FRG-412/421 + 8 units + gate-4/)
│   │   ├── electives/ (ELC-4xx bank)
│   │   └── eac-physics-track/             # Optional +16 ECTS ABET EAC calculus-physics dual track
│   └── msc/
│       ├── bridge/ (0 ECTS August diagnostic + 4-wk bootcamp)
│       ├── core/ (CHU-501..504, 20 ECTS)
│       ├── tracks/ (track-a-ai-crs .. track-f-policy-risk, CHU-6A1..6F6, 30 ECTS each)
│       ├── cross-track-seminars/ (20 ECTS pool, >=1 outside own track)
│       └── capstone/ (CHU-701 Residency 20 ECTS, CHU-702 Thesis/Artifact 30 ECTS)
├── labs/
│   ├── proofs/lean4/                      # @math-stats (0 sorry)
│   ├── formal/                            # @rust-formal (Rocq 9.3.0, Verus, Kani, TLA+)
│   ├── crypto/                            # @sec-pqc-pet (MTH-121 Broken-Glass, ML-KEM/HQC/SLH-DSA CT Rust)
│   ├── mini-crs/                          # @ai-crs (libFuzzer/Jazzer + tree-sitter + multi-agent patcher + ACS)
│   ├── systems-hw/                        # @sys-hw-net (C allocator, Rust FFI, seL4, CHERIoT, wasmtime, eBPF)
│   ├── tartarus-lite/                     # @tartarus-iac (Terraform/K8s/BGP/OT-twin + CRA/NIS2 public scenarios)
│   ├── heavenforge/                       # @tartarus-iac (8 lab specs, safety, kill-switches, USD 20.6M/39.1M BOM)
│   ├── soc-aegis/                         # @tartarus-iac (DORA 4u / Cbw 24u / CRA 24u-72u-14d MijnNCSC sims)
│   └── eval-generators/                   # @shadow-exams (RF-shielded Tier 0 OS, viva bank, Art. 50 AI pre-viva)
├── transcript/shadow-ledger/              # @shadow-exams (Dual ELM/EDC + Open Badges 3.0 / CLR 2.0 + VCDM 2.0 CLI)
├── accreditation/                         # @accred-legal (NVAO LEO ho/OER, ABET CAC+EAC, ECSF, NICE 2.2, CS2023, EUCC)
├── governance/
│   ├── legal/                             # EU 2021/821 ICP, Nov 2026 Annex I check, LF CVD, Covenant, 5-body charter
│   └── finance/                           # CapEx/MEP split, H100 TCO Python model, NL 2026 35/30/20/15 payroll
├── ops/                                   # @ops-finance (2027-2031 roadmap, 18-20 wk calendar, 62.7h viva plan, Cohort 1)
├── portal/                                # @portal-builder (HeavenCommons OpenCourseWare + DAG + VC demo)
├── scripts/
│   ├── validators/
│   │   ├── validate_curriculum.py         # Exact v1.1 ECTS/47-unit/2:1/4+1/5-phase/18%-cap/ATLAS-drift validator
│   │   └── verify_chu_goal.py             # Stop-hook handler for /goal runs
│   └── workflows/
│       ├── chu_course_factory.py          # /run-workflow parallel audit & targeted fix
│       └── chu_taxonomy_drift_ci.py       # /run-workflow quarterly MITRE ATLAS / OWASP / SLSA / EU-law drift CI
└── tests/adversarial/                     # challenger (tampered VCs, deleted ATLAS IDs, broken DAGs)
```

---

## 6. Deployable Antigravity Config Blueprints

### 6.1 Always-On Rule (`.agents/rules/chu-constitution.md`)

```markdown
---
trigger: always_on
---
# CyberHeaven University (CHU) Constitution — Edition v1.1

All edits inside `cyberheaven-university/` MUST enforce these invariants (zero exceptions):
1. **Edition v1.1 Codes Only:** Use `FRG-251`/`FRG-351`, `CHU-501..504`, `CHU-6A1..6F6`, `CHU-701/702` — never legacy `v1.0` codes (`FRG-311`, `CHU-511`, `CHU-611`).
2. **Exact Credit & Unit Math:**
   - B.Sc. ASCE = **240 ECTS** across **47 units** (`30/sem`; `MTH 25, STA 14, PRG 32, NET 10, SYS 37, SEC 46, AIS 15, GLP 22, FRG 12, ELC 6, PHX 21`).
   - M.Sc. FCAD = **120 ECTS** (`20` Core + `30` Track + `20` Cross-Track + `20` Residency + `30` Thesis).
   - 4+1 Honors = **300 distinct ECTS** (`180` Y1-Y3 + `60` dual Y4 + `60` Y5).
   - Primary US conversion = **2:1** (`120 / 60 / 150 US CH`). Semester length = **18–20 weeks** (`40 h/wk` avg, `42–44 h/wk` peak).
3. **Five-Phase Loop:** Every core unit includes `Build -> Prove -> Break -> Defend -> Litigate` with concrete deliverables.
4. **18% Living Syllabus Separation:** Split NVAO-stable learning outcomes (ELOs) from `volatile_frontier_layer` (CVE/ATLAS/OWASP/tooling; **max 18%/yr refresh**, every taxonomy ID CI-checked for silent removals like `AML.T0019` / `AML.T0024.002`).
5. **Bimodal AI + Legal Boundaries:**
   - `Tier 0` (air-gapped, RF-shielded where needed) for foundations, Gates I–II, core vivas.
   - `Tier 1` (mandatory AI orchestration + signed Git/prompt/agent audit log + human accountability).
   - Any AI viva pre-screening MUST obey **EU AI Act Art. 50** disclosure (live 2 Aug 2026), **Art. 5** ban on emotion recognition in education, human-only final sanctions, and **Annex III** readiness by **2 Dec 2027**.
6. **Verified Standards Precision:** Use **SLSA v1.2** (`Build L0–L3`, `Source Track` — verify L3/L4 wording against `slsa.dev/spec/v1.2`), **EU AI Act Omnibus (EU) 2026/1744** (`2 Dec 2027` / `2 Aug 2028`), **CRA** (`Art. 14` 11 Sep 2026; CE + `Art. 24(3)` 11 Dec 2027), **NL Cbw/NIS2** (15 Aug 2026), **DORA** (17 Jan 2025), **Dual-Use `EU 2021/821`** (Annex I 20 Nov 2026), **Rocq 9.3.0**, **Dual `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` (`W3C VCDM 2.0`)**.
7. **Zero Stubs & Zero Fake Passes:** No `TODO`, `TBD`, `FIXME`, `sorry`, `admit`, `lorem ipsum`, or mocked passes. Label secondary/illustrative numbers explicitly.
8. **Dual-Use & Export Safety:** Offensive code targets ONLY isolated synthetic `Tartarus-Lite` environments under Ethics & Dual-Use Export Committee oversight (`EU 2021/821` + Linux Foundation CVD).
```

### 6.2 Deterministic `/goal` Stop Hook (`.agents/hooks.json` & `scripts/validators/verify_chu_goal.py`)

`.agents/hooks.json`:

```json
{
  "chu-v11-goal-gate": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "python scripts/validators/verify_chu_goal.py",
            "timeout": 45
          }
        ]
      }
    ]
  }
}
```

`scripts/validators/verify_chu_goal.py`:

```python
#!/usr/bin/env python3
"""Deterministic Antigravity Stop-hook verification gate for CHU v1.1 /goal runs."""
import json
import subprocess
import sys
from pathlib import Path

MAX_CONTINUATIONS = 10
LEGACY_V10_CODES = ("FRG-311", "FRG-411", "CHU-511", "CHU-512", "CHU-611", "CHU-711", "CHU-721")


def emit(decision: str, reason: str = "") -> None:
    out = {"decision": decision}
    if reason:
        out["reason"] = reason
    sys.stdout.write(json.dumps(out))
    sys.exit(0)


def main() -> None:
    raw = sys.stdin.read().strip()
    event = json.loads(raw) if raw else {}

    if event.get("continuationActive") and int(event.get("executionNum", 0)) >= MAX_CONTINUATIONS:
        emit("allow", "Max verification continuations reached; write explicit blocker summary.")
    if event.get("terminationReason", "") in {"ERROR", "USER_CANCELLED"}:
        emit("allow")

    validator = Path("scripts/validators/validate_curriculum.py")
    if not validator.exists():
        emit("continue", "Phase 0 incomplete: scripts/validators/validate_curriculum.py missing.")

    proc = subprocess.run(
        [sys.executable, str(validator), "--strict", "--edition", "1.1"],
        capture_output=True,
        text=True,
        timeout=35,
    )
    if proc.returncode != 0:
        tail = (proc.stdout + "\n" + proc.stderr).strip()[-1800:]
        emit("continue", f"CHU v1.1 validator FAILED (exit {proc.returncode}):\n{tail}")

    hits = []
    for glob_pat in ("curriculum/**/*.md", "curriculum/**/*.json", "labs/proofs/lean4/**/*.lean"):
        for p in Path(".").glob(glob_pat):
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for bad in ("TODO:", "FIXME:", "lorem ipsum"):
                if bad in txt:
                    hits.append(f"{p}: placeholder '{bad}'")
            if p.suffix == ".lean" and " sorry" in f" {txt}":
                hits.append(f"{p}: Lean 'sorry' found")
            if "curriculum/" in p.as_posix():
                for old in LEGACY_V10_CODES:
                    if old in txt and "v1.0" not in txt:
                        hits.append(f"{p}: stray v1.0 code '{old}'")

    if hits:
        emit("continue", f"CHU v1.1 Anti-Stub / Code-Purity Gate FAILED ({len(hits)}):\n" + "\n".join(hits[:15]))

    emit("allow")


if __name__ == "__main__":
    main()
```

### 6.3 Custom Subagent Roster (`.agents/agents/*.md`)

Create 7 subagents (following `.agents/agents/<name>.md` frontmatter):
- `chu-curriculum-architect.md` (`model: pro` — Carbon High; enforces `v1.1` 5-phase loop, 18–20 wk pacing, ELO vs. volatile layer).
- `chu-formal-verifier.md` (`model: pro` — Carbon High; `Rocq 9.3.0`, `Lean 4`, `Verus`, `RefinedRust 2`, zero `sorry`/`admit`).
- `chu-lab-engineer.md` (`model: pro` — Neon High; `Tartarus`, `CHERIoT`, `wasmtime`, `Mini-CRS`, `SLSA v1.2` Foundry, `OB3/ELM`).
- `chu-legal-accreditor.md` (`model: pro` — Carbon High; `NVAO LEO ho/RIO`, `ABET CAC+EAC`, `CRA`, `Cbw/NIS2`, `DORA`, `AI Act Omnibus`).
- `export-ethics-auditor.md` (`model: pro` — Carbon High; **read-only binding veto** on `EU 2021/821`, `ITT`, `Art. 5` AI Act, LF CVD).
- `chu-redteam-auditor.md` (`model: pro` — Neon `xhigh`; hunts `v1.0` leaks, corrupted math, secondary-source claims lacking caveats, stubs).
- `chu-consistency-checker.md` (`model: flash` — Helium High; fast JSON/ELM schema, ECTS sum, `MITRE ATLAS` STIX ID, link sweeps).

### 6.4 Dynamic Workflow: Quarterly 18% Living Syllabus & Taxonomy-Drift CI (`scripts/workflows/chu_taxonomy_drift_ci.py`)

```python
"""
CHU v1.1 Quarterly Taxonomy-Drift CI (/run-workflow).
Catches silent upstream removals (e.g., MITRE ATLAS v2026.10 dropping AML.T0019 / AML.T0024.002),
checks volatile_layer_pct <= 18%, and verifies NVAO-locked ELOs remain untouched.
"""
import json

BATCH = args.get("batch", "all")
MAX_TOKENS = int(args.get("max_tokens", 2_000_000))
MAX_AGENTS = int(args.get("max_agents", 20))
MAX_SECONDS = int(args.get("max_seconds", 1200))

DRIFT_SCHEMA = {
    "type": "object",
    "properties": {
        "course_code": {"type": "string"},
        "elo_modified": {"type": "boolean"},
        "volatile_pct": {"type": "number"},
        "missing_or_deprecated_ids": {"type": "array", "items": {"type": "string"}},
        "stale_statute_refs": {"type": "array", "items": {"type": "string"}},
        "status": {"type": "string", "enum": ["OK", "DRIFT", "VIOLATION"]},
    },
    "required": ["course_code", "elo_modified", "volatile_pct", "missing_or_deprecated_ids", "status"],
}

async def audit_drift(scope):
    phase("1-Load-Registry")
    courses = await agent(
        f"List course.json paths under curriculum/ matching batch '{BATCH}'. JSON array only.",
        schema={"type": "array", "items": {"type": "string"}},
        role="Discover course.json",
        model="flash",
    )

    phase("2-Check-Drift")
    reports = await parallel(
        courses,
        lambda path: agent(
            f"Inspect {path} against charter/living-syllabus-manifest.json and "
            "curriculum/schema/taxonomy-registry.json. Verify: (1) volatile_pct <= 18.0, "
            "(2) NVAO-locked ELOs unchanged, (3) every MITRE ATLAS (v2026.10+), OWASP "
            "Agentic/LLM (2026), SLSA v1.2, NIST FIPS 203-206/HQC, and EU statute ref "
            "exists and is not silently removed/deprecated (flag AML.T0019, AML.T0024.002, "
            "pre-Omnibus AI Act dates, or unqualified SLSA L4). Read-only check.",
            schema=DRIFT_SCHEMA,
            role=f"Drift {path.split('/')[-2]}",
            type_name="chu-consistency-checker",
            workspace="inherit",
            model="flash",
        ),
    )

    issues = [r for r in reports if r["status"] != "OK"]
    log(f"Drift scan done: {len(reports) - len(issues)} OK, {len(issues)} flagged")
    if issues:
        phase("3-Escalate-Violations")
        summary = await agent(
            "Produce a concise remediation plan separating hard VIOLATIONs "
            "(ELO modified or >18% volatile) from DRIFT items (stale IDs/statutes):\n"
            + json.dumps(issues, indent=2),
            schema={"type": "string"},
            role="Senate Drift Triage",
            type_name="chu-legal-accreditor",
            model="pro",
        )
        log(summary)

    spent = tokens_used(scope)
    return {"checked": len(reports), "issues": len(issues), "tokens": spent}

try:
    res = await with_budget(audit_drift, max_tokens=MAX_TOKENS, max_agents=MAX_AGENTS, max_seconds=MAX_SECONDS)
    print(json.dumps(res, indent=2))
except BudgetExceeded as e:
    log(f"Stopped by budget cap: {e}")
    raise
```

*(Also mirror `scripts/workflows/chu_course_factory.py` using the same `with_budget` + `parallel` + `AUDIT_SCHEMA` pattern to sweep all 47 B.Sc. units & 36 M.Sc. track courses for 5-phase completeness, viva prompts, and dual-badge mappings.)*

---

## 7. Phase-by-Phase Execution Playbook

### Phase 0 — Bootstrap, `v1.1` Charter Lock & Open Questions Resolution
**Mode:** `Orchestrator` — **Planner:** `Gemini 4 Carbon (High)` | **Executor:** `Gemini 4 Helium (High)` *(wrapped in `/goal`)*
```prompt
/goal Bootstrap cyberheaven-university/ synchronized strictly with CHU Editie v1.1 (2026-12-29).
1. Create the full directory layout, .agents/rules/chu-constitution.md, .agents/hooks.json, 7 custom subagents (.agents/agents/*.md), .agents/skills/chu-course-author/SKILL.md, and scripts/validators/verify_chu_goal.py from CYBERHEAVEN_ORCHESTRATION_FRAMEWORK.md.
2. Save charter/v1.1-master-charter.md (fixing the viva capacity annual total from 44.8 h to 62.7 examiner-hours/yr for 2 semesters + Gates, and flagging unverified secondary claims explicitly).
3. Author charter/credit-policy.md (2:1 primary US CH = 120/60/150; 18-20 wk semesters; 40.0 h/wk WO norm) and charter/honors-4plus1-map.md (180 + 60 dual Y4 + 60 = 300 distinct ECTS).
4. Fetch/verify canonical SLSA v1.2 Source Track requirements (L3 vs. L4 wording) and lock verified citations in curriculum/schema/taxonomy-registry.json (incl. MITRE ATLAS v2026.10, marking AML.T0019 & AML.T0024.002 as removed).
5. Build scripts/validators/validate_curriculum.py enforcing exact v1.1 counts (240 ECTS / 47 units, 120 ECTS M.Sc., 300 4+1, 2:1 US CH, acyclic DAG, 5-phase loop, <=18% volatile cap, zero TODO/sorry/admit, zero stray v1.0 codes).
Stop condition: validate_curriculum.py --strict --edition 1.1 exits 0 and baseline git commit is tagged v1.1-charter-lock.
```

### Phase 1 — Multi-Milestone Program Scoping (`/teamwork`)
**Mode:** `/teamwork` (**General path**; Integrity Mode = `benchmark` for proofs/crypto/formal labs, `development` for portal/IaC). Pin **Project Orchestrator** = `Gemini 4 Carbon (High)`.
```prompt
/teamwork Build the complete CyberHeaven University (Editie v1.1) open-source monorepo in ~/teamwork_projects/cyberheaven-university/.
Deliverables:
1. All 47 B.Sc. ASCE units (240 ECTS), Gates I-IV, optional +16 ECTS ABET EAC physics dual-track, M.Sc. FCAD (120 ECTS: 0-ECTS Bridge, CHU-501..504, Tracks A-F CHU-6A1..6F6, Cross-Track pool, CHU-701/702), and 4+1 300-ECTS map.
2. Core verified labs: MTH-121 Algebraic Broken-Glass Lab, Lean 4 (0 sorry), Rocq 9.3.0 / Verus / RefinedRust 2 proofs, C/Rust FFI + CVE-2025-68260 race-class study, wasmtime SFI, CHERIoT, ML-KEM/HQC/SLH-DSA CT Rust, libFuzzer/Jazzer + tree-sitter Mini-CRS + ACS/AgBOM.
3. All 8 HeavenForge labs (USD 20.6M launch / 39.1M-39.3M full scale excl. building/MEP), Tartarus-Lite IaC + public CRA/NIS2 scenarios, Aegis Commons (DORA 4u / Cbw 24u / CRA 24u-72u-14d MijnNCSC sims), Prometheus H100 TCO script.
4. Dual Shadow Transcript (ELM/EDC + Open Badges 3.0 / CLR 2.0 on W3C VCDM 2.0 + BitstringStatusListEntry), RF-shielded Tier 0 exam OS spec, AI Act Art. 50 pre-viva protocol, 62.7 h/yr viva schedule.
5. Accreditation & Legal suite (NVAO LEO ho 15-20pp dossier + OER + 3-yr review prep + Joint Degree fallback, ABET CAC + opt. EAC, ENISA ECSF/e-CF JSON, NIST NICE v2.2.0, CS2023, EUCC, EU 2021/821 ICP + Annex I Nov 2026), NL 2026 35/30/20/15 payroll, 5-body governance, Cohort 1 (80+40), HeavenCommons portal.
Every milestone passes Critic -> Challenger -> Auditor (+ export-ethics-auditor veto on Track E / Tartarus / Silicon / RF). Final Success Auditor signs RELEASE_AUDIT.md.
```

### Phase 2 — Parallel Curriculum Waves (`/swarm`, `workspace:"branch"` for writers)

- **Wave 2A — B.Sc. Y1–Y2 (`24` units + Gates I–II):**
  - `@math-stats` (`Carbon High`): `MTH-111`, `MTH-112`, `MTH-121` *(+ Broken-Glass Lab spec!)*, `STA-121`, `MTH-211`, `STA-211`, `MTH-221`
  - `@rust-formal` (`Carbon High`): `PRG-111`, `PRG-121`, `PRG-122` *(Linux Rust + `CVE-2025-68260`)*, `PRG-211`, `PRG-221` *(`Rocq 9.3.0`, `Lean 4`, `Verus`)*
  - `@sys-hw-net` (`Neon High`): `SYS-111`, `NET-121` *(`quiche`/QUIC/BGP)*, `SYS-211` *(`seL4`/Rust driver)*, `NET-211`, `SYS-221`
  - `@sec-pqc-pet` (`Carbon High`): `SEC-111`, `SEC-211`, `SEC-221` *(`FIPS 203–206`/`HQC`/`IR 8547`)*, `AIS-221` *(`ATLAS v2026.10`)*
  - `@accred-legal` (`Carbon High`): `GLP-111`, `GLP-122`, `GLP-221` *(`CRA`/`Cbw`/`DORA`/`AI Act Omnibus`)*, `gate-1`, `gate-2` *(incl. `>=85%` 4+1 gate)*
  - `@verifier-y1y2` (`Neon xhigh`) + `@verifier-y1y2-law` (`Carbon High`): read-only verification + `validate_curriculum.py`
- **Wave 2B — B.Sc. Y3–Y4 (`23` units + Gates III–IV + `EAC` `+16 ECTS` track):**
  - `@ai-crs` (`Neon xhigh`): `AIS-311` *(`ASI01–10`, `LLM 2026`, `ACS`/`AgBOM`, `Mini-CRS`)*, `AIS-411`
  - `@sec-pqc-pet` (`Carbon High`): `SEC-311`, `SEC-312`, `SEC-321` *(`SLSA v1.2`, `Sigstore`, `CRA Art. 24(3)`)*, `SEC-322` *(`PETs`, `EUCC`)*, `SEC-411`, `SEC-421` *(LF CVD)*
  - `@sys-hw-net` (`Neon High`): `PRG-321` *(`wasmtime`/SFI)*, `SYS-311` *(TDX/SEV-SNP/GPU-CC, `SGLang`/`Mior`/`Skyfall`, no MIG/MPS/RDMA)*, `SYS-321` *(`CHERIoT`)*, `SYS-322` *(OT/ICS/auto/CubeSat)*, `SYS-421` *(Chaos/SRE)*
  - `@math-stats` (`Carbon High`): `STA-311` + `curriculum/bsc/eac-physics-track/` (`+16 ECTS` calculus-physics/EM/semiconductors)
  - `@accred-legal` (`Carbon High`): `GLP-321` *(`EU 2021/821`, `C2PA 2.2/2.3/2.5` ≠ truth)*, `GLP-411`, `GLP-421` *(`NIS2 Art. 20`)*, `FRG-251`, `FRG-351`, `FRG-412`, `FRG-421`, `ELC-4xx-A/B`, `gate-3` *(48h crisis)*, `gate-4`
  - `@verifier-y3y4` (`Neon xhigh`) + `export-ethics-auditor` (`Carbon High`)
- **Wave 2C — M.Sc. FCAD (`120 ECTS`) + 4+1 Map:**
  - `@track-a` (`Neon xhigh`): `Bridge (0 ECTS)`, `CHU-503`, `CHU-6A1..6A6`
  - `@track-b` (`Carbon High`): `CHU-6B1..6B6`
  - `@track-c` (`Neon High`): `CHU-6C1..6C6`
  - `@track-d` (`Carbon High`): `CHU-502`, `CHU-6D1..6D6` *(`seL4`, `RefinedRust 2`, `VeriContest` ProofGen, `Rocq 9.3.0`)*
  - `@track-e` (`Carbon High`): `CHU-6E1..6E6` *(gated by `export-ethics-auditor`!)*
  - `@track-f` (`Carbon High`): `CHU-501`, `CHU-504`, `CHU-6F1..6F6`, `cross-track-seminars`, `CHU-701` (`20 ECTS`), `CHU-702` (`30 ECTS`)
  - `@verifier-msc` (`Neon xhigh`): checks exact `120 ECTS`, `30/track`, `Research vs Principal Engineer` dual rubrics
- **Wave 2D — Automated Sweeps (`/run-workflow`):** Run `chu_course_factory.py` + `chu_taxonomy_drift_ci.py` across all batches (`bsc-y1..y4`, `eac-track`, `msc-core`, `msc-tracks`).

### Phase 3 — Hard Artifact Escalations (`/boost`)
1. `MTH-121` **Algebraic Broken-Glass Lab** (64-bit integer modular/Curve25519/toy-MLWE + injected small-subgroup/nonce-bias/CRT/timing faults + solver & constant-time fix).
2. `PRG-221` / `Track D` **Formal Proof Suite** (`Lean 4` `0 sorry` + `Rocq 9.3.0` + `Verus` parser/auth monitor).
3. `SEC-221` / `Track B` **Constant-Time `ML-KEM`/`HQC`/`SLH-DSA` Lab** + `dudect` check.
4. `AIS-311` / `Track A` **Air-Gapped Mini-CRS** (`libFuzzer`/`Jazzer` + `tree-sitter` + multi-agent patcher + `ACS`/`AgBOM` policy gate + anti-contamination harness).
5. `transcript/shadow-ledger/` **Dual `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` (`W3C VCDM 2.0` + `BitstringStatusListEntry`) Signer & Offline Verifier CLI** in Rust with negative tamper tests.
6. `Gate III` **48-Hour Full-Stack Crisis Orchestrator** (hybrid OT/cloud/agentic attack + `DORA 4u` / `Cbw 24u` / `CRA 24u-72u-14d` clocks + individual 25-min viva packet).

### Phase 4 — HeavenForge Labs, `Tartarus-Lite`, `Aegis Commons` & TCO (`/swarm`)
Pin `@tartarus-net`, `@ot-rf-sim`, `@heavenforge-bom`, `@soc-aegis`, `@shadow-exams` (`Neon High`) + `@verifier-infra` (`Neon xhigh`) + `export-ethics-auditor` (`Carbon High`). Enforce:
- Launch CapEx **`USD 20.6M`**, Full Scale **`USD 39.14M` (`1.9×`) / `USD 39.3M` rounded**; separate **Building/Land/Cleanroom-MEP (`~USD 40M–120M`)** line item!
- `governance/finance/gpu-tco-model.py` modeling AWS `p5.48xlarge` (`$55.04/h`), neo-cloud (`$1.88–$3.99/GPU-h`), `8× HGX H100` (`~$285K`), `B200/H200` (`~$460K`/`~$370K`), power/cooling/colo/depreciation/resale, plus B200 burst cloud rental (`$9.32/GPU-h` / `$117/h` TDX VM caveat).
- Hardware kill-switches, Faraday/RF licensing notes, and `EU 2021/821` Annex I (`20 Nov 2026`) screening on every physical lab.

### Phase 5 — Accreditation (`NVAO`/`ABET`), Governance, Finance, Cohort 1 & Portal
1. **`/teamwork` (Document Review path)** on `charter/v1.1-master-charter.md` + `accreditation/`: complete `NVAO LEO ho` `15–20 pp` draft dossier (+ first `60 EC`, final work, language policy, draft `OER`, 3-yr review plan for Standards 10 & 11, **Joint Degree fallback MOU template!**), `ABET CAC` (+ optional `+16 ECTS` `EAC`), `ENISA ECSF/e-CF` JSON, `NIST NICE v2.2.0`, `CS2023`, `EUCC`.
2. **`/swarm`** building `governance/legal/` (5-body charter, `EU 2021/821` ICP, LF CVD policy, Covenant), `governance/finance/` (NL 2026 `35/30/20/15` faculty compensation model + 30% ruling + `28–32%` employer charges, scholarship endowment vs. CMU/Saarland/GaTech positioning), `ops/` (`18–20 wk` calendar, `62.7 h/yr` viva schedule, Cohort 1 `80 B.Sc. + 40 M.Sc.` admissions kit), and `portal/` (`HeavenCommons`).
3. **`/browser`** live visual audit of `portal/` (all routes, DAG explorer, `MITRE ATLAS` drift badge, dual VC inspector, desktop + mobile, zero console errors).

### Phase 6 — Final Hardening & Release Sign-Off (`/goal`)
Run `Orchestrator (Carbon High + Helium High)` with `.agents/hooks.json` active: run `validate_curriculum.py --strict --edition 1.1`, execute all available test suites/builds/tamper tests (logging any missing optional host toolchains honestly), verify `/browser` checks, generate `RELEASE_AUDIT.md`, and tag `v1.1-founding-release`.

---

## 8. Quality Gates, Adversarial Verification & Safety

### 8.1 Ten-Point `v1.1` Anti-Slop Rubric (Merge Gate)
1. Zero `TODO`/`TBD`/`FIXME`/`sorry`/`admit`/`lorem ipsum` and zero stray `v1.0` course codes.
2. Complete 5-Phase Loop (`Build -> Prove -> Break -> Defend -> Litigate`) with graded deliverables.
3. Exact `v1.1` credits (`240/47`, `120`, `300`, `2:1 US CH`) and `18–20 wk` pacing (`42–44 h/wk` peak).
4. NVAO-locked ELOs strictly separated from `<= 18%` volatile layer; zero dead taxonomy IDs (`AML.T0019`, `AML.T0024.002`).
5. Bimodal AI policy explicit (`Tier 0` RF-shielded air-gapped vs. `Tier 1` Git/prompt/agent audit log + human liability).
6. EU AI Act compliant assessment (`Art. 50` disclosure, `Art. 5` zero emotion recognition, human sanctions, `2 Dec 2027` Annex III gate).
7. Dual Shadow Transcript schema (`ELM/EDC` + `Open Badges 3.0 / CLR 2.0` on `W3C VCDM 2.0` + `BitstringStatusListEntry`).
8. Honest source grading (distinguish official statutes/specs from secondary aggregators like NL salary/GPU OEM guides or unverified `CRA Annex VII`/`ARM CCA`/tool versions!).
9. Reproducible builds & real assertions (pinned lockfiles, `unsafe` `// SAFETY:` comments, zero mocked passes).
10. Binding `export-ethics-auditor` pass (`EU 2021/821` + Nov 2026 Annex I + ITT + LF CVD + `Tartarus`-only isolation).

### 8.2 Viva Capacity Model (Verified Correction for `800` Steady-State Students)
- Staff pool at `12:1` ratio: `67` examiners (`800 / 67 = 11.94:1`).
- Regular vivas: `800 × 3/sem × 0.5 h = 1,200 h/sem` = **`17.9 h/examiner/sem`** (`2,400 h/yr` across 2 semesters).
- Qualifying Gate panels (2 examiners): `600 B.Sc. × 1.5 h × 2 = 1,800 h/yr` = **`26.9 h/examiner/year`**.
- **Corrected Total Annual Load:** **`4,200 h/yr` ÷ `67` = `62.7 examiner-hours/year`** *(note: `v1.1` text printed `44.8 h`, which added only one semester of regular vivas + annual Gates)*. Mitigate peak bottlenecks by scheduling Gates across May–June & September and distributing regular vivas across Weeks 6, 12, and 18–20.

---

## 9. Context Hygiene, Token/Quota Governance & Plan-Aware Operations

| Account / Plan Type | Access & Quota Model (Verified Live) | Operational Rule for CHU `v1.1` |
| :--- | :--- | :--- |
| **Personal Google AI Pro (paid)** | Carbon, Neon, Helium, Hydrogen, Orchestrator; **5h & weekly resets** | 1 `/swarm` wave per 5h window; favor `Orchestrator (Neon High + Helium High)` |
| **Personal Google AI Ultra** | Full frontier + partner models; highest **5h & weekly resets** | Best for multi-wave `/teamwork` + `Carbon High` proof/legal tracks |
| **Workspace Team Standard / Premium** | Per-seat baseline (`~1×`/`5×` AI Pro, **not pooled**), shared across Gemini for business & Antigravity; **no consumer 5h/weekly resets** | Assign `Team Premium` to `Carbon`/`/teamwork` leads; check `/usage` *(never consumer `/credits` or `one.google.com/ai/credits`)* |
| **Workspace PAYG / GCP PAYG / Gemini Enterprise** | API per-token billing (or pooled Enterprise seat quotas + overages) in `gemini.admin.google.com` | **Mandatory:** wrap every `/run-workflow` in `with_budget(max_tokens=..., max_agents=..., max_seconds=...)` (counting `cache_read_tokens`!) |

- Run `/compact` between waves; rely on `/teamwork` fresh `Project Orchestrator` swaps per milestone.
- Let idle `/swarm` workers sleep (zero tokens until `@mentioned`); **merge branches before `kill`**.
- Keep `MAX_CONTINUATIONS = 10` in `verify_chu_goal.py` to prevent overnight runaway loops.

---

## 10. 18% Living Syllabus CI, 2027–2031 Sync & KPIs

### 10.1 Quarterly `/schedule` Automation
Schedule `scripts/workflows/chu_taxonomy_drift_ci.py` quarterly to check `MITRE ATLAS` STIX releases, `OWASP LLM/Agentic` + `ACS/AgBOM`, `SLSA v1.2+`, `NIST FIPS 203–206` / `HQC` / `IR 8547`, `EU CRA` / `NANDO` / `AI Act Omnibus` / `Cbw` / `DORA`, `ENISA ECSF` end-2026 revision, and `EU 2021/821` Annex I—**automatically rejecting any diff exceeding `18%` volatile content or touching NVAO-locked ELOs**.

### 10.2 Hard External Milestones Synchronized with Build Phases (2027–2031)
- **Q1–Q2 2027 (Phase 0):** Legal entity, **`LEO ho` `verzwaarde TNO` filing** (+ first 60 EC + `OER`), Dual-Use Export Officer, CapEx tranche 1 (`~USD 10–12M`), Dean + 12 anchor faculty, **Joint Degree fallback** signed, Cohort 1 selection (`max. 80 B.Sc. + 40 M.Sc.`).
- **Q3–Q4 2027 (Phase 1):** Cohort 1 starts; **`2 Dec 2027` EU AI Act Annex III** deadline (fallback: 100% human vivas if delayed!); **`11 Dec 2027` EU CRA full CE + Art. 24(3) OSS Steward** compliance.
- **2028 (Phase 2):** CapEx tranche 2 (`~USD 8–10M` → `~USD 20.6M` launch base), ABET `CAC` mapping (+ `+16 ECTS EAC` decision), `ENISA ECSF` refresh, `Gate I`, `Summer Forge I`, `CHU-701` start.
- **2029 (Phase 3):** Mock visitation, first **M.Sc. FCAD graduates (Summer 2029)**, first `Gate II >= 85%` Honors cohort.
- **2030 (Phase 4):** **NVAO 3-year review (Standards 10 & 11)**, NIST `IR 8547` 112-bit phase-out studio, `Gate III` 48h crisis, CapEx scaling toward `~USD 39.1–39.3M`.
- **2031 (Phase 5):** First **B.Sc. ASCE graduates (Summer 2031)** after `Gate IV`, **ABET `CAC` formal cycle (~18 mo: Jan 31 request / Jul 1 SSR)**, 6-year NVAO renewal prep, independent benchmark vs. CMU/ETH/CISPA/MIT.

### 10.3 Definition of Done — `v1.1` KPI Checklist
- [ ] `validate_curriculum.py --strict --edition 1.1` exits `0` (`240 ECTS / 47 units`, `120 M.Sc.`, `300 4+1`, `2:1 US CH`, `0` stray `v1.0` codes, `0` DAG cycles).
- [ ] `0` `TODO`/`FIXME`/`sorry`/`admit`; `chu_taxonomy_drift_ci.py` returns `0` unflagged `DRIFT`/`VIOLATION`.
- [ ] Optional `+16 ECTS` ABET EAC physics dual-track complete; `NVAO LEO ho` `15–20 pp` dossier + `OER` + Joint Degree fallback drafted.
- [ ] `USD 20.6M` / `39.14M–39.3M` CapEx reconciled with separate Building/MEP line item + working `gpu-tco-model.py`.
- [ ] Viva capacity fixed to **`62.7 examiner-h/yr`** + `EU AI Act Art. 5/50/Annex III` safeguards embedded.
- [ ] Dual `ELM/EDC` + `Open Badges 3.0 / CLR 2.0` (`W3C VCDM 2.0`) verifier CLI passes negative tamper tests.
- [ ] `EU 2021/821` ICP + Nov 2026 Annex I review + `export-ethics-auditor` sign-off logged.
- [ ] `HeavenCommons` portal passes `/browser` visual check; `RELEASE_AUDIT.md` signed by `Success Auditor`.

---

## Appendix A — Complete `v1.1` Master Course & Asset Registry

### A.1 B.Sc. ASCE (`47` Units = Exact `240 ECTS` / `120.0 US CH` at `2:1`)

| Sem | Code | Module Title | Disc. | ECTS | US CH (2:1) | AI-Tier | Lab | Owner | Model |
| :-: | :--- | :--- | :-: | :-: | :-: | :-: | :--- | :--- | :--- |
| S1 | `MTH-111` | Discrete Structures, Proof & Symbolic Logic | MTH | 5 | 2.5 | T0 | Foundry | `@math-stats` | Carbon High |
| S1 | `MTH-112` | Linear Algebra for Crypto, ML & Signals | MTH | 5 | 2.5 | T0 | Prometheus | `@math-stats` | Carbon High |
| S1 | `PRG-111` | Algorithmic Thinking & Memory-Centric DSA | PRG | 6 | 3.0 | T0 | Foundry | `@rust-formal` | Neon High |
| S1 | `SYS-111` | Transistors to Processes: Systems & OS Foundations | SYS | 6 | 3.0 | T0 | Silicon/Tartarus | `@sys-hw-net` | Neon High |
| S1 | `SEC-111` | Adversarial Foundations & Threat Modeling | SEC | 5 | 2.5 | T0 | Tartarus | `@sec-pqc-pet` | Neon High |
| S1 | `GLP-111` | Cyber Law, Ethics, Epistemology & Tech Writing | GLP | 3 | 1.5 | T0 | Moot Court | `@accred-legal` | Carbon High |
| S2 | `MTH-121` | Number Theory, Algebra & Crypto Math *(Broken-Glass)* | MTH | 5 | 2.5 | T0 | Foundry/Tartarus | `@math-stats` | Carbon High |
| S2 | `STA-121` | Probability, Entropy & Adversarial Decision Theory | STA | 5 | 2.5 | T0 | Prometheus | `@math-stats` | Carbon High |
| S2 | `PRG-121` | C, Assembly, Linkers & Compiler Internals | PRG | 6 | 3.0 | T0 | Foundry | `@rust-formal` | Neon High |
| S2 | `PRG-122` | Memory-Safe Systems Programming in Rust | PRG | 5 | 2.5 | T0 | Foundry | `@rust-formal` | Carbon High |
| S2 | `NET-121` | Packet-to-Backbone Networking & Modern Protocols | NET | 6 | 3.0 | T0/1 | Tartarus | `@sys-hw-net` | Neon High |
| S2 | `GLP-122` | Economics of Security, Risk Quantification & Incentives | GLP | 3 | 1.5 | T0 | Moot Court | `@accred-legal` | Carbon High |
| — | **Gate I** | 4h Practical + Math Board + 20-min Rust Viva (`>=70%`) | — | — | — | T0 | Air-gapped | T0/T1/T2 | Carbon High |
| S3 | `MTH-211` | Computability, Complexity & Information Theory | MTH | 5 | 2.5 | T0 | Foundry | `@math-stats` | Carbon High |
| S3 | `STA-211` | Statistical Inference, Anomaly Detection & Causality | STA | 5 | 2.5 | T0/1 | Prometheus | `@math-stats` | Carbon High |
| S3 | `PRG-211` | Secure Software Arch, Testing & Reproducible Builds | PRG | 4 | 2.0 | T1 | Foundry | `@rust-formal` | Neon High |
| S3 | `SYS-211` | OS Kernels, Isolation & Microkernels (`seL4`) | SYS | 6 | 3.0 | T0 | Tartarus/Silicon | `@sys-hw-net` | Neon High |
| S3 | `NET-211` | Wireless, RF, 5G/6G Core & Non-Terrestrial Networks | NET | 4 | 2.0 | T0 | RF/Orbital | `@sys-hw-net` | Neon High |
| S3 | `SEC-211` | Offensive Eng.: Binary, Web & Protocol Exploitation | SEC | 6 | 3.0 | T0/1 | Tartarus | `@sec-pqc-pet` | Carbon High |
| S4 | `MTH-221` | Lattice Crypto, Coding Theory & Quantum Threat Math | MTH | 5 | 2.5 | T0 | Foundry | `@math-stats` | Carbon High |
| S4 | `PRG-221` | Formal Verification: `Rocq 9.3`, `Lean 4` & `Verus` | PRG | 6 | 3.0 | T0/1 | Foundry | `@rust-formal` | Carbon High |
| S4 | `SYS-221` | Distributed Systems, Cloud Control Planes & ZT | SYS | 5 | 2.5 | T1 | Tartarus | `@sys-hw-net` | Neon High |
| S4 | `SEC-221` | Applied Crypto, PQC Migration & Protocol Proofs | SEC | 6 | 3.0 | T0/1 | Foundry/Tartarus | `@sec-pqc-pet` | Carbon High |
| S4 | `AIS-221` | ML Foundations & Adversarial AI (`ATLAS v2026.10`) | AIS | 5 | 2.5 | T1 | Prometheus | `@ai-crs` | Neon xhigh |
| S4 | `GLP-221` | EU/Global Cyber Reg.: CRA, NIS2/Cbw, DORA, AI Act | GLP | 3 | 1.5 | T0 | Moot Court | `@accred-legal` | Carbon High |
| — | **Gate II** | 6h Build-Prove-Break-Litigate + 30-min Viva (`>=85%` 4+1) | — | — | — | T0/1 | All | T0/T2/T4 | Carbon High |
| S5 | `FRG-251` | Summer Forge I: Operational / OSS Hardening *(6–8 wks)* | FRG | 6 | 3.0 | T1 | Aegis/Ext | `@accred-legal` | Neon High |
| S5 | `STA-311` | Stochastic Processes, EVT & Tail-Risk Modeling | STA | 4 | 2.0 | T0/1 | Prometheus | `@math-stats` | Carbon High |
| S5 | `SYS-311` | Trusted Hardware, Confidential Computing & Attestation | SYS | 5 | 2.5 | T0/1 | Prom./Silicon | `@sys-hw-net` | Neon High |
| S5 | `SEC-311` | Live Red/Blue/Purple Ops & Detection Engineering | SEC | 5 | 2.5 | T1 | Tartarus/Aegis | `@sec-pqc-pet` | Neon High |
| S5 | `SEC-312` | Digital Forensics, IR & Threat Intelligence | SEC | 5 | 2.5 | T1 | Aegis/Tartarus | `@sec-pqc-pet` | Neon High |
| S5 | `AIS-311` | Agentic AI Sec & Cyber Reasoning Systems (`CRS`) | AIS | 5 | 2.5 | T1 | Prometheus | `@ai-crs` | Neon xhigh |
| S6 | `PRG-321` | Verified Compilers, Sandboxing & `wasmtime` Runtimes | PRG | 5 | 2.5 | T0/1 | Foundry | `@rust-formal` | Neon High |
| S6 | `SYS-321` | Silicon Sec, Side-Channels & `CHERIoT` Compartments | SYS | 5 | 2.5 | T0 | Silicon | `@sys-hw-net` | Neon High |
| S6 | `SYS-322` | Cyber-Physical: OT/ICS, Mobility & Space Security | SYS | 5 | 2.5 | T0/1 | OT/Orbital | `@sys-hw-net` | Neon High |
| S6 | `SEC-321` | Supply Chain Security, Provenance & `SLSA v1.2` | SEC | 5 | 2.5 | T1 | Foundry | `@sec-pqc-pet` | Neon High |
| S6 | `SEC-322` | Privacy-Enhancing Tech & `EUCC` Evaluation | SEC | 5 | 2.5 | T0/1 | Foundry/Prom. | `@sec-pqc-pet` | Carbon High |
| S6 | `GLP-321` | Geopolitics, Dual-Use (`EU 2021/821`) & Epistemic Sec | GLP | 5 | 2.5 | T0/1 | Moot Court | `@accred-legal` | Carbon High |
| — | **Gate III** | 48h Full-Stack Crisis + `4h/24h/72h` + 25-min Viva | — | — | — | T0/1 | Tartarus/Aegis | `@tartarus-iac` | Neon xhigh |
| S7 | `FRG-351` | Summer Forge II: Frontier / National-Lab *(6–8 wks)* | FRG | 6 | 3.0 | T1 | Ext/Labs | `@accred-legal` | Neon High |
| S7 | `SEC-411` | Sovereign & Enterprise Security Architecture | SEC | 5 | 2.5 | T1 | Tartarus/Aegis | `@sec-pqc-pet` | Carbon High |
| S7 | `AIS-411` | Autonomous Defense, Guardrails & Multi-Agent Gov. | AIS | 5 | 2.5 | T1 | Prom./Aegis | `@ai-crs` | Neon xhigh |
| S7 | `GLP-411` | Crisis Command, Litigation & Hague-Style Moot Court | GLP | 4 | 2.0 | T0 | Moot Court | `@accred-legal` | Carbon High |
| S7 | `ELC-4xx-A` | Deep Elective I *(lab/track prep)* | ELC | 3 | 1.5 | T0/1 | Varied | Varied | Varied |
| S7 | `FRG-412` | Project Phoenix I: Threat Proof, Formal Spec & Arch | PHX | 7 | 3.5 | T1 | All Labs | `@accred-legal`/T6 | Carbon High |
| S8 | `SEC-421` | Independent Adversarial Audit & Coordinated Disclosure | SEC | 4 | 2.0 | T1 | Tartarus/Foundry | `@sec-pqc-pet` | Carbon High |
| S8 | `SYS-421` | Chaos Engineering, SRE & Resilience Ops | SYS | 5 | 2.5 | T1 | Tartarus/Aegis | `@sys-hw-net` | Neon High |
| S8 | `GLP-421` | Boardroom Gov., Liability (`NIS2 Art. 20`) & Ethics | GLP | 4 | 2.0 | T0/1 | Moot Court | `@accred-legal` | Carbon High |
| S8 | `ELC-4xx-B` | Deep Elective II *(or `4+1` bridge `CHU-5xx`)* | ELC | 3 | 1.5 | T0/1 | Varied | Varied | Varied |
| S8 | `FRG-421` | Project Phoenix II: Hardening, Open Release & Defense | PHX | 14 | 7.0 | T1 | All Labs | `@accred-legal`/T6 | Carbon High |
| — | **Gate IV** | Public Defense + 20-min Closed `Tier 0` Interrogation | — | — | — | T0/1 | Public | All Teams | Carbon High |

### A.2 M.Sc. FCAD (`120 ECTS` / `60.0 US CH` at `2:1`)

| Component | Codes | Sem | ECTS | US CH | Owner | Model |
| :--- | :--- | :-: | :-: | :-: | :--- | :--- |
| Diagnostic Bridge | `CHU-500` *(non-credit August bootcamp if gap)* | Pre | 0 | 0.0 | `@track-a` (+ leads) | Neon High |
| Universal Core (`4×5`) | `CHU-501` Frontier Threat Calculus; `502` Formal Assurance; `503` Autonomous Systems & Eval; `504` Research Methods, Ethics & Dual-Use | S1 | 20 | 10.0 | T0/T2/T5 | Carbon High / Neon xhigh |
| **Track A** (`6×5`) | `CHU-6A1..6A6` — Autonomous AI Security & CRS | S1 (10) + S2 (20) | 30 | 15.0 | `@track-a` | Neon xhigh |
| **Track B** (`6×5`) | `CHU-6B1..6B6` — PQC & Privacy-Enhancing Tech | S1 (10) + S2 (20) | 30 | 15.0 | `@track-b` | Carbon High |
| **Track C** (`6×5`) | `CHU-6C1..6C6` — Silicon, CPS & Space Security | S1 (10) + S2 (20) | 30 | 15.0 | `@track-c` | Neon High |
| **Track D** (`6×5`) | `CHU-6D1..6D6` — Formal Verif., OS & Compilers | S1 (10) + S2 (20) | 30 | 15.0 | `@track-d` | Carbon High |
| **Track E** (`6×5`) | `CHU-6E1..6E6` — Offensive, CTI & Supply Chain *(veto-gated)* | S1 (10) + S2 (20) | 30 | 15.0 | `@track-e` | Carbon High |
| **Track F** (`6×5`) | `CHU-6F1..6F6` — Resilience, Law, Gov. & Crisis | S1 (10) + S2 (20) | 30 | 15.0 | `@track-f` | Carbon High |
| Cross-Track Pool (`4×5`) | Seminars & paper-replication studies (`>= 1` outside own track) | S2 (10) + S3 (10) | 20 | 10.0 | All Tracks | Carbon High |
| Residency | `CHU-701` Graduate Residency / Lab Rotation *(Research or Principal Eng.)* | S3 | 20 | 10.0 | `@track-f` + Chairs | Neon High |
| Thesis / Artifact | `CHU-702` M.Sc. Thesis / Landmark Artifact & Public Defense | S4 | 30 | 15.0 | `@track-f` + Chairs | Carbon High |

---

## Appendix B — `v1.0` → `v1.1` Renumbering Crosswalk & Checklist

Use this crosswalk to prevent **any** stale `v1.0` reference from entering the `v1.1` monorepo:

| Concept / Module | Legacy `v1.0` | Canonical `v1.1` | Notes |
| :--- | :--- | :--- | :--- |
| Summer Forge I / II | `FRG-311` / `FRG-411` (`6` each) | **`FRG-251` / `FRG-351`** (`6` each) | `6–8 wks` at `21–28 h/wk` |
| Project Phoenix I / II | `FRG-412` (`6`) / `FRG-421` (`15`) | **`FRG-412` (`7`) / `FRG-421` (`14`)** | Same `21 ECTS` total (`PHX` bucket) |
| M.Sc. Universal Core | `CHU-511..515` (`30`) + `CHU-521` (`6`) | **`CHU-501..504`** (`20 ECTS`) | Rebalanced with `20 ECTS` cross-track pool |
| M.Sc. Tracks A–F | `CHU-61x..66x` (`36` each) | **`CHU-6A1..6F6`** (`30` each) | `10` in S1 + `20` in S2 |
| M.Sc. Residency / Thesis | `CHU-711` (`18`) / `CHU-721` (`30`) | **`CHU-701` (`20`) / `CHU-702` (`30`)** | Matches ETH/EPFL & Saarland `30-ECTS` thesis norm |
| B.Sc. US CH Policy | `128 CH` (`1.875:1`) vs M.Sc. `60 CH` (`2:1`) | **`120 CH` / `60 CH` / `150 CH` (`2:1`)** | `1.875:1` retained only as footnote |
| Faculty Ratio | `50 / 30 / 20` | **`35 / 30 / 20 / 15`** | Adds `15%` PhD/Postdoc TAs (NL 2026 cost-realistic) |
| Semester Length | `15+1 wks` (`52.5–56.0 h/wk`) | **`18–20 wks` (`42–44 h/wk` peak)** | `40.0 h/wk` 4-yr avg across `168` active wks |
| Cohort 1 Size | `120 B.Sc. + 40 M.Sc.` | **`max. 80 B.Sc. + 40 M.Sc.`** | Tighter early-stage faculty ratio & lab ramp |
| Supply-Chain Level | `SLSA L4` | **`SLSA v1.2` (`Build L0–L3`, `Source Track`)** | Verify exact Source L3/L4 text on `slsa.dev` in Phase 0 |
| EU AI Act High-Risk | Pre-Omnibus Aug 2026 / Aug 2027 | **`2 Dec 2027` (Annex III) / `2 Aug 2028` (Annex I)** | `Reg. (EU) 2026/1744`; `Art. 50` unchanged (`2 Aug` / `2 Dec 2026`) |
| Shadow Transcript | Single `W3C VC / Sigstore` | **Dual: `ELM/EDC` + `Open Badges 3.0 / CLR 2.0`** | Built on `W3C VCDM 2.0` + `BitstringStatusListEntry` |
| CapEx Envelope | `EUR 55M–75M` all-in | **`USD 20.6M` launch / `39.14M–39.3M` full** | **Excludes** building/land/cleanroom-MEP (`~USD 40M–120M`) |
| Viva Annual Load | Unquantified | **`62.7` examiner-h/yr** (`4,200 h / 67`) | Corrected from `v1.1`'s `44.8 h` single-semester sum! |

---

*End of CyberHeaven University (CHU) Master Multi-Agent Orchestration Framework — Edition `v1.1`.*
