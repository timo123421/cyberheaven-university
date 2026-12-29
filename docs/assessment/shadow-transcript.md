---
title: "Dual Shadow Transcript — Verifiable Credentials & European Legal Recognition"
last_verified: "2026-12-29"
---

# Dual Shadow Transcript Architecture

**Cryptographic Skill Verification (`Open Badges 3.0 / CLR 2.0` on `W3C VCDM 2.0` + `BitstringStatusListEntry`) Paired with Formal EU Academic Recognition (`ELM / EDC`).**

![Dual Shadow Transcript Cryptographic Verification Architecture](../assets/images/institution/portal-shadow-transcript.webp)

In an era where unverified take-home assignments and LLM-generated code erode trust in traditional letter-grade transcripts, employers and graduate admissions boards need cryptographic proof of *what* a graduate actually built, formally proved, broke, defended, and litigated under air-gapped Tier 0 or audited Tier 1 conditions. At the same time, European universities must deliver legally interoperable academic credentials recognized under Bologna, Dutch WHW/NVAO accreditation, and evolving **eIDAS 2.0 / EUDI Wallet** regulations.

CyberHeaven University resolves both requirements through a **Dual Shadow Transcript** backed by a working open-source reference implementation in `tools/shadow-transcript/` (CLI & Python library) and verified by an automated `pytest` suite (`tests/tools/test_shadow_transcript.py`).

---

## Why Dual Issuance Is Legally & Technically Mandatory

No single credential format currently satisfies both global technical-employer verification and formal European statutory recognition:

| Dimension | Track 1: Open Badges 3.0 / CLR 2.0 (`W3C VCDM 2.0`) | Track 2: European Learning Model (`ELM`) / `EDC` Companion |
| :--- | :--- | :--- |
| **Primary Audience** | Technical hiring teams, open-source maintainers, international labs, automated skill-matching portals | EU/EEA ministries, foreign universities (ENIC-NARIC), NVAO/DUO-RIO registers, statutory regulators |
| **Underlying Standards** | **W3C Verifiable Credentials Data Model 2.0** (`https://www.w3.org/ns/credentials/v2`, Recommendation **15 May 2025**); **1EdTech Open Badges 3.0** (announced 29 May 2024; spec doc v1.4.5, **29 June 2026**) & **CLR 2.0** | **European Learning Model (ELM)** semantic ontology + **European Digital Credentials for Learning (EDC)** institutional e-Seal profile |
| **Key Verified Claims** | Issuer DID (`did:web:cyberheaven.edu`), pseudonymous learner DID (**zero unnecessary PII**), competency criteria, ENISA ECSF alignments, `SLSA v1.2` / Git / viva **SHA-256 `provenanceHash`**, AI Tier (`Tier 0` / `Tier 1`) | **EQF Level** (`6` for B.Sc. ASCE / `7` for M.Sc. FCAD), `NLQF`, exact **ECTS** & `2:1` **US Credit Hours**, `28 h/ECTS` study hours, assessment mode, **NVAO / DUO-RIO / OER** quality-assurance reference |
| **Revocation Mechanism** | **W3C Bitstring Status List v1.0** (`BitstringStatusListEntry`, Recommendation 15 May 2025): `131,072`-bit (`16,384`-byte) gzip + multibase `u` compressed bitstring signed as a `BitstringStatusListCredential` | Institutional revocation register + e-Seal status validation + cryptographic `linkedOpenBadgeDigest` cross-binding |
| **eIDAS 2.0 / `Reg. (EU) 2026/1731` Legal Status** | **NOT a QEAA:** Open Badges 3.0 omits native ELM academic fields and confers **no statutory QEAA status** under eIDAS 2.0 | Explicitly carries non-QEAA / **Commission Implementing Regulation `(EU) 2026/1731` (15 July 2026)** notice: core EUDI Wallet specs center on SD-JWT VC / ISO mdoc while recitals reference W3C VCDM educational attestations pending finalized EU profiles; statutory Dutch degree conferral rests on the institutional e-Seal EDC / DUO-RIO register |

---

## Cryptographic Issuance, Verification & Revocation Architecture

Every verified course completion (`MTH-121` through `FRG-421`, `CHU-501..702`) and Qualifying Gate (`GATE-I..IV`) passes through CHU's four-layer assessment integrity pipeline (air-gapped Tier 0 labs, signed Git/SLSA provenance in the [Formal Verification Foundry](../heavenforge/formal-foundry.md), structured human vivas audited at **`62.7 examiner-hours/year`** across `67` staff at `800` students, and **EU AI Act Art. 5 / Art. 50** compliant workflows) before the Registrar HSM issues the dual credential bundle:

```mermaid
sequenceDiagram
    autonumber
    participant LAB as HeavenForge Foundry & Exam Panel
    participant REG as CHU Registrar Issuer (HSM Ed25519)
    participant SL as Public BitstringStatusListCredential (131,072 bits)
    participant HOLD as Student Wallet (Pseudonymous DID)
    participant VER as Employer / Academic Verifier (Offline CLI)

    LAB->>REG: Signed Viva Rubric + Git/SLSA v1.2 Build L3/Source L4 Digest
    REG->>REG: Allocate unused statusListIndex (bit = 0)
    REG->>REG: Sign OB3 VCDM 2.0 VC (Ed25519 canonical JSON, ZERO PII)
    REG->>REG: Compute SHA-256(canonical OB3 VC) & Sign ELM/EDC Companion Envelope
    REG-->>HOLD: Deliver Dual Bundle (OB3 VC + CLR 2.0 + ELM Companion)
    REG->>SL: Publish signed compressed BitstringStatusListCredential (gzip + base64url)

    HOLD->>VER: Present OB3 VC / CLR 2.0 (+ ELM Companion if academic recognition needed)
    VER->>SL: Fetch signed BitstringStatusListCredential (herd-anonymous 131,072-bit list)
    VER->>VER: 1. Verify OB3 Ed25519 signature over canonical JSON
    VER->>VER: 2. Check ZERO PII fields & VCDM 2.0 / OB3 schema
    VER->>VER: 3. Verify StatusList signature + check bit[statusListIndex] == 0
    VER->>VER: 4. Verify ELM Ed25519 signature + cross-digest match + EQF/ECTS/2026/1731 notice
    VER-->>HOLD: Cryptographic Verification PASS (Zero phone-home to issuer!)

    Note over REG,SL: Post-Issuance Academic Integrity Breach or Clerical Correction
    REG->>SL: Flip bit[statusListIndex] = 1 (MSB-first), re-compress & re-sign Status List
    VER->>SL: Re-check bit[statusListIndex] == 1 -> Verification REJECTED (Neighbors Unaffected!)
```

### Privacy-by-Design & Herd-Anonymity Guarantees
1. **Zero Unnecessary PII in Public Assertions:** Public Open Badges 3.0 assertions identify the recipient strictly via a pseudonymous decentralized identifier (`did:key:...` or `urn:uuid:...`). Legal name, Dutch BSN, date of birth, email, and address are **programmatically rejected** by CHU's verifier (`FORBIDDEN_PII_KEYS` guard) so students can publicly link verified cryptographic badges to open-source profiles or job applications without personal data leakage.
2. **No Phone-Home Tracking on Verification:** Because `BitstringStatusListCredential` packs **131,072 credential status bits** into a single cached, issuer-signed file (compressing to `<100` base64url characters when sparse), employers verify revocation status **locally without revealing to CHU which specific student or employer is verifying a credential**.
3. **MSB-First Single-Bit Revocation Precision:** Following W3C Bitstring Status List v1.0, each index maps deterministically to `byte = index // 8`, `mask = 1 << (7 - (index % 8))`. Revoking index `1007` invalidates only index `1007` while leaving adjacent indices `1006` and `1008` strictly valid.

---

## Reference Python Implementation & CLI Verification

The complete reference library and CLI live in `tools/shadow-transcript/`:

- `tools/shadow-transcript/shadow_transcript/crypto.py` — Ed25519 key generation/PEM/JWK export (`cryptography`), canonical JSON serialization (`sort_keys=True`, compact UTF-8), and domain-separated `DataIntegrityProof` (`eddsa-jcs-2022` style) signing and verification.
- `tools/shadow-transcript/shadow_transcript/status_list.py` — W3C **Bitstring Status List v1.0** (`BitstringRevocationList`, 131,072-bit default, MSB-first bit operations, deterministic `gzip(mtime=0)` + multibase `u` base64url, signed `BitstringStatusListCredential` verification).
- `tools/shadow-transcript/shadow_transcript/credentials.py` — **Open Badges 3.0** and **CLR 2.0** VCDM 2.0 issuance, zero-PII enforcement, validity window checking, and full offline verification.
- `tools/shadow-transcript/shadow_transcript/elm.py` — Companion **ELM / EDC** metadata envelope generator and verifier enforcing EQF 6/7 validation, exact `2:1` ECTS-to-US-CH conversion, SHA-256 cross-digest binding to the OB3 VC, and the mandatory **Reg. `(EU) 2026/1731` / non-QEAA** legal notice.
- `tools/shadow-transcript/cli.py` — Standalone CLI supporting `keygen`, `init-status-list`, `issue`, `revoke`, `verify`, and `demo`.

### Live CLI Demo Output

Running `python tools/shadow-transcript/cli.py demo` executes the full cryptographic lifecycle (Ed25519 issuance of OB3 + ELM + CLR 2.0 -> valid verification -> payload tampering rejection -> bitstring index `42` revocation rejection):

```json
{
  "issuer_did": "did:web:cyberheaven.edu",
  "verification_method": "did:web:cyberheaven.edu#key-1",
  "bitstring_size_bits": 131072,
  "bitstring_encoded_length_chars": 69,
  "step_1_issue_and_verify_ob3": {
    "valid": true,
    "checks": {
      "vcdm2_ob3_schema": true,
      "zero_pii": true,
      "ed25519_signature": true,
      "validity_window": true,
      "bitstring_status_active": true
    }
  },
  "step_2_verify_elm_companion": {
    "valid": true,
    "eqfLevel": 6,
    "ectsCredits": 5.0,
    "isQualifiedEAA": false,
    "checks": {
      "elm_ed25519_signature": true,
      "eqf_level_valid": true,
      "ects_and_2to1_us_ch": true,
      "assessment_and_qa_present": true,
      "eu_2026_1731_non_qeaa_notice": true,
      "ob3_cross_digest_match": true
    }
  },
  "step_3_verify_clr2_bundle": {
    "valid": true,
    "checks": {
      "clr_outer_signature": true,
      "has_embedded_badges": true,
      "badge_0_valid": true
    }
  },
  "step_4_tampered_payload_rejected": {
    "valid": false,
    "errors": [
      "Ed25519 signature verification failed (tampered payload or wrong public key)"
    ]
  },
  "step_5_revoked_index_42_rejected": {
    "valid": false,
    "errors": [
      "Credential REVOKED at BitstringStatusList index 42 (bit=1)"
    ]
  }
}
```

### Automated Test Coverage (`tests/tools/test_shadow_transcript.py`)

Running `python -m pytest -q tests/tools` validates all 12 security and schema invariants:
1. Valid Ed25519 sign + verify across VCDM 2.0 / Open Badges 3.0 and `BitstringStatusListEntry`.
2. Parameterized payload tampering rejection (modifying achievement title, provenance hash, status list index, or `validFrom`).
3. Rejection under a mismatched Ed25519 public key.
4. Byte-boundary bitstring revocation (`index 1007` revoked and rejected while immediate neighbors `1006` and `1008` remain accepted).
5. Rejection of unsigned or forged `BitstringStatusListCredential` replacements.
6. Programmatic zero-PII enforcement on public assertions.
7. Companion ELM/EDC schema validation (`EQF 6` B.Sc. and `EQF 7` M.Sc., invalid EQF rejected, `2:1` US CH arithmetic, `Reg. (EU) 2026/1731` / non-QEAA notice, and cross-digest mismatch rejection).
8. CLR 2.0 multi-badge bundling and revocation cascade.
9. End-to-end CLI subprocess lifecycle (`keygen -> init-status-list -> issue -> verify -> revoke -> verify -> demo`).

---

## References & Bibliography

- 1EdTech Consortium. (2024–2026). *Open Badges Specification v3.0* (announced 29 May 2024; document version 1.4.5, 29 June 2026) and *Comprehensive Learner Record (CLR) Standard v2.0*. Available at `https://www.1edtech.org/standards/open-badges`.
- European Commission. (2024–2026). *European Learning Model (ELM) & European Digital Credentials for Learning (EDC)*. Europass / Directorate-General for Employment, Social Affairs and Inclusion, Brussels.
- European Commission. (2026, July 15). *Commission Implementing Regulation (EU) 2026/1731 laying down rules for the application of Regulation (EU) No 910/2014 as regards electronic attestations of attributes and European Digital Identity Wallets*. *Official Journal of the European Union*.
- World Wide Web Consortium (W3C). (2025, May 15). *Verifiable Credentials Data Model v2.0* [W3C Recommendation]. Available at `https://www.w3.org/TR/vc-data-model-2.0/`.
- World Wide Web Consortium (W3C). (2025, May 15). *Bitstring Status List v1.0* [W3C Recommendation]. Available at `https://www.w3.org/TR/vc-bitstring-status-list/`.
