# Publish Board-Ready HTML — M1 (Pipeline) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a `competency publish <role>` verb that packages each role's committed `output/*.md` into one self-contained, themed, printable HTML document per seat — stitched parts + generated cover + source-aware TOC + heading anchors — committed and byte-drift-gated exactly like `output/`.

**Architecture:** One new module `tools/competency_tools/publish.py` whose pure transforms (slugify, banner-strip, demote, cover, TOC, stitch) operate on the markdown-it-py token stream, with disk reads/writes confined to a thin `publish_role(role_yaml) -> Path` wrapper that mirrors `render_role`. One swappable `assets/theme.css` inlined into each document. A pytest byte-oracle republishes all six in-memory and asserts byte-equality with the committed HTML; a committed per-part "discarded banner prefix" fixture catches silent content loss before the HTML byte-check.

**Tech Stack:** Python 3.11+, `markdown-it-py==4.2.0` (CommonMark + the GFM `table` rule, `html: false`), argparse CLI, pytest + ruff, GNU make. No Node, no static-site generator, no PDF engine.

**Spec:** `docs/superpowers/specs/2026-06-07-publish-board-ready-html-design.md` (this plan implements M1 = acceptance #1–#6, #8 + the broken-anchor check's resolvability slice; M2 = acceptance #7 is a separate plan).

**Conventions to mirror (read before starting):**
- `tools/competency_tools/render.py` — `render_role`/`assemble_part`: the read→assemble→write seam (pure assembly, I/O in the wrapper). `publish_role` mirrors it.
- `tools/competency_tools/cli.py` — the `_handler(args) -> int` convention, the `_DISPATCH` dict, `_role_yaml`, and `_fit_run`'s `hashlib.sha256(p.read_bytes()).hexdigest()[:12]` provenance idiom (lines ~460–463).
- `tools/competency_tools/config.py` — `load_role(role_yaml) -> RoleConfig` exposes `.title`, `.version`, `.date`, `.id`, `.parts` (each `Part` has `.file`), `.output_path(file)`, `.role_dir`.
- `tools/tests/test_oracle_diff.py` — the republish-then-`git diff --exit-code` byte-oracle this plan's oracle mirrors.
- `tools/tests/conftest.py` — `make_role(root, *, output=…, **overrides)` and `REPO`/`FIXTURES`; `cli_run(*args)` for CLI subprocess tests.
- `tools/competency_tools/models.py` — `ROLES = ("cio", "cto", "cpo", "ciso", "coo", "caio")` (single source of truth).

**The six banner shapes** `prepare_part` must strip (everything above the first `## N)` heading), confirmed from the committed output:
- **cio / cto / caio:** `# Title` H1 + `## Part N of 3 …` H2 (+ paragraph(s) + `---`).
- **coo:** `# Title` H1 + a **bold** `**Part N of 3 …**` paragraph (no `## Part` H2, no `---`).
- **ciso:** `# Title` H1 + bold version paragraph + bold `**Part N …**` paragraph (no H2, no `---`).
- **cpo:** a leading **blockquote** `> One report …` (NO top `# Title`; the title H1 appears *inside* §1, after the first `## N)`).

Every part's real content begins at its first `## N)` heading. That marker — not the banner shape — is the stitch boundary.

---

## File Structure

**Create:**
- `tools/competency_tools/publish.py` — the publish module (all units below).
- `tools/competency_tools/assets/theme.css` — the restrained, print-aware theme (inlined at publish; the single file a future brand layer replaces).
- `tools/tests/test_publish.py` — unit tests for the pure functions + a fixture-role end-to-end.
- `tools/tests/test_publish_oracle.py` — the byte-oracle (all six) + the prefix-pin compare + the renderer-version assertion.
- `tools/tests/fixtures/published_prefixes/<role>-part{1,2,3}.txt` — the 18 committed discarded-banner-prefix fixtures (generated in Task 11, then committed).
- `<role>-framework/published/<role>-framework.html` — the six committed deliverables (generated in Task 11, then committed).

**Modify:**
- `tools/pyproject.toml` — add `markdown-it-py==4.2.0` to `dependencies`.
- `tools/competency_tools/cli.py` — add `_publish` handler, register in `_DISPATCH`, add the `publish` subparser.
- `Makefile` — add `publish` and `publish-all` targets.
- `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `docs/handbook/index.md`, `README.md`, `CLAUDE.md` — staleness updates (Task 12).
- `docs/handbook/publishing.md` — **new** handbook note (Task 12).

**The final `publish.py` public surface (M1):** `publish_role(role_yaml) -> Path`, plus the pure units `slugify`, `split_banner`, `validate_prefix`, `prepare_part`, `build_cover`, `build_toc`, `stitch`, `check_published_anchors`, and the engine wrappers `md_to_tokens`/`render_tokens`. Keep every transform a pure function of its inputs; only `publish_role` touches the disk.

---

## Task 1: Dependency + markdown engine wrappers + renderer-version pin

**Files:**
- Modify: `tools/pyproject.toml:9`
- Create: `tools/competency_tools/publish.py`
- Create: `tools/tests/test_publish.py`

- [ ] **Step 1: Add the dependency**

In `tools/pyproject.toml`, change line 9 from `dependencies = ["PyYAML>=6.0"]` to:

```toml
dependencies = ["PyYAML>=6.0", "markdown-it-py==4.2.0"]
```

- [ ] **Step 2: Confirm the pinned renderer is installed**

Run: `python3 -c "import markdown_it; print(markdown_it.__version__)"`
Expected: `4.2.0` (this dev/CI env already has it). If it prints anything else, `pip install 'markdown-it-py==4.2.0'` before continuing — the byte-oracle is only valid against the pinned version.

- [ ] **Step 3: Write the failing test**

Create `tools/tests/test_publish.py`:

```python
import markdown_it

from competency_tools.publish import _MD_VERSION, md_to_tokens, render_tokens


def test_renderer_version_is_pinned():
    # The committed published bytes depend on markdown-it-py's serialization, so the module's
    # pin must equal the installed version (asserted here, never embedded in committed bytes).
    assert markdown_it.__version__ == _MD_VERSION


def test_table_rule_on_and_raw_html_escaped():
    # GFM table renders; html:false escapes raw-HTML/angle-bracket prose to literal text.
    tokens, env = md_to_tokens("| A | B |\n|---|---|\n| 1 | 2 |")
    assert "<table>" in render_tokens(tokens, env)
    tokens, env = md_to_tokens("P&L grew >90% when <month YYYY> shipped")
    out = render_tokens(tokens, env)
    assert "&amp;" in out and "&gt;90%" in out and "&lt;month YYYY&gt;" in out
    assert "<month" not in out  # never interpreted as a tag
```

- [ ] **Step 4: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -q`
Expected: FAIL — `ModuleNotFoundError: No module named 'competency_tools.publish'`.

- [ ] **Step 5: Create the module with the engine wrappers**

Create `tools/competency_tools/publish.py`:

```python
"""Publish a role's committed output/*.md as one self-contained, themed HTML document.

Packaging only — no framework content is generated or changed. Every transform is a pure
function of its inputs (role.yaml data, the part markdown, the theme bytes); the disk reads
and writes are confined to publish_role, the same read/assemble/write seam render.py uses.
"""
from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token

from .config import RoleConfig, load_role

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
```

- [ ] **Step 6: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -q`
Expected: PASS (2 passed).

- [ ] **Step 7: Commit**

```bash
git add tools/pyproject.toml tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): markdown engine wrappers + pinned renderer (markdown-it-py==4.2.0)"
```

---

## Task 2: Deterministic anchor slugs

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import _unique, slugify


def test_slugify_known_headings():
    assert slugify("1) Cover and Snapshot") == "1-cover-and-snapshot"
    assert slugify("C-01 Enterprise Technology Strategy") == "c-01-enterprise-technology-strategy"
    assert slugify("   ") == "section"  # empty -> stable fallback


def test_unique_collision_suffixing_is_deterministic():
    seen: dict[str, int] = {}
    assert _unique("dup", seen) == "dup"
    assert _unique("dup", seen) == "dup-1"
    assert _unique("dup", seen) == "dup-2"
    assert _unique("other", seen) == "other"
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "slugify or unique" -q`
Expected: FAIL — `ImportError: cannot import name 'slugify'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
# Our own slug algorithm (no plugin's slug in the byte path, so nothing external can drift the
# committed bytes). Lowercase, runs of non-alphanumerics -> a single hyphen, trimmed.
_SLUG_SUB = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    slug = _SLUG_SUB.sub("-", text.strip().lower()).strip("-")
    return slug or "section"


def _unique(slug: str, seen: dict[str, int]) -> str:
    """First occurrence keeps the bare slug; later collisions get -1, -2, … deterministically.
    `seen` is shared across the whole document so ids are unique across all three parts."""
    if slug not in seen:
        seen[slug] = 0
        return slug
    seen[slug] += 1
    return f"{slug}-{seen[slug]}"
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "slugify or unique" -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): deterministic anchor slugify + collision suffixing"
```

---

## Task 3: Banner boundary detection (`split_banner`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
import pytest

from competency_tools.publish import split_banner

# One representative of each heterogeneous banner style (header note above lists all six roles).
_CIO = "# Title\n## Part 1 of 3: X (Sections 1 to 4)\n\nVersion v1.0.\n\n---\n\n## 1) Cover\n\nBody.\n"
_COO = "# Title\n\n**Part 1 of 3: X.** Version 1.0.\n\n\n## 1) Cover\n\nBody.\n"
_CPO = "> One report in three parts. **Part 1 of 3**.\n\n## 1) Cover\n\n# In-body Title\n\nBody.\n"


@pytest.mark.parametrize("src", [_CIO, _COO, _CPO])
def test_split_banner_keys_off_first_numbered_section(src):
    prefix, body = split_banner(src, part_label="part 1")
    assert body.startswith("## 1) Cover")
    assert "## 1)" not in prefix  # the boundary line is the start of the body, never the prefix


def test_split_banner_fails_fast_without_numbered_section():
    with pytest.raises(ValueError, match="no '## N\\)' section heading"):
        split_banner("# Title\n\nJust prose, no numbered section.\n", part_label="part 2")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k split_banner -q`
Expected: FAIL — `ImportError: cannot import name 'split_banner'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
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
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k split_banner -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): stitch boundary at the first ## N) section heading"
```

---

## Task 4: Validated (non-blind) banner strip (`validate_prefix`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import validate_prefix

# Chrome above the first ## N): a single H1 title, the ## Part H2 label, a leading blockquote,
# paragraphs, --- rules. All must validate clean.
@pytest.mark.parametrize("prefix", [
    "# Title\n## Part 1 of 3: X\n\nVersion v1.0.\n\n---\n\n",   # cio/cto/caio
    "# Title\n\n**Part 1 of 3: X.** Version 1.0.\n\n\n",          # coo/ciso
    "> One report in three parts. **Part 1 of 3**.\n\n",         # cpo
])
def test_validate_prefix_accepts_known_chrome(prefix):
    validate_prefix(prefix, part_label="part 1")  # does not raise


@pytest.mark.parametrize("bad", [
    "# Title\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n",   # a table above the first section
    "# Title\n\n- a bullet list\n- second item\n\n",    # a list
    "# Title\n\n### A stray H3\n\n",                     # a heading that isn't title H1 / part H2
])
def test_validate_prefix_rejects_unrecognized_block(bad):
    with pytest.raises(ValueError, match="unexpected pre-section"):
        validate_prefix(bad, part_label="part 1")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k validate_prefix -q`
Expected: FAIL — `ImportError: cannot import name 'validate_prefix'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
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
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k validate_prefix -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): validated banner strip (chrome allowlist, fail-fast)"
```

---

## Task 5: Part preparation — demote + anchor + span + label (`prepare_part`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import prepare_part

_PART = (
    "# Title\n## Part 1 of 3: X\n\nVersion v1.0.\n\n---\n\n"
    "## 1) Cover and Snapshot\n\n"
    "# In-body Restated Title\n\n"   # CAIO/CPO restate the role title inside §1
    "### 1.1 A subsection\n\nBody.\n\n"
    "## 3) Another Section\n\nMore.\n"
)


def test_prepare_part_demotes_anchors_and_collects_numbered_sections():
    seen: dict[str, int] = {}
    p = prepare_part(_PART, index=1, total=3,
                     filename="cio-framework-part1-framework-and-crosswalks.md", seen=seen)
    # synthesized part header data
    assert p.label == "Framework and Crosswalks"
    assert (p.sec_lo, p.sec_hi) == (1, 3)
    assert p.anchor == "part-1"
    # only originally-## N) headings are collected for the TOC (the in-body title + ### subsection excluded)
    assert [(n, t) for n, t, _ in p.sections] == [(1, "1) Cover and Snapshot"), (3, "3) Another Section")]
    # the discarded banner prefix is captured verbatim (for the oracle pin)
    assert p.discard.startswith("# Title\n## Part 1 of 3")
    assert "## 1)" not in p.discard


def test_prepare_part_demotion_levels():
    # ## N) sections -> h3; ### subsection -> h4; a stray in-body # title -> h4 (never h2/h3).
    seen: dict[str, int] = {}
    p = prepare_part(_PART, index=1, total=3, filename="r-framework-part1-x.md", seen=seen)
    tags = [(t.tag, tokens_text(p, i)) for i, t in enumerate(p.body_tokens) if t.type == "heading_open"]
    levels = {text: tag for tag, text in tags}
    assert levels["1) Cover and Snapshot"] == "h3"
    assert levels["In-body Restated Title"] == "h4"
    assert levels["1.1 A subsection"] == "h4"


def tokens_text(prepared, open_index):
    return prepared.body_tokens[open_index + 1].content
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k prepare_part -q`
Expected: FAIL — `ImportError: cannot import name 'prepare_part'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
# A numbered section's heading text starts "N)". The label small-words stay lowercase (mid-title).
_NUM_SEC = re.compile(r"^(\d+)\)")
_SMALL = {"and", "of", "to", "the", "for", "a", "an", "in", "on", "or"}


@dataclass
class PreparedPart:
    index: int
    total: int
    label: str                          # title-cased from the filename, e.g. "Framework and Crosswalks"
    sec_lo: int                         # min numbered section in the body
    sec_hi: int                         # max numbered section in the body
    anchor: str                         # "part-1" — the <section> id the TOC links to
    body_tokens: list[Token]            # demoted + anchored token stream (rendered by stitch)
    env: dict                           # the markdown-it env threaded into render_tokens
    sections: list[tuple[int, str, str]]  # (number, heading text, anchor id) for the source-aware TOC
    discard: str                        # the stripped banner prefix (pinned by the oracle)


def _label_from_filename(filename: str) -> str:
    stem = filename.rsplit("/", 1)[-1].removesuffix(".md")
    m = re.search(r"part\d+-(.+)$", stem)
    words = (m.group(1) if m else stem).split("-")
    return " ".join(w if (j and w in _SMALL) else w.capitalize() for j, w in enumerate(words))


def _demote(tag: str) -> str:
    n = int(tag[1])
    if n == 1:                     # a stray in-body title drops BELOW section level, never h2/h3
        return "h4"
    return f"h{min(n + 1, 6)}"     # every other body heading +1 (clamped at h6)


def _demote_and_anchor(tokens: list[Token], seen: dict[str, int]) -> list[tuple[int, str, str]]:
    """Demote every body heading (+1; a stray in-body h1 -> h4), assign a deterministic id, and
    collect (number, text, id) for each originally-## N) section (the TOC source set)."""
    sections: list[tuple[int, str, str]] = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok.type == "heading_open":
            inline, close = tokens[i + 1], tokens[i + 2]   # heading is always open, inline, close
            text, original = inline.content, tok.tag
            tok.tag = close.tag = _demote(original)
            slug = _unique(slugify(text), seen)
            tok.attrSet("id", slug)
            m = _NUM_SEC.match(text)
            if original == "h2" and m is not None:
                sections.append((int(m.group(1)), text, slug))
            i += 3
            continue
        i += 1
    return sections


def prepare_part(markdown: str, *, index: int, total: int, filename: str,
                 seen: dict[str, int]) -> PreparedPart:
    """Strip + validate the banner, demote + anchor body headings, and compute the synthesized
    part header data. Pure: no disk I/O (publish_role reads the file and passes the text)."""
    label_id = f"part {index}"
    prefix, body = split_banner(markdown, part_label=label_id)
    validate_prefix(prefix, part_label=label_id)
    tokens, env = md_to_tokens(body)
    sections = _demote_and_anchor(tokens, seen)
    if not sections:   # belt-and-suspenders: split_banner guarantees a leading "## N)"
        raise ValueError(f"{label_id}: no '## N)' section heading found")
    nums = [n for n, _, _ in sections]
    return PreparedPart(index, total, _label_from_filename(filename),
                        min(nums), max(nums), f"part-{index}", tokens, env, sections, prefix)
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k prepare_part -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): prepare_part — strip, demote, anchor, span, label"
```

---

## Task 6: Deterministic cover (`build_cover`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
import hashlib

from competency_tools.config import load_role
from competency_tools.publish import _pin, build_cover
from tests.conftest import make_role


def test_build_cover_is_deterministic_and_uses_role_date(tmp_path):
    role_yaml = make_role(tmp_path, id="t", title="The T Framework", version="v2.0", date="2026-01-15")
    rc = load_role(role_yaml)
    pins = [("part1.md", "aaaaaaaaaaaa"), ("theme.css", "bbbbbbbbbbbb")]
    a = build_cover(rc, pins)
    b = build_cover(rc, pins)
    assert a == b                                   # same inputs -> same bytes
    assert "<h1>The T Framework</h1>" in a
    assert "v2.0 · 2026-01-15" in a                 # role.yaml's authored date, never "today"
    assert "aaaaaaaaaaaa" in a and "bbbbbbbbbbbb" in a  # provenance pins present
    assert "<header class=\"cover\">" in a


def test_pin_is_sha256_first12():
    assert _pin(b"hello") == hashlib.sha256(b"hello").hexdigest()[:12]
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "cover or pin" -q`
Expected: FAIL — `ImportError: cannot import name 'build_cover'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
# The note the heterogeneous part banners already state — authored once here (never parsed from a
# banner). The C-…/M-…/[n] glyphs use … and a literal "n" (not digits) so the M2 cross-ref linker
# and the anchor audit never mistake them for real C-NN/M-NN/[n] reference tokens.
_COVER_NOTE = ("This framework is delivered as three parts that form one document. "
               "Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across "
               "all three parts.")


def _pin(data: bytes) -> str:
    """SHA-256[:12] of bytes — the exact provenance idiom fit run already uses."""
    return hashlib.sha256(data).hexdigest()[:12]


def build_cover(rc: RoleConfig, pins: list[tuple[str, str]]) -> str:
    """The deterministic cover: role.yaml's title/version/date + the provenance pins. The sole
    <h1>. No wall-clock — the date is the framework's authored date (spec §3.2/D8)."""
    items = "\n".join(
        f'    <li><code>{escape(name)}</code> <span class="pin">{escape(h)}</span></li>'
        for name, h in pins
    )
    return (
        '<header class="cover">\n'
        f'  <h1>{escape(rc.title)}</h1>\n'
        f'  <p class="version">{escape(rc.version)} · {escape(rc.date)}</p>\n'
        f'  <p class="note">{escape(_COVER_NOTE)}</p>\n'
        '  <ul class="provenance">\n'
        f'{items}\n'
        '  </ul>\n'
        '</header>'
    )
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "cover or pin" -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): deterministic cover with sha256[:12] provenance pins"
```

---

## Task 7: Source-aware table of contents (`build_toc` + part header)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import build_toc


def _prep(src, idx, filename):
    return prepare_part(src, index=idx, total=3, filename=filename, seen={})


def test_build_toc_is_source_aware():
    p = _prep(_PART, 1, "r-framework-part1-framework-and-crosswalks.md")
    toc = build_toc([p])
    # part header + its originally-## N) sections are present...
    assert 'href="#part-1"' in toc
    assert "Part 1 of 3 — Framework and Crosswalks" in toc
    assert ">1) Cover and Snapshot</a>" in toc
    assert ">3) Another Section</a>" in toc
    # ...but the demoted in-body title and the ### subsection are NOT (no duplicate role-title entries)
    assert "Restated Title" not in toc
    assert "1.1 A subsection" not in toc
    # every section href points at a real collected id
    ids = {sid for _, _, sid in p.sections}
    for sid in ids:
        assert f'href="#{sid}"' in toc
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k build_toc -q`
Expected: FAIL — `ImportError: cannot import name 'build_toc'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
def _part_header_text(p: PreparedPart) -> str:
    return f"Part {p.index} of {p.total} — {p.label}"


def _part_header_html(p: PreparedPart) -> str:
    span = f"Sections {p.sec_lo}–{p.sec_hi}"   # en-dash; published HTML is not audited for dashes
    return (f'<h2 class="part-title">{escape(_part_header_text(p))} '
            f'<span class="sec-span">{escape(span)}</span></h2>')


def build_toc(prepared: list[PreparedPart]) -> str:
    """A nested TOC built ONLY from the synthesized part headers + the originally-## N) sections
    (a demoted in-body title is excluded, so the outline never shows duplicate role-title
    entries; spec §3.3). Every entry is an in-document anchor link. The "Contents" label is a <p>,
    not a heading, so part titles stay the only <h2>s."""
    lines = ['<nav class="toc">', '  <p class="toc-title">Contents</p>', '  <ul>']
    for p in prepared:
        lines.append(f'    <li><a href="#{p.anchor}">{escape(_part_header_text(p))}</a>')
        lines.append('      <ul>')
        for _, text, sid in p.sections:
            lines.append(f'        <li><a href="#{sid}">{escape(text)}</a></li>')
        lines.append('      </ul>')
        lines.append('    </li>')
    lines += ['  </ul>', '</nav>']
    return "\n".join(lines)
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k build_toc -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): source-aware TOC + synthesized part headers"
```

---

## Task 8: Document shell (`stitch`) + resolvability check (`check_published_anchors`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import check_published_anchors, stitch


def test_stitch_is_self_contained_single_h1_and_resolvable(tmp_path):
    rc = load_role(make_role(tmp_path, id="t", title="T", version="v1", date="2026-01-01"))
    p = _prep(_PART, 1, "r-framework-part1-framework-and-crosswalks.md")
    cover = build_cover(rc, [("part1.md", "a" * 12)])
    toc = build_toc([p])
    html = stitch(rc, "body { color: #222; }\n", cover, toc, [p])
    assert html.count("<h1>") == 1                     # the cover is the sole <h1>
    assert "<style>" in html and "<link" not in html   # theme inlined, no external fetch
    assert '<section class="part" id="part-1">' in html
    assert check_published_anchors(html) == []         # every TOC/heading href resolves (M1 slice)


def test_check_published_anchors_flags_dangling_link():
    assert check_published_anchors('<a href="#nope">x</a><h3 id="real">y</h3>') == \
        ["dangling internal link #nope (no matching id)"]
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "stitch or check_published" -q`
Expected: FAIL — `ImportError: cannot import name 'stitch'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
def stitch(rc: RoleConfig, theme_css: str, cover_html: str, toc_html: str,
           prepared: list[PreparedPart]) -> str:
    """Assemble the single self-contained document: <html> + inlined theme + cover (sole <h1>) +
    TOC + each prepared part rendered and wrapped in <section class="part">."""
    sections = []
    for p in prepared:
        body = render_tokens(p.body_tokens, p.env)
        sections.append(f'<section class="part" id="{p.anchor}">\n{_part_header_html(p)}\n{body}</section>')
    title = f"{escape(rc.title)} — {escape(rc.version)}"
    return (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{title}</title>\n'
        f'<style>\n{theme_css}</style>\n'
        '</head>\n'
        '<body>\n'
        f'{cover_html}\n'
        f'{toc_html}\n'
        '<main>\n'
        + "\n".join(sections)
        + '\n</main>\n'
        '</body>\n'
        '</html>\n'
    )


# Every internal href ("#x") resolves to a matching id="x". The M1 slice of the broken-anchor
# check; M2 adds correct-target + coverage over the cross-reference links (spec §6).
_ID_RE = re.compile(r'\bid="([^"]+)"')
_HREF_RE = re.compile(r'href="#([^"]+)"')


def check_published_anchors(html: str) -> list[str]:
    ids = set(_ID_RE.findall(html))
    return [f"dangling internal link #{h} (no matching id)"
            for h in _HREF_RE.findall(html) if h not in ids]
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "stitch or check_published" -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): stitch the document shell + resolvability anchor check"
```

---

## Task 9: The theme + the I/O wrapper (`publish_role`)

**Files:**
- Create: `tools/competency_tools/assets/theme.css`
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Create the theme**

Create `tools/competency_tools/assets/theme.css`:

```css
/* Restrained, print-aware board theme. Inlined at publish; the single file a future brand layer
   replaces. System font stacks only (no web-font fetch -> self-contained + deterministic).
   Keep this file free of literal C-NN / M-NN / [n] patterns so the anchor audit never mistakes a
   selector for a reference token. */
:root {
  --ink: #1a1a1a;
  --muted: #555;
  --rule: #d0d0d0;
  --accent: #2a4d69;
  --measure: 50rem;
}
* { box-sizing: border-box; }
body {
  color: var(--ink);
  font-family: Georgia, Cambria, "Times New Roman", serif;
  line-height: 1.5;
  margin: 0;
  padding: 0;
}
main, .cover, .toc { max-width: var(--measure); margin: 0 auto; padding: 0 1.5rem; }
h1, h2, h3, h4, h5, h6 {
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  line-height: 1.25;
  color: var(--accent);
}
.cover { text-align: center; padding-top: 4rem; padding-bottom: 3rem; border-bottom: 2px solid var(--rule); }
.cover h1 { font-size: 2.2rem; margin-bottom: 0.5rem; }
.cover .version { color: var(--muted); font-size: 1.1rem; }
.cover .note { color: var(--muted); font-size: 0.95rem; max-width: 36rem; margin: 1.5rem auto; }
.cover .provenance { list-style: none; padding: 0; font-size: 0.75rem; color: var(--muted); }
.cover .provenance code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
.cover .provenance .pin { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }
.toc { padding-top: 2rem; padding-bottom: 1rem; }
.toc .toc-title {
  font-family: system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
  font-weight: 600; color: var(--accent); text-transform: uppercase; letter-spacing: 0.05em;
  font-size: 0.9rem;
}
.toc ul { list-style: none; padding-left: 1rem; }
.toc a { color: var(--ink); text-decoration: none; }
.toc a:hover { text-decoration: underline; }
.part-title { border-bottom: 1px solid var(--rule); padding-bottom: 0.3rem; margin-top: 2.5rem; }
.part-title .sec-span { color: var(--muted); font-weight: 400; font-size: 0.8em; }
table { border-collapse: collapse; width: 100%; font-size: 0.85rem; margin: 1rem 0; }
th, td { border: 1px solid var(--rule); padding: 0.4rem 0.6rem; text-align: left; vertical-align: top; }
th { background: #f0f3f5; }
code { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; font-size: 0.9em; }
a { color: var(--accent); }
@page { size: A4; margin: 2cm 1.8cm; }
@media print {
  .part { break-before: page; }
  tr, h1, h2, h3 { break-inside: avoid; }
  h1, h2, h3 { break-after: avoid; }
  .toc a, main a { text-decoration: none; color: var(--ink); }
}
```

- [ ] **Step 2: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import publish_role

# A 3-part mini role exercising the heterogeneous banners (## Part H2, bold part line, blockquote)
# and the M2 home shapes (a #### C-NN heading, a **M-NN …** def, a numbered reference list).
_MINI_OUTPUT = {
    "p1.md": ("# T\n## Part 1 of 3: Framework and Crosswalks (Sections 1 to 4)\n\nv1.\n\n---\n\n"
              "## 1) Cover and Snapshot\n\n# In-body Restated Title\n\nIntro mentions C-01.\n\n"
              "## 3) Competency Framework\n\n#### C-01 Strategy\n\nDefinition of C-01.\n"),
    "p2.md": ("# T\n\n**Part 2 of 3: Assessment and Metrics (Sections 5-7).** v1.\n\n\n"
              "## 5) Rubric\n\nUses M-01 early.\n\n## 7) KPI Library\n\n**M-01 Spend.** Definition.\n"),
    "p3.md": ("> One report in three parts. **Part 3 of 3** (Sections 8-14).\n\n"
              "## 8) Plans\n\nSee [1].\n\n## 14) References\n\n1. A Source. http://x (accessed y).\n"),
}


def _mini_role(tmp_path):
    parts = [{"file": f"p{n}.md", "banner_id": f"b{n}", "prose": [], "normalize": []} for n in (1, 2, 3)]
    banners = {f"b{n}": "# T\n" for n in (1, 2, 3)}
    # source_count=1 matches the single reference entry in _MINI_OUTPUT's p3 — it is publish-irrelevant
    # in M1 but bounds M2's _anchor_ref_homes (this helper is reused by the M2 link test).
    return make_role(tmp_path, id="t", title="The T Framework", version="v1", date="2026-01-01",
                     source_count=1, parts=parts, banners=banners, output=_MINI_OUTPUT)


def test_publish_role_writes_self_contained_doc(tmp_path):
    out = publish_role(_mini_role(tmp_path))
    assert out.name == "t-framework.html"
    assert out.parent.name == "published"
    html = out.read_text(encoding="utf-8")
    assert html.count("<h1>") == 1
    assert "<style>" in html and "<link" not in html
    assert check_published_anchors(html) == []


def test_publish_role_is_deterministic(tmp_path):
    a = publish_role(_mini_role(tmp_path)).read_text(encoding="utf-8")
    b = publish_role(_mini_role(tmp_path / "second")).read_text(encoding="utf-8")
    # identical inputs (different dir) -> byte-identical output (no clock/order leak)
    assert a == b
```

- [ ] **Step 3: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k publish_role -q`
Expected: FAIL — `ImportError: cannot import name 'publish_role'`.

- [ ] **Step 4: Add the wrapper**

Append to `tools/competency_tools/publish.py`:

```python
def publish_role(role_yaml: Path) -> Path:
    """Read a role's committed output/*.md + the theme, build the document, write
    published/<id>-framework.html, and return its path. The only disk-touching function (the
    read/assemble/write seam render_role uses). Mirrors render_role's data->artifact posture."""
    rc = load_role(role_yaml)
    theme_bytes = (_ASSETS / "theme.css").read_bytes()
    theme_css = theme_bytes.decode("utf-8")
    seen: dict[str, int] = {}
    prepared: list[PreparedPart] = []
    pins: list[tuple[str, str]] = []
    total = len(rc.parts)
    for i, part in enumerate(rc.parts, start=1):
        data = rc.output_path(part.file).read_bytes()
        prepared.append(prepare_part(data.decode("utf-8"), index=i, total=total,
                                     filename=part.file, seen=seen))
        pins.append((part.file, _pin(data)))
    pins.append(("theme.css", _pin(theme_bytes)))
    cover = build_cover(rc, pins)
    toc = build_toc(prepared)
    html = stitch(rc, theme_css, cover, toc, prepared)
    out = rc.role_dir / "published" / f"{rc.id}-framework.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out
```

- [ ] **Step 5: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k publish_role -q`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/assets/theme.css tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): theme.css + publish_role I/O wrapper"
```

---

## Task 10: CLI verb + make targets

**Files:**
- Modify: `tools/competency_tools/cli.py:494` (after `_render`), `cli.py:635` (`_DISPATCH`), `cli.py:653` (subparsers)
- Modify: `Makefile`
- Test: `tools/tests/test_cli.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_cli.py` (it already imports the helpers it needs; if not, add `from tests.conftest import cli_run`):

```python
def test_cli_publish_single_role_writes_file():
    r = cli_run("publish", "cio")
    assert r.returncode == 0, r.stderr
    assert "published cio-framework/published/cio-framework.html" in r.stdout


def test_cli_publish_all_publishes_six():
    r = cli_run("publish", "all")
    assert r.returncode == 0, r.stderr
    for role in ("cio", "cto", "cpo", "ciso", "coo", "caio"):
        assert f"{role}-framework.html" in r.stdout
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_cli.py -k publish -q`
Expected: FAIL — `argument cmd: invalid choice: 'publish'`.

- [ ] **Step 3: Add the handler**

In `tools/competency_tools/cli.py`, add the handler right after `_render` (around line 499):

```python
def _publish(args) -> int:
    from .publish import publish_role

    roles = ROLES if args.role == "all" else (args.role,)
    for role in roles:
        out = publish_role(_role_yaml(role))
        print(f"published {out.relative_to(REPO)}")
    return 0
```

- [ ] **Step 4: Register it in `_DISPATCH` and add the subparser**

In the `_DISPATCH` dict (around line 635), add the entry after `"render": _render,`:

```python
    "publish": _publish,
```

In `_build_parser`, add a `publish` subparser. The simplest spot is to extend the first loop's tuple (around line 653) so `publish` gets a single positional `role` (a role id or the literal `all`):

```python
    for name in ("render", "audit", "validate", "assemble", "prompt", "publish"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
```

- [ ] **Step 5: Add the make targets**

In `Makefile`, add `publish` and `publish-all` to the `.PHONY` line and append the targets:

```make
publish:
	cd tools && python3 -m competency_tools.cli publish $(ROLE)
publish-all:
	cd tools && python3 -m competency_tools.cli publish all
```

- [ ] **Step 6: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_cli.py -k publish -q`
Expected: PASS. (This writes the real `published/*.html` files — that's fine; Task 11 regenerates and commits them as the oracle baseline.)

- [ ] **Step 7: Commit**

```bash
git add tools/competency_tools/cli.py Makefile
git commit -m "feat(publish): competency publish <role>|all CLI + make targets"
```

---

## Task 11: Generate + commit the six deliverables, the prefix fixtures, and the byte-oracle

**Files:**
- Create: `<role>-framework/published/<role>-framework.html` (×6)
- Create: `tools/tests/fixtures/published_prefixes/<role>-part{1,2,3}.txt` (×18)
- Create: `tools/tests/test_publish_oracle.py`

- [ ] **Step 1: Write the oracle test**

Create `tools/tests/test_publish_oracle.py`:

```python
import subprocess

import markdown_it
import pytest

from competency_tools.config import load_role
from competency_tools.models import ROLES
from competency_tools.publish import _MD_VERSION, check_published_anchors, publish_role, split_banner
from tests.conftest import FIXTURES, REPO

_PREFIXES = FIXTURES / "published_prefixes"


def _role_yaml(role: str):
    return REPO / f"{role}-framework" / "role.yaml"


def test_renderer_version_pinned():
    # A mismatched environment fails here with a clear cause BEFORE any byte-diff (spec §5/§6).
    assert markdown_it.__version__ == _MD_VERSION


@pytest.mark.parametrize("role", ROLES)
def test_discarded_banner_prefix_matches_committed_pin(role):
    # Compared BEFORE the HTML byte-check: a chrome-shaped prose change above the first "## N)"
    # fails even when published/*.html is byte-unchanged (no silent content loss; spec §3.4/§6).
    rc = load_role(_role_yaml(role))
    for i, part in enumerate(rc.parts, start=1):
        md = rc.output_path(part.file).read_text(encoding="utf-8")
        prefix, _ = split_banner(md, part_label=f"part {i}")
        pin = (_PREFIXES / f"{role}-part{i}.txt").read_text(encoding="utf-8")
        assert prefix == pin, f"{role} part {i}: pre-section content changed — confirm chrome vs content"


@pytest.mark.parametrize("role", ROLES)
def test_published_html_is_byte_pinned(role):
    publish_role(_role_yaml(role))
    rel = f"{role}-framework/published/{role}-framework.html"
    r = subprocess.run(["git", "diff", "--exit-code", "--", rel],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, f"{role} published HTML drifted from committed:\n{r.stdout}"


@pytest.mark.parametrize("role", ROLES)
def test_published_anchors_resolve(role):
    html = (REPO / f"{role}-framework" / "published" / f"{role}-framework.html").read_text(encoding="utf-8")
    assert check_published_anchors(html) == []
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_oracle.py -q`
Expected: FAIL — the prefix fixtures don't exist yet (`FileNotFoundError`) and the HTML isn't committed.

- [ ] **Step 3: Generate the prefix fixtures**

Run this one-time generator from the repo root (writes the 18 readable discard fixtures):

```bash
cd tools && python3 -c "
from pathlib import Path
from competency_tools.config import load_role
from competency_tools.models import ROLES
from competency_tools.publish import split_banner
from tests.conftest import REPO, FIXTURES
out = FIXTURES / 'published_prefixes'; out.mkdir(parents=True, exist_ok=True)
for role in ROLES:
    rc = load_role(REPO / f'{role}-framework' / 'role.yaml')
    for i, part in enumerate(rc.parts, 1):
        md = rc.output_path(part.file).read_text(encoding='utf-8')
        prefix, _ = split_banner(md, part_label=f'part {i}')
        (out / f'{role}-part{i}.txt').write_text(prefix, encoding='utf-8')
        print(role, i, repr(prefix[:40]))
"
```

Inspect a few (`git diff --stat tools/tests/fixtures/published_prefixes/`): each fixture is the exact banner chrome `prepare_part` drops — a readable diff of what is discarded.

- [ ] **Step 4: Generate the six published documents**

Run: `make publish-all`
Expected: six `published … .html` lines. Confirm the files exist: `ls */published/*.html` (six files).

- [ ] **Step 5: Sanity-check the resolvability slice across all six**

Run: `cd tools && python3 -m pytest tests/test_publish_oracle.py::test_published_anchors_resolve -q`
Expected: PASS (6 passed). If a role reports a dangling link, the cause is a heading whose synthesized anchor/TOC entry disagrees — fix `prepare_part`/`build_toc` before committing baselines.

- [ ] **Step 6: Commit the baselines, then verify the full oracle is green**

```bash
git add "*-framework/published/*.html" tools/tests/fixtures/published_prefixes/ tools/tests/test_publish_oracle.py
git commit -m "feat(publish): commit the six board-ready HTML deliverables + oracle baselines"
cd tools && python3 -m pytest tests/test_publish_oracle.py -q
```

Expected: PASS (the byte-oracle now diffs a republish against the just-committed files → clean).

---

## Task 12: Staleness — handbook, README, CLAUDE.md, .gitignore, and the full gate

**Files:**
- Create: `docs/handbook/publishing.md`
- Modify: `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `docs/handbook/index.md`, `README.md`, `CLAUDE.md`
- Verify: `.gitignore`

- [ ] **Step 1: Confirm `.gitignore` does not exclude `published/`**

Run: `grep -n published .gitignore || echo "published/ is tracked (good)"`
Expected: `published/ is tracked (good)` — it is committed, unlike the gitignored `tools/build/`. If a `published` rule exists, remove it.

- [ ] **Step 2: Write the new handbook note**

Create `docs/handbook/publishing.md` documenting: the `competency publish` verb (one self-contained themed HTML per seat from the committed `output/*.md`); the document anatomy (cover → TOC → stitched parts); the stitch boundary (first `## N)`, validated non-lossy strip, pinned prefix fixtures); the determinism contract (no wall-clock, `markdown-it-py==4.2.0` pin, sha256[:12] provenance); the drift-gate (`test_publish_oracle.py` byte-pins all six; render-oracle + publish-oracle compose to certify `inputs → published/`); the theme/brand seam (`assets/theme.css` is the single swappable file); and that `published/*.html` is committed and **never hand-edited**. Note M2 (cross-reference deep-links + the firm broken-anchor `audit` check) is a fast-follow.

- [ ] **Step 3: Link it from the handbook index**

In `docs/handbook/index.md`, add `publishing.md` to the note list (beside `architecture.md`/`tooling.md`), one line describing it as the publish/presentation layer.

- [ ] **Step 4: Update architecture + tooling notes**

- `docs/handbook/architecture.md`: add `publish` as a pipeline stage (`output/*.md → publish → published/*.html`) and a node on the diagram; state the two oracles compose.
- `docs/handbook/tooling.md`: add the `competency publish <role>` / `publish all` verb and the `make publish ROLE=<role>` / `make publish-all` targets to the CLI/make reference; note the byte-oracle runs inside `make check`'s pytest (no new gate wiring).

- [ ] **Step 5: Update README + CLAUDE.md**

- `README.md`: mention `publish` alongside the existing commands; add `published/` to the per-role repo map.
- `CLAUDE.md`: under the regeneration/verification rules, add that `published/*.html` is rendered (never hand-edit — edit inputs + re-`render`, then re-`publish`); the publish byte-oracle is part of the gate; add `published/` to the staleness list (a content or theme change requires a re-publish in the same branch).

- [ ] **Step 6: Run the full verification gate**

Run: `make check` (from repo root; defaults `ROLE=cio`).
Expected: pytest (incl. `test_publish.py` + `test_publish_oracle.py`) PASS, ruff clean, audit/facts/fit PASS. If ruff flags `publish.py`, fix per `line-length = 110` and the `E,F,I,UP,B` rule set.

- [ ] **Step 7: Commit**

```bash
git add docs/handbook/publishing.md docs/handbook/architecture.md docs/handbook/tooling.md docs/handbook/index.md README.md CLAUDE.md
git commit -m "docs(publish): handbook publishing note + architecture/tooling/README/CLAUDE staleness (M1)"
```

---

## M1 Done — Definition of Done

- `competency publish <role>` / `publish all` + `make publish`/`publish-all` produce `<role>-framework/published/<role>-framework.html`: one self-contained, themed, printable document per seat (cover + source-aware TOC + stitched parts + heading anchors), the cover the sole `<h1>`.
- All six published docs + 18 prefix fixtures committed; `test_publish_oracle.py` byte-pins all six, compares the discarded prefix before the HTML check, and asserts the renderer pin; `make check` fails on any un-republished drift.
- Acceptance #1–#6 and #8 met; the broken-anchor check enforces resolvability (the M1 slice). No `C-/M-/[n]` deep-links yet — that is **M2** (`…-m2.md`, acceptance #7 + correct-target/coverage).
- `make check` green.
