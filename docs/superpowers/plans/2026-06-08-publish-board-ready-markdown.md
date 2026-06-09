# Publish: GitHub-Rendered Combined Markdown per Seat — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Make `competency publish <role>` write a **second** artifact alongside the board HTML — one well-formatted `<role>-framework/published/<role>-framework.md` per seat that stitches the three `output/*.md` parts into a single document that renders and navigates on GitHub (and renders, without clickable links, in Obsidian) — committed and byte-oracle-gated exactly like the HTML, and built together with it so the two can never drift apart.

**Architecture:** One new module `tools/competency_tools/publish_md.py` — a faithful **text-transform** emitter (the HTML path is a token-*render*; this is a verbatim text transform, so it is a separate focused file). It imports the format-agnostic seam from `publish.py` (banner strip + validation, the section/part-label parsing, the provenance-pin idiom) and adds: `gh_slugify` (a faithful in-repo `github-slugger`), `iter_headings`/`demote_headings` (a text demoter mirroring the HTML `_demote` rule), `detect_homes` (structural, section-title-keyed canonical-home detection, slug-agnostic so the deferred HTML M2 linker can reuse it), `linkify_refs` (wrap inline `C-NN`/`M-NN`/`[n]` in GitHub-slug links), `build_cover_md`/`build_contents_md`/`stitch_md`, and `check_md_anchors`. Disk I/O is confined to `build_published_md`; `publish_role` now builds+writes **both** artifacts all-or-nothing.

**Tech Stack:** Python 3.11+, `markdown-it-py==4.2.0` (already pinned by M1 — reused for code-span/fence/heading awareness; **no new dependency**), argparse CLI, pytest + ruff, GNU make. `gh_slugify` is pure Python. No Node, no `github-slugger` package, no static-site generator.

**Spec:** `docs/superpowers/specs/2026-06-08-publish-board-ready-markdown-design.md` (single milestone — the M1 HTML it builds on is merged in PR #102).

---

## Conventions to mirror (read before starting)

- `tools/competency_tools/publish.py` — the M1 HTML path. **Reuse, do not duplicate:** `md_to_tokens`, `_heading_text`, `split_banner`, `validate_prefix`, `sha256_12`, `_label_from_filename`, `_NUM_SEC`, `_COVER_NOTE`, and the new `demote_level`/`part_header_text` primitives (Task 1). The HTML path's `build_published`/`write_published` are unchanged; only `publish_role` and a tiny shared-seam refactor change.
- `tools/competency_tools/cli.py` — the `_handler(args) -> int` convention, the `_DISPATCH` dict, `_role_yaml`, and `_publish` (lines ~501–511) which is build-all-then-write-all for all-or-nothing.
- `tools/competency_tools/config.py` — `load_role(role_yaml) -> RoleConfig` exposes `.title`, `.version`, `.date`, `.id`, `.parts` (each `Part` has `.file` and `.label`), `.output_path(file)`, `.role_dir`.
- `tools/tests/test_publish_oracle.py` — the republish-then-`git diff --exit-code` byte-oracle (+ tracked-file check + per-part prefix-pin compare) this plan extends for the `.md`.
- `tools/tests/conftest.py` — `make_role(root, *, output=…, **overrides)`, `REPO`/`FIXTURES`.
- `tools/competency_tools/models.py` — `ROLES = ("cio", "cto", "cpo", "ciso", "coo", "caio")`.

## Ground-truth corpus facts (verified against the committed `output/`; the tests below depend on these)

These were confirmed by reading the six roles' `output/*.md` (they match spec D10) and are the concrete basis for the fixtures:

- **C-NN competency headings** are an ATX heading in every role, at **H4 (`####`)** for CTO/CIO/COO/CAIO and **H3 (`###`)** for CPO/CISO. The **first** occurrence is the Part 1 §3 definition; a **second** occurrence with identical text is the Part 2 rubric/question-bank repeat (so its slug gets the `-1` dedup suffix). Example (CTO): `#### C-01 Technology Vision, Strategy and Bets`.
- **KPI registry shape varies** and is **irrelevant to this feature** (M-NN links target the *section*, never the per-metric body), confirmed per role: **table** (`| M-01 | … |`: CTO, CPO), **bold paragraphs** (`**M-01 …**`: CIO, CISO), **`#### M-NN …` headings** (COO, CAIO). The section heading is uniform: `## N) KPI/OKR and Formulas Library` — **§7** for CTO/CIO/CPO/CISO/COO, **§8** for CAIO.
- **References section** is uniform: `## N) References` — **§14** for the five, **§15** for CAIO.
- **Closing Limitations** is an unnumbered `## Limitations and Confidence Note` H2 in part 3 for CTO/CIO/CPO/CISO/COO; **CAIO has none** (it is embedded in prose) — the Contents code must handle its absence generically.
- **Stray in-body H1:** CPO and CAIO restate the title as a `# …` H1 *inside* §1 (after the first `## N)`); the others do not. It demotes to H4 (`demote_level(1) == 4`) and is excluded from Contents (it is not an originally-H2 section).
- **Range shorthand uses both `to` and `through`**, across C, M, **and** citations: `C-01 to C-14`, `C-01 through C-14`, `M-01 to M-31`, `M-01 through M-08`, `[1] to [49]`, `[21] through [26]`. No en-dash/hyphen ID ranges exist. Both endpoints of a range stay plain text.
- **Every `---` in the bodies is a thematic break (hr), never a Setext heading** — verified zero Setext headings corpus-wide, so the text demoter may safely raise on Setext input as a forward guard.

---

## File Structure

**Create:**
- `tools/competency_tools/publish_md.py` — the only new module (all units below). I/O confined to `build_published_md`.
- `tools/tests/test_publish_md.py` — unit tests for the pure functions + an in-memory end-to-end over a fixture role and over the real corpus.
- `<role>-framework/published/<role>-framework.md` — the six committed deliverables (generated in Task 10, then committed).

**Modify:**
- `tools/competency_tools/publish.py` — extract `demote_level`/`part_header_text` primitives (HTML bytes unchanged); make `publish_role` dual-emit.
- `tools/competency_tools/cli.py` — `_publish` builds+writes both artifacts.
- `tools/tests/test_publish_oracle.py` — byte-pin all six `.md` + anchor-resolve + determinism.
- `docs/handbook/publishing.md`, `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `CLAUDE.md`, `README.md` — staleness (Task 12).

**The final `publish_md.py` public surface:** `build_published_md(role_yaml) -> (Path, str)`, plus the pure units `gh_slugify`, `iter_headings`, `demote_headings`, `detect_homes`, `linkify_refs`, `build_cover_md`, `build_contents_md`, `stitch_md`, `check_md_anchors`, and the dataclasses `Heading`, `Homes`, `_MdPart`. Every transform is a pure function of its inputs; only `build_published_md` touches the disk.

---

## Task 1: Shared-seam refactor in `publish.py` (HTML bytes unchanged)

Extract two primitives so the Markdown demoter and part-header reuse the **rule**, not a copy. The existing HTML oracle proves bytes are unchanged.

**Files:**
- Modify: `tools/competency_tools/publish.py:165-169` (`_demote`), `:237-238` (`_part_header_text`)
- Test: `tools/tests/test_publish.py` (add two unit tests)

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import demote_level, part_header_text


def test_demote_level_rule():
    # A stray in-body h1 drops to h4 (below section level); every other heading +1, clamped at h6.
    assert demote_level(1) == 4
    assert [demote_level(n) for n in (2, 3, 4, 5, 6)] == [3, 4, 5, 6, 6]


def test_part_header_text_format():
    assert part_header_text(1, 3, "Framework and Crosswalks") == "Part 1 of 3 — Framework and Crosswalks"
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "demote_level or part_header_text" -q`
Expected: FAIL — `ImportError: cannot import name 'demote_level'`.

- [ ] **Step 3: Extract the primitives**

In `tools/competency_tools/publish.py`, replace the `_demote` function (lines ~165–169):

```python
def demote_level(n: int) -> int:
    """A body heading's demoted level: a stray in-body h1 drops to h4 (below section level); every
    other heading goes +1, clamped at h6. Shared by the HTML token demoter and the Markdown text
    demoter so both outlines match."""
    return 4 if n == 1 else min(n + 1, 6)


def _demote(tag: str) -> str:
    return f"h{demote_level(int(tag[1]))}"
```

Replace `_part_header_text` (lines ~237–238):

```python
def part_header_text(index: int, total: int, label: str) -> str:
    """`Part i of n — {label}` — the synthesized part-header text shared by the HTML <h2> and the
    Markdown `## ` header so both read identically (em-dash separator kept on purpose)."""
    return f"Part {index} of {total} — {label}"


def _part_header_text(p: PreparedPart) -> str:
    return part_header_text(p.index, p.total, p.label)
```

- [ ] **Step 4: Run the new unit tests AND the HTML oracle (prove bytes unchanged)**

Run: `cd tools && python3 -m pytest tests/test_publish.py tests/test_publish_oracle.py -q`
Expected: PASS — the two new tests pass, and all six `test_published_html_is_byte_pinned` still pass (the extracted primitives return the identical strings, so no HTML byte drifts).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "refactor(publish): extract demote_level + part_header_text shared seam"
```

---

## Task 2: `publish_md.py` scaffold + `gh_slugify`

**Files:**
- Create: `tools/competency_tools/publish_md.py`
- Create: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Create `tools/tests/test_publish_md.py`:

```python
from competency_tools.publish_md import gh_slugify


def test_gh_slugify_worked_examples():
    # The §3.2 fixtures — these are the slugs GitHub generates for the corpus's heading texts.
    seen: dict[str, int] = {}
    assert gh_slugify("7) KPI/OKR and Formulas Library", seen) == "7-kpiokr-and-formulas-library"
    assert gh_slugify("14) References", seen) == "14-references"
    # The em-dash is dropped and its surrounding spaces collapse to a DOUBLE hyphen — the exact
    # slug the synthesized part header carries on GitHub (publish.slugify would collapse it to one).
    assert gh_slugify("Part 1 of 3 — Framework and Crosswalks", seen) == "part-1-of-3--framework-and-crosswalks"
    # Punctuation set: quotes and parens dropped, the internal hyphen kept.
    assert gh_slugify('What "world-class" means (definition)', seen) == "what-world-class-means-definition"


def test_gh_slugify_document_order_dedup():
    # First occurrence keeps the bare slug; later identical headings get -1, -2 in document order.
    seen: dict[str, int] = {}
    a = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    b = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    assert a == "c-01-technology-vision-strategy-and-bets"
    assert b == "c-01-technology-vision-strategy-and-bets-1"


def test_gh_slugify_dedup_against_natural_collision():
    # A natural "...-1" heading reserves that slug, so a later collision skips to -2 (github-slugger
    # semantics: the generated suffix is itself checked against seen).
    seen: dict[str, int] = {}
    assert gh_slugify("Foo", seen) == "foo"
    assert gh_slugify("Foo 1", seen) == "foo-1"
    assert gh_slugify("Foo", seen) == "foo-2"
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -q`
Expected: FAIL — `ModuleNotFoundError: No module named 'competency_tools.publish_md'`.

- [ ] **Step 3: Create the module + `gh_slugify`**

Create `tools/competency_tools/publish_md.py`:

```python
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
from dataclasses import dataclass, field
from pathlib import Path

from .config import RoleConfig, load_role
from .publish import (
    _COVER_NOTE,
    _NUM_SEC,
    _heading_text,
    _label_from_filename,
    demote_level,
    md_to_tokens,
    part_header_text,
    sha256_12,
    split_banner,
    validate_prefix,
)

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
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -q`
Expected: PASS (4 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): module scaffold + gh_slugify (faithful github-slugger)"
```

---

## Task 3: `Heading` + `iter_headings` + `demote_headings`

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`:

```python
from competency_tools.publish_md import Heading, demote_headings, iter_headings

_BODY = (
    "## 1) Cover and Snapshot\n"
    "\n"
    "# Restated Title\n"
    "\n"
    '### What "world-class" means\n'
    "\n"
    "Prose with a `## not a heading` code span.\n"
    "\n"
    "```text\n"
    "## also not a heading\n"
    "#### nor this\n"
    "```\n"
    "\n"
    "#### C-01 Technology Vision\n"
)


def test_iter_headings_levels_text_and_skips_code():
    hs = iter_headings(_BODY)
    assert [(h.level, h.text) for h in hs] == [
        (2, "1) Cover and Snapshot"),
        (1, "Restated Title"),
        (3, 'What "world-class" means'),
        (4, "C-01 Technology Vision"),
    ]
    # The fenced `## also not a heading` / `#### nor this` lines are NOT headings.


def test_demote_headings_mirrors_html_rule_and_leaves_code():
    out = demote_headings(_BODY)
    lines = out.split("\n")
    assert lines[0] == "### 1) Cover and Snapshot"        # h2 -> h3
    assert lines[2] == "#### Restated Title"              # stray in-body h1 -> h4
    assert lines[4] == '#### What "world-class" means'    # h3 -> h4
    assert lines[-1] == "##### C-01 Technology Vision"    # h4 -> h5
    assert "## also not a heading" in out                 # fenced code untouched
    assert "Prose with a `## not a heading` code span." in out


def test_iter_headings_raises_on_setext():
    import pytest
    with pytest.raises(ValueError, match="non-ATX"):
        iter_headings("Title\n---\n\nbody\n")
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "iter_headings or demote_headings" -q`
Expected: FAIL — `ImportError: cannot import name 'Heading'`.

- [ ] **Step 3: Implement `Heading`, `iter_headings`, `demote_headings`**

Add to `tools/competency_tools/publish_md.py`:

```python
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
    lines = body.split("\n")
    for h in iter_headings(body):
        m = _ATX.match(lines[h.line])
        if m is None or len(m.group(2)) != h.level:
            raise ValueError(f"heading line {h.line} did not match its token markup: {lines[h.line]!r}")
        indent, _hashes, rest = m.group(1), m.group(2), m.group(3)
        lines[h.line] = f"{indent}{'#' * demote_level(h.level)}{rest}"
    return "\n".join(lines)
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "iter_headings or demote_headings" -q`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): Heading + iter_headings + demote_headings text demoter"
```

---

## Task 4: `detect_homes` (structural, section-title-keyed, slug-agnostic)

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`:

```python
from competency_tools.publish_md import Homes, detect_homes


def _h(level, text, slug):
    return Heading(level=level, nesting=0, text=text, line=0, slug=slug)


def test_detect_homes_first_competency_and_section_titles():
    # Shape-agnostic: the KPI registry below is a #### heading (COO/CAIO shape); detect_homes finds
    # the M home by the SECTION TITLE, never the per-metric heading.
    headings = [
        _h(4, "C-01 Vision", "c-01-vision"),            # first def -> the home
        _h(2, "7) KPI/OKR and Formulas Library", "7-kpiokr-and-formulas-library"),
        _h(4, "M-01 Operating Margin", "m-01-operating-margin"),  # per-metric heading: NOT a home
        _h(2, "14) References", "14-references"),
        _h(4, "C-01 Vision", "c-01-vision-1"),          # part-2 rubric duplicate: ignored (first wins)
    ]
    homes = detect_homes(headings)
    assert homes.competency == {"C-01": "c-01-vision"}
    assert homes.kpi_section == "7-kpiokr-and-formulas-library"
    assert homes.references_section == "14-references"


def test_detect_homes_number_agnostic_for_caio_offset():
    headings = [
        _h(2, "8) KPI/OKR and Formulas Library", "8-kpiokr-and-formulas-library"),
        _h(2, "15) References", "15-references"),
    ]
    homes = detect_homes(headings)
    assert homes.kpi_section == "8-kpiokr-and-formulas-library"
    assert homes.references_section == "15-references"


def test_detect_homes_fails_loud_on_missing_or_duplicate_section():
    import pytest
    with pytest.raises(ValueError, match="KPI/OKR and Formulas Library"):
        detect_homes([_h(2, "14) References", "14-references")])  # no KPI section
    with pytest.raises(ValueError, match="References"):
        detect_homes([                                            # two References sections
            _h(2, "7) KPI/OKR and Formulas Library", "7-kpiokr-and-formulas-library"),
            _h(2, "14) References", "14-references"),
            _h(2, "15) References", "15-references"),
        ])
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k detect_homes -q`
Expected: FAIL — `ImportError: cannot import name 'Homes'`.

- [ ] **Step 3: Implement `Homes` + `detect_homes`**

Add to `tools/competency_tools/publish_md.py`:

```python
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
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k detect_homes -q`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): detect_homes — section-title-keyed canonical homes"
```

---

## Task 5: `linkify_refs` (inline cross-reference linker)

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`:

```python
from competency_tools.publish_md import linkify_refs

_HOMES = Homes(
    competency={"C-01": "c-01-vision", "C-02": "c-02-arch"},
    kpi_section="7-kpiokr-and-formulas-library",
    references_section="14-references",
)


def test_linkify_single_tokens():
    body = "A bet (C-01) measured by M-18 and M-26, cited [1].\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == (
        "A bet ([C-01](#c-01-vision)) measured by [M-18](#7-kpiokr-and-formulas-library) and "
        "[M-26](#7-kpiokr-and-formulas-library), cited [[1]](#14-references).\n"
    )
    assert missing == []


def test_linkify_skips_ranges_in_every_family():
    body = "Spans C-01 to C-14, M-01 through M-31, and [1] to [49] stay plain.\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == body                       # nothing rewritten
    assert missing == []


def test_linkify_skips_code_spans_fences_and_existing_links():
    body = (
        "Inline `M-01` and `[1]` stay plain.\n"
        "An [existing M-02 link](#elsewhere) is untouched.\n"
        "\n"
        "```\nM-01 and [1] in a fence stay plain\n```\n"
        "\n"
        "#### M-01 Heading line is never linkified\n"
    )
    out, missing = linkify_refs(body, _HOMES)
    assert "`M-01`" in out and "`[1]`" in out
    assert "[existing M-02 link](#elsewhere)" in out
    assert "M-01 and [1] in a fence stay plain" in out
    assert "#### M-01 Heading line is never linkified" in out
    assert missing == []


def test_linkify_collects_missing_competency_home():
    body = "Reference to C-99 has no definition heading.\n"
    out, missing = linkify_refs(body, _HOMES)
    assert out == body                       # left plain, never linked to a guess
    assert missing == ["C-99"]
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k linkify -q`
Expected: FAIL — `ImportError: cannot import name 'linkify_refs'`.

- [ ] **Step 3: Implement `linkify_refs`**

Add to `tools/competency_tools/publish_md.py`:

```python
# Protected inline spans, left verbatim: code spans (backtick runs) and existing inline
# links/images. Reference-style links are forbidden in the body (validate_prefix rejects banner
# ref-defs), so a flat `[text](url)` / `![alt](url)` match is complete. One capturing group so
# re.split keeps the protected spans at odd indices.
_PROTECT = re.compile(r"(`+[^`]*`+|!?\[[^\]]*\]\([^)]*\))")
# Range shorthand in any family — BOTH endpoints stay plain text (a span, not a single target).
# `to` and `through` both occur in the corpus, across C, M, and citations. One capturing group.
_RANGE = re.compile(
    r"([CM]-\d{2}\s+(?:to|through)\s+[CM]-\d{2}|\[\d+\]\s+(?:to|through)\s+\[\d+\])"
)
# A single linkable token: a competency id, a metric id, or a bracketed numeric citation. `M-XX`
# placeholders (literal uppercase X) and `A-NN` archetypes never match (digits / no `A` arm).
_TOKEN = re.compile(r"C-\d{2}|M-\d{2}|\[\d+\]")


def _link_token(tok: str, homes: Homes, missing: list[str]) -> str:
    if tok[0] == "C":
        slug = homes.competency.get(tok)
        if slug is None:
            missing.append(tok)             # no definition heading -> never linked to a guess
            return tok
        return f"[{tok}](#{slug})"           # deep link to the competency definition
    if tok[0] == "M":
        return f"[{tok}](#{homes.kpi_section})"          # section-level
    return f"[{tok}](#{homes.references_section})"        # citation [n], section-level


def _linkify_line(line: str, homes: Homes, missing: list[str]) -> str:
    out: list[str] = []
    for j, seg in enumerate(_PROTECT.split(line)):
        if j % 2 == 1:                       # a protected code span / existing link
            out.append(seg)
            continue
        for k, sub in enumerate(_RANGE.split(seg)):
            if k % 2 == 1:                   # a protected range shorthand
                out.append(sub)
                continue
            out.append(_TOKEN.sub(lambda m: _link_token(m.group(0), homes, missing), sub))
    return "".join(out)


def linkify_refs(body: str, homes: Homes) -> tuple[str, list[str]]:
    """Wrap every qualifying inline C-NN / M-NN / [n] occurrence in `[token](#home-slug)`. Skips
    heading lines and fenced code blocks (located via the token map), inline code spans and existing
    links (regex-protected), and range shorthand in every family. A C-NN whose definition heading is
    missing is collected (never linked to a guess) and returned so the build fails; M-NN and [n]
    always resolve to their section home (detect_homes already proved both sections exist).

    A `[n]` becomes `[[n]](#refs)` — CommonMark allows balanced brackets in link text, so GitHub
    renders a clickable `[n]`. Regular `[text](#slug)` links render inside GitHub table cells, so
    cross-references in crosswalk/registry tables (e.g. CPO's M-NN table) link normally."""
    tokens, _ = md_to_tokens(body)
    protected_lines: set[int] = set()
    for tok in tokens:
        if tok.map is None:
            continue
        if tok.type in ("fence", "code_block"):
            protected_lines.update(range(tok.map[0], tok.map[1]))   # map end is exclusive
        elif tok.type == "heading_open":
            protected_lines.add(tok.map[0])
    missing: list[str] = []
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if i not in protected_lines:
            lines[i] = _linkify_line(line, homes, missing)
    return "\n".join(lines), missing
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k linkify -q`
Expected: PASS (4 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): linkify_refs — inline C/M/[n] GitHub-slug cross-references"
```

---

## Task 6: `build_cover_md` + `build_contents_md` + `_MdPart`

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`:

```python
from types import SimpleNamespace

from competency_tools.publish import _COVER_NOTE
from competency_tools.publish_md import _MdPart, build_contents_md, build_cover_md


def test_build_cover_md_h1_version_note_and_part_pins_only():
    rc = SimpleNamespace(title="World-Class CTO Competency Framework", version="v1.0", date="2026-05-29")
    pins = [("cto-framework-part1-x.md", "a1b2c3d4e5f6"),
            ("cto-framework-part2-x.md", "0f0f0f0f0f0f"),
            ("cto-framework-part3-x.md", "121212121212")]
    out = build_cover_md(rc, pins)
    lines = out.split("\n")
    assert lines[0] == "# World-Class CTO Competency Framework"     # the sole H1
    assert lines[1] == "v1.0 · 2026-05-29"
    assert f"> {_COVER_NOTE}" in out                                # the shared one-document note
    assert "<details><summary>Provenance</summary>" in out
    assert "- `cto-framework-part1-x.md` `a1b2c3d4e5f6`" in out
    assert "theme.css" not in out                                  # no theme pin in the Markdown cover


def test_build_contents_md_bold_label_parts_and_nested_sections():
    parts = [
        _MdPart(index=1, label="Framework", header_text="Part 1 of 3 — Framework",
                orig_headings=[], demoted_body="", header_slug="part-1-of-3--framework",
                sections=[(1, "1) Cover and Snapshot", "1-cover-and-snapshot"),
                          (None, "Limitations and Confidence Note", "limitations-and-confidence-note")]),
    ]
    out = build_contents_md(parts)
    assert out.split("\n")[0] == "**Contents**"     # bold label, NOT a heading (parts stay the only H2)
    assert "- [Part 1 of 3 — Framework](#part-1-of-3--framework)" in out
    assert "  - [1) Cover and Snapshot](#1-cover-and-snapshot)" in out
    assert "  - [Limitations and Confidence Note](#limitations-and-confidence-note)" in out
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "cover_md or contents_md" -q`
Expected: FAIL — `ImportError: cannot import name '_MdPart'`.

- [ ] **Step 3: Implement `_MdPart`, `build_cover_md`, `build_contents_md`**

Add to `tools/competency_tools/publish_md.py`:

```python
@dataclass
class _MdPart:
    """One prepared part, filled progressively across build_published_md's passes."""
    index: int
    label: str
    header_text: str
    orig_headings: list[Heading]
    demoted_body: str
    header_slug: str = ""
    sections: list[tuple[int | None, str, str]] = field(default_factory=list)  # (number|None, text, slug)
    sec_lo: int = 0
    sec_hi: int = 0
    body: str = ""                                                             # demoted + linkified


def build_cover_md(rc: RoleConfig, pins: list[tuple[str, str]]) -> str:
    """The Markdown cover: the sole H1 title, the version·date line, the shared one-document note as
    a blockquote, and a collapsible <details> provenance block of the three part sha256[:12] pins
    (NO theme pin — the Markdown inlines no theme). Pure: data in, text out, no clock."""
    rows = "\n".join(f"- `{name}` `{h}`" for name, h in pins)
    return "\n".join([
        f"# {rc.title}",
        f"{rc.version} · {rc.date}",
        "",
        f"> {_COVER_NOTE}",
        "",
        "<details><summary>Provenance</summary>",
        "",
        rows,
        "",
        "</details>",
        "",
    ])


def build_contents_md(parts: list[_MdPart]) -> str:
    """The Contents block — a bold `**Contents**` line (NOT a heading, so Parts stay the only H2s
    and the platform outline is clean), then each part as a top-level bullet linking to its
    synthesized header, with its numbered sections (and any unnumbered closing h2) nested beneath,
    each an in-document GitHub-slug link."""
    lines = ["**Contents**", ""]
    for p in parts:
        lines.append(f"- [{p.header_text}](#{p.header_slug})")
        for _num, text, slug in p.sections:
            lines.append(f"  - [{text}](#{slug})")
    return "\n".join(lines) + "\n"
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "cover_md or contents_md" -q`
Expected: PASS (2 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): _MdPart + build_cover_md + build_contents_md"
```

---

## Task 7: `stitch_md` + `check_md_anchors`

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`:

```python
from competency_tools.publish_md import check_md_anchors, stitch_md


def test_stitch_md_layout():
    cover = "# Title\nv1.0 · 2026-05-29\n"
    contents = "**Contents**\n\n- [Part 1 of 1 — F](#part-1-of-1--f)\n"
    part = _MdPart(index=1, label="F", header_text="Part 1 of 1 — F", orig_headings=[],
                   demoted_body="", sec_lo=1, sec_hi=4, body="### 1) Cover\n\nProse.\n")
    out = stitch_md(cover, contents, [part])
    assert out == (
        "# Title\n"
        "v1.0 · 2026-05-29\n"
        "\n"
        "**Contents**\n"
        "\n"
        "- [Part 1 of 1 — F](#part-1-of-1--f)\n"
        "\n"
        "## Part 1 of 1 — F\n"
        "\n"
        "*Sections 1–4*\n"
        "\n"
        "### 1) Cover\n"
        "\n"
        "Prose.\n"
    )


def test_check_md_anchors_passes_when_every_href_resolves():
    md = (
        "# Title\n\n"
        "- [Go](#1-cover)\n\n"
        "### 1) Cover\n\n"
        "See [M-01](#7-kpiokr-and-formulas-library).\n\n"
        "## 7) KPI/OKR and Formulas Library\n"
    )
    assert check_md_anchors(md) == []


def test_check_md_anchors_reports_dangling_link():
    md = "# Title\n\n[broken](#nope)\n\n### 1) Cover\n"
    errs = check_md_anchors(md)
    assert errs == ["dangling internal link #nope (no matching heading slug)"]
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "stitch_md or check_md_anchors" -q`
Expected: FAIL — `ImportError: cannot import name 'stitch_md'`.

- [ ] **Step 3: Implement `stitch_md` + `check_md_anchors`**

Add to `tools/competency_tools/publish_md.py`:

```python
def stitch_md(cover: str, contents: str, parts: list[_MdPart]) -> str:
    """Assemble the file: cover + Contents + each prepared part (a synthesized `## Part i of n —
    {label}` header, a `*Sections X–Y*` line below it (a separate line so it never changes the
    header slug), then the demoted, linkified body). Blocks are single-blank-line separated; the
    file ends in exactly one newline. Deterministic byte layout."""
    chunks = [cover.rstrip("\n"), contents.rstrip("\n")]
    for p in parts:
        header = f"## {p.header_text}"
        span = f"*Sections {p.sec_lo}–{p.sec_hi}*"        # en-dash; published artifacts are not dash-audited
        chunks.append("\n\n".join([header, span, p.body.rstrip("\n")]))
    return "\n\n".join(chunks) + "\n"


def check_md_anchors(markdown: str) -> list[str]:
    """The Markdown analog of publish.check_published_anchors: every emitted `](#slug)` must resolve
    to a heading slug gh_slugify generates for THIS document (internal resolvability + correct-home;
    spec §6). Re-parses the final stitched markdown with markdown-it (so fenced code is ignored and
    only real links count), gh_slugifies all ATX headings in document order under one shared `seen`
    — the same sequence and dedup the build used — and reports every internal href with no matching
    heading slug. Scope honesty: this proves internal consistency + determinism, NOT GitHub-side
    rendering correctness (that rests on gh_slugify's faithfulness + the §3.2 manual spot-check)."""
    tokens, _ = md_to_tokens(markdown)
    seen: dict[str, int] = {}
    valid: set[str] = set()
    hrefs: list[str] = []
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            valid.add(gh_slugify(_heading_text(tokens[i + 1]), seen))
        elif tok.type == "inline" and tok.children:
            for child in tok.children:
                if child.type == "link_open":
                    href = child.attrGet("href") or ""
                    if href.startswith("#") and len(href) > 1:   # ignore a bare "#" top-of-doc link
                        hrefs.append(href[1:])
    return [f"dangling internal link #{h} (no matching heading slug)" for h in hrefs if h not in valid]
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k "stitch_md or check_md_anchors" -q`
Expected: PASS (3 tests).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): stitch_md + check_md_anchors self-validation"
```

---

## Task 8: `build_published_md` (the orchestration seam)

**Files:**
- Modify: `tools/competency_tools/publish_md.py`
- Test: `tools/tests/test_publish_md.py`

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py`. This builds a minimal two-section fixture role end-to-end **and** asserts the real CTO corpus builds clean (deterministic, no dangling anchors, no missing homes):

```python
import pytest

from competency_tools.config import load_role
from competency_tools.models import ROLES
from competency_tools.publish_md import build_published_md
from tests.conftest import REPO, make_role


def _fixture_role(tmp_path):
    # Two parts: §1 with a competency def + an inline ref, §2 with the two required section homes.
    part1 = (
        "# Banner Title\n"
        "## Part 1 of 2: F\n"
        "\n"
        "## 1) Cover and Snapshot\n"
        "\n"
        "Bet C-01 measured by M-01, cited [1]. Range C-01 to C-01 stays plain.\n"
        "\n"
        "#### C-01 Vision and Strategy\n"
        "\n"
        "Definition prose.\n"
    )
    part2 = (
        "# Banner Title\n"
        "## Part 2 of 2: M\n"
        "\n"
        "## 7) KPI/OKR and Formulas Library\n"
        "\n"
        "**M-01 Spend.** Definition.\n"
        "\n"
        "## 14) References\n"
        "\n"
        "1. A source.\n"
        "\n"
        "## Limitations and Confidence Note\n"
        "\n"
        "Reverify before board use.\n"
    )
    return make_role(
        tmp_path / "t-framework", id="t", title="Test Framework", version="v1.0", date="2026-05-29",
        kpi_range={"prefix": "M", "first": 1, "last": 1},
        competency_range={"prefix": "C", "first": 1, "last": 1},
        parts=[
            {"file": "t-framework-part1-f.md", "banner_id": "b1", "prose": [], "normalize": [], "label": "F"},
            {"file": "t-framework-part2-m.md", "banner_id": "b2", "prose": [], "normalize": [], "label": "M"},
        ],
        banners={"b1": "# Banner Title\n", "b2": "# Banner Title\n"},
        output={"t-framework-part1-f.md": part1, "t-framework-part2-m.md": part2},
    )


def test_build_published_md_end_to_end(tmp_path):
    role_yaml = _fixture_role(tmp_path)
    out, md = build_published_md(role_yaml)
    assert out.name == "t-framework.md"
    assert out.parent.name == "published"
    # Cover H1 + part headers are the only H1/H2 structure; sections demote to H3.
    assert md.startswith("# Test Framework\nv1.0 · 2026-05-29\n")
    assert "## Part 1 of 2 — F" in md and "## Part 2 of 2 — M" in md
    assert "### 1) Cover and Snapshot" in md
    assert "##### C-01 Vision and Strategy" in md          # h4 def -> h5 after demotion
    # Cross-references: C deep-links to its definition, M/[n] to their section homes.
    assert "[C-01](#c-01-vision-and-strategy)" in md
    assert "[M-01](#7-kpiokr-and-formulas-library)" in md
    assert "[[1]](#14-references)" in md
    assert "C-01 to C-01 stays plain" in md                # range untouched


def test_build_published_md_is_deterministic(tmp_path):
    role_yaml = _fixture_role(tmp_path)
    _, a = build_published_md(role_yaml)
    _, b = build_published_md(role_yaml)
    assert a == b


@pytest.mark.parametrize("role", ROLES)
def test_build_published_md_real_corpus_clean(role):
    # Every real role builds with no dangling anchor and no unhomed cross-reference.
    role_yaml = REPO / f"{role}-framework" / "role.yaml"
    out, md = build_published_md(role_yaml)
    assert out == REPO / f"{role}-framework" / "published" / f"{role}-framework.md"
    assert check_md_anchors(md) == []
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k build_published_md -q`
Expected: FAIL — `ImportError: cannot import name 'build_published_md'`.

- [ ] **Step 3: Implement `build_published_md`**

Add to `tools/competency_tools/publish_md.py`:

```python
def _section_number(text: str) -> int | None:
    m = _NUM_SEC.match(text)
    return int(m.group(1)) if m is not None else None


def build_published_md(role_yaml: Path) -> tuple[Path, str]:
    """Build (output_path, markdown) for a role WITHOUT writing. Reads the role's committed
    output/*.md, strips+validates each banner (shared with the HTML), demotes headings, gh-slugs the
    whole document in one pass, detects the cross-reference homes, linkifies, and stitches a single
    GitHub-rendered document, then self-validates (no dangling anchor, no unhomed reference) before
    returning. Splitting build from write lets a batch build every role first (all-or-nothing)."""
    rc = load_role(role_yaml)
    total = len(rc.parts)

    # 1) Read + prepare each part (banner strip/validate, demote, collect original headings).
    pins: list[tuple[str, str]] = []
    parts: list[_MdPart] = []
    for i, part in enumerate(rc.parts, start=1):
        data = rc.output_path(part.file).read_bytes()
        pins.append((part.file, sha256_12(data)))
        label_id = f"part {i}"
        prefix, body = split_banner(data.decode("utf-8"), part_label=label_id)
        validate_prefix(prefix, part_label=label_id)
        label = part.label or _label_from_filename(part.file)
        parts.append(_MdPart(index=i, label=label,
                            header_text=part_header_text(i, total, label),
                            orig_headings=iter_headings(body),
                            demoted_body=demote_headings(body)))

    # 2) Slug the whole final document in document order under ONE shared `seen`: the cover H1,
    #    then each part's synthesized header H2 + its body headings. Heading TEXT is unchanged by
    #    demotion, so these slugs match what check_md_anchors re-derives from the final markdown.
    seen: dict[str, int] = {}
    cover_h = Heading(level=1, nesting=0, text=rc.title, line=-1)
    cover_h.slug = gh_slugify(cover_h.text, seen)
    all_headings = [cover_h]
    for p in parts:
        ph = Heading(level=2, nesting=0, text=p.header_text, line=-1)
        ph.slug = gh_slugify(ph.text, seen)
        p.header_slug = ph.slug
        all_headings.append(ph)
        for h in p.orig_headings:
            h.slug = gh_slugify(h.text, seen)
            all_headings.append(h)

    # 3) Cross-reference homes (fails loudly on a missing/duplicate section title).
    homes = detect_homes(all_headings)

    # 4) Per-part Contents sections (originally-h2, top-level only — the stray in-body title is h1,
    #    so it is excluded; an unnumbered closing Limitations h2 is included with number None) + span.
    for p in parts:
        p.sections = [(_section_number(h.text), h.text, h.slug)
                      for h in p.orig_headings if h.level == 2 and h.nesting == 0]
        nums = [n for n, _, _ in p.sections if n is not None]
        if not nums:                       # split_banner guarantees a leading "## N)"
            raise ValueError(f"part {p.index}: no '## N)' section heading found")
        p.sec_lo, p.sec_hi = min(nums), max(nums)

    # 5) Linkify each demoted body; a C-NN with no definition heading fails the build.
    missing: list[str] = []
    for p in parts:
        p.body, part_missing = linkify_refs(p.demoted_body, homes)
        missing += part_missing
    if missing:
        raise ValueError(f"{rc.id}: cross-reference tokens with no home: {sorted(set(missing))}")

    # 6) Assemble + self-validate.
    markdown = stitch_md(build_cover_md(rc, pins), build_contents_md(parts), parts)
    errs = check_md_anchors(markdown)
    if errs:
        raise ValueError(f"{rc.id}: unresolved internal anchors: {errs}")
    return rc.role_dir / "published" / f"{rc.id}-framework.md", markdown
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k build_published_md -q`
Expected: PASS — the fixture end-to-end, the determinism check, and all six real-corpus builds (the real-corpus test proves every role strips, slugs, homes, links, and self-validates clean; if a role fails here it surfaces a genuine integrity issue, not a plan defect).

- [ ] **Step 5: Run the whole new suite + ruff**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -q && ruff check competency_tools/publish_md.py tests/test_publish_md.py`
Expected: PASS, no lint errors.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/publish_md.py tools/tests/test_publish_md.py
git commit -m "feat(publish-md): build_published_md — stitch one GitHub-rendered doc per seat"
```

---

## Task 9: Dual-emit — `publish_role` + CLI `_publish` write both artifacts

**Files:**
- Modify: `tools/competency_tools/publish.py:351-355` (`publish_role`)
- Modify: `tools/competency_tools/cli.py:501-511` (`_publish`)
- Test: `tools/tests/test_publish_md.py` (CLI integration)

- [ ] **Step 1: Write the failing test**

Add to `tools/tests/test_publish_md.py` (reuses `cli_run` + the real `cio` role, which is cheap and already committed):

```python
from tests.conftest import cli_run


def test_cli_publish_writes_and_prints_both_artifacts():
    # `publish cio` must build+write the .html AND the .md and print both paths. Run from a clean
    # tree; restore afterward so the working tree is unchanged (the oracle checks committed bytes).
    res = cli_run("publish", "cio")
    assert res.returncode == 0, res.stderr
    assert "cio-framework/published/cio-framework.html" in res.stdout
    assert "cio-framework/published/cio-framework.md" in res.stdout
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k cli_publish -q`
Expected: FAIL — only the `.html` path is printed (the `.md` assertion fails).

- [ ] **Step 3: Make `publish_role` dual-emit**

In `tools/competency_tools/publish.py`, replace `publish_role` (lines ~351–355):

```python
def publish_role(role_yaml: Path) -> list[Path]:
    """Build + write BOTH published artifacts (.html and .md) for one role, all-or-nothing within
    the role: build both first (a failure in either writes neither), then write both. Returns the
    two written paths. `publish all` (cli._publish) builds every role's pair before writing any, so
    a mid-batch failure leaves the whole committed set untouched."""
    from .publish_md import build_published_md   # lazy: publish_md imports from publish (avoid cycle)

    html_out, html = build_published(role_yaml)
    md_out, md = build_published_md(role_yaml)
    write_published(html_out, html)
    write_published(md_out, md)
    return [html_out, md_out]
```

- [ ] **Step 4: Make CLI `_publish` build+write both, all-or-nothing**

In `tools/competency_tools/cli.py`, replace `_publish` (lines ~501–511):

```python
def _publish(args) -> int:
    from .publish import build_published, write_published
    from .publish_md import build_published_md

    roles = ROLES if args.role == "all" else (args.role,)
    # Build BOTH artifacts for every role first, so any failure (malformed output, dangling anchor,
    # unhomed cross-reference) aborts before a single write — `publish all` stays all-or-nothing
    # across roles, and within a role it is both files or neither.
    built: list[tuple[Path, str]] = []
    for role in roles:
        ry = _role_yaml(role)
        built.append(build_published(ry))
        built.append(build_published_md(ry))
    for out, content in built:
        write_published(out, content)
        print(f"published {out.relative_to(REPO)}")
    return 0
```

`Path` is already imported in `cli.py` (line 5).

- [ ] **Step 5: Run it to verify it passes (then restore the tree)**

Run: `cd tools && python3 -m pytest tests/test_publish_md.py -k cli_publish -q && cd .. && git checkout -- cio-framework/published/ && git clean -fq cio-framework/published/`
Expected: PASS. The `git checkout` restores the tracked `.html` (byte-identical anyway) and `git clean -fq` removes the untracked `cio-framework.md` the test wrote (it is not committed until Task 10), leaving the tree clean.

> Note: `publish_role` now returns `list[Path]`; the only caller that reads its return value is none (the oracle ignores it). The type change is safe.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/publish.py tools/competency_tools/cli.py tools/tests/test_publish_md.py
git commit -m "feat(publish): publish_role + CLI emit both .html and .md per seat"
```

---

## Task 10: Generate + commit the six `published/*.md`

This is the artifact-generation step; the oracle (Task 11) then pins these bytes.

**Files:**
- Create: `<role>-framework/published/<role>-framework.md` (six files)

- [ ] **Step 1: Confirm `.gitignore` does not exclude `published/*.md`**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && git check-ignore cio-framework/published/cio-framework.md; echo "exit=$?"`
Expected: `exit=1` (nothing printed) — the path is **not** ignored, so it is committable. (The `.gitignore` has no `published`/`.md` exclusions; verified.)

- [ ] **Step 2: Generate all six `.md` (and re-confirm the `.html` is unchanged)**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && make publish-all`
Expected: prints twelve `published …` lines (an `.html` and a `.md` per role).

- [ ] **Step 3: Confirm only the six new `.md` are new and the six `.html` did not drift**

Run: `git status --short -- '*-framework/published/'`
Expected: six `??` (untracked) `published/<role>-framework.md` lines and **no** modified `.html` lines (the shared-seam refactor kept HTML bytes identical).

- [ ] **Step 4: Spot-check one rendered document visually**

Run: `sed -n '1,40p' cto-framework/published/cto-framework.md`
Expected: the cover H1 + `v1.0 · 2026-05-29`, the `> …` note, the `<details>` provenance with three part pins, `**Contents**`, the nested part/section links, then `## Part 1 of 3 — Framework and Crosswalks` and `*Sections 1–4*`. Confirm the Contents links read like `(#1-cover-and-snapshot)` and the part link carries the `--` double hyphen (`#part-1-of-3--framework-and-crosswalks`).

- [ ] **Step 5: Commit the six artifacts**

```bash
git add '*-framework/published/*.md'
git commit -m "feat(publish): commit board-ready Markdown for all six seats"
```

---

## Task 11: Extend `test_publish_oracle.py` — byte-pin + anchors + determinism for the `.md`

**Files:**
- Modify: `tools/tests/test_publish_oracle.py`

- [ ] **Step 1: Add the three `.md` oracle tests**

Add to `tools/tests/test_publish_oracle.py` (extend the imports and append the tests):

```python
from competency_tools.publish_md import build_published_md, check_md_anchors
```

```python
@pytest.mark.parametrize("role", ROLES)
def test_published_md_is_byte_pinned(role):
    publish_role(_role_yaml(role))   # writes both .html and .md
    rel = f"{role}-framework/published/{role}-framework.md"
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", rel],
                             cwd=REPO, capture_output=True, text=True)
    assert tracked.returncode == 0, f"{role} published Markdown is untracked — commit it: {rel}"
    r = subprocess.run(["git", "diff", "--exit-code", "--", rel],
                       cwd=REPO, capture_output=True, text=True)
    assert r.returncode == 0, f"{role} published Markdown drifted from committed:\n{r.stdout}"


@pytest.mark.parametrize("role", ROLES)
def test_published_md_anchors_resolve(role):
    md = (REPO / f"{role}-framework" / "published" / f"{role}-framework.md").read_text(encoding="utf-8")
    assert check_md_anchors(md) == []


@pytest.mark.parametrize("role", ROLES)
def test_published_md_is_deterministic(role):
    _, a = build_published_md(_role_yaml(role))
    _, b = build_published_md(_role_yaml(role))
    assert a == b
```

The existing `test_discarded_banner_prefix_matches_committed_pin` already protects the Markdown path's banner strip (the strip is shared via `split_banner`), so no new prefix test is needed.

- [ ] **Step 2: Run the full publish oracle**

Run: `cd tools && python3 -m pytest tests/test_publish_oracle.py -q`
Expected: PASS — all `.html` and `.md` byte-pins, anchor-resolve, and determinism tests green.

- [ ] **Step 3: Prove the gate is not vacuous (catches drift), then revert**

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
printf '\n<!-- drift -->\n' >> cto-framework/published/cto-framework.md
cd tools && python3 -m pytest tests/test_publish_oracle.py -k "cto and md_is_byte_pinned" -q; \
cd .. && git checkout -- cto-framework/published/cto-framework.md
```
Expected: the test **FAILS** on the mutated byte (`cto published Markdown drifted from committed`), then the `git checkout` restores it. This confirms the oracle genuinely gates `.md` drift.

- [ ] **Step 4: Commit**

```bash
git add tools/tests/test_publish_oracle.py
git commit -m "test(publish): byte-pin + anchor-resolve + determinism gate for the .md sibling"
```

---

## Task 12: Staleness — handbook, CLAUDE.md, README

Per CLAUDE.md, all docs a branch makes stale are updated in the same branch before the PR.

**Files:**
- Modify: `docs/handbook/publishing.md`, `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `CLAUDE.md`, `README.md`

- [ ] **Step 1: `docs/handbook/publishing.md` — document the `.md` sibling**

Update the opening paragraph (lines 3–5) so `publish` is described as writing **two** artifacts, and add a new section after "The theme / brand seam" (before "Committed and never hand-edited"):

```markdown
## The Markdown sibling (GitHub/Obsidian reading surface)

Alongside the board HTML, `publish` writes one **combined Markdown** file per seat at
`<role>-framework/published/<role>-framework.md`, stitching the three `output/` parts into a
single document that renders and navigates natively on GitHub (and renders, without clickable
links, in Obsidian). The HTML is the board hand-off / print-to-PDF artifact; the Markdown is the
reading/review surface where the HTML shows as raw source (GitHub PRs, the Obsidian vault).
`publish_role` builds and writes **both**, all-or-nothing, so they can never drift apart.

Same posture — **packaging, not re-authoring.** The only content removed is each part's legacy
banner, stripped at the first `## N)` heading by the **same** validated, pinned mechanism the HTML
uses (`split_banner` + `validate_prefix` + the `published_prefixes/` fixtures). Around the verbatim
body it adds only a synthesized cover, a Contents block, synthesized `## Part i of n — {label}`
headers, and intra-document links.

**Links are GitHub-tuned.** The Contents and cross-references use GitHub kebab-case heading slugs
(`gh_slugify`, a faithful in-repo `github-slugger` — no new dependency). They click on GitHub; in
Obsidian they do not resolve (Obsidian links headings by literal text — no single inline syntax
clicks on both), so Obsidian users navigate via the outline pane. The document still **renders**
correctly on both.

**Cross-reference precision.** `C-NN` deep-links to its competency definition heading (every role
has one). `M-NN` links to the **KPI/OKR and Formulas Library** section heading; `[n]` links to the
**References** section heading — *section-level*, because GitHub auto-anchors only headings, the
registry/citation bodies are heterogeneous across roles (table, bold paragraph, or `####` heading),
and injected `<a id>` anchors are flaky in table cells. `detect_homes` finds both sections by
**title** (number- and shape-agnostic, so CAIO's §8/§15 offset is generic) and **fails loudly** if
a section title is missing or non-unique. Range shorthand (`C-01 to C-14`, `M-01 through M-31`,
`[1] to [49]`), inline code, and fenced blocks are never linkified.

**GitHub-correctness limitation (stated honestly).** The byte-oracle proves the document is
*internally* consistent (every emitted `](#slug)` matches a heading slug we generate) and
deterministic; it does **not** prove GitHub-side rendering, because it pins our own output, not
GitHub's renderer. GitHub-correctness rests on (a) `gh_slugify` faithfully replicating
`github-slugger` (unit-tested against known pairs) and (b) a one-time manual spot-check of the
rendered links on the first push. This is the honest analog of the HTML path's renderer pin.
```

Also extend the "Committed and never hand-edited" section's update path to mention the `.md` is regenerated by the same `make publish` step, and add the `.md` to the determinism/drift-gate prose (the oracle now byte-pins both).

- [ ] **Step 2: `docs/handbook/architecture.md` — two artifacts**

In "The publish layer (presentation)" (lines ~114–137), change the description so `publish` reads `output/*.md` and writes **two** artifacts: the self-contained HTML and a GitHub-rendered combined Markdown (`published/<role>-framework.md`). Add a `pub --> md["published/{role}-framework.md<br/>(GitHub-rendered Markdown)"]` node to the mermaid diagram beside the `html` node (lines ~50–52).

- [ ] **Step 3: `docs/handbook/tooling.md` — `publish` writes `.html` + `.md`**

Update the `make publish` table row (line 27) and the `### Publish` section (lines 63–79) so each describes writing **both** `published/<role>-framework.html` and `published/<role>-framework.md`, and note the oracle now byte-pins both.

- [ ] **Step 4: `CLAUDE.md` — never hand-edit `published/*.md`; in the oracle + staleness list**

In the "Never hand-edit `published/*.html`" bullet (the publish bullet under "Regeneration and verification"), extend it to `published/*.html`/`published/*.md` (both generated by `competency publish`), and in the "Staleness is the branch's job" section add `published/<role>-framework.md` beside the `.html` re-publish obligation.

- [ ] **Step 5: `README.md` — repo map shows `published/*.md`**

In the repo map (lines ~59 and ~122), add a `published/*.md   one GitHub-rendered combined Markdown per role   ← packaged deliverable` line beside the `published/*.html` line, and update the `make publish` description (lines ~95, ~105–106) to mention both outputs.

- [ ] **Step 6: Verify the handbook has no broken `[[links]]` and renders**

Run: `grep -n "framework.md" docs/handbook/publishing.md README.md`
Expected: the new references are present and consistent.

- [ ] **Step 7: Commit**

```bash
git add docs/handbook/publishing.md docs/handbook/architecture.md docs/handbook/tooling.md CLAUDE.md README.md
git commit -m "docs(publish): document the GitHub-rendered Markdown sibling (staleness)"
```

---

## Task 13: Final verification gate

**Files:** none (verification only)

- [ ] **Step 1: Confirm the working tree is clean (no stray republished bytes)**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && git status --short`
Expected: empty (every change committed; no drifted `published/` bytes from the integration tests).

- [ ] **Step 2: Run the full verification gate for one role**

Run: `make check ROLE=cio`
Expected: PASS — `pytest -q` (incl. the extended publish oracle covering all six `.md`), `ruff check .`, `audit cio`, `facts check`, `fit validate` all green.

- [ ] **Step 3: Re-run `make check` for a second role with a different KPI-registry shape (COO `####` headings) and CAIO (§ offset + no Limitations h2)**

Run: `make check ROLE=coo && make check ROLE=caio`
Expected: PASS for both — proves the heading-shaped KPI registry (COO) and CAIO's §8/§15 offset with no standalone Limitations h2 both flow through the one code path.

- [ ] **Step 4: Confirm determinism — a second `publish-all` leaves the tree clean**

Run: `make publish-all && git status --short -- '*-framework/published/'`
Expected: empty — re-publishing yields byte-identical `.html` and `.md`, so nothing changes.

- [ ] **Step 5: Final commit if any doc tweak was needed (otherwise skip)**

```bash
git add -A && git commit -m "chore(publish): finalize Markdown sibling milestone" || echo "nothing to finalize"
```

---

## Manual follow-up (one-time, outside this plan — do not skip before merge)

Per spec §3.2, the byte-oracle cannot see GitHub's renderer. After the branch is pushed, open one role's `published/<role>-framework.md` on GitHub and **click a sample of each link family** — a Contents part link (verify the `--` double-hyphen slug resolves), a section link, a `C-NN` deep link, an `M-NN` link, and a `[n]` link — to confirm GitHub-side resolution. Record the spot-check outcome in the PR description. This is the honest GitHub-correctness check standing in for what the internal oracle cannot prove.

---

## Self-review notes (spec coverage)

- **D1/D2 (why + one file):** Tasks 8/10 — one stitched `.md` per seat.
- **D3 (GitHub link target) + §3.2 limitation + tension §10:** `gh_slugify` (Task 2), publishing.md + the manual spot-check (Task 12 / follow-up).
- **D4/D10 (section-level M/`[n]`, deep C; heterogeneous shapes):** `detect_homes` (Task 4, tested across the real shapes in Task 8's corpus test).
- **D5 (committed + byte-gated):** Tasks 10/11.
- **D6 (composed with HTML, all-or-nothing, both paths printed):** Task 9.
- **D7 (no new dependency — pure-Python slugger):** Task 2 reuses M1's `markdown-it-py`.
- **D8 (new module, text transform):** the whole of `publish_md.py`.
- **D9 (determinism, no wall-clock):** `build_cover_md` uses `role.yaml` date; determinism tests in Tasks 8/11.
- **§3.1 anatomy (sole H1, Parts only H2, sections H3, `Sections X–Y` separate line, `**Contents**` not a heading):** `build_cover_md`/`build_contents_md`/`stitch_md` (Tasks 6/7), asserted in Task 8.
- **§3.4 (no theme/print/HTML scaffolding):** `build_cover_md` omits the theme pin (tested Task 6); no `<section>`/`<nav>` emitted.
- **§4 failure posture, §6 tests (oracle, determinism, gh_slugify, detect_homes all six shapes, linkify ranges/code/missing, demote, cover/contents, check_md_anchors):** Tasks 2–8, 11.
- **§8 staleness (re-publish all six, publishing/architecture/tooling/CLAUDE/README, `.gitignore` confirm, `make check` green):** Tasks 10/12/13.
- **§9 (M2 reuse seam):** `detect_homes` is slug-agnostic over `Heading.slug` so M2 fills it with `publish.slugify` and reuses it unchanged (documented in its docstring, Task 4).
