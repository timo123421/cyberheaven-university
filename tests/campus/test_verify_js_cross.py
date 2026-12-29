"""Cross-language Python -> Node.js 20 WebCrypto verification test against `docs/javascripts/verify.js`.

Proves byte-for-byte parity between Python `tools/campus/` (`tools/shadow-transcript/`
Ed25519 `eddsa-jcs-2022` + W3C Bitstring Status List v1.0) and `@frontend`'s browser
verifier `docs/javascripts/verify.js` across:
  1. Valid active certificate (ASCII learner name)
  2. Valid active certificate with accented UTF-8 Unicode name (`ensure_ascii=False` parity)
  3. Tampered credential payload (signature rejected)
  4. Wrong issuer public key (signature rejected)
  5. Revoked certificate at BitstringStatusList bit=1 (revoked=true, unrevoked neighbor valid=true)
  6. Tampered BitstringStatusListCredential (statusListSignatureValid=false)
"""
from __future__ import annotations

import copy
import datetime as dt
import json
import shutil
import subprocess
from pathlib import Path
from typing import Any

import pytest

from tools.campus._shadow import IssuerKeyPair, export_issuer_key_json
from tools.campus.grade import issue_campus_certificate
from tools.campus.revoke import revoke_certificate

REPO_ROOT = Path(__file__).resolve().parents[2]
VERIFY_JS_PATH = REPO_ROOT / "docs" / "javascripts" / "verify.js"


def _run_node_verify(
    credential: dict[str, Any],
    status_list: dict[str, Any],
    issuer_key: dict[str, Any],
    now_iso: str,
) -> dict[str, Any]:
    script = """
const fs = require('node:fs');
const verifyMod = require(process.argv[1]);
const payload = JSON.parse(fs.readFileSync(0, 'utf8'));
(async () => {
  const res = await verifyMod.verifyCredential({
    credential: payload.credential,
    statusListCredential: payload.statusListCredential,
    issuerKey: payload.issuerKey,
    now: new Date(payload.nowIso),
  });
  process.stdout.write(JSON.stringify(res));
})().catch((err) => {
  console.error(err);
  process.exit(1);
});
"""
    proc = subprocess.run(
        ["node", "-e", script, str(VERIFY_JS_PATH)],
        input=json.dumps(
            {
                "credential": credential,
                "statusListCredential": status_list,
                "issuerKey": issuer_key,
                "nowIso": now_iso,
            },
            ensure_ascii=False,
        ).encode("utf-8"),
        capture_output=True,
        check=False,
        timeout=20,
    )
    assert proc.returncode == 0, f"Node verify.js execution failed: {proc.stderr.decode('utf-8', errors='replace')}"
    return json.loads(proc.stdout.decode("utf-8"))


@pytest.mark.skipif(shutil.which("node") is None, reason="Node.js is required for verify.js cross-test")
def test_python_signed_credentials_verify_in_node_verify_js(
    tmp_campus_repo: Path, campus_keypair: IssuerKeyPair
) -> None:
    assert VERIFY_JS_PATH.exists(), f"Missing frontend verifier at {VERIFY_JS_PATH}"
    t0 = dt.datetime(2026, 12, 29, 15, 0, 0, tzinfo=dt.timezone.utc)
    now_iso = "2026-12-29T15:05:00Z"
    issuer_key_doc = export_issuer_key_json(campus_keypair)

    # Issue 2 certificates: ASCII learner + Unicode learner (tests UTF-8 JCS canonicalization parity)
    c1 = issue_campus_certificate(
        tmp_campus_repo,
        campus_keypair,
        github_login="alice",
        display_name="Alice Lovelace",
        achievement_code="MTH-121",
        achievement_title="Number Theory, Abstract Algebra & Applied Crypto Math",
        achievement_description="Completed MTH-121 Open Curriculum.",
        credential_kind="course",
        ects_reference=5,
        assessment_summary={
            "examScorePercent": 95,
            "passMarkPercent": 70,
            "assignmentRepo": "https://github.com/alice/chu-mth-121",
            "assignmentCommit": "0123456789abcdef",
        },
        now_utc=t0,
    )
    c2 = issue_campus_certificate(
        tmp_campus_repo,
        campus_keypair,
        github_login="jose-lukasz",
        display_name="Dr. José García-Łukasz",
        achievement_code="SEC-221",
        achievement_title="Applied Cryptography, PQC Migration & Protocol Proofs",
        achievement_description="Completed SEC-221 Open Curriculum.",
        credential_kind="course",
        ects_reference=6,
        assessment_summary={
            "examScorePercent": 100,
            "passMarkPercent": 70,
            "assignmentRepo": "https://github.com/jose-lukasz/chu-sec-221",
            "assignmentCommit": "fedcba9876543210",
        },
        now_utc=t0,
    )

    vc1 = json.loads((tmp_campus_repo / c1["json_path"]).read_text(encoding="utf-8"))
    vc2 = json.loads((tmp_campus_repo / c2["json_path"]).read_text(encoding="utf-8"))
    status_active = json.loads((tmp_campus_repo / "certificates" / "status.json").read_text(encoding="utf-8"))

    # 1. Active ASCII cert verifies cleanly in Node WebCrypto
    res1 = _run_node_verify(vc1, status_active, issuer_key_doc, now_iso)
    assert res1["valid"] is True, res1
    assert res1["signatureValid"] is True
    assert res1["statusListSignatureValid"] is True
    assert res1["revoked"] is False
    assert res1["summary"]["learnerName"] == "Alice Lovelace"
    assert res1["summary"]["githubLogin"] == "alice"

    # 2. Active accented Unicode cert verifies cleanly (UTF-8 canonicalization match!)
    res2 = _run_node_verify(vc2, status_active, issuer_key_doc, now_iso)
    assert res2["valid"] is True, res2
    assert res2["signatureValid"] is True
    assert res2["summary"]["learnerName"] == "Dr. José García-Łukasz"

    # 3. Tampered learner name fails Ed25519 signature verification in JS
    vc1_tampered = copy.deepcopy(vc1)
    vc1_tampered["credentialSubject"]["name"] = "Mallory Impostor"
    res_tamp = _run_node_verify(vc1_tampered, status_active, issuer_key_doc, now_iso)
    assert res_tamp["valid"] is False
    assert res_tamp["signatureValid"] is False

    # 4. Wrong issuer public key fails Ed25519 signature verification in JS
    other_kp = IssuerKeyPair.generate(issuer_did=campus_keypair.issuer_did)
    other_issuer_doc = export_issuer_key_json(other_kp)
    res_wrong_key = _run_node_verify(vc1, status_active, other_issuer_doc, now_iso)
    assert res_wrong_key["valid"] is False
    assert res_wrong_key["signatureValid"] is False

    # 5. Revoke c1 in Python -> JS detects revocation on c1 while c2 stays valid & unrevoked!
    revoke_certificate(
        tmp_campus_repo,
        c1["certificate_id"],
        campus_keypair,
        reason="Cross-language revocation check",
        revoked_by="timo123421",
    )
    status_revoked = json.loads((tmp_campus_repo / "certificates" / "status.json").read_text(encoding="utf-8"))

    res1_rev = _run_node_verify(vc1, status_revoked, issuer_key_doc, now_iso)
    assert res1_rev["valid"] is False
    assert res1_rev["signatureValid"] is True
    assert res1_rev["statusListSignatureValid"] is True
    assert res1_rev["revoked"] is True

    res2_still_ok = _run_node_verify(vc2, status_revoked, issuer_key_doc, now_iso)
    assert res2_still_ok["valid"] is True
    assert res2_still_ok["revoked"] is False

    # 6. Tampered status list signature rejected in JS
    status_tampered = copy.deepcopy(status_revoked)
    status_tampered["validFrom"] = "2027-01-01T00:00:00Z"
    res_sl_tamp = _run_node_verify(vc2, status_tampered, issuer_key_doc, now_iso)
    assert res_sl_tamp["valid"] is False
    assert res_sl_tamp["statusListSignatureValid"] is False
