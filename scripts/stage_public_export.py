#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Stage a clean public export tree.

Copies every non-ignored file (tracked or untracked, honoring `.gitignore` with
`--no-index` so files still tracked in the private local history but ignored for the
public release, e.g. `research/`, are NOT exported) into a fresh directory, then
(optionally) runs `scripts/check_public_export.py` on it.

Usage:
  python scripts/stage_public_export.py --out <dir> [--secrets-dir <keys-dir>] [--check]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def find_git() -> str:
    found = shutil.which("git")
    if found:
        return found
    fallback = Path("C:/Program Files/Git/cmd/git.exe")
    if fallback.exists():
        return str(fallback)
    raise FileNotFoundError("git executable not found")


def list_exportable(repo: Path) -> list[str]:
    git = find_git()
    listed = subprocess.run(
        [git, "-C", str(repo), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        capture_output=True,
        check=True,
    ).stdout
    files = sorted({f for f in listed.decode("utf-8", "surrogateescape").split("\0") if f})
    ignored_proc = subprocess.run(
        [git, "-C", str(repo), "check-ignore", "--no-index", "-z", "--stdin"],
        input=("\0".join(files) + "\0").encode("utf-8", "surrogateescape"),
        capture_output=True,
    )
    ignored = {f for f in ignored_proc.stdout.decode("utf-8", "surrogateescape").split("\0") if f}
    return [f for f in files if f not in ignored and (repo / f).is_file()]


def main() -> int:
    ap = argparse.ArgumentParser(description="Stage a clean public export tree honoring .gitignore.")
    ap.add_argument("--out", type=Path, required=True, help="Output directory (recreated).")
    ap.add_argument("--secrets-dir", type=Path, default=None)
    ap.add_argument("--check", action="store_true", help="Run check_public_export.py on the staged tree.")
    args = ap.parse_args()

    out = args.out.resolve()
    if out == REPO_ROOT or REPO_ROOT in out.parents and out.name in {"docs", "scripts"}:
        print("ERROR: refusing unsafe --out location", file=sys.stderr)
        return 2
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    files = list_exportable(REPO_ROOT)
    for rel in files:
        dst = out / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(REPO_ROOT / rel, dst)
    print(f"Staged {len(files)} files -> {out}")

    if args.check:
        cmd = [sys.executable, str(REPO_ROOT / "scripts" / "check_public_export.py"), "--root", str(out)]
        if args.secrets_dir:
            cmd += ["--secrets-dir", str(args.secrets_dir)]
        return subprocess.run(cmd).returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
