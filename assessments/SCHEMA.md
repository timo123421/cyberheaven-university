# CyberHeaven University (CHU) — Open Campus Assessment Schema (Wave 4)

**Canonical Source Directory (Private, Gitignored):** `assessments/src/<code-lowercase>.yaml` (`115` files — exact 1:1 mapping with `registry/courses.yaml`).
**Validator:** `python scripts/validate_assessments.py --paths assessments/src/<code-lowercase>.yaml` (or full-repo `python scripts/validate_assessments.py`).
**Gold-Standard Exemplar:** `assessments/src/mth-121.yaml`.

> **Security & Secret-Handling Rule:** Exam answer keys live ONLY in gitignored `assessments/src/*.yaml` and in the AES-256-GCM encrypted bundle `assessments/keys.enc` (decrypted only inside GitHub Actions using the `CHU_EXAM_KEY` secret). Public JSON files emitted to `docs/campus/data/<code-lowercase>.json` **MUST NEVER** contain `exam.items[*].answer` or `exam.items[*].tolerance`.

---

## 1. Source YAML Specification (`assessments/src/<code-lowercase>.yaml`)

Every file MUST match this exact structure:

```yaml
code: "MTH-121"                # Exact registry code from registry/courses.yaml
title: "Number Theory, Abstract Algebra & Applied Crypto Math"  # Exact registry title

practice:                      # EXACTLY 10 items, IDs p1..p10
  - id: "p1"
    type: "mcq"                # Practice items are always MCQ for instant browser feedback
    prompt: >-
      Question text. Use \( inline LaTeX \) or \[ display LaTeX \].
    options:                   # EXACTLY 4 distinct non-empty strings
      - "Option 0"
      - "Option 1"
      - "Option 2"
      - "Option 3"
    answer: 1                  # Integer 0..3 (0-based index into options)
    explanation: >-
      Rigorous explanation of why the correct option holds and why distractors fail.

exam:
  pass_mark: 0.7               # Canonical pass threshold (70% = 14/20)
  items:                       # EXACTLY 20 items, IDs e1..e20 (mix of mcq and numeric)
    - id: "e1"
      type: "mcq"
      prompt: >-
        Unambiguous exam prompt using \( LaTeX \).
      options:                 # EXACTLY 4 distinct non-empty strings
        - "Choice A"
        - "Choice B"
        - "Choice C"
        - "Choice D"
      answer: 2                # Integer 0..3

    - id: "e15"
      type: "numeric"
      prompt: >-
        State exact expected unit/format and rounding precision (e.g., exact integer
        or rounded to 2 decimal places).
      answer: 42               # Exact integer or float (NEVER string or boolean)
      tolerance: 0.01          # Strict positive absolute tolerance: |user - answer| <= tolerance

assignment:
  title: "Algebraic Broken-Glass Lab: Bare-Metal Modular, Curve & Didactic MLWE Verification"
  brief: >-
    Detailed engineering specification (>= 150 prose words) directly tied to the
    course's Five-Phase Signature Lab (or Qualifying Gate crucible), framed strictly
    for isolated synthetic Tartarus / Foundry / local reproducible lab execution.
  deliverables:                # Non-empty list; MUST include "README.md" and "report.md"
    - "README.md"
    - "report.md"
    - "src/algebra_core.py"
    - "tests/test_vectors.py"
  report_headings:             # EXACT 5-phase required headings in order
    - "## Build"
    - "## Prove"
    - "## Break"
    - "## Defend"
    - "## Litigate"
  min_report_words: 800        # Integer >= 500
  rubric:                      # Non-empty list; weights MUST sum to EXACTLY 100
    - criterion: "Build correctness & zero-dependency engineering discipline"
      weight: 25
    - criterion: "Mathematical proof rigor & invariant verification"
      weight: 25
    - criterion: "Break-phase synthetic fault diagnosis & root-cause analysis"
      weight: 20
    - criterion: "Defend-phase hardening, constant-time / invariant mitigation & tests"
      weight: 20
    - criterion: "Litigate-phase regulatory / disclosure dossier & reproducibility"
      weight: 10
```

### Authoring Precision & LaTeX / YAML Hygiene Rules
1. **LaTeX Delimiters:** Use `\(...\)` for inline math and `\[...\]` for display math so MathJax renders dynamically in `campus.js`. **YAML Tip:** Prefer folded/literal block scalars (`>-` or `|`) or single-quoted strings `'...'` whenever writing `\(` or `\mathbb{Z}` — inside double-quoted YAML strings `"..."`, backslashes must be doubled (`\\(`), otherwise PyYAML raises an escape error!
2. **Numeric Items:** Every technical/quantitative course should include at least `3–6` exact `numeric` items in `exam.items` (e.g., modular residues, entropy/Bayes/CUSUM/EVT/FAIR values, ECTS/SLO/latency calculations, protocol bit-widths, statutory deadline hours). Set `tolerance` tightly (`0.001`–`0.5` for integers, `0.01`–`0.5` matching requested rounding precision for floats) and double-check every answer with Python!
3. **Zero Unambiguous Traps / Zero Exam Dumps:** Every question must be original, aligned with the course's stable ILOs, Math-to-Metal links, and Oral Defence Question Bank, and have ONE indisputable answer. NEVER copy questions from external certification study guides or question banks.
4. **Apply Both v1.1 Errata & Statutory Dates:**
   - Viva capacity = **`62.7 examiner-hours/year`** (never `44.8 h/yr`).
   - Canonical **SLSA v1.2** = **Build Track `L0–L3`** (no Build L4) + **Source Track `L1–L4`** (**`Source L3`** = Continuous technical controls, **`Source L4`** = Two-party review).
   - **EU AI Act Digital Omnibus Reg. (EU) 2026/1744:** Art. 50 (`2 Aug 2026`), Art. 50(2) (`2 Dec 2026`), Art. 5 emotion-recognition ban, Annex III (`2 Dec 2027`; Annex III 5(c) = life/health insurance only), Annex I (`2 Aug 2028`).
   - **EU CRA:** Art. 14 (`11 Sep 2026`), CE / Art. 24(3) (`11 Dec 2027`).
   - **DORA `Del. Reg. (EU) 2025/301` Art. 5(1)(a):** two-limb clock — within **4 hours from classification as major** AND **no later than 24 hours from becoming aware**.
   - **NL Cbw / NIS2:** `15 Aug 2026`; **EU Dual-Use `Reg. (EU) 2021/821`** Annex I replaced `20 Nov 2026`.
5. **Hygiene & Safety Boundary:**
   - Zero forbidden tokens (`TODO`, `TBD`, `FIXME`, `lorem`), zero legacy v1.0 codes (`FRG-311`, `FRG-411`, `CHU-511..515`, `CHU-521`, `CHU-611..666`, `CHU-711`, `CHU-721`), zero Google Drive URLs/file IDs/raw `.pdf` filenames, zero Lean/Rocq `sorry`/`admit`.
   - Offensive-domain courses (`SEC-211`, `SEC-311`, `SEC-421`, `ELC-402`, `ELC-410`, `CHU-6E1..6E6`) MUST remain strictly conceptual, root-cause, and defender-framed on isolated synthetic Tartarus/Foundry targets — zero weaponized exploits, C2 implants, malware, or real-target scanning instructions.

---

## 2. Public Browser JSON Contract (`docs/campus/data/<code-lowercase>.json`)

Generated automatically by `@platform` (`scripts/build_campus.py`) from `assessments/src/*.yaml` + `registry/courses.yaml` for consumption by `@frontend`'s `docs/javascripts/campus.js`:

```json
{
  "code": "MTH-121",
  "title": "Number Theory, Abstract Algebra & Applied Crypto Math",
  "program": "bsc",
  "semester": 2,
  "discipline": "MTH",
  "ects": 5,
  "us_ch": 2.5,
  "ai_tier": "Tier 0",
  "course_page": "../../../bsc/year-1/mth-121/",
  "practice": [
    {
      "id": "p1",
      "type": "mcq",
      "prompt": "...",
      "options": ["...", "...", "...", "..."],
      "answer": 1,
      "explanation": "..."
    }
  ],
  "exam": {
    "pass_mark": 0.7,
    "item_count": 20,
    "items": [
      { "id": "e1", "type": "mcq", "prompt": "...", "options": ["...", "...", "...", "..."] },
      { "id": "e15", "type": "numeric", "prompt": "..." }
    ]
  },
  "assignment": {
    "title": "...",
    "brief": "...",
    "deliverables": ["README.md", "report.md", "..."],
    "report_headings": ["## Build", "## Prove", "## Break", "## Defend", "## Litigate"],
    "min_report_words": 800,
    "rubric": [{ "criterion": "...", "weight": 25 }]
  }
}
```

- **Exam Serialization Format (shared by `@frontend` `campus.js` and `@labs` `tools/campus/`):**
  `e1=2;e2=0;...;e15=42;...;e20=1` (semicolon-separated `id=value` pairs for `e1`..`e20`, where MCQ values are `0..3` and numeric values are decimal numbers).

---

## 3. Exclusive Wave 4 Assessment Ownership (`115` Files)

| Owner | Files (`assessments/src/<code-lowercase>.yaml`) | Count | Verifier |
| :--- | :--- | :-: | :--- |
| **`platform`** | `mth-121.yaml` (exemplar) | `1` | `@verify-bsc` |
| **`bsc-1`** | `mth-111`, `mth-112`, `prg-111`, `sys-111`, `sec-111`, `glp-111`, `sta-121`, `prg-121`, `prg-122`, `net-121`, `glp-122`, `gate-i` | `12` | `@verify-bsc` |
| **`bsc-2`** | `mth-211`, `sta-211`, `prg-211`, `sys-211`, `net-211`, `sec-211`, `mth-221`, `prg-221`, `sys-221`, `sec-221`, `ais-221`, `glp-221`, `gate-ii` | `13` | `@verify-bsc` |
| **`bsc-3`** | `frg-251`, `sta-311`, `sys-311`, `sec-311`, `sec-312`, `ais-311`, `prg-321`, `sys-321`, `sys-322`, `sec-321`, `sec-322`, `glp-321`, `gate-iii` | `13` | `@verify-bsc` |
| **`bsc-4`** | `frg-351`, `sec-411`, `ais-411`, `glp-411`, `elc-4xx-a`, `frg-412`, `sec-421`, `sys-421`, `glp-421`, `elc-4xx-b`, `frg-421`, `gate-iv` | `12` | `@verify-bsc` |
| **`electives`** | `elc-401..elc-412`, `phy-131`, `phy-231`, `phy-331` | `15` | `@verify-bsc` |
| **`msc-core`** | `chu-500..chu-504`, `chu-6s1..chu-6s6`, `chu-701`, `chu-702` | `13` | `@verify-msc` |
| **`tracks-1`** | `chu-6a1..chu-6a6` | `6` | `@verify-msc` |
| **`track-b-author`** | `chu-6b1..chu-6b6` | `6` | `@verify-msc` |
| **`tracks-2`** | `chu-6c1..chu-6c6`, `chu-6d1..chu-6d6` | `12` | `@verify-msc` |
| **`tracks-3`** | `chu-6e1..chu-6e6`, `chu-6f1..chu-6f6` | `12` | `@verify-msc` |
| **Total** | **Exact 1:1 coverage of `registry/courses.yaml`** | **`115`** | — |

*(Note exact Gate filenames: `gate-i.yaml`, `gate-ii.yaml`, `gate-iii.yaml`, `gate-iv.yaml` — matching `<code-lowercase>.yaml` for `GATE-I..GATE-IV`!)*
