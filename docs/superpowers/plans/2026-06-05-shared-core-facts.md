# Shared Core-Facts Library Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a top-level `facts/` library that is the single source of truth for cross-cutting external facts (canonical value + citation metadata), consumed by all six role renders via `{{fact:…}}` value injection and verified once centrally.

**Architecture:** Approach 2 (live facts, stamped sources). A new `facts/facts-library.yaml` master holds two registries (`sources:`, `facts:`). `render` resolves `{{fact:…}}` tokens to values at render time; shared source metadata is stamped into each role's `spine/sources.yaml` by a `facts sync` tool, with a `facts check` drift gate (the A7 analog from `capabilities.py:277`). The byte-exact §14/source render path is unchanged. Ships as three sequential PRs: Phase 0 (scaffold), Phase 1 (seed + reconcile), Phase 2 (QA retarget + docs).

**Tech Stack:** Python 3.11+, PyYAML 6 (the package's only dependency — `sync` must preserve `sources.yaml` formatting/comments **without** a round-trip dump), pytest, ruff. Spec: `docs/superpowers/specs/2026-06-04-shared-core-facts-design.md`.

---

## File structure

| File | New/Modify | Responsibility |
|---|---|---|
| `facts/facts-library.yaml` | New (P0 empty → P1 seeded) | The master: `version`, `sources:`, `facts:`. |
| `tools/competency_tools/facts.py` | New | `load_facts_library`, dataclasses, `validate_library`, `fact_render_map`, `status_tag`, `sync_library`, `check_library` (P0); `build_facts_worklist`, `validate_facts_run`, `stamp_verification` (P2). |
| `tools/competency_tools/render.py` | Modify | Add `_FACT_TOKEN`, `apply_facts`; call it in `render_role` after `apply_citations`. |
| `tools/competency_tools/audit.py` | Modify | Add `_FACT_TOKEN_RESIDUE` leak guard in `audit_role`. |
| `tools/competency_tools/cli.py` | Modify | Add the `facts` subparser + `_facts` dispatch (P0: `sync`/`check`; P2: `verify-prep`/`verify-report`). |
| `tools/competency_tools/qa.py` | Modify (P2) | Exclude `{{fact:…}}`-bearing claims in `scan_prose_claims`. |
| `Makefile` | Modify | Add `facts` target; fold `facts check` into `check`. |
| `tools/tests/test_facts.py` · `test_render_facts.py` · `test_cli_facts.py` | New | Unit tests. |
| `tools/tests/fixtures/mini_facts_library.yaml` · `mini_sources_sync.yaml` | New | Fixtures. |
| `<role>-framework/spine/sources.yaml` (×6) + `prose/*.md` + `output/*` + `_shared/*` | Modify (P1) | Stamped source fields + fact tokens + re-render. |
| `CLAUDE.md`, `docs/handbook/*` | Modify (P2) | Document the `facts/` layer (staleness rule). |

**Conventions:** run pytest/ruff/CLI from `tools/` (`cd tools && python3 -m pytest …`). `make` targets run from repo root. The six roles are `("cio", "cto", "cpo", "ciso", "coo", "caio")`. No Claude attribution in commits/PRs.

---

# PHASE 0 — Scaffold (PR 1)

Zero behavior change: the library is empty, so `fact_render_map` is `{}`, `apply_facts` is a no-op on real prose (no tokens yet), and `facts check` passes trivially. Every role's `make check` stays green.

### Task 0.1: `facts.py` — dataclasses, loader, render helpers

**Files:**
- Create: `tools/competency_tools/facts.py`
- Test: `tools/tests/test_facts.py`
- Fixture: `tools/tests/fixtures/mini_facts_library.yaml`

- [ ] **Step 1: Write the fixture library**

Create `tools/tests/fixtures/mini_facts_library.yaml`:

```yaml
version: v1.0
sources:
  - key: eu-ai-act
    title: "EU AI Act (Regulation (EU) 2024/1689): implementation timeline"
    publisher: "European Commission"
    url: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
    ref_note: "Digital Omnibus political agreement 7 May 2026; pending OJ publication."
    used_by: [cto, cio]
    verification:
      status: live
      verified_at: 2026-06-04
      evidence: "EC page lists Annex III application 2 December 2027."
facts:
  - id: eu-ai-act-annex3-date
    label: "EU AI Act high-risk (Annex III) application date"
    value: "2 December 2027"
    source: eu-ai-act
    used_by: [cto, cio]
    verification:
      status: volatile
      verified_at: 2026-06-04
      evidence: "Council press release: deferred to 2 December 2027; pending OJ."
```

- [ ] **Step 2: Write the failing test**

Create `tools/tests/test_facts.py`:

```python
from pathlib import Path

import pytest

from competency_tools.facts import (
    ROLES,
    fact_render_map,
    load_facts_library,
    status_tag,
)

FIX = Path(__file__).parent / "fixtures"


def test_load_library_parses_sources_and_facts():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    assert lib.version == "v1.0"
    assert [s.key for s in lib.sources] == ["eu-ai-act"]
    src = lib.source_by_key["eu-ai-act"]
    assert src.publisher == "European Commission"
    assert src.used_by == ["cto", "cio"]
    assert src.verification.status == "live"
    assert [f.id for f in lib.facts] == ["eu-ai-act-annex3-date"]
    assert lib.fact_by_id["eu-ai-act-annex3-date"].value == "2 December 2027"


def test_status_tag_computed_from_verification():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    fact = lib.fact_by_id["eu-ai-act-annex3-date"]
    assert status_tag(fact.verification) == "[Volatile - verified June 2026, reverify before use]"
    assert status_tag(lib.source_by_key["eu-ai-act"].verification) == ""  # status: live -> no tag


def test_fact_render_map_maps_id_to_value_and_tag():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    m = fact_render_map(lib)
    assert m["eu-ai-act-annex3-date"] == (
        "2 December 2027", "[Volatile - verified June 2026, reverify before use]"
    )


def test_roles_constant():
    assert ROLES == ("cio", "cto", "cpo", "ciso", "coo", "caio")
```

- [ ] **Step 3: Run the test, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_facts.py -q`
Expected: FAIL — `ModuleNotFoundError: No module named 'competency_tools.facts'`.

- [ ] **Step 4: Implement `facts.py`**

Create `tools/competency_tools/facts.py`:

```python
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

ROLES = ("cio", "cto", "cpo", "ciso", "coo", "caio")
# The library owns the four shared "what it is" fields (see _MANAGED in the sync section); the
# role keeps marker/sid/confidence/claim_anchor.
# Em-dash (U+2014) + the always-forbidden exotic dashes (every role bans U+2015/U+2012/U+2212).
# Fact values inject into any section incl. Part 2, where the legacy oracle bans em-dash too.
_VALUE_DASHES = {"—", "―", "‒", "−"}
# Source title/ref_note render only into §14 (Part 3), where em-dash is allowed; ban only the exotics.
_REF_DASHES = {"―", "‒", "−"}


def _load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


@dataclass
class Verification:
    status: str = "live"  # live | volatile | unverified
    verified_at: str = ""
    evidence: str = ""
    fetched_at: str = ""


@dataclass
class SharedSource:
    key: str
    title: str
    url: str
    publisher: str = ""
    ref_note: str = ""
    used_by: list[str] = field(default_factory=list)
    verification: Verification | None = None


@dataclass
class Fact:
    id: str
    label: str
    value: str
    source: str
    used_by: list[str] = field(default_factory=list)
    verification: Verification | None = None


@dataclass
class FactsLibrary:
    version: str
    sources: list[SharedSource]
    facts: list[Fact]

    @property
    def source_by_key(self) -> dict[str, SharedSource]:
        return {s.key: s for s in self.sources}

    @property
    def fact_by_id(self) -> dict[str, Fact]:
        return {f.id: f for f in self.facts}


def _verification(raw: dict | None) -> Verification | None:
    if not raw:
        return None
    return Verification(
        status=raw.get("status", "live"),
        verified_at=str(raw.get("verified_at", "")),
        evidence=raw.get("evidence", "") or "",
        fetched_at=str(raw.get("fetched_at", "")),
    )


def load_facts_library(path: Path) -> FactsLibrary:
    raw = _load(path)
    sources = [
        SharedSource(
            key=s["key"], title=s["title"], url=s["url"],
            publisher=s.get("publisher", "") or "", ref_note=s.get("ref_note", "") or "",
            used_by=list(s.get("used_by") or []), verification=_verification(s.get("verification")),
        )
        for s in raw.get("sources", [])
    ]
    facts = [
        Fact(
            id=f["id"], label=f.get("label", ""), value=f["value"], source=f["source"],
            used_by=list(f.get("used_by") or []), verification=_verification(f.get("verification")),
        )
        for f in raw.get("facts", [])
    ]
    return FactsLibrary(version=str(raw.get("version", "")), sources=sources, facts=facts)


def _month_year(iso: str) -> str:
    y, m, _ = (iso.split("-") + ["1", "1"])[:3]
    return f"{date(int(y), int(m), 1):%B %Y}"


def status_tag(v: Verification | None) -> str:
    """Compute the rendered hedge from verification status (spec §3.2). Plain hyphens only."""
    if v is None or v.status == "live":
        return ""
    if v.status == "volatile":
        return f"[Volatile - verified {_month_year(v.verified_at)}, reverify before use]"
    if v.status == "unverified":
        return "[UNVERIFIED - confirm before use]"
    raise ValueError(f"unknown verification status {v.status!r}")


def fact_render_map(lib: FactsLibrary) -> dict[str, tuple[str, str]]:
    """id -> (value, computed status tag), consumed by render.apply_facts."""
    return {f.id: (f.value, status_tag(f.verification)) for f in lib.facts}
```

- [ ] **Step 5: Run the test, verify it passes**

Run: `cd tools && python3 -m pytest tests/test_facts.py -q && ruff check competency_tools/facts.py`
Expected: PASS; ruff clean.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/facts.py tools/tests/test_facts.py tools/tests/fixtures/mini_facts_library.yaml
git commit -m "feat(facts): library dataclasses, loader, and render helpers"
```

---

### Task 0.2: `validate_library` — structural validation

**Files:**
- Modify: `tools/competency_tools/facts.py`
- Test: `tools/tests/test_facts.py`

- [ ] **Step 1: Write the failing test** (append to `test_facts.py`)

```python
from competency_tools.facts import validate_library, FactsLibrary, SharedSource, Fact, Verification


def test_validate_library_clean_passes():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    assert validate_library(lib) == []


def test_validate_library_flags_bad_fk_dup_used_by_and_dash():
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio"])],  # <2 roles
        facts=[
            Fact(id="f1", label="L", value="x", source="missing", used_by=["cio", "cto"]),  # bad FK
            Fact(id="f1", label="L", value="a — b", source="s1", used_by=["cio", "cto"]),  # dup id + em-dash
        ],
    )
    fails = validate_library(lib)
    assert any("source s1: used_by lists <2 roles" in f for f in fails)
    assert any("source 'missing' not a library source key" in f for f in fails)
    assert any("duplicate fact id" in f for f in fails)
    assert any("forbidden dash" in f for f in fails)
```

- [ ] **Step 2: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_facts.py -k validate -q`
Expected: FAIL — `cannot import name 'validate_library'`.

- [ ] **Step 3: Implement** (append to `facts.py`)

```python
def _lint_dashes(label: str, text: str, banned: set[str], fails: list[str]) -> None:
    bad = sorted({c for c in text if c in banned})
    if bad:
        codes = ", ".join(f"U+{ord(c):04X}" for c in bad)
        fails.append(f"{label}: forbidden dash char(s) {codes} — use a plain hyphen")


def _check_verification(label: str, v: Verification | None, fails: list[str]) -> None:
    if v is None:
        return
    if v.status not in ("live", "volatile", "unverified"):
        fails.append(f"{label}: unknown verification status {v.status!r}")
    # Only `volatile` requires verified_at: status_tag reads it to render the dated hedge (and
    # raises without it). `unverified` renders a static tag and needs no date (spec §3.3).
    if v.status == "volatile" and not v.verified_at:
        fails.append(f"{label}: status 'volatile' requires verified_at")


def validate_library(lib: FactsLibrary) -> list[str]:
    fails: list[str] = []
    skeys = [s.key for s in lib.sources]
    for k in sorted({k for k in skeys if skeys.count(k) > 1}):
        fails.append(f"duplicate source key {k!r}")
    fids = [f.id for f in lib.facts]
    for i in sorted({i for i in fids if fids.count(i) > 1}):
        fails.append(f"duplicate fact id {i!r}")
    skset = set(skeys)
    roleset = set(ROLES)
    for s in lib.sources:
        if not set(s.used_by) <= roleset:
            fails.append(f"source {s.key}: used_by has unknown role(s) {sorted(set(s.used_by) - roleset)}")
        if len(set(s.used_by)) < 2:
            fails.append(f"source {s.key}: used_by lists <2 roles")
        _lint_dashes(f"source {s.key} title", s.title, _REF_DASHES, fails)
        _lint_dashes(f"source {s.key} ref_note", s.ref_note, _REF_DASHES, fails)
        _check_verification(f"source {s.key}", s.verification, fails)
    for f in lib.facts:
        if f.source not in skset:
            fails.append(f"fact {f.id}: source {f.source!r} not a library source key")
        if not set(f.used_by) <= roleset:
            fails.append(f"fact {f.id}: used_by has unknown role(s) {sorted(set(f.used_by) - roleset)}")
        if len(set(f.used_by)) < 2:
            fails.append(f"fact {f.id}: used_by lists <2 roles")
        _lint_dashes(f"fact {f.id} value", f.value, _VALUE_DASHES, fails)
        _check_verification(f"fact {f.id}", f.verification, fails)
    return fails
```

- [ ] **Step 4: Run, verify it passes**

Run: `cd tools && python3 -m pytest tests/test_facts.py -q && ruff check competency_tools/facts.py`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/facts.py tools/tests/test_facts.py
git commit -m "feat(facts): structural library validation (FK, used_by, dash lint)"
```

---

### Task 0.3: render `apply_facts` + wire into `render_role`

**Files:**
- Modify: `tools/competency_tools/render.py` (add regex + `apply_facts` near `apply_citations` line 92; wire into `render_role` lines 228–256)
- Test: `tools/tests/test_render_facts.py`

- [ ] **Step 1: Write the failing test**

Create `tools/tests/test_render_facts.py`:

```python
import pytest

from competency_tools.render import apply_facts


def test_apply_facts_value_and_tag_variants():
    fm = {"d": ("2 December 2027", "[Volatile - verified June 2026, reverify before use]")}
    assert apply_facts("applies from {{fact:d}}.", fm) == "applies from 2 December 2027."
    assert apply_facts("date {{fact:d}} {{fact:d:tag}}", fm) == (
        "date 2 December 2027 [Volatile - verified June 2026, reverify before use]"
    )


def test_apply_facts_no_tokens_is_identity():
    assert apply_facts("plain text [itil-4]", {}) == "plain text [itil-4]"


def test_apply_facts_raises_on_unknown_id():
    with pytest.raises(ValueError) as exc:
        apply_facts("bad {{fact:nope}}", {})
    assert "nope" in str(exc.value)
```

- [ ] **Step 2: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_render_facts.py -q`
Expected: FAIL — `cannot import name 'apply_facts'`.

- [ ] **Step 3: Implement `apply_facts`** — add to `render.py` after `apply_citations` (after line 120):

```python
# A fact-injection token: {{fact:KEY}} -> the canonical value, {{fact:KEY:tag}} -> the computed
# status tag (spec §4). Double-brace delimiter is disjoint from [slug] citations and Obsidian
# [[links]]. Mirrors apply_citations' no-silent-failure posture; audit's _FACT_TOKEN_RESIDUE is the backstop.
_FACT_TOKEN = re.compile(r"\{\{fact:([a-z][a-z0-9-]*)(?::(tag))?\}\}")


def apply_facts(text: str, fact_map: dict[str, tuple[str, str]]) -> str:
    """Resolve {{fact:KEY}} / {{fact:KEY:tag}} tokens. ``fact_map`` maps id -> (value, tag)."""
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        fid, mode = m.group(1), m.group(2)
        if fid not in fact_map:
            unknown.add(fid)
            return m.group(0)
        value, tag = fact_map[fid]
        return tag if mode == "tag" else value

    out = _FACT_TOKEN.sub(repl, text)
    if unknown:
        raise ValueError(f"unknown fact id(s) not in facts-library: {', '.join(sorted(unknown))}")
    return out
```

- [ ] **Step 4: Run the unit test, verify it passes**

Run: `cd tools && python3 -m pytest tests/test_render_facts.py -q`
Expected: PASS.

- [ ] **Step 5: Wire into `render_role`** — in `render.py`, modify `render_role` (lines 223–256):

After line 230 (`number_map = sources.number_map()`) add:

```python
    from .facts import fact_render_map, load_facts_library
    lib_path = role_yaml.parents[1] / "facts" / "facts-library.yaml"
    fact_map = fact_render_map(load_facts_library(lib_path)) if lib_path.exists() else {}
```

Then in the prose branch, after the existing `piece = apply_citations(piece, number_map)` (line 253), add `apply_facts` inside the same `try` so token errors get the same source-file context:

```python
                try:
                    piece = apply_citations(piece, number_map)
                    piece = apply_facts(piece, fact_map)
                except ValueError as e:
                    raise ValueError(f"{rc.prose_path(prose_id).name}: {e}") from e
```

(Order matters: `apply_citations` first so the injected `[Volatile …]`/`[UNVERIFIED …]` tags — which start with an uppercase letter and so are not matched by `_CITE_KEY` — are never re-scanned as citation keys.)

Also wire facts into the generated **§4 crosswalks** (`render_section4`), after its `apply_citations` — crosswalk cell content (`target`/`note`/`basis_note`/`tag`) is author chrome rendered into the board document, so `{{fact:…}}` tokens resolve there too, at **parity with citations**. **§14 (References) stays citation-only** — it is a pure generated source list, not author content. (Contract refined per PR #60 review; the original draft was prose-only.)

```python
        try:
            rendered = apply_citations(render_crosswalks(cw, names, rc.crosswalks), number_map)
            return apply_facts(rendered, fact_map)
        except ValueError as e:
            raise ValueError(f"crosswalks.yaml: {e}") from e
```

- [ ] **Step 6: Verify existing render tests still pass (no library present → identity)**

Run: `cd tools && python3 -m pytest tests/test_render.py tests/test_render_role.py tests/test_oracle_diff.py -q`
Expected: PASS (no `facts/` library at fixture paths, and real roles have no tokens yet).

- [ ] **Step 7: Commit**

```bash
git add tools/competency_tools/render.py tools/tests/test_render_facts.py
git commit -m "feat(render): resolve {{fact:...}} tokens via the facts library"
```

---

### Task 0.4: audit fact-token leak guard

**Files:**
- Modify: `tools/competency_tools/audit.py` (regex near line 23; guard in `audit_role` near the CAP-* loop, lines 200–216)
- Test: `tools/tests/test_audit_failures.py`

- [ ] **Step 1: Write the failing test** (append to `tools/tests/test_audit_failures.py`)

```python
from competency_tools.audit import _FACT_TOKEN_RESIDUE


def test_fact_token_residue_regex_matches_any_residue():
    assert _FACT_TOKEN_RESIDUE.findall("ok {{fact:eu-ai-act-annex3-date}} {{fact:x:tag}}") == [
        "{{fact:eu-ai-act-annex3-date}}", "{{fact:x:tag}}"
    ]
    # Mixed-case/malformed tokens (which render's strict _FACT_TOKEN would NOT resolve or raise
    # on) must also be caught, so they can never silently survive into output.
    assert _FACT_TOKEN_RESIDUE.findall("typo {{fact:Eu-AI-Act}}") == ["{{fact:Eu-AI-Act}}"]
    assert _FACT_TOKEN_RESIDUE.findall("no tokens here [itil-4]") == []
```

- [ ] **Step 2: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_audit_failures.py -k fact_token -q`
Expected: FAIL — `cannot import name '_FACT_TOKEN_RESIDUE'`.

- [ ] **Step 3: Implement** — in `audit.py`, add after `_SID_RESIDUE` (line 23):

```python
# An unresolved fact token surviving into a rendered part or contract view (render.apply_facts
# substitutes them; a residue means render did not run or was hand-edited). DELIBERATELY broader
# than render._FACT_TOKEN (`[^}]+`, not `[a-z…]`): a mixed-case/malformed typo like {{fact:Foo}}
# won't match render's strict token (render neither resolves nor raises on it) and would otherwise
# ship silently — the backstop must catch ANY {{fact:...}} residue. Same posture as the CAP-*/S-ID guards.
_FACT_TOKEN_RESIDUE = re.compile(r"\{\{fact:[^}]+\}\}")
```

Then in `audit_role`, inside the existing `for fn, txt in parts:` CAP-* loop (line 202) add a sibling check, and the same inside the `_shared` loop (line 207):

```python
    for fn, txt in parts:
        if "CAP-" in txt:
            fail.append(f"{fn}: CAP-* token leaked into rendered output")
        leaked = sorted(set(_FACT_TOKEN_RESIDUE.findall(txt)))
        if leaked:
            fail.append(f"{fn}: unresolved fact token(s) leaked into output: {leaked}")
```

and in the `_shared/*.md` loop (after the CAP-* check at line 210):

```python
            leaked = sorted(set(_FACT_TOKEN_RESIDUE.findall(txt)))
            if leaked:
                fail.append(f"_shared/{md.name}: unresolved fact token(s) leaked into contract view: {leaked}")
```

- [ ] **Step 4: Run, verify it passes; run the full audit suite**

Run: `cd tools && python3 -m pytest tests/test_audit_failures.py tests/test_audit.py -q`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/audit.py tools/tests/test_audit_failures.py
git commit -m "feat(audit): flag unresolved {{fact:...}} tokens leaking into output"
```

---

### Task 0.5: `sync_library` — the comment-preserving stamping writer

**Files:**
- Modify: `tools/competency_tools/facts.py`
- Test: `tools/tests/test_facts.py`
- Fixture: `tools/tests/fixtures/mini_sources_sync.yaml`

- [ ] **Step 1: Write the fixture** — `tools/tests/fixtures/mini_sources_sync.yaml` (note the comment line and varied quoting that must survive):

```yaml
access_date: 2026-05-29
intro: "Numbered sources, grouped."
groups:
  - name: "Standards"
    # a human comment that MUST survive a sync
    sources:
      - key: eu-ai-act
        title: "OLD TITLE"
        publisher: ""
        url: https://old.example/eu-ai-act
      - key: keep-me
        title: Untouched
        publisher: Acme
        url: https://example/keep
```

- [ ] **Step 2: Write the failing test** (append to `test_facts.py`)

```python
from competency_tools.facts import _write_source_fields, _encode_field


def test_encode_field_quotes_like_pyyaml():
    assert _encode_field("url", "https://x.example/a") == "url: https://x.example/a"
    assert _encode_field("ref_note", "") == "ref_note: ''"
    assert _encode_field("title", "A: B") == "title: 'A: B'"


def test_write_source_fields_replaces_inserts_and_preserves_comment(tmp_path):
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8")
    out, changed = _write_source_fields(
        text, "eu-ai-act",
        {"title": "NEW TITLE", "url": "https://new.example/eu-ai-act",
         "ref_note": "Added note."},
    )
    assert changed == 3  # title replaced, url replaced, ref_note inserted
    assert "title: NEW TITLE" in out
    assert "url: https://new.example/eu-ai-act" in out
    assert "ref_note: Added note." in out
    assert "# a human comment that MUST survive a sync" in out  # comment preserved
    assert "title: Untouched" in out  # sibling entry untouched
    # Idempotent: a second identical write makes no change
    out2, changed2 = _write_source_fields(out, "eu-ai-act",
        {"title": "NEW TITLE", "url": "https://new.example/eu-ai-act", "ref_note": "Added note."})
    assert changed2 == 0
    assert out2 == out


def test_write_source_fields_absent_key_is_noop():
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8")
    out, changed = _write_source_fields(text, "not-here", {"title": "x"})
    assert (out, changed) == (text, 0)


def test_write_source_fields_clears_stale_when_master_empty():
    # Master blanks ref_note -> a stale role ref_note must be CLEARED (not left to render into §14),
    # but an already-absent empty field must NOT be inserted (no churn).
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8").replace(
        "        url: https://old.example/eu-ai-act",
        "        url: https://old.example/eu-ai-act\n        ref_note: STALE", 1)
    out, changed = _write_source_fields(
        text, "eu-ai-act",
        {"title": "T", "url": "https://old.example/eu-ai-act", "publisher": "", "ref_note": ""})
    assert "ref_note: STALE" not in out and "ref_note: ''" in out  # stale ref_note cleared
    # eu-ai-act already had publisher: "" -> normalized to '' (managed), keep-me entry untouched
    assert "title: Untouched" in out
    # keep-me has no ref_note line and master is empty there too -> none inserted for it
    out2, _ = _write_source_fields(out, "keep-me",
        {"title": "Untouched", "url": "https://example/keep", "publisher": "Acme", "ref_note": ""})
    assert "https://example/keep\n        ref_note:" not in out2  # no empty ref_note inserted
```

- [ ] **Step 3: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_facts.py -k "encode or write_source" -q`
Expected: FAIL — `cannot import name '_write_source_fields'`.

- [ ] **Step 4: Implement** (append to `facts.py`; first add `import re` to the stdlib import group — `_entry_bounds`/`_write_source_fields` use it — keeping ruff's import order)

```python
def _encode_field(name: str, value: str) -> str:
    """Encode "name: value" exactly as PyYAML would (consistent quoting; round-trips through
    load_sources). width huge so a long URL/note never wraps; strip the trailing doc newline.
    Fail closed on a newline value: safe_dump would emit a multi-line scalar that the line-editor
    would inject as raw lines, corrupting the file (source fields are single-line by contract)."""
    if "\n" in value:
        raise ValueError(f"{name}: value contains a newline; sync does not support multi-line scalars")
    return yaml.safe_dump(
        {name: value}, default_flow_style=False, allow_unicode=True, sort_keys=False, width=1_000_000
    ).strip()


def _entry_bounds(lines: list[str], key: str) -> tuple[int, int, int] | None:
    """(start_line_idx, end_line_idx, field_indent) for the `- key: <key>` list item, or None.
    The block runs until the next sibling dash at the same indent or a dedent (new group / EOF)."""
    pat = re.compile(rf"^( *)-[ \t]+key:[ \t]*['\"]?{re.escape(key)}['\"]?[ \t]*$")  # spaces-only indent (YAML mandates spaces)
    for i, ln in enumerate(lines):
        m = pat.match(ln)
        if not m:
            continue
        dash_indent = len(m.group(1))
        j = i + 1
        while j < len(lines):
            s = lines[j]
            if s.strip() == "":
                j += 1
                continue
            if len(s) - len(s.lstrip(" ")) <= dash_indent:
                break
            j += 1
        return i, j, dash_indent + 2
    return None


def _write_source_fields(text: str, key: str, fields: dict[str, str]) -> tuple[str, int]:
    """Replace (or insert after the key line) each managed field for the entry `key`, preserving
    every other line incl. comments. Returns (new_text, n_changed). Absent key -> unchanged.

    Empty master value: CLEAR a stale role value (rewrite the line to `name: ''`) but do NOT
    insert an empty field that was already absent (no churn). A non-empty master value is
    replaced-or-inserted. Fails closed on a multi-line (block) scalar so it never silently
    corrupts the file."""
    lines = text.split("\n")
    bounds = _entry_bounds(lines, key)
    if bounds is None:
        return text, 0
    i, j, fi = bounds
    pad = " " * fi
    changed = 0
    for name, value in fields.items():
        fpat = re.compile(rf"^{pad}{re.escape(name)}:(?:[ \t].*)?$")
        found = next((k for k in range(i + 1, j) if fpat.match(lines[k])), None)
        if value == "" and found is None:
            continue  # nothing to clear; never insert an empty field
        new_line = pad + _encode_field(name, value)
        if found is not None:
            if found + 1 < j:
                nxt = lines[found + 1]
                if nxt.strip() and (len(nxt) - len(nxt.lstrip(" "))) > fi:
                    raise ValueError(f"{key}/{name}: multi-line scalar not supported by sync")
            if lines[found] != new_line:
                lines[found] = new_line
                changed += 1
        else:
            lines.insert(i + 1, new_line)
            j += 1
            changed += 1
    return "\n".join(lines), changed


# All four shared "what it is" fields are managed, INCLUDING when the canonical value is empty
# (so a deliberately-blanked ref_note/publisher cannot leave stale role metadata in §14 — the
# drift hole the gate exists to close). The role keeps marker/sid/confidence/claim_anchor.
_MANAGED = ("title", "url", "publisher", "ref_note")


def _managed_fields(src: SharedSource) -> dict[str, str]:
    return {name: getattr(src, name) for name in _MANAGED}


def sync_library(lib: FactsLibrary, repo: Path) -> list[str]:
    """Stamp each shared source's managed fields into every role in its used_by. Returns a
    human-readable change log. Idempotent: a no-drift library produces an empty log."""
    log: list[str] = []
    for s in lib.sources:
        fields = _managed_fields(s)
        for role in s.used_by:
            path = repo / f"{role}-framework" / "spine" / "sources.yaml"
            if not path.exists():
                log.append(f"WARN {role}: no sources.yaml")
                continue
            text = path.read_text(encoding="utf-8")
            new_text, changed = _write_source_fields(text, s.key, fields)
            if changed:
                path.write_text(new_text, encoding="utf-8")
                log.append(f"{role}/{s.key}: {changed} field(s) updated")
    return log
```

- [ ] **Step 5: Run, verify it passes**

Run: `cd tools && python3 -m pytest tests/test_facts.py -q && ruff check competency_tools/facts.py`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/facts.py tools/tests/test_facts.py tools/tests/fixtures/mini_sources_sync.yaml
git commit -m "feat(facts): comment-preserving sync writer (targeted field stamping)"
```

---

### Task 0.6: `check_library` — the drift gate (A7 analog)

**Files:**
- Modify: `tools/competency_tools/facts.py`
- Test: `tools/tests/test_facts.py`

- [ ] **Step 1: Write the failing test** (append to `test_facts.py`) — uses a tmp repo tree:

```python
def _mini_repo(tmp_path, *, ciso_url="https://new.example/eu-ai-act", with_token=True):
    """Build a 2-role mini repo (cto, ciso) with a stamped sources.yaml + optional fact token."""
    for role in ("cto", "ciso"):
        spine = tmp_path / f"{role}-framework" / "spine"
        spine.mkdir(parents=True)
        url = ciso_url if role == "ciso" else "https://new.example/eu-ai-act"
        (spine / "sources.yaml").write_text(
            "access_date: 2026-05-29\nintro: x\ngroups:\n  - name: S\n    sources:\n"
            f"      - key: eu-ai-act\n        title: T\n        publisher: ''\n        url: {url}\n",
            encoding="utf-8")  # publisher is required by Source; check_library parses via load_sources
        prose = tmp_path / f"{role}-framework" / "prose"
        prose.mkdir(parents=True)
        body = "applies from {{fact:eu-ai-act-annex3-date}}.\n" if with_token else "no token.\n"
        (prose / "s.md").write_text(body, encoding="utf-8")
    return tmp_path


def _two_role_lib():
    return FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="eu-ai-act", title="T", url="https://new.example/eu-ai-act",
                              used_by=["cto", "ciso"])],
        facts=[Fact(id="eu-ai-act-annex3-date", label="L", value="2 December 2027",
                    source="eu-ai-act", used_by=["cto", "ciso"])],
    )


def test_check_library_passes_when_synced(tmp_path):
    repo = _mini_repo(tmp_path)
    assert check_library(_two_role_lib(), repo) == []


def test_check_library_flags_drift(tmp_path):
    repo = _mini_repo(tmp_path, ciso_url="https://STALE.example/eu-ai-act")
    fails = check_library(_two_role_lib(), repo)
    assert any("ciso url drifted" in f for f in fails)


def test_check_library_flags_missing_token(tmp_path):
    repo = _mini_repo(tmp_path, with_token=False)
    fails = check_library(_two_role_lib(), repo)
    assert any("no token in cto prose" in f for f in fails)
```

Add the import at the test top: `from competency_tools.facts import check_library`.

- [ ] **Step 2: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_facts.py -k check_library -q`
Expected: FAIL — `cannot import name 'check_library'`.

- [ ] **Step 3: Implement** (append to `facts.py`; first add `from .models import load_sources` to the first-party import group — `check_library` reads each role's sources — keeping ruff's import order)

```python
def _read_all_prose(repo: Path, role: str) -> str:
    d = repo / f"{role}-framework" / "prose"
    if not d.is_dir():
        return ""
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted(d.glob("*.md")))


# Lockstep with render._FACT_TOKEN: the strict token shape render resolves. check_library uses it
# to flag a prose token that resolves to NO library fact (a typo/stale id) — render would raise on
# it, but `make check` audits already-rendered output, so the gate must catch it itself.
_PROSE_FACT_TOKEN = re.compile(r"\{\{fact:([a-z][a-z0-9-]*)(?::tag)?\}\}")


def check_library(lib: FactsLibrary, repo: Path) -> list[str]:
    """The drift gate (spec §6.1.3). Structural validity + every role's stamped shared fields
    match master + bidirectional used_by ↔ (source presence / fact token). Mirrors capabilities A7."""
    fails = list(validate_library(lib))
    src_cache: dict[str, dict] = {}

    def sources_by_key(role: str) -> dict:
        if role not in src_cache:
            p = repo / f"{role}-framework" / "spine" / "sources.yaml"
            src_cache[role] = load_sources(p).by_key if p.exists() else {}
        return src_cache[role]

    for s in lib.sources:
        managed = _managed_fields(s)
        for role in ROLES:
            by = sources_by_key(role)
            if role in s.used_by:
                if s.key not in by:
                    fails.append(f"source {s.key}: used_by lists {role} but {role}/sources.yaml has no such entry")
                    continue
                got = by[s.key]
                for name, value in managed.items():
                    if getattr(got, name) != value:
                        fails.append(f"source {s.key}: {role} {name} drifted "
                                     f"({getattr(got, name)!r} != master {value!r})")
            elif s.key in by:
                fails.append(f"source {s.key}: {role} carries this shared key but is not in used_by")

    prose_cache: dict[str, str] = {}

    def prose(role: str) -> str:
        if role not in prose_cache:
            prose_cache[role] = _read_all_prose(repo, role)
        return prose_cache[role]

    for f in lib.facts:
        token = f"{{{{fact:{f.id}}}}}"
        for role in ROLES:
            present = token in prose(role)
            if role in f.used_by and not present:
                fails.append(f"fact {f.id}: used_by lists {role} but no token in {role} prose")
            elif role not in f.used_by and present:
                fails.append(f"fact {f.id}: token present in {role} prose but {role} not in used_by")

    # Catch tokens that resolve to NO library fact (typo / stale id), so `facts check` is
    # self-sufficient rather than relying on a render (render raises; `make check` audits stale output).
    fact_ids = {f.id for f in lib.facts}
    for role in ROLES:
        for fid in sorted(set(_PROSE_FACT_TOKEN.findall(prose(role)))):
            if fid not in fact_ids:
                fails.append(f"fact token {{{{fact:{fid}}}}} in {role} prose resolves to no library fact")
    return fails
```

- [ ] **Step 4: Run, verify it passes**

Run: `cd tools && python3 -m pytest tests/test_facts.py -q && ruff check competency_tools/facts.py`
Expected: PASS.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/facts.py tools/tests/test_facts.py
git commit -m "feat(facts): check_library drift gate (stamped fields + bidirectional used_by)"
```

> **PR #60 review hardening (applied to the committed code; spec §3.3/§6 are the canonical record):**
> - `validate_library` (Task 0.2) also rejects a fact whose `used_by` is **not ⊆ its source's `used_by`** (else `sync` never stamps the source into that role → unresolved citation at render).
> - `check_library` scans the **whole fact surface — `prose/*.md` + `spine/crosswalks.yaml`** (render resolves facts in §4 too) via `_read_fact_surface`, finds every `{{fact:...}}` with a **broad** regex (lockstep with `audit._FACT_TOKEN_RESIDUE`), and flags any token that is not a **resolvable** library id — covering both unknown ids (`{{fact:typo}}`) and malformed shapes (`{{fact:Eu-AI-Act}}` / `{{fact:bad_id}}`) — so the gate is self-sufficient without a render. (The inline code block above is the round-2 baseline; the committed final form uses the broad+strict regex pair.) `validate_library` also rejects a non-ISO `verified_at`; the loader uses `_safe_str` (null → `""`). See the spec for rationale.

**Files:**
- Modify: `tools/competency_tools/cli.py` (subparser block lines 269–290; dispatch lines 292–293)
- Modify: `Makefile`
- Test: `tools/tests/test_cli_facts.py`

- [ ] **Step 1: Write the failing test**

Create `tools/tests/test_cli_facts.py`:

```python
from competency_tools.cli import main


def test_cli_facts_check_passes_on_empty_library(capsys, monkeypatch, tmp_path):
    # Point the CLI at a tmp repo with an empty library and no roles -> trivially passes.
    import competency_tools.cli as cli
    (tmp_path / "facts").mkdir()
    (tmp_path / "facts" / "facts-library.yaml").write_text(
        "version: v1.0\nsources: []\nfacts: []\n", encoding="utf-8")
    monkeypatch.setattr(cli, "REPO", tmp_path)
    rc = main(["facts", "check"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "FACTS CHECK: PASS" in out


def test_cli_facts_unknown_action_rejected():
    import pytest
    with pytest.raises(SystemExit):
        main(["facts", "bogus"])
```

- [ ] **Step 2: Run, verify it fails**

Run: `cd tools && python3 -m pytest tests/test_cli_facts.py -q`
Expected: FAIL — `argument cmd: invalid choice: 'facts'` / SystemExit.

- [ ] **Step 3: Implement** — in `cli.py`, add the subparser after the `capabilities` block (after line 289):

```python
    fa = sub.add_parser("facts")
    fa.add_argument("action", choices=["sync", "check"])
```

Add the dispatch after the `capabilities` dispatch (after line 293):

```python
    if args.cmd == "facts":
        return _facts(args)
```

Add the `_facts` handler (near `_capabilities`, after line 266):

```python
def _facts(args) -> int:
    from .facts import check_library, load_facts_library, sync_library

    lib_path = REPO / "facts" / "facts-library.yaml"
    if not lib_path.exists():
        print(f"facts {args.action}: {lib_path} not found", file=sys.stderr)
        return 2
    lib = load_facts_library(lib_path)
    if args.action == "sync":
        log = sync_library(lib, REPO)
        print("facts sync: " + (f"{len(log)} change(s)\n  - " + "\n  - ".join(log) if log else "nothing to update"))
        return 0
    if args.action == "check":
        fails = check_library(lib, REPO)
        if fails:
            print("FACTS CHECK FAIL:\n  - " + "\n  - ".join(fails))
            return 1
        print("FACTS CHECK: PASS")
        return 0
    return 2
```

- [ ] **Step 4: Wire the Makefile** — replace the `check` target and add a `facts` target; extend `.PHONY`:

```makefile
.PHONY: render prompt audit check capabilities facts qa-prep qa-report qa-fix
```
```makefile
check:
	cd tools && python3 -m pytest -q && ruff check . && python3 -m competency_tools.cli audit $(ROLE) && python3 -m competency_tools.cli facts check
facts:
	cd tools && python3 -m competency_tools.cli facts check
```

- [ ] **Step 5: Run the CLI test + full suite**

Run: `cd tools && python3 -m pytest tests/test_cli_facts.py tests/test_cli.py -q && ruff check .`
Expected: PASS.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/cli.py Makefile tools/tests/test_cli_facts.py
git commit -m "feat(cli): facts sync/check subcommand; fold facts check into make check"
```

---

### Task 0.8: create the empty library; full-suite gate; open PR 1

**Files:**
- Create: `facts/facts-library.yaml`

- [ ] **Step 1: Create the empty master**

`facts/facts-library.yaml`:

```yaml
version: v1.0
# The single source of truth for cross-cutting external facts (spec
# docs/superpowers/specs/2026-06-04-shared-core-facts-design.md). Seeded in Phase 1.
sources: []
facts: []
```

- [ ] **Step 2: Run the full check for every role** (the empty library must not move any output)

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
for r in cio cto cpo ciso coo caio; do make check ROLE=$r >/dev/null && echo "$r OK" || { echo "$r FAIL"; break; }; done
```
Expected: `cio OK` … `caio OK` — pytest + ruff + audit + `facts check` all green; **no `output/`/`_shared/` diff** (`git status --short` shows only the new `facts/facts-library.yaml`).

- [ ] **Step 3: Commit + open PR 1**

```bash
git add facts/facts-library.yaml
git commit -m "feat(facts): empty facts-library.yaml; scaffold complete"
git push -u origin feat/shared-core-facts
gh pr create --title "Shared core-facts library — Phase 0 (scaffold)" \
  --body "$(cat <<'EOF'
Phase 0 of the shared core-facts library (spec: docs/superpowers/specs/2026-06-04-shared-core-facts-design.md).

Scaffold only — zero behavior change. Empty library, so render injects nothing, audit finds no residue, and `facts check` passes trivially; every role's `make check` is byte-stable.

- `facts/facts-library.yaml` (empty), `facts.py` (load/validate/sync/check), render `apply_facts`, audit leak guard, `facts` CLI + `make facts` + folded into `make check`.
- New tests: test_facts.py, test_render_facts.py, test_cli_facts.py.

Phases 1 (seed + reconcile) and 2 (QA retarget + docs) follow as separate PRs on this branch.
EOF
)"
```

**STOP — Phase 0 review checkpoint.** Confirm PR 1 is green (and reviewed) before starting Phase 1.

---

# PHASE 1 — Seed the library + reconcile keys (PR 2)

Corrected scope (spec §7, verified 2026-06-04): `eu-ai-act` + 3 date facts, `dora-fourkeys` + framing fact, and 5 foundational source-only entries. DBIR/Flexera excluded (single-role). **Closes #54**, partially #58.

> **Migration discipline (from the research-qa-sweep-gotchas memory):** before editing any role's prose, `grep` the actual anchor and read the surrounding clause — the QA sweep false-positives on prose subjects. Each token swap replaces a *literal value already in the prose* with the equivalent `{{fact:…}}` token; the rendered output must be byte-identical wherever the value is unchanged, and changes only where the canonical value/URL legitimately differs (those are the intended reconciliations). Re-render and `make check` after every entry.

### Task 1.1: foundational source-only entries (nist-ai-rmf, gartner, korn-ferry, spencer-stuart, nacd)

**Files:** Modify `facts/facts-library.yaml`; `<role>/spine/sources.yaml` (via sync); re-render affected roles.

- [ ] **Step 1: Determine canonical metadata + exact usage per source.** For each key, list the roles whose `sources.yaml` carries it and diff their `title`/`url`/`publisher`/`ref_note`:

```bash
cd /home/guardantix/workspace/vaults/competency-framework
for k in nist-ai-rmf gartner korn-ferry spencer-stuart nacd; do
  echo "### $k"; for r in cio cto cpo ciso coo caio; do
    awk -v k="$k" '$0 ~ "key: "k"$"{f=1} f&&/title:|url:|publisher:/{print FILENAME": "$0} f&&/- key:/&&$0 !~ k{f=0}' \
      $r-framework/spine/sources.yaml; done; done
```
Choose the canonical value for each (prefer the primary/official URL; the most complete title). Record which roles use each key → that is its `used_by`.

- [ ] **Step 2: Add the 5 source-only entries to `facts/facts-library.yaml`** under `sources:` (example for one; repeat with the canonical values from Step 1 for all five):

```yaml
sources:
  - key: nist-ai-rmf
    title: "NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1), 2023"
    publisher: "NIST"
    url: https://www.nist.gov/itl/ai-risk-management-framework
    ref_note: ""
    used_by: [cio, cto, cpo, ciso, coo, caio]   # set to the roles found in Step 1
    verification:
      status: live
      verified_at: 2026-06-04
      evidence: "NIST AI RMF landing page resolves; AI 100-1, Jan 2023."
  # - key: gartner ...        (canonical title/url/publisher; used_by from Step 1)
  # - key: korn-ferry ...
  # - key: spencer-stuart ...
  # - key: nacd ...
```

- [ ] **Step 3: Validate the library structurally**

Run: `cd tools && python3 -c "from competency_tools.facts import load_facts_library, validate_library; from pathlib import Path; print(validate_library(load_facts_library(Path('../facts/facts-library.yaml'))) or 'OK')"`
Expected: `OK`.

- [ ] **Step 4: Stamp into the roles**

Run: `cd tools && python3 -m competency_tools.cli facts sync`
Expected: a change log for any role whose `title`/`url`/`publisher`/`ref_note` differed from canonical (e.g. `cto/nist-ai-rmf: 1 field(s) updated`). Inspect `git diff -- '*/spine/sources.yaml'` — the diff must touch **only** the managed field lines, with comments intact.

- [ ] **Step 5: Re-render every role whose sources changed + check**

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
for r in cio cto cpo ciso coo caio; do make render ROLE=$r >/dev/null; done
cd tools && python3 -m competency_tools.cli facts check
```
Expected: `FACTS CHECK: PASS`. `git diff --stat` shows `output/`/`_shared/` deltas only where a canonical URL/title/ref_note differed from a role's prior value (the intended reconciliation).

- [ ] **Step 6: Full gate for each affected role**

Run: `for r in cio cto cpo ciso coo caio; do make check ROLE=$r >/dev/null && echo "$r OK" || break; done`
Expected: all `OK`.

- [ ] **Step 7: Commit**

```bash
git add facts/facts-library.yaml '*/spine/sources.yaml' '*/output/*' '*/_shared/*'
git commit -m "feat(facts): centralize 5 foundational sources; reconcile metadata across roles"
```

### Task 1.2: `eu-ai-act` source + the three date facts (closes #54)

**Files:** `facts/facts-library.yaml`; `<role>/spine/sources.yaml` (sync, incl. COO key un-split); `<role>/prose/*.md` (token swaps); re-render.

- [ ] **Step 1: Map current state.** Find every role's `eu-ai-act` source key (note COO's split `eu-ai-act-omnibus`/`eu-ai-act-framework`) and every prose anchor stating a high-risk date:

```bash
cd /home/guardantix/workspace/vaults/competency-framework
grep -rn "key: eu-ai-act" */spine/sources.yaml
grep -rn "2 December 2027\|2 August 2026\|2 August 2028\|2 December 2026\|Annex III\|Annex I\b\|high-risk obligations\|watermark" */prose/*.md
```
Read each matched clause. Known stale anchors (from the #54 analysis): `ciso-framework/prose/sections8-13.md` (~"2 August 2026"), `cto-framework/prose/sections8-13.md` + `cto-framework/prose/limitations.md`, `cpo-framework/prose/sections8-13.md`.

- [ ] **Step 2: Add the `eu-ai-act` source + 3 facts to the library:**

```yaml
sources:
  - key: eu-ai-act
    title: "EU AI Act (Regulation (EU) 2024/1689): implementation timeline"
    publisher: "European Commission"
    url: https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai
    ref_note: "Digital Omnibus: Council/Parliament political agreement 7 May 2026 defers high-risk obligations; pending Official Journal publication as of June 2026."
    used_by: [cto, cio, cpo, ciso, coo, caio]
    verification:
      status: live
      verified_at: 2026-06-04
      evidence: "EC regulatory-framework-ai page; Council press release 7 May 2026."
facts:
  - id: eu-ai-act-annex3-date
    label: "EU AI Act high-risk (Annex III) application date"
    value: "2 December 2027"
    source: eu-ai-act
    used_by: [cto, cio, cpo, ciso, coo, caio]
    verification:
      status: volatile
      verified_at: 2026-06-04
      evidence: "Council press release: Annex III high-risk obligations deferred to 2 December 2027; pending OJ publication."
  - id: eu-ai-act-annex1-date
    label: "EU AI Act high-risk (Annex I embedded-product) application date"
    value: "2 August 2028"
    source: eu-ai-act
    used_by: [cio, coo, caio]          # set to the roles that actually state this date (Step 1)
    verification:
      status: volatile
      verified_at: 2026-06-04
      evidence: "Annex I product-embedded high-risk deferred to 2 August 2028."
  - id: eu-ai-act-watermarking-date
    label: "EU AI Act transparency/watermarking application date"
    value: "2 December 2026"
    source: eu-ai-act
    used_by: [caio, coo]               # set to the roles that actually state this date (Step 1)
    verification:
      status: volatile
      verified_at: 2026-06-04
      evidence: "Transparency/watermarking obligations: 2 December 2026."
```

> Set each fact's `used_by` to the roles whose prose actually states that date (from Step 1). A role mid-fix that currently states the **stale** "2 August 2026" for the Annex III date is still in `eu-ai-act-annex3-date.used_by` — Step 4 replaces its stale literal with the token (this is the #54 fix).

- [ ] **Step 3: Reconcile COO's split source.** In `coo-framework/spine/sources.yaml`, the two keys `eu-ai-act-omnibus`/`eu-ai-act-framework` collapse to the single shared `eu-ai-act`. This is a key rename, not a sync field-update, so do it by hand: pick the entry COO's prose/crosswalks cite (check `grep -rn "eu-ai-act-omnibus\|eu-ai-act-framework" coo-framework/`), rename its `key:` to `eu-ai-act`, remove the redundant second entry, and update any `[eu-ai-act-omnibus]`/`[eu-ai-act-framework]` citations in COO prose/crosswalks to `[eu-ai-act]`. (`sync` then manages its shared fields.)

- [ ] **Step 4: Sync, then swap literals for tokens.** Run `cd tools && python3 -m competency_tools.cli facts sync`. Then for each role+anchor from Step 1, replace the literal date with the token, keeping the role's own sentence. Worked example (ciso, the stale one):

  Before: `…most high-risk obligations from 2 August 2026 [eu-ai-act].`
  After:  `…most high-risk obligations from {{fact:eu-ai-act-annex3-date}} {{fact:eu-ai-act-annex3-date:tag}} [eu-ai-act].`

  For a role already stating "2 December 2027", the value half renders byte-identically; add ` {{fact:eu-ai-act-annex3-date:tag}}` only where the role already carries (or should carry) the volatile hedge, to avoid changing the others' output beyond the value.

- [ ] **Step 5: Re-render + check + full gate**

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
for r in cio cto cpo ciso coo caio; do make render ROLE=$r >/dev/null; done
cd tools && python3 -m competency_tools.cli facts check
cd /home/guardantix/workspace/vaults/competency-framework
for r in cio cto cpo ciso coo caio; do make check ROLE=$r >/dev/null && echo "$r OK" || break; done
```
Expected: `FACTS CHECK: PASS`; all roles `OK`. Verify the stale roles now render "2 December 2027" with the volatile hedge.

- [ ] **Step 6: Commit**

```bash
git add facts/facts-library.yaml '*/spine/sources.yaml' '*/prose/*' '*/output/*' '*/_shared/*'
git commit -m "feat(facts): centralize EU AI Act Digital Omnibus dates; un-split COO; fix stale roles (#54)"
```

### Task 1.3: `dora-fourkeys` source + framing fact

**Files:** as Task 1.2, for the DORA delivery-metric framing across cto/cio/cpo/caio.

- [ ] **Step 1: Map usage + current keys.** `grep -rn "key: dora" */spine/sources.yaml` (expect `dora-dev`/`dora-2025`/`dora-devops` variants) and `grep -rn "Four Keys\|four keys" */prose/*.md`. Confirm EU-DORA uses a *separate* `eu-dora` key — it must **not** be touched.

- [ ] **Step 2: Add the canonical entry** (collapse the variant keys to `dora-fourkeys`):

```yaml
sources:
  - key: dora-fourkeys
    title: "DORA (DevOps, Four Keys); Accelerate State of DevOps Report"
    publisher: "Google Cloud / DORA"
    url: https://dora.dev/guides/dora-metrics/
    ref_note: "Four delivery metrics (the current guide also adds deployment rework rate)."
    used_by: [cto, cio, cpo, caio]
    verification: { status: live, verified_at: 2026-06-04, evidence: "dora.dev/guides/dora-metrics resolves." }
facts:
  - id: dora-fourkeys-framing
    label: "DORA delivery metrics framing"
    value: "DORA (DevOps, Four Keys)"
    source: dora-fourkeys
    used_by: [cto, cio, cpo, caio]
    verification: { status: live, verified_at: 2026-06-04, evidence: "DORA Four Keys delivery metrics." }
```

> **DORA disambiguation (CLAUDE.md):** the value injects the *disambiguated* form "DORA (DevOps, Four Keys)". Confirm `make check` (audit term-rule) stays green — no bare "DORA" introduced. Only swap occurrences that already write the DevOps/Four-Keys sense; never the EU-DORA regulation.

- [ ] **Step 3: Rename variant keys to `dora-fourkeys`** in each using role's `sources.yaml` (and update prose/crosswalk citations from `[dora-dev]`/`[dora-2025]`/`[dora-devops]` to `[dora-fourkeys]`), then `facts sync`.

- [ ] **Step 4: Swap framing literals for `{{fact:dora-fourkeys-framing}}`** where the prose writes the disambiguated DORA phrase (verify each clause first). Re-render + `facts check` + `make check` for cto/cio/cpo/caio.

- [ ] **Step 5: Commit**

```bash
git add facts/facts-library.yaml '*/spine/sources.yaml' '*/prose/*' '*/output/*' '*/_shared/*'
git commit -m "feat(facts): centralize DORA Four-Keys framing; collapse variant keys (EU-DORA untouched)"
```

### Task 1.4: open PR 2

- [ ] **Step 1: Final full gate**

Run: `for r in cio cto cpo ciso coo caio; do make check ROLE=$r >/dev/null && echo "$r OK" || break; done`
Expected: all `OK`.

- [ ] **Step 2: Push + PR**

```bash
git push
gh pr create --title "Shared core-facts library — Phase 1 (seed + reconcile)" \
  --body "$(cat <<'EOF'
Phase 1: seeds the library and reconciles drifted keys/values.

- EU AI Act Digital Omnibus dates centralized (source + 3 date facts); COO key un-split; stale cto/ciso/cpo high-risk dates fixed via tokens. Closes #54.
- DORA Four-Keys framing centralized; dora-dev/dora-2025/dora-devops collapsed; EU-DORA kept separate.
- 5 foundational sources (nist-ai-rmf, gartner, korn-ferry, spencer-stuart, nacd) unified; partially addresses #58.

All six roles re-rendered; `make check` + `facts check` green. DBIR/Flexera excluded (verified single-role; >=2-role rule holds).
EOF
)"
```

**STOP — Phase 1 review checkpoint.**

---

# PHASE 2 — Retarget QA + docs (PR 3)

### Task 2.1: `build_facts_worklist` + `facts verify-prep`

**Files:** Modify `facts.py` (worklist build); `cli.py` (add `verify-prep` action); Test `tools/tests/test_facts.py`.

- [ ] **Step 1: Write the failing test** (append to `test_facts.py`)

```python
def test_build_facts_worklist_covers_sources_and_facts():
    from competency_tools.facts import build_facts_worklist
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    wl = build_facts_worklist(lib)
    assert {i["kind"] for i in wl["items"]} == {"source", "fact"}
    src_item = next(i for i in wl["items"] if i["kind"] == "source")
    assert src_item["key"] == "eu-ai-act" and src_item["url"].startswith("https://")
    fact_item = next(i for i in wl["items"] if i["kind"] == "fact")
    assert fact_item["id"] == "eu-ai-act-annex3-date" and fact_item["value"] == "2 December 2027"
    assert fact_item["status"] == "volatile"
```

- [ ] **Step 2: Run, verify it fails.** Run: `cd tools && python3 -m pytest tests/test_facts.py -k worklist -q` → FAIL (`cannot import name 'build_facts_worklist'`).

- [ ] **Step 3: Implement** (append to `facts.py`)

```python
FACTS_WORKLIST_NAME = "_facts-worklist.yaml"
FACTS_FINDINGS_NAME = "_facts-findings.yaml"
FACTS_REPORT_NAME = "_facts-verify-report.md"


def build_facts_worklist(lib: FactsLibrary) -> dict:
    """A web-verification worklist over the library: one item per source URL and per fact value,
    tiered by verification status (volatile/unverified -> deep; live -> cheap)."""
    items: list[dict] = []
    for s in lib.sources:
        st = s.verification.status if s.verification else "live"
        items.append({"kind": "source", "key": s.key, "url": s.url, "title": s.title,
                      "status": st, "tier": "cheap" if st == "live" else "deep"})
    for f in lib.facts:
        st = f.verification.status if f.verification else "live"
        items.append({"kind": "fact", "id": f.id, "value": f.value, "source": f.source,
                      "status": st, "tier": "cheap" if st == "live" else "deep"})
    return {"version": 1, "items": items}
```

- [ ] **Step 4: Add the CLI action.** In `cli.py`, extend the `facts` action choices to `["sync", "check", "verify-prep", "verify-report"]`, and in `_facts` add:

```python
    if args.action == "verify-prep":
        import yaml as _yaml

        from .facts import FACTS_WORKLIST_NAME, build_facts_worklist
        out = REPO / "facts" / "_scratch" / FACTS_WORKLIST_NAME
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(_yaml.safe_dump(build_facts_worklist(lib), sort_keys=False, allow_unicode=True),
                       encoding="utf-8")
        print(f"facts verify-prep: {out.relative_to(REPO)}")
        return 0
```

- [ ] **Step 5: Run + commit.** `cd tools && python3 -m pytest tests/test_facts.py tests/test_cli_facts.py -q && ruff check .` → PASS.

```bash
git add tools/competency_tools/facts.py tools/competency_tools/cli.py tools/tests/test_facts.py
git commit -m "feat(facts): verify-prep builds a library web-verification worklist"
```

### Task 2.2: `validate_facts_run` + stamp + `facts verify-report`

**Files:** Modify `facts.py` + `cli.py`; Test `tools/tests/test_facts.py`.

- [ ] **Step 1: Write the failing test** (append) — a findings file passes validation and stamps `verified_at`:

```python
def test_validate_facts_findings_ok_and_stamp_keeps_intent():
    from competency_tools.facts import load_facts_library, stamp_verification, validate_facts_findings
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    findings = {"items": [
        {"kind": "source", "key": "eu-ai-act", "status": "ok", "verified_at": "2026-06-05",
         "evidence": "URL resolves; Annex III 2 Dec 2027."},
        {"kind": "fact", "id": "eu-ai-act-annex3-date", "status": "ok", "verified_at": "2026-06-05",
         "evidence": "Council press release: 2 December 2027."},
    ]}
    assert validate_facts_findings(lib, findings, now="2026-06-05") == []
    stamped, actions = stamp_verification(lib, findings)
    assert actions == []
    fv = stamped.fact_by_id["eu-ai-act-annex3-date"].verification
    assert fv.verified_at == "2026-06-05"
    assert fv.status == "volatile"  # persisted intent unchanged by an 'ok' finding outcome


def test_stamp_does_not_persist_dead_status():
    # A dead/redirected URL is the NORMAL failure case: it must be reported as an action item,
    # never stamped as a verification.status (which only accepts live/volatile/unverified).
    from competency_tools.facts import load_facts_library, stamp_verification, validate_library
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    findings = {"items": [
        {"kind": "source", "key": "eu-ai-act", "status": "dead", "verified_at": "2026-06-05",
         "evidence": "URL 404."},
        {"kind": "fact", "id": "eu-ai-act-annex3-date", "status": "ok", "verified_at": "2026-06-05",
         "evidence": "ok"},
    ]}
    stamped, actions = stamp_verification(lib, findings)
    assert any("eu-ai-act" in a and "dead" in a for a in actions)
    assert stamped.source_by_key["eu-ai-act"].verification.status in ("live", "volatile", "unverified")
    assert validate_library(stamped) == []  # library stays valid after a failed-URL run
```

- [ ] **Step 2: Run, verify it fails.** `cd tools && python3 -m pytest tests/test_facts.py -k "facts_findings or stamp" -q` → FAIL.

- [ ] **Step 3: Implement** (append to `facts.py`) — reuse the deep-item evidence/date rules from `qa.py` (no future `verified_at`; deep items need evidence; status ∈ enum):

```python
# Web-verification finding OUTCOMES — a separate axis from the persisted verification.status
# (live/volatile/unverified). Only 'ok' refreshes an entry; the rest are blocking action items.
_FINDING_STATUSES = {"ok", "changed", "dead", "redirected", "unverifiable"}


def validate_facts_findings(lib: FactsLibrary, findings: dict, *, now: str) -> list[str]:
    fails: list[str] = []
    want_src = {s.key for s in lib.sources}
    want_fact = {f.id for f in lib.facts}
    got_src, got_fact = set(), set()
    for it in findings.get("items", []):
        ident = it.get("key") or it.get("id")
        if it.get("status") not in _FINDING_STATUSES:
            fails.append(f"{ident}: bad finding status {it.get('status')!r}")
        if str(it.get("verified_at", "")) > now:
            fails.append(f"{ident}: verified_at in the future")
        if it.get("status") != "ok" and not it.get("evidence"):
            fails.append(f"{ident}: non-ok finding needs evidence/note")
        (got_src if it.get("kind") == "source" else got_fact).add(ident)
    for missing in sorted(want_src - got_src):
        fails.append(f"source {missing}: no finding")
    for missing in sorted(want_fact - got_fact):
        fails.append(f"fact {missing}: no finding")
    return fails


def _refresh(v: Verification | None, it: dict) -> Verification:
    """Refresh dates/evidence from an 'ok' finding WITHOUT changing the persisted status intent
    (live/volatile/unverified). A new entry with no prior verification defaults to live."""
    base = v or Verification(status="live")
    return Verification(
        status=base.status,
        verified_at=str(it.get("verified_at", base.verified_at)),
        evidence=it.get("evidence", base.evidence),
        fetched_at=str(it.get("fetched_at", base.fetched_at)),
    )


def stamp_verification(lib: FactsLibrary, findings: dict) -> tuple[FactsLibrary, list[str]]:
    """Refresh only 'ok' findings (dates/evidence; status intent unchanged). Non-ok findings
    (changed/dead/redirected/unverifiable) are returned as action items and NEVER stamped, so a
    failed URL can never persist an invalid verification.status. Re-validate before returning."""
    by_src = {it["key"]: it for it in findings.get("items", []) if it.get("kind") == "source"}
    by_fact = {it["id"]: it for it in findings.get("items", []) if it.get("kind") == "fact"}
    actions: list[str] = []
    for s in lib.sources:
        it = by_src.get(s.key)
        if not it:
            continue
        if it["status"] == "ok":
            s.verification = _refresh(s.verification, it)
        else:
            actions.append(f"source {s.key}: {it['status']} — {it.get('evidence', '')} (fix manually)")
    for fact in lib.facts:
        it = by_fact.get(fact.id)
        if not it:
            continue
        if it["status"] == "ok":
            fact.verification = _refresh(fact.verification, it)
        else:
            actions.append(f"fact {fact.id}: {it['status']} — {it.get('evidence', '')} (fix manually)")
    lib_fails = validate_library(lib)
    if lib_fails:
        raise ValueError("stamped library invalid:\n  - " + "\n  - ".join(lib_fails))
    return lib, actions
```

- [ ] **Step 4: Add `verify-report` CLI action** (in `_facts`). Flow, fail-closed at each gate:
  1. `validate_facts_findings(lib, findings, now=<today>)` — abort and print failures if non-empty.
  2. `stamped, actions = stamp_verification(lib, findings)` — refreshes only `ok` items; raises if the stamped library is invalid (so a bad run never writes).
  3. Dump `stamped` back to `facts/facts-library.yaml` via `yaml.safe_dump` (the library is ours — no comment-preservation needed, unlike role `sources.yaml`).
  4. Write `facts/_scratch/_facts-verify-report.md` listing each refreshed item (status + verified_at + evidence) **and** the `actions` (dead/redirected/changed URLs to fix by hand). Print the count of action items; exit non-zero if any action items remain so the gate surfaces them.

  Inject `<today>` from an arg/param (not a bare `datetime.now()` call inside the pure functions) so tests stay deterministic. Note: dumping the library reformats it (loses authoring comments); that is acceptable for the machine-owned master but means the empty-library header comment from Task 0.8 will not survive the first `verify-report` — re-add it in the dump template if you want it retained.

- [ ] **Step 5: Run + commit.**

```bash
git add tools/competency_tools/facts.py tools/competency_tools/cli.py tools/tests/test_facts.py
git commit -m "feat(facts): verify-report validates findings and stamps verification once"
```

### Task 2.3: exclude shared-fact claims from per-role `qa-prep`

**Files:** Modify `tools/competency_tools/qa.py` (`scan_prose_claims`, qa.py:378); Test `tools/tests/test_qa.py`.

- [ ] **Step 1: Write the failing test** (append to `test_qa.py`) — a prose clause containing a `{{fact:…}}` token yields no claim:

```python
def test_scan_prose_claims_skips_fact_tokens(tmp_path, monkeypatch):
    # A clause whose value is a fact token must not be claim-scanned (verified centrally).
    from competency_tools.qa import scan_prose_claims
    # build a minimal RoleConfig pointing at a prose file with a tokenized clause; assert the
    # token clause is absent from the returned anchors while a normal stat clause is present.
    ...
```
(Construct the minimal `RoleConfig` as `test_qa.py` already does for `scan_prose_claims`; assert the `{{fact:…}}` clause is excluded.)

- [ ] **Step 2: Run, verify it fails.**

- [ ] **Step 3: Implement** — in `scan_prose_claims` (qa.py:378), where it iterates claim candidates and builds the anchor, skip any candidate whose surrounding clause text contains `{{fact:`:

```python
    # Shared facts are tokens now ({{fact:...}}) and are verified centrally by `facts verify`;
    # a per-role claim must not double-cover them. Skip any candidate whose clause carries a token.
    if "{{fact:" in clause_text:
        continue
```
(Place the guard immediately after the clause text for a candidate is computed, before emitting the `WorkProseClaim`.)

- [ ] **Step 4: Run + commit.**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): exclude {{fact:...}}-bearing claims from per-role qa-prep (verified centrally)"
```

### Task 2.4: docs — CLAUDE.md, handbook, research-qa skill (staleness rule)

**Files:** `CLAUDE.md`; `docs/handbook/facts-library.md` (new) + `architecture.md`, `data-model.md`, `research-qa.md`, `tooling.md`; `.claude/skills/research-qa/SKILL.md`.

- [ ] **Step 1: `CLAUDE.md`** — under "Regeneration and verification", add a `facts/` rule: never hand-edit a stamped shared-source field or a fact's value in a role; edit `facts/facts-library.yaml` and run `facts sync` + re-render; `make check` now also runs `facts check`. Note the `{{fact:…}}` token and that the status tag is computed from the library.

- [ ] **Step 2: New handbook note** `docs/handbook/facts-library.md` — what the library is, the two registries, the field-ownership split, the `{{fact:…}}` token + computed tag, `sync`/`check`/`verify-prep`/`verify-report`, and the ≥2-role rule. Link from `index.md`.

- [ ] **Step 3: Edit** `architecture.md` (add the facts layer to the pipeline diagram/prose), `data-model.md` (cross-reference the library; note shared vs role-local source fields), `research-qa.md` (per-role sweep now excludes shared facts; `facts verify-*` is canonical for them), `tooling.md` (the `facts` subcommands + `make facts`).

- [ ] **Step 4: Edit** the `research-qa` skill doc to mention the `facts verify-prep`/`verify-report` flow for the central library.

- [ ] **Step 5: Re-render any role whose docs examples changed (none expected) + commit.**

```bash
git add CLAUDE.md docs/handbook/ .claude/skills/research-qa/
git commit -m "docs(facts): document the shared core-facts layer (handbook, CLAUDE.md, research-qa)"
```

### Task 2.5: run the central verify once + open PR 3

- [ ] **Step 1: Run the live central verification** (per the research-qa skill: `facts verify-prep` → dispatch one web subagent over `facts/_scratch/_facts-worklist.yaml` writing `_facts-findings.yaml` → `facts verify-report`). Confirm the report’s flagged items carry real evidence; commit the stamped library + report.

- [ ] **Step 2: Final full gate.** `for r in cio cto cpo ciso coo caio; do make check ROLE=$r >/dev/null && echo "$r OK" || break; done` → all `OK`.

- [ ] **Step 3: Push + PR.**

```bash
git push
gh pr create --title "Shared core-facts library — Phase 2 (QA retarget + docs)" \
  --body "Phase 2: per-role qa-prep excludes shared-fact claims; facts verify-prep/verify-report is the canonical central sweep. Docs updated (CLAUDE.md, handbook facts-library note + architecture/data-model/research-qa/tooling, research-qa skill). Central verify run once; library stamped."
```

**STOP — Phase 2 review checkpoint. Feature complete.**

---

## Self-review (completed by plan author)

- **Spec coverage:** D1 combined layer → schema §3 / Task 0.1. D2 value injection → Task 0.3. D3 verify-once → Tasks 2.1–2.2. D4 stamped sources → Tasks 0.5/0.6. D5 computed tag → `status_tag` (0.1). D6 three PRs → Phase 0/1/2 gates. Field-ownership split → `_managed_fields` (0.5). Audit guard → 0.4. Drift gate (A7 analog) → 0.6. Oracle byte-stability → 0.8 Step 2 / 1.x re-render. QA retarget → 2.3. Docs/staleness → 2.4. Corrected Phase-1 set (DBIR/Flexera excluded) → Phase 1 header.
- **Placeholder scan:** the only deliberately deferred specifics are Phase-1 per-role prose anchors and per-source canonical metadata — these depend on **live file state** and are resolved by the exact `grep` commands in each task's Step 1 (flagged as intentional migration discipline, not TODOs). Task 2.2 Step 4 and Task 2.3 Step 1 reference reading the adjacent qa.py code for the minimal `RoleConfig` construction the existing tests already use.
- **Type consistency:** `Verification`/`SharedSource`/`Fact`/`FactsLibrary` used identically across loader, validate, sync, check, worklist, stamp. `fact_render_map` returns `id -> (value, tag)`, consumed by `apply_facts` with that exact shape. `_managed_fields`/`_MANAGED` is the single definition of the shared-field set used by both `sync_library` and `check_library`. `stamp_verification` returns `(FactsLibrary, actions)` — both call sites (test + verify-report CLI) unpack the tuple. CLI action set widens from `["sync","check"]` (P0) to add `["verify-prep","verify-report"]` (P2) — noted at both sites.

**Adversarial-review revisions (Codex, 2026-06-05) — both fixed in this plan + spec:**
- *Blank-field drift hole.* `_MANAGED` now covers all four shared fields including empties; `_write_source_fields` clears a stale role value when the master blanks a field (but never inserts an already-absent empty field); `check_library` compares all four. Regression test `test_write_source_fields_clears_stale_when_master_empty` (Task 0.5).
- *Invalid stamped status.* Finding outcomes (`ok`/`changed`/`dead`/`redirected`/`unverifiable`) are separated from the persisted `verification.status` enum; `stamp_verification` refreshes only `ok` items (status intent unchanged), returns non-`ok` as action items, and re-validates the library before write-back. Regression test `test_stamp_does_not_persist_dead_status` (Task 2.2).
