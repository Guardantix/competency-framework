from __future__ import annotations

import re
from pathlib import Path

from .models import Sources

_MANIFEST = re.compile(r"^\s*===\s*MANIFEST\s*===\s*$", re.M)
_SEC4_HDR = re.compile(r"^\s*#{2,4}\s*(Section\s+)?4[.:]?\s*Crosswalk Tables\s*$")
_CITE_KEY = re.compile(r"\[([a-z][a-z0-9-]*)\]")


def render_references(sources: Sources) -> str:
    lines = ["## Section 14. References", "", sources.intro]
    n = 0
    for group in sources.groups:
        lines += ["", f"### {group.name}", ""]
        for src in group.sources:
            n += 1
            entry = (
                f"{n}. {src.title}, {src.publisher}. {src.url} "
                f"(accessed {sources.access_date})."
            )
            if src.ref_note:
                entry += f" {src.ref_note}"
            lines.append(entry)
    return "\n".join(lines)


def apply_citations(text: str, number_map: dict[str, int]) -> str:
    def repl(m: re.Match) -> str:
        key = m.group(1)
        return f"[{number_map[key]}]" if key in number_map else m.group(0)

    return _CITE_KEY.sub(repl, text)


def normalize_section4(text: str) -> str:
    lines = text.split("\n")
    while lines and _SEC4_HDR.match(lines[0]):
        lines.pop(0)
    while lines and lines[0].strip() == "":
        lines.pop(0)
    while lines and lines[-1].strip() == "":
        lines.pop()
    return "## Section 4. Crosswalk Tables\n\n" + "\n".join(lines)


def read_prose(path: Path) -> str:
    txt = Path(path).read_text(encoding="utf-8")
    m = _MANIFEST.search(txt)
    if m:
        txt = txt[: m.start()]
    return txt.rstrip() + "\n"
