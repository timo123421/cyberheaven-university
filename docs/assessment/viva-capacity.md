---
title: "Oral Examination (Viva Voce) Capacity Model — Steady State (800 Students)"
section: "assessment"
last_verified: "2026-12-29"
---

# Oral Examination (*Viva Voce*) Capacity Model — Steady State (`800` Students)

Mandating live oral defenses (*viva voce*) across every semester and every Qualifying Gate eliminates AI-outsourced credential fraud—but only if the institution proves mathematically that faculty examiners can absorb the examination load without burnout or rubric collapse. This page presents CyberHeaven University's verified steady-state capacity model (`800` students, `67` examiners), documents our **verified Erratum (a)** correcting the `44.8 h/yr` figure printed in `docs/charter/source/v1.1-nl.md` to **`62.7 examiner-hours/year`**, and specifies the phased May–June / September scheduling architecture that keeps peak weekly load strictly bounded.

---

## 1. Exact Mathematical Model & Erratum (a) Explanation

### Baseline Steady-State Parameters
- **Total Enrolled Students:** **`800`** (`600` B.Sc. ASCE across Years 1–4 + `200` M.Sc. FCAD across Years 1–2).
- **Examiner Pool (Target `<= 12:1` Ratio):** **`67` examiners** across CHU's four-tier faculty model (`35%` Tenure-Track, `30%` PoPs/Resident Architects, `20%` Legal/Policy/Red-Team Fellows, `15%` PhD/Postdoc Lab Assistants) -> exact ratio **`800 / 67 = 11.94:1`**.
- **Academic Year Structure:** `2` semesters of `18–20` weeks each (`16` teaching + `1` recovery + `2–3` exam/defense weeks).

### Workload Derivation

| Examination Component | Formula | Total Hours / Semester | Total Hours / Academic Year | Hours / Examiner / Year (`÷ 67`) | Peak FTE Equivalent (if crammed into one 2-wk / `80 h` window) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Regular Course Vivas** *(all `800` B.Sc. + M.Sc. students)* | `800 students × 3 vivas/sem × 0.5 h` *(20–25 min oral + 5–10 min rubric)* | `1,200.0 h` | **`2,400.0 h`** (`2` semesters) | **`35.82 h/yr`** (`17.91 h/sem`) | `15.0 FTE` per semester peak |
| **Qualifying Gate Panels** *(`600` B.Sc. students, 2-examiner panel)* | `600 B.Sc. × 1 Gate/yr × 1.5 h avg × 2 examiners` | — *(annual)* | **`1,800.0 h`** | **`26.87 h/yr`** | `22.5 FTE` if unphased |
| **Total Steady-State Oral Examination Load** | `(2 × 1,200) + 1,800 = 4,200 h/yr` | `1,200.0 h` (+ Gate share) | **`4,200.0 h/yr`** | **`62.69 ≈ 62.7 h/yr`** | **Unviable if unphased -> Solved by distributed calendar below** |

> [!IMPORTANT]
> **Verified Erratum (a) — Explaining `62.7 h/yr` vs. `44.8 h/yr` in `v1.1-nl.md`:**
> Section 8 of the Dutch Charter (`docs/charter/source/v1.1-nl.md`) accurately derived `17.9 h/examiner/semester` for regular course vivas and `26.9 h/examiner/year` for annual Qualifying Gate panels, but then summed **`17.9 + 26.9 = 44.8 h/yr`**—inadvertently counting **only ONE semester** of regular vivas alongside annual Gates. Including both semesters of regular vivas (`2 × 17.91 = 35.82 h/yr`) plus annual Qualifying Gate panels (`26.87 h/yr`) yields the exact annual load:
> $$\frac{2 \times 1{,}200 + 1{,}800}{67} = \frac{4{,}200}{67} = \mathbf{62.69 \approx 62.7\text{ examiner-hours/year}}$$
> Across a standard 40-hour academic work-week, **`62.7` hours/year equals `~1.57` work-weeks per examiner annually** (roughly `~3.8%` of a `1,650`-hour annual Dutch academic FTE)—entirely sustainable once scheduling peaks are leveled.

*(Note on M.Sc. Thesis Defenses: `100` graduating M.Sc. students/year × `2.0 h` defense/deliberation × `3` examiners = `600` examiner-hours/year, of which `1` examiner is external = `400` internal CHU examiner-hours/year, adding just `~6.0 h/examiner/year`—bringing total oral duties including M.Sc. thesis boards to `~68.7 h/examiner/year`, still `< 4.2%` of annual FTE.)*

---

## 2. Quantitative Capacity & Workload Visualizations

![Steady-State Viva Capacity Model at 800 Students and 67 Examiners](../assets/charts/viva-capacity-800.svg)

![Academic Workload Calibration v1.0 vs v1.1](../assets/charts/workload-comparison.svg)

---

## 3. Phased Scheduling Solution: Eliminating Two-Week Bottlenecks

Compressing `1,200` regular viva hours and `1,800` Gate hours into a single June fortnight would demand `37.5 FTE` simultaneously and degrade examiner judgment via cognitive fatigue. CHU eliminates bottlenecks through **three structural scheduling rules**:

1. **Distributed In-Term Viva Waves (`Weeks 6, 12, and 18–20`):** Rather than stacking all three regular vivas per student into exam week, each 18–20 week semester spreads its `1,200` examiner-hours across three rolling checkpoints:
   - **Wave 1 (Week 6 — Mid-Term Architecture/Proof Check):** `400 h` (`~6.0 h/examiner` across 1 week)
   - **Wave 2 (Week 12 — Break/Defend Lab Interrogation):** `400 h` (`~6.0 h/examiner` across 1 week)
   - **Wave 3 (Weeks 18–20 — End-of-Term Synthesis Viva):** `400 h` (`~6.0 h/examiner` across 2–3 exam weeks)
2. **Phased Qualifying Gate Windows (May–June First Sit & September Retakes):**
   - **Mid-May (`GATE-IV` Public Defenses):** `~150` Year 4 seniors (`450 h`, spread across 2 weeks -> `~3.4 h/examiner/wk`)
   - **Early June (`GATE-III` 48h Crisis Individual Vivas & `GATE-II` Panels):** `~300` Year 2–3 students (`900 h`, spread across 3 weeks -> `~4.5 h/examiner/wk`)
   - **Late June (`GATE-I` Rust/Proof Vivas):** `~150` Year 1 students (`450 h`, spread across 2 weeks -> `~3.4 h/examiner/wk`)
   - **Late August / Early September (Statutory 6-Week Retake Window):** Accommodates the `~10–15%` retake cohort without colliding with Fall Week 1 teaching.
3. **Hard Daily Examiner Cap (`<= 4.0` Viva Hours/Day):** No examiner may conduct more than `4.0` hours of live oral interrogation in a single day (`max 8` regular vivas or `2` Gate panels/day), preventing decision fatigue and rubric drift.

```mermaid
flowchart LR
    subgraph SEM1["Fall Semester (18-20 Wks: Sep-Jan)"]
        F1["Wk 6: Viva Wave 1<br/>400 h (~6.0 h/exam.)"] --> F2["Wk 12: Viva Wave 2<br/>400 h (~6.0 h/exam.)"]
        F2 --> F3["Wks 18-20: Viva Wave 3<br/>400 h (~6.0 h/exam.)"]
    end

    subgraph SEM2["Spring Semester (18-20 Wks: Feb-Jun)"]
        S1["Wk 6: Viva Wave 1<br/>400 h (~6.0 h/exam.)"] --> S2["Wk 12: Viva Wave 2<br/>400 h (~6.0 h/exam.)"]
        S2 --> S3["Wks 18-20: Viva Wave 3<br/>400 h (~6.0 h/exam.)"]
    end

    subgraph GATES["Phased Qualifying Gate Windows (1,800 h/yr = 26.9 h/exam.)"]
        G4["Mid-May: GATE-IV<br/>(Year 4 Phoenix)"] --> G23["Early Jun: GATE-II & III<br/>(Years 2-3)"]
        G23 --> G1["Late Jun: GATE-I<br/>(Year 1)"]
        G1 --> RET["Late Aug / Sep:<br/>6-Week Retake Window"]
    end

    SEM1 --> SEM2 --> GATES
```

---

## 4. Cohort Growth Sensitivity Analysis (`2027–2031+`)

Maintaining the **`<= 12:1`** student-to-examiner invariant guarantees that individual examiner load remains constant at **`~62.7 examiner-hours/year`** from Launch Cohort 1 through maximum campus scale:

| Institutional Stage | Total Students (`B.Sc. / M.Sc.`) | Examiner Pool (`<= 12:1`) | Regular Viva Hours / Yr | Gate Panel Hours / Yr | Combined Hours / Yr | Load / Examiner / Year |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Cohort 1 Launch (`Fall 2027`)** | `120` (`80 / 40`) | `14` *(pioneer `8.6:1`)* | `360 h` | `240 h` | `600 h` | **`42.9 h/yr`** *(100% human fallback ready!)* |
| **Phase 2 Scaling (`2028`)** | `300` (`220 / 80`) | `35` *(`8.6:1`)* | `900 h` | `660 h` | `1,560 h` | **`44.6 h/yr`** |
| **Steady State (`2030`)** | **`800` (`600 / 200`)** | **`67` (`11.94:1`)** | **`2,400 h`** | **`1,800 h`** | **`4,200 h`** | **`62.7 h/yr`** *(Canonical Baseline)* |
| **Upper Campus Cap (`2031+`)** | `1,200` (`900 / 300`) | `100` (`12.00:1`) | `3,600 h` | `2,700 h` | `6,300 h` | **`63.0 h/yr`** |

> **EU AI Act Fallback Proof:** Even in **Cohort 1 (`Fall 2027`)**—before the `2 Dec 2027` EU AI Act Annex III deadline—running **100% human-conducted vivas** with zero AI pre-screening requires only **`42.9 examiner-hours/year`** per pioneer faculty member (`~1.07` work-weeks/year), proving that CHU's assessment integrity does not depend on unproven AI tooling.
