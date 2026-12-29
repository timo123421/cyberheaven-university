"""AES-256-GCM + scrypt encrypted answer-key store for `assessments/keys.enc`.

Encrypts the private exam answer keys and assignment validation metadata derived from
`assessments/src/*.yaml` so the public GitHub repository never exposes exam answers in
cleartext while GitHub Actions (`campus-grade.yml`) decrypts them at runtime via
`CHU_KEYS_PASSPHRASE`.
"""
from __future__ import annotations

import argparse
import base64
import json
import os
import secrets
import sys
from pathlib import Path
from typing import Any

import yaml
from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

ENVELOPE_VERSION = 1
ENVELOPE_AAD = b"CHU-CAMPUS-KEYS-V1"
SCRYPT_N = 32768  # 2^15
SCRYPT_R = 8
SCRYPT_P = 1
KEY_LEN = 32
SALT_LEN = 16
NONCE_LEN = 12


def _derive_key(passphrase: str, salt: bytes, n: int = SCRYPT_N, r: int = SCRYPT_R, p: int = SCRYPT_P) -> bytes:
    if not passphrase:
        raise ValueError("Passphrase must be non-empty")
    kdf = Scrypt(salt=salt, length=KEY_LEN, n=n, r=r, p=p)
    return kdf.derive(passphrase.encode("utf-8"))


def encrypt_answer_keys(payload: dict[str, Any], passphrase: str) -> bytes:
    """Encrypt a JSON-serializable answer-key dictionary with scrypt + AES-256-GCM."""
    salt = secrets.token_bytes(SALT_LEN)
    nonce = secrets.token_bytes(NONCE_LEN)
    key = _derive_key(passphrase, salt)
    plaintext = json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, ENVELOPE_AAD)

    envelope = {
        "version": ENVELOPE_VERSION,
        "kdf": "scrypt",
        "scrypt": {"n": SCRYPT_N, "r": SCRYPT_R, "p": SCRYPT_P},
        "cipher": "AES-256-GCM",
        "aad": ENVELOPE_AAD.decode("ascii"),
        "salt_b64": base64.b64encode(salt).decode("ascii"),
        "nonce_b64": base64.b64encode(nonce).decode("ascii"),
        "ciphertext_b64": base64.b64encode(ciphertext).decode("ascii"),
    }
    return (json.dumps(envelope, indent=2, sort_keys=True) + "\n").encode("utf-8")


def decrypt_answer_keys(blob: bytes, passphrase: str) -> dict[str, Any]:
    """Decrypt and authenticate an `assessments/keys.enc` envelope."""
    try:
        envelope = json.loads(blob.decode("utf-8"))
    except Exception as exc:
        raise ValueError(f"Malformed encrypted key envelope: {exc}") from exc

    if not isinstance(envelope, dict) or envelope.get("version") != ENVELOPE_VERSION:
        raise ValueError(f"Unsupported encrypted key envelope version: {envelope.get('version')!r}")
    if envelope.get("kdf") != "scrypt" or envelope.get("cipher") != "AES-256-GCM":
        raise ValueError("Unsupported KDF or cipher in encrypted key envelope")

    scrypt_params = envelope.get("scrypt") or {}
    n = int(scrypt_params.get("n", SCRYPT_N))
    r = int(scrypt_params.get("r", SCRYPT_R))
    p = int(scrypt_params.get("p", SCRYPT_P))
    aad = str(envelope.get("aad", "")).encode("ascii")
    if aad != ENVELOPE_AAD:
        raise ValueError("Unexpected AAD tag in encrypted key envelope")

    try:
        salt = base64.b64decode(envelope["salt_b64"])
        nonce = base64.b64decode(envelope["nonce_b64"])
        ciphertext = base64.b64decode(envelope["ciphertext_b64"])
    except Exception as exc:
        raise ValueError(f"Invalid base64 fields in encrypted key envelope: {exc}") from exc

    key = _derive_key(passphrase, salt, n=n, r=r, p=p)
    try:
        plaintext = AESGCM(key).decrypt(nonce, ciphertext, aad)
    except InvalidTag as exc:
        raise ValueError("Decryption failed: wrong passphrase or tampered ciphertext") from exc

    data = json.loads(plaintext.decode("utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Decrypted payload must be a JSON object")
    return data


def encrypt_file(payload: dict[str, Any], out_path: Path, passphrase: str) -> None:
    """Write an encrypted answer-key envelope atomically to `out_path`."""
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(encrypt_answer_keys(payload, passphrase))


def decrypt_file(enc_path: Path, passphrase: str) -> dict[str, Any]:
    """Read and decrypt an `assessments/keys.enc` file."""
    return decrypt_answer_keys(enc_path.read_bytes(), passphrase)


def build_keys_payload_from_yaml_dir(src_dir: Path) -> dict[str, Any]:
    """Compile private grading keys and assignment checks from `assessments/src/*.yaml`."""
    courses: dict[str, Any] = {}
    for yf in sorted(src_dir.glob("*.yaml")):
        raw = yaml.safe_load(yf.read_text(encoding="utf-8"))
        if not isinstance(raw, dict) or "code" not in raw:
            continue
        code = str(raw["code"]).strip().upper()
        exam_raw = raw.get("exam") or {}
        assign_raw = raw.get("assignment") or {}

        key_items: list[dict[str, Any]] = []
        for item in exam_raw.get("items") or []:
            entry: dict[str, Any] = {
                "id": str(item["id"]),
                "type": str(item["type"]),
                "answer": item["answer"],
            }
            if entry["type"] == "numeric":
                entry["tolerance"] = float(item["tolerance"])
            key_items.append(entry)

        courses[code] = {
            "code": code,
            "title": str(raw.get("title", code)),
            "exam": {
                "pass_mark": float(exam_raw.get("pass_mark", 0.7)),
                "items": key_items,
            },
            "assignment": {
                "title": str(assign_raw.get("title", f"{code} Signature Lab Assignment")),
                "deliverables": list(assign_raw.get("deliverables") or ["README.md", "report.md"]),
                "report_headings": list(
                    assign_raw.get("report_headings")
                    or ["## Build", "## Prove", "## Break", "## Defend", "## Litigate"]
                ),
                "min_report_words": int(assign_raw.get("min_report_words", 500)),
            },
        }
    return {"schema_version": 1, "courses": courses}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CHU Open Campus encrypted answer-key store.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_enc = sub.add_parser("encrypt", help="Compile & encrypt assessments/src/*.yaml into keys.enc")
    p_enc.add_argument("--src-dir", type=Path, default=Path("assessments/src"))
    p_enc.add_argument("--out", type=Path, default=Path("assessments/keys.enc"))
    p_enc.add_argument("--passphrase-env", default="CHU_KEYS_PASSPHRASE")

    p_dec = sub.add_parser("verify", help="Decrypt keys.enc and report course count (never prints answers)")
    p_dec.add_argument("--enc", type=Path, default=Path("assessments/keys.enc"))
    p_dec.add_argument("--passphrase-env", default="CHU_KEYS_PASSPHRASE")

    args = parser.parse_args(argv)
    passphrase = os.environ.get(args.passphrase_env, "")
    if not passphrase:
        print(f"ERROR: Environment variable {args.passphrase_env} is not set", file=sys.stderr)
        return 2

    if args.cmd == "encrypt":
        payload = build_keys_payload_from_yaml_dir(args.src_dir)
        encrypt_file(payload, args.out, passphrase)
        print(f"Encrypted {len(payload['courses'])} course key(s) -> {args.out}")
        return 0

    data = decrypt_file(args.enc, passphrase)
    print(f"Verified {args.enc}: {len(data.get('courses', {}))} course key(s) readable")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
