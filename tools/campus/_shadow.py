"""Read-only import bridge to `tools/shadow-transcript` plus campus cryptographic helpers.

Imports Ed25519 signing, canonical JSON, Open Badges 3.0 VCDM 2.0, and W3C Bitstring
Status List v1.0 primitives directly from `tools/shadow-transcript` without modifying it.
"""
from __future__ import annotations

import base64
import sys
from pathlib import Path
from typing import Any

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

REPO_ROOT = Path(__file__).resolve().parents[2]
_SHADOW_DIR = str(REPO_ROOT / "tools" / "shadow-transcript")
if _SHADOW_DIR not in sys.path:
    sys.path.insert(0, _SHADOW_DIR)

from shadow_transcript import (  # noqa: E402
    DEFAULT_BITSTRING_BITS,
    OB3_CONTEXT,
    VCDM2_CONTEXT,
    BitstringRevocationList,
    IssuerKeyPair,
    b64url_decode,
    b64url_encode,
    canonical_json_bytes,
    sha256_canonical_hex,
    sign_document,
    verify_bitstring_status,
    verify_document_signature,
    verify_open_badge_vc,
)
from shadow_transcript.crypto import utc_now_iso  # noqa: E402

DEFAULT_REPO_SLUG = "timo123421/cyberheaven-university"
DEFAULT_SITE_BASE_URL = "https://timo123421.github.io/cyberheaven-university"
DEFAULT_RAW_BASE_URL = "https://raw.githubusercontent.com/timo123421/cyberheaven-university/main"
DEFAULT_CAMPUS_ISSUER_DID = "did:web:timo123421.github.io:cyberheaven-university"
DEFAULT_STATUS_LIST_URL = f"{DEFAULT_RAW_BASE_URL}/certificates/status.json"

MANDATORY_DISCLAIMER = (
    "Certificate of Completion \u2014 CyberHeaven University Open Curriculum. "
    "Attests successful completion of this course's online assessment. "
    "Not an accredited academic degree or official academic credit."
)


def assert_no_floats(obj: Any, path: str = "$") -> None:
    """Enforce zero floating-point numbers in signed credentials for Python/JS JCS parity."""
    if isinstance(obj, float):
        raise TypeError(f"Float value {obj!r} disallowed in signed credential at {path}")
    if isinstance(obj, dict):
        for k, v in obj.items():
            assert_no_floats(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i, item in enumerate(obj):
            assert_no_floats(item, f"{path}[{i}]")


def load_signing_keypair(
    key_material: str,
    issuer_did: str = DEFAULT_CAMPUS_ISSUER_DID,
    key_id_fragment: str = "key-1",
) -> IssuerKeyPair:
    """Load an Ed25519 IssuerKeyPair from PEM text, base64-encoded PEM, or 32-byte base64 seed."""
    raw = key_material.strip()
    if not raw:
        raise ValueError("CHU_SIGNING_KEY is empty")

    if "-----BEGIN" in raw:
        priv = serialization.load_pem_private_key(raw.encode("utf-8"), password=None)
        if not isinstance(priv, Ed25519PrivateKey):
            raise TypeError("PEM private key must be Ed25519")
        return IssuerKeyPair(
            private_key=priv,
            public_key=priv.public_key(),
            issuer_did=issuer_did,
            key_id_fragment=key_id_fragment,
        )

    # Try base64 / base64url decode (supports both base64-wrapped PEM and 32-byte raw seed)
    norm = raw.replace("-", "+").replace("_", "/")
    pad = "=" * ((4 - len(norm) % 4) % 4)
    decoded = base64.b64decode(norm + pad)
    if b"-----BEGIN" in decoded:
        priv = serialization.load_pem_private_key(decoded, password=None)
        if not isinstance(priv, Ed25519PrivateKey):
            raise TypeError("Decoded PEM private key must be Ed25519")
    elif len(decoded) == 32:
        priv = Ed25519PrivateKey.from_private_bytes(decoded)
    else:
        raise ValueError(
            "CHU_SIGNING_KEY must be an Ed25519 PEM string, base64-encoded PEM, or 32-byte base64 seed"
        )
    return IssuerKeyPair(
        private_key=priv,
        public_key=priv.public_key(),
        issuer_did=issuer_did,
        key_id_fragment=key_id_fragment,
    )


def export_issuer_key_json(
    keypair: IssuerKeyPair,
    status_list_url: str = DEFAULT_STATUS_LIST_URL,
    created: str | None = None,
) -> dict[str, Any]:
    """Emit the exact `docs/campus/issuer-key.json` payload consumed by `verify.js`."""
    return {
        "issuerDid": keypair.issuer_did,
        "verificationMethod": keypair.verification_method,
        "publicKeyMultibase": keypair.public_key_multibase,
        "jwk": keypair.to_jwk_public(),
        "statusListUrl": status_list_url,
        "created": created or utc_now_iso(),
    }


def load_public_key_from_issuer_json(issuer_doc: dict[str, Any]) -> Ed25519PublicKey:
    """Reconstruct an Ed25519PublicKey from `docs/campus/issuer-key.json`."""
    jwk = issuer_doc.get("jwk") or {}
    raw = b64url_decode(str(jwk["x"]))
    if len(raw) != 32:
        raise ValueError("Ed25519 JWK 'x' parameter must decode to 32 bytes")
    return Ed25519PublicKey.from_public_bytes(raw)


__all__ = [
    "BitstringRevocationList",
    "DEFAULT_BITSTRING_BITS",
    "DEFAULT_CAMPUS_ISSUER_DID",
    "DEFAULT_RAW_BASE_URL",
    "DEFAULT_REPO_SLUG",
    "DEFAULT_SITE_BASE_URL",
    "DEFAULT_STATUS_LIST_URL",
    "IssuerKeyPair",
    "MANDATORY_DISCLAIMER",
    "OB3_CONTEXT",
    "REPO_ROOT",
    "VCDM2_CONTEXT",
    "assert_no_floats",
    "b64url_decode",
    "b64url_encode",
    "canonical_json_bytes",
    "export_issuer_key_json",
    "load_public_key_from_issuer_json",
    "load_signing_keypair",
    "sha256_canonical_hex",
    "sign_document",
    "utc_now_iso",
    "verify_bitstring_status",
    "verify_document_signature",
    "verify_open_badge_vc",
]
