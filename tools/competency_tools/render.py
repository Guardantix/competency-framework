from __future__ import annotations

import re
from pathlib import Path

from .models import Sources

_MANIFEST = re.compile(r"^\s*===\s*MANIFEST\s*===\s*$", re.M)
_SEC4_HDR = re.compile(r"^\s*#{2,4}\s*(Section\s+)?4[.:]?\s*Crosswalk Tables\s*$")
# Any lowercase-slug bracket token is treated as a citation key (uppercase tags
# like [Inferred]/[UNVERIFIED] and numeric [n] refs are not matched).
_CITE_KEY = re.compile(r"\[([a-z][a-z0-9-]*)\]")
# The only lowercase-slug token that is NOT a citation key: "[n]" is the
# documented citation-style placeholder (the Section 7 convention note). Every
# other unresolved slug — including a truncated single-char key — must fail
# fast. audit's _UNRESOLVED_CITE applies the same exemption as a backstop.
_CITE_PLACEHOLDERS = frozenset({"n"})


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
    """Rewrite ``[source-key]`` tokens to their numeric ``[n]`` citations.

    A lowercase-slug bracket token (see ``_CITE_KEY``) that is neither a known
    source key nor a documented placeholder (``_CITE_PLACEHOLDERS``) is a
    misspelled or stale citation; we raise rather than silently passing it
    through as literal text into the board document (issue #10 — the repo's
    no-silent-failure posture). ``apply_citations`` is therefore the primary
    guard; ``audit``'s unresolved-key check remains a backstop.
    """
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        key = m.group(1)
        if key in number_map:
            return f"[{number_map[key]}]"
        if key not in _CITE_PLACEHOLDERS:
            unknown.add(key)
        return m.group(0)

    out = _CITE_KEY.sub(repl, text)
    if unknown:
        raise ValueError(f"unknown citation key(s) not in sources: {', '.join(sorted(unknown))}")
    return out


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


def render_role(role_yaml: Path) -> list[Path]:
    from .config import load_role
    from .models import load_sources
    from .shared_views import write_shared_views

    rc = load_role(role_yaml)
    sources = load_sources(rc.spine_path("sources.yaml"))
    number_map = sources.number_map()
    written: list[Path] = []
    for part in rc.parts:
        pieces: list[str] = []
        for prose_id in part.prose:
            if prose_id == "§14:generated":
                piece = render_references(sources)
            else:
                piece = read_prose(rc.prose_path(prose_id))
                if prose_id in part.normalize:
                    piece = normalize_section4(piece)
                try:
                    piece = apply_citations(piece, number_map)
                except ValueError as e:
                    raise ValueError(f"{rc.prose_path(prose_id).name}: {e}") from e
            pieces.append(piece.rstrip() + "\n")  # body() semantics: uniform single trailing newline
        doc = rc.banners[part.banner_id].rstrip("\n") + "\n\n" + "\n\n".join(pieces)
        out = rc.output_path(part.file)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc.rstrip() + "\n", encoding="utf-8")
        written.append(out)
    # The _shared/*.md contract views are rendered VIEWS of the same spine, so a
    # single `render` keeps them from drifting (spec §4). The board parts remain
    # the hard oracle and the sole return value.
    write_shared_views(rc)
    return written
