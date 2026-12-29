#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Public Export Security & Leak Prevention Gate.

Audits a directory (or git-tracked tree) before pushing to the public GitHub
repository `timo123421/cyberheaven-university` (`main` branch).

Hard-blocks (exit 1) if ANY of the following exist in the target tree:
  1. Private/copyrighted paths: `research/`, `inventory.json`, `assessments/src/`,
     `.cache/`, `dist/`, `site/`, `.env*`, `*.key`, `*.pem`, `*.pdf`, `*.epub`, `*.mobi`.
  2. Private key markers, hardcoded secret values, or any literal secret loaded
     from an optional `--secrets-dir`.
  3. Personal / Drive leaks: Drive URLs, personal email, local `Users` paths,
     or ANY Google Drive file ID listed in `research/drive-library/inventory.json`.
  4. Exam answer / tolerance leaks inside `docs/campus/data/*.json` or
     unencrypted keys inside `assessments/keys.enc` or private JWK `"d"` in
     `docs/campus/issuer-key.json`.

Usage:
  python scripts/check_public_export.py --root <export-dir>
  python scripts/check_public_export.py --root <export-dir> --secrets-dir <keys-dir>
  python scripts/check_public_export.py --git-tracked
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Iterable

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_INVENTORY = REPO_ROOT / "research" / "drive-library" / "inventory.json"

FORBIDDEN_DIR_SEGMENTS = {
    "research",
    ".cache",
    "dist",
    "site",
    ".pytest_cache",
}
FORBIDDEN_REL_PREFIXES = (
    "assessments/src/",
    "assessments/src",
)
FORBIDDEN_FILENAMES = {
    "inventory.json",
    ".env",
    ".env.local",
    "chu_exam_key.txt",
    "chu_keys_passphrase.txt",
    "chu_signing_key.pem",
    "chu_signing_key.b64",
    "secrets.json",
}
FORBIDDEN_EXTENSIONS = {
    ".key",
    ".pem",
    ".p12",
    ".pfx",
    ".jks",
    ".pdf",
    ".epub",
    ".mobi",
    ".djvu",
    ".azw3",
}

BINARY_SKIP_EXTS = {
    ".webp", ".png", ".jpg", ".jpeg", ".gif", ".ico",
    ".mp4", ".webm", ".mov", ".woff", ".woff2", ".ttf", ".otf",
    ".zip", ".gz", ".tar", ".imscc", ".pyc", ".pyo",
}

# Build forbidden content patterns programmatically so this script can scan itself
# with zero special-case exemptions and zero false positives under scripts/validate.py.
PEM_HEADER_PATTERNS = [
    "-----BEGIN " + "PRIVATE KEY-----",
    "-----BEGIN " + "ENCRYPTED PRIVATE KEY-----",
    "-----BEGIN " + "OPENSSH PRIVATE KEY-----",
    "-----BEGIN " + "RSA PRIVATE KEY-----",
    "-----BEGIN " + "EC PRIVATE KEY-----",
    "-----BEGIN " + "ED25519 PRIVATE KEY-----",
]
PEM_RE = re.compile("|".join(re.escape(p) for p in PEM_HEADER_PATTERNS))

DRIVE_URL_RE = re.compile(
    "(?:" + "drive" + r"\." + "google" + "|" + "google" + "usercontent" + ")",
    re.IGNORECASE,
)
PERSONAL_EMAIL_RE = re.compile(
    "timo" + "wolaar" + "12@",
    re.IGNORECASE,
)
LOCAL_USER_PATH_RE = re.compile(
    r"[A-Za-z]:[\\/]" + "Users" + r"[\\/]",
    re.IGNORECASE,
)
HARDCODED_SECRET_RE = re.compile(
    r"(?:"
    + "CHU_" + "EXAM_KEY|"
    + "CHU_" + "KEYS_PASSPHRASE|"
    + "CHU_" + "SIGNING_KEY"
    + r")\s*[:=]\s*['\"]?([A-Za-z0-9+/=_-]{16,})['\"]?",
)
PLACEHOLDER_SECRET_TOKENS = {
    "test-passphrase-for-ci",
    "example-passphrase",
    "replace-with-secret",
    "changeme-placeholder",
}


def find_git_exe() -> str:
    found = shutil.which("git")
    if found:
        return found
    win_default = Path("C:/Program Files/Git/cmd/git.exe")
    if win_default.exists():
        return str(win_default)
    raise FileNotFoundError("git executable not found on PATH or standard Windows location")


def iter_target_files(root: Path, git_tracked: bool) -> list[Path]:
    if git_tracked:
        git_exe = find_git_exe()
        proc = subprocess.run(
            [git_exe, "-C", str(root), "ls-files", "-z"],
            check=True,
            capture_output=True,
        )
        out: list[Path] = []
        for entry in proc.stdout.split(b"\x00"):
            if not entry:
                continue
            p = root / entry.decode("utf-8", errors="surrogateescape")
            if p.is_file():
                out.append(p)
        return sorted(out)

    out = []
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(root)
        if ".git" in rel.parts or "__pycache__" in rel.parts:
            continue
        out.append(p)
    return sorted(out)


def load_drive_ids(inventory_path: Path | None) -> list[str]:
    if inventory_path is None or not inventory_path.exists():
        return []
    data = json.loads(inventory_path.read_text(encoding="utf-8-sig"))
    files = data.get("files", []) if isinstance(data, dict) else []
    ids = sorted({str(item["id"]).strip() for item in files if isinstance(item, dict) and item.get("id")})
    return [i for i in ids if len(i) >= 15]


def load_secret_literals(secrets_dir: Path | None) -> list[tuple[str, str]]:
    """Load non-empty secret tokens from a local out-of-repo secrets directory to verify zero leak."""
    if secrets_dir is None or not secrets_dir.exists():
        return []
    literals: list[tuple[str, str]] = []
    for p in sorted(secrets_dir.iterdir()):
        if not p.is_file():
            continue
        raw = p.read_text(encoding="utf-8", errors="ignore").strip()
        if not raw:
            continue
        # Extract full secret value and any non-header lines >= 20 chars
        for line in raw.splitlines():
            tok = line.strip()
            if len(tok) >= 20 and not tok.startswith("-----"):
                literals.append((p.name, tok))
    return literals


def check_path_rules(rel_posix: str, parts: tuple[str, ...], path: Path) -> list[str]:
    errs: list[str] = []
    for seg in parts[:-1]:
        if seg in FORBIDDEN_DIR_SEGMENTS:
            errs.append(f"FORBIDDEN PATH SEGMENT ({seg}/): {rel_posix}")
            break
    for pref in FORBIDDEN_REL_PREFIXES:
        if rel_posix == pref or rel_posix.startswith(pref):
            errs.append(f"FORBIDDEN PRIVATE PATH ({pref}): {rel_posix}")
            break
    name_low = path.name.lower()
    if name_low in FORBIDDEN_FILENAMES:
        errs.append(f"FORBIDDEN FILENAME ({path.name}): {rel_posix}")
    if path.suffix.lower() in FORBIDDEN_EXTENSIONS:
        errs.append(f"FORBIDDEN EXTENSION ({path.suffix.lower()}): {rel_posix}")
    return errs


def check_structured_public_files(root: Path, rel_posix: str, path: Path) -> list[str]:
    errs: list[str] = []
    # 1. Public course assessment JSONs must NEVER expose exam answer or tolerance
    if rel_posix.startswith("docs/campus/data/") and rel_posix.endswith(".json") and path.name != "courses-index.json":
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errs.append(f"INVALID JSON in {rel_posix}: {exc}")
            return errs
        exam = doc.get("exam") if isinstance(doc, dict) else None
        items = exam.get("items") if isinstance(exam, dict) else None
        if isinstance(items, list):
            for idx, item in enumerate(items):
                if isinstance(item, dict) and ("answer" in item or "tolerance" in item):
                    errs.append(
                        f"EXAM SECRET LEAK in {rel_posix} exam.items[{idx}] ({item.get('id', '?')}): "
                        "contains 'answer' or 'tolerance'"
                    )

    # 2. Public issuer-key.json must contain ONLY public Ed25519 JWK (no 'd' private scalar)
    if rel_posix == "docs/campus/issuer-key.json":
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errs.append(f"INVALID JSON in {rel_posix}: {exc}")
            return errs
        jwk = doc.get("jwk") if isinstance(doc, dict) else None
        if not isinstance(jwk, dict) or jwk.get("kty") != "OKP" or jwk.get("crv") != "Ed25519" or not jwk.get("x"):
            errs.append(f"INVALID ISSUER JWK in {rel_posix}: expected OKP/Ed25519 public key")
        if isinstance(jwk, dict) and "d" in jwk:
            errs.append(f"PRIVATE KEY LEAK in {rel_posix}: JWK contains private scalar 'd'")

    # 3. Encrypted key store must be valid scrypt + AES-256-GCM envelope with no cleartext keys
    if rel_posix == "assessments/keys.enc":
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            errs.append(f"INVALID ENVELOPE JSON in {rel_posix}: {exc}")
            return errs
        if not isinstance(doc, dict) or doc.get("cipher") != "AES-256-GCM" or doc.get("kdf") != "scrypt":
            errs.append(f"UNENCRYPTED OR INVALID KEY STORE in {rel_posix}: expected scrypt + AES-256-GCM envelope")
        if "courses" in doc or "answer" in doc or "tolerance" in doc:
            errs.append(f"CLEARTEXT KEY LEAK in {rel_posix}: envelope contains plaintext grading keys")

    return errs


def scan_tree(
    root: Path,
    *,
    git_tracked: bool = False,
    inventory_path: Path | None = DEFAULT_INVENTORY,
    secrets_dir: Path | None = None,
) -> tuple[int, int, list[str]]:
    errors: list[str] = []
    files = iter_target_files(root, git_tracked=git_tracked)
    drive_ids = load_drive_ids(inventory_path)
    drive_id_re = re.compile("|".join(re.escape(i) for i in drive_ids)) if drive_ids else None
    secret_literals = load_secret_literals(secrets_dir)

    for path in files:
        rel = path.relative_to(root)
        rel_posix = rel.as_posix()

        errors.extend(check_path_rules(rel_posix, rel.parts, path))
        errors.extend(check_structured_public_files(root, rel_posix, path))

        if path.suffix.lower() in BINARY_SKIP_EXTS:
            continue

        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception as exc:
            errors.append(f"UNREADABLE FILE {rel_posix}: {exc}")
            continue

        if PEM_RE.search(text):
            errors.append(f"PRIVATE KEY PEM BLOCK DETECTED in {rel_posix}")
        if DRIVE_URL_RE.search(text):
            errors.append(f"GOOGLE DRIVE URL DETECTED in {rel_posix}")
        if PERSONAL_EMAIL_RE.search(text):
            errors.append(f"PERSONAL EMAIL LEAK DETECTED in {rel_posix}")
        if LOCAL_USER_PATH_RE.search(text):
            errors.append(f"LOCAL USER FILESYSTEM PATH DETECTED in {rel_posix}")

        for m in HARDCODED_SECRET_RE.finditer(text):
            val = m.group(1)
            if val.lower() not in PLACEHOLDER_SECRET_TOKENS:
                errors.append(f"POTENTIAL HARDCODED SECRET VALUE in {rel_posix}")
                break

        if drive_id_re is not None and drive_id_re.search(text):
            errors.append(f"GOOGLE DRIVE FILE ID FROM INVENTORY DETECTED in {rel_posix}")

        for sname, literal in secret_literals:
            if literal in text:
                errors.append(f"EXACT LOCAL SECRET LEAK ({sname}) DETECTED in {rel_posix}")

    return len(files), len(drive_ids), errors


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify a directory or git-tracked tree is clean for public GitHub release."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=REPO_ROOT,
        help="Root directory to audit (default: repository root).",
    )
    parser.add_argument(
        "--git-tracked",
        action="store_true",
        help="Scan only files reported by `git ls-files` inside --root.",
    )
    parser.add_argument(
        "--inventory",
        type=Path,
        default=DEFAULT_INVENTORY if DEFAULT_INVENTORY.exists() else None,
        help="Optional path to private Drive inventory.json used to block all Drive file IDs.",
    )
    parser.add_argument(
        "--secrets-dir",
        type=Path,
        default=None,
        help="Optional path to local out-of-repo keys directory to assert zero secret bytes leaked.",
    )
    args = parser.parse_args(list(argv) if argv is not None else None)

    root = args.root.resolve()
    if not root.exists():
        print(f"ERROR: Target root does not exist: {root}", file=sys.stderr)
        return 2

    file_count, id_count, errors = scan_tree(
        root,
        git_tracked=args.git_tracked,
        inventory_path=args.inventory,
        secrets_dir=args.secrets_dir,
    )

    if errors:
        print(f"PUBLIC EXPORT GATE FAILED: {len(errors)} violation(s) across {file_count} scanned files:")
        for e in errors[:100]:
            print(f"  - {e}")
        if len(errors) > 100:
            print(f"  ... ({len(errors) - 100} additional violations omitted)")
        return 1

    print(
        f"PUBLIC EXPORT GATE PASSED: {file_count} files clean "
        f"(0 forbidden paths, 0 private keys/secrets, 0 personal/local leaks, "
        f"0 matches against {id_count} Drive IDs, 0 exam key leaks)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
