# CyberHeaven University Open Campus — Public Certificates Registry

This directory stores publicly verifiable Open Campus certificates issued automatically upon completion of course exams and assignments (or full year/program milestones):

- `certificates/<id>.json` — Ed25519-signed W3C VCDM 2.0 / Open Badges 3.0 Verifiable Credential (`eddsa-jcs-2022`).
- `certificates/<id>.svg` — Printable vector certificate with official CHU seal, border frame, QR verification code, and non-accredited open-curriculum disclaimer.
- `certificates/status.json` — Ed25519-signed W3C Bitstring Status List v1.0 revocation bitstring (`131,072` bits, MSB-first, gzip + multibase `u`).
- `certificates/index.json` — Public certificate index and BitstringStatusList index allocator.

> **Important Notice:** Certificate of Completion — CyberHeaven University Open Curriculum. Attests successful completion of online open-curriculum assessments. Not an accredited academic degree or official academic credit.
