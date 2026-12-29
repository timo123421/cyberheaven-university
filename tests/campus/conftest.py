"""Shared pytest fixtures for CHU Open Campus engine tests (`tests/campus/`)."""
from __future__ import annotations

import shutil
import sys
from pathlib import Path
from typing import Any

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.campus._shadow import DEFAULT_CAMPUS_ISSUER_DID, IssuerKeyPair  # noqa: E402


@pytest.fixture()
def campus_keypair() -> IssuerKeyPair:
    return IssuerKeyPair.generate(issuer_did=DEFAULT_CAMPUS_ISSUER_DID, key_id_fragment="key-1")


@pytest.fixture()
def tmp_campus_repo(tmp_path: Path) -> Path:
    """Create an isolated temporary campus repo containing canonical registry, programs, and brand SVGs."""
    (tmp_path / "registry").mkdir(parents=True)
    shutil.copy2(REPO_ROOT / "registry" / "courses.yaml", tmp_path / "registry" / "courses.yaml")

    (tmp_path / "tools" / "campus").mkdir(parents=True)
    shutil.copy2(
        REPO_ROOT / "tools" / "campus" / "programs.yaml",
        tmp_path / "tools" / "campus" / "programs.yaml",
    )

    brand_src = REPO_ROOT / "docs" / "assets" / "brand"
    if brand_src.exists():
        shutil.copytree(brand_src, tmp_path / "docs" / "assets" / "brand")

    (tmp_path / "records").mkdir(parents=True)
    (tmp_path / "certificates").mkdir(parents=True)
    return tmp_path


@pytest.fixture()
def sample_keys_payload() -> dict[str, Any]:
    """20-item mixed MCQ + numeric exam key + 5-phase assignment rubric for MTH-121 & STA-121."""
    items_mth = [
        {"id": f"e{i}", "type": "mcq", "answer": (i - 1) % 4} for i in range(1, 17)
    ] + [
        {"id": "e17", "type": "numeric", "answer": 40.0, "tolerance": 0.001},
        {"id": "e18", "type": "numeric", "answer": 3.14, "tolerance": 0.02},
        {"id": "e19", "type": "numeric", "answer": 367.0, "tolerance": 0.5},
        {"id": "e20", "type": "numeric", "answer": 0.3679, "tolerance": 0.005},
    ]
    base_assign = {
        "title": "Algebraic Broken-Glass Signature Lab",
        "deliverables": ["README.md", "report.md"],
        "report_headings": ["## Build", "## Prove", "## Break", "## Defend", "## Litigate"],
        "min_report_words": 500,
    }
    return {
        "schema_version": 1,
        "courses": {
            "MTH-121": {
                "code": "MTH-121",
                "title": "Number Theory, Abstract Algebra & Applied Crypto Math",
                "exam": {"pass_mark": 0.7, "items": items_mth},
                "assignment": base_assign,
            },
            "STA-121": {
                "code": "STA-121",
                "title": "Probability, Information Entropy & Adversarial Decision Theory",
                "exam": {"pass_mark": 0.7, "items": items_mth},
                "assignment": base_assign,
            },
        },
    }
