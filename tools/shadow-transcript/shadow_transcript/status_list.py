"""
W3C Bitstring Status List v1.0 Implementation (W3C Recommendation, 15 May 2025).

Implements privacy-preserving compressed bitstring revocation lists:
  - Minimum 131,072 bits (16,384 bytes) herd-anonymity default per W3C Bitstring Status List v1.0 §2.2
  - MSB-first bit ordering inside each byte: byte_idx = index // 8, mask = 1 << (7 - (index % 8))
  - Deterministic gzip compression (mtime=0) + multibase 'u' (unpadded base64url) encoding
  - Signed as a W3C VCDM 2.0 `BitstringStatusListCredential` using Ed25519 DataIntegrityProof
"""
from __future__ import annotations

import gzip
from typing import Any

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey

from .crypto import (
    IssuerKeyPair,
    b64url_decode,
    b64url_encode,
    sign_document,
    utc_now_iso,
    verify_document_signature,
)

VCDM2_CONTEXT = "https://www.w3.org/ns/credentials/v2"
DEFAULT_BITSTRING_BITS = 131_072  # 16,384 bytes per W3C Bitstring Status List v1.0 minimum
DEFAULT_STATUS_LIST_URL = "https://credentials.cyberheaven.edu/status/revocation-list-1"


class BitstringRevocationList:
    """Mutable issuer-side bitstring status list that exports signed BitstringStatusListCredentials."""

    def __init__(
        self,
        list_id: str = DEFAULT_STATUS_LIST_URL,
        size_bits: int = DEFAULT_BITSTRING_BITS,
        status_purpose: str = "revocation",
        raw_bytes: bytearray | None = None,
    ) -> None:
        if size_bits <= 0 or size_bits % 8 != 0:
            raise ValueError("size_bits must be a positive multiple of 8")
        if status_purpose not in {"revocation", "suspension"}:
            raise ValueError(f"Unsupported statusPurpose: {status_purpose!r}")
        self.list_id = list_id
        self.size_bits = size_bits
        self.status_purpose = status_purpose
        if raw_bytes is not None:
            if len(raw_bytes) != size_bits // 8:
                raise ValueError("raw_bytes length does not match size_bits // 8")
            self._bits = bytearray(raw_bytes)
        else:
            self._bits = bytearray(size_bits // 8)

    def _check_index(self, index: int) -> None:
        if not isinstance(index, int) or index < 0 or index >= self.size_bits:
            raise IndexError(f"Bitstring index {index} out of bounds [0, {self.size_bits - 1}]")

    def get_bit(self, index: int) -> int:
        self._check_index(index)
        byte_idx = index // 8
        bit_mask = 1 << (7 - (index % 8))  # MSB-first per W3C Bitstring Status List v1.0
        return 1 if (self._bits[byte_idx] & bit_mask) else 0

    def set_bit(self, index: int, value: int) -> None:
        self._check_index(index)
        if value not in (0, 1):
            raise ValueError("Bit value must be 0 or 1")
        byte_idx = index // 8
        bit_mask = 1 << (7 - (index % 8))
        if value == 1:
            self._bits[byte_idx] |= bit_mask
        else:
            self._bits[byte_idx] &= ~bit_mask

    def revoke(self, index: int) -> None:
        self.set_bit(index, 1)

    def unrevoke(self, index: int) -> None:
        self.set_bit(index, 0)

    def encode_multibase(self) -> str:
        """Gzip-compress raw bitstring deterministically (mtime=0) and multibase-'u' encode."""
        compressed = gzip.compress(bytes(self._bits), compresslevel=9, mtime=0)
        return "u" + b64url_encode(compressed)

    @staticmethod
    def decode_multibase(encoded_list: str) -> bytes:
        if not isinstance(encoded_list, str) or not encoded_list.startswith("u"):
            raise ValueError("encodedList must be a multibase 'u' (base64url) string")
        compressed = b64url_decode(encoded_list[1:])
        return gzip.decompress(compressed)

    def make_status_entry(self, index: int) -> dict[str, str]:
        """Construct a W3C BitstringStatusListEntry object for embedding in a VC."""
        self._check_index(index)
        return {
            "id": f"{self.list_id}#{index}",
            "type": "BitstringStatusListEntry",
            "statusPurpose": self.status_purpose,
            "statusListIndex": str(index),
            "statusListCredential": self.list_id,
        }

    def to_signed_credential(self, keypair: IssuerKeyPair, valid_from: str | None = None) -> dict[str, Any]:
        """Export as a signed W3C VCDM 2.0 BitstringStatusListCredential."""
        ts = valid_from or utc_now_iso()
        cred = {
            "@context": [VCDM2_CONTEXT],
            "id": self.list_id,
            "type": ["VerifiableCredential", "BitstringStatusListCredential"],
            "issuer": keypair.issuer_did,
            "validFrom": ts,
            "credentialSubject": {
                "id": f"{self.list_id}#list",
                "type": "BitstringStatusList",
                "statusPurpose": self.status_purpose,
                "encodedList": self.encode_multibase(),
            },
        }
        return sign_document(cred, keypair, created=ts)

    @classmethod
    def from_signed_credential(
        cls,
        status_list_cred: dict[str, Any],
        public_key: Ed25519PublicKey | None = None,
    ) -> "BitstringRevocationList":
        """Reconstruct a BitstringRevocationList from a BitstringStatusListCredential."""
        if public_key is not None:
            ok, msg = verify_document_signature(status_list_cred, public_key)
            if not ok:
                raise ValueError(f"Invalid BitstringStatusListCredential signature: {msg}")
        subj = status_list_cred.get("credentialSubject") or {}
        if subj.get("type") != "BitstringStatusList":
            raise ValueError("credentialSubject.type must be 'BitstringStatusList'")
        raw = cls.decode_multibase(subj["encodedList"])
        return cls(
            list_id=str(status_list_cred["id"]),
            size_bits=len(raw) * 8,
            status_purpose=str(subj.get("statusPurpose", "revocation")),
            raw_bytes=bytearray(raw),
        )


def verify_bitstring_status(
    status_entry: dict[str, Any],
    status_list_cred: dict[str, Any],
    public_key: Ed25519PublicKey,
) -> tuple[bool, str]:
    """
    Verify a VC's BitstringStatusListEntry against a signed BitstringStatusListCredential.
    Returns (True, msg) if active (bit == 0), or (False, reason) if revoked/invalid/tampered.
    """
    if not isinstance(status_entry, dict):
        return False, "Missing or invalid credentialStatus object"
    if status_entry.get("type") != "BitstringStatusListEntry":
        return False, f"Unexpected credentialStatus.type: {status_entry.get('type')!r}"

    expected_url = status_entry.get("statusListCredential")
    if status_list_cred.get("id") != expected_url:
        return False, (
            f"Status list credential id mismatch: got {status_list_cred.get('id')!r}, "
            f"expected {expected_url!r}"
        )

    types = status_list_cred.get("type") or []
    if "BitstringStatusListCredential" not in types:
        return False, "Status list credential missing 'BitstringStatusListCredential' type"

    ok_sig, sig_msg = verify_document_signature(status_list_cred, public_key)
    if not ok_sig:
        return False, f"BitstringStatusListCredential signature invalid: {sig_msg}"

    try:
        idx = int(status_entry["statusListIndex"])
        rev_list = BitstringRevocationList.from_signed_credential(status_list_cred, public_key=None)
        if rev_list.status_purpose != status_entry.get("statusPurpose"):
            return False, "statusPurpose mismatch between credential entry and status list"
        bit = rev_list.get_bit(idx)
    except Exception as exc:
        return False, f"Failed to decode or index bitstring status list: {exc}"

    if bit == 1:
        return False, f"Credential REVOKED at BitstringStatusList index {idx} (bit=1)"
    return True, f"Credential active at BitstringStatusList index {idx} (bit=0)"
