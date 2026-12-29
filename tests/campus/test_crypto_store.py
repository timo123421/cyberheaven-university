"""Pytest suite for AES-256-GCM + scrypt encrypted answer-key store (`tools/campus/crypto_store.py`)."""
from __future__ import annotations

import base64
import json
from pathlib import Path
from typing import Any

import pytest

from tools.campus.crypto_store import (
    build_keys_payload_from_yaml_dir,
    decrypt_answer_keys,
    decrypt_file,
    encrypt_answer_keys,
    encrypt_file,
)

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_encrypt_decrypt_round_trip_and_tamper_rejection(
    tmp_path: Path, sample_keys_payload: dict[str, Any]
) -> None:
    passphrase = "chu-test-passphrase-2026-λ"
    enc_path = tmp_path / "assessments" / "keys.enc"
    encrypt_file(sample_keys_payload, enc_path, passphrase)

    raw_bytes = enc_path.read_bytes()
    # Confirm cleartext answers never appear unencrypted in keys.enc
    assert b"MTH-121" not in raw_bytes
    assert b"3.14" not in raw_bytes

    recovered = decrypt_file(enc_path, passphrase)
    assert recovered == sample_keys_payload

    # Wrong passphrase fails authentication cleanly
    with pytest.raises(ValueError, match="wrong passphrase or tampered"):
        decrypt_file(enc_path, "wrong-passphrase")

    # Single-bit ciphertext tamper fails GCM authentication tag
    env = json.loads(raw_bytes.decode("utf-8"))
    ct = bytearray(base64.b64decode(env["ciphertext_b64"]))
    ct[0] ^= 0x01
    env["ciphertext_b64"] = base64.b64encode(bytes(ct)).decode("ascii")
    with pytest.raises(ValueError, match="wrong passphrase or tampered"):
        decrypt_answer_keys(json.dumps(env).encode("utf-8"), passphrase)

    # Tampered AAD rejected
    env2 = json.loads(raw_bytes.decode("utf-8"))
    env2["aad"] = "TAMPERED-AAD"
    with pytest.raises(ValueError, match="Unexpected AAD"):
        decrypt_answer_keys(json.dumps(env2).encode("utf-8"), passphrase)


def test_build_keys_payload_from_mth121_exemplar(tmp_path: Path) -> None:
    mth_src = REPO_ROOT / "assessments" / "src" / "mth-121.yaml"
    if not mth_src.exists():
        pytest.skip("assessments/src/mth-121.yaml not present")
    isolated_dir = tmp_path / "src"
    isolated_dir.mkdir(parents=True)
    (isolated_dir / "mth-121.yaml").write_text(mth_src.read_text(encoding="utf-8"), encoding="utf-8")

    payload = build_keys_payload_from_yaml_dir(isolated_dir)
    assert "MTH-121" in payload["courses"]
    mth = payload["courses"]["MTH-121"]
    assert len(mth["exam"]["items"]) == 20
    assert mth["exam"]["pass_mark"] == pytest.approx(0.7)
    assert "README.md" in mth["assignment"]["deliverables"]
    assert "report.md" in mth["assignment"]["deliverables"]

    blob = encrypt_answer_keys(payload, "roundtrip-exemplar-pass")
    assert decrypt_answer_keys(blob, "roundtrip-exemplar-pass") == payload
