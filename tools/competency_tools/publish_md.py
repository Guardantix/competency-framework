"""Publish a role's committed output/*.md as one GitHub-rendered, navigable Markdown document.

A sibling of publish.py. The HTML path is a token-RENDER; this is a verbatim TEXT TRANSFORM
(demote heading lines, linkify inline cross-references, stitch with a synthesized cover/Contents),
so it is a separate focused module. Packaging only — no framework content is generated or changed;
the only content removed is each part's legacy banner chrome (the same validated, pinned strip the
HTML uses). Every transform is a pure function of its inputs; disk reads/writes are confined to
build_published_md.
"""
from __future__ import annotations

import re
from dataclasses import dataclass

from .publish import _heading_text, demote_level, md_to_tokens

# github-slugger removes a fixed punctuation set, then maps each space to a hyphen. It does NOT
# transliterate (accented Latin survives), NOT collapse repeated hyphens, and NOT trim edges — the
# last pair is exactly what diverges from publish.slugify, and why an em-dash leaves a `--` in the
# slug. The class keeps word chars (letters/digits/underscore — github-slugger keeps `_`), the
# hyphen, and the ASCII space; everything else (`)/,.:;!?'"()`, the em/en dashes the corpus uses) is
# dropped. Faithful for the ASCII-English C-suite corpus; true GitHub-renderer parity is the §3.2
# limitation covered by the one-time manual spot-check, not by this gate.
_GH_REMOVE = re.compile(r"[^\w\- ]")


def gh_slugify(text: str, seen: dict[str, int]) -> str:
    """Replicate github-slugger: lowercase, strip the punctuation set, spaces -> hyphens, then
    de-duplicate in document order via the shared `seen` counter (the first occurrence of a
    repeated heading keeps the bare slug; later ones get -1, -2, …). `seen` is threaded across the
    whole stitched document so ids are unique across all three parts."""
    base = _GH_REMOVE.sub("", text.lower()).replace(" ", "-")
    if base not in seen:
        seen[base] = 0
        return base
    seen[base] += 1
    candidate = f"{base}-{seen[base]}"
    while candidate in seen:
        seen[base] += 1
        candidate = f"{base}-{seen[base]}"
    seen[candidate] = 0  # reserve it so a later bare-slug heading can't claim it either
    return candidate


@dataclass
class Heading:
    level: int          # original markdown level 1-6 (pre-demotion)
    nesting: int        # markdown-it block nesting (0 = top-level; >0 = inside a blockquote/list)
    text: str           # plain heading text (inline markup flattened, via publish._heading_text)
    line: int           # 0-based source line in the part body
    slug: str = ""      # filled by the gh_slugify document pass (build_published_md)


def iter_headings(body: str) -> list[Heading]:
    """Every ATX heading in a part body, in document order, with its original level, block nesting,
    plain text, and 0-based source line. A `#`-leading line inside a fenced code block is not a
    heading (markdown-it emits no heading_open for it) so it is never collected. Raises on a Setext
    heading — the corpus is ATX-only (verified), and failing loud beats silently mishandling the
    underline form."""
    tokens, _ = md_to_tokens(body)
    out: list[Heading] = []
    for i, tok in enumerate(tokens):
        if tok.type != "heading_open":
            continue
        if set(tok.markup) != {"#"}:
            raise ValueError(f"non-ATX (Setext) heading at line {tok.map[0]}: markup {tok.markup!r}")
        inline = tokens[i + 1]
        out.append(Heading(level=int(tok.tag[1]), nesting=tok.level,
                           text=_heading_text(inline), line=tok.map[0]))
    return out


# An ATX heading line: up to 3 leading spaces, a run of '#', then the rest. The run is located on
# the line (not assumed at column 0) so a future indented heading is handled too.
_ATX = re.compile(r"^(\s{0,3})(#+)(.*)$")


def demote_headings(body: str) -> str:
    """Add one level to every body heading (mirrors publish._demote via demote_level: a stray
    in-body h1 drops to h4; every other heading +1, clamped at h6) by rewriting the `#` run on each
    heading line. Heading lines are located via the parsed token map, so a `#`-leading line inside a
    fenced code block is never touched. Line count is preserved (only the `#` prefix changes)."""
    lines = body.split("\n")  # split/join round-trips exactly: only `#` prefixes change
    for h in iter_headings(body):
        m = _ATX.match(lines[h.line])
        if m is None or len(m.group(2)) != h.level:
            raise ValueError(
                f"heading line {h.line} did not match its token markup: {lines[h.line]!r}"
            )
        indent, _hashes, rest = m.group(1), m.group(2), m.group(3)
        lines[h.line] = f"{indent}{'#' * demote_level(h.level)}{rest}"
    return "\n".join(lines)


# A numbered section heading: "N) {title}". A competency heading: "C-NN …". Section homes are keyed
# by TITLE (number-agnostic, so CAIO's §8/§15 offset is generic), never by the registry's internal
# shape (table / bold paragraph / #### heading — all three occur; see ground-truth facts).
_SECTION_TITLE = re.compile(r"^\d+\)\s+(.*)$")
_COMP_HEADING = re.compile(r"^(C-\d{2})\b")
_KPI_TITLE = "KPI/OKR and Formulas Library"
_REFS_TITLE = "References"


@dataclass
class Homes:
    competency: dict[str, str]   # "C-01" -> slug of its FIRST definition heading
    kpi_section: str             # slug of the "N) KPI/OKR and Formulas Library" section heading
    references_section: str      # slug of the "N) References" section heading


def detect_homes(headings: list[Heading]) -> Homes:
    """Structural, slug-agnostic canonical-home detection (spec §3.3/D10). `headings` must already
    carry the slug the caller's slugger produced (gh_slugify here; the deferred HTML M2 linker calls
    this with publish.slugify-filled slugs and maps the homes to its own id scheme). Returns the
    home slug for each C-NN (first definition heading, document order) and for the KPI-library and
    References sections (found BY TITLE — number- and shape-agnostic). Fails loudly if either
    section title is absent or matches more than one heading, so a future title drift is a hard
    error, never silently-missing navigation."""
    competency: dict[str, str] = {}
    kpi: list[str] = []
    refs: list[str] = []
    for h in headings:
        cm = _COMP_HEADING.match(h.text)
        if cm is not None:
            competency.setdefault(cm.group(1), h.slug)   # first occurrence wins
        sm = _SECTION_TITLE.match(h.text)
        if sm is not None:
            if sm.group(1) == _KPI_TITLE:
                kpi.append(h.slug)
            elif sm.group(1) == _REFS_TITLE:
                refs.append(h.slug)
    if len(kpi) != 1:
        raise ValueError(f"expected exactly one '{_KPI_TITLE}' section heading, found {len(kpi)}")
    if len(refs) != 1:
        raise ValueError(f"expected exactly one '{_REFS_TITLE}' section heading, found {len(refs)}")
    return Homes(competency=competency, kpi_section=kpi[0], references_section=refs[0])
