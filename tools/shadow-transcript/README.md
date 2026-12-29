# CyberHeaven University — Dual Shadow Transcript Reference CLI (`v1.1`)

Reference Python implementation of CHU's **Dual Shadow Transcript** architecture (`Founding Charter Edition v1.1`, Section 8):

- **Technical Employer Credential:** 1EdTech **Open Badges 3.0** / **CLR 2.0** built on **W3C Verifiable Credentials Data Model 2.0** (`https://www.w3.org/ns/credentials/v2`, W3C Recommendation 15 May 2025) signed with **Ed25519** (`cryptography`) over canonical JSON, carrying zero unnecessary PII.
- **Instant Privacy-Preserving Revocation:** W3C **Bitstring Status List v1.0** (`BitstringStatusListEntry` + signed `BitstringStatusListCredential`, 131,072-bit gzip + multibase `u` base64url compressed bitstring, MSB-first bit order).
- **Formal EU Academic Recognition Companion:** Companion **European Learning Model (ELM) / European Digital Credentials (EDC)** metadata envelope (EQF level 6/7, ECTS & `2:1` US CH, assessment mode, NVAO/RIO QA reference) cryptographically bound via SHA-256 digest to the Open Badges 3.0 credential, with explicit **Commission Implementing Regulation (EU) 2026/1731** / non-QEAA legal-status notice.

## Quickstart

```powershell
# Run end-to-end cryptographic demonstration
python tools/shadow-transcript/cli.py demo

# Run full pytest verification suite
python -m pytest -q tests/tools
```

See [Shadow Transcript Architecture & Legal Analysis](../../docs/assessment/shadow-transcript.md) for the complete technical and regulatory specification.
