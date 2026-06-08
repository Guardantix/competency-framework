"""Publish a role's committed output/*.md as one self-contained, themed HTML document.

Packaging only — no framework content is generated or changed. Every transform is a pure
function of its inputs (role.yaml data, the part markdown, the theme bytes); the disk reads
and writes are confined to publish_role, the same read/assemble/write seam render.py uses.
"""
from __future__ import annotations

import hashlib  # noqa: F401
import re
from dataclasses import dataclass  # noqa: F401
from html import escape  # noqa: F401
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token

from .config import RoleConfig, load_role  # noqa: F401

# The exact renderer version the committed published bytes were generated against. Asserted in
# the test (never embedded in committed bytes, which would self-inflict environment drift). A
# renderer upgrade is an explicit republish: bump this, re-publish all six, commit.
_MD_VERSION = "4.2.0"
_ASSETS = Path(__file__).parent / "assets"


def _md() -> MarkdownIt:
    # CommonMark + the GFM table rule; html:false escapes raw-HTML/angle-bracket prose to
    # literal text; linkify stays off (it would auto-linkify URLs non-deterministically). This
    # is the single library-swap point and the pinned configuration (spec §5).
    return MarkdownIt("commonmark", {"html": False}).enable("table")


def md_to_tokens(text: str) -> tuple[list[Token], dict]:
    """Parse markdown to the token stream + its env (threaded into render_tokens)."""
    md = _md()
    env: dict = {}
    return md.parse(text, env), env


def render_tokens(tokens: list[Token], env: dict) -> str:
    """Render a (possibly transformed) token stream to HTML."""
    md = _md()
    return md.renderer.render(tokens, md.options, env)


# Our own slug algorithm (no plugin's slug in the byte path, so nothing external can drift the
# committed bytes). Lowercase, runs of non-alphanumerics -> a single hyphen, trimmed.
_SLUG_SUB = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    slug = _SLUG_SUB.sub("-", text.strip().lower()).strip("-")
    return slug or "section"


# The issue-#42 canonical section marker: real content begins at the first "## N)" heading.
_SECTION_RE = re.compile(r"(?m)^## \d+\)")


def split_banner(markdown: str, *, part_label: str) -> tuple[str, str]:
    """Return (discarded banner prefix, body). The body begins at the first "## N)" heading;
    everything above it is legacy banner chrome the cover replaces. Fail fast if a part has no
    numbered section at all (far more robust than a banner-shape match; spec §3.4)."""
    m = _SECTION_RE.search(markdown)
    if m is None:
        raise ValueError(f"{part_label}: no '## N)' section heading found")
    return markdown[: m.start()], markdown[m.start():]


# The block token types allowed above the first "## N)": headings (constrained to h1/h2 below),
# paragraphs, a blockquote, and thematic-break rules. Anything else — a table, list, code block,
# image, or a heading that is neither the title H1 nor the part-label H2 — is a hard error, so
# authored content placed before the first numbered section FAILS publish (never silently dropped).
_ALLOWED_PREFIX = {
    "heading_open", "heading_close", "inline",
    "paragraph_open", "paragraph_close",
    "blockquote_open", "blockquote_close", "hr",
}


def validate_prefix(prefix: str, *, part_label: str) -> None:
    """Validate the discarded banner prefix is only recognized chrome (spec §3.4). Raise on the
    first unrecognized block. Coarse node-TYPE validation only — the per-role pinned prefix
    fixture (the oracle) catches a chrome-SHAPED prose change."""
    for tok in _md().parse(prefix, {}):
        if tok.type not in _ALLOWED_PREFIX:
            raise ValueError(f"unexpected pre-section {tok.type} in {part_label}")
        if tok.type == "heading_open" and tok.tag not in ("h1", "h2"):
            raise ValueError(f"unexpected pre-section <{tok.tag}> heading in {part_label}")


def _unique(slug: str, seen: dict[str, int]) -> str:
    """First occurrence keeps the bare slug; later collisions get -1, -2, … deterministically.
    `seen` is shared across the whole document so ids are unique across all three parts. The
    generated suffix is itself checked against `seen` (and reserved) so a natural slug that
    already looks like `foo-1` can never be duplicated by a later `foo` collision."""
    if slug not in seen:
        seen[slug] = 0
        return slug
    seen[slug] += 1
    candidate = f"{slug}-{seen[slug]}"
    while candidate in seen:
        seen[slug] += 1
        candidate = f"{slug}-{seen[slug]}"
    seen[candidate] = 0  # reserve it so a future bare-slug heading can't claim it either
    return candidate
