"""
Companion European Learning Model (ELM) / European Digital Credentials (EDC) Metadata Envelope.

Architectural Rationale (CHU Founding Charter Edition v1.1, Section 8):
  Open Badges 3.0 excels at portable technical skill verification for employers, but lacks
  native European Learning Model (ELM) statutory fields (EQF level, ECTS credit volume,
  assessment mode, NVAO/RIO quality assurance references) and does NOT confer Qualified
  Electronic Attestation of Attributes (QEAA) legal status under eIDAS 2.0. While Commission
  Implementing Regulation (EU) 2026/1731 (15 July 2026) establishes SD-JWT VC / ISO mdoc
  cores and notes W3C VCDM educational attestation alignment in its recitals pending final EU
  profiles, CHU operates strict Dual Issuance:
    1. Open Badges 3.0 / CLR 2.0 (W3C VCDM 2.0) for cryptographic employer & peer verification
    2. Companion ELM / EDC metadata envelope for formal EU academic & regulatory recognition
"""
from __future__ import annotations

import uuid
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .credentials import VerificationResult
from .crypto import (
    IssuerKeyPair,
    sha256_canonical_hex,
    sign_document,
    utc_now_iso,
    verify_document_signature,
)

ELM_CONTEXT = "https://data.europa.eu/snb/model/context/elm-v3.2.jsonld"
VCDM2_CONTEXT = "https://www.w3.org/ns/credentials/v2"

EIDAS_REG_2026_1731_NOTICE = (
    "NON-QEAA NOTICE: This companion European Learning Model (ELM) / EDC metadata envelope "
    "carries formal European academic recognition fields (EQF level, ECTS credits, assessment "
    "mode, NVAO/RIO QA reference) omitted by Open Badges 3.0. In accordance with Commission "
    "Implementing Regulation (EU) 2026/1731 (15 July 2026), W3C VCDM educational attestations "
    "are referenced in recitals pending finalized EU profiles and do NOT alone constitute a "
    "Qualified Electronic Attestation of Attributes (QEAA) under eIDAS 2.0; statutory Dutch/EU "
    "degree conferral relies on the institutional e-Seal EDC / DUO-RIO diploma register."
)

VALID_EQF_LEVELS = {6, 7}  # EQF 6 = B.Sc. ASCE (240 ECTS); EQF 7 = M.Sc. FCAD (120 ECTS)


def issue_elm_companion_envelope(
    keypair: IssuerKeyPair,
    *,
    linked_open_badge_vc: dict[str, Any],
    learner_did: str,
    course_code: str,
    title: str,
    eqf_level: int,
    ects_credits: float,
    assessment_mode: str,
    grade_result: str = "Pass (>=70% Mastery)",
    qa_reference: str = "NVAO verzwaarde TNO / DUO RIO / CHU OER Edition v1.1",
    language_of_instruction: str = "en",
    valid_from: str | None = None,
) -> dict[str, Any]:
    """Emit a signed ELM / EDC companion metadata envelope cryptographically bound to an OB3 VC."""
    if eqf_level not in VALID_EQF_LEVELS:
        raise ValueError(f"eqf_level must be 6 (B.Sc.) or 7 (M.Sc.), got {eqf_level!r}")
    if ects_credits < 0:
        raise ValueError(f"ects_credits must be non-negative, got {ects_credits!r}")

    ts = valid_from or utc_now_iso()
    ob3_digest = "sha256:" + sha256_canonical_hex(linked_open_badge_vc)

    envelope = {
        "@context": [VCDM2_CONTEXT, ELM_CONTEXT],
        "id": f"urn:uuid:{uuid.uuid4()}",
        "type": ["VerifiableCredential", "EuropeanDigitalCredential", "ElmCompanionEnvelope"],
        "issuer": {
            "id": keypair.issuer_did,
            "legalName": "CyberHeaven University (CHU)",
            "countryCode": "NL",
            "eSealProfile": "AdES-QSealC / EU Trust List (pending NVAO/RIO operational launch)",
        },
        "validFrom": ts,
        "linkedOpenBadgeCredentialId": linked_open_badge_vc["id"],
        "linkedOpenBadgeDigest": ob3_digest,
        "credentialSubject": {
            "id": learner_did,
            "learningAchievement": {
                "courseCode": course_code,
                "title": title,
                "eqfLevel": eqf_level,
                "nqfLevel": f"NLQF {eqf_level}",
                "ectsCredits": float(ects_credits),
                "usCreditHours": round(float(ects_credits) / 2.0, 2),
                "creditConversionPolicy": "2:1 primary CHU Edition v1.1 standard",
                "studyLoadHours": int(round(float(ects_credits) * 28)),
                "languageOfInstruction": language_of_instruction,
                "assessmentMode": assessment_mode,
                "gradeResult": grade_result,
                "qualityAssuranceReference": qa_reference,
                "accreditationFramework": "Bologna / WHW / NVAO (NL) + ENISA ECSF",
            },
        },
        "regulatoryAlignment": {
            "eudiWalletRegulation": "Commission Implementing Regulation (EU) 2026/1731 (15 July 2026)",
            "isQualifiedEAA": False,
            "legalStatusNotice": EIDAS_REG_2026_1731_NOTICE,
        },
    }
    return sign_document(envelope, keypair, created=ts)


def verify_elm_companion_envelope(
    elm_envelope: dict[str, Any],
    public_key: Ed25519PublicKey,
    *,
    linked_open_badge_vc: dict[str, Any] | None = None,
) -> VerificationResult:
    """Verify ELM companion envelope signature, required EQF/ECTS/QA/EU-2026/1731 fields, and OB3 digest binding."""
    checks: dict[str, bool] = {}
    errors: list[str] = []

    sig_ok, sig_msg = verify_document_signature(elm_envelope, public_key)
    checks["elm_ed25519_signature"] = sig_ok
    if not sig_ok:
        errors.append(f"ELM signature verification failed: {sig_msg}")

    la = (elm_envelope.get("credentialSubject") or {}).get("learningAchievement") or {}
    reg = elm_envelope.get("regulatoryAlignment") or {}

    eqf_ok = la.get("eqfLevel") in VALID_EQF_LEVELS
    checks["eqf_level_valid"] = eqf_ok
    if not eqf_ok:
        errors.append(f"Invalid EQF level: {la.get('eqfLevel')!r} (must be 6 or 7)")

    ects = la.get("ectsCredits")
    us_ch = la.get("usCreditHours")
    ects_ok = (
        isinstance(ects, (int, float))
        and ects >= 0
        and isinstance(us_ch, (int, float))
        and abs(float(us_ch) - float(ects) / 2.0) < 1e-6
    )
    checks["ects_and_2to1_us_ch"] = ects_ok
    if not ects_ok:
        errors.append(f"ECTS / 2:1 US CH arithmetic invalid: ects={ects!r}, us_ch={us_ch!r}")

    qa_ok = bool(la.get("qualityAssuranceReference")) and bool(la.get("assessmentMode"))
    checks["assessment_and_qa_present"] = qa_ok
    if not qa_ok:
        errors.append("Missing assessmentMode or qualityAssuranceReference in ELM envelope")

    reg_ok = (
        "2026/1731" in str(reg.get("eudiWalletRegulation", ""))
        and reg.get("isQualifiedEAA") is False
        and "QEAA" in str(reg.get("legalStatusNotice", ""))
    )
    checks["eu_2026_1731_non_qeaa_notice"] = reg_ok
    if not reg_ok:
        errors.append("Missing mandatory Reg. (EU) 2026/1731 / non-QEAA legal notice")

    if linked_open_badge_vc is not None:
        expected_digest = "sha256:" + sha256_canonical_hex(linked_open_badge_vc)
        digest_ok = (
            elm_envelope.get("linkedOpenBadgeDigest") == expected_digest
            and elm_envelope.get("linkedOpenBadgeCredentialId") == linked_open_badge_vc.get("id")
        )
        checks["ob3_cross_digest_match"] = digest_ok
        if not digest_ok:
            errors.append("ELM envelope digest does not match the linked Open Badges 3.0 credential")

    return VerificationResult(
        valid=all(checks.values()) and not errors,
        checks=checks,
        errors=errors,
        details={
            "eqfLevel": la.get("eqfLevel"),
            "ectsCredits": la.get("ectsCredits"),
            "linkedOpenBadgeCredentialId": elm_envelope.get("linkedOpenBadgeCredentialId"),
        },
    )
