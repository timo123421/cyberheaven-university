---
title: "EU Dual-Use Export Compliance & Internal Compliance Programme (Reg. (EU) 2021/821)"
last_verified: "2026-12-29"
---

# EU Dual-Use Export Compliance & Internal Compliance Programme (ICP)

**Binding Legal-Technical Governance for HeavenForge Labs Under Regulation `(EU) 2021/821` and the `20 November 2026` Annex I Replacement.**

Because **Tartarus**, the **Silicon / Photonics Lab**, the **RF / 5G–6G & Orbital Ground Station**, and **Prometheus** work directly at the frontier of vulnerability analysis, hardware fault injection, cryptographic silicon, high-density AI compute, and orbital communications, CyberHeaven University operates an institutional **Internal Compliance Programme (ICP)** anchored in **Regulation `(EU) 2021/821`** (the recast EU Dual-Use Regulation), **Commission Recommendation `(EU) 2021/1700`** (dedicated guidance for universities and research organizations), and **Commission Recommendation `(EU) 2019/1318`** (the seven core ICP elements). Compliance is overseen by CHU's **Ethics & Dual-Use Export Compliance Committee**, which holds **binding veto power** over laboratory projects, visiting-researcher onboarding, and international transfers.

---

## Statutory Baseline (Verified `2026-12-29`)

| Legal Instrument | Operational Significance for CyberHeaven University |
| :--- | :--- |
| **Regulation `(EU) 2021/821`** (EU Dual-Use Recast) | Establishes EU-wide licensing and catch-all controls over export, brokering, technical assistance, transit, and **Intangible Technology Transfers (ITT)** of dual-use goods, software, and technology—including specific **Article 5 cyber-surveillance catch-all** provisions. |
| **Annex I Full Replacement (`20 November 2026`)** | **Commission Delegated Regulation `(EU) 2026/2288`** (OJ L 19 November 2026, in force **20 November 2026**) updating and replacing the entire EU Control List (Annex I to Reg. `(EU) 2021/821`). CHU's Curriculum-CI and Export Compliance Officer reconcile all lab Equipment Classification Numbers (ECNs) against the current Annex I text quarterly. |
| **Commission Recommendation `(EU) 2021/1700`** (Research ICP) | Tailors dual-use ICP governance specifically to academic institutions—balancing academic freedom against export-control exposure across three audiences: university leadership, principal investigators/faculty, and compliance staff. |
| **Commission Recommendation `(EU) 2019/1318`** (7 Core ICP Elements) | Defines the seven auditable governance pillars implemented across HeavenForge: (1) Top-level management commitment, (2) Organizational structure & resources, (3) Training & awareness, (4) Transaction/visitor/ITT screening, (5) Performance review & audits, (6) Recordkeeping & traceability, and (7) Physical & information security. |
| **Dutch Competent Authority (`CDIU` / Ministry of Foreign Affairs)** | Within CHU's Netherlands reference jurisdiction, license applications, formal classification rulings (*indelingsverzoeken*), and catch-all consultations are filed with the *Centrale Dienst voor In- en Uitvoer* (**CDIU**) / Dutch Customs & Ministry of Foreign Affairs. |

---

## Critical Legal-Counsel Caveat: Wassenaar "Intrusion Software"

> [!CAUTION]
> **MANDATORY LEGAL-COUNSEL PRE-COMMISSIONING GATE (CHARTER EDITION `v1.1` §5):**
> Exact **Wassenaar Arrangement** control-list and exemption wording surrounding **"intrusion software"** (Annex I Category 4, e.g., `4A005` / `4D004` / `4E001.c` covering vulnerability-research tooling, command-and-control frameworks, and authorized disclosure exemptions) following the **29th Wassenaar Plenary Meeting (December 2025)** and subsequent EU Annex I incorporation on **20 November 2026** was **NOT covered in verified primary sources** during the `2026-12-29` baseline audit.
>
> **Binding Operational Rule:** CyberHeaven University MUST obtain formal written sign-off from independent specialist Dutch/EU export-control legal counsel—and, where ambiguous, a binding classification ruling from **CDIU**—**prior to commissioning** advanced vulnerability-research laboratories in [Tartarus](tartarus.md), [Silicon/Photonics](silicon-photonics.md), `ELC-402`, `ELC-410`, or M.Sc. Track E (`CHU-6E1..6E6`). No faculty member or student may self-certify an "intrusion software" exemption without written Compliance Officer clearance.

---

## HeavenForge Annex I Touchpoints & Academic Exemption Boundaries

### 1. Lab-by-Lab Dual-Use Classification Map

| HeavenForge Lab | Primary Annex I Control Categories (Screening Focus) | Typical Controlled Risk Triggers |
| :--- | :--- | :--- |
| [**Tartarus Tier-4 Range**](tartarus.md) | **Category 4** (Computers / Intrusion-Related Software & Technology); **Art. 5** Cyber-Surveillance Catch-All | Automated vulnerability-exploitation frameworks, zero-day PoV harnesses crossing outside air-gap, remote access/C2 emulation tooling |
| [**Silicon / Photonics Lab**](silicon-photonics.md) | **Category 3** (Electronics, Semiconductor Test & Lithography/Radiation-Hardened Tech); **Category 5 Part 2** (Information Security / Cryptanalysis) | Advanced non-public optical/laser fault-injection recipes against hardened secure elements, proprietary RTL for high-assurance cryptanalytic hardware |
| [**RF / 5G–6G & Orbital Station**](rf-orbital.md) | **Category 5 Part 1 & 2** (Telecom / Crypto); **Category 7** (Navigation / GNSS); **Category 9** (Aerospace & Spaceborne Comms) | Wideband SDR jamming/spoofing waveforms, space-qualified telecommand encryption modules, directional phased-array firmware |
| [**Prometheus Sovereign AI**](prometheus-ai.md) | **Category 3 & 4** (High-Performance Computing / Advanced Accelerators & Interconnects); **Category 5 Part 2** | Remote cross-border API/SSH access by restricted end-users to advanced GPU clusters or dual-use autonomous vulnerability-discovery (CRS) pipelines |
| [**OT/ICS & Mobility Twin**](ot-ics-mobility.md) & [**Foundry**](formal-foundry.md) | **Category 5 Part 2** (HSMs / Strong Cryptography); **Category 7 & 9** (Autonomous UAV/Guidance) | Custom non-public cryptographic modules or autonomous flight-control algorithms exceeding civilian public-domain parameters |

### 2. Understanding the Two Academic Exemptions (and Where They Stop!)
Under the **General Technology Note (GTN)** and **General Software Note (GSN)** of Annex I to Regulation `(EU) 2021/821`, two exemptions protect legitimate university scholarship — **but neither is a blanket immunity**:

1. **Basic Scientific Research (`GTN`):** Exempts experimental or theoretical work undertaken *principally to acquire new knowledge of the fundamental principles of phenomena or observable facts*, **not primarily directed towards a specific practical aim or objective**. Applied engineering projects (e.g., building a deployable exploit harness, an industrial-grade fault-injection rig for a specific commercial chip, or a weaponized drone controller) **do NOT qualify** as basic scientific research.
2. **In the Public Domain (`GTN / GSN`):** Exempts technology or software made available without restrictions upon further dissemination (copyright restrictions do not remove public-domain status). **Critical Timing Trap:** Unpublished manuscripts, private Git repositories, internal lab wiki pages, and embargoed zero-day vulnerability disclosures are **NOT in the public domain** until actually published—meaning emailing a draft paper or granting non-EU cloud/Git access to controlled unpublished technology constitutes a regulated **Intangible Technology Transfer (ITT)**!

---

## Intangible Technology Transfer (ITT) & Visiting Researcher Screening Workflow

Under Regulation `(EU) 2021/821`, an export does not require shipping a physical crate across a customs border: **Intangible Technology Transfers (ITT)** occur via Git pushes, email attachments, video-conference screen shares, cloud storage links, remote SSH access to [Prometheus](prometheus-ai.md), or **technical assistance / on-campus instruction** to non-EU visiting researchers under specific catch-all or embargoed-destination rules.

```mermaid
flowchart TB
    START["Trigger Event:<br/>New Lab Project, Non-EU Visiting Researcher,<br/>External Collaboration, Remote Access, or Publication"] --> ECN["Step 1: Technical Classification<br/>Check Annex I (20 Nov 2026 List) + Art. 5 Cyber-Surveillance"]

    ECN -->|"Not Controlled & No Catch-All"| CLEAR1["Record Classification Memo -> Proceed"]
    ECN -->|"Potentially Listed / Dual-Use"| EXEMPT{"Step 2: Does GTN/GSN<br/>Exemption Strictly Apply?<br/>(Basic Research OR Already Public Domain)"}

    EXEMPT -- "Yes (Verified in Writing)" --> SANCT{"Step 3: EU Sanctions &<br/>End-Use Catch-All Check<br/>(Reg. 2021/821 Art. 4-5)"}
    EXEMPT -- "No (Applied / Unpublished / Intrusion SW)" --> COUNSEL{"Step 4: Intrusion Software or<br/>Unverified Wassenaar Scope?"}

    COUNSEL -- "Yes" --> LEGAL["Mandatory External Export-Counsel<br/>& CDIU Ruling Gate (Hard Hold)"]
    COUNSEL -- "No" --> ITT["Step 5: ITT & Visitor Access Assessment<br/>(Destination, Nationality/Affiliation, Cloud/Git Scope)"]

    SANCT -- "Hit / Red Flag" --> VETO["Ethics & Export Compliance Committee<br/>BINDING VETO / CDIU Escalation"]
    SANCT -- "Clear" --> PROCEED["Proceed with Open-Science Publication & Audit Log"]

    LEGAL --> LICENSE{"CDIU Individual / Global /<br/>EU General Export Auth<br/>(EUGEA) Required?"}
    ITT --> LICENSE

    LICENSE -- "License Required" --> APPLY["File CDIU Application + Enforce Air-Gap /<br/>Compartmentalized Access Until Permit Granted"]
    LICENSE -- "Cleared / Authorized" --> MONITOR["Grant Scoped Access + 5-Year Immutable Audit Record"]
```

---

## The Seven Pillars of CHU's Research ICP (`Rec. (EU) 2021/1700`)

1. **Top-Level Management Commitment:** The Executive Board and Academic Senate publish an annual Dual-Use Compliance Charter affirming that export compliance overrides grant deadlines, conference embargoes, and commercial partnerships.
2. **Governance & Binding Veto:** The **Ethics & Dual-Use Export Compliance Committee** (chaired by a designated Export Compliance Officer reporting independently of academic departments) holds binding veto power over lab onboarding, M.Sc. Track C/E thesis proposals (`CHU-504`, `CHU-702`), and Project Phoenix releases (`FRG-412`).
3. **Mandatory Training & Curriculum Integration:** Every B.Sc. student completes statutory dual-use training in `GLP-321` (*Geopolitics, Dual-Use Controls & Epistemic Security*) and every M.Sc. entrant completes `CHU-504` (*Research Methods, Ethics & Dual-Use Governance*) before receiving elevated HeavenForge lab privileges.
4. **Visitor, Admission & Transaction Screening:** All visiting non-EU researchers, foreign research partners, procurement vendors, and cross-border remote-access requests undergo automated EU Consolidated Financial Sanctions, military end-use (`Art. 4`), and cyber-surveillance (`Art. 5`) screening prior to badge or SSH key issuance.
5. **Technical & Physical Compartmentalization:** Controlled unpublished research repositories remain physically air-gapped inside HeavenForge Zone A or segregated on sovereign campus Git servers inside the [Foundry](formal-foundry.md), blocking accidental ITT via third-party non-EU cloud SaaS or external LLM APIs.
6. **Coordinated Disclosure Alignment:** Vulnerability discoveries affecting open-source or third-party systems follow the **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** workflow (`SEC-421`, `CHU-6E6`), pre-screened for export licensing whenever cross-border transfer of unpatched Proof-of-Vulnerability artifacts occurs prior to public disclosure.
7. **Audit, Recordkeeping & Continuous Refresh:** All classification memos, visitor screenings, and CDIU licenses are archived immutably for a minimum of **five years** (exceeding Regulation `(EU) 2021/821` Art. 27 retention minimums), audited annually by external export counsel, and synchronized with Annex I amendments through CHU's quarterly 18% Living Syllabus CI.

---

## References & Bibliography

- European Commission. (2019, July 30). *Commission Recommendation (EU) 2019/1318 on internal compliance programmes for dual-use trade controls under Council Regulation (EC) No 428/2009*. *Official Journal of the European Union*, L 205/15.
- European Commission. (2021, September 15). *Commission Recommendation (EU) 2021/1700 on internal compliance programmes for controls of research involving dual-use items under Regulation (EU) 2021/821*. *Official Journal of the European Union*, L 338/1.
- European Parliament and Council of the European Union. (2021, May 20). *Regulation (EU) 2021/821 setting up a Union regime for the control of exports, brokering, technical assistance, transit and transfer of dual-use items (recast)* (including the Annex I replacement via *Commission Delegated Regulation (EU) 2026/2288*, effective 20 November 2026). *Official Journal of the European Union*, L 206/1.
- Linux Foundation. (2024–2026). *Guide to Coordinated Vulnerability Disclosure for Open Source Software Projects*. OpenSSF / Linux Foundation.
- van Uden, A., & van den Eeden, C. A. J. (2022). *De hackbevoegdheid in de praktijk* (WODC Cahier 2022-8; Section 2.3.5 on *known-unknown* vulnerability disclosure equities). Ministry of Justice and Security, The Hague, Netherlands.
