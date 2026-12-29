"""Official vector SVG certificate renderer for CyberHeaven University Open Campus.

Embeds `@art`'s official `docs/assets/brand/certificate-frame.svg` (`1200x850`) and
`docs/assets/brand/chu-seal.svg` (`200x200` placed in the bottom-center seal cradle at
`x=542, y=604, width=116, height=116`), renders a crisp pure-vector QR code linking to
`https://timo123421.github.io/cyberheaven-university/campus/verify/?id=<cert_id>`,
strictly XML-escapes all learner-controlled fields (enforcing `<= 80` char display name),
and embeds the mandatory non-accredited Open Curriculum disclaimer.
"""
from __future__ import annotations

import html
import re
import textwrap
import xml.etree.ElementTree as ET
from pathlib import Path

import qrcode

from ._shadow import DEFAULT_SITE_BASE_URL, MANDATORY_DISCLAIMER, REPO_ROOT

MAX_DISPLAY_NAME_LEN = 80
_CONTROL_CHARS_RE = re.compile(r"[\x00-\x1f\x7f]")
_SVG_TAG_OPEN_RE = re.compile(r"^\s*<svg\b[^>]*>", re.DOTALL)
_SVG_TAG_CLOSE_RE = re.compile(r"</svg>\s*$", re.DOTALL)


def sanitize_display_name(raw_name: str) -> str:
    """Normalize whitespace, strip control characters, and enforce <= 80 character limit."""
    cleaned = _CONTROL_CHARS_RE.sub("", str(raw_name or ""))
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    if not cleaned:
        raise ValueError("Display name must be non-empty")
    if len(cleaned) > MAX_DISPLAY_NAME_LEN:
        cleaned = cleaned[:MAX_DISPLAY_NAME_LEN].rstrip()
    return cleaned


def _xml_escape(text: str) -> str:
    cleaned = _CONTROL_CHARS_RE.sub("", str(text))
    return html.escape(cleaned, quote=True)


def _strip_outer_svg(svg_text: str) -> str:
    inner = _SVG_TAG_OPEN_RE.sub("", svg_text.strip(), count=1)
    inner = _SVG_TAG_CLOSE_RE.sub("", inner, count=1)
    return inner.strip()


def _fallback_frame_inner() -> str:
    return """
  <rect x="0" y="0" width="1200" height="850" fill="#0B132B"/>
  <rect x="28" y="28" width="1144" height="794" fill="none" stroke="#F59E0B" stroke-width="3"/>
  <rect x="44" y="44" width="1112" height="762" fill="none" stroke="#00B4D8" stroke-width="1.2"/>
  <text x="600" y="152" text-anchor="middle" font-family="Georgia, serif" font-size="26" font-weight="700" letter-spacing="6" fill="#F59E0B">CYBERHEAVEN UNIVERSITY</text>
  <line x1="210" y1="196" x2="990" y2="196" stroke="#00B4D8" stroke-width="1.6"/>
  <line x1="110" y1="688" x2="430" y2="688" stroke="#94A3B8" stroke-width="1.2"/>
  <rect x="945" y="586" width="130" height="130" rx="6" fill="#0B132B" stroke="#00B4D8" stroke-width="1.4"/>
  <line x1="110" y1="744" x2="1090" y2="744" stroke="#94A3B8" stroke-opacity="0.35" stroke-width="1"/>
"""


def _fallback_seal_inner() -> str:
    return """
  <circle cx="100" cy="100" r="92" fill="#0B132B" stroke="#F59E0B" stroke-width="4"/>
  <circle cx="100" cy="100" r="74" fill="none" stroke="#00B4D8" stroke-width="2"/>
  <polygon points="100,45 140,100 100,155 60,100" fill="#F59E0B" fill-opacity="0.85"/>
"""


def _render_qr_svg_group(url: str, x: float = 953.0, y: float = 594.0, size: float = 114.0) -> str:
    """Generate a compact vector SVG QR code inside `@art`'s bottom-right QR anchor box."""
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=1,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    matrix = qr.get_matrix()
    n = len(matrix)
    cell = size / n

    path_cmds: list[str] = []
    for r_idx, row in enumerate(matrix):
        ry = y + r_idx * cell
        for c_idx, dark in enumerate(row):
            if dark:
                rx = x + c_idx * cell
                path_cmds.append(f"M{rx:.2f},{ry:.2f}h{cell + 0.05:.2f}v{cell + 0.05:.2f}h-{cell + 0.05:.2f}z")

    d_attr = "".join(path_cmds)
    return (
        f'<g id="cert-qr" aria-label="Verification QR Code">'
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" rx="3" fill="#FFFFFF"/>'
        f'<path d="{d_attr}" fill="#0B132B"/>'
        f'<text x="{x + size / 2:.1f}" y="{y + size + 22:.1f}" text-anchor="middle" '
        f'font-family="Segoe UI, Helvetica Neue, Arial, sans-serif" font-size="9.5" '
        f'font-weight="600" letter-spacing="1.6" fill="#94A3B8">SCAN TO VERIFY</text>'
        f"</g>"
    )


def render_certificate_svg(
    *,
    cert_id: str,
    display_name: str,
    github_login: str,
    achievement_code: str,
    achievement_title: str,
    credential_kind: str = "course",
    issued_date: str,
    score_text: str | None = None,
    verify_url: str | None = None,
    brand_dir: Path | None = None,
) -> str:
    """Render a standalone, XML-safe, print-ready CHU Open Campus SVG certificate."""
    safe_name = sanitize_display_name(display_name)
    safe_login = _CONTROL_CHARS_RE.sub("", github_login).strip()
    safe_code = _CONTROL_CHARS_RE.sub("", achievement_code).strip().upper()
    safe_cert_id = _CONTROL_CHARS_RE.sub("", cert_id).strip()
    safe_date = _CONTROL_CHARS_RE.sub("", issued_date).strip()
    url = verify_url or f"{DEFAULT_SITE_BASE_URL}/campus/verify/?id={safe_cert_id}"

    bdir = brand_dir if brand_dir is not None else (REPO_ROOT / "docs" / "assets" / "brand")
    frame_path = bdir / "certificate-frame.svg"
    seal_path = bdir / "chu-seal.svg"

    frame_inner = (
        _strip_outer_svg(frame_path.read_text(encoding="utf-8"))
        if frame_path.exists()
        else _fallback_frame_inner()
    )
    seal_inner = (
        _strip_outer_svg(seal_path.read_text(encoding="utf-8"))
        if seal_path.exists()
        else _fallback_seal_inner()
    )

    kind_labels = {
        "course": "CERTIFICATE OF COURSE COMPLETION",
        "year": "CERTIFICATE OF ACADEMIC YEAR COMPLETION",
        "program": "CERTIFICATE OF PROGRAM COMPLETION",
        "honors": "INTEGRATED HONORS COMPLETION CERTIFICATE",
        "endorsement": "TECHNICAL TRACK ENDORSEMENT CERTIFICATE",
    }
    heading_label = kind_labels.get(credential_kind, "CERTIFICATE OF COMPLETION")

    # Dynamically scale learner name font size so up to 80 characters fits comfortably inside x=110..1090
    if len(safe_name) <= 28:
        name_font_size = 44
    elif len(safe_name) <= 46:
        name_font_size = 34
    else:
        name_font_size = 24

    title_lines = textwrap.wrap(achievement_title.strip(), width=58)[:2]
    if len(title_lines) == 1:
        title_svg = (
            f'<text x="600" y="454" text-anchor="middle" font-family="Georgia, Times New Roman, serif" '
            f'font-size="25" font-weight="700" fill="#F8FAFC">{_xml_escape(title_lines[0])}</text>'
        )
        score_y = 496
    else:
        title_svg = (
            f'<text x="600" y="440" text-anchor="middle" font-family="Georgia, Times New Roman, serif" '
            f'font-size="22" font-weight="700" fill="#F8FAFC">{_xml_escape(title_lines[0])}</text>\n'
            f'    <text x="600" y="470" text-anchor="middle" font-family="Georgia, Times New Roman, serif" '
            f'font-size="22" font-weight="700" fill="#F8FAFC">{_xml_escape(title_lines[1])}</text>'
        )
        score_y = 510

    score_svg = ""
    if score_text:
        score_svg = (
            f'<text x="600" y="{score_y}" text-anchor="middle" '
            f'font-family="Segoe UI, Helvetica Neue, Arial, sans-serif" font-size="14" '
            f'font-weight="600" letter-spacing="1.2" fill="#00B4D8">{_xml_escape(score_text)}</text>'
        )

    # Split exact mandatory disclaimer cleanly across 2 balanced lines inside y=766..788
    disc_line1 = (
        "Certificate of Completion \u2014 CyberHeaven University Open Curriculum. "
        "Attests successful completion of this course's online assessment."
    )
    disc_line2 = "Not an accredited academic degree or official academic credit."
    # Verify lossless preservation of mandatory disclaimer text
    assert f"{disc_line1} {disc_line2}" == MANDATORY_DISCLAIMER

    qr_group = _render_qr_svg_group(url)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 850" width="1200" height="850" role="img" aria-label="CyberHeaven University Certificate of Completion for {_xml_escape(safe_name)}">
  <!-- Official CyberHeaven University Certificate Frame -->
  {frame_inner}

  <!-- Learner & Achievement Content Zone (y=220..565) -->
  <g id="cert-content">
    <text x="600" y="246" text-anchor="middle" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif" font-size="15" font-weight="700" letter-spacing="4.2" fill="#00B4D8">{_xml_escape(heading_label)}</text>
    <text x="600" y="284" text-anchor="middle" font-family="Georgia, Times New Roman, serif" font-size="16" font-style="italic" fill="#CBD5E1">This certifies that</text>

    <text x="600" y="344" text-anchor="middle" font-family="Georgia, Times New Roman, serif" font-size="{name_font_size}" font-weight="700" fill="#FFFFFF">{_xml_escape(safe_name)}</text>
    <text x="600" y="374" text-anchor="middle" font-family="Consolas, Courier New, monospace" font-size="14" fill="#94A3B8">GitHub: @{_xml_escape(safe_login)}</text>

    <text x="600" y="410" text-anchor="middle" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif" font-size="14" letter-spacing="2.2" fill="#F59E0B">HAS SUCCESSFULLY COMPLETED  &#8226;  {_xml_escape(safe_code)}</text>
    {title_svg}
    {score_svg}
  </g>

  <!-- Bottom-Left Verification Metadata & Cryptographic Signature Anchor (x=110..430) -->
  <g id="cert-metadata" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif">
    <text x="110" y="616" font-size="12" font-weight="600" letter-spacing="1.2" fill="#94A3B8">ISSUED (UTC)</text>
    <text x="222" y="616" font-family="Consolas, Courier New, monospace" font-size="13" fill="#F8FAFC">{_xml_escape(safe_date)}</text>
    <text x="110" y="642" font-size="12" font-weight="600" letter-spacing="1.2" fill="#94A3B8">CREDENTIAL ID</text>
    <text x="222" y="642" font-family="Consolas, Courier New, monospace" font-size="12" fill="#F8FAFC">{_xml_escape(safe_cert_id)}</text>
    <text x="110" y="670" font-size="12" font-weight="600" letter-spacing="1.2" fill="#94A3B8">PROOF SUITE</text>
    <text x="222" y="670" font-family="Consolas, Courier New, monospace" font-size="12" fill="#00B4D8">Ed25519 / W3C VCDM 2.0 (OB3)</text>
    <text x="270" y="708" text-anchor="middle" font-size="11.5" font-weight="600" letter-spacing="1.4" fill="#CBD5E1">CYBERHEAVEN OPEN CAMPUS REGISTRAR</text>
  </g>

  <!-- Official Institutional Seal Cradle (cx=600, cy=662, r=58 -> x=542, y=604, 116x116) -->
  <svg x="542" y="604" width="116" height="116" viewBox="0 0 200 200">
    {seal_inner}
  </svg>

  <!-- Bottom-Right QR Verification Box -->
  {qr_group}

  <!-- Mandatory Non-Accredited Open Curriculum Disclaimer (y=766..788) -->
  <g id="cert-disclaimer" font-family="Segoe UI, Helvetica Neue, Arial, sans-serif" font-size="11" fill="#CBD5E1">
    <text x="600" y="768" text-anchor="middle">{_xml_escape(disc_line1)}</text>
    <text x="600" y="786" text-anchor="middle" font-weight="600" fill="#F59E0B">{_xml_escape(disc_line2)}</text>
  </g>
</svg>
"""

    # Validate output is well-formed XML before returning
    ET.fromstring(svg.encode("utf-8"))
    return svg
