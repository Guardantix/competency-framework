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
