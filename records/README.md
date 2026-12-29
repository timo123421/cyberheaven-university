# CyberHeaven University Open Campus — Public Learner Records

This directory stores consented public progress records written by the automated GitHub Actions grader (`campus-grade.yml`):

- `records/<github-login-lower>/index.json` — Aggregated learner progress & issued certificate summary consumed by the Open Campus Student Dashboard.
- `records/<github-login-lower>/<course-code-lower>.json` — Detailed per-course exam attempt history (enforcing the 3 attempts / 24h rate limit), accepted assignment commit metadata, and issued certificate reference.

Records are created strictly after explicit learner consent on the GitHub Issue submission form.
