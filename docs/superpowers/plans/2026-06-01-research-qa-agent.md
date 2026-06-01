# Follow-up-Research QA Agent Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the follow-up-research QA agent — a standalone, role-generic pipeline that re-verifies a role framework's external claims live and flags drift/unverifiable claims, proven end-to-end against `ciso`.

**Architecture:** Deterministic Python halves bracket a web-enabled agent core. `qa-prep` (Python) reads `spine/sources.yaml` + `prose/*.md` and emits a hashed, deterministic `_qa-worklist.yaml`. A project skill (`/research-qa`) dispatches a web subagent that follows `prompts/_qa/research-qa.md` and writes `_qa-findings.yaml`. `qa-report` (Python) runs a shared `validate_run` suite (input-freshness, completeness, evidence, date-consistency, status↔tag binding) and renders a human report; `qa-fix` (Python) is fail-closed and transactional, applying proposed tags into prose and re-rendering.

**Tech Stack:** Python 3.11, PyYAML, pytest, ruff (line-length 110; rules E/F/I/UP/B). All code lives in the existing `tools/competency_tools` package and is invoked via its `cli.py`. Tests run from the `tools/` directory: `python3 -m pytest`.

**Spec:** `docs/superpowers/specs/2026-06-01-research-qa-agent-design.md` (approved). Section references below (e.g. §5.1.7) point into it.

---

## File Structure

| File | Responsibility |
|---|---|
| `tools/competency_tools/qa.py` (create) | The whole deterministic QA core: work-list/findings dataclasses + loaders, input-manifest hashing, volatility classification, prose scanner, `build_worklist`/`write_worklist`, the `validate_run` check suite, `render_report`, and the transactional `apply_fix`. One module — these pieces change together. |
| `tools/competency_tools/cli.py` (modify) | Wire `qa-prep` / `qa-report` / `qa-fix <role>` subcommands into the existing flat dispatch. |
| `Makefile` (modify) | `qa-prep` / `qa-report` / `qa-fix` targets. |
| `prompts/_qa/research-qa.md` (create) | The role-generic verification methodology + the `_qa-findings.yaml` output contract the web subagent follows. |
| `.claude/skills/research-qa/SKILL.md` (create) | Project skill orchestrating prep → dispatch web subagent → report (and offering `qa-fix`). |
| `tools/tests/test_qa.py` (create) | All deterministic tests; the live-web step is stubbed with canned findings fixtures. |
| `tools/README.md` (modify), `CLAUDE.md` (modify) | Document the QA agent as the second QA component beside `audit`. |

**Layout written to disk per role (under `<role>-framework/_scratch/`):** `_qa-worklist.yaml` (deterministic, committed), `_qa-findings.yaml` (agent output, snapshot), `_qa-research-report.md` (human report, snapshot).

---

### Task 1: `qa.py` scaffold — imports, constants, dataclasses, loaders

**Files:**
- Create: `tools/competency_tools/qa.py`
- Test: `tools/tests/test_qa.py`

- [ ] **Step 1: Create `qa.py` with the module header, constants, dataclasses, and loaders**

```python
# tools/competency_tools/qa.py
from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from .config import RoleConfig, load_role
from .models import load_sources
from .render import format_citation, render_role

QA_PREP_VERSION = 1
DEFAULT_RUN_WINDOW_HOURS = 48

WORKLIST_NAME = "_qa-worklist.yaml"
FINDINGS_NAME = "_qa-findings.yaml"
REPORT_NAME = "_qa-research-report.md"

UNVERIFIED_TAG = "[UNVERIFIED - confirm before use]"
# Canonical proposed-tag shapes (style.md). qa-prep/agent must emit exactly these.
_UNVERIFIED_RE = re.compile(r"^\[UNVERIFIED - confirm before use\]$")
_VOLATILE_RE = re.compile(r"^\[Volatile - verified ([A-Z][a-z]+) (\d{4}), reverify before use\]$")

_STATUSES = {"ok", "changed", "dead", "redirected", "unverifiable"}


@dataclass
class WorkSource:
    key: str
    citation_label: str
    url: str
    group: str
    claim: str
    volatility_class: str | None
    tier: str  # "deep" | "cheap"


@dataclass
class WorkProseClaim:
    id: str
    kind: str  # "stat" | "volatile-tag" | "unverified-tag"
    file: str  # role-dir-relative, e.g. "prose/sections1-4.md"
    excerpt: str
    anchor: str  # exact, unique substring of `file` — qa-fix's write target
    tier: str  # always "deep"


@dataclass
class WorkList:
    role: str
    access_date: str
    inputs: dict  # {"qa_prep_version": int, "files": {rel_path: "sha256:..."}}
    sources: list[WorkSource]
    prose_claims: list[WorkProseClaim]


@dataclass
class Evidence:
    url: str
    quote: str
    fetched_at: str  # ISO 8601 with timezone


@dataclass
class SourceFinding:
    key: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None


@dataclass
class ProseFinding:
    id: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None
    anchor: str


@dataclass
class Findings:
    role: str
    verified_at: str
    sources: list[SourceFinding] = field(default_factory=list)
    prose_claims: list[ProseFinding] = field(default_factory=list)


def load_worklist(path: Path) -> WorkList:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return WorkList(
        role=raw["role"],
        access_date=str(raw["access_date"]),
        inputs=raw["inputs"],
        sources=[WorkSource(**s) for s in raw.get("sources", [])],
        prose_claims=[WorkProseClaim(**p) for p in raw.get("prose_claims", [])],
    )


def _evidence(items) -> list[Evidence]:
    return [Evidence(url=e.get("url", ""), quote=e.get("quote", ""),
                     fetched_at=e.get("fetched_at", "")) for e in (items or [])]


def load_findings(path: Path) -> Findings:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return Findings(
        role=raw["role"],
        verified_at=str(raw["verified_at"]),
        sources=[SourceFinding(key=s["key"], status=s["status"], observed=s.get("observed", ""),
                               evidence=_evidence(s.get("evidence")),
                               proposed_tag=s.get("proposed_tag")) for s in raw.get("sources", [])],
        prose_claims=[ProseFinding(id=p["id"], status=p["status"], observed=p.get("observed", ""),
                                   evidence=_evidence(p.get("evidence")),
                                   proposed_tag=p.get("proposed_tag"), anchor=p["anchor"])
                      for p in raw.get("prose_claims", [])],
    )
```

- [ ] **Step 2: Create `test_qa.py` with the fixture helper and a loader round-trip test**

```python
# tools/tests/test_qa.py
import yaml
from pathlib import Path

from competency_tools import qa


def write_fixture_role(root: Path, *, prose: str | None = None,
                       qa_block: dict | None = None) -> Path:
    """Write a minimal but complete role tree under `root`; return its role.yaml path."""
    (root / "spine").mkdir(parents=True, exist_ok=True)
    (root / "prose").mkdir(parents=True, exist_ok=True)
    (root / "_scratch").mkdir(parents=True, exist_ok=True)
    sources = {
        "access_date": "2026-05-29",
        "intro": "Sources.",
        "groups": [{
            "name": "Standards",
            "sources": [
                {"key": "pci-dss", "publisher": "", "url": "https://example.org/pci",
                 "title": "PCI DSS v4.0.1, 2024; future-dated v4.x effective 31 Mar 2025."},
                {"key": "nist-csf", "publisher": "", "url": "https://example.org/csf",
                 "title": "NIST CSF 2.0, 2024."},
            ],
        }],
    }
    (root / "spine" / "sources.yaml").write_text(
        yaml.safe_dump(sources, sort_keys=False), encoding="utf-8")
    default_prose = (
        "Adoption reached 30% of firms in 2025 [pci-dss].\n\n"
        "A prior gap remains here [UNVERIFIED - confirm before use].\n"
    )
    (root / "prose" / "sec.md").write_text(
        default_prose if prose is None else prose, encoding="utf-8")
    role = {
        "id": "t", "title": "T", "version": "v1", "date": "2026-05-29",
        "citation_style": "s-id-bare", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 2, "forbidden_dashes": ["―"], "term_rules": [],
        "parts": [{"file": "p.md", "banner_id": "b", "prose": ["sec"], "normalize": []}],
        "banners": {"b": "# T\n"},
    }
    if qa_block is not None:
        role["qa"] = qa_block
    (root / "role.yaml").write_text(yaml.safe_dump(role, sort_keys=False), encoding="utf-8")
    return root / "role.yaml"


def test_findings_loader_roundtrip(tmp_path):
    fnd_yaml = {
        "role": "t", "verified_at": "2026-06-01T15:10:00Z",
        "sources": [{"key": "nist-csf", "status": "ok", "observed": "current",
                     "evidence": [{"url": "u", "quote": "q", "fetched_at": "2026-06-01T14:00:00Z"}],
                     "proposed_tag": None}],
        "prose_claims": [],
    }
    p = tmp_path / "_qa-findings.yaml"
    p.write_text(yaml.safe_dump(fnd_yaml, sort_keys=False), encoding="utf-8")
    fnd = qa.load_findings(p)
    assert fnd.role == "t"
    assert fnd.sources[0].evidence[0].quote == "q"
    assert fnd.sources[0].proposed_tag is None
```

- [ ] **Step 3: Run the test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -q`
Expected: PASS (1 passed)

- [ ] **Step 4: Lint**

Run: `cd tools && python3 -m ruff check competency_tools/qa.py tests/test_qa.py`
Expected: no errors (`All checks passed!`)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): qa.py scaffold — dataclasses + loaders for work-list/findings"
```

---

### Task 2: Input-manifest hashing

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_build_manifest_hashes_all_inputs(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    from competency_tools.config import load_role
    rc = load_role(role_yaml)
    m = qa.build_manifest(rc)
    assert m["qa_prep_version"] == qa.QA_PREP_VERSION
    assert set(m["files"]) == {"role.yaml", "spine/sources.yaml", "prose/sec.md"}
    assert all(v.startswith("sha256:") for v in m["files"].values())
    # editing prose changes its hash
    before = m["files"]["prose/sec.md"]
    (tmp_path / "prose" / "sec.md").write_text("changed\n", encoding="utf-8")
    after = qa.build_manifest(rc)["files"]["prose/sec.md"]
    assert before != after
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_build_manifest_hashes_all_inputs -q`
Expected: FAIL with `AttributeError: module 'competency_tools.qa' has no attribute 'build_manifest'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def _sha256(path: Path) -> str:
    return "sha256:" + hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_files(rc: RoleConfig) -> dict[str, str]:
    """sha256 of every file qa-prep consumes, by role-dir-relative path. The prose
    dir is globbed in sorted order so an ADDED prose file shows up as a new key
    (detected by validate_run's input-freshness check)."""
    out = {
        "role.yaml": _sha256(rc.role_dir / "role.yaml"),
        "spine/sources.yaml": _sha256(rc.spine_path("sources.yaml")),
    }
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        out[f"prose/{md.name}"] = _sha256(md)
    return out


def build_manifest(rc: RoleConfig) -> dict:
    return {"qa_prep_version": QA_PREP_VERSION, "files": manifest_files(rc)}
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_build_manifest_hashes_all_inputs -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): input-manifest hashing (provenance for freshness gate)"
```

---

### Task 3: Volatility classification + qa-config loader

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_classify_volatility_defaults_and_extra():
    # adoption % is a default volatile category
    assert qa.classify_volatility("Adoption reached 30% of firms") == "adoption-stat"
    # EU AI Act is a default category
    assert qa.classify_volatility("Under the EU AI Act high-risk rules") == "eu-ai-act"
    # a plain stable standard matches nothing by default
    assert qa.classify_volatility("ISO 9000 quality basics") is None
    # a role can extend with its own pattern, which takes precedence (first match)
    extra = [{"class": "pci", "match": r"PCI DSS"}]
    assert qa.classify_volatility("PCI DSS v4.0.1 effective date", extra) == "pci"


def test_load_qa_config_defaults_and_override(tmp_path):
    base = write_fixture_role(tmp_path)
    cfg = qa.load_qa_config(base)
    assert cfg["run_window_hours"] == qa.DEFAULT_RUN_WINDOW_HOURS
    assert cfg["volatility_patterns"] == []
    over = write_fixture_role(
        tmp_path / "r2",
        qa_block={"run_window_hours": 12, "volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]},
    )
    cfg2 = qa.load_qa_config(over)
    assert cfg2["run_window_hours"] == 12
    assert cfg2["volatility_patterns"][0]["class"] == "pci"
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k "classify_volatility or load_qa_config" -q`
Expected: FAIL with `AttributeError: ... has no attribute 'classify_volatility'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
# Universal volatile categories from prompts/caio-framework.md:59 (spec §4). A role
# extends this via role.yaml `qa.volatility_patterns`; role patterns are tried first.
DEFAULT_VOLATILITY_PATTERNS = [
    {"class": "eu-ai-act", "match": r"EU AI Act|Digital Omnibus|Regulation \(EU\) 2024/1689|AI Office"},
    {"class": "us-federal-ai", "match": r"\bOMB\b|Executive Order|\bEO \d|federal CAIO|White House"},
    {"class": "us-state-ai", "match": r"Colorado AI Act|state AI law|\bSB ?\d|California.*\bAI\b"},
    {"class": "atlas-owasp", "match": r"MITRE ATLAS|OWASP"},
    {"class": "credential-bok", "match": r"body of knowledge|\bCBK\b|prerequisite|credential"},
    {"class": "adoption-stat", "match": r"\d{1,3}\s?%|adoption|prevalence|surveyed"},
]


def classify_volatility(text: str, extra: list[dict] | None = None) -> str | None:
    for rule in (extra or []) + DEFAULT_VOLATILITY_PATTERNS:
        if re.search(rule["match"], text, re.I):
            return rule["class"]
    return None


def load_qa_config(role_yaml: Path) -> dict:
    raw = yaml.safe_load(Path(role_yaml).read_text(encoding="utf-8")) or {}
    qa_block = raw.get("qa") or {}
    return {
        "volatility_patterns": qa_block.get("volatility_patterns", []),
        "run_window_hours": qa_block.get("run_window_hours", DEFAULT_RUN_WINDOW_HOURS),
    }
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k "classify_volatility or load_qa_config" -q`
Expected: PASS (2 passed)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): volatility classification + role qa-config loader"
```

---

### Task 4: Prose claim scanner

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_scan_prose_claims_finds_stat_and_tag_with_unique_anchors(tmp_path):
    from competency_tools.config import load_role
    rc = load_role(write_fixture_role(tmp_path))
    claims = qa.scan_prose_claims(rc)
    kinds = {c.kind for c in claims}
    assert kinds == {"stat", "unverified-tag"}
    for c in claims:
        assert c.id.startswith("PC-")
        assert c.tier == "deep"
        assert c.file == "prose/sec.md"
        # every anchor is an exact, unique substring of its prose file
        text = (tmp_path / c.file).read_text(encoding="utf-8")
        assert text.count(c.anchor) == 1
    # ids are stable and ordered by position in file
    assert [c.id for c in claims] == ["PC-001", "PC-002"]
    assert claims[0].kind == "stat"  # the 30% stat appears first in the file
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_scan_prose_claims_finds_stat_and_tag_with_unique_anchors -q`
Expected: FAIL with `AttributeError: ... has no attribute 'scan_prose_claims'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
_STAT_RE = re.compile(r"\d+(?:\.\d+)?\s?%")
_TAG_RE = re.compile(r"\[(?:Volatile|UNVERIFIED)\b[^\]]*\]")


def _oneline(s: str) -> str:
    return " ".join((s or "").split()).replace("|", "\\|")


def unique_anchor(text: str, start: int, end: int, cap: int = 200) -> str:
    """Grow the [start, end) window (right, then left) until the slice occurs exactly
    once in `text`, or `cap` chars is reached. The result is qa-fix's exact write
    target; tags like '[UNVERIFIED - confirm before use]' repeat across a file, so a
    bare feature span is not unique on its own — surrounding context makes it so."""
    lo, hi = start, end
    while text.count(text[lo:hi]) > 1 and (hi - lo) < cap:
        grew = False
        if hi < len(text):
            hi += 1
            grew = True
        if text.count(text[lo:hi]) > 1 and lo > 0:
            lo -= 1
            grew = True
        if not grew:
            break
    return text[lo:hi]


def _stat_clause_end(text: str, end: int) -> int:
    """Extend a stat span right to a natural clause boundary: the next '[' (a
    citation), a newline, or a sentence-ending '. ' — so a tag inserted after the
    anchor lands at the end of the claim, not mid-word."""
    i = end
    while i < len(text):
        ch = text[i]
        if ch in "[\n":
            break
        if ch == "." and i + 1 < len(text) and text[i + 1] == " ":
            break
        i += 1
    return i


def scan_prose_claims(rc: RoleConfig) -> list[WorkProseClaim]:
    feats: list[tuple[str, int, int, str, str]] = []  # (relpath, start, end, kind, text)
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        text = md.read_text(encoding="utf-8")
        rel = f"prose/{md.name}"
        for m in _TAG_RE.finditer(text):
            kind = "volatile-tag" if m.group(0).startswith("[Volatile") else "unverified-tag"
            feats.append((rel, m.start(), m.end(), kind, text))
        for m in _STAT_RE.finditer(text):
            end = _stat_clause_end(text, m.end())
            while end > m.end() and text[end - 1].isspace():  # no trailing space in the anchor
                end -= 1
            feats.append((rel, m.start(), end, "stat", text))
    feats.sort(key=lambda f: (f[0], f[1]))
    claims: list[WorkProseClaim] = []
    for i, (rel, s, e, kind, text) in enumerate(feats, start=1):
        claims.append(WorkProseClaim(
            id=f"PC-{i:03d}", kind=kind, file=rel,
            excerpt=_oneline(text[max(0, s - 20):e + 20]),
            anchor=unique_anchor(text, s, e), tier="deep",
        ))
    return claims
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_scan_prose_claims_finds_stat_and_tag_with_unique_anchors -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): prose scanner with unique anchors (stats + existing tags)"
```

---

### Task 5: `build_worklist` + `write_worklist` (qa-prep core)

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_build_worklist_tiers_and_is_deterministic(tmp_path):
    role_yaml = write_fixture_role(
        tmp_path, qa_block={"volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]})
    wl1 = qa.build_worklist(role_yaml)
    by_key = {s.key: s for s in wl1.sources}
    # pci-dss matches the role's extra pattern -> deep; nist-csf matches a default
    # (a "2024" date alone does not, but the title has no volatile cue) -> cheap
    assert by_key["pci-dss"].tier == "deep"
    assert by_key["pci-dss"].volatility_class == "pci"
    assert by_key["nist-csf"].tier == "cheap"
    assert by_key["pci-dss"].citation_label == "[S1]"  # s-id-bare, position 1
    assert wl1.inputs["qa_prep_version"] == qa.QA_PREP_VERSION
    assert len(wl1.prose_claims) == 2
    # determinism: serialize twice -> byte-identical
    a, b = tmp_path / "a.yaml", tmp_path / "b.yaml"
    qa.write_worklist(wl1, a)
    qa.write_worklist(qa.build_worklist(role_yaml), b)
    assert a.read_text() == b.read_text()


def test_build_worklist_scopes(tmp_path):
    role_yaml = write_fixture_role(
        tmp_path, qa_block={"volatility_patterns": [{"class": "pci", "match": "PCI DSS"}]})
    vol = qa.build_worklist(role_yaml, scope="volatile")
    assert {s.key for s in vol.sources} == {"pci-dss"}  # stable source dropped
    srcs = qa.build_worklist(role_yaml, scope="sources")
    assert srcs.prose_claims == []  # prose scanning skipped
    all_ = qa.build_worklist(role_yaml, scope="all")
    assert all(s.tier == "deep" for s in all_.sources)  # everything forced deep
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k build_worklist -q`
Expected: FAIL with `AttributeError: ... has no attribute 'build_worklist'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def build_worklist(role_yaml: Path, scope: str = "tiered") -> WorkList:
    """Deterministically derive the verification work-list from the spine + prose.
    scope: 'tiered' (default — deep iff volatile, else cheap; prose included),
    'all' (every source deep), 'volatile' (only volatility-matched sources),
    'sources' (skip prose scanning)."""
    rc = load_role(role_yaml)
    sources = load_sources(rc.spine_path("sources.yaml"))
    nmap = sources.number_map()
    group_of = {s.key: g.name for g in sources.groups for s in g.sources}
    extra = load_qa_config(rc.role_dir / "role.yaml")["volatility_patterns"]

    work_sources: list[WorkSource] = []
    for src in sources.iter_sources():
        vclass = classify_volatility(f"{src.title} {src.url}", extra)
        if scope == "volatile" and vclass is None:
            continue
        tier = "deep" if (scope == "all" or vclass is not None) else "cheap"
        work_sources.append(WorkSource(
            key=src.key, citation_label=format_citation(rc.citation_style, nmap[src.key]),
            url=src.url, group=group_of[src.key], claim=src.title,
            volatility_class=vclass, tier=tier,
        ))

    prose_claims = [] if scope == "sources" else scan_prose_claims(rc)
    return WorkList(
        role=rc.id, access_date=sources.access_date, inputs=build_manifest(rc),
        sources=work_sources, prose_claims=prose_claims,
    )


def write_worklist(wl: WorkList, path: Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        yaml.safe_dump(asdict(wl), sort_keys=False, allow_unicode=True), encoding="utf-8")
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k build_worklist -q`
Expected: PASS (2 passed)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): build_worklist (tiering + scopes) and deterministic write_worklist"
```

---

### Task 6: `validate_run` skeleton + checks 0–2 (freshness, completeness, no-fabrication)

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def _write_findings(role_dir, sources, prose_claims, verified_at="2026-06-01T15:10:00Z"):
    fnd = {"role": "t", "verified_at": verified_at,
           "sources": sources, "prose_claims": prose_claims}
    (role_dir / "_scratch" / "_qa-findings.yaml").write_text(
        yaml.safe_dump(fnd, sort_keys=False), encoding="utf-8")


def _ev(at="2026-06-01T14:00:00Z"):
    return [{"url": "https://example.org/x", "quote": "q", "fetched_at": at}]


def _clean_findings(role_dir):
    """Findings that pass the whole suite for the default fixture role."""
    _write_findings(
        role_dir,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "v4.x now effective",
             "evidence": _ev(), "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "current",
             "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            # PC-001 (the 30% stat) drifted -> gets a Volatile tag INSERTED after the stat
            # (distinct text from PC-002's UNVERIFIED, so the two never collide); this is the
            # real edit the apply_fix tests exercise.
            {"id": "PC-001", "status": "changed", "observed": "stat drifted", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]",
             "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "cannot confirm", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )


def test_validate_run_passes_clean(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    # freeze "now" so the future-check is stable
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert qa.validate_run(role_yaml) == []


def test_validate_run_input_freshness_catches_prose_edit(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    (tmp_path / "prose" / "sec.md").write_text("totally different\n", encoding="utf-8")
    problems = qa.validate_run(role_yaml)
    assert any("prose/sec.md changed" in p for p in problems)


def test_validate_run_completeness_and_fabrication(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # drop nist-csf (incomplete), duplicate pci-dss, add a fabricated key
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "ghost", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
        ],
        prose_claims=[],
    )
    problems = qa.validate_run(role_yaml)
    assert any("nist-csf missing" in p for p in problems)
    assert any("pci-dss" in p and "duplicated" in p for p in problems)
    assert any("ghost" in p and "unknown source" in p for p in problems)
    assert any("PC-001 missing" in p for p in problems)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k validate_run -q`
Expected: FAIL with `AttributeError: ... has no attribute 'validate_run'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def _now() -> datetime:  # indirection so tests can freeze the clock
    return datetime.now(timezone.utc)


_CHECKS = []  # registry of post-freshness checks: (rc, wl, fnd, now) -> list[str]


def _check(fn):
    _CHECKS.append(fn)
    return fn


def _all_findings(fnd: Findings):
    yield from fnd.sources
    yield from fnd.prose_claims


def _fid(f) -> str:
    return getattr(f, "key", None) or getattr(f, "id", None)


def check_input_freshness(rc: RoleConfig, wl: WorkList, fnd: Findings, now: datetime) -> list[str]:
    current = build_manifest(rc)
    fails: list[str] = []
    if wl.inputs.get("qa_prep_version") != current["qa_prep_version"]:
        fails.append(
            f"qa_prep_version changed ({wl.inputs.get('qa_prep_version')} -> "
            f"{current['qa_prep_version']}); re-run qa-prep")
    old, new = wl.inputs.get("files", {}), current["files"]
    for path in sorted(set(old) | set(new)):
        if path not in old:
            fails.append(f"{path} added since qa-prep; re-run qa-prep")
        elif path not in new:
            fails.append(f"{path} removed since qa-prep; re-run qa-prep")
        elif old[path] != new[path]:
            fails.append(f"{path} changed since qa-prep; re-run qa-prep")
    return fails


def _exactly_once(label: str, want: list[str], got: list[str]) -> list[str]:
    gc = Counter(got)
    fails = [f"{label} {k} missing from findings" for k in want if gc[k] == 0]
    dups = sorted(k for k, n in gc.items() if n > 1)
    if dups:
        fails.append(f"{label} duplicated in findings: {dups}")
    return fails


@_check
def check_completeness(rc, wl, fnd, now) -> list[str]:
    fails = _exactly_once("source", [s.key for s in wl.sources], [f.key for f in fnd.sources])
    fails += _exactly_once("prose-claim", [p.id for p in wl.prose_claims],
                           [f.id for f in fnd.prose_claims])
    return fails


@_check
def check_no_fabrication(rc, wl, fnd, now) -> list[str]:
    want_src = {s.key for s in wl.sources}
    want_pc = {p.id for p in wl.prose_claims}
    fails = [f"findings has unknown source key {f.key!r} (not in work-list)"
             for f in fnd.sources if f.key not in want_src]
    fails += [f"findings has unknown prose-claim id {f.id!r} (not in work-list)"
              for f in fnd.prose_claims if f.id not in want_pc]
    return fails


def validate_run(role_yaml: Path) -> list[str]:
    rc = load_role(role_yaml)
    scratch = rc.role_dir / "_scratch"
    wl_path, fnd_path = scratch / WORKLIST_NAME, scratch / FINDINGS_NAME
    if not wl_path.exists():
        return [f"no work-list at {wl_path}; run `qa-prep {rc.id}`"]
    if not fnd_path.exists():
        return [f"no findings at {fnd_path}; run the verification agent first"]
    wl, fnd = load_worklist(wl_path), load_findings(fnd_path)
    if wl.role != rc.id:
        return [f"work-list role {wl.role!r} != {rc.id!r}"]
    if fnd.role != rc.id:
        return [f"findings role {fnd.role!r} != {rc.id!r}"]
    now = _now()
    fresh = check_input_freshness(rc, wl, fnd, now)
    if fresh:  # precondition: a stale work-list invalidates every other check
        return fresh
    out: list[str] = []
    for fn in _CHECKS:
        out += fn(rc, wl, fnd, now)
    return out
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k validate_run -q`
Expected: PASS (3 passed)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): validate_run suite + checks 0-2 (freshness, completeness, no-fabrication)"
```

---

### Task 7: validate_run checks 3–4 (tag shape, evidence incl. deep `ok`)

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_check_evidence_and_tag_shape(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # pci-dss is deep+ok but has NO evidence; nist-csf has a malformed tag
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": [], "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[Volatile - June 2026]"},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("pci-dss" in p and "no evidence" in p for p in problems)       # deep ok needs evidence
    assert any("nist-csf" in p and "malformed proposed_tag" in p for p in problems)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_check_evidence_and_tag_shape -q`
Expected: FAIL (assertions fail — no such checks yet)

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
@_check
def check_tags_wellformed(rc, wl, fnd, now) -> list[str]:
    fails = []
    for f in _all_findings(fnd):
        t = f.proposed_tag
        if t is not None and not (_UNVERIFIED_RE.match(t) or _VOLATILE_RE.match(t)):
            fails.append(f"{_fid(f)}: malformed proposed_tag {t!r}")
    return fails


@_check
def check_evidence(rc, wl, fnd, now) -> list[str]:
    tier = {s.key: s.tier for s in wl.sources}
    tier.update({p.id: p.tier for p in wl.prose_claims})
    fails = []
    for f in _all_findings(fnd):
        fid = _fid(f)
        t = tier.get(fid)
        if not f.evidence:
            fails.append(f"{fid}: no evidence ({t}-tier, status {f.status})")
            continue
        for i, e in enumerate(f.evidence):
            if not e.url or not e.fetched_at:
                fails.append(f"{fid}: evidence[{i}] missing url/fetched_at")
            if t == "deep" and not e.quote:
                fails.append(f"{fid}: deep evidence[{i}] missing quote")
    return fails
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_check_evidence_and_tag_shape -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): validate_run checks 3-4 (tag shape, evidence incl. deep ok)"
```

---

### Task 8: validate_run checks 5–7 (anchor uniqueness, date consistency, status↔tag)

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_check_date_consistency(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    # tag says June 2026 but verified_at is May 2026 -> month mismatch;
    # also an evidence fetched_at AFTER verified_at
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T23:00:00Z"),
             "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
        verified_at="2026-05-10T12:00:00Z",
    )
    problems = qa.validate_run(role_yaml)
    assert any("Volatile tag month" in p and "pci-dss" in p for p in problems)
    assert any("after verified_at" in p and "nist-csf" in p for p in problems)


def test_check_status_tag_binding_rejects_null_on_failed_verification(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            # PC-002 is an existing UNVERIFIED tag the agent now finds 'changed' but proposes no tag
            {"id": "PC-002", "status": "changed", "observed": "drifted", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("PC-002" in p and "status changed requires" in p for p in problems)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k "date_consistency or status_tag_binding" -q`
Expected: FAIL (no such checks yet)

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def _parse_ts(s: str) -> datetime:
    return datetime.fromisoformat(str(s).replace("Z", "+00:00"))


@_check
def check_anchor_uniqueness(rc, wl, fnd, now) -> list[str]:
    wl_by_id = {p.id: p for p in wl.prose_claims}
    cache: dict[Path, str] = {}
    fails = []
    for f in fnd.prose_claims:
        wp = wl_by_id.get(f.id)
        if wp is None:  # fabrication handled by check_no_fabrication
            continue
        if f.anchor != wp.anchor:
            fails.append(f"{f.id}: findings anchor does not match work-list anchor")
            continue
        path = rc.role_dir / wp.file
        text = cache.setdefault(path, path.read_text(encoding="utf-8"))
        n = text.count(f.anchor)
        if n != 1:
            fails.append(f"{f.id}: anchor matches {n}x in {wp.file} (need exactly 1)")
    return fails


@_check
def check_date_consistency(rc, wl, fnd, now) -> list[str]:
    fails = []
    try:
        vat = _parse_ts(fnd.verified_at)
    except ValueError:
        return [f"verified_at not an ISO 8601 timestamp: {fnd.verified_at!r}"]
    if vat > now:
        fails.append(f"verified_at {fnd.verified_at} is in the future")
    window = timedelta(hours=load_qa_config(rc.role_dir / "role.yaml")["run_window_hours"])
    vmonth = vat.astimezone(timezone.utc).strftime("%B %Y")
    for f in _all_findings(fnd):
        fid = _fid(f)
        for i, e in enumerate(f.evidence):
            try:
                ft = _parse_ts(e.fetched_at)
            except ValueError:
                fails.append(f"{fid}: evidence[{i}].fetched_at not ISO 8601: {e.fetched_at!r}")
                continue
            if ft > vat:
                fails.append(f"{fid}: evidence[{i}] fetched_at after verified_at")
            elif ft < vat - window:
                fails.append(f"{fid}: evidence[{i}] fetched_at outside run window")
        if f.proposed_tag:
            m = _VOLATILE_RE.match(f.proposed_tag)
            if m and f"{m.group(1)} {m.group(2)}" != vmonth:
                fails.append(
                    f"{fid}: Volatile tag month {m.group(1)} {m.group(2)} != verified_at month {vmonth}")
    return fails


@_check
def check_status_tag_binding(rc, wl, fnd, now) -> list[str]:
    kind = {p.id: p.kind for p in wl.prose_claims}
    fails = []
    for f in _all_findings(fnd):
        fid, st, tag = _fid(f), f.status, f.proposed_tag
        if st not in _STATUSES:
            fails.append(f"{fid}: unknown status {st!r}")
            continue
        if st in ("dead", "unverifiable"):
            if not (tag and _UNVERIFIED_RE.match(tag)):
                fails.append(f"{fid}: status {st} requires {UNVERIFIED_TAG}, got {tag!r}")
        elif st in ("changed", "redirected"):
            if not (tag and (_UNVERIFIED_RE.match(tag) or _VOLATILE_RE.match(tag))):
                fails.append(f"{fid}: status {st} requires a canonical Volatile/UNVERIFIED tag, got {tag!r}")
        elif st == "ok" and kind.get(fid) == "volatile-tag":
            if not (tag and _VOLATILE_RE.match(tag)):
                fails.append(f"{fid}: ok re-stamp of a volatile-tag requires a Volatile tag, got {tag!r}")
    return fails
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -q`
Expected: PASS (all qa tests, including the earlier clean-pass test, still green)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): validate_run checks 5-7 (anchor uniqueness, dates, status-tag binding)"
```

---

### Task 9: `render_report`

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def test_render_report_summarizes(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    fnd = qa.load_findings(tmp_path / "_scratch" / qa.FINDINGS_NAME)
    report = qa.render_report(wl, fnd)
    assert "# QA research report: t" in report
    assert "pci-dss" in report and "[S1]" in report          # source row with label
    assert "changed" in report                                # status surfaced
    assert "PC-002" in report                                 # flagged prose claim listed
    assert "Most important to reverify" in report
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_render_report_summarizes -q`
Expected: FAIL with `AttributeError: ... has no attribute 'render_report'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def _top_reverify(fnd: Findings) -> str:
    for f in fnd.sources:
        if f.status in ("dead", "changed", "unverifiable"):
            return f"`{f.key}` is **{f.status}** — {_oneline(f.observed)}"
    for f in fnd.prose_claims:
        if f.status in ("changed", "unverifiable"):
            return f"`{f.id}` is **{f.status}** — {_oneline(f.observed)}"
    return "_nothing flagged; every source resolved and every claim held._"


def render_report(wl: WorkList, fnd: Findings) -> str:
    counts = Counter(f.status for f in _all_findings(fnd))
    label = {s.key: s.citation_label for s in wl.sources}
    lines = [
        f"# QA research report: {wl.role}", "",
        f"- verified_at: {fnd.verified_at}",
        f"- framework access_date: {wl.access_date}",
        f"- sources: {len(fnd.sources)} | prose claims: {len(fnd.prose_claims)}",
        "- status counts: " + ", ".join(f"{k}={counts[k]}" for k in sorted(counts)),
        "", "## Sources", "",
        "| key | label | status | proposed tag | observed |",
        "|---|---|---|---|---|",
    ]
    for f in fnd.sources:
        lines.append(
            f"| {f.key} | {label.get(f.key, '')} | {f.status} | "
            f"{f.proposed_tag or ''} | {_oneline(f.observed)} |")
    lines += ["", "## Flagged prose claims", ""]
    flagged = [f for f in fnd.prose_claims if f.status != "ok" or f.proposed_tag]
    if not flagged:
        lines.append("_none_")
    for f in flagged:
        lines.append(f"- **{f.id}** [{f.status}] {f.proposed_tag or ''} — {_oneline(f.observed)}")
        for e in f.evidence:
            lines.append(f"  - evidence: {e.url} ({e.fetched_at})")
    lines += ["", "## Most important to reverify", "", _top_reverify(fnd)]
    return "\n".join(lines).rstrip() + "\n"
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py::test_render_report_summarizes -q`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): render_report (human QA summary)"
```

---

### Task 10: `apply_fix` — fail-closed + transactional

**Files:**
- Modify: `tools/competency_tools/qa.py` (append)
- Test: `tools/tests/test_qa.py` (append)

- [ ] **Step 1: Write the failing test**

```python
def _prep_clean_for_fix(tmp_path, monkeypatch):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    return role_yaml


def test_apply_fix_inserts_stat_tag_and_rerenders(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    # PC-001 (changed stat) -> Volatile tag inserted right after the stat anchor
    assert "30% of firms in 2025 [Volatile - verified June 2026, reverify before use]" in text
    assert "PC-001" in result["applied"]
    # PC-002 proposes the same UNVERIFIED tag it already has -> no-op skip
    assert "PC-002" in result["skipped"]
    # output was re-rendered from the mutated prose
    assert (tmp_path / "output" / "p.md").exists()


def test_apply_fix_restamps_volatile_tag(tmp_path, monkeypatch):
    prose = "AI Act timeline [Volatile - verified March 2026, reverify before use].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "still holds", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]",
             "anchor": "[Volatile - verified March 2026, reverify before use]"},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert "verified June 2026" in text and "March 2026" not in text  # re-stamped in place
    assert "PC-001" in result["applied"]


def test_apply_fix_fails_closed_on_stale_inputs(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    (tmp_path / "prose" / "sec.md").write_text(
        "Adoption reached 30% of firms in 2025 [pci-dss]. extra\n", encoding="utf-8")
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("changed since qa-prep" in p for p in problems)
    # nothing was written
    assert not (tmp_path / "output" / "p.md").exists()


def test_apply_fix_rolls_back_on_render_failure(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path, monkeypatch)
    before_prose = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")

    def boom(_role_yaml):
        raise RuntimeError("render exploded")

    monkeypatch.setattr(qa, "render_role", boom)
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("rolled back" in p for p in problems)
    # prose restored byte-for-byte; no output left behind
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before_prose
    assert not (tmp_path / "output" / "p.md").exists()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k apply_fix -q`
Expected: FAIL with `AttributeError: ... has no attribute 'apply_fix'`

- [ ] **Step 3: Append the implementation to `qa.py`**

```python
def _apply_one(text: str, wp: WorkProseClaim, tag: str) -> tuple[str, bool]:
    """Apply one tag to `text`; return (new_text, did_write). Acts only on an exact,
    unique anchor; non-unique/absent -> no write. Idempotent."""
    if text.count(wp.anchor) != 1:
        return text, False
    if wp.kind == "stat":
        if f"{wp.anchor} {tag}" in text:  # already tagged
            return text, False
        return text.replace(wp.anchor, f"{wp.anchor} {tag}", 1), True
    # volatile-tag / unverified-tag: replace the embedded [..] tag inside the anchor
    new_anchor = _TAG_RE.sub(lambda _m: tag, wp.anchor, count=1)
    if new_anchor == wp.anchor:  # same tag already present
        return text, False
    return text.replace(wp.anchor, new_anchor, 1), True


def apply_fix(role_yaml: Path) -> tuple[bool, object]:
    """Fail-closed, transactional. Returns (True, {"applied":[...], "skipped":[...]})
    on success, or (False, [problems]) when validate_run rejects the run or a write/
    render fails (in which case prose AND output are restored byte-for-byte)."""
    rc = load_role(role_yaml)
    problems = validate_run(role_yaml)
    if problems:
        return False, problems

    scratch = rc.role_dir / "_scratch"
    wl = load_worklist(scratch / WORKLIST_NAME)
    fnd = load_findings(scratch / FINDINGS_NAME)
    wl_by_id = {p.id: p for p in wl.prose_claims}

    edits_by_file: dict[Path, list[tuple[WorkProseClaim, str]]] = {}
    for f in fnd.prose_claims:
        wp = wl_by_id.get(f.id)
        if wp is None or not f.proposed_tag:
            continue
        edits_by_file.setdefault(rc.role_dir / wp.file, []).append((wp, f.proposed_tag))

    prose_backup = {p: p.read_text(encoding="utf-8") for p in edits_by_file}
    out_files = [rc.output_path(part.file) for part in rc.parts]
    out_backup = {p: (p.read_text(encoding="utf-8") if p.exists() else None) for p in out_files}

    applied: list[str] = []
    skipped: list[str] = []
    try:
        for path, edits in edits_by_file.items():
            text = path.read_text(encoding="utf-8")
            for wp, tag in edits:
                text, did = _apply_one(text, wp, tag)
                (applied if did else skipped).append(wp.id)
            path.write_text(text, encoding="utf-8")
        render_role(role_yaml)
    except Exception as e:  # broad on purpose: any write/render error triggers full rollback
        for p, t in prose_backup.items():
            p.write_text(t, encoding="utf-8")
        for p, t in out_backup.items():
            if t is None:
                if p.exists():
                    p.unlink()
            else:
                p.write_text(t, encoding="utf-8")
        return False, [f"qa-fix failed, rolled back (no files changed): {e}"]
    return True, {"applied": applied, "skipped": skipped}
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k apply_fix -q`
Expected: PASS (3 passed)

- [ ] **Step 5: Run the whole qa suite + lint**

Run: `cd tools && python3 -m pytest tests/test_qa.py -q && python3 -m ruff check competency_tools/qa.py tests/test_qa.py`
Expected: all pass; `All checks passed!`

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/qa.py tools/tests/test_qa.py
git commit -m "feat(qa): apply_fix — fail-closed, transactional prose tagging + re-render"
```

---

### Task 11: CLI subcommands + Makefile targets

**Files:**
- Modify: `tools/competency_tools/cli.py` (add `qa-prep`/`qa-report`/`qa-fix` parsers + dispatch)
- Modify: `Makefile`
- Test: `tools/tests/test_qa.py` (append subprocess tests)

- [ ] **Step 1: Write the failing test**

```python
import subprocess

ROOT = Path(__file__).resolve().parents[2]


def test_cli_qa_prep_then_report(tmp_path, monkeypatch):
    # Build a role tree the CLI can resolve as REPO/<id>-framework/role.yaml by
    # pointing REPO at tmp_path via the package's module global.
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    assert cli.main(["qa-prep", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-worklist.yaml").exists()
    # craft passing findings, freeze clock, run qa-report
    _clean_findings(role_dir)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    assert cli.main(["qa-report", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-research-report.md").exists()


def test_cli_qa_report_fails_on_stale(tmp_path, monkeypatch):
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    cli.main(["qa-prep", "t"])
    _clean_findings(role_dir)
    monkeypatch.setattr(qa, "_now", lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
    (role_dir / "prose" / "sec.md").write_text("changed\n", encoding="utf-8")
    assert cli.main(["qa-report", "t"]) == 1
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k cli_qa -q`
Expected: FAIL (argparse rejects `qa-prep` — `invalid choice`)

- [ ] **Step 3: Add the parsers in `cli.py` `main()`**

Find this block (around the bottom of `main()`):

```python
    for name in ("render", "audit", "validate", "assemble", "prompt"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
```

Add immediately after it:

```python
    qp = sub.add_parser("qa-prep")
    qp.add_argument("role")
    qp.add_argument("--scope", default="tiered",
                    choices=["tiered", "all", "volatile", "sources"])
    for name in ("qa-report", "qa-fix"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
```

- [ ] **Step 4: Add the dispatch in `cli.py` `main()`**

Find the `if args.cmd == "validate":` block in `main()` and add these three blocks immediately before the final `return 2`:

```python
    if args.cmd == "qa-prep":
        from .qa import WORKLIST_NAME, build_worklist, write_worklist

        wl = build_worklist(role_yaml, scope=args.scope)
        out = role_yaml.parent / "_scratch" / WORKLIST_NAME
        write_worklist(wl, out)
        deep = sum(1 for s in wl.sources if s.tier == "deep")
        print(f"qa-prep {args.role}: {len(wl.sources)} sources ({deep} deep), "
              f"{len(wl.prose_claims)} prose claims -> {out.relative_to(REPO)}")
        return 0
    if args.cmd == "qa-report":
        from .qa import (FINDINGS_NAME, REPORT_NAME, WORKLIST_NAME, load_findings,
                         load_worklist, render_report, validate_run)

        problems = validate_run(role_yaml)
        if problems:
            print("QA-REPORT FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        scratch = role_yaml.parent / "_scratch"
        report = render_report(load_worklist(scratch / WORKLIST_NAME),
                               load_findings(scratch / FINDINGS_NAME))
        out = scratch / REPORT_NAME
        out.write_text(report, encoding="utf-8")
        print(f"qa-report {args.role}: PASS -> {out.relative_to(REPO)}")
        return 0
    if args.cmd == "qa-fix":
        from .qa import apply_fix

        ok, result = apply_fix(role_yaml)
        if not ok:
            print("QA-FIX BLOCKED:\n  - " + "\n  - ".join(result))
            return 1
        print(f"qa-fix {args.role}: applied {len(result['applied'])}, "
              f"skipped {len(result['skipped'])}")
        return 0
```

- [ ] **Step 5: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_qa.py -k cli_qa -q`
Expected: PASS (2 passed)

- [ ] **Step 6: Add Makefile targets**

Replace the `.PHONY` line and append the targets in `Makefile`:

```makefile
.PHONY: render prompt audit check capabilities qa-prep qa-report qa-fix
```

Append at the end of `Makefile`:

```makefile
qa-prep:
	cd tools && python3 -m competency_tools.cli qa-prep $(ROLE)
qa-report:
	cd tools && python3 -m competency_tools.cli qa-report $(ROLE)
qa-fix:
	cd tools && python3 -m competency_tools.cli qa-fix $(ROLE)
```

- [ ] **Step 7: Full test sweep + lint (no regressions in the existing suite)**

Run: `cd tools && python3 -m pytest -q && python3 -m ruff check .`
Expected: all pass; `All checks passed!`

- [ ] **Step 8: Commit**

```bash
git add tools/competency_tools/cli.py tools/tests/test_qa.py Makefile
git commit -m "feat(qa): qa-prep/qa-report/qa-fix CLI subcommands + Makefile targets"
```

---

### Task 12: The verification prompt (`prompts/_qa/research-qa.md`)

**Files:**
- Create: `prompts/_qa/research-qa.md`

No automated test (it is a prompt). Content must specify the procedure and the exact `_qa-findings.yaml` schema so the web subagent's output passes `validate_run`.

- [ ] **Step 1: Create `prompts/_qa/research-qa.md`**

````markdown
# Follow-up-research QA: live verification (role-generic)

You are a verification subagent. Your job is to re-verify, against the **live web**,
the external claims of a competency framework, and to emit a structured findings file.
You do **not** edit the framework; you only report.

## Inputs

- `<role>-framework/_scratch/_qa-worklist.yaml` — produced by `qa-prep`. It lists, for
  each source: `key`, `citation_label`, `url`, `group`, `claim` (the source title, which
  carries the version/date you must check), `volatility_class`, and `tier` (`cheap` or
  `deep`). It also lists `prose_claims`: inline statistics and existing
  `[Volatile]`/`[UNVERIFIED]` tags, each with `id`, `kind`, `file`, `excerpt`, `anchor`,
  `tier: deep`.

## Procedure (per work-list item)

- **cheap-tier source:** WebFetch the `url`. Confirm it resolves and still names the same
  document as `claim`. Record `status` and one evidence entry (`url` + `fetched_at`;
  `quote` optional).
- **deep-tier source:** WebFetch the `url` and run a targeted WebSearch. Confirm the
  version/date/figure in `claim` against the live page. Record `status`, an `observed`
  sentence, and at least one evidence entry with `url` + `quote` (the exact supporting
  text) + `fetched_at`. **A deep `ok` still requires evidence.**
- **prose_claim:** re-verify the statistic or existing tag. Record `status` + evidence.

## Status and tag rules (these are mechanically enforced — get them right)

- `status` is one of: `ok`, `changed`, `dead`, `redirected`, `unverifiable`.
- **Never fabricate a confirmation.** If you cannot verify, use `unverifiable`.
- Required `proposed_tag` by status:
  - `dead` / `unverifiable` -> `[UNVERIFIED - confirm before use]`
  - `changed` / `redirected` -> EITHER `[Volatile - verified <Month YYYY>, reverify before use]`
    (claim still holds but is version/date-sensitive) OR `[UNVERIFIED - confirm before use]`
    (claim no longer holds).
  - `ok` on a prose claim whose `kind` is `volatile-tag` (you are re-stamping it) ->
    `[Volatile - verified <Month YYYY>, reverify before use]` with the **current** month.
  - `ok` otherwise -> `proposed_tag: null`.
- `<Month YYYY>` MUST equal the UTC month/year of your `verified_at`. Every evidence
  `fetched_at` and `verified_at` are ISO 8601 timestamps **with timezone** (e.g.
  `2026-06-01T15:10:00Z`); no `fetched_at` may be after `verified_at`.
- Echo each `prose_claim`'s `anchor` back **verbatim** from the work-list.

## Specifically re-verify these volatile categories (spec §4)

EU AI Act high-risk dates + Digital Omnibus status; US federal AI policy (OMB memos,
executive orders, the federal CAIO requirement); US state AI laws + effective dates;
MITRE ATLAS / OWASP Top-10 versions and counts; credential bodies of knowledge and
prerequisites; any prevalence/adoption statistic.

## Output: write `<role>-framework/_scratch/_qa-findings.yaml`

Every work-list `key` and `prose_claim` `id` must appear **exactly once**. Do not invent
keys/ids not in the work-list.

```yaml
role: <role>
verified_at: 2026-06-01T15:10:00Z
sources:
  - key: <source key from the work-list>
    status: ok | changed | dead | redirected | unverifiable
    observed: "one-sentence summary of what you saw"
    evidence:
      - url: https://...
        quote: "the exact supporting text from the live page"
        fetched_at: 2026-06-01T14:22:00Z
    proposed_tag: null | "[Volatile - verified June 2026, reverify before use]" | "[UNVERIFIED - confirm before use]"
prose_claims:
  - id: PC-001
    status: ok | changed | unverifiable
    observed: "..."
    evidence:
      - { url: https://..., quote: "...", fetched_at: 2026-06-01T14:30:00Z }
    proposed_tag: null | "[...]"
    anchor: "<echoed verbatim from the work-list>"
```

After writing the file, your final message is just a one-line summary (counts by status).
````

- [ ] **Step 2: Verify it is valid Markdown and present**

Run: `test -f prompts/_qa/research-qa.md && echo OK`
Expected: `OK`

- [ ] **Step 3: Commit**

```bash
git add prompts/_qa/research-qa.md
git commit -m "feat(qa): role-generic verification prompt + findings contract"
```

---

### Task 13: The project skill (`.claude/skills/research-qa/SKILL.md`)

**Files:**
- Create: `.claude/skills/research-qa/SKILL.md`

No automated test. The skill orchestrates prep → dispatch → report and is repo-local.

- [ ] **Step 1: Create `.claude/skills/research-qa/SKILL.md`**

````markdown
---
name: research-qa
description: Live follow-up-research QA for a competency role framework. Re-verifies sources/regulations/benchmarks on the web and flags drift [Volatile]/unverifiable [UNVERIFIED]. Use when asked to QA, re-verify, or freshness-check a role's external claims (e.g. "research-QA ciso").
---

# research-qa <role>

Standalone, web-enabled QA pass over a role framework's external claims. Complements the
static `competency audit`. Human-in-the-loop: it proposes tags; it does not silently
mutate the framework.

## Steps

1. **Prep (deterministic).** From `tools/`, run:
   `python3 -m competency_tools.cli qa-prep <role>`
   This writes `<role>-framework/_scratch/_qa-worklist.yaml`. (Reuse an existing
   work-list only if it is still fresh — `qa-report` will fail loudly if inputs changed
   since prep, so when in doubt re-run prep.)

2. **Verify (web).** Dispatch ONE web-enabled subagent (Task tool, general-purpose,
   opus) with the contents of `prompts/_qa/research-qa.md` plus the path to the
   work-list. It must WebFetch/WebSearch each item per its tier and write
   `<role>-framework/_scratch/_qa-findings.yaml` exactly per that prompt's schema.
   For a large work-list you may split into a few subagents by source `group`, each
   writing a fragment, then concatenate the `sources:`/`prose_claims:` lists into one
   findings file. Never fabricate a confirmation.

3. **Report (deterministic).** From `tools/`, run:
   `python3 -m competency_tools.cli qa-report <role>`
   This runs the full validation suite (input-freshness, completeness/exactly-once,
   evidence incl. deep `ok`, anchor uniqueness, date-consistency, status↔tag binding)
   and writes `<role>-framework/_scratch/_qa-research-report.md`. If it FAILS, fix the
   findings file (or re-prep) and re-run — do not hand-edit the report.

4. **Offer to apply.** Show the report's flagged claims. Offer the optional, opt-in
   writer: `python3 -m competency_tools.cli qa-fix <role>`. It is fail-closed (re-runs
   the full suite first) and transactional (prose + output are restored on any failure).
   It applies proposed tags only to prose-anchored claims; dead/changed sources remain
   human action items.

## Notes

- Never edit `output/` directly; `qa-fix` writes prose and re-renders.
- An honest "could not verify" (`[UNVERIFIED]`) is the rewarded outcome, not a failure.
````

- [ ] **Step 2: Verify the skill file exists with front-matter**

Run: `head -4 .claude/skills/research-qa/SKILL.md`
Expected: shows the `---` / `name: research-qa` front-matter.

- [ ] **Step 3: Commit**

```bash
git add .claude/skills/research-qa/SKILL.md
git commit -m "feat(qa): /research-qa project skill (prep -> verify -> report)"
```

---

### Task 14: Documentation (`tools/README.md` + `CLAUDE.md`)

**Files:**
- Modify: `tools/README.md`
- Modify: `CLAUDE.md`

- [ ] **Step 1: Add a QA-agent section to `tools/README.md`**

Find the bullet list of CLI commands near the top (the lines beginning
`- \`python3 -m competency_tools.cli render <role>\``). Add these bullets at the end of
that list:

```markdown
- `python3 -m competency_tools.cli qa-prep <role>` — build the deterministic live-verification work-list (`<role>-framework/_scratch/_qa-worklist.yaml`) from `spine/sources.yaml` + `prose/*.md`. `--scope tiered|all|volatile|sources` (default `tiered`).
- `python3 -m competency_tools.cli qa-report <role>` — validate the agent's `_qa-findings.yaml` (input-freshness, completeness, evidence, dates, status↔tag) and render `_qa-research-report.md`. The second QA component beside `audit` — **live/semantic**, not static. Run the `/research-qa` skill to drive prep → web verification → report.
- `python3 -m competency_tools.cli qa-fix <role>` — opt-in, fail-closed, transactional: apply proposed `[Volatile]`/`[UNVERIFIED]` tags into `prose/*.md` and re-render.
- `make qa-prep ROLE=ciso` / `make qa-report ROLE=ciso` / `make qa-fix ROLE=ciso`.
```

- [ ] **Step 2: Update the "two real commands" section in `CLAUDE.md`**

In `CLAUDE.md`, find the heading `## The two real "commands"` and the sentence listing
the operations. Add a third numbered operation after the existing render/validate items:

```markdown
3. **Follow-up-research QA (live; all roles):** the second QA half beside the static `audit`. `qa-prep <role>` builds a deterministic, hashed work-list from `spine/sources.yaml` + `prose/*.md`; the `/research-qa` skill dispatches a web subagent (per `prompts/_qa/research-qa.md`) that re-verifies sources/regulations/benchmarks live and writes `_qa-findings.yaml`; `qa-report <role>` runs the shared `validate_run` suite (input-freshness via a hashed input manifest, completeness/exactly-once, evidence incl. deep `ok`, anchor uniqueness, date-consistency, status↔tag binding) and renders `_scratch/_qa-research-report.md`. `qa-fix <role>` is opt-in, fail-closed, and transactional: it tags prose-anchored claims and re-renders, restoring prose+output on any failure. Standalone (not wired into `audit`/`validate`/CI); proven against `ciso`. Spec: `docs/superpowers/specs/2026-06-01-research-qa-agent-design.md`.
```

- [ ] **Step 3: Verify docs mention the new commands**

Run: `grep -c "qa-prep\|qa-report\|qa-fix" tools/README.md CLAUDE.md`
Expected: non-zero counts in both files.

- [ ] **Step 4: Commit**

```bash
git add tools/README.md CLAUDE.md
git commit -m "docs(qa): document the follow-up-research QA agent as the second QA component"
```

---

### Task 15: Prove end-to-end against `ciso` (acceptance gate)

**Files:**
- Create (generated): `ciso-framework/_scratch/_qa-worklist.yaml`, `ciso-framework/_scratch/_qa-research-report.md`
- Optional: add a `qa:` block to `ciso-framework/role.yaml`

This task is the live, web-enabled proof. It is **not** a unit test (it needs the web).
Run it interactively (or via the `/research-qa` skill).

- [ ] **Step 1: Generate the ciso work-list and eyeball tiering**

Run: `cd tools && python3 -m competency_tools.cli qa-prep ciso`
Expected: prints a source/prose count and writes `ciso-framework/_scratch/_qa-worklist.yaml`.
Open it and confirm volatile sources are `tier: deep` (e.g. the PCI DSS effective-date
source, NIST/ISO version sources). If a clearly-volatile ciso source is mis-tiered as
`cheap`, add a `qa:` block to `ciso-framework/role.yaml`:

```yaml
qa:
  volatility_patterns:
    - { class: pci-dss-date, match: "PCI DSS" }
    - { class: nist-version, match: "NIST (CSF|SP 800)" }
    - { class: iso-version, match: "ISO/IEC 27001|ISO/IEC 42001" }
```

Then re-run `qa-prep ciso` and re-open the work-list.

- [ ] **Step 2: Run the live verification**

Invoke the skill: `/research-qa ciso` (it dispatches the web subagent per
`prompts/_qa/research-qa.md` and writes `ciso-framework/_scratch/_qa-findings.yaml`).
Or dispatch the subagent manually with that prompt + the work-list path.

- [ ] **Step 3: Validate + render the report**

Run: `cd tools && python3 -m competency_tools.cli qa-report ciso`
Expected: `qa-report ciso: PASS -> ...`. If it FAILS, read the listed problems, fix the
findings file (or re-prep if it flags input-freshness), and re-run. Open
`ciso-framework/_scratch/_qa-research-report.md` and confirm the volatile items
(PCI DSS effective date, NIST/ISO versions) were re-verified and tagged honestly, and
that anything unverifiable is `[UNVERIFIED - confirm before use]`.

- [ ] **Step 4: Commit the proving-run artifacts**

```bash
git add ciso-framework/_scratch/_qa-worklist.yaml ciso-framework/_scratch/_qa-research-report.md ciso-framework/role.yaml
git commit -m "test(qa): prove the follow-up-research QA agent end-to-end against ciso (#28)"
```

(The deterministic work-list and the dated report are committed as the acceptance
evidence; later runs overwrite the findings/report.)

- [ ] **Step 5: Final full verification**

Run: `cd tools && python3 -m pytest -q && python3 -m ruff check . && python3 -m competency_tools.cli audit ciso`
Expected: tests pass, lint clean, and the existing ciso audit still PASSES (qa-fix, if
used, re-rendered output consistently).

---

## Self-Review

Run after completing all tasks (or before execution, as a plan check):

1. **Spec coverage:** every spec section maps to a task — three-stage pipeline + placement (Tasks 5/11), work-list contract incl. `inputs` manifest (Tasks 2/5), findings contract (Tasks 1/12), tiering + volatility config (Tasks 3/5), all eight `validate_run` checks 0–7 (Tasks 6/7/8), `qa-report` render (Task 9), `qa-fix` fail-closed + transactional (Task 10), skill + prompt (Tasks 12/13), docs (Task 14), ciso proving run (Task 15).
2. **Placeholder scan:** no TBD/TODO; every code step shows complete code.
3. **Type consistency:** dataclass field names (`WorkSource`, `WorkProseClaim`, `Evidence`, `SourceFinding`, `ProseFinding`), function names (`build_worklist`, `write_worklist`, `validate_run`, `render_report`, `apply_fix`), and the `_now`/`render_role` indirections monkeypatched in tests all match between definition (Tasks 1–10) and use (Tasks 11/15).
