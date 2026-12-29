"""
CyberHeaven University (CHU) — Dual Shadow Transcript Reference Library (Edition v1.1).

Implements dual verifiable credential issuance & offline cryptographic verification:
  1. 1EdTech Open Badges 3.0 / CLR 2.0 built on W3C Verifiable Credentials Data Model 2.0
     (W3C Recommendation, 15 May 2025) with Ed25519 canonical JSON DataIntegrityProof.
  2. W3C Bitstring Status List v1.0 (W3C Recommendation, 15 May 2025) compressed gzip +
     multibase-base64url revocation bitstrings (`BitstringStatusListEntry`).
  3. Companion European Learning Model (ELM) / European Digital Credentials (EDC) metadata
     envelope carrying EQF level, ECTS credits, assessment mode, QA reference, and explicit
     Commission Implementing Regulation (EU) 2026/1731 / non-QEAA legal-status notice.
"""
from .crypto import (
    IssuerKeyPair,
    b64url_decode,
    b64url_encode,
    canonical_json_bytes,
    sha256_canonical_hex,
    sign_document,
    verify_document_signature,
)
from .status_list import (
    DEFAULT_BITSTRING_BITS,
    BitstringRevocationList,
    verify_bitstring_status,
)
from .credentials import (
    OB3_CONTEXT,
    CLR2_CONTEXT,
    VCDM2_CONTEXT,
    VerificationResult,
    bundle_clr_transcript,
    issue_open_badge_vc,
    verify_clr_transcript,
    verify_open_badge_vc,
)
from .elm import (
    issue_elm_companion_envelope,
    verify_elm_companion_envelope,
)

__all__ = [
    "IssuerKeyPair",
    "b64url_decode",
    "b64url_encode",
    "canonical_json_bytes",
    "sha256_canonical_hex",
    "sign_document",
    "verify_document_signature",
    "DEFAULT_BITSTRING_BITS",
    "BitstringRevocationList",
    "verify_bitstring_status",
    "VCDM2_CONTEXT",
    "OB3_CONTEXT",
    "CLR2_CONTEXT",
    "VerificationResult",
    "issue_open_badge_vc",
    "verify_open_badge_vc",
    "bundle_clr_transcript",
    "verify_clr_transcript",
    "issue_elm_companion_envelope",
    "verify_elm_companion_envelope",
]
