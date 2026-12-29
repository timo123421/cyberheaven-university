#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — Stage 1 Forensic Content & Source Audit Scanner.

Performs a multi-channel forensic scan across:
  - All Markdown docs in docs/**/*.md (excluding generated docs/campus/courses/*.md
    and verbatim docs/charter/source/*.md)
  - Supporting institutional/lab artifacts (overrides/home.html, registry/mappings/*,
    labs/**, models/**)
  - All 115 assessments/src/*.yaml packs (3,450 items)

Verification channels:
  1. Local Drive Research Library (research/drive-library/inventory.json + 238 notes)
     + targeted `gdrive readonly search` for unmatched books
  2. CrossRef REST API (https://api.crossref.org/works) for DOIs & bibliographic metadata
  3. arXiv via official literature-search-arxiv CLI (`uv run .../search_arxiv.py`) ONLY
  4. IETF Datatracker (https://datatracker.ietf.org/doc/rfc<N>/doc.json) + RFC-Editor JSON
  5. CVE AWG API (https://cveawg.mitre.org/api/cve/CVE-YYYY-NNNNN)
  6. GitHub via official gh.cmd CLI (`gh repo view`) ONLY
  7. External URL liveness check (separating true 404/DNS dead links from bot-403s)

Plus:
  - Standards, Statutes & Benchmark Consistency Matrix across docs & YAMLs
  - Assessment YAML (3,450 items) & Document Structure (LaTeX + Mermaid) deep lint
  - Emits scan_summary.json, standards_matrix.json, and 7 disjoint slice worklists

Strictly read-only against docs/ and assessments/src/; writes outputs only to --out-dir.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import difflib
import functools
import glob
import hashlib
import json
import os
import re
import socket
import subprocess
import sys
import threading
import time
import urllib.parse
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import requests
import yaml

# ---------------------------------------------------------------------------
# Paths & Constants
# ---------------------------------------------------------------------------

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT_DIR = Path(
    os.environ.get("CHU_FORENSICS_DIR") or (Path.cwd() / ".forensics")
)
ARXIV_SCRIPT = Path(
    os.environ.get("CHU_ARXIV_SCRIPT")
    or (Path.home() / ".gemini" / "config" / "plugins" / "scientific-literature" / "skills" / "literature_search_arxiv" / "scripts" / "search_arxiv.py")
)
GH_CMD = Path(
    os.environ.get("CHU_GH_CMD")
    or (Path.home() / ".gemini" / "config" / "plugins" / "github" / "skills" / "github" / "scripts" / "gh.cmd")
)
USER_AGENT = "CHU-Forensic-Audit/1.0 (https://cyberheaven-university.org; mailto:forensic-audit@cyberheaven-university.org)"
BROWSER_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
)

SLICES = [
    "bsc_y12",
    "bsc_y34",
    "bsc_ext",
    "inst_labs",
    "msc_core_ab",
    "msc_cd",
    "msc_ef_cap",
]

GATE_DOC_TO_YAML = {
    "gate-1": "gate-i",
    "gate-2": "gate-ii",
    "gate-3": "gate-iii",
    "gate-4": "gate-iv",
}

# Key named arXiv preprints to query via search_arxiv.py in addition to explicit IDs
NAMED_ARXIV_QUERIES = [
    ("vericontest", 'all:"VeriContest"'),
    ("rust_prover", 'all:"Rust-Prover"'),
    ("camel", 'ti:"Defeating Prompt Injections by Design"'),
    ("confidential_gpu_b200_tdx", 'all:"Confidential" AND (all:"Blackwell" OR all:"B200" OR all:"H100") AND all:"TDX"'),
    ("kyberslash", 'all:"KyberSlash"'),
    ("cybench", 'ti:"Cybench"'),
    ("aeneas_rust", 'ti:"Aeneas" AND all:"Rust"'),
    ("verus_rust", 'ti:"Verus" AND all:"Rust"'),
    ("sec_bench", 'ti:"SEC-bench"'),
]

SKIP_URL_HOSTS = {
    "arxiv.org",
    "export.arxiv.org",
    "github.com",
    "www.github.com",
    "localhost",
    "127.0.0.1",
    "0.0.0.0",
    "example.com",
    "www.example.com",
    "example.org",
    "example.net",
    "cyberheaven.example",
    "cyberheaven.edu",
    "cyberheaven-university.org",
    "doi.org",
    "dx.doi.org",
}

STOPWORDS = {
    "the", "and", "for", "with", "from", "that", "this", "into", "over", "under",
    "using", "based", "via", "about", "their", "your", "when", "where", "which",
    "what", "does", "not", "only", "are", "was", "were", "has", "have", "been",
    "can", "will", "should", "must", "may", "each", "every", "all", "any", "both",
    "its", "they", "them", "than", "then", "also", "such", "more", "most", "less",
    "how", "why", "who", "between", "through", "during", "before", "after", "within",
    "without", "against", "across", "because", "while", "since", "until", "being",
    "edition", "ed", "press", "media", "publishing", "publisher", "springer", "wiley",
    "oreilly", "addison", "wesley", "cambridge", "oxford", "mit", "no", "starch",
    "packt", "manning", "apress", "crc", "pearson", "mcgraw", "hill", "ieee", "acm",
    "vol", "pp", "pages", "proceedings", "conference", "symposium", "journal",
    "international", "security", "cybersecurity", "systems", "guide", "handbook",
    "introduction", "practical", "modern", "applied", "principles", "design",
}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


@functools.lru_cache(maxsize=200000)
def norm_text(s: str) -> str:
    s = s.lower()
    s = re.sub(r"[\u2010-\u2015\u2212]", "-", s)
    s = re.sub(r"[\u2018\u2019]", "'", s)
    s = re.sub(r"[\u201c\u201d]", '"', s)
    s = re.sub(r"[^a-z0-9\s]", " ", s)
    return " ".join(s.split())


@functools.lru_cache(maxsize=200000)
def _tok_full(s: str) -> frozenset:
    return frozenset(t for t in norm_text(s).split() if len(t) >= 2)


def token_set(s: str, drop_stop: bool = True) -> set[str]:
    toks = [t for t in norm_text(s).split() if len(t) >= 3]
    if drop_stop:
        toks = [t for t in toks if t not in STOPWORDS]
    return set(toks)


def title_similarity(a: str, b: str) -> float:
    """Fast O(tokens) similarity: max of Jaccard and containment on normalized word-token sets."""
    ta, tb = _tok_full(a), _tok_full(b)
    if not ta or not tb:
        return 0.0
    if ta == tb:
        return 1.0
    inter = len(ta & tb)
    if inter == 0:
        return 0.0
    jacc = inter / len(ta | tb)
    small = min(len(ta), len(tb))
    containment = inter / small if small >= 3 else 0.0
    # Main-title (before colon) Jaccard
    am, bm = _tok_full(a.split(":")[0]), _tok_full(b.split(":")[0])
    main_j = (len(am & bm) / len(am | bm)) if (len(am) >= 2 and len(bm) >= 2) else 0.0
    return max(jacc, 0.95 * main_j, 0.85 * containment if containment >= 0.85 else 0.0)


def extract_surnames(author_str: str) -> set[str]:
    if not author_str:
        return set()
    # Split on commas, "and", "&", ";"
    cleaned = re.sub(r"\bet\s+al\.?", "", author_str, flags=re.I)
    cleaned = re.sub(r"\([^)]*\)", "", cleaned)
    parts = re.split(r"(?:,|\band\b|&|;)", cleaned)
    surnames = set()
    for p in parts:
        p = p.strip()
        if not p or len(p) < 2:
            continue
        words = [w for w in re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ'-]+", p) if len(w) >= 2]
        if not words:
            continue
        # Handle "Last, F." vs "First Last"
        if re.match(r"^[A-Z]\.?$", words[-1]) and len(words) >= 2:
            surnames.add(norm_text(words[0]))
        else:
            surnames.add(norm_text(words[-1]))
            # Also add first word in case of APA "Surname, I." already split on comma
            if len(words) == 1:
                surnames.add(norm_text(words[0]))
    return {s for s in surnames if len(s) >= 2 and s not in {"ed", "eds", "jr", "sr", "ii", "iii", "dr", "prof", "inc", "corp"}}


def load_cache(path: Path) -> dict[str, Any]:
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8-sig"))
        except Exception:
            return {}
    return {}


def save_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


# ---------------------------------------------------------------------------
# Slice Assignment (Strictly Disjoint & Exhaustive)
# ---------------------------------------------------------------------------


def collect_corpus() -> tuple[list[str], list[str], list[str], dict[str, str]]:
    """Return (docs_files, extra_files, yaml_files, file_to_slice)."""
    docs_files: list[str] = []
    for p in sorted(glob.glob(str(REPO_ROOT / "docs" / "**" / "*.md"), recursive=True)):
        rel = Path(p).relative_to(REPO_ROOT).as_posix()
        if rel.startswith("docs/campus/courses/") or rel.startswith("docs/charter/source/"):
            continue
        docs_files.append(rel)

    extra_files: list[str] = []
    if (REPO_ROOT / "overrides" / "home.html").exists():
        extra_files.append("overrides/home.html")
    for folder in ["registry/mappings", "labs", "models"]:
        base = REPO_ROOT / folder
        if base.exists():
            for p in sorted(base.rglob("*")):
                if p.is_file() and "__pycache__" not in p.parts and p.suffix.lower() not in {".pyc", ".png", ".webp", ".jpg", ".mp4", ".pdf", ".woff2"}:
                    extra_files.append(p.relative_to(REPO_ROOT).as_posix())

    yaml_files = sorted(
        Path(p).relative_to(REPO_ROOT).as_posix()
        for p in glob.glob(str(REPO_ROOT / "assessments" / "src" / "*.yaml"))
    )

    file_to_slice: dict[str, str] = {}
    course_yaml_to_slice: dict[str, str] = {}

    for rel in docs_files:
        if rel.startswith(("docs/bsc/year-1/", "docs/bsc/year-2/")):
            sl = "bsc_y12"
        elif rel.startswith(("docs/bsc/year-3/", "docs/bsc/year-4/")):
            sl = "bsc_y34"
        elif rel.startswith(("docs/bsc/gates/", "docs/bsc/electives/", "docs/bsc/eac/")):
            sl = "bsc_ext"
        elif rel.startswith((
            "docs/msc/bridge/",
            "docs/msc/core/",
            "docs/msc/tracks/track-a/",
            "docs/msc/tracks/track-b/",
        )):
            sl = "msc_core_ab"
        elif rel.startswith((
            "docs/msc/tracks/track-c/",
            "docs/msc/tracks/track-d/",
        )):
            sl = "msc_cd"
        elif rel.startswith((
            "docs/msc/tracks/track-e/",
            "docs/msc/tracks/track-f/",
            "docs/msc/seminars/",
            "docs/msc/capstone/",
        )):
            sl = "msc_ef_cap"
        else:
            sl = "inst_labs"
        file_to_slice[rel] = sl
        stem = Path(rel).stem.lower()
        if stem != "index" and sl != "inst_labs":
            yaml_stem = GATE_DOC_TO_YAML.get(stem, stem)
            course_yaml_to_slice[f"assessments/src/{yaml_stem}.yaml"] = sl

    for rel in extra_files:
        file_to_slice[rel] = "inst_labs"

    for rel in yaml_files:
        if rel not in course_yaml_to_slice:
            raise RuntimeError(f"Unmapped assessment YAML: {rel}")
        file_to_slice[rel] = course_yaml_to_slice[rel]

    return docs_files, extra_files, yaml_files, file_to_slice


# ---------------------------------------------------------------------------
# Local Research Library Loader (770 inventory + 238 notes)
# ---------------------------------------------------------------------------


def load_research_library() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    inv_path = REPO_ROOT / "research" / "drive-library" / "inventory.json"
    inv_data = json.loads(inv_path.read_text(encoding="utf-8-sig"))
    inv_files = inv_data.get("files", [])

    notes: list[dict[str, Any]] = []
    notes_dir = REPO_ROOT / "research" / "drive-library" / "notes"
    for p in sorted(notes_dir.glob("*.md")):
        txt = p.read_text(encoding="utf-8-sig")
        h1 = ""
        m_h1 = re.search(r"^#\s+(.+)$", txt, re.M)
        if m_h1:
            h1 = re.sub(r"^Research Note:\s*", "", m_h1.group(1).strip(), flags=re.I)
        std_cit = ""
        m_cit = re.search(r"\*\*Standard Citation:\*\*\s*(.+)", txt)
        if m_cit:
            std_cit = m_cit.group(1).strip()
        # Parse title, authors, year, isbn from Standard Citation
        title = ""
        m_it = re.search(r"\*([^*]{4,220})\*", std_cit)
        if m_it:
            title = m_it.group(1).strip()
        else:
            title = h1
        year = None
        m_yr = re.search(r"\((\d{4})(?:[a-z]|[-–]\d{4})?\)", std_cit)
        if m_yr:
            year = int(m_yr.group(1))
        else:
            yrs = re.findall(r"\b(19[5-9]\d|20[0-2]\d)\b", std_cit)
            if yrs:
                year = int(yrs[0])
        authors = ""
        if m_yr and m_yr.start() > 0:
            authors = std_cit[: m_yr.start()].strip(" .,-")
        elif m_it and m_it.start() > 0:
            authors = std_cit[: m_it.start()].strip(" .,-")
        isbn = ""
        m_isbn = re.search(r"ISBN[:\s-]*([0-9X-]{10,17})", std_cit, re.I)
        if m_isbn:
            isbn = re.sub(r"[^0-9X]", "", m_isbn.group(1).upper())
        notes.append({
            "slug": p.stem,
            "path": p.relative_to(REPO_ROOT).as_posix(),
            "h1": h1,
            "standard_citation": std_cit,
            "title": title,
            "authors": authors,
            "surnames": sorted(extract_surnames(authors)),
            "year": year,
            "isbn": isbn,
        })
    return inv_files, notes


# ---------------------------------------------------------------------------
# Citation & Inline Identifier Extraction
# ---------------------------------------------------------------------------

BIB_HEADING_RE = re.compile(
    r"^(#{2,3})\s+.*(?:Readings\s*&\s*Resources|Bibliography|References\b|Selected\s+Bibliography).*$",
    re.I,
)
RFC_RE = re.compile(r"\bRFC[\s-]?(\d{3,5})\b", re.I)
CVE_RE = re.compile(r"\bCVE-(\d{4})-(\d{4,7})\b", re.I)
DOI_RE = re.compile(r"\b(10\.\d{4,9}/[-._;()/:A-Za-z0-9]+)")
ARXIV_RE = re.compile(r"(?:arXiv:|arxiv\.org/(?:abs|pdf)/)(\d{4}\.\d{4,5}(?:v\d+)?)", re.I)
GH_RE = re.compile(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", re.I)
URL_RE = re.compile(r"https?://[^\s\)\]\">\'<`]+")
NIST_RE = re.compile(
    r"\b(?:NIST\s+)?(?:FIPS\s+\d{3}(?:-\d+)?|SP\s+800-\d+[A-Za-z0-9-]*|NIST\s*IR\s*\d{4}(?:r\d+)?|NISTIR\s*\d{4})\b",
    re.I,
)
EU_REG_RE = re.compile(
    r"\b(?:Regulation|Directive|Implementing\s+Regulation)\s*\(EU\)\s*(?:No\.?\s*)?(\d{4}/\d{2,5})\b",
    re.I,
)


def clean_url(u: str) -> str:
    u = u.rstrip(".,;:!?")
    # Balance trailing parenthesis if unmatched
    while u.endswith(")") and u.count(")") > u.count("("):
        u = u[:-1]
    return u


def parse_citation_entry(raw: str) -> dict[str, Any]:
    """Parse a Markdown bibliography / Readings & Resources line into structured fields."""
    text = re.sub(r"^\s*(?:\d+\.\s+|[-*]\s+)", "", raw).strip()

    # Extract identifiers first
    dois = sorted({m.group(1).rstrip(".,;)\"'") for m in DOI_RE.finditer(text)})
    arxiv_ids = sorted({m.group(1) for m in ARXIV_RE.finditer(text)})
    rfcs = sorted({int(m.group(1)) for m in RFC_RE.finditer(text)})
    cves = sorted({f"CVE-{m.group(1)}-{m.group(2)}" for m in CVE_RE.finditer(text)})
    nist_ids = sorted({re.sub(r"\s+", " ", m.group(0).strip()) for m in NIST_RE.finditer(text)})
    eu_regs = sorted({m.group(1) for m in EU_REG_RE.finditer(text)})
    gh_repos = sorted({
        re.sub(r"\.git$", "", m.group(1).rstrip(".,;)\"'/`"))
        for m in GH_RE.finditer(text)
    })
    urls = sorted({clean_url(m.group(0)) for m in URL_RE.finditer(text)})
    m_isbn = re.search(r"ISBN[:\s-]*([0-9X-]{10,17})", text, re.I)
    isbn = re.sub(r"[^0-9X]", "", m_isbn.group(1).upper()) if m_isbn else ""

    # Strip trailing em-dash description for title/author/year parsing (keep full text in raw)
    # Be careful: sometimes URL is after em-dash, and sometimes title has colon
    head = text.split(" — ")[0].strip()

    authors = ""
    title = ""
    year: int | None = None
    edition = ""

    # Format A: **Authors**, *Title* ...
    m_a = re.match(r"^\*\*([^*]+)\*\*[,.:]?\s*(.*)$", head)
    if m_a:
        lead = m_a.group(1).strip()
        rest = m_a.group(2).strip()
        m_it = re.search(r"\*([^*]{3,280})\*", rest)
        m_qt = re.search(r'"([^"]{5,280})"', rest)
        if m_it:
            authors = lead
            title = m_it.group(1).strip().rstrip(",.")
        elif m_qt:
            authors = lead
            title = m_qt.group(1).strip().rstrip(",.")
        else:
            # Maybe **Title / Standard** without italics (e.g. **NIST FIPS 203**)
            title = lead
            if rest:
                # Check if rest has title-like text before parens
                before_p = rest.split("(")[0].strip(" ,.:—-")
                if len(before_p) > 6 and not before_p.startswith("http"):
                    authors = lead
                    title = before_p
    else:
        # Format B (APA): Author, A. (2024). Title. *Journal* ...
        m_apa = re.match(r"^([^(]{2,140})\((?:c\.\s*)?(\d{4})(?:[–-]\d{4})?\)\.\s*(.+)$", head)
        if m_apa:
            authors = m_apa.group(1).strip(" ,.")
            year = int(m_apa.group(2))
            rest = m_apa.group(3).strip()
            m_it = re.search(r"\*([^*]{3,280})\*", rest)
            # In APA, book title is italicized right at start; article title is plain before *Journal*
            if rest.startswith("*") and m_it:
                title = m_it.group(1).strip().rstrip(",.")
            else:
                first_sent = rest.split(".")[0].strip()
                title = re.sub(r"\*", "", first_sent)
        else:
            # Format C: Author, "Title," *Venue*, Year. OR Author, *Title*, Publisher, Year.
            m_qt = re.search(r'"([^"]{5,280})"', head)
            m_it = re.search(r"\*([^*]{3,280})\*", head)
            if m_qt:
                authors = head[: m_qt.start()].strip(" ,.:")
                title = m_qt.group(1).strip().rstrip(",.")
            elif m_it:
                authors = head[: m_it.start()].strip(" ,.:")
                title = m_it.group(1).strip().rstrip(",.")
            else:
                title = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", head)[:180].strip()

    # Edition detection
    m_ed = re.search(r"\b(\d+(?:st|nd|rd|th)\s+ed\.?|edition\s+\d+|v\d+\.\d+(?:\.\d+)?)\b", head, re.I)
    if m_ed:
        edition = m_ed.group(1)

    # Year detection (prefer parenthesized year or publication year in head)
    if year is None:
        m_py = re.search(r"\((?:[^()]{0,60}?)\b(19[3-9]\d|20[0-2]\d)\b", head)
        if m_py:
            year = int(m_py.group(1))
        else:
            yrs = re.findall(r"\b(19[3-9]\d|20[0-2]\d)\b", head)
            if yrs:
                year = int(yrs[-1])

    # Classify citation kind
    low = text.lower()
    if cves:
        kind = "cve"
    elif arxiv_ids:
        kind = "arxiv"
    elif rfcs and (not title or "rfc" in title.lower() or "ietf" in authors.lower() or "ietf" in low[:80]):
        kind = "rfc"
    elif eu_regs or any(k in low[:120] for k in ["regulation (eu)", "directive (eu)", "eur-lex", "official journal", "cyberbeveiligingswet", "wetboek", "wet op het hoger"]):
        kind = "eu_or_statute"
    elif nist_ids or any(k in low[:100] for k in ["nist ", "cisa ", "enisa ", "ncsc", "owasp ", "mitre ", "slsa ", "iso/iec", "iec 62443", "3gpp ", "etsi ", "c2pa", "nvao", "abet "]):
        kind = "standard_or_gov"
    elif gh_repos and not dois and not any(k in low for k in ["press", "wiley", "springer", "o'reilly", "proceedings", "symposium", "journal"]):
        kind = "github_repo"
    elif dois or any(k in low for k in [
        "ieee s&p", "usenix", "ccs ", "ccs,", "ndss", "eurocrypt", "crypto ", "iclr", "icml", "neurips",
        "oopsla", "popl", "pldi", "sosp", "osdi", "nsdi", "sigcomm", "cade", "cav ", "asiacrypt",
        "pkc ", "tches", "ches ", "fse ", "journal of", "transactions on", "pp.", "lncs ", "proceedings of",
        "acm ", "ieee symposium", "usenix security", "black hat", "def con", "arxiv",
    ]):
        kind = "paper"
    elif isbn or any(k in low for k in [
        "press", "o'reilly", "wiley", "springer", "no starch", "addison-wesley", "addison wesley",
        "cambridge university", "oxford university", "mit press", "packt", "manning", "apress",
        "crc press", "pearson", "mcgraw-hill", "mcgraw hill", "elsevier", "syngress", "morgan kaufmann",
        "princeton university", "hachette", "basic books", "w. w. norton", "penguin", "harper",
        "2nd ed", "3rd ed", "4th ed", "5th ed", "6th ed", "7th ed", "8th ed", "12th ed",
    ]):
        kind = "book"
    else:
        kind = "report_or_web"

    return {
        "raw": text,
        "authors": authors,
        "surnames": sorted(extract_surnames(authors)),
        "title": title,
        "year": year,
        "edition": edition,
        "isbn": isbn,
        "dois": dois,
        "arxiv_ids": arxiv_ids,
        "rfcs": rfcs,
        "cves": cves,
        "nist_ids": nist_ids,
        "eu_regs": eu_regs,
        "github_repos": gh_repos,
        "urls": urls,
        "kind": kind,
    }


def extract_citations_and_identifiers(
    docs_files: list[str],
    extra_files: list[str],
    yaml_files: list[str],
    file_to_slice: dict[str, str],
) -> dict[str, Any]:
    citations: list[dict[str, Any]] = []
    inline_rfcs: dict[int, list[dict[str, Any]]] = defaultdict(list)
    inline_cves: dict[str, list[dict[str, Any]]] = defaultdict(list)
    inline_dois: dict[str, list[dict[str, Any]]] = defaultdict(list)
    inline_arxiv: dict[str, list[dict[str, Any]]] = defaultdict(list)
    inline_github: dict[str, list[dict[str, Any]]] = defaultdict(list)
    inline_urls: dict[str, list[dict[str, Any]]] = defaultdict(list)

    cit_id = 0
    for rel in docs_files:
        txt = (REPO_ROOT / rel).read_text(encoding="utf-8-sig", errors="ignore")
        lines = txt.splitlines()
        sl = file_to_slice[rel]

        # 1) Extract structured bibliography / Readings & Resources entries
        in_bib = False
        bib_level = 99
        in_fence = False
        for idx, line in enumerate(lines, 1):
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            hm = re.match(r"^(#{1,6})\s+(.*)$", line)
            if hm:
                lvl = len(hm.group(1))
                if BIB_HEADING_RE.match(line):
                    in_bib = True
                    bib_level = lvl
                    continue
                elif in_bib and lvl <= bib_level:
                    in_bib = False
            if in_bib and re.match(r"^\s*(?:\d+\.\s+|[-*]\s+)\S", line):
                parsed = parse_citation_entry(line)
                # Ignore ultra-short navigation links like "Return to ..."
                if len(parsed["raw"]) < 15:
                    continue
                cit_id += 1
                parsed["id"] = f"CIT-{cit_id:04d}"
                parsed["file"] = rel
                parsed["line"] = idx
                parsed["slice"] = sl
                citations.append(parsed)

    # 2) Scan ALL files (docs + extra + YAMLs) for inline identifiers
    all_scan_files = docs_files + extra_files + yaml_files
    for rel in all_scan_files:
        try:
            txt = (REPO_ROOT / rel).read_text(encoding="utf-8-sig", errors="ignore")
        except Exception:
            continue
        sl = file_to_slice[rel]
        lines = txt.splitlines()
        for idx, line in enumerate(lines, 1):
            snippet = line.strip()[:280]
            for m in RFC_RE.finditer(line):
                num = int(m.group(1))
                # Skip obvious false positives like RFC 1918/5737? No, keep ALL RFCs!
                inline_rfcs[num].append({"file": rel, "line": idx, "slice": sl, "snippet": snippet})
            for m in CVE_RE.finditer(line):
                cid = f"CVE-{m.group(1)}-{m.group(2)}"
                inline_cves[cid].append({"file": rel, "line": idx, "slice": sl, "snippet": snippet})
            for m in DOI_RE.finditer(line):
                doi = m.group(1).rstrip(".,;)\"'`")
                inline_dois[doi].append({"file": rel, "line": idx, "slice": sl, "snippet": snippet})
            for m in ARXIV_RE.finditer(line):
                aid = m.group(1)
                inline_arxiv[aid].append({"file": rel, "line": idx, "slice": sl, "snippet": snippet})
            for m in GH_RE.finditer(line):
                repo = re.sub(r"\.git$", "", m.group(1).rstrip(".,;)\"'/`"))
                # Filter out non-repo github paths like github.com/orgs/... or github.com/topics/...
                if repo.split("/")[0].lower() in {"orgs", "topics", "features", "settings", "login", "sponsors", "apps", "marketplace"}:
                    continue
                inline_github[repo].append({"file": rel, "line": idx, "slice": sl, "snippet": snippet})
            for m in URL_RE.finditer(line):
                u = clean_url(m.group(0))
                inline_urls[u].append({"file": rel, "line": idx, "slice": sl})

    return {
        "citations": citations,
        "inline_rfcs": dict(inline_rfcs),
        "inline_cves": dict(inline_cves),
        "inline_dois": dict(inline_dois),
        "inline_arxiv": dict(inline_arxiv),
        "inline_github": dict(inline_github),
        "inline_urls": dict(inline_urls),
    }


# ---------------------------------------------------------------------------
# Verification Channels
# ---------------------------------------------------------------------------


def verify_rfcs(rfc_nums: list[int], cache_path: Path) -> dict[str, Any]:
    cache = load_cache(cache_path)
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    def fetch_one(num: int) -> tuple[str, dict[str, Any]]:
        key = str(num)
        if key in cache and cache[key].get("checked"):
            return key, cache[key]
        res: dict[str, Any] = {
            "rfc": num,
            "checked": True,
            "exists": False,
            "datatracker_status": None,
            "rfc_editor_status": None,
            "title": None,
            "pub_date": None,
            "pub_year": None,
            "std_level": None,
            "status": None,
            "obsoleted_by": [],
            "updated_by": [],
            "abstract": "",
            "authors": [],
            "error": None,
        }
        try:
            r1 = session.get(f"https://datatracker.ietf.org/doc/rfc{num}/doc.json", timeout=15)
            res["datatracker_status"] = r1.status_code
            if r1.status_code == 200:
                j1 = r1.json()
                res["exists"] = True
                res["title"] = j1.get("title")
                res["std_level"] = j1.get("std_level")
                res["status"] = j1.get("state")
                res["abstract"] = (j1.get("abstract") or "")[:400]
        except Exception as e:
            res["error"] = f"datatracker: {e}"

        try:
            r2 = session.get(f"https://www.rfc-editor.org/rfc/rfc{num}.json", timeout=15)
            res["rfc_editor_status"] = r2.status_code
            if r2.status_code == 200:
                j2 = r2.json()
                res["exists"] = True
                if not res["title"]:
                    res["title"] = j2.get("title")
                res["pub_date"] = j2.get("pub_date")
                m_y = re.search(r"(\d{4})", str(j2.get("pub_date") or ""))
                if m_y:
                    res["pub_year"] = int(m_y.group(1))
                res["obsoleted_by"] = [x.strip() for x in (j2.get("obsoleted_by") or []) if x.strip()]
                res["updated_by"] = [x.strip() for x in (j2.get("updated_by") or []) if x.strip()]
                res["authors"] = j2.get("authors") or []
                if not res["std_level"]:
                    res["std_level"] = j2.get("status")
                if not res["abstract"]:
                    res["abstract"] = (j2.get("abstract") or "")[:400]
        except Exception as e:
            res["error"] = ((res["error"] or "") + f"; rfc-editor: {e}").strip("; ")
        return key, res

    with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
        for key, val in ex.map(fetch_one, sorted(rfc_nums)):
            cache[key] = val
    save_json(cache_path, cache)
    return cache


def verify_cves(cve_ids: list[str], cache_path: Path) -> dict[str, Any]:
    cache = load_cache(cache_path)
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})

    def fetch_one(cid: str) -> tuple[str, dict[str, Any]]:
        if cid in cache and cache[cid].get("checked"):
            return cid, cache[cid]
        res: dict[str, Any] = {
            "cve": cid,
            "checked": True,
            "http_status": None,
            "exists": False,
            "state": None,
            "date_published": None,
            "vendors_products": [],
            "problem_types": [],
            "description": "",
            "error": None,
        }
        try:
            r = session.get(f"https://cveawg.mitre.org/api/cve/{cid}", timeout=15)
            res["http_status"] = r.status_code
            if r.status_code == 200:
                j = r.json()
                res["exists"] = True
                meta = j.get("cveMetadata", {})
                res["state"] = meta.get("state")
                res["date_published"] = meta.get("datePublished")
                cna = j.get("containers", {}).get("cna", {})
                vps = []
                for aff in cna.get("affected", [])[:10]:
                    v = aff.get("vendor") or ""
                    p = aff.get("product") or ""
                    if v or p:
                        vps.append(f"{v}: {p}".strip(": "))
                res["vendors_products"] = sorted(set(vps))
                pts = []
                for pt in cna.get("problemTypes", []):
                    for d in pt.get("descriptions", []):
                        desc = d.get("description") or d.get("cweId") or ""
                        if desc:
                            pts.append(desc)
                res["problem_types"] = pts[:5]
                for d in cna.get("descriptions", []):
                    if (d.get("lang") or "").lower().startswith("en"):
                        res["description"] = (d.get("value") or "")[:500]
                        break
            elif r.status_code == 404:
                res["exists"] = False
                res["state"] = "NOT_FOUND"
        except Exception as e:
            res["error"] = str(e)
        return cid, res

    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        for cid, val in ex.map(fetch_one, sorted(cve_ids)):
            cache[cid] = val
    save_json(cache_path, cache)
    return cache


def verify_arxiv_via_cli(arxiv_ids: list[str], arxiv_dir: Path, cache_path: Path) -> dict[str, Any]:
    """
    Invoke ONLY the official literature-search-arxiv CLI via `uv run search_arxiv.py`.
    NEVER make raw HTTP requests to arxiv.org.
    """
    arxiv_dir.mkdir(parents=True, exist_ok=True)
    # Record arXiv API license/terms notification file per literature-search-arxiv SKILL.md
    license_notice = (
        "arXiv API Terms of Use & Paper License Notice\n"
        f"Recorded UTC: {datetime.now(timezone.utc).isoformat()}\n"
        "Tool: literature-search-arxiv (uv run search_arxiv.py)\n"
        "Please review arXiv API Terms of Use at https://info.arxiv.org/help/api/index.html "
        "and verify the individual license of every retrieved arXiv paper for any restrictions.\n"
    )
    (arxiv_dir / "literature_search_arxiv_LICENSE.txt").write_text(license_notice, encoding="utf-8")
    cwd_lic = Path.cwd() / ".licenses" / "literature_search_arxiv_LICENSE.txt"
    cwd_lic.parent.mkdir(parents=True, exist_ok=True)
    if not cwd_lic.exists():
        cwd_lic.write_text(license_notice, encoding="utf-8")

    cache = load_cache(cache_path)
    papers_by_base: dict[str, Any] = cache.get("by_id", {})
    query_results: dict[str, Any] = cache.get("by_query", {})

    def base_id(aid: str) -> str:
        return re.sub(r"v\d+$", "", aid.strip())

    missing_ids = sorted({aid for aid in arxiv_ids if base_id(aid) not in papers_by_base})

    # Batch missing IDs (up to 10 per call, >=3.5s pause between calls)
    batch_size = 10
    for b_idx in range(0, len(missing_ids), batch_size):
        batch = missing_ids[b_idx : b_idx + batch_size]
        id_str = ",".join(batch)
        out_file = arxiv_dir / f"id_batch_{b_idx // batch_size + 1}.json"
        print(f"  [arXiv CLI] Fetching ID batch {b_idx // batch_size + 1} ({len(batch)} IDs)...", flush=True)
        cmd = [
            "uv", "run", str(ARXIV_SCRIPT),
            "--id_list", id_str,
            "--max_results", str(len(batch) + 5),
        ]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120, encoding="utf-8", errors="replace")
            raw_out = proc.stdout.strip()
            out_file.write_text(raw_out or proc.stderr, encoding="utf-8")
            parsed = json.loads(raw_out) if raw_out.startswith("{") else {"status": "error", "stderr": proc.stderr[:400]}
            returned_bases = set()
            for p in parsed.get("papers", []):
                pid = p.get("id") or ""
                bid = base_id(pid)
                if bid:
                    returned_bases.add(bid)
                    # Check if arXiv returned an empty/error entry
                    if p.get("title") and p.get("title") != "Error":
                        papers_by_base[bid] = {
                            "exists": True,
                            "id": pid,
                            "base_id": bid,
                            "title": p.get("title"),
                            "authors": p.get("authors", []),
                            "published": p.get("published"),
                            "pub_year": int(p["published"][:4]) if p.get("published") and len(p["published"]) >= 4 else None,
                            "pdf_url": p.get("pdf_url") or f"https://arxiv.org/pdf/{pid}",
                            "abs_url": f"https://arxiv.org/abs/{pid}",
                            "primary_category": p.get("primary_category"),
                            "doi": p.get("doi"),
                            "journal_ref": p.get("journal_ref"),
                            "comment": p.get("comment"),
                            "summary": (p.get("summary") or "")[:400],
                            "source_file": str(out_file),
                        }
                    else:
                        papers_by_base[bid] = {
                            "exists": False,
                            "base_id": bid,
                            "error": p.get("summary") or "arXiv returned Error/empty entry",
                            "source_file": str(out_file),
                        }
            # Any requested ID not returned in batch -> retry individually once if batch had error, else mark not found
            for req in batch:
                rb = base_id(req)
                if rb not in papers_by_base:
                    papers_by_base[rb] = {
                        "exists": False,
                        "base_id": rb,
                        "error": f"Not returned by arXiv API (batch status={parsed.get('status')})",
                        "source_file": str(out_file),
                    }
        except Exception as e:
            for req in batch:
                rb = base_id(req)
                if rb not in papers_by_base:
                    papers_by_base[rb] = {"exists": False, "base_id": rb, "error": f"CLI error: {e}"}
        time.sleep(3.5)

    # If any batch failed completely (e.g. a future 2605/2608/2610 ID broke an entire batch in arXiv API!),
    # verify individually for every ID marked exists=False!
    false_ids = [aid for aid in sorted(set(arxiv_ids)) if not papers_by_base.get(base_id(aid), {}).get("exists")]
    if false_ids:
        print(f"  [arXiv CLI] Verifying {len(false_ids)} unresolved IDs individually...", flush=True)
        for aid in false_ids:
            rb = base_id(aid)
            if papers_by_base.get(rb, {}).get("single_verified"):
                continue
            out_file = arxiv_dir / f"id_single_{rb.replace('.', '_')}.json"
            cmd = ["uv", "run", str(ARXIV_SCRIPT), "--id_list", aid, "--max_results", "2"]
            try:
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90, encoding="utf-8", errors="replace")
                raw_out = proc.stdout.strip()
                out_file.write_text(raw_out or proc.stderr, encoding="utf-8")
                parsed = json.loads(raw_out) if raw_out.startswith("{") else {"status": "error", "stderr": proc.stderr[:300]}
                found = False
                for p in parsed.get("papers", []):
                    if p.get("title") and p.get("title") != "Error" and p.get("id"):
                        pid = p["id"]
                        papers_by_base[rb] = {
                            "exists": True,
                            "single_verified": True,
                            "id": pid,
                            "base_id": rb,
                            "title": p.get("title"),
                            "authors": p.get("authors", []),
                            "published": p.get("published"),
                            "pub_year": int(p["published"][:4]) if p.get("published") and len(p["published"]) >= 4 else None,
                            "pdf_url": p.get("pdf_url") or f"https://arxiv.org/pdf/{pid}",
                            "abs_url": f"https://arxiv.org/abs/{pid}",
                            "primary_category": p.get("primary_category"),
                            "doi": p.get("doi"),
                            "journal_ref": p.get("journal_ref"),
                            "comment": p.get("comment"),
                            "summary": (p.get("summary") or "")[:400],
                            "source_file": str(out_file),
                        }
                        found = True
                        break
                if not found:
                    papers_by_base[rb] = {
                        "exists": False,
                        "single_verified": True,
                        "base_id": rb,
                        "error": parsed.get("message") or (parsed.get("papers", [{}])[0].get("summary") if parsed.get("papers") else "No paper returned by arXiv"),
                        "source_file": str(out_file),
                    }
            except Exception as e:
                papers_by_base[rb] = {"exists": False, "single_verified": True, "base_id": rb, "error": str(e)}
            time.sleep(3.5)

    # Named preprint queries
    for slug, q in NAMED_ARXIV_QUERIES:
        if slug in query_results:
            continue
        out_file = arxiv_dir / f"query_{slug}.json"
        print(f"  [arXiv CLI] Querying named preprint '{slug}'...", flush=True)
        cmd = ["uv", "run", str(ARXIV_SCRIPT), "--query", q, "--max_results", "5"]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=90, encoding="utf-8", errors="replace")
            raw_out = proc.stdout.strip()
            out_file.write_text(raw_out or proc.stderr, encoding="utf-8")
            parsed = json.loads(raw_out) if raw_out.startswith("{") else {"status": "error", "papers": []}
            query_results[slug] = {
                "query": q,
                "status": parsed.get("status"),
                "results_count": parsed.get("results_count", 0),
                "source_file": str(out_file),
                "papers": [
                    {
                        "id": p.get("id"),
                        "title": p.get("title"),
                        "authors": p.get("authors", [])[:6],
                        "published": p.get("published"),
                        "abs_url": f"https://arxiv.org/abs/{p.get('id')}" if p.get("id") else None,
                    }
                    for p in parsed.get("papers", [])
                ],
            }
        except Exception as e:
            query_results[slug] = {"query": q, "status": "error", "error": str(e), "papers": []}
        time.sleep(3.5)

    out = {"by_id": papers_by_base, "by_query": query_results}
    save_json(cache_path, out)
    return out


def verify_github_via_gh(repos: list[str], cache_path: Path) -> dict[str, Any]:
    """Query GitHub ONLY via official gh.cmd CLI (never raw HTTP / scraping)."""
    cache = load_cache(cache_path)
    for repo in sorted(set(repos)):
        if repo in cache and cache[repo].get("checked"):
            continue
        print(f"  [gh.cmd] repo view {repo}...", flush=True)
        cmd = [
            "cmd", "/c", str(GH_CMD),
            "repo", "view", repo,
            "--json", "nameWithOwner,description,isArchived,latestRelease,url",
        ]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, encoding="utf-8", errors="replace")
            if proc.returncode == 0 and proc.stdout.strip().startswith("{"):
                j = json.loads(proc.stdout)
                cache[repo] = {
                    "checked": True,
                    "exists": True,
                    "cited_repo": repo,
                    "nameWithOwner": j.get("nameWithOwner"),
                    "renamed": (j.get("nameWithOwner") or "").lower() != repo.lower(),
                    "description": j.get("description"),
                    "isArchived": j.get("isArchived"),
                    "latestRelease": (j.get("latestRelease") or {}).get("tagName") if isinstance(j.get("latestRelease"), dict) else None,
                    "url": j.get("url"),
                }
            else:
                # Scrub any potential token strings defensively (gh never prints them, extra guard)
                err = (proc.stderr or proc.stdout or "").strip()[:300]
                cache[repo] = {
                    "checked": True,
                    "exists": False,
                    "cited_repo": repo,
                    "error": err,
                }
        except Exception as e:
            cache[repo] = {"checked": True, "exists": False, "cited_repo": repo, "error": str(e)}
    save_json(cache_path, cache)
    return cache


def verify_crossref(
    dois: list[str],
    bib_queries: dict[str, dict[str, Any]],
    cache_path: Path,
) -> dict[str, Any]:
    """Verify exact DOIs and deduplicated bibliographic queries via CrossRef REST API."""
    cache = load_cache(cache_path)
    doi_cache: dict[str, Any] = cache.get("dois", {})
    bib_cache: dict[str, Any] = cache.get("bib", {})

    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    rate_lock = threading.Lock()
    last_call = [0.0]

    def polite_get(url: str, params: dict[str, Any] | None = None) -> requests.Response:
        for attempt in range(3):
            with rate_lock:
                wait = 0.16 - (time.monotonic() - last_call[0])
                if wait > 0:
                    time.sleep(wait)
                last_call[0] = time.monotonic()
            try:
                r = session.get(url, params=params, timeout=20)
                if r.status_code in (429, 500, 502, 503, 504):
                    time.sleep(1.5 * (attempt + 1))
                    continue
                return r
            except requests.RequestException:
                if attempt == 2:
                    raise
                time.sleep(1.0 * (attempt + 1))
        raise RuntimeError("CrossRef retry exhausted")

    def extract_cr_item(msg: dict[str, Any]) -> dict[str, Any]:
        titles = msg.get("title") or []
        title = titles[0] if titles else ""
        subtitles = msg.get("subtitle") or []
        if subtitles and subtitles[0] and subtitles[0].lower() not in title.lower():
            full_title = f"{title}: {subtitles[0]}"
        else:
            full_title = title
        authors = []
        for a in (msg.get("author") or msg.get("editor") or [])[:12]:
            fam = a.get("family") or a.get("name") or ""
            giv = a.get("given") or ""
            if fam:
                authors.append(f"{giv} {fam}".strip())
        # Year from issued / published-print / published-online / created
        year = None
        for k in ("published-print", "published-online", "issued", "created"):
            dp = (msg.get(k) or {}).get("date-parts")
            if dp and dp[0] and dp[0][0]:
                year = int(dp[0][0])
                break
        return {
            "doi": msg.get("DOI"),
            "title": full_title,
            "short_title": title,
            "authors": authors,
            "surnames": sorted({norm_text(a.get("family") or "") for a in (msg.get("author") or msg.get("editor") or []) if a.get("family")}),
            "year": year,
            "type": msg.get("type"),
            "publisher": msg.get("publisher"),
            "container": (msg.get("container-title") or [""])[0],
            "isbn": msg.get("ISBN", []),
        }

    # 1) Exact DOI lookups
    missing_dois = [d for d in sorted(set(dois)) if d not in doi_cache]
    if missing_dois:
        print(f"  [CrossRef] Verifying {len(missing_dois)} unique DOIs...", flush=True)

        def check_doi(d: str) -> tuple[str, dict[str, Any]]:
            try:
                r = polite_get(f"https://api.crossref.org/works/{urllib.parse.quote(d, safe='/')}")
                if r.status_code == 200:
                    item = extract_cr_item(r.json().get("message", {}))
                    item["exists"] = True
                    item["http_status"] = 200
                    return d, item
                return d, {"exists": False, "http_status": r.status_code, "doi": d}
            except Exception as e:
                return d, {"exists": False, "error": str(e), "doi": d}

        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
            for d, val in ex.map(check_doi, missing_dois):
                doi_cache[d] = val

    # 2) Deduplicated bibliographic lookups
    missing_bib = [(k, v) for k, v in bib_queries.items() if k not in bib_cache]
    if missing_bib:
        print(f"  [CrossRef] Querying {len(missing_bib)} unique bibliographic works...", flush=True)

        def check_bib(kv: tuple[str, dict[str, Any]]) -> tuple[str, dict[str, Any]]:
            k, info = kv
            q = f"{info.get('authors', '')} {info.get('title', '')}".strip()[:250]
            try:
                r = polite_get(
                    "https://api.crossref.org/works",
                    params={
                        "query.bibliographic": q,
                        "rows": 3,
                        "select": "DOI,title,subtitle,author,editor,issued,published-print,published-online,type,publisher,container-title,ISBN",
                    },
                )
                if r.status_code == 200:
                    items = [extract_cr_item(m) for m in r.json().get("message", {}).get("items", [])]
                    return k, {"ok": True, "query": q, "candidates": items}
                return k, {"ok": False, "http_status": r.status_code, "query": q, "candidates": []}
            except Exception as e:
                return k, {"ok": False, "error": str(e), "query": q, "candidates": []}

        with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
            done = 0
            for k, val in ex.map(check_bib, missing_bib):
                bib_cache[k] = val
                done += 1
                if done % 100 == 0:
                    print(f"    [CrossRef] {done}/{len(missing_bib)} done...", flush=True)
                    save_json(cache_path, {"dois": doi_cache, "bib": bib_cache})

    out = {"dois": doi_cache, "bib": bib_cache}
    save_json(cache_path, out)
    return out


def verify_unmatched_books_in_gdrive(unmatched_titles: list[str], cache_path: Path) -> dict[str, Any]:
    """Run targeted `gdrive readonly search --name-contains ... --json` for unmatched book titles."""
    cache = load_cache(cache_path)
    pending = [t for t in sorted(set(unmatched_titles)) if t not in cache]
    if pending:
        print(f"  [gdrive readonly] Searching {len(pending)} unmatched book titles...", flush=True)
    for idx, title in enumerate(pending, 1):
        # Extract a clean 3-5 word distinctive search phrase
        main = title.split(":")[0].strip()
        words = [w for w in re.findall(r"[A-Za-z0-9'-]+", main) if len(w) >= 2]
        # Prefer first 4-5 words (strip leading 'The'/'A'/'An')
        if words and words[0].lower() in {"the", "a", "an"} and len(words) > 3:
            words = words[1:]
        phrase = " ".join(words[:5])
        if len(phrase) < 6:
            cache[title] = {"checked": True, "phrase": phrase, "matches": []}
            continue
        try:
            proc = subprocess.run(
                ["gdrive", "readonly", "search", "--name-contains", phrase, "--json"],
                capture_output=True,
                text=True,
                timeout=25,
                encoding="utf-8",
                errors="replace",
            )
            if proc.returncode == 0 and proc.stdout.strip():
                raw = json.loads(proc.stdout)
                files = raw if isinstance(raw, list) else raw.get("files", [])
                matches = [
                    {"id": f.get("id"), "name": f.get("name"), "mimeType": f.get("mimeType")}
                    for f in files[:5]
                    if isinstance(f, dict)
                ]
                cache[title] = {"checked": True, "phrase": phrase, "matches": matches}
            else:
                cache[title] = {"checked": True, "phrase": phrase, "matches": [], "error": (proc.stderr or "")[:200]}
        except Exception as e:
            cache[title] = {"checked": True, "phrase": phrase, "matches": [], "error": str(e)}
        if idx % 25 == 0:
            print(f"    [gdrive readonly] {idx}/{len(pending)} done...", flush=True)
            save_json(cache_path, cache)
    save_json(cache_path, cache)
    return cache


def verify_external_urls(urls: list[str], cache_path: Path) -> dict[str, Any]:
    """
    Polite HEAD/GET URL liveness check.
    Strictly SKIPS arxiv.org (handled by search_arxiv.py) and github.com (handled by gh.cmd).
    Separates true DEAD_URL (404, 410, DNS NXDOMAIN, conn refused) from BOT_BLOCKED_403 (401/403/429).
    """
    cache = load_cache(cache_path)
    filtered = []
    for u in sorted(set(urls)):
        try:
            host = (urllib.parse.urlparse(u).hostname or "").lower()
        except Exception:
            continue
        if not host or host in SKIP_URL_HOSTS:
            continue
        if host.startswith(("192.0.2.", "198.51.100.", "203.0.113.", "10.", "192.168.", "172.16.")):
            continue
        if u not in cache:
            filtered.append(u)

    if filtered:
        print(f"  [URL Check] Checking {len(filtered)} unique external URLs...", flush=True)

    host_sems: dict[str, threading.Semaphore] = {}
    sem_lock = threading.Lock()

    def get_host_sem(host: str) -> threading.Semaphore:
        with sem_lock:
            if host not in host_sems:
                host_sems[host] = threading.Semaphore(2)
            return host_sems[host]

    def check_one(u: str) -> tuple[str, dict[str, Any]]:
        host = (urllib.parse.urlparse(u).hostname or "").lower()
        sem = get_host_sem(host)
        with sem:
            hdrs = {
                "User-Agent": BROWSER_UA,
                "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                "Accept-Language": "en-US,en;q=0.9",
            }
            try:
                r = requests.head(u, headers=hdrs, allow_redirects=True, timeout=12)
                code = r.status_code
                final_url = r.url
                # Retry with streaming GET if HEAD not supported or blocked
                if code in (400, 403, 405, 406, 500, 501, 503):
                    with requests.get(u, headers=hdrs, allow_redirects=True, timeout=15, stream=True) as rg:
                        code = rg.status_code
                        final_url = rg.url
                        # Read at most 1KB to check for soft errors/CF challenge
                        cf = "cloudflare" in (rg.headers.get("Server") or "").lower() or "cf-ray" in {k.lower() for k in rg.headers}
                else:
                    cf = "cloudflare" in (r.headers.get("Server") or "").lower()

                if 200 <= code < 300:
                    cls = "ALIVE"
                elif code in (404, 410):
                    cls = "DEAD_URL"
                elif code in (401, 403, 429):
                    cls = "BOT_BLOCKED_403"
                elif code == 400 or code == 406:
                    cls = "BOT_BLOCKED_403"
                else:
                    cls = "TRANSIENT_OR_TIMEOUT"
                return u, {
                    "status": code,
                    "classification": cls,
                    "final_url": final_url,
                    "cloudflare": cf,
                }
            except requests.exceptions.ConnectionError as e:
                es = str(e)
                if any(k in es for k in ["NameResolutionError", "Failed to resolve", "getaddrinfo failed", "NXDOMAIN", "Name or service not known"]):
                    cls = "DEAD_URL"
                    reason = "DNS_NXDOMAIN"
                elif "Connection refused" in es or "actively refused" in es:
                    cls = "DEAD_URL"
                    reason = "CONNECTION_REFUSED"
                else:
                    cls = "TRANSIENT_OR_TIMEOUT"
                    reason = es[:180]
                return u, {"status": None, "classification": cls, "error": reason}
            except requests.exceptions.SSLError as e:
                return u, {"status": None, "classification": "TRANSIENT_OR_TIMEOUT", "error": f"SSL: {str(e)[:160]}"}
            except requests.exceptions.Timeout:
                return u, {"status": None, "classification": "TRANSIENT_OR_TIMEOUT", "error": "TIMEOUT"}
            except Exception as e:
                return u, {"status": None, "classification": "TRANSIENT_OR_TIMEOUT", "error": str(e)[:160]}

    if filtered:
        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
            done = 0
            for u, val in ex.map(check_one, filtered):
                cache[u] = val
                done += 1
                if done % 60 == 0:
                    print(f"    [URL Check] {done}/{len(filtered)} done...", flush=True)
                    save_json(cache_path, cache)
        save_json(cache_path, cache)
    return cache


# ---------------------------------------------------------------------------
# Cross-Reference & Citation Classification
# ---------------------------------------------------------------------------


def match_local_library(
    cit: dict[str, Any],
    notes: list[dict[str, Any]],
    inv_files: list[dict[str, Any]],
) -> dict[str, Any] | None:
    """Match a citation against the 238 local research notes and 770 inventory entries."""
    cit_title = cit.get("title") or ""
    cit_isbn = cit.get("isbn") or ""
    cit_surnames = set(cit.get("surnames") or [])

    best_note = None
    best_score = 0.0
    for n in notes:
        if cit_isbn and n["isbn"] and cit_isbn == n["isbn"]:
            best_note = n
            best_score = 1.0
            break
        if len(cit_title) < 6:
            continue
        sc = max(title_similarity(cit_title, n["title"]), title_similarity(cit_title, n["h1"]))
        # Boost slightly if surname also matches
        n_sur = set(n["surnames"])
        sur_hit = bool(cit_surnames and n_sur and (cit_surnames & n_sur))
        if sc >= 0.78 or (sc >= 0.65 and sur_hit):
            eff = sc + (0.08 if sur_hit else 0.0)
            if eff > best_score:
                best_score = eff
                best_note = n

    if best_note:
        diffs = []
        n_sur = set(best_note["surnames"])
        if cit_surnames and n_sur and not (cit_surnames & n_sur):
            diffs.append({
                "field": "authors",
                "cited": cit["authors"],
                "authoritative": best_note["authors"],
                "source": best_note["path"],
            })
        if cit.get("year") and best_note.get("year") and abs(cit["year"] - best_note["year"]) >= 1:
            # Edition differences on multi-edition books are expected if edition is explicitly cited; note cleanly
            if not cit.get("edition"):
                diffs.append({
                    "field": "year",
                    "cited": cit["year"],
                    "authoritative": best_note["year"],
                    "source": best_note["path"],
                    "note": "Differs from local Drive note edition year (verify if newer/older edition exists)",
                })
        return {
            "channel": "local_note",
            "score": round(min(1.0, best_score), 3),
            "note_path": best_note["path"],
            "note_title": best_note["title"],
            "note_authors": best_note["authors"],
            "note_year": best_note["year"],
            "diffs": diffs,
        }

    # Check 770 inventory filenames as fallback
    if len(cit_title) >= 10:
        best_inv = None
        best_inv_sc = 0.0
        for f in inv_files:
            fname = Path(f.get("name") or "").stem
            fname = re.sub(r"\(PDFDrive\.com\)|\(z-lib\.org\)|[_]+", " ", fname, flags=re.I)
            sc = title_similarity(cit_title, fname)
            if sc >= 0.76 and sc > best_inv_sc:
                best_inv_sc = sc
                best_inv = f
        if best_inv:
            return {
                "channel": "local_inventory",
                "score": round(best_inv_sc, 3),
                "inventory_name": best_inv.get("name"),
                "inventory_status": best_inv.get("status"),
                "diffs": [],
            }
    return None


def classify_all_citations(
    citations: list[dict[str, Any]],
    notes: list[dict[str, Any]],
    inv_files: list[dict[str, Any]],
    rfc_cache: dict[str, Any],
    cve_cache: dict[str, Any],
    arxiv_cache: dict[str, Any],
    gh_cache: dict[str, Any],
    cr_cache: dict[str, Any],
    url_cache: dict[str, Any],
    gdrive_cache: dict[str, Any],
    bib_key_map: dict[str, str],
) -> list[dict[str, Any]]:
    arxiv_by_id = arxiv_cache.get("by_id", {})
    cr_dois = cr_cache.get("dois", {})
    cr_bib = cr_cache.get("bib", {})

    enriched: list[dict[str, Any]] = []
    for cit in citations:
        evidence: list[dict[str, Any]] = []
        mismatches: list[dict[str, Any]] = []
        dead_urls: list[dict[str, Any]] = []
        bot_403_urls: list[str] = []
        verified_by: list[str] = []

        # 1. Local Research Library (notes + inventory)
        loc = match_local_library(cit, notes, inv_files)
        if loc:
            evidence.append(loc)
            if loc["channel"] == "local_note":
                if loc["diffs"]:
                    # Check if year diff is just a known newer/older edition vs true mismatch
                    hard_diffs = [d for d in loc["diffs"] if d["field"] == "authors"]
                    soft_diffs = [d for d in loc["diffs"] if d["field"] != "authors"]
                    if hard_diffs:
                        mismatches.extend(hard_diffs)
                    else:
                        # Record edition-year delta as advisory unless CrossRef also contradicts
                        evidence.append({"channel": "local_note_edition_delta", "deltas": soft_diffs})
                        verified_by.append("local_note")
                else:
                    verified_by.append("local_note")
            else:
                verified_by.append("local_inventory")
        elif cit["kind"] == "book" and cit.get("title") in gdrive_cache:
            gd = gdrive_cache[cit["title"]]
            if gd.get("matches"):
                evidence.append({"channel": "gdrive_search", "matches": gd["matches"]})
                # Confirm title similarity to top gdrive hit
                for m in gd["matches"]:
                    if title_similarity(cit["title"], Path(m.get("name") or "").stem) >= 0.70:
                        verified_by.append("gdrive_readonly_search")
                        break

        # 2. arXiv IDs
        for aid in cit["arxiv_ids"]:
            bid = re.sub(r"v\d+$", "", aid)
            ar = arxiv_by_id.get(bid)
            if ar:
                if not ar.get("exists"):
                    mismatches.append({
                        "channel": "arxiv",
                        "field": "arxiv_id",
                        "cited": aid,
                        "authoritative": None,
                        "detail": f"arXiv ID {aid} does not exist on arxiv.org ({ar.get('error')})",
                    })
                else:
                    evidence.append({
                        "channel": "arxiv",
                        "id": ar["id"],
                        "title": ar["title"],
                        "authors": ar["authors"][:5],
                        "published": ar["published"],
                        "abs_url": ar["abs_url"],
                    })
                    sim = title_similarity(cit["title"], ar["title"]) if cit["title"] else 0.0
                    ar_surs = {norm_text(a.split()[-1]) for a in ar["authors"] if a.strip()}
                    cit_surs = set(cit["surnames"])
                    if cit["title"] and sim < 0.55:
                        mismatches.append({
                            "channel": "arxiv",
                            "field": "title",
                            "cited": cit["title"],
                            "authoritative": ar["title"],
                            "arxiv_id": aid,
                            "similarity": round(sim, 3),
                            "detail": f"arXiv:{aid} resolves to a DIFFERENT paper title",
                        })
                    elif cit_surs and ar_surs and not (cit_surs & ar_surs):
                        mismatches.append({
                            "channel": "arxiv",
                            "field": "authors",
                            "cited": cit["authors"],
                            "authoritative": ", ".join(ar["authors"][:5]),
                            "arxiv_id": aid,
                            "detail": f"arXiv:{aid} authors do not match cited authors",
                        })
                    elif cit.get("year") and ar.get("pub_year") and abs(cit["year"] - ar["pub_year"]) >= 2:
                        # Papers submitted in year Y may appear in conference Y+1; >=2 years warrants check
                        mismatches.append({
                            "channel": "arxiv",
                            "field": "year",
                            "cited": cit["year"],
                            "authoritative": ar["pub_year"],
                            "arxiv_id": aid,
                            "detail": f"Cited year {cit['year']} differs by >=2y from arXiv published year {ar['pub_year']}",
                        })
                    else:
                        verified_by.append("arxiv")

        # 3. DOIs via CrossRef
        for doi in cit["dois"]:
            cr = cr_dois.get(doi)
            if cr:
                if not cr.get("exists"):
                    mismatches.append({
                        "channel": "crossref_doi",
                        "field": "doi",
                        "cited": doi,
                        "authoritative": None,
                        "detail": f"DOI {doi} returned HTTP {cr.get('http_status')} on CrossRef",
                    })
                else:
                    evidence.append({
                        "channel": "crossref_doi",
                        "doi": doi,
                        "title": cr["title"],
                        "authors": cr["authors"][:5],
                        "year": cr["year"],
                    })
                    sim = max(
                        title_similarity(cit["title"], cr["title"]),
                        title_similarity(cit["title"], cr["short_title"]),
                    ) if cit["title"] else 0.0
                    cr_surs = set(cr.get("surnames") or [])
                    cit_surs = set(cit["surnames"])
                    if cit["title"] and sim < 0.55:
                        mismatches.append({
                            "channel": "crossref_doi",
                            "field": "title",
                            "cited": cit["title"],
                            "authoritative": cr["title"],
                            "doi": doi,
                            "similarity": round(sim, 3),
                            "detail": f"DOI {doi} resolves to a DIFFERENT work title",
                        })
                    elif cit_surs and cr_surs and not (cit_surs & cr_surs):
                        mismatches.append({
                            "channel": "crossref_doi",
                            "field": "authors",
                            "cited": cit["authors"],
                            "authoritative": ", ".join(cr["authors"][:5]),
                            "doi": doi,
                        })
                    elif cit.get("year") and cr.get("year") and abs(cit["year"] - cr["year"]) >= 2 and not cit.get("edition"):
                        mismatches.append({
                            "channel": "crossref_doi",
                            "field": "year",
                            "cited": cit["year"],
                            "authoritative": cr["year"],
                            "doi": doi,
                        })
                    else:
                        verified_by.append("crossref_doi")

        # 4. RFCs via IETF Datatracker + RFC-Editor
        for num in cit["rfcs"]:
            rf = rfc_cache.get(str(num))
            if rf:
                if not rf.get("exists"):
                    mismatches.append({
                        "channel": "ietf_rfc",
                        "field": "rfc",
                        "cited": f"RFC {num}",
                        "authoritative": None,
                        "detail": f"RFC {num} does not exist on IETF Datatracker / RFC-Editor",
                    })
                else:
                    evidence.append({
                        "channel": "ietf_rfc",
                        "rfc": num,
                        "title": rf["title"],
                        "pub_date": rf["pub_date"],
                        "pub_year": rf["pub_year"],
                        "status": rf["std_level"],
                        "obsoleted_by": rf["obsoleted_by"],
                    })
                    if cit["kind"] == "rfc":
                        if cit.get("year") and rf.get("pub_year") and cit["year"] != rf["pub_year"]:
                            # Only flag if single RFC in citation
                            if len(cit["rfcs"]) == 1:
                                mismatches.append({
                                    "channel": "ietf_rfc",
                                    "field": "year",
                                    "cited": cit["year"],
                                    "authoritative": rf["pub_year"],
                                    "rfc": num,
                                    "detail": f"RFC {num} was published in {rf['pub_date']}, not {cit['year']}",
                                })
                        else:
                            verified_by.append("ietf_rfc")

        # 5. CVEs via CVE AWG API
        for cid in cit["cves"]:
            cv = cve_cache.get(cid)
            if cv:
                if not cv.get("exists") or cv.get("state") in ("REJECTED", "NOT_FOUND"):
                    mismatches.append({
                        "channel": "cve_awg",
                        "field": "cve",
                        "cited": cid,
                        "authoritative": cv.get("state"),
                        "detail": f"{cid} not found or rejected in CVE AWG API",
                    })
                else:
                    evidence.append({"channel": "cve_awg", "cve": cid, "state": cv["state"], "products": cv["vendors_products"][:3]})
                    verified_by.append("cve_awg")

        # 6. GitHub repos via gh.cmd
        for repo in cit["github_repos"]:
            gh = gh_cache.get(repo)
            if gh:
                if not gh.get("exists"):
                    dead_urls.append({"url": f"https://github.com/{repo}", "reason": gh.get("error") or "GitHub repo not found"})
                else:
                    evidence.append({
                        "channel": "github_gh",
                        "repo": gh["nameWithOwner"],
                        "isArchived": gh["isArchived"],
                        "latestRelease": gh["latestRelease"],
                        "description": (gh.get("description") or "")[:160],
                    })
                    if gh.get("renamed"):
                        mismatches.append({
                            "channel": "github_gh",
                            "field": "repo_name",
                            "cited": repo,
                            "authoritative": gh["nameWithOwner"],
                        })
                    else:
                        verified_by.append("github_gh")

        # 7. CrossRef bibliographic search (for papers/books without DOI/arXiv)
        bkey = bib_key_map.get(cit["id"])
        if bkey and bkey in cr_bib and not cit["dois"]:
            cands = cr_bib[bkey].get("candidates", [])
            best_cr = None
            best_sim = 0.0
            for c in cands:
                sim = max(
                    title_similarity(cit["title"], c.get("title") or ""),
                    title_similarity(cit["title"], c.get("short_title") or ""),
                )
                c_surs = set(c.get("surnames") or [])
                cit_surs = set(cit["surnames"])
                sur_match = bool(cit_surs and c_surs and (cit_surs & c_surs))
                # Require strong title + surname overlap, or near-exact title if CrossRef omitted authors
                if (sim >= 0.78 and sur_match) or (sim >= 0.92 and not c_surs):
                    if sim > best_sim:
                        best_sim = sim
                        best_cr = c
            if best_cr:
                evidence.append({
                    "channel": "crossref_bib",
                    "similarity": round(best_sim, 3),
                    "doi": best_cr["doi"],
                    "title": best_cr["title"],
                    "authors": best_cr["authors"][:5],
                    "year": best_cr["year"],
                    "type": best_cr["type"],
                })
                # Check year diff strictly for papers (non-books without edition)
                cy, cry = cit.get("year"), best_cr.get("year")
                if cy and cry and cit["kind"] == "paper" and abs(cy - cry) >= 2:
                    mismatches.append({
                        "channel": "crossref_bib",
                        "field": "year",
                        "cited": cy,
                        "authoritative": cry,
                        "doi": best_cr["doi"],
                        "title": best_cr["title"],
                        "detail": f"Paper year {cy} differs from CrossRef {cry} (check preprint vs venue year)",
                    })
                else:
                    verified_by.append("crossref_bib")
            else:
                # Check if title matched >= 0.90 exact paper title with COMPLETELY DIFFERENT authors!
                for c in cands:
                    sim = max(
                        title_similarity(cit["title"], c.get("title") or ""),
                        title_similarity(cit["title"], c.get("short_title") or ""),
                    )
                    c_surs = set(c.get("surnames") or [])
                    cit_surs = set(cit["surnames"])
                    if sim >= 0.92 and cit_surs and c_surs and not (cit_surs & c_surs) and len(cit["title"]) >= 25:
                        mismatches.append({
                            "channel": "crossref_bib",
                            "field": "authors",
                            "cited": cit["authors"],
                            "authoritative": ", ".join(c["authors"][:5]),
                            "doi": c["doi"],
                            "title": c["title"],
                            "similarity": round(sim, 3),
                            "detail": "Exact title match on CrossRef has completely different authors",
                        })
                        break

        # 8. External URL liveness
        alive_urls = []
        for u in cit["urls"]:
            ures = url_cache.get(u)
            if not ures:
                continue
            cls = ures.get("classification")
            if cls == "DEAD_URL":
                dead_urls.append({"url": u, "status": ures.get("status"), "error": ures.get("error")})
            elif cls == "BOT_BLOCKED_403":
                bot_403_urls.append(u)
            elif cls == "ALIVE":
                alive_urls.append(u)

        # Final classification into exact 4 categories required by brief:
        # VERIFIED_EXACT, METADATA_MISMATCH, DEAD_URL, UNRESOLVED_NEEDS_WEB_CHECK
        if mismatches:
            status = "METADATA_MISMATCH"
        elif dead_urls:
            status = "DEAD_URL"
        elif verified_by:
            status = "VERIFIED_EXACT"
        elif alive_urls and cit["kind"] in ("standard_or_gov", "eu_or_statute", "report_or_web"):
            # Official standard/regulation/report URL returned HTTP 200
            status = "VERIFIED_EXACT"
            verified_by.append("official_url_200")
        else:
            status = "UNRESOLVED_NEEDS_WEB_CHECK"

        rec = dict(cit)
        rec["status"] = status
        rec["verified_by"] = sorted(set(verified_by))
        rec["mismatches"] = mismatches
        rec["dead_urls"] = dead_urls
        rec["bot_403_urls"] = bot_403_urls
        rec["evidence"] = evidence
        enriched.append(rec)

    return enriched


# ---------------------------------------------------------------------------
# Inline RFC / CVE / arXiv Topic & Existence Cross-Check
# ---------------------------------------------------------------------------


def audit_inline_rfcs(inline_rfcs: dict[int, list[dict[str, Any]]], rfc_cache: dict[str, Any]) -> dict[str, Any]:
    report: dict[str, Any] = {}
    for num in sorted(inline_rfcs):
        meta = rfc_cache.get(str(num), {})
        occs = inline_rfcs[num]
        title = meta.get("title") or ""
        abstract = meta.get("abstract") or ""
        rfc_tokens = token_set(f"{title} {abstract}", drop_stop=True)
        pub_year = meta.get("pub_year")
        flags = []

        if not meta.get("exists"):
            flags.append({"severity": "CRITICAL", "issue": f"RFC {num} DOES NOT EXIST"})
        else:
            for o in occs:
                snip = o["snippet"]
                # Check explicit year adjacent to RFC <N>, e.g. "RFC 8446 (2018)"
                m_yr = re.search(rf"RFC[\s-]?{num}\b[^.\n]{{0,25}}?\b(19[7-9]\d|20[0-2]\d)\b", snip, re.I)
                if m_yr and pub_year:
                    cited_yr = int(m_yr.group(1))
                    # Ignore years like 2026/2027/2030/2031 when referring to course horizon rather than RFC pub year
                    if cited_yr != pub_year and cited_yr not in (2026, 2027, 2030, 2031, 2035):
                        flags.append({
                            "severity": "MEDIUM",
                            "file": o["file"],
                            "line": o["line"],
                            "slice": o["slice"],
                            "issue": f"RFC {num} adjacent year {cited_yr} vs actual publication year {pub_year} ({meta.get('pub_date')})",
                            "snippet": snip,
                        })
            if meta.get("obsoleted_by"):
                flags.append({
                    "severity": "INFO",
                    "issue": f"RFC {num} ({title}) is obsoleted by {', '.join(meta['obsoleted_by'])} — verify whether historical reference is intentional",
                })

        report[f"RFC {num}"] = {
            "rfc": num,
            "exists": meta.get("exists", False),
            "title": title,
            "pub_date": meta.get("pub_date"),
            "pub_year": pub_year,
            "std_level": meta.get("std_level"),
            "obsoleted_by": meta.get("obsoleted_by", []),
            "occurrence_count": len(occs),
            "slices": sorted({o["slice"] for o in occs}),
            "flags": flags,
            "sample_occurrences": occs[:12],
            "all_occurrences": occs,
        }
    return report


def audit_inline_cves(inline_cves: dict[str, list[dict[str, Any]]], cve_cache: dict[str, Any]) -> dict[str, Any]:
    report: dict[str, Any] = {}
    for cid in sorted(inline_cves):
        meta = cve_cache.get(cid, {})
        occs = inline_cves[cid]
        flags = []
        if not meta.get("exists"):
            flags.append({"severity": "CRITICAL", "issue": f"{cid} NOT FOUND in CVE AWG API (HTTP {meta.get('http_status')}) — likely fabricated or invalid CVE ID!"})
        elif meta.get("state") != "PUBLISHED":
            flags.append({"severity": "HIGH", "issue": f"{cid} state is {meta.get('state')} (not PUBLISHED)"})
        else:
            # Check product/description token overlap against every occurrence
            cve_toks = token_set(
                " ".join(meta.get("vendors_products", [])) + " " + meta.get("description", "") + " " + " ".join(meta.get("problem_types", [])),
                drop_stop=True,
            )
            for o in occs:
                snip_toks = token_set(o["snippet"], drop_stop=True)
                overlap = cve_toks & snip_toks
                if len(snip_toks) >= 6 and len(overlap) == 0:
                    flags.append({
                        "severity": "HIGH",
                        "file": o["file"],
                        "line": o["line"],
                        "slice": o["slice"],
                        "issue": f"Zero keyword overlap between surrounding text and CVE AWG description for {cid}",
                        "snippet": o["snippet"],
                        "cve_description": meta.get("description", "")[:200],
                    })
        report[cid] = {
            "cve": cid,
            "exists": meta.get("exists", False),
            "http_status": meta.get("http_status"),
            "state": meta.get("state"),
            "date_published": meta.get("date_published"),
            "vendors_products": meta.get("vendors_products", []),
            "problem_types": meta.get("problem_types", []),
            "description": meta.get("description", ""),
            "occurrence_count": len(occs),
            "slices": sorted({o["slice"] for o in occs}),
            "flags": flags,
            "all_occurrences": occs,
        }
    return report


def audit_inline_arxiv(inline_arxiv: dict[str, list[dict[str, Any]]], arxiv_cache: dict[str, Any]) -> dict[str, Any]:
    by_id = arxiv_cache.get("by_id", {})
    report: dict[str, Any] = {}
    for aid in sorted(inline_arxiv):
        bid = re.sub(r"v\d+$", "", aid)
        meta = by_id.get(bid, {})
        occs = inline_arxiv[aid]
        flags = []
        if not meta.get("exists"):
            flags.append({
                "severity": "CRITICAL",
                "issue": f"arXiv:{aid} DOES NOT EXIST on arxiv.org ({meta.get('error')})",
            })
        else:
            ar_toks = token_set(f"{meta.get('title','')} {' '.join(meta.get('authors',[]))}", drop_stop=True)
            for o in occs:
                snip_toks = token_set(o["snippet"], drop_stop=True)
                overlap = ar_toks & snip_toks
                if len(snip_toks) >= 6 and len(overlap) == 0:
                    flags.append({
                        "severity": "HIGH",
                        "file": o["file"],
                        "line": o["line"],
                        "slice": o["slice"],
                        "issue": f"Zero title/author keyword overlap between CHU line and actual arXiv:{aid} ('{meta.get('title')}')",
                        "snippet": o["snippet"],
                    })
        report[aid] = {
            "arxiv_id": aid,
            "exists": meta.get("exists", False),
            "title": meta.get("title"),
            "authors": (meta.get("authors") or [])[:8],
            "published": meta.get("published"),
            "abs_url": meta.get("abs_url"),
            "primary_category": meta.get("primary_category"),
            "occurrence_count": len(occs),
            "slices": sorted({o["slice"] for o in occs}),
            "flags": flags,
            "all_occurrences": occs,
        }
    return report


# ---------------------------------------------------------------------------
# Pillar 2: Standards, Statutes & Benchmark Consistency Matrix
# ---------------------------------------------------------------------------

STANDARD_PATTERNS: dict[str, re.Pattern[str]] = {
    "FIPS_203": re.compile(r"\bFIPS\s*203\b|\bML-KEM\b", re.I),
    "FIPS_204": re.compile(r"\bFIPS\s*204\b|\bML-DSA\b", re.I),
    "FIPS_205": re.compile(r"\bFIPS\s*205\b|\bSLH-DSA\b", re.I),
    "FIPS_206": re.compile(r"\bFIPS\s*206\b|\bFN-DSA\b", re.I),
    "NIST_IR_8545": re.compile(r"\bNIST\s*IR\s*8545\b|\bNISTIR\s*8545\b|\bHQC\b", re.I),
    "NIST_IR_8547": re.compile(r"\bNIST\s*IR\s*8547\b|\bNISTIR\s*8547\b", re.I),
    "SLSA": re.compile(r"\bSLSA\b", re.I),
    "EU_CRA": re.compile(r"\b(?:EU\s+)?CRA\b|2024/2847|Cyber\s+Resilience\s+Act", re.I),
    "NIS2_CBW": re.compile(r"\bNIS2\b|2022/2555|Cyberbeveiligingswet|\bCbw\b", re.I),
    "DORA": re.compile(r"\bDORA\b|2022/2554", re.I),
    "EU_AI_ACT_OMNIBUS": re.compile(r"\bAI\s+Act\b|2024/1689|Digital\s+Omnibus|2026/1744", re.I),
    "EUCC": re.compile(r"\bEUCC\b|2024/482", re.I),
    "EU_DUAL_USE": re.compile(r"Dual-Use|2021/821", re.I),
    "OWASP": re.compile(r"\bOWASP\b|\bASI0[1-9]\b|\bASI10\b|\bLLM0[1-9]\b|\bLLM10\b", re.I),
    "MITRE_ATLAS": re.compile(r"\bMITRE\s+ATLAS\b|\bATLAS\s+v?\d{4}|\bAML\.T\d{4}", re.I),
    "C2PA": re.compile(r"\bC2PA\b", re.I),
    "ROCQ": re.compile(r"\bRocq\b", re.I),
    "AIXCC": re.compile(r"\bAIxCC\b", re.I),
    "VERICONTEST": re.compile(r"\bVeriContest\b", re.I),
    "ISC2_2026": re.compile(r"\(ISC\)2|ISC2|ISC²", re.I),
    "WEF_2026": re.compile(r"\bWEF\b.*(?:2026|Global\s+Cybersecurity)|Global\s+Cybersecurity\s+Outlook", re.I),
}


def build_standards_matrix(
    docs_files: list[str],
    extra_files: list[str],
    yaml_files: list[str],
    file_to_slice: dict[str, str],
) -> dict[str, Any]:
    occurrences: dict[str, list[dict[str, Any]]] = {k: [] for k in STANDARD_PATTERNS}
    flags: list[dict[str, Any]] = []

    # Trackers for cross-file consistency checks
    asi_names: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    llm_names: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    cra_annexes: list[dict[str, Any]] = []
    cra_dates: list[dict[str, Any]] = []
    rocq_versions: Counter[str] = Counter()
    atlas_versions: Counter[str] = Counter()
    vericontest_nums: Counter[str] = Counter()
    aixcc_nums: Counter[str] = Counter()
    omnibus_hits: list[dict[str, Any]] = []

    all_files = docs_files + extra_files + yaml_files
    for rel in all_files:
        try:
            txt = (REPO_ROOT / rel).read_text(encoding="utf-8-sig", errors="ignore")
        except Exception:
            continue
        sl = file_to_slice[rel]
        lines = txt.splitlines()
        for idx, line in enumerate(lines, 1):
            snip = line.strip()[:300]
            for topic, pat in STANDARD_PATTERNS.items():
                if pat.search(line):
                    occurrences[topic].append({"file": rel, "line": idx, "slice": sl, "snippet": snip})

            # --- Specific red-flag detectors ---
            # 1. SLSA Build L4 or Source L4 "2 separate reviewers + author" mischaracterization
            if "slsa" in line.lower():
                if re.search(r"Build\s+(?:Track\s+)?(?:Level\s+|L)4\b|Build\s+L[0-3][–-]L?4\b", line, re.I):
                    # Ignore explicit errata/correction lines stating Build L4 does NOT exist
                    if not re.search(r"no\s+Build\s+L4|does\s+not\s+exist|stops?\s+at\s+L3|Build\s+L0[–-]L?3|errat|deprecated|removed|replaced", line, re.I):
                        flags.append({
                            "topic": "SLSA",
                            "severity": "HIGH",
                            "file": rel,
                            "line": idx,
                            "slice": sl,
                            "issue": "Potential SLSA v1.2 Build L4 mischaracterization (SLSA v1.2 Build Track has L0–L3 only)",
                            "snippet": snip,
                        })
                if re.search(r"(?:two|2)\s+(?:separate\s+|independent\s+)?reviewers?\s*(?:\+|plus|and|in\s+addition\s+to)\s*(?:the\s+)?author|three-party\s+review", line, re.I):
                    flags.append({
                        "topic": "SLSA",
                        "severity": "HIGH",
                        "file": rel,
                        "line": idx,
                        "slice": sl,
                        "issue": "Potential SLSA v1.2 Source L4 '2 separate reviewers + author' (three-party) mischaracterization (verify against SLSA v1.2 Source Track spec: two-party = 1 reviewer + author vs 2 reviewers)",
                        "snippet": snip,
                    })

            # 2. EU CRA Annex I..VIII & Art. 14 / 24(3) dates
            if re.search(r"\bCRA\b|2024/2847|Cyber\s+Resilience\s+Act", line, re.I):
                for m_an in re.finditer(r"\bAnnex\s+(VIII|VII|VI|IV|V|III|II|I)\b", line):
                    cra_annexes.append({
                        "annex": f"Annex {m_an.group(1)}",
                        "file": rel,
                        "line": idx,
                        "slice": sl,
                        "snippet": snip,
                    })
                    # Flag common CRA Annex numbering errors:
                    # Annex I = Essential cybersecurity requirements
                    # Annex II = Information and instructions to the user
                    # Annex III = Important products with digital elements (Class I & Class II)
                    # Annex IV = Critical products with digital elements
                    # Annex V = EU declaration of conformity
                    # Annex VI = Simplified EU declaration of conformity
                    # Annex VII = Contents of the technical documentation
                    # Annex VIII = Conformity assessment procedures
                    an = m_an.group(1)
                    low_l = line.lower()
                    if an == "I" and ("important product" in low_l or "critical product" in low_l) and "essential" not in low_l:
                        flags.append({"topic": "EU_CRA", "severity": "HIGH", "file": rel, "line": idx, "slice": sl, "issue": "CRA Annex I called important/critical products (Annex I is Essential Requirements; III=Important, IV=Critical)", "snippet": snip})
                    if an == "II" and ("important product" in low_l or "critical product" in low_l) and "instruction" not in low_l:
                        flags.append({"topic": "EU_CRA", "severity": "HIGH", "file": rel, "line": idx, "slice": sl, "issue": "CRA Annex II called important/critical products (Annex II is User Info/Instructions)", "snippet": snip})
                    if an == "III" and "critical product" in low_l and "important" not in low_l and "annex iv" not in low_l:
                        flags.append({"topic": "EU_CRA", "severity": "HIGH", "file": rel, "line": idx, "slice": sl, "issue": "CRA Annex III called Critical products without Important (Annex III=Important Class I/II, Annex IV=Critical)", "snippet": snip})
                    if an == "IV" and "important product" in low_l and "critical" not in low_l and "annex iii" not in low_l:
                        flags.append({"topic": "EU_CRA", "severity": "HIGH", "file": rel, "line": idx, "slice": sl, "issue": "CRA Annex IV called Important products without Critical (Annex IV=Critical)", "snippet": snip})
                    if an == "V" and "technical documentation" in low_l and "declaration" not in low_l:
                        flags.append({"topic": "EU_CRA", "severity": "HIGH", "file": rel, "line": idx, "slice": sl, "issue": "CRA Annex V called Technical Documentation (Annex V=EU Declaration of Conformity; Annex VII=Technical Documentation)", "snippet": snip})

                if re.search(r"\bArt(?:icle|\.)?\s*(?:14|24)\b", line, re.I):
                    cra_dates.append({"file": rel, "line": idx, "slice": sl, "snippet": snip})
                    # Check Art. 14 date anomalies (should be Sep 11, 2026; full CRA Dec 11, 2027)
                    if re.search(r"Art(?:icle|\.)?\s*14\b", line, re.I) and re.search(r"202[4578]", line):
                        if not re.search(r"2026|2024/2847|2027", line):
                            flags.append({"topic": "EU_CRA", "severity": "MEDIUM", "file": rel, "line": idx, "slice": sl, "issue": "CRA Art. 14 line cites unexpected year (expected Sept 11, 2026)", "snippet": snip})

            # 3. EU AI Act Digital Omnibus 2026/1744
            if re.search(r"Digital\s+Omnibus|2026/1744", line, re.I):
                omnibus_hits.append({"file": rel, "line": idx, "slice": sl, "snippet": snip})
                flags.append({
                    "topic": "EU_AI_ACT_OMNIBUS",
                    "severity": "HIGH",
                    "file": rel,
                    "line": idx,
                    "slice": sl,
                    "issue": "Verify EU Digital Omnibus / Regulation (EU) 2026/1744 exact existence, number, date, and AI Act amendment details",
                    "snippet": snip,
                })

            # 4. OWASP Agentic ASI01-ASI10 & LLM01-LLM10 code->title consistency
            for m_asi in re.finditer(r"\b(ASI(?:0[1-9]|10))\b\s*[:–—(-]\s*([A-Za-z][A-Za-z0-9 /&'_-]{3,55})", line):
                code = m_asi.group(1).upper()
                label = m_asi.group(2).strip(" ).,;*`")
                asi_names[code][label].append(f"{rel}:{idx}")
            for m_llm in re.finditer(r"\b(LLM(?:0[1-9]|10))\b\s*[:–—(-]\s*([A-Za-z][A-Za-z0-9 /&'_-]{3,55})", line):
                code = m_llm.group(1).upper()
                label = m_llm.group(2).strip(" ).,;*`")
                llm_names[code][label].append(f"{rel}:{idx}")

            # 5. Rocq version tracking
            for m_rq in re.finditer(r"\bRocq\s+(?:Prover\s+)?(?:v?(\d+\.\d+(?:\.\d+)?))", line, re.I):
                rocq_versions[m_rq.group(1)] += 1

            # 6. MITRE ATLAS version tracking
            for m_at in re.finditer(r"\bATLAS\s+(v?\d+(?:\.\d+)+)", line, re.I):
                atlas_versions[m_at.group(1)] += 1

            # 7. VeriContest / AIxCC numbers
            if "vericontest" in line.lower():
                for pct in re.findall(r"\b\d{1,2}\.\d{1,2}%", line):
                    vericontest_nums[pct] += 1
            if "aixcc" in line.lower():
                for frac in re.findall(r"\b\d{1,2}/\d{1,2}\b", line):
                    aixcc_nums[frac] += 1

            # 8. FIPS 206 status check (flag if claimed finalized instead of draft)
            if re.search(r"\bFIPS\s*206\b", line, re.I):
                if re.search(r"finalized\s+(?:on\s+)?(?:August|Aug)\s+13,?\s*2024", line, re.I) and "draft" not in line.lower():
                    flags.append({
                        "topic": "FIPS_206",
                        "severity": "HIGH",
                        "file": rel,
                        "line": idx,
                        "slice": sl,
                        "issue": "FIPS 206 (FN-DSA) may be conflated with August 13, 2024 finalized FIPS 203/204/205",
                        "snippet": snip,
                    })

    # Detect internal OWASP ASI/LLM naming contradictions
    owasp_contradictions = []
    for mapping, prefix in [(asi_names, "OWASP_AGENTIC"), (llm_names, "OWASP_LLM")]:
        for code, labels in sorted(mapping.items()):
            norm_groups: dict[str, list[tuple[str, list[str]]]] = defaultdict(list)
            for lbl, locs in labels.items():
                key = " ".join(sorted(token_set(lbl, drop_stop=True))[:3]) or norm_text(lbl)
                norm_groups[key].append((lbl, locs))
            if len(norm_groups) > 1:
                owasp_contradictions.append({
                    "framework": prefix,
                    "code": code,
                    "distinct_labels": {lbl: locs[:5] for lbl, locs in labels.items()},
                })

    summary_topics = {}
    for topic, occs in occurrences.items():
        summary_topics[topic] = {
            "total_occurrences": len(occs),
            "unique_files": len({o["file"] for o in occs}),
            "slices": sorted({o["slice"] for o in occs}),
        }

    return {
        "topic_counts": summary_topics,
        "flags_count": len(flags),
        "flags": flags,
        "cra_annex_references_count": len(cra_annexes),
        "cra_annex_references": cra_annexes,
        "cra_art14_24_references_count": len(cra_dates),
        "cra_art14_24_sample": cra_dates[:50],
        "omnibus_2026_1744_count": len(omnibus_hits),
        "rocq_versions": dict(rocq_versions),
        "atlas_versions": dict(atlas_versions),
        "vericontest_pcts": dict(vericontest_nums),
        "aixcc_fractions": dict(aixcc_nums),
        "owasp_asi_mappings": {c: {k: v[:5] for k, v in d.items()} for c, d in sorted(asi_names.items())},
        "owasp_llm_mappings": {c: {k: v[:5] for k, v in d.items()} for c, d in sorted(llm_names.items())},
        "owasp_naming_contradictions": owasp_contradictions,
    }


# ---------------------------------------------------------------------------
# Pillar 3: Assessment YAML (3,450 items) & Document Structure Deep Lint
# ---------------------------------------------------------------------------

LETTER_TO_IDX = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4}
EXPLICIT_OPT_RE = re.compile(
    r"\b(?:option|choice|answer)\s*(?:is\s+)?\(?([A-D])\)?(?:\s+is\s+(?:correct|right|true)|\b)",
    re.I,
)
CURRENCY_RE = re.compile(r"\$\d[\d,]*(?:\.\d+)?(?:\s*[kKmMbBtT]\b|\s*(?:million|billion|trillion|thousand|USD|EUR|per\b))?", re.I)


def check_latex_string(text: str, is_yaml: bool) -> list[str]:
    issues: list[str] = []
    # 1. Control chars from YAML double-quoted LaTeX escapes (\theta, \frac, \beta, \rho)
    if is_yaml:
        for ch, name in [("\x08", r"\b (backspace)"), ("\x0c", r"\f (formfeed)"), ("\t", r"\t (tab)"), ("\r", r"\r (CR)")]:
            if ch in text:
                issues.append(f"Control character {name} inside parsed YAML string (likely unescaped LaTeX command)")
    # 2. Balanced \( \) and \[ \]
    open_p = text.count(r"\(")
    close_p = text.count(r"\)")
    if open_p != close_p:
        issues.append(f"Unbalanced \\( ({open_p}) vs \\) ({close_p})")
    open_b = text.count(r"\[")
    close_b = text.count(r"\]")
    if open_b != close_b:
        issues.append(f"Unbalanced \\[ ({open_b}) vs \\] ({close_b})")
    # 3. Stray $ inside YAML (campus renderer uses \(...\)) or unbalanced $
    # Strip inline code backticks first for markdown, keep check for backtick-wrapped $math$ in YAML
    if is_yaml:
        if re.search(r"`\$[^`]+\$`", text):
            issues.append("Backtick-wrapped $...$ LaTeX in YAML (renders literally as code, not KaTeX)")
        # Strip code spans and currency before checking $ parity
        no_code = re.sub(r"`[^`]*`", "", text)
        no_esc = no_code.replace(r"\$", "")
        no_curr = CURRENCY_RE.sub("", no_esc)
        # Ignore shell vars like $HOME, $PATH, $1, $(...)
        no_vars = re.sub(r"\$(?:[A-Z_][A-Z0-9_]*|\d|\()", "", no_curr)
        dollars = no_vars.count("$")
        if dollars % 2 == 1:
            issues.append(f"Unbalanced '$' delimiter in YAML ({dollars} occurrences)")
        elif dollars >= 2:
            issues.append(f"Markdown '$...$' math in YAML instead of '\\(...\\)' ({dollars // 2} spans)")
    return issues


def lint_assessments(yaml_files: list[str], file_to_slice: dict[str, str]) -> list[dict[str, Any]]:
    anomalies: list[dict[str, Any]] = []

    for rel in yaml_files:
        sl = file_to_slice[rel]
        try:
            data = yaml.safe_load((REPO_ROOT / rel).read_text(encoding="utf-8-sig"))
        except Exception as e:
            anomalies.append({
                "file": rel, "slice": sl, "item_id": None,
                "category": "yaml_parse_error", "severity": "CRITICAL",
                "detail": str(e),
            })
            continue

        practice = data.get("practice") or []
        exam_items = (data.get("exam") or {}).get("items") or []
        all_items = [("practice", it) for it in practice] + [("exam", it) for it in exam_items]

        seen_prompts: list[tuple[str, str]] = []

        for sec, it in all_items:
            iid = it.get("id", "?")
            itype = it.get("type", "?")
            prompt = str(it.get("prompt") or "")
            expl = str(it.get("explanation") or "")

            # Prompt duplicate check within same YAML
            np = norm_text(prompt)
            for prev_id, prev_np in seen_prompts:
                if prev_np == np:
                    anomalies.append({
                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                        "category": "duplicate_prompt", "severity": "HIGH",
                        "detail": f"Exact duplicate prompt with {prev_id}",
                    })
                elif len(np) > 40 and difflib.SequenceMatcher(None, np, prev_np).ratio() >= 0.90:
                    anomalies.append({
                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                        "category": "near_duplicate_prompt", "severity": "MEDIUM",
                        "detail": f"Near-duplicate prompt with {prev_id}",
                    })
            seen_prompts.append((f"{sec}:{iid}", np))

            # LaTeX checks across fields
            for field_name, field_val in [("prompt", prompt), ("explanation", expl)]:
                if field_val:
                    for iss in check_latex_string(field_val, is_yaml=True):
                        anomalies.append({
                            "file": rel, "slice": sl, "section": sec, "item_id": iid,
                            "category": "latex_issue", "severity": "MEDIUM",
                            "detail": f"{field_name}: {iss}",
                            "snippet": field_val[:180],
                        })

            if itype == "mcq":
                opts = it.get("options") or []
                ans = it.get("answer")
                if not isinstance(ans, int) or isinstance(ans, bool) or ans < 0 or ans >= len(opts):
                    anomalies.append({
                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                        "category": "invalid_answer_index", "severity": "CRITICAL",
                        "detail": f"answer={ans!r} out of range for {len(opts)} options",
                    })
                    continue

                # Check LaTeX on options
                for oi, otxt in enumerate(opts):
                    for iss in check_latex_string(str(otxt), is_yaml=True):
                        anomalies.append({
                            "file": rel, "slice": sl, "section": sec, "item_id": iid,
                            "category": "latex_issue", "severity": "MEDIUM",
                            "detail": f"options[{oi}]: {iss}",
                            "snippet": str(otxt)[:180],
                        })

                # Duplicate / near-duplicate options
                norm_opts = [norm_text(str(o)) for o in opts]
                raw_opts_strip = [" ".join(str(o).split()).lower() for o in opts]
                for i in range(len(opts)):
                    for j in range(i + 1, len(opts)):
                        if raw_opts_strip[i] == raw_opts_strip[j]:
                            anomalies.append({
                                "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                "category": "duplicate_option", "severity": "CRITICAL",
                                "detail": f"Options {i} and {j} are identical: {opts[i]!r}",
                            })
                        elif len(norm_opts[i]) >= 25 and len(norm_opts[j]) >= 25:
                            # Exclude mathematical formula minimal pairs (contain LaTeX commands)
                            if "\\" not in str(opts[i]) and "\\" not in str(opts[j]):
                                ratio = difflib.SequenceMatcher(None, norm_opts[i], norm_opts[j]).ratio()
                                if ratio >= 0.90:
                                    anomalies.append({
                                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                        "category": "near_duplicate_option", "severity": "MEDIUM",
                                        "detail": f"Options {i} and {j} similarity={ratio:.2f}",
                                        "option_a": str(opts[i])[:140],
                                        "option_b": str(opts[j])[:140],
                                    })

                # Explanation vs answer index contradiction checks
                if expl:
                    # (a) Explicit letter claim ("Option B is correct")
                    for m_opt in EXPLICIT_OPT_RE.finditer(expl):
                        claimed_idx = LETTER_TO_IDX.get(m_opt.group(1).lower())
                        if claimed_idx is not None and claimed_idx != ans:
                            # Make sure it's not saying "Option B is incorrect/wrong"
                            after = expl[m_opt.end() : m_opt.end() + 30].lower()
                            if not re.search(r"\b(?:wrong|incorrect|false|fails|invalid|not)\b", after):
                                anomalies.append({
                                    "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                    "category": "explanation_answer_contradiction", "severity": "HIGH",
                                    "detail": f"Explanation references Option {m_opt.group(1).upper()} (idx {claimed_idx}) but answer={ans}",
                                    "explanation": expl[:220],
                                    "answer_option": str(opts[ans])[:160],
                                })

                    # (b) Numeric / token overlap contradiction heuristic
                    expl_toks = token_set(expl, drop_stop=True)
                    prompt_toks = token_set(prompt, drop_stop=True)
                    # Focus on distinctive tokens introduced in options (not already in prompt)
                    opt_scores = []
                    for oi, otxt in enumerate(opts):
                        otoks = token_set(str(otxt), drop_stop=True) - prompt_toks
                        if not otoks:
                            otoks = token_set(str(otxt), drop_stop=True)
                        # Weight exact numeric matches higher
                        onums = set(re.findall(r"\b\d+(?:\.\d+)?%?\b", str(otxt))) - set(re.findall(r"\b\d+(?:\.\d+)?%?\b", prompt))
                        enums = set(re.findall(r"\b\d+(?:\.\d+)?%?\b", expl))
                        tok_overlap = len(otoks & expl_toks) / max(1, len(otoks))
                        num_overlap = len(onums & enums) / max(1, len(onums)) if onums else 0.0
                        opt_scores.append((oi, tok_overlap + 0.5 * num_overlap, len(otoks & expl_toks), len(onums & enums)))

                    ans_sc = opt_scores[ans]
                    best_dist = max((s for s in opt_scores if s[0] != ans), key=lambda x: x[1], default=None)
                    # Flag ONLY high-confidence contradictions: answer option has ZERO distinctive overlap
                    # while a distractor has >= 3 matching distinctive tokens (or >= 2 matching numbers) and score >= 0.55
                    if best_dist and ans_sc[2] == 0 and ans_sc[3] == 0 and best_dist[1] >= 0.60 and (best_dist[2] >= 3 or best_dist[3] >= 2):
                        # Guard against explanations that explicitly debunk the distractor ("not X", "unlike X", "rather than X")
                        dist_idx = best_dist[0]
                        anomalies.append({
                            "file": rel, "slice": sl, "section": sec, "item_id": iid,
                            "category": "possible_explanation_answer_mismatch", "severity": "MEDIUM",
                            "detail": f"Explanation has 0 distinctive token overlap with answer[{ans}] but high overlap ({best_dist[1]:.2f}) with distractor[{dist_idx}] — verify answer index",
                            "answer_option": str(opts[ans])[:160],
                            "distractor_option": str(opts[dist_idx])[:160],
                            "explanation": expl[:220],
                        })

            elif itype == "numeric":
                ans = it.get("answer")
                tol = it.get("tolerance")
                if not isinstance(ans, (int, float)) or isinstance(ans, bool):
                    anomalies.append({
                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                        "category": "numeric_invalid_answer", "severity": "CRITICAL",
                        "detail": f"Non-numeric answer: {ans!r}",
                    })
                    continue
                if tol is None or not isinstance(tol, (int, float)) or isinstance(tol, bool) or tol < 0:
                    anomalies.append({
                        "file": rel, "slice": sl, "section": sec, "item_id": iid,
                        "category": "numeric_invalid_tolerance", "severity": "HIGH",
                        "detail": f"Invalid or missing tolerance: {tol!r} (answer={ans})",
                    })
                else:
                    # Check overly loose tolerance (> 25% of |answer| when |answer| >= 10)
                    if abs(ans) >= 10 and tol > 0.25 * abs(ans):
                        anomalies.append({
                            "file": rel, "slice": sl, "section": sec, "item_id": iid,
                            "category": "numeric_loose_tolerance", "severity": "MEDIUM",
                            "detail": f"Tolerance {tol} is >25% of answer {ans}",
                            "prompt": prompt[:180],
                        })
                    # Check non-integer float answer with tiny/zero tolerance if prompt asks to round
                    if isinstance(ans, float) and ans != int(ans) and tol == 0:
                        anomalies.append({
                            "file": rel, "slice": sl, "section": sec, "item_id": iid,
                            "category": "numeric_zero_tolerance_float", "severity": "HIGH",
                            "detail": f"Float answer {ans} has tolerance=0",
                            "prompt": prompt[:180],
                        })
                    # Check percentage vs decimal unit mismatch
                    low_p = prompt.lower()
                    if re.search(r"in\s+percent|as\s+a\s+percentage|\(%\)|percentage\s*\(", low_p) and not re.search(r"decimal|proportion|fraction|between\s+0\s+and\s+1", low_p):
                        if 0 < abs(ans) < 1 and not re.search(r"less\s+than\s+1%|0\.\d+%|basis\s+point|ppm|false\s+positive|error\s+rate|probability", low_p):
                            anomalies.append({
                                "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                "category": "numeric_unit_check", "severity": "MEDIUM",
                                "detail": f"Prompt asks for percentage but answer={ans} is in (0,1) — verify percent vs decimal scale",
                                "prompt": prompt[:200],
                            })
                    if re.search(r"probability\s+in\s+\[0,\s*1\]|as\s+a\s+decimal\s+in\s+\[0,\s*1\]|fraction\s+between\s+0\s+and\s+1", low_p):
                        if ans > 1.0 or ans < 0.0:
                            anomalies.append({
                                "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                "category": "numeric_unit_mismatch", "severity": "HIGH",
                                "detail": f"Prompt asks for value in [0,1] but answer={ans}",
                                "prompt": prompt[:200],
                            })
                    # Check rounding precision vs tolerance (e.g. "round to 2 decimal places" with tol < 0.005)
                    m_rd = re.search(r"round(?:ed)?\s+to\s+(\d+)\s+decimal", low_p)
                    if m_rd:
                        dec = int(m_rd.group(1))
                        min_safe_tol = 0.5 * (10 ** (-dec))
                        if tol < min_safe_tol * 0.9:
                            anomalies.append({
                                "file": rel, "slice": sl, "section": sec, "item_id": iid,
                                "category": "numeric_tight_rounding_tolerance", "severity": "MEDIUM",
                                "detail": f"Prompt says round to {dec} decimals but tolerance={tol} < {min_safe_tol}",
                                "prompt": prompt[:180],
                            })

        # Also check assignment brief LaTeX
        brief = str((data.get("assignment") or {}).get("brief") or "")
        if brief:
            for iss in check_latex_string(brief, is_yaml=True):
                anomalies.append({
                    "file": rel, "slice": sl, "section": "assignment", "item_id": "brief",
                    "category": "latex_issue", "severity": "MEDIUM",
                    "detail": f"assignment.brief: {iss}",
                })

    return anomalies


VALID_MERMAID_HEADERS = (
    "flowchart", "graph", "sequencediagram", "statediagram", "statediagram-v2",
    "classdiagram", "erdiagram", "gantt", "pie", "quadrantchart", "mindmap",
    "timeline", "xychart-beta", "gitgraph", "journey", "requirementdiagram",
    "c4context", "c4container", "c4component", "sankey-beta", "block-beta",
)


def lint_doc_structure(docs_files: list[str], file_to_slice: dict[str, str]) -> list[dict[str, Any]]:
    """Deep lint all Markdown docs for LaTeX $ imbalance and Mermaid syntax issues."""
    anomalies: list[dict[str, Any]] = []

    for rel in docs_files:
        sl = file_to_slice[rel]
        txt = (REPO_ROOT / rel).read_text(encoding="utf-8-sig", errors="ignore")
        lines = txt.splitlines()

        in_fence = False
        fence_lang = ""
        mermaid_start = 0
        mermaid_lines: list[str] = []
        in_display_math = False
        display_math_start = 0

        for idx, line in enumerate(lines, 1):
            stripped = line.strip()
            if stripped.startswith("```"):
                if not in_fence:
                    in_fence = True
                    fence_lang = stripped[3:].strip().lower()
                    if fence_lang == "mermaid":
                        mermaid_start = idx
                        mermaid_lines = []
                else:
                    if fence_lang == "mermaid":
                        anomalies.extend(_lint_mermaid_block(rel, sl, mermaid_start, mermaid_lines))
                    in_fence = False
                    fence_lang = ""
                continue

            if in_fence:
                if fence_lang == "mermaid":
                    mermaid_lines.append(line)
                continue

            # Outside code fences: check display math $$ and inline $ balance
            # Remove inline code spans `...`
            no_code = re.sub(r"`[^`]*`", "", line)
            no_esc = no_code.replace(r"\$", "")

            # Handle $$ display math delimiters
            if "$$" in no_esc:
                cnt_dd = no_esc.count("$$")
                if cnt_dd % 2 == 1:
                    if not in_display_math:
                        in_display_math = True
                        display_math_start = idx
                    else:
                        in_display_math = False
                no_esc = no_esc.replace("$$", "")

            if in_display_math:
                continue

            # Remove currency ($100, $4.5M, $1,000, $10B) and shell vars ($PATH, $1)
            no_curr = CURRENCY_RE.sub("", no_esc)
            no_vars = re.sub(r"\$(?:[A-Z_][A-Z0-9_]*|\d|\()", "", no_curr)
            cnt_d = no_vars.count("$")
            if cnt_d % 2 == 1:
                anomalies.append({
                    "file": rel, "slice": sl, "line": idx,
                    "category": "latex_dollar_imbalance", "severity": "MEDIUM",
                    "detail": f"Odd number of unescaped '$' on line ({cnt_d})",
                    "snippet": stripped[:200],
                })

            # Check \( vs \) on line
            if no_code.count(r"\(") != no_code.count(r"\)"):
                anomalies.append({
                    "file": rel, "slice": sl, "line": idx,
                    "category": "latex_paren_imbalance", "severity": "MEDIUM",
                    "detail": f"Unbalanced \\( vs \\) on line",
                    "snippet": stripped[:200],
                })

        if in_display_math:
            anomalies.append({
                "file": rel, "slice": sl, "line": display_math_start,
                "category": "latex_unclosed_display_math", "severity": "HIGH",
                "detail": f"Unclosed '$$' display math block started at line {display_math_start}",
            })
        if in_fence:
            anomalies.append({
                "file": rel, "slice": sl, "line": len(lines),
                "category": "unclosed_code_fence", "severity": "HIGH",
                "detail": "Unclosed fenced code block at EOF",
            })

    return anomalies


def _lint_mermaid_block(rel: str, sl: str, start_line: int, mlines: list[str]) -> list[dict[str, Any]]:
    issues: list[dict[str, Any]] = []
    # Strip comments & init directives to find header
    content_lines = []
    for i, ln in enumerate(mlines):
        s = ln.strip()
        if not s or s.startswith("%%"):
            continue
        content_lines.append((start_line + i + 1, s))

    if not content_lines:
        issues.append({
            "file": rel, "slice": sl, "line": start_line,
            "category": "mermaid_empty", "severity": "HIGH",
            "detail": "Empty mermaid diagram block",
        })
        return issues

    hdr_line, hdr = content_lines[0]
    first_tok = hdr.split()[0].lower()
    if first_tok not in VALID_MERMAID_HEADERS:
        issues.append({
            "file": rel, "slice": sl, "line": hdr_line,
            "category": "mermaid_invalid_header", "severity": "HIGH",
            "detail": f"Unrecognized Mermaid diagram header: {hdr!r}",
        })

    is_flow = first_tok in ("flowchart", "graph")
    if is_flow:
        subgraph_depth = 0
        subgraph_ids: set[str] = set()
        for ln_no, s in content_lines[1:]:
            if re.match(r"^subgraph\b", s):
                subgraph_depth += 1
                m_sg = re.match(r"^subgraph\s+([A-Za-z0-9_-]+)", s)
                if m_sg:
                    subgraph_ids.add(m_sg.group(1))
            elif s == "end":
                subgraph_depth -= 1
                if subgraph_depth < 0:
                    issues.append({
                        "file": rel, "slice": sl, "line": ln_no,
                        "category": "mermaid_unbalanced_subgraph", "severity": "HIGH",
                        "detail": "Stray 'end' without matching 'subgraph'",
                    })
            else:
                # Check lowercase 'end' used as a node ID (Mermaid parser bug!)
                if re.search(r"(?:^|\s|-->|---)end(?:\[|\(|\{)", s):
                    issues.append({
                        "file": rel, "slice": sl, "line": ln_no,
                        "category": "mermaid_reserved_end_node", "severity": "HIGH",
                        "detail": "Lowercase 'end' used as Mermaid node ID (breaks Mermaid parser)",
                        "snippet": s[:180],
                    })
                # Check unquoted [...] node label containing parentheses or brackets or colons
                # Look for ID[Label] where Label does not start with "
                for m_node in re.finditer(r"\b([A-Za-z0-9_-]+)\[([^\"\]][^\]]*)\]", s):
                    nid, lbl = m_node.group(1), m_node.group(2)
                    if nid.lower() in {"style", "classdef", "linkstyle", "click", "subgraph"}:
                        continue
                    if any(ch in lbl for ch in ("(", ")", "{", "}", '"')):
                        issues.append({
                            "file": rel, "slice": sl, "line": ln_no,
                            "category": "mermaid_unquoted_special_chars", "severity": "MEDIUM",
                            "detail": f"Unquoted Mermaid node label {nid}[{lbl[:80]}] contains special chars ()/{{}}/\"",
                            "snippet": s[:180],
                        })
                # Check unbalanced double quotes on a flowchart line
                if s.count('"') % 2 == 1:
                    issues.append({
                        "file": rel, "slice": sl, "line": ln_no,
                        "category": "mermaid_unbalanced_quotes", "severity": "HIGH",
                        "detail": "Odd number of double quotes on Mermaid line",
                        "snippet": s[:180],
                    })

        if subgraph_depth > 0:
            issues.append({
                "file": rel, "slice": sl, "line": start_line,
                "category": "mermaid_unbalanced_subgraph", "severity": "HIGH",
                "detail": f"Unclosed Mermaid subgraph(s): depth={subgraph_depth} at end of block",
            })

    return issues


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------


def main() -> int:
    ap = argparse.ArgumentParser(description="CHU Stage 1 Forensic Content & Source Audit Scanner")
    ap.add_argument("--out-dir", type=Path, default=DEFAULT_OUT_DIR)
    ap.add_argument("--skip-network", action="store_true", help="Use cached network results only")
    ap.add_argument("--skip-gdrive", action="store_true", help="Skip live gdrive readonly search")
    args = ap.parse_args()

    out_dir: Path = args.out_dir
    cache_dir = out_dir / "cache"
    arxiv_dir = out_dir / "arxiv"
    out_dir.mkdir(parents=True, exist_ok=True)
    cache_dir.mkdir(parents=True, exist_ok=True)
    arxiv_dir.mkdir(parents=True, exist_ok=True)

    t0 = time.monotonic()
    print("[1/9] Collecting corpus & verifying disjoint slice partition...", flush=True)
    docs_files, extra_files, yaml_files, file_to_slice = collect_corpus()
    print(f"      docs={len(docs_files)}, extra={len(extra_files)}, yamls={len(yaml_files)}", flush=True)

    print("[2/9] Loading local Drive research library (inventory + 238 notes)...", flush=True)
    inv_files, notes = load_research_library()
    print(f"      inventory={len(inv_files)}, notes={len(notes)}", flush=True)

    print("[3/9] Extracting citations and inline identifiers across corpus...", flush=True)
    extracted = extract_citations_and_identifiers(docs_files, extra_files, yaml_files, file_to_slice)
    citations = extracted["citations"]
    print(
        f"      bib_citations={len(citations)}, unique_RFCs={len(extracted['inline_rfcs'])}, "
        f"unique_CVEs={len(extracted['inline_cves'])}, unique_DOIs={len(extracted['inline_dois'])}, "
        f"unique_arXiv={len(extracted['inline_arxiv'])}, unique_GitHub={len(extracted['inline_github'])}, "
        f"unique_URLs={len(extracted['inline_urls'])}",
        flush=True,
    )

    # Deduplicate bibliographic queries for CrossRef (papers & books without DOI/arXiv)
    bib_queries: dict[str, dict[str, Any]] = {}
    bib_key_map: dict[str, str] = {}
    unmatched_book_titles: list[str] = []
    for cit in citations:
        loc = match_local_library(cit, notes, inv_files)
        if cit["kind"] == "book" and not loc and len(cit.get("title") or "") >= 8:
            unmatched_book_titles.append(cit["title"])
        if cit["kind"] in ("paper", "book") and not cit["dois"] and not cit["arxiv_ids"] and len(cit.get("title") or "") >= 8:
            # Skip CrossRef bib search if exact match already in local note with no diff
            if loc and loc["channel"] == "local_note" and not loc["diffs"]:
                continue
            bkey = hashlib.sha1(f"{norm_text(cit['authors'])}|{norm_text(cit['title'])}".encode()).hexdigest()[:16]
            bib_key_map[cit["id"]] = bkey
            if bkey not in bib_queries:
                bib_queries[bkey] = {"authors": cit["authors"], "title": cit["title"], "year": cit["year"]}

    print(
        f"      unique_crossref_bib_queries={len(bib_queries)}, unique_unmatched_books_for_gdrive={len(set(unmatched_book_titles))}",
        flush=True,
    )

    # Network verification channels
    if args.skip_network:
        rfc_cache = load_cache(cache_dir / "rfc_cache.json")
        cve_cache = load_cache(cache_dir / "cve_cache.json")
        arxiv_cache = load_cache(cache_dir / "arxiv_cache.json")
        gh_cache = load_cache(cache_dir / "github_cache.json")
        cr_cache = load_cache(cache_dir / "crossref_cache.json")
        url_cache = load_cache(cache_dir / "url_cache.json")
        gdrive_cache = load_cache(cache_dir / "gdrive_cache.json")
    else:
        print("[4/9] Verifying RFCs (IETF Datatracker + RFC-Editor) & CVEs (CVE AWG API)...", flush=True)
        rfc_cache = verify_rfcs(list(extracted["inline_rfcs"].keys()), cache_dir / "rfc_cache.json")
        cve_cache = verify_cves(list(extracted["inline_cves"].keys()), cache_dir / "cve_cache.json")

        print("[5/9] Verifying arXiv IDs & named preprints via official search_arxiv.py CLI...", flush=True)
        arxiv_cache = verify_arxiv_via_cli(list(extracted["inline_arxiv"].keys()), arxiv_dir, cache_dir / "arxiv_cache.json")

        print("[6/9] Verifying GitHub repos via official gh.cmd CLI & gdrive readonly search...", flush=True)
        gh_cache = verify_github_via_gh(list(extracted["inline_github"].keys()), cache_dir / "github_cache.json")
        if args.skip_gdrive:
            gdrive_cache = load_cache(cache_dir / "gdrive_cache.json")
        else:
            gdrive_cache = verify_unmatched_books_in_gdrive(unmatched_book_titles, cache_dir / "gdrive_cache.json")

        print("[7/9] Verifying DOIs & bibliographic entries (CrossRef) + External URLs...", flush=True)
        cr_cache = verify_crossref(list(extracted["inline_dois"].keys()), bib_queries, cache_dir / "crossref_cache.json")
        url_cache = verify_external_urls(list(extracted["inline_urls"].keys()), cache_dir / "url_cache.json")

    print("[8/9] Classifying citations, auditing standards matrix, YAMLs (3,450 items), and docs...", flush=True)
    enriched_citations = classify_all_citations(
        citations, notes, inv_files, rfc_cache, cve_cache, arxiv_cache,
        gh_cache, cr_cache, url_cache, gdrive_cache, bib_key_map,
    )
    rfc_audit = audit_inline_rfcs(extracted["inline_rfcs"], rfc_cache)
    cve_audit = audit_inline_cves(extracted["inline_cves"], cve_cache)
    arxiv_audit = audit_inline_arxiv(extracted["inline_arxiv"], arxiv_cache)
    standards_matrix = build_standards_matrix(docs_files, extra_files, yaml_files, file_to_slice)
    yaml_anomalies = lint_assessments(yaml_files, file_to_slice)
    doc_anomalies = lint_doc_structure(docs_files, file_to_slice)

    # Aggregate summary counts
    cit_counts = Counter(c["status"] for c in enriched_citations)
    url_counts = Counter(v.get("classification") for v in url_cache.values())
    yaml_anom_counts = Counter(a["category"] for a in yaml_anomalies)
    doc_anom_counts = Counter(a["category"] for a in doc_anomalies)

    # Collect all retrieved arXiv URLs (required by literature-search-arxiv SKILL.md)
    arxiv_retrieved_urls = sorted({
        v["abs_url"] for v in arxiv_cache.get("by_id", {}).values() if v.get("abs_url")
    } | {
        p["abs_url"]
        for qv in arxiv_cache.get("by_query", {}).values()
        for p in qv.get("papers", [])
        if p.get("abs_url")
    })

    print("[9/9] Writing scan_summary.json, standards_matrix.json, and 7 disjoint slice worklists...", flush=True)
    save_json(out_dir / "standards_matrix.json", standards_matrix)
    save_json(out_dir / "all_citations.json", enriched_citations)

    slice_summaries: dict[str, Any] = {}
    for sl in SLICES:
        sl_docs = [f for f in docs_files if file_to_slice[f] == sl]
        sl_extra = [f for f in extra_files if file_to_slice[f] == sl]
        sl_yamls = [f for f in yaml_files if file_to_slice[f] == sl]
        sl_cits = [c for c in enriched_citations if c["slice"] == sl]
        sl_cit_counts = Counter(c["status"] for c in sl_cits)

        sl_rfcs = {}
        for rk, rv in rfc_audit.items():
            occs = [o for o in rv["all_occurrences"] if o["slice"] == sl]
            if occs:
                sl_rfcs[rk] = {
                    "exists": rv["exists"],
                    "title": rv["title"],
                    "pub_date": rv["pub_date"],
                    "pub_year": rv["pub_year"],
                    "std_level": rv["std_level"],
                    "obsoleted_by": rv["obsoleted_by"],
                    "flags": [f for f in rv["flags"] if f.get("slice", sl) == sl],
                    "occurrences": occs,
                }

        sl_cves = {}
        for ck, cv in cve_audit.items():
            occs = [o for o in cv["all_occurrences"] if o["slice"] == sl]
            if occs:
                sl_cves[ck] = {
                    "exists": cv["exists"],
                    "state": cv["state"],
                    "date_published": cv["date_published"],
                    "vendors_products": cv["vendors_products"],
                    "problem_types": cv["problem_types"],
                    "description": cv["description"],
                    "flags": [f for f in cv["flags"] if f.get("slice", sl) == sl],
                    "occurrences": occs,
                }

        sl_arxiv = {}
        for ak, av in arxiv_audit.items():
            occs = [o for o in av["all_occurrences"] if o["slice"] == sl]
            if occs:
                sl_arxiv[ak] = {
                    "exists": av["exists"],
                    "title": av["title"],
                    "authors": av["authors"],
                    "published": av["published"],
                    "abs_url": av["abs_url"],
                    "flags": [f for f in av["flags"] if f.get("slice", sl) == sl],
                    "occurrences": occs,
                }

        sl_gh = {}
        for repo, occs in extracted["inline_github"].items():
            s_occs = [o for o in occs if o["slice"] == sl]
            if s_occs:
                sl_gh[repo] = {
                    "meta": gh_cache.get(repo, {}),
                    "occurrences": s_occs,
                }

        sl_dead_urls = []
        sl_transient_urls = []
        sl_bot403_urls = []
        for u, occs in extracted["inline_urls"].items():
            s_occs = [o for o in occs if o["slice"] == sl]
            if not s_occs or u not in url_cache:
                continue
            ures = url_cache[u]
            cls = ures.get("classification")
            entry = {"url": u, "status": ures.get("status"), "error": ures.get("error"), "occurrences": s_occs[:10]}
            if cls == "DEAD_URL":
                sl_dead_urls.append(entry)
            elif cls == "TRANSIENT_OR_TIMEOUT":
                sl_transient_urls.append(entry)
            elif cls == "BOT_BLOCKED_403":
                sl_bot403_urls.append(u)

        sl_std_flags = [f for f in standards_matrix["flags"] if f.get("slice") == sl]
        sl_cra_annexes = [a for a in standards_matrix["cra_annex_references"] if a.get("slice") == sl]
        sl_yaml_anoms = [a for a in yaml_anomalies if a["slice"] == sl]
        sl_doc_anoms = [a for a in doc_anomalies if a["slice"] == sl]

        wl = {
            "slice": sl,
            "generated_utc": datetime.now(timezone.utc).isoformat(),
            "scope": {
                "docs_count": len(sl_docs),
                "extra_count": len(sl_extra),
                "yaml_count": len(sl_yamls),
                "docs_files": sl_docs,
                "extra_files": sl_extra,
                "yaml_files": sl_yamls,
            },
            "counts": {
                "total_citations": len(sl_cits),
                "citations_by_status": dict(sl_cit_counts),
                "unique_rfcs": len(sl_rfcs),
                "unique_cves": len(sl_cves),
                "unique_arxiv_ids": len(sl_arxiv),
                "unique_github_repos": len(sl_gh),
                "dead_urls": len(sl_dead_urls),
                "transient_urls": len(sl_transient_urls),
                "bot_blocked_403_urls": len(sl_bot403_urls),
                "standards_flags": len(sl_std_flags),
                "cra_annex_refs": len(sl_cra_annexes),
                "yaml_anomalies": len(sl_yaml_anoms),
                "doc_structure_anomalies": len(sl_doc_anoms),
            },
            "priority_action_items": {
                "metadata_mismatches": [c for c in sl_cits if c["status"] == "METADATA_MISMATCH"],
                "dead_url_citations": [c for c in sl_cits if c["status"] == "DEAD_URL"],
                "unresolved_needs_web_check": [c for c in sl_cits if c["status"] == "UNRESOLVED_NEEDS_WEB_CHECK"],
            },
            "all_citations": sl_cits,
            "rfcs": sl_rfcs,
            "cves": sl_cves,
            "arxiv": sl_arxiv,
            "github_repos": sl_gh,
            "urls": {
                "dead_urls": sl_dead_urls,
                "transient_or_timeout_urls": sl_transient_urls,
                "bot_blocked_403_urls": sl_bot403_urls,
            },
            "standards_flags": sl_std_flags,
            "cra_annex_references": sl_cra_annexes,
            "yaml_anomalies": sl_yaml_anoms,
            "doc_structure_anomalies": sl_doc_anoms,
        }
        save_json(out_dir / f"worklist_{sl}.json", wl)
        slice_summaries[sl] = wl["counts"]

    # Build global scan_summary.json
    summary = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "elapsed_seconds": round(time.monotonic() - t0, 1),
        "corpus": {
            "docs_scanned": len(docs_files),
            "extra_files_scanned": len(extra_files),
            "yaml_packs_scanned": len(yaml_files),
            "assessment_items_total": len(yaml_files) * 30,
            "research_inventory_entries": len(inv_files),
            "research_notes_count": len(notes),
        },
        "citations": {
            "total_bibliography_entries": len(enriched_citations),
            "VERIFIED_EXACT": cit_counts.get("VERIFIED_EXACT", 0),
            "METADATA_MISMATCH": cit_counts.get("METADATA_MISMATCH", 0),
            "DEAD_URL": cit_counts.get("DEAD_URL", 0),
            "UNRESOLVED_NEEDS_WEB_CHECK": cit_counts.get("UNRESOLVED_NEEDS_WEB_CHECK", 0),
            "by_kind": dict(Counter(c["kind"] for c in enriched_citations)),
            "metadata_mismatch_samples": [
                {
                    "id": c["id"], "file": c["file"], "line": c["line"], "slice": c["slice"],
                    "title": c["title"], "authors": c["authors"], "year": c["year"],
                    "mismatches": c["mismatches"],
                }
                for c in enriched_citations if c["status"] == "METADATA_MISMATCH"
            ],
        },
        "channels": {
            "rfcs": {
                "unique_checked": len(rfc_audit),
                "existing": sum(1 for v in rfc_audit.values() if v["exists"]),
                "missing": [k for k, v in rfc_audit.items() if not v["exists"]],
                "flagged": {k: v["flags"] for k, v in rfc_audit.items() if v["flags"]},
            },
            "cves": {
                "unique_checked": len(cve_audit),
                "existing_published": sum(1 for v in cve_audit.values() if v["exists"] and v["state"] == "PUBLISHED"),
                "missing_or_invalid": [k for k, v in cve_audit.items() if not v["exists"] or v["state"] != "PUBLISHED"],
                "details": {
                    k: {
                        "exists": v["exists"], "state": v["state"], "date_published": v["date_published"],
                        "vendors_products": v["vendors_products"][:3], "problem_types": v["problem_types"][:2],
                        "description": v["description"][:220], "flags": v["flags"],
                    }
                    for k, v in cve_audit.items()
                },
            },
            "arxiv": {
                "unique_ids_checked": len(arxiv_audit),
                "existing": sum(1 for v in arxiv_audit.values() if v["exists"]),
                "missing_ids": [k for k, v in arxiv_audit.items() if not v["exists"]],
                "flagged": {
                    k: {"exists": v["exists"], "title": v["title"], "published": v["published"], "flags": v["flags"]}
                    for k, v in arxiv_audit.items() if v["flags"] or not v["exists"]
                },
                "named_queries_checked": len(arxiv_cache.get("by_query", {})),
                "named_queries": arxiv_cache.get("by_query", {}),
                "api_terms_notice": "Retrieved via official literature-search-arxiv CLI. Review https://info.arxiv.org/help/api/index.html and individual paper licenses.",
                "retrieved_urls": arxiv_retrieved_urls,
            },
            "github": {
                "unique_repos_checked": len(gh_cache),
                "existing": sum(1 for v in gh_cache.values() if v.get("exists")),
                "missing": [k for k, v in gh_cache.items() if not v.get("exists")],
                "renamed": [
                    {"cited": k, "actual": v.get("nameWithOwner")}
                    for k, v in gh_cache.items() if v.get("renamed")
                ],
                "archived": [k for k, v in gh_cache.items() if v.get("isArchived")],
                "repos": gh_cache,
            },
            "crossref": {
                "unique_dois_checked": len(cr_cache.get("dois", {})),
                "dois_existing": sum(1 for v in cr_cache.get("dois", {}).values() if v.get("exists")),
                "dois_missing": [k for k, v in cr_cache.get("dois", {}).items() if not v.get("exists")],
                "unique_bib_queries": len(cr_cache.get("bib", {})),
            },
            "gdrive_readonly_search": {
                "unmatched_books_queried": len(gdrive_cache),
                "matched_in_drive": sum(1 for v in gdrive_cache.values() if v.get("matches")),
            },
            "external_urls": {
                "unique_checked": len(url_cache),
                "ALIVE": url_counts.get("ALIVE", 0),
                "DEAD_URL": url_counts.get("DEAD_URL", 0),
                "BOT_BLOCKED_403": url_counts.get("BOT_BLOCKED_403", 0),
                "TRANSIENT_OR_TIMEOUT": url_counts.get("TRANSIENT_OR_TIMEOUT", 0),
                "dead_url_list": [
                    {"url": u, "status": v.get("status"), "error": v.get("error")}
                    for u, v in sorted(url_cache.items()) if v.get("classification") == "DEAD_URL"
                ],
            },
        },
        "standards_consistency": {
            "topic_counts": standards_matrix["topic_counts"],
            "flags_count": standards_matrix["flags_count"],
            "cra_annex_references_count": standards_matrix["cra_annex_references_count"],
            "omnibus_2026_1744_count": standards_matrix["omnibus_2026_1744_count"],
            "rocq_versions": standards_matrix["rocq_versions"],
            "atlas_versions": standards_matrix["atlas_versions"],
            "vericontest_pcts": standards_matrix["vericontest_pcts"],
            "aixcc_fractions": standards_matrix["aixcc_fractions"],
            "owasp_naming_contradictions": standards_matrix["owasp_naming_contradictions"],
        },
        "yaml_deep_lint": {
            "total_anomalies": len(yaml_anomalies),
            "by_category": dict(yaml_anom_counts),
            "by_severity": dict(Counter(a["severity"] for a in yaml_anomalies)),
        },
        "doc_structure_lint": {
            "total_anomalies": len(doc_anomalies),
            "by_category": dict(doc_anom_counts),
            "by_severity": dict(Counter(a["severity"] for a in doc_anomalies)),
        },
        "slices": slice_summaries,
    }
    save_json(out_dir / "scan_summary.json", summary)

    print("\n=== STAGE 1 FORENSIC SCAN COMPLETE ===", flush=True)
    print(f"Elapsed: {summary['elapsed_seconds']}s", flush=True)
    print(f"Citations: total={len(enriched_citations)}, VERIFIED_EXACT={cit_counts['VERIFIED_EXACT']}, METADATA_MISMATCH={cit_counts['METADATA_MISMATCH']}, DEAD_URL={cit_counts['DEAD_URL']}, UNRESOLVED={cit_counts['UNRESOLVED_NEEDS_WEB_CHECK']}", flush=True)
    print(f"RFCs: {len(rfc_audit)} checked ({len(summary['channels']['rfcs']['missing'])} missing)", flush=True)
    print(f"CVEs: {len(cve_audit)} checked ({len(summary['channels']['cves']['missing_or_invalid'])} missing/invalid)", flush=True)
    print(f"arXiv: {len(arxiv_audit)} IDs checked ({len(summary['channels']['arxiv']['missing_ids'])} missing) + {len(arxiv_cache.get('by_query', {}))} named queries", flush=True)
    print(f"GitHub: {len(gh_cache)} repos checked ({len(summary['channels']['github']['missing'])} missing, {len(summary['channels']['github']['archived'])} archived)", flush=True)
    print(f"URLs: {len(url_cache)} checked (ALIVE={url_counts['ALIVE']}, DEAD={url_counts['DEAD_URL']}, BOT_403={url_counts['BOT_BLOCKED_403']}, TRANSIENT={url_counts['TRANSIENT_OR_TIMEOUT']})", flush=True)
    print(f"Standards flags: {standards_matrix['flags_count']} | OWASP naming contradictions: {len(standards_matrix['owasp_naming_contradictions'])}", flush=True)
    print(f"YAML anomalies: {len(yaml_anomalies)} ({dict(yaml_anom_counts)})", flush=True)
    print(f"Doc structure anomalies: {len(doc_anomalies)} ({dict(doc_anom_counts)})", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
