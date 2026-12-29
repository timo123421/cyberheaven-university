---
title: "CHU Adversarial Covenant, Dual-Use Ethics & Responsible Disclosure"
section: "institution"
last_verified: "2026-12-29"
---

# CHU Adversarial Covenant, Dual-Use Ethics & Responsible Disclosure

Teaching kernel vulnerability research (`SEC-211`, `ELC-402`, `CHU-6E1`), autonomous Cyber Reasoning Systems (`AIS-311`, `AIS-411`, Track A), hardware/optical fault injection (`SYS-321`, `CHU-6C1`), and RF/orbital communications security (`NET-211`, `CHU-6C6`) carries profound legal and societal responsibility. CyberHeaven University (**CHU**) refuses both extremes: neither censoring defensive scientific inquiry nor permitting reckless offensive experimentation.

Every enrolled student, faculty member, Professor of Practice, teaching assistant, and visiting researcher MUST execute the legally binding **CHU Adversarial Covenant** before receiving credentials for any HeavenForge laboratory or campus compute cluster.

---

## 1. The Four Constitutional Clauses of the CHU Adversarial Covenant

### Clause A — Absolute Scope Containment & Zero Tolerance
- **Strictly Scoped Environments & White-Team Control:** All offensive analysis, fault injection, RF probing, fuzzing, and adversary-emulation activities occur **exclusively** inside physically or logically isolated, explicitly scoped **HeavenForge Labs** (*Tartarus* Tier-4 air-gapped range, Faraday-shielded RF anechoic chamber, shielded Silicon/OT benches, or written-consent partner testbeds authorized by the Ethics & Dual-Use Export Compliance Committee). Live adversary-emulation drills enforce the Dutch public-sector **Red / Blue / White Team (*spelleiding*)** non-competitive control model, bounded `1–2` threat-led scenario scopes, and documented deconfliction stop-conditions (CIP, 2021).
- **Zero Tolerance Outside Scope:** Any unauthorized scanning, probing, exploitation, credential testing, or traffic interference targeting campus production IT, student devices, or external third-party infrastructure triggers **immediate administrative suspension**, revocation of Shadow Transcript good-standing attestations, disciplinary review by the Ethics Committee, and **mandatory reporting to competent authorities** where conduct implicates criminal offenses under Dutch computer-crime law (*Wet Computercriminaliteit III* / Dutch Penal Code Art. 138ab Sr) or **EU Directive 2013/40/EU**.

### Clause B — Linux Foundation Coordinated Vulnerability Disclosure (CVD) & Legal Clinic
- **Mandatory CVD Protocol:** Whenever authorized research—such as *Summer Forge* open-source hardening (`FRG-251`/`FRG-351`), `SEC-421`, Project Phoenix (`FRG-421`), or M.Sc. thesis work (`CHU-702`)—uncovers a real-world vulnerability in open-source or commercial software, signers MUST follow the **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** guidelines (consistent with DARPA AIxCC open-source governance and **ISO/IEC 29147**).
- **Zero Unilateral Weaponization or Hoarding:** Signers may never sell, broker, hoard, or publicly drop unpatched zero-day exploits. Every disclosure package pairs root-cause analysis with reproducible synthetic Proofs-of-Vulnerability (`PoV`), defensive detection rules, and—where feasible—a verified patch.
- **In-House Coordinated Disclosure Legal Clinic:** CHU maintains dedicated legal counsel to verify vendor Safe Harbor policies, manage embargo clocks (harmonized with **EU CRA Article 14** `24h/72h/14d` active-exploitation reporting and **Article 24(3)** OSS Steward obligations effective 11 Dec 2027), and shield student researchers from retaliatory legal threats.
- **Lessons from Dutch Statutory Disclosure Practice:** Empirical evaluation of Dutch lawful-hacking powers under *Wet Computercriminaliteit III* (`Art. 126nba/126uba/126zpa Sv`) highlights the persistent tension between handling *known-unknown* vulnerabilities and fulfilling the statutory duty to report flaws to vendors to protect the public ecosystem (van Uden & van den Eeden, 2022). As a civilian academic university—not a state intelligence or law-enforcement body—CHU resolves this tension unequivocally in favor of **timely public-interest coordinated disclosure and ecosystem defense**.

### Clause C — Dual-Use Export Pre-Screening (`EU 2021/821`) & AI Misuse Review
- **EU Dual-Use Regulation (`Reg. (EU) 2021/821`):** All research projects, cross-border datasets, lab courseware, and visiting researcher attachments involving hardware fault injection, cryptanalysis, RF/satellite equipment, or vulnerability-research tooling undergo mandatory pre-screening by the **Ethics & Dual-Use Export Compliance Committee** against the **20 November 2026** full replacement of **Annex I**.
- **Intangible Technology Transfers (`ITT`):** Electronic sharing of controlled design files, RTL, or dual-use methodology with non-EU collaborators or visiting researchers outside the EU requires formal Internal Compliance Programme (`ICP`) clearance—respecting basic scientific research and public-domain exemptions while strictly honoring export-licensing limits. *(Note: exact Wassenaar exemption scope for "intrusion software" following the December 2025 29th Plenary requires outside EU/NL export-counsel confirmation prior to commissioning Track E and Tartarus-external research partnerships.)*
- **Horizon Europe AI-Misuse Ethics Reference:** Projects involving autonomous Cyber Reasoning Systems, agentic tooling, or foundation-model red teaming undergo pre-deployment misuse review modeled on Horizon Europe ethics-appraisal standards and **AIVD/NBV** secure AI engineering criteria (AIVD/NBV, 2023).

### Clause D — Personal Human Accountability for AI Agents & Autonomous CRS
- **No Algorithmic Liability Shield:** Reflecting the December 2026 ISC2 Workforce Study finding that **`64%`** of cybersecurity professionals are held personally accountable when AI advice fails, the CHU Adversarial Covenant establishes **non-delegable human legal, academic, and ethical liability** for every command, fuzzing payload, patch, disclosure memo, or network action executed by an LLM, coding agent, or autonomous CRS under a signer's authority.
- **Mandatory Auditability:** Every `Tier 1` autonomous agent or CRS run MUST execute inside a capability-bounded sandbox (`ACS`/`AgBOM` policy monitor) with complete signed prompt/tool-call logs preserved for independent audit. *"The agent hallucinated"* or *"the CRS acted autonomously"* is never an admissible defense.

---

## 2. Dual-Use Screening & Coordinated Disclosure Decision Workflow

```mermaid
flowchart TD
    START["Student / Faculty Project, Lab or Finding<br/>(Summer Forge, SEC-421, Track E, Phoenix, M.Sc.)"] --> SCOPE{"Strictly Inside<br/>Scoped HeavenForge<br/>or Authorized OSS?"}
    SCOPE -- "No (Unauthorized External)" --> HALT["IMMEDIATE SUSPENSION<br/>Ethics Tribunal + Statutory Reporting"]
    SCOPE -- "Yes" --> DUAL{"Touches EU 2021/821<br/>Annex I (20 Nov 2026)<br/>or ITT / AI Misuse?"}
    DUAL -- "Yes" --> EED["Ethics & Dual-Use Export Committee<br/>Formal Pre-Screening"]
    EED -- "BINDING VETO" --> BLOCK["Project Halted / Redesigned<br/>to Strictly Synthetic Defensive Scope"]
    EED -- "Cleared w/ Guardrails" --> DISC{"Real-World 0-Day /<br/>OSS Bug Found?"}
    DUAL -- "No (Basic Science / Public Domain)" --> DISC
    DISC -- "Yes" --> CVD["Coordinated Disclosure Legal Clinic<br/>Linux Foundation CVD + CRA Art. 14/24(3) Check<br/>(PoV + Patch + Embargo Coordination)"]
    DISC -- "No (Synthetic Lab Only)" --> LOG["Signed Git + Tier 1 Agent Audit Log<br/>Human Sign-Off & Grading"]
    CVD --> PUB["Post-Embargo Public Advisory<br/>& Shadow Transcript Verification"]
```

---

## 3. Humane Endurance, Anti-Burnout Safeguards & Sovereign Engineer Oath

Ethical engineering encompasses how organizations treat defenders as well as how they treat external systems. Cybersecurity operations suffer severe burnout and attrition from "always-on hero culture," which in turn degrades cognitive vigilance and triggers human error (Cappelli, Moore, & Trzeciak, 2012).

1. **Legally Enforced Rest Cycles:** During **Qualifying Gate III** (48-hour *Tartarus* crisis crucible) and **Aegis Commons** 24/7 SOC rotations, CHU enforces **mandatory protected 7-hour sleep windows**, structured shift-handoff checklists, and rotating command authority. Teams **lose rubric points** for allowing fatigued operators to push past physiological safety limits.
2. **Blameless Technical Post-Mortems vs. Willful Negligence:** Honest engineering errors inside scoped labs are analyzed via blameless post-mortems (preventing hindsight bias per Heuer, 1999); deliberate scope violations, falsified provenance logs, or concealed AI usage face strict disciplinary sanctions.
3. **The Sovereign Engineer Oath (Conferred at Qualifying Gate IV):** Modeled on the Hippocratic tradition and the Canadian Ritual of the Calling of an Engineer (Iron Ring), graduating B.Sc. and M.Sc. cohorts publicly affirm four commitments:
   - To prioritize human physical safety, privacy, epistemic truth, and critical-infrastructure resilience over convenience or commercial expediency;
   - To disclose vulnerabilities responsibly and never weaponize technical mastery against civilian populations;
   - To report systemic risks, unverified assumptions, and algorithmic failures truthfully to boards, courts, and regulators;
   - To accept personal professional accountability for every autonomous system and line of code deployed under their signature.

---

## 4. Bibliography & Legal References

- Algemene Inlichtingen- en Veiligheidsdienst (AIVD) / Nationaal Bureau voor Verbindingsbeveiliging (NBV). (2023, February). *AI-systemen: ontwikkel ze veilig*. Ministry of the Interior and Kingdom Relations (BZK), The Hague.
- Cappelli, D. M., Moore, A. P., & Trzeciak, R. F. (2012). *The CERT Guide to Insider Threats*. Addison-Wesley / Carnegie Mellon SEI.
- European Parliament and Council of the European Union. (2013). *Directive 2013/40/EU on attacks against information systems*. Official Journal of the European Union.
- European Parliament and Council of the European Union. (2021). *Regulation (EU) 2021/821 (EU Dual-Use Regulation)*, including Annex I replacement via *Commission Delegated Regulation (EU) 2026/2288* (in force 20 November 2026). Official Journal of the European Union.
- European Parliament and Council of the European Union. (2024). *Regulation (EU) 2024/2847 (Cyber Resilience Act — CRA)*, Articles 14 and 24(3). Official Journal of the European Union.
- Heuer, R. J., Jr. (1999). *Psychology of Intelligence Analysis*. Center for the Study of Intelligence, Central Intelligence Agency, Washington, DC.
- ISC2. (2026, December). *ISC2 Cybersecurity Workforce Study 2026*. Clearwater, FL.
- Linux Foundation / OpenSSF. *Coordinated Vulnerability Disclosure (CVD) Guide for Open Source Projects*.
- Centrum Informatiebeveiliging en Privacybescherming (CIP). (2021, October). *Whitepaper Red teaming in de praktijk: Oefenen met een realistische digitale aanval* (Version 1.3). Commissioned by the Ministerie van Binnenlandse Zaken en Koninkrijksrelaties (Dutch Ministry of the Interior and Kingdom Relations), The Hague.
- van Uden, A., & van den Eeden, C. A. J. (2022). *De hackbevoegdheid in de praktijk: Een empirisch onderzoek naar de uitvoering van de hackbevoegdheid (artikelen 126nba, 126uba, 126zpa Sv)* (WODC Cahier 2022-8). Ministry of Justice and Security, The Hague.
