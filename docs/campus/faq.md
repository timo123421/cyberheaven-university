---
title: "Open Campus FAQ — Exams, Assignments, Certificates & Technical Guide"
last_verified: "2026-12-29"
---

# Open Campus Frequently Asked Questions

Answers to the most common questions about studying, submitting assessments, verifying certificates, and deploying CyberHeaven Open Campus.

---

## Accounts & Signing In

### Do I need to create a CyberHeaven University account?
No. You only need a standard free **GitHub account**. Studying all `115` syllabi, running the `10` Python labs, taking in-browser Practice Quizzes, viewing the Student Dashboard, and verifying certificates require **no login at all**. Signing into GitHub is required only when you submit a Graded Exam or Assignment via GitHub Issue Forms, or ask a question in GitHub Discussions.

### Why does Open Campus use GitHub Issues and Actions instead of a traditional LMS?
Traditional LMS platforms require paid cloud servers, proprietary user databases, and opaque grading records. Using GitHub Issues + Actions + Pages makes the entire curriculum, grading engine, public verification ledger, and Ed25519 certificate pipeline 100% open-source, auditable, free to run, and forkable by any university or study group worldwide.

---

## Practice Quizzes & Graded Exams

### What is the difference between the Practice Quiz and the Graded Exam?
- **Practice Quiz (`10` MCQs):** Runs completely in your browser with immediate green/red feedback, MathJax equations, and detailed engineering explanations. Unlimited attempts, nothing submitted to GitHub.
- **Graded Exam (`20` MCQ + numeric items):** Answer keys are **never** embedded in the website or public JSON files; they are encrypted with AES-256-GCM inside `assessments/keys.enc` and decrypted only inside GitHub Actions. Submitting the prefilled GitHub Issue triggers automated server-side grading (`>= 70%` / `14/20` to pass).

### How does the 3 attempts per 24 hours limit work?
To encourage genuine study rather than brute-force guessing, the automated grader inspects your recorded attempt timestamps for each course and enforces a hard cap of **3 graded attempts per course within any rolling 24-hour window**. If you hit the limit, wait until the oldest attempt within the window is more than 24 hours old before submitting again. Practice Quizzes are always unlimited.

### How are numeric exam questions graded?
Every numeric question specifies exact units and rounding precision in the prompt and is graded against a tight positive absolute tolerance (`|submitted - answer| <= tolerance`). Enter plain decimal numbers (for example `42`, `3.14`, `-0.25`) without units, commas, or `%` signs.

---

## Signature Lab Assignments

### What repository format is required for Assignment submission?
Your submission must link to a **public GitHub repository owned by your own GitHub username** (i.e., `https://github.com/<your-username>/<repo-name>`). The automated verifier checks via the GitHub API that:

1. Repository owner matches the GitHub user who opened the issue;
2. Every file listed in the course's `deliverables` exists in the repository (always including `README.md` and `report.md`);
3. `report.md` contains all five required Markdown headings in order:
   - `## Build`
   - `## Prove`
   - `## Break`
   - `## Defend`
   - `## Litigate`
4. `report.md` meets or exceeds the course's `min_report_words` prose floor (`>= 500`–`800` words depending on course).

### Can I complete the Exam and Assignment in either order?
Yes. You can pass the Graded Exam first and submit the Assignment later, or submit the Assignment first and take the Graded Exam later. As soon as **both** show passed/accepted on your `records/<user>/index.json`, the workflow automatically issues your course certificate (and checks whether you have also unlocked a Year-Level or Full Program certificate!).

---

## Certificates, Verification & Revocation

### How do I verify, print, or share my certificate on LinkedIn?
Open your certificate link (`campus/verify/?id=<cert-id>`) from the GitHub Issue confirmation comment or your [Student Dashboard](dashboard.md). The verifier checks the Ed25519 signature and live W3C Bitstring Status List in your browser, renders the framed official certificate, and provides one-click **Print / Save as PDF**, **Add to LinkedIn**, **Official Certificate SVG**, and **Download Signed JSON-LD** buttons.

### What if my browser does not support WebCrypto Ed25519?
Modern Chrome (113+), Edge, Firefox (129+), and Safari (17+) verify Ed25519 natively. If you use an older browser or prefer air-gapped verification, clone the repository and verify offline with Node.js 20+:

```bash
node -e "const v=require('./docs/javascripts/verify.js'),fs=require('fs'),r=p=>JSON.parse(fs.readFileSync(p,'utf8'));v.verifyCredential({credential:r('certificates/<cert-id>.json'),statusListCredential:r('certificates/status.json'),issuerKey:r('docs/campus/issuer-key.json')}).then(x=>console.log(JSON.stringify({valid:x.valid,revoked:x.revoked,errors:x.errors},null,2)))"
```

Or use the Python reference CLI: `python tools/shadow-transcript/cli.py verify --public-key <pub.pem> --vc <cert.json> --status-list <status.json>`.

### How does certificate revocation work?
Every certificate carries a `statusListIndex` pointing to a single bit inside the signed 131,072-bit W3C Bitstring Status List at `certificates/status.json`. Repository maintainers (`ADMIN` / `MAINTAIN`) can flip a compromised or retracted credential's bit to `1` via the `campus-revoke` workflow, causing all online and offline verifiers to display **REVOKED** as soon as they fetch the updated status list (the GitHub Contents API reflects a new revocation immediately, while `raw.githubusercontent.com` CDN caches can take up to ~5 minutes to propagate it) without affecting any other learner's certificate.

### Are CyberHeaven Open Campus certificates accredited university credit?
**No.** CyberHeaven University is an open-source founding curriculum blueprint and Open Campus platform; it is not yet an accredited university and does not award state-accredited degrees. Every certificate explicitly states that it is a *Certificate of Completion — CyberHeaven University Open Curriculum* and not an accredited academic degree or official academic credit.

---

## Discussions, Giscus Opt-In & LMS Export

### How do I ask questions about a specific course?
Click **Ask a Question (GitHub Q&A)** in the Open Campus banner at the top of any of the `115` course pages (or inside the course's Open Campus studio). This opens a prefilled GitHub Discussion tagged with `[COURSE-CODE]` in the `Q&A` category.

### Can forks or self-hosted deployments enable inline Giscus comments on course pages?
Yes. The `overrides/main.html` theme template includes built-in **giscus** support, **disabled by default** (`extra.giscus.enabled: false` in `mkdocs.yml`) so the flagship portal loads zero third-party comment scripts or external iframes by default. Maintainers or self-hosted forks who want inline Discussions embedded below course pages can configure GitHub Discussions + the Giscus app and set:

```yaml
extra:
  giscus:
    enabled: true
    repo: "<owner>/<repo>"
    repo_id: "<REPO_ID>"
    category: "Q&A"
    category_id: "<CATEGORY_ID>"
    mapping: "pathname"
    theme: "preferred_color_scheme"
```

### Can instructors import CHU Open Campus courses into Canvas or Moodle?
Yes — run `python scripts/export_imscc.py` to generate a standards-compliant **IMS Common Cartridge v1.3** package (`dist/chu-open-campus.imscc`) containing syllabus links, QTI 1.2 practice quizzes (never exam keys), and assignment briefs. See [Open Campus Overview](index.md#lms-common-cartridge-imscc-import-for-universities-instructors).
