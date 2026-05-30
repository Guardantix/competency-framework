from __future__ import annotations

import re
from pathlib import Path

from .config import load_role
from .models import load_sources
from .render import read_prose

_NUMCITE = re.compile(r"\[(\d{1,2})\]")


def strip_manifest(text: str) -> str:
    return read_prose_str(text)


def read_prose_str(text: str) -> str:
    m = re.search(r"^\s*===\s*MANIFEST\s*===\s*$", text, flags=re.M)
    if m:
        text = text[: m.start()]
    return text.rstrip() + "\n"


def rewrite_numeric_citations(text: str, number_to_key: dict[int, str]) -> str:
    def repl(m: re.Match) -> str:
        n = int(m.group(1))
        return f"[{number_to_key[n]}]" if n in number_to_key else m.group(0)

    return _NUMCITE.sub(repl, text)


# legacy scratch file -> prose id
SCRATCH_TO_PROSE = {
    "sections1-2.md": "sections1-2",
    "section3-domainsAB.md": "section3-domainsAB",
    "section3-domainsCD.md": "section3-domainsCD",
    "section4-crosswalks.md": "section4-crosswalks",
    "sections5-6.md": "sections5-6",
    "section7.md": "section7",
    "sections8-13.md": "sections8-13",
    "limitations.md": "limitations",
}


def promote_role_prose(role_yaml: Path) -> list[Path]:
    rc = load_role(role_yaml)
    sources = load_sources(rc.spine_path("sources.yaml"))
    number_to_key = {n: k for k, n in sources.number_map().items()}
    scratch = rc.role_dir / "_scratch"
    prose_dir = rc.role_dir / "prose"
    prose_dir.mkdir(parents=True, exist_ok=True)
    written = []
    for fn, prose_id in SCRATCH_TO_PROSE.items():
        src = scratch / fn
        if not src.exists():
            continue
        body = read_prose(src)  # strips manifest, normalizes trailing newline
        body = rewrite_numeric_citations(body, number_to_key)
        dst = prose_dir / f"{prose_id}.md"
        dst.write_text(body, encoding="utf-8")
        written.append(dst)
    return written
