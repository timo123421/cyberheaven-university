"""
Ed25519 Key Management, Canonical JSON Serialization, and DataIntegrityProof Signing.

Uses `cryptography.hazmat.primitives.asymmetric.ed25519` for deterministic Ed25519 signing
over UTF-8 canonical JSON (RFC 8785 / JCS-aligned key ordering and compact separators).
"""
from __future__ import annotations

import base64
import copy
import datetime as dt
import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

DEFAULT_ISSUER_DID = "did:web:cyberheaven.edu"
PROOF_CRYPTOSUITE = "eddsa-jcs-2022"


def b64url_encode(raw: bytes) -> str:
    """Base64url encode without padding (RFC 4648 §5)."""
    return base64.urlsafe_b64encode(raw).rstrip(b"=").decode("ascii")


def b64url_decode(encoded: str) -> bytes:
    """Base64url decode restoring missing padding."""
    pad = "=" * ((4 - len(encoded) % 4) % 4)
    return base64.urlsafe_b64decode((encoded + pad).encode("ascii"))


def canonical_json_bytes(obj: Any) -> bytes:
    """Deterministic UTF-8 canonical JSON serialization (sorted keys, minimal separators)."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha256_canonical_hex(obj: Any) -> str:
    """Compute SHA-256 hex digest over canonical JSON serialization of an object."""
    return hashlib.sha256(canonical_json_bytes(obj)).hexdigest()


def utc_now_iso() -> str:
    """Return current UTC timestamp in W3C XML Schema dateTime Z format."""
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


@dataclass(frozen=True)
class IssuerKeyPair:
    """Ed25519 issuer signing keypair bound to a W3C DID verificationMethod."""

    private_key: Ed25519PrivateKey
    public_key: Ed25519PublicKey
    issuer_did: str = DEFAULT_ISSUER_DID
    key_id_fragment: str = "key-1"

    @property
    def verification_method(self) -> str:
        return f"{self.issuer_did}#{self.key_id_fragment}"

    @property
    def public_key_raw(self) -> bytes:
        return self.public_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw,
        )

    @property
    def public_key_multibase(self) -> str:
        """Multibase 'u' (base64url) encoding of Ed25519 multicodec prefix (0xed 0x01) + raw key."""
        return "u" + b64url_encode(b"\xed\x01" + self.public_key_raw)

    @classmethod
    def generate(cls, issuer_did: str = DEFAULT_ISSUER_DID, key_id_fragment: str = "key-1") -> "IssuerKeyPair":
        priv = Ed25519PrivateKey.generate()
        return cls(
            private_key=priv,
            public_key=priv.public_key(),
            issuer_did=issuer_did,
            key_id_fragment=key_id_fragment,
        )

    def to_jwk_public(self) -> dict[str, Any]:
        return {
            "kty": "OKP",
            "crv": "Ed25519",
            "x": b64url_encode(self.public_key_raw),
            "kid": self.verification_method,
            "use": "sig",
        }

    def save_pem_files(self, private_path: Path, public_path: Path) -> None:
        private_path.parent.mkdir(parents=True, exist_ok=True)
        public_path.parent.mkdir(parents=True, exist_ok=True)
        private_pem = self.private_key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.PKCS8,
            encryption_algorithm=serialization.NoEncryption(),
        )
        public_pem = self.public_key.public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo,
        )
        private_path.write_bytes(private_pem)
        public_path.write_bytes(public_pem)

    @classmethod
    def load_private_pem(
        cls,
        private_path: Path,
        issuer_did: str = DEFAULT_ISSUER_DID,
        key_id_fragment: str = "key-1",
    ) -> "IssuerKeyPair":
        key = serialization.load_pem_private_key(private_path.read_bytes(), password=None)
        if not isinstance(key, Ed25519PrivateKey):
            raise TypeError("Private key PEM must be an Ed25519 key")
        return cls(
            private_key=key,
            public_key=key.public_key(),
            issuer_did=issuer_did,
            key_id_fragment=key_id_fragment,
        )

    @staticmethod
    def load_public_pem(public_path: Path) -> Ed25519PublicKey:
        key = serialization.load_pem_public_key(public_path.read_bytes())
        if not isinstance(key, Ed25519PublicKey):
            raise TypeError("Public key PEM must be an Ed25519 key")
        return key


def _proof_signing_input(doc_without_proof: dict[str, Any], proof_options: dict[str, Any]) -> bytes:
    """
    Build domain-separated canonical signing input per W3C Data Integrity EdDSA-JCS pattern:
    SHA-256(canonical(proof_options)) || SHA-256(canonical(document_without_proof)).
    """
    opt_hash = hashlib.sha256(canonical_json_bytes(proof_options)).digest()
    doc_hash = hashlib.sha256(canonical_json_bytes(doc_without_proof)).digest()
    return opt_hash + doc_hash


def sign_document(
    document: dict[str, Any],
    keypair: IssuerKeyPair,
    created: str | None = None,
    proof_purpose: str = "assertionMethod",
) -> dict[str, Any]:
    """Attach an Ed25519 DataIntegrityProof over the canonical JSON representation of document."""
    unsigned = copy.deepcopy(document)
    unsigned.pop("proof", None)

    proof_options = {
        "type": "DataIntegrityProof",
        "cryptosuite": PROOF_CRYPTOSUITE,
        "created": created or utc_now_iso(),
        "verificationMethod": keypair.verification_method,
        "proofPurpose": proof_purpose,
    }
    signing_input = _proof_signing_input(unsigned, proof_options)
    sig = keypair.private_key.sign(signing_input)

    signed = copy.deepcopy(unsigned)
    signed["proof"] = {
        **proof_options,
        "proofValue": "u" + b64url_encode(sig),
    }
    return signed


def verify_document_signature(
    signed_document: dict[str, Any],
    public_key: Ed25519PublicKey,
    expected_verification_method: str | None = None,
) -> tuple[bool, str]:
    """Verify Ed25519 DataIntegrityProof over canonical document + proof options."""
    if not isinstance(signed_document, dict):
        return False, "Document is not a JSON object"
    proof = signed_document.get("proof")
    if not isinstance(proof, dict):
        return False, "Missing or malformed 'proof' block"

    if proof.get("type") != "DataIntegrityProof":
        return False, f"Unsupported proof type: {proof.get('type')!r}"
    if proof.get("cryptosuite") != PROOF_CRYPTOSUITE:
        return False, f"Unsupported cryptosuite: {proof.get('cryptosuite')!r}"
    if expected_verification_method and proof.get("verificationMethod") != expected_verification_method:
        return False, (
            f"verificationMethod mismatch: got {proof.get('verificationMethod')!r}, "
            f"expected {expected_verification_method!r}"
        )

    proof_value = proof.get("proofValue")
    if not isinstance(proof_value, str) or not proof_value.startswith("u"):
        return False, "Missing or non-multibase-'u' proofValue"

    try:
        sig_bytes = b64url_decode(proof_value[1:])
    except Exception as exc:
        return False, f"Failed to decode proofValue: {exc}"

    unsigned = copy.deepcopy(signed_document)
    unsigned.pop("proof", None)
    proof_options = {k: v for k, v in proof.items() if k != "proofValue"}

    signing_input = _proof_signing_input(unsigned, proof_options)
    try:
        public_key.verify(sig_bytes, signing_input)
    except InvalidSignature:
        return False, "Ed25519 signature verification failed (tampered payload or wrong public key)"
    except Exception as exc:
        return False, f"Signature verification error: {exc}"

    return True, "Valid Ed25519 DataIntegrityProof"
