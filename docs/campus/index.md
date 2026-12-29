---
title: "CyberHeaven Open Campus — Self-Paced Study, Automated Exams & Verifiable Certificates"
last_verified: "2026-12-29"
---

# CyberHeaven Open Campus

**Learn all `115` courses free, practice in your browser, pass automated GitHub-native exams & Five-Phase assignments, and earn Ed25519-signed W3C Verifiable Credentials.**

!!! warning "Honest Institutional Status"
    CyberHeaven University is an open-source founding curriculum blueprint and Open Campus platform; it is not yet an accredited university and does not award state-accredited degrees. Open Campus certificates are **Certificates of Completion** attesting to successful completion of online open-curriculum assessments — not statutory academic credit or accredited degrees.

---

## Quick Access

| Open Campus Portal | Purpose |
| :--- | :--- |
| [**Open Campus Course Index (`115` Units)**](courses/index.md) | Launch interactive Practice Quizzes, Graded Exams, and Signature Lab Assignments for every B.Sc., Gate, Elective, EAC, and M.Sc. unit |
| [**Student Dashboard**](dashboard.md) | Look up any GitHub username to track course completions, year/program progress bars, and issued certificates |
| [**Certificate Verifier & PDF Printer**](verify.md) | Verify any CHU certificate's Ed25519 signature & W3C Bitstring Status List live in your browser, print to PDF, or add to LinkedIn |
| [**Open Campus Honor Code**](honor-code.md) | Exam rules, original-work attribution, public verification consent disclosure, and revocation policy |
| [**Open Campus FAQ**](faq.md) | GitHub sign-in, 3 attempts/24h limit, assignment repository rules, certificates, revocation, and giscus opt-in |

---

## How the GitHub-Native Open Campus Works

CyberHeaven Open Campus operates with **zero proprietary LMS servers, zero tuition, zero tracking cookies, and zero hidden grading databases**. Every step runs transparently on GitHub Pages, GitHub Issue Forms, GitHub Actions, and open W3C cryptographic standards:

```mermaid
flowchart LR
    L["1. Learn<br/>115 Course Syllabi +<br/>10 Python Labs + 5 Formal Stacks"] --> P["2. Practice<br/>10 Instant-Feedback MCQs<br/>in Browser + MathJax"]
    P --> E["3. Graded Exam<br/>20 MCQ/Numeric Items<br/>via GitHub Issue Form"]
    P --> A["4. Signature Lab<br/>Public GitHub Repo<br/>(5-Phase report.md)"]
    E --> GA["GitHub Actions Grader<br/>AES-256-GCM Key Bank<br/>(Pass >= 70%, 3/24h Cap)"]
    A --> GA
    GA --> REC["Public Record Updated<br/>records/<user>/index.json"]
    REC --> CERT["Ed25519-Signed Certificate<br/>W3C VCDM 2.0 + OB3 JSON & SVG<br/>+ BitstringStatusList"]
    CERT --> VER["In-Browser Verifier<br/>WebCrypto Ed25519 + PDF + LinkedIn"]
```

### Step-by-Step Learner Workflow

1. **Study Any Course:** Open any of the `115` syllabi in the [Master Course Catalog](../catalog/index.md) and work through the 16-week readings, Math-to-Metal exercises, and [open-source labs](../labs/index.md). Every course page displays a direct **Open Campus** action banner at the top.
2. **Take the In-Browser Practice Quiz:** Navigate to the course's Open Campus studio (`campus/courses/<code-lower>/`) and complete the **10 interactive practice MCQs** with instant explanations and MathJax rendering.
3. **Complete the 20-Item Graded Exam:** Answer all `20` MCQ and numeric problems in the Exam tab (drafts save locally in your browser). Click **Open Prefilled Exam Submission Issue**, confirm your public verification consent checkbox, and submit the GitHub Issue.
   - GitHub Actions decrypts the course answer key (`assessments/keys.enc`), grades your attempt automatically (`pass_mark = 70%`, i.e., `>= 14/20`), enforces the **3 attempts per course per 24 hours** rate limit, updates `records/<your-github-login>/index.json`, posts your score as a comment, and closes the issue.
4. **Submit Your Five-Phase Signature Lab Assignment:** Publish a **public GitHub repository owned by your own GitHub account** containing all required course deliverables — always including `README.md` and `report.md` with all five headings (`## Build`, `## Prove`, `## Break`, `## Defend`, `## Litigate`) meeting the course's minimum word count — and submit the repository URL via the prefilled **Assignment Submission** GitHub Issue Form.
5. **Receive Automatic Verifiable Certificates:** Once **both** the Graded Exam is passed and the Assignment repository is accepted (in either order), GitHub Actions automatically mints and commits:
   - `certificates/<id>.json` — W3C VCDM 2.0 / Open Badges 3.0 credential signed with CHU's Ed25519 issuer key (`eddsa-jcs-2022`) and indexed on `certificates/status.json` (`W3C Bitstring Status List v1.0`).
   - `certificates/<id>.svg` — Archival landscape diploma SVG with embedded QR code linking to `campus/verify/?id=<id>`.

---

## Automatic Credential Progression Ladder

Completing individual courses automatically unlocks higher-level Open Curriculum milestones without manual petitions:

| Credential Kind | Automatic Issuance Rule |
| :--- | :--- |
| **Course Certificate** | Pass the course Graded Exam (`>= 70%`) **and** pass the Five-Phase Signature Lab Assignment verification |
| **B.Sc. Year-Level Certificates (`Y1`–`Y4`)** | Complete all core units and the Qualifying Gate (`GATE-I`..`GATE-IV`) for that B.Sc. year (Year 4 includes any `2` of `ELC-401..412`) |
| **B.Sc. ASCE Full Open Curriculum Certificate** | Complete all `4` B.Sc. Years (`45` core units + any `2` Technical Electives `ELC-401..412` + `GATE-I..IV`; Optional EAC Physics excluded/separate) |
| **Optional ABET EAC Physics Endorsement** | Complete `PHY-131`, `PHY-231`, and `PHY-331` |
| **M.Sc. FCAD Track Program Certificate (`Tracks A–F`)** | Complete Universal Core (`CHU-501..504`), all `6` units of your chosen Track (`A`–`F`), `4` of `6` Cross-Track Seminars (`CHU-6S1..6S6`), Residency (`CHU-701`), and Thesis (`CHU-702`) |
| **5-Year Integrated Honors (4+1) Open Curriculum Certificate** | Complete the combined B.Sc. ASCE + M.Sc. FCAD Open Curriculum sequence |

---

## LMS Common Cartridge (`.imscc`) Import for Universities & Instructors

Institutions, faculty, and study groups can import CyberHeaven University's entire `115`-unit curriculum into **Canvas**, **Moodle**, **Blackboard**, or **Sakai** using standard **IMS Common Cartridge v1.3** packages generated from this repository:

```powershell
# Generate dist/chu-open-campus.imscc (contains syllabi links, QTI 1.2 practice quizzes, and assignment briefs — ZERO exam answer keys)
python scripts/export_imscc.py
```

- **Canvas LMS:** Course `Settings` -> `Import Course Content` -> Content Type: **Common Cartridge 1.x Package** -> upload `chu-open-campus.imscc` (also attached to official GitHub Releases).
- **Moodle (`4.x`):** Course `More` -> `Course reuse` -> `Restore` -> upload `chu-open-campus.imscc` (IMS Common Cartridge 1.3 auto-detected into Moodle course modules and QTI question bank).
- **Blackboard Learn / Sakai:** Use `Packages and Utilities -> Import Package` (Blackboard) or `Site Info -> Import from Archive File` (Sakai).

> **Security Guarantee:** Exported `.imscc` archives include **only** syllabus links, Five-Phase assignment briefs, and the `10`-question **Practice Quizzes** (IMS QTI 1.2). Graded exam answer keys are never embedded in `.imscc` exports or client-side bundles.

---

## Need Help or Want to Discuss a Course?

Every course page includes a prefilled **Ask a Question (GitHub Q&A)** link opening a tagged topic in [GitHub Discussions](https://github.com/timo123421/cyberheaven-university/discussions). Before submitting your first graded assessment, please review the [Open Campus Honor Code](honor-code.md) and [Open Campus FAQ](faq.md).
