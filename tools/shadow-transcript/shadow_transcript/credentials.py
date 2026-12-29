"""
Open Badges 3.0 / 1EdTech CLR 2.0 on W3C Verifiable Credentials Data Model 2.0 (VCDM 2.0).

Design Principles (CHU Edition v1.1 Charter §8):
  - Native W3C VCDM 2.0 (`https://www.w3.org/ns/credentials/v2`, W3C Rec 15 May 2025)
  - 1EdTech Open Badges 3.0 & CLR 2.0 compatible credential structure
  - Strict Data Minimization: ZERO unnecessary PII in public assertions (pseudonymous learner DID)
  - Cryptographic Provenance Binding: SHA-256 provenanceHash linking Git / SLSA v1.2 / viva rubric digest
  - Instant Privacy-Preserving Revocation: W3C BitstringStatusListEntry
"""
from __future__ import annotations

import datetime as dt
import uuid
from dataclasses import dataclass, field
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .crypto import (
    IssuerKeyPair,
    sign_document,
    utc_now_iso,
    verify_document_signature,
)
from .status_list import BitstringRevocationList, verify_bitstring_status

VCDM2_CONTEXT = "https://www.w3.org/ns/credentials/v2"
OB3_CONTEXT = "https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json"
CLR2_CONTEXT = "https://purl.imsglobal.org/spec/clr/v2p0/context-2.0.1.json"

FORBIDDEN_PII_KEYS = {
    "legalName",
    "fullName",
    "familyName",
    "givenName",
    "birthDate",
    "dateOfBirth",
    "email",
    "phone",
    "telephone",
    "homeAddress",
    "streetAddress",
    "bsn",
    "ssn",
    "nationalId",
    "passportNumber",
}


@dataclass
class VerificationResult:
    valid: bool
    checks: dict[str, bool] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    details: dict[str, Any] = field(default_factory=dict)


def _find_pii_keys(obj: Any, prefix: str = "") -> list[str]:
    hits: list[str] = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            path = f"{prefix}.{k}" if prefix else k
            if k in FORBIDDEN_PII_KEYS:
                hits.append(path)
            hits.extend(_find_pii_keys(v, path))
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            hits.extend(_find_pii_keys(item, f"{prefix}[{i}]"))
    return hits


def _parse_iso_utc(value: str) -> dt.datetime:
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    parsed = dt.datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt.timezone.utc)
    return parsed


def issue_open_badge_vc(
    keypair: IssuerKeyPair,
    *,
    learner_did: str,
    course_code: str,
    achievement_name: str,
    achievement_description: str,
    criteria_narrative: str,
    provenance_hash: str,
    ai_tier: str,
    ecsf_profiles: list[str],
    status_list: BitstringRevocationList,
    status_index: int,
    credential_id: str | None = None,
    valid_from: str | None = None,
    valid_until: str | None = None,
    issuer_name: str = "CyberHeaven University (CHU)",
) -> dict[str, Any]:
    """Issue a signed Open Badges 3.0 Verifiable Credential on W3C VCDM 2.0 with zero PII."""
    if not learner_did.startswith(("did:", "urn:uuid:")):
        raise ValueError("learner_did must be a pseudonymous DID or URN (zero unnecessary PII)")
    if not provenance_hash.startswith("sha256:") or len(provenance_hash) < 15:
        raise ValueError("provenance_hash must be a 'sha256:<hex>' cryptographic commitment")
    if ai_tier not in {"Tier 0", "Tier 1", "Tier 0/1"}:
        raise ValueError(f"Invalid CHU ai_tier: {ai_tier!r}")

    ts = valid_from or utc_now_iso()
    cred_id = credential_id or f"urn:uuid:{uuid.uuid4()}"

    vc: dict[str, Any] = {
        "@context": [VCDM2_CONTEXT, OB3_CONTEXT],
        "id": cred_id,
        "type": ["VerifiableCredential", "OpenBadgeCredential"],
        "name": f"CHU Shadow Transcript Badge — {course_code}: {achievement_name}",
        "issuer": {
            "id": keypair.issuer_did,
            "type": ["Profile"],
            "name": issuer_name,
            "url": "https://cyberheaven.edu",
        },
        "validFrom": ts,
        "credentialSubject": {
            "id": learner_did,
            "type": ["AchievementSubject"],
            "achievement": {
                "id": f"https://cyberheaven.edu/achievements/{course_code.lower()}",
                "type": ["Achievement"],
                "achievementType": "Competency",
                "name": f"{course_code}: {achievement_name}",
                "description": achievement_description,
                "criteria": {
                    "narrative": criteria_narrative,
                },
                "alignment": [
                    {
                        "type": ["Alignment"],
                        "targetName": profile,
                        "targetFramework": "ENISA European Cybersecurity Skills Framework (ECSF)",
                        "targetCode": course_code,
                    }
                    for profile in ecsf_profiles
                ],
            },
            "evidence": [
                {
                    "id": f"https://cyberheaven.edu/provenance/{course_code.lower()}/{provenance_hash.split(':', 1)[1][:16]}",
                    "type": ["Evidence"],
                    "name": "CHU Five-Phase Artifact & Viva Provenance Commitment",
                    "provenanceHash": provenance_hash,
                    "aiTier": ai_tier,
                    "slsaProfile": "SLSA v1.2 Build L3 / Source L4 (Two-party review)",
                }
            ],
        },
        "credentialStatus": status_list.make_status_entry(status_index),
    }
    if valid_until:
        vc["validUntil"] = valid_until

    return sign_document(vc, keypair, created=ts)


def verify_open_badge_vc(
    vc: dict[str, Any],
    public_key: Ed25519PublicKey,
    *,
    status_list_cred: dict[str, Any] | None = None,
    expected_issuer_did: str | None = None,
    now_utc: dt.datetime | None = None,
) -> VerificationResult:
    """Verify an Open Badges 3.0 VCDM 2.0 credential: schema, PII hygiene, signature, validity, and revocation."""
    checks: dict[str, bool] = {}
    errors: list[str] = []

    # 1. Context & type schema check
    ctx = vc.get("@context") if isinstance(vc, dict) else None
    types = vc.get("type") if isinstance(vc, dict) else None
    schema_ok = (
        isinstance(ctx, list)
        and VCDM2_CONTEXT in ctx
        and OB3_CONTEXT in ctx
        and isinstance(types, list)
        and "VerifiableCredential" in types
        and "OpenBadgeCredential" in types
        and isinstance(vc.get("validFrom"), str)
        and isinstance(vc.get("credentialSubject"), dict)
    )
    checks["vcdm2_ob3_schema"] = schema_ok
    if not schema_ok:
        errors.append("Credential fails W3C VCDM 2.0 / Open Badges 3.0 structural schema check")

    # 2. Issuer DID match
    issuer_obj = vc.get("issuer") if isinstance(vc, dict) else None
    issuer_id = issuer_obj.get("id") if isinstance(issuer_obj, dict) else issuer_obj
    if expected_issuer_did:
        issuer_ok = issuer_id == expected_issuer_did
        checks["issuer_did"] = issuer_ok
        if not issuer_ok:
            errors.append(f"Issuer DID mismatch: got {issuer_id!r}, expected {expected_issuer_did!r}")

    # 3. Zero unnecessary PII check
    pii_hits = _find_pii_keys(vc.get("credentialSubject", {})) if isinstance(vc, dict) else []
    checks["zero_pii"] = len(pii_hits) == 0
    if pii_hits:
        errors.append(f"Disallowed PII field(s) detected in public assertion: {pii_hits}")

    # 4. Ed25519 DataIntegrityProof verification
    sig_ok, sig_msg = verify_document_signature(vc, public_key)
    checks["ed25519_signature"] = sig_ok
    if not sig_ok:
        errors.append(sig_msg)

    # 5. Validity window check
    ref_time = now_utc or dt.datetime.now(dt.timezone.utc)
    time_ok = True
    try:
        vf = _parse_iso_utc(vc["validFrom"])
        if ref_time < vf:
            time_ok = False
            errors.append(f"Credential not yet valid (validFrom={vc['validFrom']})")
        if "validUntil" in vc:
            vu = _parse_iso_utc(vc["validUntil"])
            if ref_time > vu:
                time_ok = False
                errors.append(f"Credential expired (validUntil={vc['validUntil']})")
    except Exception as exc:
        time_ok = False
        errors.append(f"Invalid timestamp format: {exc}")
    checks["validity_window"] = time_ok

    # 6. BitstringStatusListEntry revocation check (if status list supplied)
    if status_list_cred is not None:
        status_ok, status_msg = verify_bitstring_status(
            vc.get("credentialStatus", {}),
            status_list_cred,
            public_key,
        )
        checks["bitstring_status_active"] = status_ok
        if not status_ok:
            errors.append(status_msg)

    return VerificationResult(
        valid=all(checks.values()) and not errors,
        checks=checks,
        errors=errors,
        details={
            "credential_id": vc.get("id") if isinstance(vc, dict) else None,
            "issuer": issuer_id,
            "status_index": (vc.get("credentialStatus") or {}).get("statusListIndex")
            if isinstance(vc, dict)
            else None,
        },
    )


def bundle_clr_transcript(
    keypair: IssuerKeyPair,
    *,
    learner_did: str,
    badge_credentials: list[dict[str, Any]],
    transcript_name: str = "CyberHeaven University — Comprehensive Learner Record (CLR 2.0 Shadow Transcript)",
    valid_from: str | None = None,
) -> dict[str, Any]:
    """Bundle multiple signed Open Badges 3.0 assertions into a signed 1EdTech CLR 2.0 VC."""
    ts = valid_from or utc_now_iso()
    clr = {
        "@context": [VCDM2_CONTEXT, CLR2_CONTEXT, OB3_CONTEXT],
        "id": f"urn:uuid:{uuid.uuid4()}",
        "type": ["VerifiableCredential", "ClrCredential"],
        "name": transcript_name,
        "issuer": {
            "id": keypair.issuer_did,
            "type": ["Profile"],
            "name": "CyberHeaven University (CHU)",
        },
        "validFrom": ts,
        "credentialSubject": {
            "id": learner_did,
            "type": ["ClrSubject"],
            "verifiableCredential": badge_credentials,
        },
    }
    return sign_document(clr, keypair, created=ts)


def verify_clr_transcript(
    clr_vc: dict[str, Any],
    public_key: Ed25519PublicKey,
    *,
    status_list_cred: dict[str, Any] | None = None,
) -> VerificationResult:
    """Verify outer CLR 2.0 signature and every embedded OpenBadgeCredential."""
    checks: dict[str, bool] = {}
    errors: list[str] = []

    sig_ok, sig_msg = verify_document_signature(clr_vc, public_key)
    checks["clr_outer_signature"] = sig_ok
    if not sig_ok:
        errors.append(f"CLR outer signature failed: {sig_msg}")

    embedded = (clr_vc.get("credentialSubject") or {}).get("verifiableCredential") or []
    checks["has_embedded_badges"] = len(embedded) > 0
    if not embedded:
        errors.append("CLR contains zero embedded credentials")

    for i, badge in enumerate(embedded):
        res = verify_open_badge_vc(badge, public_key, status_list_cred=status_list_cred)
        checks[f"badge_{i}_valid"] = res.valid
        if not res.valid:
            errors.extend([f"badge[{i}]: {e}" for e in res.errors])

    return VerificationResult(
        valid=all(checks.values()) and not errors,
        checks=checks,
        errors=errors,
        details={"embedded_count": len(embedded)},
    )
