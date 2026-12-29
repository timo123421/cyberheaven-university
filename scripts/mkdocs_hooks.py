"""MkDocs hooks for CyberHeaven University.

`on_page_markdown` converts GitHub-style alert blockquotes into native Material admonitions so
they render correctly on GitHub (source Markdown) AND on the published MkDocs site:

    > [!WARNING]
    > Body text...

becomes

    !!! warning "Warning"
        Body text...
"""
from __future__ import annotations

import re

ALERT_RE = re.compile(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", re.IGNORECASE)
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")

ADMONITION_TYPE = {
    "NOTE": "note",
    "TIP": "tip",
    "IMPORTANT": "info",
    "WARNING": "warning",
    "CAUTION": "danger",
}
DEFAULT_TITLE = {
    "NOTE": "Note",
    "TIP": "Tip",
    "IMPORTANT": "Important",
    "WARNING": "Warning",
    "CAUTION": "Caution",
}


def convert_alerts(markdown: str) -> str:
    lines = markdown.split("\n")
    out: list[str] = []
    i = 0
    fence_tok: str | None = None
    while i < len(lines):
        line = lines[i]
        fm = FENCE_RE.match(line)
        if fm:
            tok = fm.group(1)
            if fence_tok is None:
                fence_tok = tok[0]
            elif tok[0] == fence_tok:
                fence_tok = None
            out.append(line)
            i += 1
            continue
        if fence_tok is not None:
            out.append(line)
            i += 1
            continue

        m = ALERT_RE.match(line)
        if not m:
            out.append(line)
            i += 1
            continue

        kind = m.group(1).upper()
        title = m.group(2).strip().replace('"', "'") or DEFAULT_TITLE[kind]
        out.append(f'!!! {ADMONITION_TYPE[kind]} "{title}"')
        i += 1
        while i < len(lines) and lines[i].startswith(">"):
            body = lines[i][1:]
            if body.startswith(" "):
                body = body[1:]
            out.append(("    " + body) if body.strip() else "")
            i += 1
    return "\n".join(out)


def on_page_markdown(markdown: str, page, config, files) -> str:  # noqa: ANN001
    if "[!" not in markdown:
        return markdown
    return convert_alerts(markdown)
