---
title: "International Qualification Frameworks Crosswalk (ENISA ECSF, NIST NICE v2.2.0, CS2023 & EUCC)"
section: "institution"
last_verified: "2026-12-29"
---

# International Qualification Frameworks Crosswalk (`ENISA ECSF`, `NIST NICE v2.2.0`, `ACM/IEEE CS2023` & `EUCC`)

To guarantee seamless mobility across European Union regulatory frameworks, North American employers, and international security-evaluation laboratories, CyberHeaven University (**CHU**) maintains a **machine-readable crosswalk mapping all `115` registered units** (`47` B.Sc. ASCE + `4` Qualifying Gates + `12` Electives + `3` EAC Physics + `49` M.Sc. FCAD) in [`ecsf-nice-cs2023-eucc.json`](ecsf-nice-cs2023-eucc.json).

---

## 1. ENISA ECSF (`12` Role Profiles) & `EN 16234-1` (`e-CF`) Coverage Matrix

The **ENISA European Cybersecurity Skills Framework (ECSF)** defines `12` canonical European cybersecurity role profiles linked directly to the `41` ICT competences (`A.1–E.9`, proficiency levels `e-1` through `e-5`) of European Standard **`EN 16234-1` (e-CF)**. CHU achieves **`12 / 12` (`100%`) profile coverage** across the `115`-unit catalog, engineered so that ENISA's planned late-2026 skills-level revision ingests cleanly via quarterly Git Curriculum-CI:

| ECSF ID | Canonical ENISA ECSF Role Profile | Core `e-CF` (`EN 16234-1`) Competences | CHU Units Mapped (`115` Total) | Signature CHU Anchor Units |
| :-: | :--- | :--- | :---: | :--- |
| `ECSF-1` | **Chief Information Security Officer (CISO)** | `A.1`, `D.1`, `E.3`, `E.8`, `E.9` | `10` | `GLP-122`, `SEC-411`, `GLP-411`, `GLP-421`, `GATE-IV`, `CHU-501`, `CHU-6F2/6F3/6F5`, `CHU-6S2` |
| `ECSF-2` | **Cyber Incident Responder** | `B.3`, `C.4`, `E.3`, `E.8` | `10` | `NET-121`, `FRG-251`, `SEC-311`, `SEC-312`, `GLP-411`, `SYS-421`, `GATE-III`, `ELC-409`, `CHU-6E2`, `CHU-6F5` |
| `ECSF-3` | **Cyber Legal, Policy & Compliance Officer** | `D.1`, `D.8`, `E.3`, `E.8`, `E.9` | `18` | `GLP-111/221/321/411/421`, `SEC-322`, `GATE-II`, `ELC-406`, `CHU-504`, `CHU-6B5/6B6`, `CHU-6E6`, `CHU-6F1/6F2/6F4/6F5/6F6`, `CHU-6S4` |
| `ECSF-4` | **Cyber Threat Intelligence Specialist** | `A.7`, `D.7`, `D.10`, `E.3` | `8` | `STA-211`, `SEC-312`, `GLP-321`, `ELC-410`, `CHU-501`, `CHU-6A5`, `CHU-6E4`, `CHU-6F4` |
| `ECSF-5` | **Cybersecurity Architect** | `A.5`, `A.6`, `B.6`, `D.1`, `E.8` | `50` | `SEC-111/221/321/411`, `SYS-211/221/311/321/322`, `PRG-211/221/321`, `AIS-411`, `FRG-412/421`, Tracks A–F, `CHU-701/702` |
| `ECSF-6` | **Cybersecurity Auditor** | `B.3`, `D.2`, `E.6`, `E.8`, `E.9` | `15` | `SEC-211/321/322/421`, `GATE-IV`, `ELC-405`, `CHU-502`, `CHU-6A4`, `CHU-6B4`, `CHU-6C5`, `CHU-6D3`, `CHU-6E5`, `CHU-6F6`, `CHU-6S1`, `CHU-702` |
| `ECSF-7` | **Cybersecurity Educator** | `D.3`, `D.9`, `D.10` | `5` | `GLP-111`, `ELC-411`, `CHU-500`, `CHU-504`, `CHU-6S3` |
| `ECSF-8` | **Cybersecurity Implementer** | `B.1`, `B.2`, `B.4`, `B.6`, `C.2`, `C.5` | `35` | `PRG-111/121/122/211`, `SYS-111/211/221/322/421`, `NET-121/211`, `SEC-221/321`, `FRG-251/421`, `CHU-6A3/6A6`, `CHU-6B2`, `CHU-6C2/6C4`, `CHU-6D2/6D4/6D6`, `CHU-6E5`, `CHU-701` |
| `ECSF-9` | **Cybersecurity Researcher** | `A.7`, `A.9`, `B.3`, `D.7`, `D.10` | `63` | `MTH-111..221`, `STA-121/311`, `PRG-221/321`, `AIS-221/311/411`, `SYS-311/321`, `SEC-322`, `FRG-351/412/421`, Tracks A–E, `CHU-701/702` |
| `ECSF-10` | **Cybersecurity Risk Manager** | `A.3`, `D.1`, `E.1`, `E.3`, `E.8` | `12` | `SEC-111`, `STA-121/211/311`, `GLP-122/221/421`, `GATE-III`, `CHU-501`, `CHU-6E6`, `CHU-6F3`, `CHU-6S2` |
| `ECSF-11` | **Digital Forensics Investigator** | `B.3`, `B.5`, `C.4`, `D.7`, `D.10` | `5` | `SEC-312`, `GATE-III`, `ELC-410`, `CHU-6E3`, `CHU-6E4` |
| `ECSF-12` | **Penetration Tester** | `B.3`, `B.5`, `E.3`, `E.8` | `11` | `PRG-121`, `SEC-211/311/421`, `GATE-II`, `ELC-402/405`, `CHU-6A1`, `CHU-6C1`, `CHU-6E1/6E2` |

*(Note: Multi-domain courses naturally map to 2–3 complementary ECSF profiles, reflecting CHU's Six Pillars and Five-Phase Loop.)*

---

## 2. NIST NICE Framework `v2.2.0` (`NIST SP 800-181r1`) Coverage

Beneath the 12 European ECSF profiles, CHU binds every unit to fine-grained **NIST NICE Framework `v2.2.0`** Work Roles across all **five streamlined categories** (`DD`, `IO`, `PD`, `OG`, `IN`)—explicitly including newly added roles **`DD-WRL-009` (OT Cybersecurity Engineering)** and **`OG-WRL-017` (Cybersecurity Supply Chain Risk Management, new in `v2.2.0`)**:

| NICE `v2.2.0` Category | Category Name | CHU Units Mapped | Key Mapped Work Role IDs |
| :-: | :--- | :---: | :--- |
| **`DD`** | **Design and Development** | `91` | `DD-WRL-001` (Architecture), `DD-WRL-003` (Secure Software Dev), `DD-WRL-004` (Secure Systems Dev), `DD-WRL-005` (Software Security Assessment), `DD-WRL-007` (Systems Testing & Eval), `DD-WRL-008` (Tech R&D), `DD-WRL-009` (OT Cybersecurity Eng.) |
| **`OG`** | **Oversight and Governance** | `48` | `OG-WRL-001` (COMSEC), `OG-WRL-002` (Policy & Planning), `OG-WRL-006` (Legal Advice), `OG-WRL-007` (Executive Leadership), `OG-WRL-008` (Privacy Compliance), `OG-WRL-012` (Security Control Assessment), `OG-WRL-014` (Systems Security Mgmt), `OG-WRL-017` (C-SCRM) |
| **`PD`** | **Protection and Defense** | `36` | `PD-WRL-001` (Defensive Cybersecurity), `PD-WRL-002` (Digital Forensics), `PD-WRL-003` (Incident Response), `PD-WRL-004` (Infra Support), `PD-WRL-005` (Insider Threat), `PD-WRL-006` (Threat Analysis), `PD-WRL-007` (Vulnerability Analysis) |
| **`IO`** | **Implementation and Operation** | `16` | `IO-WRL-001` (Data Analysis), `IO-WRL-004` (Network Operations), `IO-WRL-005` (Systems Administration) |
| **`IN`** | **Investigation** | `4` | `IN-WRL-001` (Cybercrime Investigation), `IN-WRL-002` (Digital Evidence Analysis) |

---

## 3. ACM/IEEE-CS/AAAI `CS2023` Knowledge Area Alignment

In **CS2023**, the **Security Knowledge Area (`SEC`)** specifies **`43` core instructional hours** (Gamma version; May 2023 draft listed `33 + 28` shared hours). *(Note: specific post-CS2023 `CSEC2017+` revisions were absent from verified 2026 sources and are not assumed.)* CHU's B.Sc. ASCE alone delivers **`46 ECTS` (`1,288` total effort hours)** of dedicated `SEC` modules plus pervasive security integration across `112` of `115` total catalog units (`SEC`), alongside deep coverage of `SEP` (`36` units), `MSF` (`30`), `SE` (`30`), `AI` (`20`), `AR` (`20`), `NC` (`19`), `OS` (`17`), `SF` (`16`), `FPL` (`14`), `PDC` (`8`), `AL` (`6`), `HCI` (`2`), `DM` (`1`), and `SDF` (`1`).

---

## 4. EUCC (`Commission Implementing Regulation (EU) 2024/482`) Assurance Alignment

Adopted on **31 January 2024** under the **EU Cybersecurity Act (`Reg. (EU) 2019/881`)** and fully applicable across all EU Member States since **27 February 2025**, the **European Common Criteria-based cybersecurity certification scheme (`EUCC`)** harmonizes ICT product certification across Europe. While the EU Cybersecurity Act establishes three statutory assurance tiers (**`Basic`**, **`Substantial`**, **`High`**), **EUCC operational certificates specifically target `Substantial` (`AVA_VAN.1–2`) and `High` (`AVA_VAN.3–5`)** assurance levels.

Across all `115` mapped CHU units in [`ecsf-nice-cs2023-eucc.json`](ecsf-nice-cs2023-eucc.json):
- **`High` (`AVA_VAN.3–5` / Formal `ADV` / Hardware Physical / `ALC` Supply Chain):** **`59` units** — anchored by `SEC-322` (explicit EUCC evaluation lab), `SYS-211` (`seL4`), `PRG-221` (`Rocq 9.3.0`/`Verus`/`Lean 4`), `SYS-311`/`321` (TEEs, DPA/EMFI, `CHERIoT`), `SEC-321` (`SLSA v1.2`), `FRG-412`/`421`, and M.Sc. Tracks A–E.
- **`Substantial` (`AVA_VAN.1–2` / Operational & Regulatory):** **`37` units** — covering systems hardening, networking, DFIR, regulatory readiness (`GLP-221/321/411/421`), and Track F compliance.
- **`Basic` (EU Cybersecurity Act Baseline):** **`12` units** — introductory security foundations, economics, governance, and diagnostic gates (`GATE-I`, `CHU-500`).
- **`Foundational` (Pre-EUCC Math & EAC Natural Science):** **`7` units** — pure math, probability, and optional ABET EAC physics (`MTH-111/112/211`, `STA-121`, `PRG-111`, `PHY-131/231`).

---

## 5. Note on US NSA/DHS `NCAE-C` Designations

As documented in `docs/charter/v1.1-en.md` §4 and §10, the US **NSA/DHS National Centers of Academic Excellence in Cybersecurity (`NCAE-C`: `CAE-CD`, `CAE-R`, `CAE-CO`)** program—held jointly by US peers such as CMU INI—is legally restricted to accredited **United States** institutions. CHU incorporates `NCAE-C` Knowledge Units purely as an **informal transatlantic design reference** to support visiting-semester credit transfers with US partner universities; CHU never claims formal `NCAE-C` status.

---

## 6. Multi-Framework Crosswalk Pipeline

```mermaid
flowchart LR
    YML["registry/courses.yaml<br/>(115 Authoritative Units)"] --> JSON["ecsf-nice-cs2023-eucc.json<br/>(Schema v1.1.0 · Validated JSON)"]
    JSON --> ECSF["ENISA ECSF (12/12 Profiles)<br/>+ EN 16234-1 e-CF (A.1-E.9)"]
    JSON --> NICE["NIST NICE v2.2.0<br/>(5 Categories: DD, IO, PD, OG, IN)"]
    JSON --> CS["ACM/IEEE CS2023<br/>(15 KAs · 112 Units Touch SEC)"]
    JSON --> EUCC["EUCC Reg. (EU) 2024/482<br/>(59 High · 37 Substantial · 12 Basic · 7 Found.)"]
    ECSF & NICE & CS & EUCC --> VC["Shadow Transcript Badge Metadata<br/>(ELM/EDC + Open Badges 3.0 / CLR 2.0)"]
```
