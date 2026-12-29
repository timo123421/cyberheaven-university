"""W3C BitstringStatusList revocation management & admin authorization (CHU Open Campus).

Manages `certificates/status.json` (Ed25519-signed W3C Bitstring Status List v1.0) and
`certificates/index.json` reusing `tools/shadow-transcript` without modification.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

from ._shadow import (
    DEFAULT_BITSTRING_BITS,
    DEFAULT_CAMPUS_ISSUER_DID,
    DEFAULT_STATUS_LIST_URL,
    BitstringRevocationList,
    IssuerKeyPair,
    REPO_ROOT,
    assert_no_floats,
    export_issuer_key_json,
    load_signing_keypair,
    utc_now_iso,
)

ADMIN_PERMISSIONS = {"admin", "maintain"}


def _read_cert_index(repo_root: Path) -> dict[str, Any]:
    idx_path = repo_root / "certificates" / "index.json"
    if not idx_path.exists():
        return {"schema_version": 1, "next_status_index": 0, "certificates": {}}
    return json.loads(idx_path.read_text(encoding="utf-8"))


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def init_status_list(
    repo_root: Path,
    keypair: IssuerKeyPair,
    status_list_url: str = DEFAULT_STATUS_LIST_URL,
    issuer_key_out: Path | None = None,
) -> dict[str, Any]:
    """Initialize an empty 131,072-bit signed `certificates/status.json` and `certificates/index.json`."""
    rev_list = BitstringRevocationList(
        list_id=status_list_url,
        size_bits=DEFAULT_BITSTRING_BITS,
        status_purpose="revocation",
    )
    signed_status = rev_list.to_signed_credential(keypair)
    assert_no_floats(signed_status)
    _write_json(repo_root / "certificates" / "status.json", signed_status)

    idx_path = repo_root / "certificates" / "index.json"
    if not idx_path.exists():
        _write_json(idx_path, {"schema_version": 1, "next_status_index": 0, "certificates": {}})

    if issuer_key_out is not None:
        _write_json(issuer_key_out, export_issuer_key_json(keypair, status_list_url=status_list_url))

    return signed_status


def load_or_init_status_list(
    repo_root: Path,
    keypair: IssuerKeyPair,
    status_list_url: str = DEFAULT_STATUS_LIST_URL,
) -> tuple[BitstringRevocationList, dict[str, Any]]:
    """Load existing signed `certificates/status.json` or create a fresh signed list."""
    status_path = repo_root / "certificates" / "status.json"
    if status_path.exists():
        status_cred = json.loads(status_path.read_text(encoding="utf-8"))
        rev_list = BitstringRevocationList.from_signed_credential(status_cred, public_key=keypair.public_key)
        return rev_list, status_cred
    status_cred = init_status_list(repo_root, keypair, status_list_url=status_list_url)
    rev_list = BitstringRevocationList.from_signed_credential(status_cred, public_key=keypair.public_key)
    return rev_list, status_cred


def verify_admin_permission(
    repo_slug: str,
    username: str,
    github_token: str,
    http_get: Callable[[str, dict[str, str]], tuple[int, dict[str, Any]]] | None = None,
) -> bool:
    """Verify via GitHub Collaborator Permission API that `username` holds ADMIN or MAINTAIN access."""
    if not repo_slug or not username or not github_token:
        return False
    url = f"https://api.github.com/repos/{repo_slug}/collaborators/{username}/permission"
    headers = {
        "Authorization": f"Bearer {github_token}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "chu-open-campus-bot",
    }
    if http_get is not None:
        status, body = http_get(url, headers)
    else:
        req = urllib.request.Request(url, headers=headers, method="GET")
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                status = resp.status
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError:
            return False
        except Exception:
            return False
    if status != 200 or not isinstance(body, dict):
        return False
    perm = str(body.get("permission", "")).lower()
    return perm in ADMIN_PERMISSIONS


def revoke_certificate(
    repo_root: Path,
    cert_id: str,
    keypair: IssuerKeyPair,
    *,
    reason: str,
    revoked_by: str,
    status_list_url: str = DEFAULT_STATUS_LIST_URL,
) -> dict[str, Any]:
    """Set revocation bit=1 in `certificates/status.json`, re-sign, and record metadata."""
    clean_id = cert_id.strip()
    if not clean_id or "/" in clean_id or "\\" in clean_id or ".." in clean_id:
        raise ValueError(f"Invalid certificate_id: {cert_id!r}")

    cert_path = repo_root / "certificates" / f"{clean_id}.json"
    if not cert_path.exists():
        raise FileNotFoundError(f"Certificate not found: {clean_id}")

    cert_doc = json.loads(cert_path.read_text(encoding="utf-8"))
    status_entry = cert_doc.get("credentialStatus") or {}
    status_idx = int(status_entry["statusListIndex"])

    rev_list, _ = load_or_init_status_list(repo_root, keypair, status_list_url=status_list_url)
    rev_list.revoke(status_idx)
    signed_status = rev_list.to_signed_credential(keypair)
    assert_no_floats(signed_status)
    _write_json(repo_root / "certificates" / "status.json", signed_status)

    ts = utc_now_iso()
    idx_doc = _read_cert_index(repo_root)
    entry = idx_doc.setdefault("certificates", {}).setdefault(clean_id, {"status_index": status_idx})
    entry["revoked"] = True
    entry["revoked_at"] = ts
    entry["revoked_reason"] = reason.strip()
    entry["revoked_by"] = revoked_by.strip()
    _write_json(repo_root / "certificates" / "index.json", idx_doc)

    return {
        "certificate_id": clean_id,
        "status_index": status_idx,
        "revoked_at": ts,
        "revoked_by": revoked_by.strip(),
        "reason": reason.strip(),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="CHU Open Campus BitstringStatusList revocation CLI.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init-status", help="Initialize signed empty certificates/status.json")
    p_init.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    p_init.add_argument("--issuer-key-out", type=Path, default=None)
    p_init.add_argument("--issuer-did", default=DEFAULT_CAMPUS_ISSUER_DID)
    p_init.add_argument("--status-list-url", default=DEFAULT_STATUS_LIST_URL)

    p_disp = sub.add_parser("revoke-dispatch", help="Workflow dispatch admin revocation handler")
    p_disp.add_argument("--repo-root", type=Path, default=REPO_ROOT)

    args = parser.parse_args(argv)
    signing_key = os.environ.get("CHU_SIGNING_KEY", "")
    if not signing_key:
        print("ERROR: CHU_SIGNING_KEY environment variable is not set", file=sys.stderr)
        return 2
    keypair = load_signing_keypair(signing_key)

    if args.cmd == "init-status":
        keypair = load_signing_keypair(signing_key, issuer_did=args.issuer_did)
        init_status_list(
            args.repo_root,
            keypair,
            status_list_url=args.status_list_url,
            issuer_key_out=args.issuer_key_out,
        )
        print("Initialized signed certificates/status.json")
        return 0

    repo_slug = os.environ.get("GITHUB_REPOSITORY", "")
    actor = os.environ.get("GITHUB_ACTOR", "")
    token = os.environ.get("GITHUB_TOKEN", "")
    cert_id = os.environ.get("CERT_ID", "")
    reason = os.environ.get("REVOKE_REASON", "")

    if not verify_admin_permission(repo_slug, actor, token):
        print(f"ERROR: Actor '{actor}' does not hold ADMIN/MAINTAIN permissions on {repo_slug}", file=sys.stderr)
        return 1

    res = revoke_certificate(args.repo_root, cert_id, keypair, reason=reason, revoked_by=actor)
    print(f"Revoked certificate {res['certificate_id']} at BitstringStatusList index {res['status_index']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
