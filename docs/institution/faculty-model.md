---
title: "Four-Tier Faculty Model & European Compensation Realism"
section: "institution"
last_verified: "2026-12-29"
---

# Four-Tier Faculty Model & European Compensation Realism

> [!IMPORTANT]
> **Personnel Naming & Salary Data Policy:** Consistent with CHU's Founding Charter rules, this document uses **institutional role titles exclusively**—zero real living individuals are named or invented as future CHU faculty, deans, or fellows. All Netherlands 2026 compensation figures below are explicitly labeled as **secondary salary-aggregator and recruiter-guide estimates**; official Dutch **CAO Nederlandse Universiteiten** full-professor scales (`H1`/`H2`) were absent from the CAO excerpts verified in the December 2026 audit and must be confirmed directly with Universiteiten van Nederland (UNL) prior to binding employment offers.

---

## 1. Confronting the 2026 Netherlands Academic–Market Salary Gap

A new Western European engineering university (reference jurisdiction: Netherlands, 2026) cannot recruit world-class kernel maintainers, cryptographers, autonomous-CRS architects, and EU cyber-law practitioners while pretending public academic pay matches private Tier-1 total compensation. The December 2026 benchmark below compares Dutch academic salaries against comparable private cybersecurity roles using **secondary 2026 aggregators and recruitment guides**:

| Academic Role (NL 2026, Secondary Aggregator) | Gross Base (`EUR`) | Indicative Employer Cost (`+30%`)* | Comparable Market Role (2026 Recruiter Guides) | Market Gross Band (`EUR`) | Market Gap vs. Academic |
| :--- | :---: | :---: | :--- | :---: | :---: |
| Assistant Professor / Tenure-Track | `€69,642` | `~€90,535` | Medior / Senior Cybersecurity Engineer (NL) | `€65,000–€100,000` (base) | `-6.7%` to `+43.6%` |
| Associate Professor | `€80,406` | `~€104,528` | Senior Cloud / AI Security Engineer (NL) | `€85,000–€130,000` (base) | `+5.7%` to `+61.7%` |
| Full Professor (NL avg.; UvA ref. `€87,126`) | `€101,406` | `~€131,828` | Senior Enterprise Security Architect (NL) | `€120,000–€145,000` (mid `€132.5K`) | `+30.7%` |
| Clinical Professor / Professor of Practice | `€116,712` | `~€151,726` | Senior AI Security Architect (NL) | `€110,000–€140,000` (mid `€125K`) | `+7.1%` |
| Full Professor (NL avg.) | `€101,406` | `~€131,828` | Staff / Lead AI & Security (Tier 1: CH/UK/NL) | `€150,000–€210,000+` (total comp, mid `€180K`) | **`+77.5%`** *(note: base vs. total comp)* |

*\*Notes on Dutch Payroll Structure & Global Context:*
- **Employer Social Charges:** Statutory Dutch employer charges (pension/ABP, social security, holiday allowance/end-of-year adjustments) typically add **`~28–32%`** above gross base salary (`+30%` illustrative midpoint shown above).
- **International Recruitment (`30%` Ruling):** For qualified international hires relocating to the Netherlands, the statutory **Dutch `30%` tax ruling** (subject to prevailing national fiscal thresholds) materially improves net take-home competitiveness against Swiss, UK, and US offers.
- **US Total-Compensation Benchmark (Secondary Context):** An external 2026 Rust compensation guide cites `$185,000–$380,000+` total compensation for senior US infrastructure/security engineers (e.g., Cloudflare), illustrating why attempting to outbid hyperscalers on 100% full-time cash base salaries would bankrupt a European startup university.

---

## 2. The Four-Tier `35 / 30 / 20 / 15` Faculty Architecture

To solve the talent-vs-budget equation structurally—updating early `v1.0` assumptions into a cost-realistic Dutch/European operating model—CHU distributes teaching, research, and laboratory leadership across **four complementary tiers**:

```mermaid
flowchart TB
    FAC["CHU Steady-State Examiner Pool<br/>67 Examiners @ 800 Students (11.94:1 Ratio)"]
    T1["Tier 1: Tenure-Track & Full Research Faculty (35% | ~23 FTE)<br/>MTH, STA, Formal Methods, PQC, Adversarial ML<br/>Full-time + <=20% Advisory Day + Open-IP Spin-Out"]
    T2["Tier 2: Professors of Practice & Resident Architects (30% | ~20 FTE equiv.)<br/>Active CISOs, Kernel Maintainers, CERT & CRS Leads<br/>0.2-0.6 FTE Dual Appointments @ Market Part-Time Rates"]
    T3["Tier 3: Interdisciplinary Legal, Policy & Red-Team Fellows (20% | ~14 FTE equiv.)<br/>EU CRA/NIS2/AI Act Counsel, Judges, Rotating Red-Teamers<br/>Powers GLP Spine, Moot Court & Tartarus Adversary Ops"]
    T4["Tier 4: PhD Candidates & Postdocs as Lab/Teaching Assistants (15% | ~10 FTE equiv.)<br/>Daily Lab Mentoring, Proof Feedback & Structured Gate Rubrics<br/>Inspired by CISPA Paid Student-Helper / Researcher Model"]

    FAC --> T1
    FAC --> T2
    FAC --> T3
    FAC --> T4
```

| Tier | FTE Share | Indicative Steady-State Headcount (`67` Examiners)* | Representative Institutional Role Titles | Appointment Structure & Retention Mechanics |
| :--- | :---: | :---: | :--- | :--- |
| **1. Tenure-Track & Full Research Faculty** | **`35%`** | `~23` FTE | *Chair of Applied Cryptography & PQC*, *Chair of Formal Verification & Verified Systems*, *Chair of Statistical Risk & Stochastic Telemetry*, *Chair of Autonomous Cyber Systems*, *Chair of Silicon & Hardware Assurance* | Permanent / tenure-track full-time (`1.0 FTE`). Competitive European academic base + **permitted `<= 20%` (1 day/week) external advisory/consulting right** + **inventor-friendly open-IP / spin-out equity policy** + dedicated *Prometheus* GPU & *Foundry* allocation |
| **2. Professors of Practice & Resident Architects** | **`30%`** | `~20` FTE-equiv. (`~40–50` fractional individuals) | *Resident Principal Kernel Architect*, *Professor of Practice in Enterprise SOC & Resilience*, *Resident Hardware Fault-Injection Architect*, *Visiting Principal CRS Engineer* | **`0.2–0.6 FTE` dual appointments** paid at market-aligned fractional rates, enabling active industry/CERT principals to keep their primary production role while leading upper-division labs, *Summer Forges*, and *Principal Engineer* M.Sc. capstones |
| **3. Interdisciplinary Legal, Policy & Red-Team Fellows** | **`20%`** | `~14` FTE-equiv. | *Chair of European Cyber Law & Statutory Compliance*, *Fellow in International Cyber Diplomacy & Litigation*, *Rotating Tartarus Red-Team Fellow*, *Fellow in Epistemic & Cognitive Security* | Mixed `0.4–1.0 FTE` academic-practitioner appointments and 1–2 year rotating fellowships bringing sitting EU regulatory counsel, Moot Court judges, and national-CERT specialists directly into `GLP-111..421`, Track F, and *Tartarus* |
| **4. PhD Candidates & Postdocs (Teaching / Lab Assistants)** | **`15%`** | `~10` FTE-equiv. (`~30–40` funded PhDs/Postdocs at `0.25–0.35` teaching fraction) | *Doctoral Fellow in Formal Methods*, *Postdoctoral Lab Instructor (Silicon & RF)*, *Graduate Teaching Assistant (Aegis Commons / Tartarus)* | Modeled directly on **Saarland University / CISPA's** paid student-helper and doctoral lab-mentoring ecosystem: provides high-bandwidth daily code/proof tutoring, structured rubric support, and viva preparation while keeping senior faculty focused on frontier research and Gate panels |

*\*Note: Exact steady-state examiner headcount (`67` FTE-equivalent examiners serving `800` students = `11.94:1` ratio) drives the verified `62.7 examiner-hours/year` oral-examination capacity model documented in [Viva Capacity Model](../assessment/viva-capacity.md).*

---

## 3. The "Active Artifact" Mandate & Promotion Criteria

Traditional universities promote faculty almost exclusively on paper citation volume, allowing instructional laboratories to drift a decade behind production reality. Every CHU faculty member across Tiers 1–3 is evaluated under **dual academic-and-artifact standards**:

1. **The 24-Month Active Artifact Mandate:** Every technical faculty member—regardless of seniority—must maintain at least one publicly inspectable or peer-audited **active artifact** updated within the preceding 24 months: a mechanized proof repository (`Rocq 9.3.0`/`Lean 4`/`Verus`), a merged upstream systems/crypto/kernel patch, an open-source CRS or fuzzing harness, a published CVE advisory under Linux Foundation CVD, an open reproducible benchmark dataset, or a formal standards/statutory filing (IETF, NIST, ENISA, EU court brief).
2. **Dual Tenure & Promotion Pathways:**
   - **Research Scholarship Track (Tier 1):** Top-4 security/systems/crypto/formal venues (`IEEE S&P`, `USENIX Security`, `ACM CCS`, `NDSS`, `CRYPTO`/`EUROCRYPT`, `SOSP`/`OSDI`, `POPL`) paired with passing **Artifact Evaluation** badges and Ph.D. supervision.
   - **Practice & Engineering Impact Track (Tiers 2–3):** Production security transformations, open-source stewardship (`CRA Art. 24(3)`), major standards authorship, *Tartarus*/*Aegis* range innovation, and measurable student capstone outcomes.
3. **Zero Vendor-Capture Clause:** External advisory income (`<= 20%` rule) and dual appointments are fully disclosed annually to the Academic Senate and subject to strict conflict-of-interest walls against influencing mandatory course tooling or grading.

---

## 4. Phased Faculty Staffing Ramp (`2027–2031`)

| Roadmap Phase | Timeline | Enrolled Student Base | Target Faculty / Examiner Pool | Key Recruiting Priority |
| :--- | :--- | :---: | :---: | :--- |
| **Phase 0: Foundation** | `Q1–Q2 2027` | `0` (Selection) | **Founding Dean + `12` anchor professors/PoPs** + Dual-Use Export Officer | Anchor chairs for all five spines (`MTH`/`STA`, `PRG`/`Formal`, `SYS`/`HW`, `SEC`/`AI`, `GLP`/Law) before Cohort 1 intake |
| **Phase 1: Launch** | `Q3–Q4 2027` | Max `80 B.Sc. + 40 M.Sc.` (`120`) | `12–15` core examiners + initial PhD/TA fellows (`~8–10:1` pioneer ratio) | Deliver Year 1 B.Sc. (`MTH-111..GLP-122`), M.Sc. Core (`CHU-501..504`), and pioneer viva pilots |
| **Phase 2: Scaling** | `2028` | `~260–320` | **`~35` faculty, PoPs & fellows** | Commission Silicon/Photonics, OT/ICS, and RF/Orbital labs; staff Year 2 B.Sc. and full Tracks `A–F` |
| **Phase 3–4: Growth** | `2029–2030` | `~550–800` | **`50 -> 67` examiners** (`11.94:1` at `800`) | First M.Sc. theses (`CHU-702`), NVAO 3-year review, first Gate III 48h crisis, steady-state `62.7 h/yr` viva cadence |
| **Phase 5: Maturity** | `2031+` | `800–1,200` | **`67–100` examiners** (`<= 12:1` invariant) | First B.Sc. Gate IV graduation, ABET CAC cycle, endowed chairs & Ph.D. Institute |

---

## 5. References & Data Qualification Sources

- CISPA Helmholtz Center for Information Security & Saarland University. *Cybersecurity B.Sc./M.Sc. Program & Cysec Lab Student-Helper Model*.
- Universiteiten van Nederland (UNL). *Collective Labour Agreement (CAO) of Dutch Universities* (official reference framework; note `H1`/`H2` scales require direct UNL verification prior to binding offers).
- Secondary 2026 Compensation Aggregators (explicitly qualified as non-primary): `academicjobs.com` (NL academic salary medians), `techstaq.io` & European cybersecurity recruitment guides (2026 NL/CH/UK market bands and employer social charges `28–32%`).
