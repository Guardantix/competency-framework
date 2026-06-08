# Publish Board-Ready HTML — M2 (Clickable Cross-References) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Prerequisite:** M1 (`2026-06-07-publish-board-ready-html-m1.md`) is merged — `publish.py`, the CLI verb, the theme, the six committed `published/*.html`, the prefix fixtures, and `test_publish_oracle.py` all exist and `make check` is green.

**Goal:** Turn every `C-NN` / `M-NN` / `[n]` reference token in the published document into a clickable in-document link to its single canonical definition home, and make the broken-anchor check firm in `audit` (resolvability + correct-target + coverage), then re-publish all six.

**Architecture:** Additive to M1's token pipeline. After all parts are prepared (anchors assigned), a structural pass locates each family's canonical home — **section-number-agnostic**, via `role.yaml` section metadata: competencies are `#### C-NN Name` headings in `competency_section`, KPI definitions are `**M-NN Name.**` bold paragraphs in `kpi_section`, references are the numbered list in `references_section`. `assign_home_anchors` ids those homes (`comp-C-NN` / `kpi-M-NN` / `ref-n`); `link_crossrefs` rewrites every *other* occurrence's inline text token into a link, skipping the definition itself and range shorthand. `check_published_anchors` gains correct-target + coverage and is called by both `audit_role` and the oracle.

**Tech Stack:** Same as M1 — `markdown-it-py==4.2.0` token surgery, `html.parser` for the read-back audit. No new dependency, no new CLI surface.

**Spec:** `docs/superpowers/specs/2026-06-07-publish-board-ready-html-design.md` (this plan implements M2 = acceptance #7 + the broken-anchor check's correct-target + coverage invariants; M2 docs staleness).

**Canonical homes (confirmed from the committed output — NOT tables):**
- `C-NN` → the `#### C-NN <Name>` competency-definition **heading** in `competency_section` (CIO §3, **CAIO §4**). Already anchored by M1's `_demote_and_anchor`; M2 overrides its id to the deterministic `comp-C-NN`.
- `M-NN` → the `**M-NN <Name>.**` bold **paragraph** in `kpi_section` (most roles §7, **CAIO §8**). The registry definition; the worked-example paragraph (`**Worked example …: M-01 and M-02 …**`) does NOT start with `M-NN`, so it is not mistaken for the home.
- `[n]` → the nth **list item** of the numbered reference list in `references_section` (most roles §14, **CAIO §15**). Grouped roles (cio) render continuous numbers across group sub-lists, so the nth list item in document order is entry n.

**The named implementation risk** (spec §3.5): canonical-home detection. This plan locates homes by `role.yaml` section metadata + the heading/paragraph/list-item shapes above. Tasks 3–5 validate that against the real corpus (cio + caio fixtures); if a role's `kpi_section`/`competency_section` uses a different shape, coverage fails loudly and the detector is adjusted there — never a silent wrong link.

**Range shorthand never links** (confirmed present in the corpus): `M-01 to M-31`, `C-01 to C-14`, `C-05 to C-08`, `[1] to [49]`, etc. — spans, not citations to a single target; their endpoints stay plain text and are not coverage failures.

---

## File Structure

**Modify:**
- `tools/competency_tools/config.py` — add `competency_section: int = 3` to `RoleConfig` (the "role.yaml section metadata" the spec endorses; CIO 3 default, CAIO overrides to 4).
- `caio-framework/role.yaml` — add `competency_section: 4`.
- `tools/competency_tools/publish.py` — add `_iter_sections`, `assign_home_anchors`, `link_crossrefs` (+ token builders), and extend `check_published_anchors` with correct-target + coverage; wire `assign_home_anchors`/`link_crossrefs` into `publish_role`.
- `tools/competency_tools/audit.py` — call `check_published_anchors` on the committed `published/*.html` in `audit_role`.
- `tools/tests/test_publish.py` — unit tests for the new functions.
- `tools/tests/test_publish_oracle.py` — run `check_published_anchors` (full, incl. coverage) for all six.
- `<role>-framework/published/<role>-framework.html` (×6) — re-published with links; re-pins the byte-oracle.
- `docs/handbook/publishing.md`, `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `CLAUDE.md` — M2 staleness.

**Determinism note:** overriding a competency heading's id from its M1 slug to `comp-C-NN` changes those headings' bytes — expected; M2 re-publishes all six. Nothing references the old slug (the TOC links part anchors + numbered-section h3 ids, never the competency h4/h5 ids).

---

## Task 1: Add `competency_section` role metadata

**Files:**
- Modify: `tools/competency_tools/config.py:65-67` (the section-number fields), `config.py:93-96` (the `optional` keys)
- Modify: `caio-framework/role.yaml`
- Test: `tools/tests/test_config.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_config.py`:

```python
def test_competency_section_defaults_and_caio_override():
    from competency_tools.config import load_role
    from tests.conftest import REPO
    assert load_role(REPO / "cio-framework" / "role.yaml").competency_section == 3
    assert load_role(REPO / "caio-framework" / "role.yaml").competency_section == 4
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_config.py -k competency_section -q`
Expected: FAIL — `AttributeError: 'RoleConfig' object has no attribute 'competency_section'` (and caio has no such key yet).

- [ ] **Step 3: Add the field**

In `tools/competency_tools/config.py`, in the `RoleConfig` dataclass next to the other section fields (around line 65), add:

```python
    # The section that DEFINES the competency tables/headings (the M2 publish C-NN home). CIO §3;
    # CAIO overrides to 4 (its §3 is the Executive Summary). Section-number metadata, like
    # kpi_section/references_section — publish reads this, never a hardcoded number.
    competency_section: int = 3
```

In `load_role`, add `"competency_section"` to the `optional` tuple (around line 93-96) so it is parsed from role.yaml:

```python
    optional = drop_nulls({k: raw.get(k) for k in (
        "term_rules", "contract_views", "references", "archetypes", "crosswalks",
        "kpi_section", "references_section", "failure_modes_section", "competency_section",
    )})
```

- [ ] **Step 4: Add the CAIO override**

In `caio-framework/role.yaml`, beside its existing `kpi_section: 8` / `references_section: 15` overrides, add:

```yaml
competency_section: 4
```

- [ ] **Step 5: Run it to verify it passes + confirm render oracle is unaffected**

Run: `cd tools && python3 -m pytest tests/test_config.py -k competency_section tests/test_oracle_diff.py -q`
Expected: PASS (the new field is publish-only; it does not touch render output).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/config.py caio-framework/role.yaml tools/tests/test_config.py
git commit -m "feat(publish): competency_section role metadata (CIO 3, CAIO 4)"
```

---

## Task 2: Section iteration (`_iter_sections`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import _iter_sections, prepare_part


def test_iter_sections_slices_by_numbered_section():
    src = ("# T\n## Part 1 of 3: X\n\nv.\n\n---\n\n"
           "## 3) Framework\n\n#### C-01 Strategy\n\nDef.\n\n"
           "## 4) Crosswalks\n\nGrid.\n")
    p = prepare_part(src, index=1, total=3, filename="r-framework-part1-x.md", seen={})
    got = {num: len(toks) for num, toks in _iter_sections(p.body_tokens)}
    assert set(got) == {3, 4}            # both numbered sections found
    assert all(n > 0 for n in got.values())
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k iter_sections -q`
Expected: FAIL — `ImportError: cannot import name '_iter_sections'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py` (after `prepare_part`):

```python
def _iter_sections(tokens: list[Token]):
    """Yield (section_number, token_slice) for each numbered section — a demoted h3 whose text
    starts "N)". A section runs to the next numbered h3 or end-of-part. (After prepare_part's
    +1 demotion, originally-## N) sections are the only h3s; ### subsections are h4, a stray
    in-body title is h4.)"""
    bounds: list[tuple[int, int]] = []
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open" and tok.tag == "h3":
            m = _NUM_SEC.match(tokens[i + 1].content)
            if m:
                bounds.append((i, int(m.group(1))))
    for k, (start, num) in enumerate(bounds):
        end = bounds[k + 1][0] if k + 1 < len(bounds) else len(tokens)
        yield num, tokens[start:end]
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k iter_sections -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): _iter_sections — slice body tokens by numbered section"
```

---

## Task 3: Structural home anchoring (`assign_home_anchors`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import assign_home_anchors


class _RC:  # minimal stand-in for the role metadata assign_home_anchors reads
    competency_section = 3
    kpi_section = 7
    references_section = 14
    source_count = 2


def _three_parts():
    seen: dict[str, int] = {}
    p1 = prepare_part(
        "# T\n## Part 1 of 3: X\n\nv.\n\n---\n\n## 3) Framework\n\n#### C-01 Strategy\n\nDefines C-01.\n",
        index=1, total=3, filename="r-framework-part1-x.md", seen=seen)
    p2 = prepare_part(
        "# T\n\n**Part 2 of 3: Y.**\n\n\n## 7) KPI Library\n\n**M-01 Spend.** Definition mentions M-01.\n",
        index=2, total=3, filename="r-framework-part2-y.md", seen=seen)
    p3 = prepare_part(
        "> One report. **Part 3 of 3**.\n\n## 14) References\n\n1. First. http://a (x).\n2. Second. http://b (x).\n",
        index=3, total=3, filename="r-framework-part3-z.md", seen=seen)
    return [p1, p2, p3]


def test_assign_home_anchors_ids_each_family_home():
    prepared = _three_parts()
    homes, home_ids = assign_home_anchors(prepared, _RC)
    assert homes["C-01"] == "comp-C-01"
    assert homes["M-01"] == "kpi-M-01"
    assert homes["[1]"] == "ref-1" and homes["[2]"] == "ref-2"
    # the competency heading + the KPI def paragraph are flagged as home definitions (not self-linked)
    assert len(home_ids) == 2
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k assign_home_anchors -q`
Expected: FAIL — `ImportError: cannot import name 'assign_home_anchors'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
# A competency-definition heading / KPI-registry definition starts with the id (the worked-example
# paragraph starts with "Worked", so it is not mistaken for the M-NN home).
_COMP_DEF = re.compile(r"^(C-\d+)\s")
_KPI_DEF = re.compile(r"^(M-\d+)\s")


def _map_competency_homes(toks: list[Token], homes: dict[str, str], home_ids: dict[int, str]) -> None:
    i = 0
    while i < len(toks):
        if toks[i].type == "heading_open":
            inline = toks[i + 1]
            m = _COMP_DEF.match(inline.content)
            if m:
                cid = m.group(1)
                toks[i].attrSet("id", f"comp-{cid}")   # override the M1 slug with the deterministic home id
                homes[cid] = f"comp-{cid}"
                home_ids[id(inline)] = cid              # don't self-link the C-NN in its own heading
            i += 3
            continue
        i += 1


def _anchor_kpi_homes(toks: list[Token], homes: dict[str, str], home_ids: dict[int, str]) -> None:
    i = 0
    while i < len(toks):
        if toks[i].type == "paragraph_open":
            inline = toks[i + 1]
            m = _KPI_DEF.match(inline.content)
            if m:
                mid = m.group(1)
                toks[i].attrSet("id", f"kpi-{mid}")     # <p id="kpi-M-NN"> — the registry row anchor
                homes[mid] = f"kpi-{mid}"
                home_ids[id(inline)] = mid               # don't self-link the M-NN that opens its own def
            i += 3
            continue
        i += 1


def _anchor_ref_homes(toks: list[Token], homes: dict[str, str], limit: int) -> None:
    # Bound by source_count: the reference list has exactly `limit` entries, so a trailing
    # Limitations note's stray numbered list can't over-assign ref ids (a [k] beyond the count
    # then has no home, so it stays plain text rather than silently mis-targeting an entry).
    k = 0
    for tok in toks:
        if tok.type == "list_item_open":
            k += 1
            if k > limit:
                break
            tok.attrSet("id", f"ref-{k}")               # <li id="ref-k"> — the nth reference entry
            homes[f"[{k}]"] = f"ref-{k}"


def assign_home_anchors(prepared: list[PreparedPart], rc) -> tuple[dict[str, str], dict[int, str]]:
    """Locate each family's canonical home STRUCTURALLY (by role.yaml section metadata + shape, not
    by first occurrence or a hardcoded number) and id it. Returns (homes, home_ids):
      homes:    family token ("C-01" / "M-01" / "[1]") -> its home anchor id
      home_ids: id(inline token) -> the family id whose definition that inline OPENS (so
                link_crossrefs leaves the definition's own id as plain text — not a self-link)."""
    homes: dict[str, str] = {}
    home_ids: dict[int, str] = {}
    for p in prepared:
        for num, toks in _iter_sections(p.body_tokens):
            if num == rc.competency_section:
                _map_competency_homes(toks, homes, home_ids)
            elif num == rc.kpi_section:
                _anchor_kpi_homes(toks, homes, home_ids)
            elif num == rc.references_section:
                _anchor_ref_homes(toks, homes, rc.source_count)
    return homes, home_ids
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k assign_home_anchors -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): structural canonical-home detection + anchoring (M2)"
```

---

## Task 4: Cross-reference linking (`link_crossrefs`)

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import link_crossrefs, render_tokens


def test_link_crossrefs_links_to_homes_not_first_occurrence_and_skips_ranges():
    prepared = _three_parts()
    homes, home_ids = assign_home_anchors(prepared, _RC)
    link_crossrefs(prepared, homes, home_ids)
    p1, p2, p3 = prepared
    h1 = render_tokens(p1.body_tokens, p1.env)
    h2 = render_tokens(p2.body_tokens, p2.env)
    # the pre-registry reference to C-01 in §3's prose links to the competency home...
    assert '<a href="#comp-C-01">C-01</a>' in h1
    # ...but the C-01 inside its own #### heading is NOT self-linked
    assert "<h5" in h1 and 'href="#comp-C-01">C-01</a> Strategy' not in h1
    # the M-01 that opens its registry definition is not self-linked; a reference to it would link forward
    assert 'id="kpi-M-01"' in h2
    assert 'href="#kpi-M-01">M-01</a>' not in h2.split('id="kpi-M-01"')[0]  # nothing before the def links it here


def test_link_crossrefs_links_citation_and_skips_range():
    seen: dict[str, int] = {}
    src = ("# T\n## Part 3 of 3: Z\n\nv.\n\n---\n\n"
           "## 8) Plans\n\nSee [1] and the span [1] to [2].\n\n"
           "## 14) References\n\n1. A. http://a (x).\n2. B. http://b (x).\n")
    p = prepare_part(src, index=3, total=3, filename="r-framework-part3-z.md", seen=seen)
    homes, home_ids = assign_home_anchors([p], _RC)
    link_crossrefs([p], homes, home_ids)
    html = render_tokens(p.body_tokens, p.env)
    assert '<a href="#ref-1">[1]</a> and the span [1] to [2]' in html  # single [1] links; the range stays plain
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k link_crossrefs -q`
Expected: FAIL — `ImportError: cannot import name 'link_crossrefs'`.

- [ ] **Step 3: Add the implementation**

Append to `tools/competency_tools/publish.py`:

```python
# A family reference token, and a range span (two family tokens joined by "to"). Range endpoints
# are spans, not citations to a single target, so they stay plain text in EVERY family (spec §3.5).
_FAMILY_RE = re.compile(r"C-\d+|M-\d+|\[\d+\]")
_RANGE_RE = re.compile(r"(?:C-\d+|M-\d+|\[\d+\])\s+to\s+(?:C-\d+|M-\d+|\[\d+\])")


def _text(s: str) -> Token:
    t = Token("text", "", 0)
    t.content = s
    return t


def _link(text: str, href: str) -> list[Token]:
    open_ = Token("link_open", "a", 1)
    open_.attrSet("href", href)
    close = Token("link_close", "a", -1)
    return [open_, _text(text), close]


def _rewrite_text(content: str, homes: dict[str, str], skip: str | None,
                  skipped: bool) -> tuple[list[Token] | None, bool]:
    """Rewrite one text fragment's family tokens into links. `skip` is the home id this fragment's
    inline OPENS (left plain once); `skipped` threads that one-shot across the inline's fragments.
    Returns (replacement child tokens or None if unchanged, updated skipped)."""
    ranges = [m.span() for m in _RANGE_RE.finditer(content)]

    def in_range(s: int, e: int) -> bool:
        return any(rs <= s and e <= re_ for rs, re_ in ranges)

    children: list[Token] = []
    last = 0
    changed = False
    for m in _FAMILY_RE.finditer(content):
        s, e = m.span()
        tok = m.group(0)
        if not skipped and tok == skip:        # the definition's own id -> stays plain text
            skipped = True
            continue
        anchor = homes.get(tok)
        if anchor is None or in_range(s, e):    # unknown family / range endpoint -> stays plain text
            continue
        if s > last:
            children.append(_text(content[last:s]))
        children.extend(_link(tok, f"#{anchor}"))
        last = e
        changed = True
    if not changed:
        return None, skipped
    if last < len(content):
        children.append(_text(content[last:]))
    return children, skipped


def link_crossrefs(prepared: list[PreparedPart], homes: dict[str, str],
                   home_ids: dict[int, str]) -> None:
    """Rewrite every C-/M-/[n] occurrence into an in-document link to its canonical home, except
    the definition itself and range shorthand. Operates on the inline token stream (no regex over
    HTML); unresolved tokens stay plain text and are caught by check_published_anchors (no
    fabricated links)."""
    for p in prepared:
        for tok in p.body_tokens:
            if tok.type != "inline":
                continue
            skip = home_ids.get(id(tok))
            out: list[Token] = []
            changed = False
            skipped = False
            for child in tok.children or []:
                if child.type == "text":
                    repl, skipped = _rewrite_text(child.content, homes, skip, skipped)
                    if repl is not None:
                        out.extend(repl)
                        changed = True
                        continue
                out.append(child)
            if changed:
                tok.children = out
```

- [ ] **Step 4: Run it to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k link_crossrefs -q`
Expected: PASS. (If an assertion about exact surrounding text fails, inspect the rendered fragment — markdown-it may split a text run at strong/em boundaries; adjust the test's expected substring to the real fragment, not the linker.)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): link_crossrefs — token-level C-/M-/[n] deep-linking (M2)"
```

---

## Task 5: Correct-target + coverage in `check_published_anchors`

**Files:**
- Modify: `tools/competency_tools/publish.py`
- Test: `tools/tests/test_publish.py`

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_publish.py`:

```python
from competency_tools.publish import check_published_anchors


def test_check_correct_target_and_coverage():
    # A correctly linked + defined doc passes.
    good = ('<h5 id="comp-C-01">C-01 Strategy</h5><p>see <a href="#comp-C-01">C-01</a></p>'
            '<p id="kpi-M-01"><strong>M-01 Spend.</strong> see <a href="#kpi-M-01">M-01</a></p>'
            '<li id="ref-1">First.</li><p><a href="#ref-1">[1]</a></p>')
    assert check_published_anchors(good) == []

    # Mis-targeted: M-01 links to the wrong home id.
    bad_target = '<p id="kpi-M-01"><strong>M-01 x.</strong></p><p><a href="#kpi-M-99">M-01</a></p>'
    assert any("expected #kpi-M-01" in p for p in check_published_anchors(bad_target))

    # Coverage: a bare (unlinked) M-01 outside its home is a failure.
    uncovered = '<p id="kpi-M-01"><strong>M-01 x.</strong></p><p>mentions M-01 unlinked</p>'
    assert any("unlinked M-01" in p for p in check_published_anchors(uncovered))

    # Range shorthand stays plain text and is NOT a coverage failure.
    ranged = '<p id="kpi-M-01"><strong>M-01 x.</strong></p><p>span M-01 to M-31 here</p>'
    assert check_published_anchors(ranged) == []
```

- [ ] **Step 2: Run it to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k correct_target -q`
Expected: FAIL — the current `check_published_anchors` only does resolvability, so the mis-target / coverage assertions fail.

- [ ] **Step 3: Replace `check_published_anchors` with the full check**

In `tools/competency_tools/publish.py`, replace the M1 `check_published_anchors` (and its `_ID_RE`/`_HREF_RE`) with an `html.parser` walk. Add at the top of the file with the other imports:

```python
from html.parser import HTMLParser
```

Then replace the function:

```python
def _home_id(tok: str) -> str | None:
    if tok.startswith("C-"):
        return f"comp-{tok}"
    if tok.startswith("M-"):
        return f"kpi-{tok}"
    if tok.startswith("["):
        return f"ref-{tok[1:-1]}"
    return None


class _RefAuditor(HTMLParser):
    """Walk the generated HTML, collecting ids, internal hrefs, and every family-token occurrence
    with its link target and whether it sits inside its own home element (the definition)."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.hrefs: list[str] = []
        self.occurrences: list[tuple[str, str | None, str | None, bool, bool]] = []
        self._stack: list[str | None] = []
        self._link: str | None = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.add(d["id"])
        self._stack.append(d.get("id"))
        if tag == "a" and d.get("href", "").startswith("#"):
            self._link = d["href"][1:]
            self.hrefs.append(self._link)

    def handle_endtag(self, tag):
        if self._stack:
            self._stack.pop()
        if tag == "a":
            self._link = None

    def handle_data(self, data):
        ranges = [m.span() for m in _RANGE_RE.finditer(data)]
        for m in _FAMILY_RE.finditer(data):
            tok = m.group(0)
            home = _home_id(tok)
            in_range = any(rs <= m.start() and m.end() <= re_ for rs, re_ in ranges)
            self.occurrences.append((tok, home, self._link, home in self._stack, in_range))


def check_published_anchors(html: str) -> list[str]:
    """The published layer's static-integrity gate (spec §6). Three invariants:
      - resolvability: every internal href has a matching id;
      - correct-target: each C-/M-/[n] link points at THAT token's canonical home id;
      - coverage: every linkable occurrence is linked — the only permitted non-links are the
        definition itself and range shorthand in any family.
    A family whose home is absent from the doc (M1, or a doc with no references) is skipped, so
    M1's published HTML passes on resolvability alone."""
    a = _RefAuditor()
    a.feed(html)
    problems: list[str] = []
    for h in a.hrefs:
        if h not in a.ids:
            problems.append(f"dangling internal link #{h} (no matching id)")
    for tok, home, link, in_home, in_range in a.occurrences:
        if home is None or home not in a.ids:
            continue  # this family has no canonical home in this document
        if link is not None:
            if link != home:
                problems.append(f"{tok} links to #{link}, expected #{home}")
            continue
        if in_range or in_home:
            continue
        problems.append(f"unlinked {tok} (expected link to #{home})")
    return problems
```

- [ ] **Step 4: Run it to verify it passes (and M1's resolvability test still holds)**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k "correct_target or check_published or stitch" -q`
Expected: PASS — the new invariants hold and the M1 resolvability/stitch tests (no homes present → only resolvability) still pass.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/publish.py tools/tests/test_publish.py
git commit -m "feat(publish): correct-target + coverage in check_published_anchors (M2)"
```

---

## Task 6: Wire linking into `publish_role` and the check into `audit_role`

**Files:**
- Modify: `tools/competency_tools/publish.py` (`publish_role`)
- Modify: `tools/competency_tools/audit.py` (`audit_role`)
- Test: `tools/tests/test_publish.py`, `tools/tests/test_audit.py`

- [ ] **Step 1: Write the failing tests**

Append to `tools/tests/test_publish.py`:

```python
def test_publish_role_emits_links_and_passes_full_check(tmp_path):
    # Reuse the M1 mini role (its output has a #### C-01 heading, a **M-01 …** def, and a [1] + refs).
    out = publish_role(_mini_role(tmp_path))
    html = out.read_text(encoding="utf-8")
    assert '<a href="#comp-C-01">C-01</a>' in html      # the §1 prose mention links to the §3 home
    assert '<a href="#kpi-M-01">M-01</a>' in html       # the §5 rubric mention links forward to §7
    assert '<a href="#ref-1">[1]</a>' in html           # the §8 citation links to entry 1
    assert check_published_anchors(html) == []          # resolvability + correct-target + coverage
```

Append to `tools/tests/test_audit.py` (mirrors that file's text-role pattern: a minimal role tree whose other audit checks pass, so the only failure is the injected broken published anchor):

```python
def test_audit_role_flags_broken_published_anchor(tmp_path):
    # audit_role now also reads <role>/published/<id>-framework.html and runs check_published_anchors.
    role_dir = tmp_path / "caio-framework"
    (role_dir / "output").mkdir(parents=True)
    (role_dir / "spine").mkdir()
    (role_dir / "published").mkdir()
    output_text = (
        "### C-01 The Competency\n\nContent with a citation [1].\n\n"
        "## Section 8. KPI Library\n\n**M-01 Metric One** — definition goes here.\n\n"
        "## 15) References\n\n1. Source Title. Publisher, 2026.\n"
    )
    (role_dir / "output" / "part1.md").write_text(output_text, encoding="utf-8")
    # A published doc with a dangling internal link (#nope has no matching id).
    (role_dir / "published" / "caio-framework.html").write_text(
        '<a href="#nope">x</a><h3 id="real">y</h3>', encoding="utf-8")
    (role_dir / "role.yaml").write_text(
        "id: caio\ntitle: CAIO Framework\nversion: v1\ndate: 2026-06-01\nanchor: sfia-9\n"
        "kpi_range: {prefix: M, first: 1, last: 1}\n"
        "competency_range: {prefix: C, first: 1, last: 1}\n"
        "source_count: 1\nforbidden_dashes: []\nkpi_section: 8\nreferences_section: 15\n"
        "parts:\n  - {file: part1.md, banner_id: b, prose: [dummy]}\nbanners: {b: BANNER}\n",
        encoding="utf-8")
    failures = audit_role(role_dir / "role.yaml")
    assert any("#nope" in f for f in failures), failures
```

- [ ] **Step 2: Run them to verify they fail**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k emits_links tests/test_audit.py -k broken_published -q`
Expected: FAIL — `publish_role` doesn't link yet, and `audit_role` doesn't read `published/`.

- [ ] **Step 3: Wire linking into `publish_role`**

In `tools/competency_tools/publish.py`, in `publish_role`, add the two M2 lines immediately before `cover = build_cover(...)`:

```python
    homes, home_ids = assign_home_anchors(prepared, rc)
    link_crossrefs(prepared, homes, home_ids)
    cover = build_cover(rc, pins)
```

- [ ] **Step 4: Wire the check into `audit_role`**

In `tools/competency_tools/audit.py`, at the end of `audit_role` (before `return fail`, after line 281), add:

```python
    from .publish import check_published_anchors
    published = rc.role_dir / "published" / f"{rc.id}-framework.html"
    if not published.exists():
        fail.append(f"published/{published.name} missing — run `competency publish {rc.id}`")
    else:
        fail += [f"published/{published.name}: {p}"
                 for p in check_published_anchors(published.read_text(encoding="utf-8"))]
    return fail
```

- [ ] **Step 5: Run them to verify they pass**

Run: `cd tools && python3 -m pytest tests/test_publish.py -k emits_links tests/test_audit.py -k broken_published -q`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/publish.py tools/competency_tools/audit.py tools/tests/test_publish.py tools/tests/test_audit.py
git commit -m "feat(publish): link in publish_role + firm broken-anchor check in audit (M2)"
```

---

## Task 7: Re-publish all six + re-pin the oracle

**Files:**
- Modify: `<role>-framework/published/<role>-framework.html` (×6)
- Modify: `tools/tests/test_publish_oracle.py`
- Modify: `tools/tests/fixtures/published_prefixes/<role>-part{1,2,3}.txt` (only if a prefix shifted — it should not)

- [ ] **Step 1: Strengthen the oracle's anchor test to the full check**

In `tools/tests/test_publish_oracle.py`, the `test_published_anchors_resolve` test already calls `check_published_anchors`; with M2 wired it now enforces correct-target + coverage too. Rename it for clarity and keep it asserting `== []`:

```python
@pytest.mark.parametrize("role", ROLES)
def test_published_anchors_resolve_target_and_cover(role):
    html = (REPO / f"{role}-framework" / "published" / f"{role}-framework.html").read_text(encoding="utf-8")
    assert check_published_anchors(html) == []
```

- [ ] **Step 2: Run the oracle to verify it fails (links not yet committed)**

Run: `cd tools && python3 -m pytest tests/test_publish_oracle.py -q`
Expected: FAIL — the committed `published/*.html` are M1 (no links); a republish now differs (byte-oracle) and the full anchor check finds unlinked tokens in the stale committed copy.

- [ ] **Step 3: Re-publish all six**

Run: `make publish-all`
Then confirm the prefix fixtures did NOT shift (M2 changes only body anchors/links, never the banner prefix):

Run: `cd tools && python3 -m pytest tests/test_publish_oracle.py -k prefix -q`
Expected: PASS (18 prefix pins unchanged). If any prefix shifted, stop — M2 must not touch the banner strip; investigate before re-committing.

- [ ] **Step 4: Eyeball the linked output for one role**

Run: `grep -c 'href="#kpi-M-' cio-framework/published/cio-framework.html`
Expected: a positive count (the rubric/question-bank M-id mentions now link forward to the §7 registry). Open the file in a browser and click a `C-`/`M-`/`[n]` link to confirm it jumps to the definition.

- [ ] **Step 5: Commit the re-published deliverables + the oracle update**

```bash
git add "*-framework/published/*.html" tools/tests/test_publish_oracle.py
git commit -m "feat(publish): re-publish all six with C-/M-/[n] deep-links (M2)"
cd tools && python3 -m pytest tests/test_publish_oracle.py -q
```

Expected: PASS (byte-oracle clean against the just-committed linked docs; full anchor check green for all six).

---

## Task 8: Staleness (M2) + full gate

**Files:**
- Modify: `docs/handbook/publishing.md`, `docs/handbook/architecture.md`, `docs/handbook/tooling.md`, `CLAUDE.md`

- [ ] **Step 1: Update the handbook + CLAUDE.md for M2**

- `docs/handbook/publishing.md`: document the cross-reference deep-linking (the three canonical homes, structural detection via section metadata, range/definition exemptions) and the broken-anchor check's three invariants (resolvability + correct-target + coverage), now firm in `audit`.
- `docs/handbook/architecture.md`: note the broken-anchor check is part of the static-integrity gate alongside `audit`'s `output/` checks.
- `docs/handbook/tooling.md` + `CLAUDE.md`: document that `audit` now also verifies the published document's anchors (firm, not optional) — a missing or broken `published/*.html` fails `audit`.

- [ ] **Step 2: Run the full verification gate**

Run: `make check` (defaults `ROLE=cio`, so `audit cio` exercises the new published-anchor check).
Expected: pytest PASS (incl. all `test_publish*.py`), ruff clean, audit PASS (published anchors verified), facts/fit PASS.

- [ ] **Step 3: Run audit across all six (the published check is per-role)**

Run: `for r in cio cto cpo ciso coo caio; do echo "== $r =="; (cd tools && python3 -m competency_tools.cli audit $r); done`
Expected: `AUDIT RESULT: PASS` for every role (each role's `published/*.html` exists and its anchors resolve/target/cover correctly).

- [ ] **Step 4: Commit**

```bash
git add docs/handbook/publishing.md docs/handbook/architecture.md docs/handbook/tooling.md CLAUDE.md
git commit -m "docs(publish): handbook + CLAUDE staleness for M2 cross-references + audit check"
```

---

## M2 Done — Definition of Done

- Every `C-NN` / `M-NN` / `[n]` reference in each published document links to its single canonical home — located structurally (competency heading in `competency_section`, KPI def paragraph in `kpi_section`, reference list item in `references_section`), never by first occurrence or a hardcoded number; the CAIO `C-id` resolves to its §4 home, not the §3 Executive Summary.
- The definition itself and range shorthand in every family are the only permitted non-links.
- `check_published_anchors` enforces resolvability + correct-target + coverage and is firm in `audit` (called by both `audit_role` and the oracle); a dangling, mis-targeted, or unlinked token fails the gate — never fabricated.
- All six re-published with links; byte-oracle re-pinned; prefix fixtures unchanged.
- Acceptance #7 met. `make check` green; `audit` PASS for all six.
