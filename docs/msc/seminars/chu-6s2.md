---
code: "CHU-6S2"
title: "Security Economics & Mechanism Design"
program: "msc"
semester: [2, 3]
discipline: "MSC-SEM"
ects: 5
us_ch: 2.5
contact: "2-1-2"
ai_tier: "Tier 0/1"
labs:
  - "Moot Court"
prerequisites:
  - "CHU-501"
corequisites: []
ecsf_profiles:
  - "Cybersecurity Risk Manager"
  - "Cybersecurity Architect"
  - "Cybersecurity Researcher"
assessment:
  "Economic Mechanism & Monte Carlo Risk Simulator": 35
  "Tier 0 Analytic Game-Theory & Calibration Exam": 25
  "Hague-Style Moot Court Liability & Policy Defence": 20
  "Individual Oral Defence & Weekly Seminar Critiques": 20
volatile_pct: 12
image: "../../assets/images/courses/chu-6s2.webp"
last_verified: "2026-12-29"
---

# `CHU-6S2`: Security Economics & Mechanism Design

![CHU-6S2 Security Economics and Mechanism Design](../../assets/images/courses/chu-6s2.webp)

| Program | Semester | Discipline | ECTS | US CH (2:1) | Contact (`L-Lab-S`) | AI Tier | HeavenForge Labs | Volatile Layer |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| M.Sc. FCAD | Semester 2 or 3 | `MSC-SEM` | `5` | `2.5` | `2-1-2` | **Tier 0/1** (Hybrid) | Moot Court | `12%` (`<=18%`) |

---

## Overview & 2031 Horizon

Most catastrophic cybersecurity failures are not failures of mathematics or cryptography; they are failures of economic incentives. As Ross Anderson and Tyler Moore established in *Science* (2006), digital systems repeatedly break when the actor who designs or operates a system does not bear the financial, operational, or legal consequences when it fails. Software vendors captured first-mover network effects by shipping memory-unsafe code and opaque dependencies while externalizing breach costs onto downstream hospitals, energy utilities, and citizens. Meanwhile, organizations historically allocated defensive capital using unvalidated qualitative risk matrices—red/yellow/green stoplight charts that Douglas Hubbard (2009) proved are mathematically susceptible to range compression, verbal ambiguity, and rank inversions—rather than calibrated probability distributions and Value of Information (VoI) optimization.

Between 2026 and the 2031 engineering horizon, the economic architecture of cybersecurity is undergoing a structural regime shift. First, autonomous vulnerability-discovery and patching pipelines demonstrated at the DARPA AIxCC finale (August 2025: `54/63` synthetic vulnerabilities discovered and `43/63` patched at an average cost of `~$152` and `~45` minutes per task) are collapsing the marginal cost of both offense and defense, forcing a fundamental re-pricing of bug bounties, exploit markets, and patch-verification workflows. Second, WEF Global Cybersecurity Outlook 2026 data shows `65%` of large enterprises naming third-party and supply-chain vulnerabilities as their top systemic challenge, while ISC2 2026 documents tight staffing constraints alongside rising personal practitioner accountability (`64%` held accountable when AI guidance fails). Third, European law has formally re-internalized software externalities: **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** mandatory vulnerability reporting (**Art. 14**) took effect on September 11, 2026 with full CE conformity and open-source stewardship (**Art. 24(3)**) landing on December 11, 2027; **NIS2 / Dutch Cyberbeveiligingswet (Cbw)** took effect on August 15, 2026 with explicit management-body liability (**Art. 20**); **DORA (Reg. (EU) 2022/2554)** governs financial systemic concentration risk since January 17, 2025; and the **EU AI Act Digital Omnibus (Reg. (EU) 2026/1744)** schedules high-risk conformity for December 2, 2027 (Annex III) and August 2, 2028 (Annex I).

`CHU-6S2` is a flagship graduate seminar within the M.Sc. FCAD **Cross-Track Seminar Pool**. Under CyberHeaven University's constitutional credit architecture, every M.Sc. FCAD student selects **`4 × 5 = 20 ECTS`** of Cross-Track Seminars across **Semester 2 (`10 ECTS`) and Semester 3 (`10 ECTS`)**, with **at least one seminar strictly outside their primary specialization Track (`A–F`)** to prevent technical or policy silos prior to `CHU-701` (Graduate Residency, `20 ECTS`) and `CHU-702` (M.Sc. Thesis / Landmark Artifact, `30 ECTS`). `CHU-6S2` equips cryptographers, formal-methods researchers, systems engineers, and governance specialists alike with the rigorous microeconomic, game-theoretic, and actuarial machinery needed to design incentive-compatible security institutions, quantitative risk-transfer contracts, and legally defensible capital-allocation policies inside HeavenForge's **Hague-Style Moot Court**.

---

## Intended Learning Outcomes (stable)

The following Intended Learning Outcomes (ILOs) constitute the NVAO-locked stable academic core of `CHU-6S2` (`>= 88%` of course scope) and remain invariant across annual `<= 18%` Living Syllabus updates:

1. **ILO-1 (Microeconomics of Information Security & Market Failures):** Formulate rigorous microeconomic analyses of misaligned incentives, network externalities, asymmetric information (adverse selection and moral hazard), lemons markets in software assurance, and Bruce Schneier's four societal trust pressures (moral, reputational, institutional, and security systems).
2. **ILO-2 (Optimal Defense Allocation & Public-Goods Games):** Derive and critique closed-form security-investment equilibria, including the Gordon-Loeb model ($1/e \approx 37\%$ spending bound and midrange-vulnerability optimality) and Hal Varian's system-reliability public-goods aggregation games (*Total Effort*, *Weakest Link*, and *Best Shot*).
3. **ILO-3 (Algorithmic Mechanism Design & Incentive Compatibility):** Design and mathematically analyze incentive-compatible security mechanisms—including vulnerability disclosure and bug-bounty auctions, Vickrey-Clarke-Groves (VCG) cost-sharing rules, verifiable supply-chain attestation markets, and decentralized consensus incentive structures—proving dominant-strategy or Bayes-Nash equilibrium properties.
4. **ILO-4 (Calibrated Quantitative Cyber Risk & Applied Information Economics):** Replace ordinal risk matrices with calibrated subjective probabilities, Loss Exceedance Curves (Inherent, Residual, and Risk Tolerance), Return on Mitigation (RoM), Bayesian Beta-Binomial updating, and Value of Information (VoI) analysis capable of modeling heavy-tailed correlated shocks.
5. **ILO-5 (Cyber-Insurance Actuarial Modeling & Systemic Accumulation):** Evaluate commercial cyber-insurance mechanisms using Böhme & Schwartz's unifying framework, diagnosing moral hazard, interdependent-risk contagion, war-exclusion clauses, correlated cloud/AI foundation-model failures, and optimal deductible/coinsurance contracting.
6. **ILO-6 (Statutory Liability & Boardroom Economic Advocacy):** Translate quantitative loss-exceedance simulations and mechanism-design proofs into courtroom- and boardroom-defensible policy briefs addressing EU CRA product liability, NIS2 Art. 20 director accountability, DORA ICT concentration rules, and economic fraud/abuse friction engineering.

| ILO | Primary Assessment Mechanism | ENISA ECSF Role Profile Alignment |
| :--- | :--- | :--- |
| `ILO-1`, `ILO-2` | Tier 0 Analytic Game-Theory Exam + Weekly Critiques | Cybersecurity Researcher, Cybersecurity Risk Manager |
| `ILO-3`, `ILO-5` | Economic Mechanism & Monte Carlo Simulator (`Build`, `Prove`, `Break`) | Cybersecurity Architect, Cybersecurity Risk Manager |
| `ILO-4` | Calibration Lab + Monte Carlo Simulator (`Build`, `Defend`) | Cybersecurity Risk Manager, Cybersecurity Researcher |
| `ILO-6` | Hague-Style Moot Court Defence (`Litigate`) + Individual Viva | Cybersecurity Risk Manager, Cybersecurity Architect |

---

## Prerequisites & Math-to-Metal Links

### Formal Prerequisite (Strictly Earlier Semester)

- **`CHU-501` (Frontier Threat Calculus & Geopolitics, Semester 1):** Establishes heavy-tailed threat modeling, strategic adversary rationality, geopolitical escalation dynamics, and quantitative forecasting discipline. `CHU-6S2` extends `CHU-501`'s strategic threat calculus into formal mechanism design, actuarial contracting, and microeconomic equilibrium engineering.

### Math-to-Metal & Cross-Track Links

`CHU-6S2` enforces **Math-to-Metal Traceability** by anchoring abstract game theory directly in measurable software telemetry, cryptographic verification costs, and enforceable legal statutes:

1. **Optimization & Game Theory $\to$ Executable Market Simulators:** Gordon-Loeb's differential optimality conditions, Varian's weakest-link equilibrium failures, and Nisan et al.'s VCG mechanism-design proofs are not left on paper—students implement multi-agent economic simulations over synthetic supply-chain topologies to observe precisely how individual rational actors under-invest until liability or attestation rules shift payoffs.
2. **Applied Information Economics $\to$ Security Control Telemetry (`SLSA v1.2` & `SBOM`):** Drawing directly on Douglas Hubbard (2009) and Hubbard & Seiersen (2016), students compute exact **Value of Information (VoI)** metrics to determine when investing in verifiable technical controls—such as **SLSA v1.2 Build L3** unforgeable provenance or **Source L4** two-party review—reduces actuarial uncertainty enough to lower cyber-insurance premiums more than the engineering cost of the control itself.
3. **Adversarial Economics $\to$ Production Abuse Friction (`Saporta & Maraney 2022` & `Mei 2022`):** Students map attacker ROI models in online fraud, account takeover, ransomware extortion, and decentralized consensus (`MEV` / staking slashing) directly into architectural friction design, demonstrating how raising attacker marginal cost breaks industrialized cybercrime business models faster than reactive signature blocking.
4. **Cross-Track Anti-Silo Bridge (`Tracks A–F`):** Technical engineers from Tracks A–E learn why technically superior defenses (e.g., CHERI compartments, formally verified parsers, or PQC migrations) stall in real markets without incentive alignment, while Track F governance specialists learn the mathematical rigor required to audit actuarial simulations and expose qualitative "analysis placebos."

---

## 16-Week Schedule

Consistent with CyberHeaven University's Edition v1.1 academic calendar (**18–20 week semesters**: 16 teaching weeks + 1 buffer/recovery week + 2–3 examination and oral-defense weeks; `5 ECTS = 140` total student hours, i.e., `7.0–7.8 h/wk` across the semester or `8.75 h/wk` across the 16 teaching weeks), `CHU-6S2` integrates mathematical economics lectures, quantitative modeling studios, and Moot Court policy hearings:

| Week | Seminar Topic & Economic Theory | Modeling Studio & Moot Court Milestone | Assessment / Deliverable |
| :---: | :--- | :--- | :--- |
| 1 | Foundations of Security Economics: Anderson & Moore (*Science* 2006), Misaligned Incentives, Externalities & CHU Cross-Track Pool Mandate | Map incentive misalignments across a real software supply-chain failure; establish calibrated 90% CI baseline test | Pre-Training Calibration Test + Critique 1 |
| 2 | Optimal Security Investment: Gordon & Loeb (2002) $1/e$ Bound, Midrange-Vulnerability Theorem & Extensions for Heavy-Tailed Breaches | Derive Gordon-Loeb closed-form optima by hand (Tier 0); simulate failure of $1/e$ bound under correlated catastrophic losses | Problem Set 1 (Optimization Proofs) |
| 3 | System Reliability & Free Riding: Hal Varian (2004) *Total Effort*, *Weakest Link* & *Best Shot* Public-Goods Equilibria | Implement multi-firm weakest-link network simulation; measure equilibrium under-investment as node count $N$ grows | Studio Checkpoint 1 (Public-Goods Sim) |
| 4 | Critique of Ordinal Risk Matrices: Hubbard (*The Failure of Risk Management*, 2009), Cox Matrix-Inversion Theorems & Measurement Inversion | Construct explicit quantitative counterexamples proving 5×5 heat-map rank inversion and range compression | Critique 2 (Matrix Failure Proof) |
| 5 | Quantitative Cyber Risk Engineering: Hubbard & Seiersen (2016) Loss Exceedance Curves (LECs), Return on Mitigation (RoM) & Geer's Five Questions | Build Python Monte Carlo LEC generator comparing Inherent Risk, Residual Risk, and Board Risk Tolerance curves | Studio Checkpoint 2 (LEC & RoM Engine) |
| 6 | Bayesian Updating & Value of Information (VoI): Applied Information Economics (AIE) for Sparse Security Telemetry | Compute Exact Value of Perfect and Imperfect Information (EVPI/EVII) to rank security telemetry investments vs. control purchases | Problem Set 2 (Bayesian VoI Lab) |
| 7 | Societal Trust & Mechanism Architecture: Schneier (*Liars and Outliers*, 2012) Four Trust Pressures & Defector Scale Analysis | Model when reputational/moral pressures collapse at internet scale and require formal institutional or cryptographic enforcement | Critique 3 (Trust-Pressure Case Study) |
| 8 | Algorithmic Game Theory & Mechanism Design (`Nisan et al. 2007`): Revelation Principle, Incentive Compatibility & VCG Mechanisms | Tier 0 Mid-Term Analytic Exam covering Gordon-Loeb, Varian equilibria, Cox inversions, and mechanism-design proofs | **Tier 0 Analytic Game-Theory Exam** |
| 9 | Vulnerability Markets, Bug Bounties & CRS Pricing Disruption: Analyzing DARPA AIxCC (`~$152`/task) Impact on Zero-Day & Triage Economics | Model two-sided bug-bounty market equilibrium under AI-assisted submission spam vs. verifiable PoV staking requirements | Studio Checkpoint 3 (Bounty Market Sim) |
| 10 | Cyber Insurance & Unifying Actuarial Framework: Böhme & Schwartz (2010), Moral Hazard, Adverse Selection, Public-Backstop Dilemmas & Correlated Risk Accumulation | Simulate insurer insolvency probability under independent vs. correlated cloud/foundation-model failure (Pareto copula) and compare risk-priced private markets vs. unconditional subsidized public backstops | Critique 4 (Actuarial Accumulation Audit) |
| 11 | Adversarial Abuse & Fraud Economics (`Saporta & Maraney 2022`): Attacker ROI Disruption, Friction-Conversion Tradeoffs & False-Positive Costs | Optimize asymmetric economic friction curves balancing legitimate user abandonment against automated abuse profitability | Simulator Milestone (Fraud-ROI Module) |
| 12 | Decentralized & Cryptoeconomic Mechanism Design (`Mei 2022`): Consensus Incentives, Slashing, MEV & Open-Source Maintainer Sustainability | Analyze free-riding in critical open-source infrastructure (`XZ Utils` class) and design sustainable maintenance funding mechanisms | Critique 5 (OSS Sustainability Design) |
| 13 | **Signature Lab Break Phase:** Adversarial Mechanism Gaming — Moral Hazard, Sybil Bounty Collusion, Silent-Risk Accumulation & War-Exclusion Disputes | Attack a peer team's cyber-insurance / vulnerability-market mechanism in simulation; demonstrate incentive collapse or insurer ruin | Adversarial Gaming & Ruin Report |
| 14 | **Signature Lab Defend Phase:** Incentive-Compatible Redesign — Verifiable SLSA v1.2 Attestation Discounts, Coinsurance & Systemic Reinsurance Pools | Patch mechanism vulnerabilities using VCG-inspired cost sharing, verifiable SLSA Build L3 / Source L4 underwriting triggers & sub-limits | Hardened Simulator & Equilibrium Proof |
| 15 | **Signature Lab Litigate Phase:** Statutory Internalization of Externalities — EU CRA Liability, NIS2 Art. 20, DORA & AI Act Fines in Moot Court | Present sworn quantitative LEC testimony and mechanism-design policy briefs before a 3-judge Hague-Style Moot Court tribunal | **Moot Court Policy & Liability Brief** |
| 16 | Synthesis: Post-2030 Sovereign Cyber Economics, Cross-Track Panel Debate & Mock Individual Oral Defences | Conduct peer cross-examination on simulator assumptions and run timed Tier 0 chalkboard calibration & equilibrium practice vivas | Final Simulator Release + Practice Viva |

*(Weeks 17–20: Week 17 = institutional buffer/recovery; Weeks 18–20 = individual 30-minute Tier 0 Oral Defence on submitted simulator, mechanism proofs, and Moot Court brief.)*

---

## Five-Phase Signature Lab

The culminating studio of `CHU-6S2` is **The Cyber-Insurance, Vulnerability-Market & CRA Liability Mechanism Design Studio**, culminating in HeavenForge's **Hague-Style Moot Court**. Students execute mathematical proofs and calibration drills under **Tier 0** air-gapped conditions and build large-scale Monte Carlo economic simulations under **Tier 1** audited AI orchestration.

### Build

Students engineer an open, deterministic **Multi-Agent Security Economics & Risk-Transfer Simulator** (Python/Rust with pinned dependencies and reproducible Monte Carlo seeds) modeling a realistic European critical-infrastructure ecosystem comprising `50` interdependent enterprise operators, `10` upstream software/AI vendors, `1` bug-bounty clearinghouse, and `3` competing cyber insurers:

1. **Quantitative Risk & LEC Core:** Implements Hubbard & Seiersen's (2016) One-for-One Substitution architecture using calibrated Beta-PERT and lognormal/Pareto severity distributions, computing inherent vs. residual Loss Exceedance Curves (LECs), Value at Risk (`VaR_99`), Expected Shortfall (`CVaR_99`), and Return on Mitigation (`RoM`) for every firm.
2. **Interdependent Network Externalities:** Encodes Varian's (2004) weakest-link and total-effort aggregation functions across shared software dependencies (modeling correlated shocks analogous to shared hypervisor, cloud, or LLM agent-framework vulnerabilities).
3. **Contract & Market Mechanisms:** Implements configurable insurance contracts (premiums, deductibles, coinsurance rates, systemic-event sub-limits, and mandatory telemetry/attestation discounts), a two-sided vulnerability-disclosure bounty market incorporating AI-assisted CRS discovery costs, and statutory penalty functions reflecting EU CRA, NIS2 Art. 20, and DORA fines.

### Prove

Before adversarial stress testing, students submit Tier 0 handwritten or Lean-assisted analytical proofs establishing four foundational properties of their proposed mechanism:

1. **Gordon-Loeb & Heavy-Tail Divergence Proof:** Prove analytically why the classical Gordon-Loeb $1/e$ spending cap holds under their baseline log-convex vulnerability function and derive the exact condition under which correlated systemic liability shifts optimal enterprise investment above $1/e$.
2. **Matrix-Inversion Counterexample:** Formally demonstrate (following Hubbard 2009 and Cox's theorems) two cyber-risk scenarios in their ecosystem where a standard 5×5 ordinal risk matrix assigns identical "High" ratings to risks differing by an order of magnitude in expected annualized loss, or strictly inverts their true economic priority.
3. **Incentive Compatibility & Individual Rationality:** Prove that under their redesigned bug-bounty or security-audit clearinghouse mechanism, truthful vulnerability reporting (or honest disclosure of control posture) is a Bayes-Nash (or dominant-strategy) equilibrium satisfying participation constraints.
4. **Value of Information (VoI) Positivity Bound:** Prove mathematically that the expected reduction in misallocated capital from deploying continuous verifiable attestation (SLSA v1.2 Build L3 + Source L4 telemetry) exceeds the marginal verification cost across the modeled enterprise risk tolerance frontier.

### Break

In Week 13, each student team receives a peer team's economic mechanism specification and simulator and acts as a profit-maximizing rational adversary (or strategic market defector) seeking to collapse equilibrium stability:

1. **Moral Hazard Exploitation:** Demonstrate mathematically and in simulation that insured firms rationally slash internal patching and detection budgets after purchasing poorly structured insurance policies, driving insurer loss ratios above `1.0`.
2. **Adverse Selection Death Spiral:** Show how opaque self-attestation questionnaires allow high-risk firms to pool with well-hardened firms, pushing premiums upward until low-risk firms exit the market entirely.
3. **Correlated Catastrophe / Silent-AI Ruin:** Inject a single correlated upstream supply-chain or shared foundation-model vulnerability across `40%` of insured nodes, demonstrating insurer insolvency when independent-loss actuarial models ignore heavy-tailed correlation copulas.
4. **Vulnerability-Market & Friction Gaming:** Exploit naive bug-bounty payout schedules via low-cost LLM-generated duplicate/hallucinated report flooding (raising triage cost above defender value) or demonstrate how overly rigid anti-fraud friction triggers catastrophic legitimate-customer churn (Saporta & Maraney 2022).

### Defend

Teams redesign their contracts, disclosure markets, and capital-allocation rules to survive all four strategic breaks:

- **Verifiable Telemetry-Linked Underwriting:** Replace static self-attestation forms with cryptographically verifiable technical evidence—specifically **SLSA v1.2 Build L3** build provenance, **Source L3** continuous branch controls, **Source L4** two-party code review attestations, and signed SBOM/AgBOM freshness—eliminating information asymmetry without relying on uncalibrated checkboxes.
- **Deductible, Coinsurance & Conditional Public-Backstop Layering:** Pair mandatory risk-retention deductibles (neutralizing moral hazard) with explicit parametric catastrophe triggers and conditional public-private backstop tranches for extreme tail accumulation—avoiding the moral-hazard trap of unconditional subsidized government insurance (which suppresses risk-priced premiums and weakens corporate incentives to fix software vulnerabilities, as highlighted in U.S. cyber-liability backstop debates alongside the IBM 2022 average U.S. breach cost benchmark of `$9.44M`) while resolving Böhme & Schwartz (2010) systemic ruin.
- **Stake-Backed & Proof-of-Vulnerability (PoV) Triage:** Defend the vulnerability clearinghouse against AI-generated spam via deterministic reproducible PoV verification harnesses (mirroring DARPA AIxCC scoring) and reputation-weighted submission escrow.
- **Calibrated VoI Portfolio Optimization:** Re-run 10,000-trial Monte Carlo simulations proving that the hardened mechanism keeps residual enterprise risk strictly below the Board Risk Tolerance curve while maintaining insurer solvency at the `99.5%` confidence level.

### Litigate

In Week 15, teams enter HeavenForge's **Hague-Style Moot Court** to defend their mechanism before a three-member tribunal (faculty economist, visiting cyber-law practitioner, and systems architect):

- **Statutory Externality Internalization Brief:** Argue how **EU Cyber Resilience Act (Reg. (EU) 2024/2847)** mandatory vulnerability reporting (**Art. 14**, active September 11, 2026) and CE conformity (**December 11, 2027**) legally shift liability from end-users back onto manufacturers—and critique whether open-source steward exemptions (**Art. 24(3)**) preserve innovation without creating new free-rider loopholes.
- **Director Liability & Actuarial Admissibility:** Defend quantitative Loss Exceedance Curves as reasonable diligence evidence under **NIS2 / NL Cyberbeveiligingswet Art. 20** (active August 15, 2026) and **DORA (Reg. (EU) 2022/2554)** ICT third-party concentration rules, addressing cross-examination on model uncertainty and fat-tailed war-exclusion disputes.
- **EU AI Act Risk-Allocation Memo:** Analyze economic liability allocation across foundation-model providers and downstream deployers under **EU AI Act Digital Omnibus (Reg. (EU) 2026/1744)** ahead of the December 2, 2027 Annex III deadline.

---

## Assessment & Rubric

`CHU-6S2` enforces **Tier 0** verification of core economic proofs and calibration skills alongside **Tier 1** audited simulation engineering. In keeping with CHU's steady-state oral-examination capacity (`62.7 examiner-hours/year` across `67` examiners for `800` students), every candidate defends their simulator and policy brief individually. Assessment weights sum strictly to `100%`:

| Component | Weight | Modality & Environment | Passing Floor |
| :--- | :---: | :--- | :---: |
| **Economic Mechanism & Monte Carlo Risk Simulator** | `35%` | Reproducible Python/Rust simulator (`Build`, `Prove`, `Break`, `Defend`), LEC outputs & equilibrium verification | `>= 70%` |
| **Tier 0 Analytic Game-Theory & Calibration Exam** | `25%` | 2-hour closed-book written exam in RF-shielded Tier 0 hall (no devices, no AI): proofs + 90% CI calibration scoring | `>= 65%` |
| **Hague-Style Moot Court Liability & Policy Defence** | `20%` | Written statutory-economic brief (`Litigate`) + live tribunal oral argument & cross-examination | `>= 65%` |
| **Individual Oral Defence & Weekly Seminar Critiques** | `20%` | 25-minute Tier 0 viva on simulator math & proofs (`10%`) + five weekly analytical critique memos (`10%`) | `>= 65%` |
| **Total** | **`100%`** | Overall passing threshold `>= 70%`; satisfies Cross-Track Seminar Pool credit | **`>= 70%`** |

### Four-Tier Mastery Rubric

| Criterion | Exemplary (`90–100%`) | Proficient (`75–89%`) | Developing (`60–74%`) | Unsatisfactory (`< 60%`) |
| :--- | :--- | :--- | :--- | :--- |
| **Game-Theoretic & Analytic Proof Rigor** | Airtight derivations of Gordon-Loeb, Varian equilibria, VCG incentive compatibility & Cox matrix inversions with explicit boundary conditions | Correct core derivations and equilibrium identification with minor algebraic or edge-case omissions | Intuitive grasp of externalities and incentives but incomplete equilibrium or mechanism proofs | Confuses dominant strategy with Nash equilibrium, commits mathematical fallacies, or uses ordinal arithmetic |
| **Quantitative Risk & Monte Carlo Simulation** | Calibrated priors (Brier/90% CI verified), correlated heavy-tailed copula modeling, exact LEC/RoM/VoI metrics & bit-reproducible runs | Sound Monte Carlo LEC engine and reasonable parameter calibration; treats tail correlation simplistically | Functional code but relies on naive Gaussian severity assumptions or uncalibrated point guesses | Non-reproducible scripts, fabricated loss figures, or reverts to qualitative stoplight scoring |
| **Adversarial Mechanism Gaming & Redesign** | Exposes genuine equilibrium collapse in peer mechanism and engineers incentive-compatible SLSA-linked underwriting / PoV escrow fix | Identifies credible moral-hazard or adverse-selection failure and applies standard coinsurance/telemetry controls | Surface-level critique without quantitative proof that the attack shifts rational payoffs | Fails to model rational defection or proposes controls that worsen economic misalignment |
| **Moot Court & Tier 0 Oral Defence** | Commands statutory deadlines (CRA/NIS2/DORA/AI Act), defends model sensitivity under sharp cross-examination & traces every simulator equation live | Articulate policy and technical defense with minor prompting on statutory articles or tail-risk assumptions | Recites slides or memos; struggles to connect actuarial math to legal liability standards | Cannot explain own simulation code or misstates core statutory obligations |

---

## Oral Defence Question Bank

During the **Tier 0 Individual Oral Defence** (and Moot Court cross-examination), examiners select and perturb questions from the following 10-item bank:

1. **Gordon-Loeb $1/e$ Bound Breakdown:** *State the exact assumptions under which Gordon and Loeb (2002) prove optimal security investment never exceeds $1/e \approx 37\%$ of expected loss. Give a concrete, mathematically precise condition in a 2031 critical-infrastructure network where rational spending exceeds $37\%$ of single-firm expected loss.*
   - *Expected Mastery:* Specifies strict log-convexity/diminishing marginal returns of vulnerability reduction $S(z, v)$ and single-period independent loss; demonstrates how correlated cascading externalities, statutory punitive fines (NIS2/CRA), or non-convex step-function controls break the $1/e$ ceiling.
2. **Varian's Three Aggregation Technologies:** *Compare Nash equilibrium defense levels across Hal Varian's Total Effort, Weakest Link, and Best Shot games. Map one real-world cybersecurity infrastructure (e.g., BGP RPKI, open-source supply-chain dependency tree, and threat-intelligence sinkholing) to each technology and explain where free-riding is severest.*
   - *Expected Mastery:* Accurately derives each payoff structure; maps dependency trees to Weakest Link (coordination failure / lowest-effort trap), distributed DDoS/botnet cleanup to Total Effort (severe free-riding by small players), and zero-day takedown/patch creation to Best Shot.
3. **Mathematical Proof of Risk-Matrix Failure:** *Using Hubbard (2009) and Cox's axioms, demonstrate on the board how a standard 5×5 qualitative cyber risk matrix can simultaneously commit range compression and strict risk inversion.*
   - *Expected Mastery:* Constructs explicit probability-loss pairs $(p_1, L_1)$ and $(p_2, L_2)$ where $p_1 L_1 > p_2 L_2$ yet the discretized matrix assigns the higher expected-loss scenario to a strictly lower color cell.
4. **Value of Information (VoI) vs. Measurement Inversion:** *Define Hubbard's "Measurement Inversion" error. Suppose a CISO proposes spending €200,000 to count phishing-click rates to two decimal places while having zero empirical estimate of cloud-IAM blast radius. Explain mathematically using EVPI why this budget is misallocated.*
   - *Expected Mastery:* Shows VoI depends on decision sensitivity and high uncertainty around high-impact variables; demonstrates zero or near-zero EVPI for variables that never change the optimal capital-allocation decision.
5. **Böhme & Schwartz Cyber-Insurance Market Failure:** *Why has commercial cyber insurance struggled to serve as a self-enforcing security regulator despite theoretical predictions? Distinguish moral hazard, adverse selection, and systemic correlated risk accumulation.*
   - *Expected Mastery:* Explains hidden action post-contract (moral hazard), hidden type pre-contract (adverse selection), and breakdown of the Law of Large Numbers when a single monoculture vulnerability triggers simultaneous claims across the portfolio.
6. **SLSA v1.2 Attestations as Information-Asymmetry Breakers:** *How does verifying SLSA v1.2 Build L3 provenance alongside Source L3 continuous controls and Source L4 two-party review alter an insurer's underwriting equilibrium compared to a vendor security questionnaire?*
   - *Expected Mastery:* Frames SLSA v1.2 cryptographic artifacts as costly-to-forge Spence signaling / continuous verification mechanisms that collapse adverse selection and lower monitoring overhead, specifically distinguishing Build L3 isolation from Source L4 two-party insider-threat mitigation.
7. **DARPA AIxCC Economics & Bug-Bounty Collapse:** *At DARPA AIxCC (August 2025), autonomous CRS systems discovered and patched vulnerabilities for `~$152` per task. Analyze how collapsing vulnerability-discovery cost affects open-source maintainer triage bandwidth, bug-bounty payout curves, and the market for zero-day exploits.*
   - *Expected Mastery:* Explains asymmetric triage flooding (low-cost LLM submissions overwhelming human maintainers), shift of economic scarcity from *finding* bugs to *verifying* reproducible PoVs and regression-free patches, and dual-use market compression for commodity bugs vs. persistent premiums for hard logic/silicon flaws.
8. **Schneier's Four Trust Pressures at AI Scale:** *Apply Bruce Schneier's four societal trust mechanisms (moral, reputational, institutional, security systems) from* Liars and Outliers *to an ecosystem of autonomous AI purchasing agents. Which mechanisms fail first and why?*
   - *Expected Mastery:* Explains why moral and slow reputational pressures fail against ephemeral, Sybil-spawnable autonomous agents operating at millisecond latency, forcing reliance on cryptographic security systems (capability bounds, OBO identity) and statutory institutional liability.
9. **EU CRA vs. Open-Source Stewardship Incentives:** *Under the EU Cyber Resilience Act (Reg. (EU) 2024/2847), Art. 14 reporting took effect September 11, 2026 and full CE conformity plus Art. 24(3) open-source steward obligations take effect December 11, 2027. Explain the economic rationale for distinguishing commercial manufacturers from open-source stewards.*
   - *Expected Mastery:* Analyzes liability-induced chilling effects on volunteer public-goods software production vs. internalizing commercial free-riding by for-profit integrators who monetize upstream OSS without funding security maintenance.
10. **Live Simulator Parameter Perturbation:** *Examiner alters the tail-index parameter $\alpha$ in the student's Pareto loss copula or raises the coinsurance deductible by `15%` inside their submitted simulator code. Predict qualitatively and quantitatively how the Residual LEC and firm participation equilibrium will shift.*
    - *Expected Mastery:* Traces heavy-tailed variance/Expected Shortfall explosion as $\alpha \to 1^+$ and explains participation-constraint trade-off between moral-hazard reduction and risk-averse firm drop-out.

---

## AI Policy

`CHU-6S2` enforces a **Tier 0/1 Hybrid Bimodal AI Doctrine**:

- **Tier 0 (Air-Gapped, Zero AI Assistance):** Strictly mandatory for the **Analytic Game-Theory & Calibration Exam**, all written equilibrium derivations (`Prove`), classroom calibration tests (measuring human 90% CI accuracy), Hague-Style Moot Court oral arguments, and the **Individual Oral Defence**. Exams run inside physically controlled, RF-shielded Tier 0 halls with zero network or wearable access.
- **Tier 1 (Force-Multiplier Orchestration with Audit Log):** Permitted and encouraged during simulator implementation (`Build`), sensitivity sweeps (`Break`), and visualization refactoring (`Defend`). Every student MUST commit a signed Git history and prompt/agent audit log verifying that every economic formula, probability distribution, and statutory citation was independently audited by the human author (reflecting ISC2 2026 evidence that `64%` of professionals bear personal accountability for flawed AI outputs).
- **EU AI Act Safeguards:** CHU strictly prohibits emotion-recognition monitoring in Moot Court or viva sessions (**EU AI Act Art. 5**). Any optional formative calibration or practice-argument bot strictly adheres to **Art. 50** upfront disclosure (active August 2, 2026), **Art. 50(2)** provenance marking (active December 2, 2026), human-only summative adjudication, and **Annex III** conformity by December 2, 2027.

---

## Safety & Dual-Use Scope

Security economics examines attacker return-on-investment, vulnerability markets, and fraud friction strictly to design resilient defensive institutions and public policy:

- **Synthetic Economic Topologies Only:** All Monte Carlo simulations, cyber-insurance portfolios, and vulnerability-market models operate solely on synthetic enterprise datasets and mathematical abstractions—never real confidential insurance claims, private corporate breach logs, or live underground exploit-broker platforms.
- **Defender-Framed Abuse Modeling:** Fraud and extortion-economics exercises (drawing conceptually on Saporta & Maraney 2022) analyze aggregate attacker cost curves, defensive friction tuning, and deterrence mechanisms—never operational fraud recipes, credential-stuffing tools, or extortion playbooks.
- **Ethical & Statutory Governance:** All seminar deliverables comply with the **CHU Adversarial Covenant**, **EU Dual-Use Regulation (EU) 2021/821** (Annex I replaced November 20, 2026; fundamental academic research boundaries), and **Linux Foundation Coordinated Vulnerability Disclosure (CVD)** norms.

---

## Readings & Resources

### Foundational Security Economics & Algorithmic Game Theory
1. **Ross Anderson and Tyler Moore**, *The Economics of Information Security*, Science, Vol. 314, No. 5799 (October 27, 2006), pp. 610–613 — [https://www.science.org/doi/10.1126/science.1130992](https://www.science.org/doi/10.1126/science.1130992).
2. **Lawrence A. Gordon and Martin P. Loeb**, *The Economics of Information Security Investment*, ACM Transactions on Information and System Security (TISSEC), Vol. 5, No. 4 (November 2002), pp. 438–457.
3. **Hal R. Varian**, *System Reliability and Free Riding*, in L. Jean Camp and Stephen Lewis (Eds.), *Economics of Information Security*, Advances in Information Security Vol. 12, Springer (2004), pp. 1–15.
4. **Rainer Böhme and Galina Schwartz**, *Modeling Cyber-Insurance: Towards a Unifying Framework*, Proceedings of the 9th Workshop on the Economics of Information Security (WEIS 2010) — [https://weis2010.econinfosec.org/](https://weis2010.econinfosec.org/).
5. **Noam Nisan, Tim Roughgarden, Éva Tardos, and Vijay V. Vazirani (Eds.)**, *Algorithmic Game Theory*, Cambridge University Press (2007) — Chapters 9–13 on algorithmic mechanism design, VCG auctions, and cost sharing.

### Quantitative Risk Science, Trust & Adversarial Economics
6. **Douglas W. Hubbard**, *The Failure of Risk Management: Why It's Broken and How to Fix It*, John Wiley & Sons (2009) — Mathematical critique of ordinal risk matrices, calibration training, Value of Information (VoI), and Applied Information Economics (AIE).
7. **Douglas W. Hubbard and Richard Seiersen**, *How to Measure Anything in Cybersecurity Risk*, John Wiley & Sons (2016) — One-for-One quantitative substitution, Loss Exceedance Curves (LECs), Return on Mitigation (RoM), Bayesian Beta-Binomial cyber modeling, and portfolio correlation.
8. **Bruce Schneier**, *Liars and Outliers: Enabling the Trust that Society Needs to Thrive*, John Wiley & Sons (2012) — Interdisciplinary taxonomy of moral, reputational, institutional, and security-system trust pressures and defector scaling limits.
9. **Gilit Saporta and Shoshana Maraney**, *Practical Fraud Prevention: Fraud and AML Analytics for Fintech and eCommerce, Using SQL and Python*, O'Reilly Media (2022) — Adversarial abuse ROI disruption, economic friction curves, and false-positive conversion tradeoffs.
10. **Len Mei**, *Blockchain, Bitcoin and the Digital Economy*, Mercury Learning and Information (2022) — Economic and institutional analysis of decentralized ledger incentives, consensus alignment, and regulatory governance.
11. **Executive Policy Brief**, *Is Cyber Liability Insurance a Moral Hazard in the US?* (c. 2022–2023) — Concise market-stress and public-backstop moral-hazard primer (referencing the IBM 2022 `$9.44M` average U.S. breach cost benchmark), critically paired with Böhme & Schwartz (2010) and OECD/ENISA cyber-insurance analyses.

### Statutory & Empirical Benchmarks
12. **European Parliament and Council**, *Regulation (EU) 2024/2847 (Cyber Resilience Act)*, *Directive (EU) 2022/2555 (NIS2)* / Dutch *Cyberbeveiligingswet* (Cbw, active August 15, 2026), *Regulation (EU) 2022/2554 (DORA)* (active January 17, 2025), and *Regulation (EU) 2026/1744 (Digital Omnibus on AI)*.
13. **DARPA**, *AI Cyber Challenge (AIxCC) Final Competition Results* (August 2025) — Empirical benchmark (`54/63` discovered, `43/63` patched, `~$152`/task) anchoring vulnerability-market pricing models.
14. **World Economic Forum & Accenture**, *Global Cybersecurity Outlook 2026* (January 2026) and **ISC2**, *Cybersecurity Workforce Study 2026* (December 2026) — Empirical macro-trends on third-party risk concentration (`65%`) and practitioner AI liability (`64%`).

---

## Living Syllabus Frontier Layer (`12%`, verified `2026-12-29`)

In strict compliance with CyberHeaven University's **18% Living Syllabus Rule**, exactly **`12%`** of `CHU-6S2` (`volatile_pct: 12`, strictly `<= 18%`) captures live statutory compliance clocks, empirical cyber-insurance pricing shifts, and autonomous-discovery market data verified as of **`2026-12-29`**:

- **Autonomous Discovery Pricing Shock (`2026-12-29`):** Bug-bounty and patch-triage models incorporate DARPA AIxCC finale economics (`~$152`/task, open-source `Atlantis` and `Buttercup` releases) alongside 2026 open-source maintainer triage-spam pressures.
- **Active European Statutory Liability Calendar:** Moot Court liability cases track active **EU CRA Art. 14** notifications (September 11, 2026), upcoming **CRA CE conformity & Art. 24(3) OSS stewardship** (December 11, 2027), active **NL Cyberbeveiligingswet / NIS2** (August 15, 2026), active **DORA** (January 17, 2025), and **EU AI Act Digital Omnibus (Reg. (EU) 2026/1744)** deadlines (Annex III December 2, 2027; Annex I August 2, 2028).
- **Attestation-Linked Underwriting Controls:** Insurance mechanism-design exercises evaluate underwriting discounts tied to verifiable **SLSA v1.2 Build L3** and **Source L3 / Source L4 (Two-party review)** cryptographic attestations rather than static vendor surveys.

---

## Diagrams

### Applied Information Economics (AIE) & Loss Exceedance Mechanism Design Loop

```mermaid
flowchart LR
    DEC["Board / Policy Decision<br/>(Control Budget or Contract)"] --> DECOMP["Decompose Risk Model<br/>(Frequency + Bypass + Heavy-Tail Loss)"]
    DECOMP --> CAL["Calibrated 90% CI Priors<br/>(Hubbard Calibration + Brier Test)"]
    CAL --> VOI{"Value of Information<br/>(EVII > Measurement Cost)?"}
    VOI -- "Yes" --> MEAS["Targeted Telemetry / SLSA v1.2<br/>Build L3 & Source L4 Verification"]
    MEAS --> BAYES["Bayesian Posterior Update"]
    VOI -- "No" --> BAYES
    BAYES --> MC["Correlated Heavy-Tail<br/>Monte Carlo Simulation"]
    MC --> LEC["Inherent vs. Residual LEC<br/>vs. Risk Tolerance + RoM"]
    LEC --> COURT["Moot Court / Boardroom<br/>CRA, NIS2 Art. 20 & DORA Defence"]
```

### Varian Aggregation Technologies & Cyber-Insurance Moral-Hazard Incentive Graph

```mermaid
flowchart TB
    subgraph TECH["Varian (2004) Public-Goods Structures"]
        WL["Weakest Link<br/>(Shared OSS Supply Chain)"]
        TE["Total Effort<br/>(Ecosystem Telemetry & Cleanup)"]
        BS["Best Shot<br/>(Zero-Day Discovery & Patching)"]
    end

    subgraph FAIL["Unchecked Market Failures"]
        MH["Moral Hazard<br/>(Post-Policy Under-Investment)"]
        AS["Adverse Selection<br/>(Opaque Questionnaires)"]
        CORR["Correlated Tail Ruin<br/>(Monoculture Cloud / AI Shock)"]
    end

    subgraph FIX["Mechanism Design Remedies (CHU-6S2)"]
        SLSA["Verifiable Telemetry Pricing<br/>(SLSA v1.2 Build L3 + Source L4)"]
        COIN["Deductibles, Coinsurance<br/>& Parametric Catastrophe Layers"]
        LAW["Statutory Liability Floor<br/>(EU CRA, NIS2 Art. 20, DORA)"]
    end

    WL --> CORR
    TE --> MH
    BS --> AS
    MH --> COIN
    AS --> SLSA
    CORR --> LAW
    SLSA --> LAW
```
