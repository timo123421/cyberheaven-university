---
title: "Open Campus Honor Code, Privacy Consent & Revocation Policy"
last_verified: "2026-12-29"
---

# Open Campus Honor Code & Verification Policy

CyberHeaven University's Open Campus relies on open-source engineering integrity, transparent cryptographic credentials, and explicit learner privacy consent. Every participant who submits graded exams or Signature Lab assignments agrees to the standards below.

---

## 1. Open-Book Online Exam Rules vs. On-Campus Tier 0

- **Open-Book Self-Paced Format:** Because Open Campus graded exams are taken online without invasive surveillance or proctoring spyware, they are explicitly **open-book and open-notes**. You may consult CHU syllabi, textbooks, RFCs, standards, and your own calculators or Python scripts while solving problems.
- **Individual Mastery Obligation:** Submitted answers must reflect your own understanding and calculations. Automated brute-forcing, credential-farming across multiple GitHub accounts, scraping or redistributing exam items/solutions, or attempting to exploit the GitHub Actions grading workflow violates this Honor Code and triggers immediate credential revocation.
- **Rate Limit Discipline:** Each learner is limited to **3 graded exam attempts per course in any rolling 24-hour window** (`pass_mark = 70%`, `>= 14/20`).
- **Distinction from Campus Tier 0 Doctrine:** On-campus CHU degree programs (planned Fall 2027) enforce physically air-gapped **Tier 0** examinations and live two-examiner chalkboard vivas (`62.7 examiner-hours/year` model). Open Campus online certificates do **not** claim to replicate physically proctored Tier 0 examination conditions.

---

## 2. Original Work, Attribution & Five-Phase Assignment Integrity

Every Signature Lab assignment repository submitted for Open Campus verification must satisfy four integrity rules:

1. **Repository Ownership:** The repository must be **public** and owned by the exact GitHub account opening the submission issue.
2. **Substantive Five-Phase Engineering:** Your `report.md` must contain genuine, original technical documentation across all five required sections (`## Build`, `## Prove`, `## Break`, `## Defend`, `## Litigate`) meeting the course's minimum word count, paired with working code/proofs/tests in the repository.
3. **Explicit Attribution & AI Disclosure:** If you use open-source libraries, academic papers, or AI coding assistants (consistent with Tier 1 provenance discipline), you must cite external sources clearly and verify every line of code, mathematical derivation, and test case yourself. Plagiarizing another learner's repository or submitting empty/generated filler text results in rejection or revocation.
4. **Defensive & Isolated Synthetic Scope Only:** Strictly honoring the [CHU Adversarial Ethics Covenant](../institution/ethics-covenant.md) and [EU 2021/821 Export Compliance](../heavenforge/export-compliance.md), assignment repositories must operate solely on local synthetic toy targets, isolated test vectors, or authorized synthetic sandboxes. **Never** publish weaponized exploits, malware binaries, real-world target scans, leaked credentials, or copyrighted textbooks/PDFs.

---

## 3. Public Verification Consent & Privacy Disclosure

!!! warning "Mandatory Public Record Notice"
    CyberHeaven Open Campus is a GitHub-native public verification ledger. By checking the required consent checkbox on an Exam or Assignment GitHub Issue Form, you explicitly consent that:

    - Your chosen **Certificate Display Name** (`<= 80` characters),
    - Your **GitHub username**,
    - Your **course completion records** (`records/<your-github-login>/`), and
    - Your **cryptographically signed certificates** (`certificates/<cert-id>.json` and `certificates/<cert-id>.svg`)

    will be published publicly in the `timo123421/cyberheaven-university` Git repository and readable by anyone verifying your credential.

- **Pseudonymity Option:** If you prefer not to publish your legal name in a public Git repository, you may enter a consistent professional handle or pseudonym in the `Full Name` field (`<= 80` characters). Never submit sensitive personal data (addresses, government IDs, phone numbers, dates of birth, or private emails).
- **Zero Tracking Cookies:** The Open Campus portal uses zero third-party analytics or advertising cookies; exam drafts stay strictly in your own browser's `localStorage`.

---

## 4. Credential Revocation (`W3C Bitstring Status List v1.0`)

Repository maintainers (`ADMIN` / `MAINTAIN`) may revoke an issued certificate via the signed `campus-revoke` workflow (flipping the credential's bit from `0` to `1` in `certificates/status.json`) in three cases:

1. Confirmed academic dishonesty, plagiarism, automated answer-farming, or workflow abuse;
2. Material violation of the CHU Adversarial Ethics Covenant (e.g., publishing real-world target attacks or copyrighted dumps);
3. Voluntary retraction requested by the credential holder via GitHub Issue.

Because `certificates/status.json` uses a 131,072-bit W3C Bitstring Status List signed with Ed25519, revocation takes effect globally across all online and offline verifiers without deleting historical audit integrity or affecting neighboring credentials.

---

## 5. Mandatory Non-Accredited Status Disclaimer

**CyberHeaven University is an open-source founding curriculum blueprint and Open Campus platform; it is not yet an accredited university and does not award state-accredited degrees.**

Every Open Campus certificate permanently displays the following mandatory attestation:

> *Certificate of Completion — CyberHeaven University Open Curriculum. Attests successful completion of this course's online assessment. Not an accredited academic degree or official academic credit.*
