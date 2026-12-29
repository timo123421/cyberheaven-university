#!/usr/bin/env python3
"""
CyberHeaven University (CHU) — LMS Common Cartridge v1.3 (.imscc) Exporter.

Generates a Canvas / Moodle / Blackboard / Sakai importable IMS Common Cartridge
archive at `dist/chu-open-campus.imscc` (gitignored build artifact; can be
attached to a GitHub Release) containing:
  - `imsmanifest.xml` organizing all 115 units across B.Sc., Gates, Electives, EAC, M.Sc.
  - Web links to live Open Campus syllabi and interactive assessment studios
  - Practice MCQ quizzes exported as IMS QTI 1.2 XML (NO exam answer keys!)
  - Five-Phase Signature Lab assignment briefs as clean HTML resources

Usage:
  python scripts/export_imscc.py --allow-partial
  python scripts/export_imscc.py --paths assessments/src/mth-121.yaml --check
  python scripts/export_imscc.py --check
"""
from __future__ import annotations

import argparse
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_PATH = REPO_ROOT / "registry" / "courses.yaml"
SRC_DIR = REPO_ROOT / "assessments" / "src"
PUBLIC_DATA_DIR = REPO_ROOT / "docs" / "campus" / "data"
OUT_PATH = REPO_ROOT / "dist" / "chu-open-campus.imscc"
SITE_BASE = "https://timo123421.github.io/cyberheaven-university"
NS_IMSC = {"imscp": "http://www.imsglobal.org/xsd/imsccv1p3/imscp_v1p1"}
EXAM_ITEM_IDENT_RE = re.compile(r'ident="[^"]+_e\d+"')


def make_weblink_xml(title: str, url: str) -> str:
    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<webLink xmlns="http://www.imsglobal.org/xsd/imsccv1p3/imswl_v1p3">\n'
        f"  <title>{html.escape(title)}</title>\n"
        f'  <url href="{html.escape(url, quote=True)}" target="_blank"/>\n'
        "</webLink>\n"
    )


def make_practice_qti_xml(code: str, title: str, practice_items: list[dict[str, Any]]) -> str:
    """Emit standard IMS QTI 1.2 practice quiz (contains practice items ONLY; NEVER exam keys)."""
    slug = code.lower().replace("-", "_")
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2">',
        f'  <assessment ident="chu_practice_{slug}" title="{html.escape(code)} Practice Quiz — {html.escape(title)}">',
        "    <qtimetadata>",
        "      <qtimetadatafield><fieldlabel>cc_profile</fieldlabel><fieldentry>cc.exam.v0p1</fieldentry></qtimetadatafield>",
        "    </qtimetadata>",
        f'    <section ident="sec_{slug}">',
    ]
    for item in practice_items:
        iid = f"{slug}_{item['id']}"
        correct_id = f"{iid}_opt_{int(item['answer'])}"
        lines.extend(
            [
                f'      <item ident="{iid}" title="{html.escape(code)} {html.escape(item["id"])}">',
                "        <itemmetadata><qtimetadata><qtimetadatafield>"
                "<fieldlabel>cc_profile</fieldlabel><fieldentry>cc.multiple_choice.v0p1</fieldentry>"
                "</qtimetadatafield></qtimetadata></itemmetadata>",
                "        <presentation>",
                f'          <material><mattext texttype="text/plain">{html.escape(item["prompt"])}</mattext></material>',
                f'          <response_lid ident="resp_{iid}" rcardinality="Single">',
                "            <render_choice>",
            ]
        )
        for oidx, opt in enumerate(item["options"]):
            oid = f"{iid}_opt_{oidx}"
            lines.append(
                f'              <response_label ident="{oid}"><material>'
                f'<mattext texttype="text/plain">{html.escape(opt)}</mattext></material></response_label>'
            )
        lines.extend(
            [
                "            </render_choice>",
                "          </response_lid>",
                "        </presentation>",
                "        <resprocessing>",
                '          <outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes>',
                '          <respcondition continue="No">',
                f'            <conditionvar><varequal respident="resp_{iid}">{correct_id}</varequal></conditionvar>',
                '            <setvar action="Set" varname="SCORE">100</setvar>',
                f'            <displayfeedback feedbacktype="Response" linkrefid="fb_{iid}"/>',
                "          </respcondition>",
                "        </resprocessing>",
                f'        <itemfeedback ident="fb_{iid}"><flow_mat><material>'
                f'<mattext texttype="text/plain">{html.escape(item["explanation"])}</mattext>'
                "</material></flow_mat></itemfeedback>",
                "      </item>",
            ]
        )
    lines.extend(["    </section>", "  </assessment>", "</questestinterop>", ""])
    return "\n".join(lines)


def make_assignment_html(code: str, title: str, asgn: dict[str, Any], campus_url: str) -> str:
    delivs = "".join(f"<li><code>{html.escape(d)}</code></li>" for d in asgn["deliverables"])
    heads = "".join(f"<li><code>{html.escape(h)}</code></li>" for h in asgn["report_headings"])
    rubric_rows = "".join(
        f"<tr><td>{html.escape(r['criterion'])}</td><td>{r['weight']}%</td></tr>"
        for r in asgn["rubric"]
    )
    return (
        "<!DOCTYPE html>\n<html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>{html.escape(code)} Assignment</title></head><body>\n"
        f"<h1>{html.escape(code)}: {html.escape(asgn['title'])}</h1>\n"
        f"<p><strong>Course:</strong> {html.escape(title)}</p>\n"
        f"<p>{html.escape(asgn['brief'])}</p>\n"
        f"<h2>Required Deliverables</h2><ul>{delivs}</ul>\n"
        f"<h2>Required Five-Phase Report Headings (min {int(asgn['min_report_words'])} words)</h2><ul>{heads}</ul>\n"
        f"<h2>Grading Rubric (100%)</h2><table border=\"1\"><tr><th>Criterion</th><th>Weight</th></tr>{rubric_rows}</table>\n"
        f"<p><a href=\"{html.escape(campus_url, quote=True)}\">Submit &amp; earn a verifiable certificate on CyberHeaven Open Campus</a></p>\n"
        "<p><em>Disclaimer: CyberHeaven University Open Curriculum — not a state-accredited academic degree or official academic credit.</em></p>\n"
        "</body></html>\n"
    )


def group_name(c: dict[str, Any]) -> str:
    prog = c["program"]
    if prog == "bsc":
        return f"B.Sc. ASCE — Year {(int(c['semester']) + 1) // 2}"
    if prog == "gate":
        return "B.Sc. Qualifying Gates (I-IV)"
    if prog == "elective":
        return "B.Sc. Technical Electives"
    if prog == "eac":
        return "Optional ABET EAC Physics Track"
    if c.get("track"):
        return f"M.Sc. FCAD — Track {c['track']}"
    if c["discipline"] == "MSC-SEM":
        return "M.Sc. FCAD — Cross-Track Seminars"
    if c["discipline"] == "MSC-CAP":
        return "M.Sc. FCAD — Residency & Thesis"
    return "M.Sc. FCAD — Bridge & Core"


def verify_imscc_archive(
    archive_path: Path,
    loaded_sources: list[tuple[dict[str, Any], dict[str, Any]]] | None = None,
) -> list[str]:
    """Validate an exported .imscc ZIP for structural integrity, valid XML, and zero exam key leakage."""
    errors: list[str] = []
    if not archive_path.exists():
        return [f"Archive does not exist: {archive_path}"]

    with zipfile.ZipFile(archive_path, "r") as zf:
        bad = zf.testzip()
        if bad is not None:
            errors.append(f"Corrupt ZIP member: {bad}")
        names = set(zf.namelist())
        if "imsmanifest.xml" not in names:
            return errors + ["Missing imsmanifest.xml in cartridge root"]

        try:
            manifest_root = ET.fromstring(zf.read("imsmanifest.xml"))
        except ET.ParseError as exc:
            return errors + [f"Malformed imsmanifest.xml: {exc}"]

        declared_res_ids: set[str] = set()
        for res in manifest_root.findall(".//imscp:resource", NS_IMSC):
            rid = res.attrib.get("identifier", "")
            if rid:
                declared_res_ids.add(rid)
            for fnode in res.findall("imscp:file", NS_IMSC):
                href = fnode.attrib.get("href", "")
                if href not in names:
                    errors.append(f"Manifest references missing ZIP member: {href}")

        for item in manifest_root.findall(".//imscp:item", NS_IMSC):
            ref = item.attrib.get("identifierref")
            if ref and ref not in declared_res_ids:
                errors.append(f"Manifest item {item.attrib.get('identifier')} references unknown resource {ref}")

        all_text_blobs: list[tuple[str, str]] = []
        for member in sorted(names):
            raw = zf.read(member).decode("utf-8", errors="replace")
            all_text_blobs.append((member, raw))
            if member.endswith(".xml"):
                try:
                    ET.fromstring(raw)
                except ET.ParseError as exc:
                    errors.append(f"Malformed XML member {member}: {exc}")
                if EXAM_ITEM_IDENT_RE.search(raw):
                    errors.append(f"EXAM ITEM IDENT LEAK detected in {member}")
            elif member.endswith(".html"):
                if "not a state-accredited academic degree" not in raw.lower():
                    errors.append(f"Missing non-accredited disclaimer in {member}")

        # Cross-check that NO exam item prompt from loaded sources appears anywhere inside the cartridge
        if loaded_sources:
            combined = "\n".join(body for _, body in all_text_blobs)
            for c, src in loaded_sources:
                practice_prompts = {str(p.get("prompt", "")).strip() for p in src.get("practice", [])}
                for eitem in (src.get("exam") or {}).get("items", []):
                    eprompt = str(eitem.get("prompt", "")).strip()
                    if eprompt and eprompt not in practice_prompts and html.escape(eprompt) in combined:
                        errors.append(
                            f"EXAM PROMPT LEAK: {c['code']} {eitem.get('id')} prompt appeared in .imscc archive"
                        )

    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description="Export CHU Open Campus as IMS Common Cartridge v1.3 (.imscc).")
    parser.add_argument("--allow-partial", action="store_true", help="Export currently available valid assessment YAMLs.")
    parser.add_argument(
        "--paths",
        nargs="+",
        type=Path,
        default=None,
        help="Export only the specified assessment YAML path(s).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate the generated .imscc archive (ZIP integrity, manifest refs, XML validity, zero exam leaks).",
    )
    parser.add_argument(
        "--verify-only",
        action="store_true",
        help="Verify an existing dist/chu-open-campus.imscc without rebuilding it.",
    )
    args = parser.parse_args()

    if args.verify_only:
        errs = verify_imscc_archive(OUT_PATH)
        if errs:
            for e in errs:
                print(f"ERROR: {e}", file=sys.stderr)
            return 1
        print(f"IMSCC CHECK PASSED: {OUT_PATH.relative_to(REPO_ROOT)} verified (0 errors, 0 exam leaks).")
        return 0

    reg = yaml.safe_load(REGISTRY_PATH.read_text(encoding="utf-8"))
    courses: list[dict[str, Any]] = reg["courses"]
    by_code = {c["code"].upper(): c for c in courses}

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    grouped: dict[str, list[tuple[dict[str, Any], dict[str, Any]]]] = defaultdict(list)
    loaded_sources: list[tuple[dict[str, Any], dict[str, Any]]] = []
    missing: list[str] = []
    parse_errors: list[str] = []

    if args.paths:
        target_paths = [p if p.is_absolute() else (REPO_ROOT / p) for p in args.paths]
        for src_p in target_paths:
            if not src_p.exists():
                parse_errors.append(f"File not found: {src_p}")
                continue
            try:
                src = yaml.safe_load(src_p.read_text(encoding="utf-8"))
            except yaml.YAMLError as exc:
                parse_errors.append(f"YAML parse error in {src_p.name}: {exc}")
                continue
            code = str((src or {}).get("code", "")).upper()
            if code not in by_code:
                parse_errors.append(f"Unknown course code {code!r} in {src_p.name}")
                continue
            c = by_code[code]
            grouped[group_name(c)].append((c, src))
            loaded_sources.append((c, src))
    else:
        for c in courses:
            slug = c["code"].lower()
            src_p = SRC_DIR / f"{slug}.yaml"
            pub_p = PUBLIC_DATA_DIR / f"{slug}.json"
            if src_p.exists():
                try:
                    src = yaml.safe_load(src_p.read_text(encoding="utf-8"))
                except yaml.YAMLError as exc:
                    parse_errors.append(f"YAML parse error in {src_p.relative_to(REPO_ROOT)}: {exc}")
                    continue
            elif pub_p.exists():
                # Public-branch fallback: docs/campus/data/<code>.json already carries the practice quiz
                # (answers are public by design), the assignment spec and answer-free exam prompts, which is
                # everything the cartridge needs. Exam keys never exist in this file.
                try:
                    src = json.loads(pub_p.read_text(encoding="utf-8"))
                except json.JSONDecodeError as exc:
                    parse_errors.append(f"JSON parse error in {pub_p.relative_to(REPO_ROOT)}: {exc}")
                    continue
            else:
                missing.append(c["code"])
                continue
            grouped[group_name(c)].append((c, src))
            loaded_sources.append((c, src))

    if parse_errors:
        for e in parse_errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    if missing and not args.allow_partial and not args.paths:
        print(f"ERROR: Missing {len(missing)}/115 assessment YAML(s) for IMSCC export.", file=sys.stderr)
        return 1

    manifest_items: list[str] = []
    manifest_resources: list[str] = []
    zip_entries: dict[str, str] = {}
    exported = 0

    for g_idx, (g_title, pair_list) in enumerate(grouped.items(), start=1):
        manifest_items.append(f'      <item identifier="mod_{g_idx}"><title>{html.escape(g_title)}</title>')
        for c, src in pair_list:
            code = c["code"]
            slug = code.lower()
            ident = slug.replace("-", "_")
            syll_url = f"{SITE_BASE}/{c['path'].removeprefix('docs/').removesuffix('.md')}/"
            campus_url = f"{SITE_BASE}/campus/courses/{slug}/"

            wl_syll_path = f"weblinks/{slug}_syllabus.xml"
            wl_camp_path = f"weblinks/{slug}_campus.xml"
            qti_path = f"qti/{slug}_practice.xml"
            asgn_path = f"assignments/{slug}_assignment.html"

            zip_entries[wl_syll_path] = make_weblink_xml(f"{code} Syllabus — {c['title']}", syll_url)
            zip_entries[wl_camp_path] = make_weblink_xml(f"{code} Open Campus Exam & Studio", campus_url)
            zip_entries[qti_path] = make_practice_qti_xml(code, c["title"], src["practice"])
            zip_entries[asgn_path] = make_assignment_html(code, c["title"], src["assignment"], campus_url)

            manifest_items.extend(
                [
                    f'        <item identifier="unit_{ident}"><title>{html.escape(code)}: {html.escape(c["title"])}</title>',
                    f'          <item identifier="i_syll_{ident}" identifierref="r_syll_{ident}"><title>Syllabus</title></item>',
                    f'          <item identifier="i_qti_{ident}" identifierref="r_qti_{ident}"><title>Practice Quiz (10 MCQ)</title></item>',
                    f'          <item identifier="i_asgn_{ident}" identifierref="r_asgn_{ident}"><title>Five-Phase Lab Assignment</title></item>',
                    f'          <item identifier="i_camp_{ident}" identifierref="r_camp_{ident}"><title>Graded Exam &amp; Certificate Portal</title></item>',
                    "        </item>",
                ]
            )
            manifest_resources.extend(
                [
                    f'    <resource identifier="r_syll_{ident}" type="imswl_xmlv1p3"><file href="{wl_syll_path}"/></resource>',
                    f'    <resource identifier="r_camp_{ident}" type="imswl_xmlv1p3"><file href="{wl_camp_path}"/></resource>',
                    f'    <resource identifier="r_qti_{ident}" type="imsqti_xmlv1p2/imscc_xmlv1p3/assessment"><file href="{qti_path}"/></resource>',
                    f'    <resource identifier="r_asgn_{ident}" type="webcontent"><file href="{asgn_path}"/></resource>',
                ]
            )
            exported += 1
        manifest_items.append("      </item>")

    manifest_xml = "\n".join(
        [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<manifest identifier="chu_open_campus_v1_1" xmlns="http://www.imsglobal.org/xsd/imsccv1p3/imscp_v1p1">',
            "  <metadata>",
            "    <schema>IMS Common Cartridge</schema>",
            "    <schemaversion>1.3.0</schemaversion>",
            "  </metadata>",
            "  <organizations>",
            '    <organization identifier="org_chu" structure="rooted-hierarchy">',
            '      <item identifier="root"><title>CyberHeaven University — Open Campus Curriculum (Edition v1.1)</title>',
            *manifest_items,
            "      </item>",
            "    </organization>",
            "  </organizations>",
            "  <resources>",
            *manifest_resources,
            "  </resources>",
            "</manifest>",
            "",
        ]
    )
    # Validate XML well-formedness before writing archive
    ET.fromstring(manifest_xml)
    for zpath, zbody in zip_entries.items():
        if zpath.endswith(".xml"):
            ET.fromstring(zbody)

    with zipfile.ZipFile(OUT_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("imsmanifest.xml", manifest_xml)
        for zpath, zbody in sorted(zip_entries.items()):
            zf.writestr(zpath, zbody)

    size_kb = OUT_PATH.stat().st_size / 1024.0
    print(f"Exported IMS Common Cartridge v1.3: {OUT_PATH.relative_to(REPO_ROOT)} ({exported} courses, {size_kb:.1f} KB, 0 exam keys included).")

    if args.check:
        errs = verify_imscc_archive(OUT_PATH, loaded_sources=loaded_sources)
        if errs:
            for e in errs:
                print(f"CHECK ERROR: {e}", file=sys.stderr)
            return 1
        print(f"IMSCC CHECK PASSED: {OUT_PATH.relative_to(REPO_ROOT)} ({exported} courses, valid ZIP/XML/refs, 0 exam leaks).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
