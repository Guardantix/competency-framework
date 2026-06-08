"""Publish a role's committed output/*.md as one self-contained, themed HTML document.

Packaging only — no framework content is generated or changed. Every transform is a pure
function of its inputs (role.yaml data, the part markdown, the theme bytes); the disk reads
and writes are confined to publish_role, the same read/assemble/write seam render.py uses.
"""
from __future__ import annotations

import hashlib  # noqa: F401
import re  # noqa: F401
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
