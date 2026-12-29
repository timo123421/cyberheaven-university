#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — one-command release verification gate.

Runs every gate that must stay green on the public `main` branch (and, when the private
`assessments/src/` packs are present on the maintainer's private branch, the assessment gate too),
prints a concise pass/fail table, and exits non-zero if ANY gate fails.

Usage:
  python scripts/verify_goal.py                 # run all gates
  python scripts/verify_goal.py --skip-build    # skip the slower mkdocs/pytest gates
  python scripts/verify_goal.py --secrets-dir <dir>   # also assert no local secret literal leaked

Design notes:
  * Writes nothing into tracked files: `validate.py` runs WITHOUT `--report`, the cartridge goes to the
    git-ignored `dist/`, the site to the git-ignored `site/`.
  * On public `main` (no `assessments/src/`), the IMS cartridge is built from the public
    `docs/campus/data/*.json` files, so the same `--check` gate works everywhere.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable


def find_git() -> str | None:
    found = shutil.which("git")
    if found:
        return found
    fallback = Path("C:/Program Files/Git/cmd/git.exe")
    return str(fallback) if fallback.exists() else None


def run_gate(name: str, cmd: list[str], env: dict[str, str]) -> tuple[str, bool, float, str]:
    start = time.time()
    proc = subprocess.run(cmd, cwd=REPO_ROOT, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    elapsed = time.time() - start
    out = (proc.stdout or "") + (proc.stderr or "")
    tail = [ln for ln in out.strip().splitlines() if ln.strip()][-3:]
    return name, proc.returncode == 0, elapsed, " | ".join(t.strip() for t in tail)


def main() -> int:
    ap = argparse.ArgumentParser(description="Run the complete CHU release verification gate.")
    ap.add_argument("--skip-build", action="store_true", help="Skip pytest and mkdocs build (fast static gates only).")
    ap.add_argument("--secrets-dir", type=Path, default=None, help="Optional out-of-repo secrets dir to check for leaks.")
    args = ap.parse_args()

    env = dict(os.environ)
    env["NO_MKDOCS_2_WARNING"] = "1"
    env["PYTHONIOENCODING"] = "utf-8"

    git_ok = find_git() is not None and (REPO_ROOT / ".git").exists()
    has_private_assessments = (REPO_ROOT / "assessments" / "src").is_dir() and any(
        (REPO_ROOT / "assessments" / "src").glob("*.yaml")
    )

    gates: list[tuple[str, list[str]]] = [
        ("validate.py --strict", [PY, "scripts/validate.py", "--strict"]),
        ("image_audit.py (strict)", [PY, "scripts/image_audit.py"]),
        ("check_nav.py", [PY, "scripts/check_nav.py"]),
    ]
    if has_private_assessments:
        gates.append(("validate_assessments.py (private packs)", [PY, "scripts/validate_assessments.py"]))
    if not args.skip_build:
        gates.append(("pytest -q labs tests", [PY, "-m", "pytest", "-q", "labs", "tests"]))
    gates.append(("export_imscc.py --check", [PY, "scripts/export_imscc.py", "--check"]))
    if git_ok:
        export_cmd = [PY, "scripts/check_public_export.py", "--git-tracked"]
        if args.secrets_dir:
            export_cmd += ["--secrets-dir", str(args.secrets_dir)]
        gates.append(("check_public_export.py --git-tracked", export_cmd))
    if not args.skip_build:
        gates.append(("mkdocs build --strict", [PY, "-m", "mkdocs", "build", "--strict"]))

    results = []
    for name, cmd in gates:
        print(f"... running {name}", flush=True)
        results.append(run_gate(name, cmd, env))

    width = max(len(r[0]) for r in results)
    print()
    print("CHU RELEASE VERIFICATION")
    print("=" * (width + 40))
    failed = 0
    for name, ok, secs, tail in results:
        mark = "PASS" if ok else "FAIL"
        print(f"[{mark}] {name.ljust(width)}  {secs:6.1f}s")
        if not ok:
            failed += 1
            print(f"       -> {tail}")
    print("=" * (width + 40))
    mode = "private branch (assessment packs present)" if has_private_assessments else "public branch (no private assessment packs)"
    print(f"Mode: {mode}")
    if not git_ok:
        print("Note: git metadata not found; check_public_export.py --git-tracked skipped.")
    print(f"Result: {len(results) - failed}/{len(results)} gates passed")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
