# Capability Layer (Plan 1b) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the lightweight, versioned capability layer — cluster the five roles' 70 competencies into a role-agnostic `capabilities/capability-library.yaml`, anchor each capability to SFIA 9 (O\*NET fallback), author cio's binary `maps_to`, and add a status-aware `capabilities validate` command enforcing Tier A (Tier B listed as deferred).

**Architecture:** Extend the existing `tools/competency_tools` package (config-driven, ruff-linted, pytest-TDD). A new `capabilities.py` holds the library model + a status-aware validator; `competency_sources.py` reads the five heterogeneous competency lists in place (the A7/A9 oracle + clustering input); `build_anchors.py` generates the O\*NET registry from a checksummed public-domain export; `verify_anchors.py` checks SFIA codes against the licensed (gitignored) SFIA export and is kept OUT of CI. CI's Tier-A gate reads only committed artifacts.

**Tech Stack:** Python 3.11+ (active devenv is 3.14 with pytest, ruff, PyYAML), stdlib only (`csv`, `hashlib`, `re`, `argparse`, `datetime`). No new dependencies. TDD throughout; frequent commits.

**Spec:** `docs/superpowers/specs/2026-05-30-capability-layer-design.md` (authoritative: §3 clustering, §4/§4a schema + anchor provenance, §5 checks A1–A9 / B1–B4, §6 tooling, §7 gate). Parent design spec §3.6/§3.8 already reconciled to it. **Locked, do not relitigate:** corpus = 5 roles (70 competencies); CAP-\* IDs immutable/append-only; library ships `status: provisional`; SFIA content is never committed.

---

## File Structure

**New — tooling (`tools/competency_tools/`):**
- `capabilities.py` — dataclasses (`Anchor`, `Seed`, `Capability`, `CoverageExclusion`, `Migration`, `CapabilityLibrary`, `SfiaAttestation`, `OnetRegistry`, `AnchorManifestSource`), their loaders, and `validate_capabilities(...)` (Tier A A1–A9, Tier B B1–B4, status-aware). One responsibility: typed access + validation of the capability library.
- `competency_sources.py` — read-only per-role competency reader (cio YAML; cto/cpo/coo markdown tables; ciso bullets). The clustering input (§3 step 1) AND the A7/A9 validation oracle.
- `build_anchors.py` — deterministic O\*NET registry generator + `sha256_file`, `verify_manifest`, `regenerate_matches` helpers.
- `verify_anchors.py` — SFIA TTL skill-code parser + the license-gated local verify (out of CI).

**Modified — tooling:**
- `cli.py` — add `capabilities {validate,build-anchors,verify-anchors}`; extend `validate <role>`.
- `audit.py` — extend CAP-\* containment to also scan `_shared/*.md` (§3.8 guard 1).
- `Makefile` — add `capabilities` target.
- `tools/README.md` — document the new commands + anchor-provenance model.

**New — corpus (`capabilities/`):**
- `capability-library.yaml` — the clustered library (status: provisional).
- `anchors-attestation.yaml` — SFIA verification receipt (bare codes + checksum; no SFIA content).
- `anchors-onet.yaml` — GENERATED O\*NET registry (empty/absent if no O\*NET anchors used).
- `anchors-manifest.yaml` — O\*NET export provenance.
- `_sources/onet/` — the pinned public-domain O\*NET reference export (checksummed).
- `_sfia-licensed/` — already present, gitignored (the licensed SFIA export).

**Modified — content:**
- `cio-framework/spine/competencies.yaml` — author `maps_to` on each competency.

**Modified — staleness (final task):**
- `CLAUDE.md`, `cio-framework/_scratch/_orchestrator-notes.md`, `cio-framework/output/_RUN-SUMMARY.md`, `tools/README.md`.

**New — test fixtures (`tools/tests/fixtures/`):**
- `mini_library.yaml`, `mini_library_bad_*.yaml` (one per failing check), `mini_onet.tsv`, `mini_anchors_manifest.yaml`, `mini_onet_registry.yaml`, `mini_attestation.yaml`, `mini_sfia.ttl` (synthetic, with SkillLevel + attribute decoys).

All tooling commands run from `tools/`. Tests: `cd tools && python3 -m pytest tests/<file> -v`.

---

## Task 1: Capability library model + loaders (`capabilities.py`)

**Files:**
- Create: `tools/competency_tools/capabilities.py`
- Create: `tools/tests/fixtures/mini_library.yaml`, `tools/tests/test_capabilities_model.py`

- [ ] **Step 1: Write the fixture**

`tools/tests/fixtures/mini_library.yaml`:
```yaml
status: provisional
capabilities:
  - id: CAP-strategy-translation
    state: active
    name: Strategy translation and roadmapping
    definition: Convert strategy into a sequenced, owned roadmap.
    anchor:
      sfia9: [ITSP]
      onet: null
      status: anchored
      note: ""
    seeded_by:
      - { role: cio, competency: C-01, name: Enterprise Technology Strategy and Roadmapping }
      - { role: cto, competency: C-01, name: Technology Vision, Strategy and Bets }
  - id: CAP-ops-risk
    state: active
    name: Operational risk and compliance
    definition: Govern operational and technology risk and controls.
    anchor:
      sfia9: []
      onet: ["4.A.4.b.4"]
      status: anchored
      note: SFIA does not cover physical-ops risk; O*NET work activity.
    seeded_by:
      - { role: ciso, competency: C-13, name: Governance, Risk, Compliance and Regulatory Fluency }
      - { role: coo, competency: C-09, name: Operational Risk Management and Internal Control }
migrations: []
coverage_exclusions: []
```

- [ ] **Step 2: Write the failing test**

`tools/tests/test_capabilities_model.py`:
```python
from pathlib import Path

from competency_tools.capabilities import load_library

FIX = Path(__file__).parent / "fixtures"


def test_load_library_shapes():
    lib = load_library(FIX / "mini_library.yaml")
    assert lib.status == "provisional"
    assert [c.id for c in lib.capabilities] == ["CAP-strategy-translation", "CAP-ops-risk"]
    assert [c.id for c in lib.active] == ["CAP-strategy-translation", "CAP-ops-risk"]
    cap = lib.by_id["CAP-strategy-translation"]
    assert cap.anchor.sfia9 == ["ITSP"]
    assert cap.anchor.onet == []          # null normalizes to []
    assert cap.anchor.status == "anchored"
    assert [s.role for s in cap.seeded_by] == ["cio", "cto"]
    assert cap.seeded_by[0].name == "Enterprise Technology Strategy and Roadmapping"
    assert lib.by_id["CAP-ops-risk"].anchor.onet == ["4.A.4.b.4"]
    assert lib.migrations == [] and lib.coverage_exclusions == []
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_capabilities_model.py -v`
Expected: FAIL — `ModuleNotFoundError: No module named 'competency_tools.capabilities'`.

- [ ] **Step 4: Implement `capabilities.py` (models + loaders only)**

`tools/competency_tools/capabilities.py`:
```python
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


def _load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


@dataclass
class Anchor:
    sfia9: list[str] = field(default_factory=list)
    onet: list[str] = field(default_factory=list)
    status: str = "anchored"
    note: str = ""


@dataclass
class Seed:
    role: str
    competency: str
    name: str


@dataclass
class Capability:
    id: str
    state: str
    name: str
    definition: str
    anchor: Anchor
    seeded_by: list[Seed]
    superseded_by: list[str] = field(default_factory=list)


@dataclass
class CoverageExclusion:
    role: str
    competency: str
    reason: str


@dataclass
class Migration:
    superseded: str
    replacement: list[str]


@dataclass
class CapabilityLibrary:
    status: str
    capabilities: list[Capability]
    migrations: list[Migration] = field(default_factory=list)
    coverage_exclusions: list[CoverageExclusion] = field(default_factory=list)

    @property
    def active(self) -> list[Capability]:
        return [c for c in self.capabilities if c.state == "active"]

    @property
    def by_id(self) -> dict[str, Capability]:
        return {c.id: c for c in self.capabilities}


def _anchor(raw: dict | None) -> Anchor:
    raw = raw or {}
    return Anchor(
        sfia9=list(raw.get("sfia9") or []),
        onet=list(raw.get("onet") or []),
        status=raw.get("status", "anchored"),
        note=raw.get("note") or "",
    )


def load_library(path: Path) -> CapabilityLibrary:
    raw = _load(path)
    caps = [
        Capability(
            id=c["id"],
            state=c.get("state", "active"),
            name=c["name"],
            definition=c.get("definition", ""),
            anchor=_anchor(c.get("anchor")),
            seeded_by=[Seed(role=s["role"], competency=s["competency"], name=s["name"])
                       for s in c.get("seeded_by", [])],
            superseded_by=list(c.get("superseded_by") or []),
        )
        for c in raw.get("capabilities", [])
    ]
    migrations = [Migration(superseded=m["superseded"], replacement=list(m.get("replacement") or []))
                  for m in raw.get("migrations", [])]
    exclusions = [CoverageExclusion(role=e["role"], competency=e["competency"], reason=e["reason"])
                  for e in raw.get("coverage_exclusions", [])]
    return CapabilityLibrary(
        status=raw.get("status", "provisional"),
        capabilities=caps, migrations=migrations, coverage_exclusions=exclusions,
    )


@dataclass
class SfiaAttestation:
    version: str
    export: str
    export_sha256: str
    verified_on: str
    skill_codes: set[str]
    verified_by: str = ""


def load_attestation(path: Path) -> SfiaAttestation:
    s = _load(path)["sfia"]
    return SfiaAttestation(
        version=str(s.get("version", "")),
        export=s.get("export", ""),
        export_sha256=s.get("export_sha256", ""),
        verified_on=str(s.get("verified_on", "")),
        skill_codes=set(s.get("skill_codes") or []),
        verified_by=s.get("verified_by", ""),
    )


@dataclass
class OnetRegistry:
    elements: dict[str, str] = field(default_factory=dict)


def load_onet_registry(path: Path) -> OnetRegistry:
    if not Path(path).exists():
        return OnetRegistry()
    raw = _load(path)
    return OnetRegistry(elements={e["id"]: e["title"] for e in raw.get("elements", [])})


@dataclass
class AnchorManifestSource:
    id: str
    source_url: str
    version: str
    accessed: str
    raw: str
    sha256: str
    generated: str
    id_col: str = "Element ID"
    name_col: str = "Element Name"


def load_anchor_manifest(path: Path) -> list[AnchorManifestSource]:
    if not Path(path).exists():
        return []
    raw = _load(path)
    return [
        AnchorManifestSource(
            id=s["id"], source_url=s.get("source_url", ""), version=str(s.get("version", "")),
            accessed=str(s.get("accessed", "")), raw=s.get("raw", ""), sha256=s.get("sha256", ""),
            generated=s.get("generated", ""),
            id_col=s.get("id_col", "Element ID"), name_col=s.get("name_col", "Element Name"),
        )
        for s in raw.get("sources", [])
    ]
```

- [ ] **Step 5: Run test + lint to verify they pass**

Run: `cd tools && python3 -m pytest tests/test_capabilities_model.py -v && ruff check .`
Expected: PASS; ruff clean.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/capabilities.py tools/tests/test_capabilities_model.py tools/tests/fixtures/mini_library.yaml
git commit -m "Add capability library model and loaders"
```

---

## Task 2: Competency source reader (`competency_sources.py`)

The A7/A9 oracle and the clustering input. Parses the five heterogeneous formats in place (no migration). Asserts exactly 14 competencies per role — this self-validates the parser against the real files.

**Files:**
- Create: `tools/competency_tools/competency_sources.py`, `tools/tests/test_competency_sources.py`

- [ ] **Step 1: Write the failing test** (runs against the REAL committed source files)

`tools/tests/test_competency_sources.py`:
```python
import pytest

from competency_tools.competency_sources import ROLES, CompetencySources

REPO = __import__("pathlib").Path(__file__).resolve().parents[2]


def test_each_role_has_14_competencies():
    cs = CompetencySources(REPO)
    for role in ROLES:
        comps = cs.iter_competencies(role)
        assert len(comps) == 14, f"{role}: {len(comps)}"
        assert [c.id for c in comps] == [f"C-{i:02d}" for i in range(1, 15)]


def test_known_names_parse_per_format():
    cs = CompetencySources(REPO)
    assert cs.competency("cio", "C-01").name == "Enterprise Technology Strategy and Roadmapping"
    assert cs.competency("cto", "C-01").name == "Technology Vision, Strategy and Bets"
    assert cs.competency("cpo", "C-01").name == "Product Vision and Strategy"
    assert cs.competency("coo", "C-01").name == "Operating Strategy and Execution"
    assert cs.competency("ciso", "C-01").name == "Enterprise Security Strategy and Roadmapping"


def test_unknown_role_raises():
    with pytest.raises(ValueError):
        CompetencySources(REPO).iter_competencies("caio")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_competency_sources.py -v`
Expected: FAIL — `ModuleNotFoundError`.

- [ ] **Step 3: Implement `competency_sources.py`**

`tools/competency_tools/competency_sources.py`:
```python
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

ROLES = ("cio", "cto", "cpo", "ciso", "coo")

_CID = re.compile(r"\bC-(\d{2})\b")
# ciso bullet: "- **C-01 Name Of Competency** — definition starts..."  (em dash or hyphen)
_CISO = re.compile(r"^-\s+\*\*\s*C-(\d{2})\s+(.+?)\s*\*\*\s*[—\-]\s*(.*)$")


@dataclass(frozen=True)
class SourceCompetency:
    role: str
    id: str
    name: str
    definition: str


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _parse_table(md: str) -> list[tuple[str, str, str]]:
    rows: list[tuple[str, str, str]] = []
    for line in md.splitlines():
        if not line.lstrip().startswith("|"):
            continue
        cells = _cells(line)
        if len(cells) < 3:
            continue
        m = _CID.search(cells[0])
        if not m:
            continue  # header, separator, or non-competency row
        cid = f"C-{int(m.group(1)):02d}"
        name = cells[1].strip().strip("*").strip()
        rows.append((cid, name, cells[2].strip()))
    return rows


def _parse_ciso_bullets(md: str) -> list[tuple[str, str, str]]:
    rows: list[list[str]] = []
    cur: list[str] | None = None
    for line in md.splitlines():
        m = _CISO.match(line)
        if m:
            if cur:
                rows.append(cur)
            cur = [f"C-{int(m.group(1)):02d}", m.group(2).strip(), m.group(3).strip()]
        elif cur is not None and line.startswith("  ") and line.strip():
            cur[2] = (cur[2] + " " + line.strip()).strip()
        elif cur is not None and not line.strip():
            rows.append(cur)
            cur = None
    if cur:
        rows.append(cur)
    return [(r[0], r[1], r[2]) for r in rows]


class CompetencySources:
    def __init__(self, repo_root: Path):
        self.root = Path(repo_root)
        self._cache: dict[str, list[SourceCompetency]] = {}

    def _path(self, role: str) -> Path:
        if role == "cio":
            return self.root / "cio-framework" / "spine" / "competencies.yaml"
        return self.root / f"{role}-framework" / "_shared" / "competencies.md"

    def iter_competencies(self, role: str) -> list[SourceCompetency]:
        if role not in ROLES:
            raise ValueError(f"unknown role {role!r}")
        if role in self._cache:
            return self._cache[role]
        path = self._path(role)
        if not path.exists():
            raise FileNotFoundError(path)
        text = path.read_text(encoding="utf-8")
        if role == "cio":
            raw = yaml.safe_load(text)
            rows = [(c["id"], c["name"], c.get("definition", "")) for c in raw["competencies"]]
        elif role == "ciso":
            rows = _parse_ciso_bullets(text)
        else:
            rows = _parse_table(text)
        comps = [SourceCompetency(role, cid, name, dfn) for cid, name, dfn in rows]
        if len(comps) != 14:
            raise ValueError(f"{role}: expected 14 competencies, parsed {len(comps)}")
        self._cache[role] = comps
        return comps

    def competency(self, role: str, c_id: str) -> SourceCompetency | None:
        return next((c for c in self.iter_competencies(role) if c.id == c_id), None)

    def all_competencies(self) -> list[SourceCompetency]:
        out: list[SourceCompetency] = []
        for role in ROLES:
            out.extend(self.iter_competencies(role))
        return out
```

- [ ] **Step 4: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_competency_sources.py -v && ruff check .`
Expected: PASS (all five roles parse to 14; names match); ruff clean. If a role parses ≠14, fix the parser for that format — do NOT edit the source `competencies.md`.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/competency_sources.py tools/tests/test_competency_sources.py
git commit -m "Add competency source reader for the five role formats"
```

---

## Task 3: O\*NET registry generator (`build_anchors.py`)

Deterministic generation of `anchors-onet.yaml` from a pinned, checksummed public-domain O\*NET export, plus the checksum/regeneration helpers A8 calls.

**Files:**
- Create: `tools/competency_tools/build_anchors.py`
- Create: `tools/tests/fixtures/mini_onet.tsv`, `tools/tests/test_build_anchors.py`

- [ ] **Step 1: Write the fixture**

`tools/tests/fixtures/mini_onet.tsv` (tab-delimited; the leading line is the header — use real TAB characters):
```
Element ID	Element Name	Description
4.A.4.b.4	Establishing and Maintaining Interpersonal Relationships	Developing constructive working relationships.
4.A.2.a.1	Getting Information	Observing, receiving, and obtaining information.
4.A.4.c.1	Coordinating the Work and Activities of Others	Getting members of a group to work together.
```

- [ ] **Step 2: Write the failing test** (unit checks + a `tmp_path` integration test covering the manifest helpers A8 calls)

`tools/tests/test_build_anchors.py`:
```python
import shutil
from pathlib import Path

import yaml

from competency_tools.build_anchors import (
    build_onet_elements, generate, regenerate_matches, render_onet_registry,
    sha256_file, verify_manifest,
)

FIX = Path(__file__).parent / "fixtures"


def test_build_onet_elements_filters_to_used_ids():
    elements = build_onet_elements(
        FIX / "mini_onet.tsv", used_ids={"4.A.4.b.4", "4.A.4.c.1"},
        id_col="Element ID", name_col="Element Name",
    )
    assert elements == {
        "4.A.4.b.4": "Establishing and Maintaining Interpersonal Relationships",
        "4.A.4.c.1": "Coordinating the Work and Activities of Others",
    }  # 4.A.2.a.1 excluded (not used)


def test_render_onet_registry_is_sorted_and_round_trips():
    out = render_onet_registry({"4.A.4.c.1": "Coordinating", "4.A.4.b.4": "Relationships"})
    parsed = yaml.safe_load(out)["elements"]
    assert [e["id"] for e in parsed] == ["4.A.4.b.4", "4.A.4.c.1"]  # sorted by id
    assert parsed[0]["title"] == "Relationships"


def test_sha256_file_is_hex():
    h = sha256_file(FIX / "mini_onet.tsv")
    assert len(h) == 64 and all(ch in "0123456789abcdef" for ch in h)


def _make_caps(tmp_path):
    caps = tmp_path / "capabilities"
    (caps / "_sources" / "onet").mkdir(parents=True)
    src = caps / "_sources" / "onet" / "onet.tsv"
    shutil.copy(FIX / "mini_onet.tsv", src)
    (caps / "capability-library.yaml").write_text(
        "status: provisional\n"
        "capabilities:\n"
        "  - id: CAP-x\n    state: active\n    name: X\n    definition: d\n"
        "    anchor: { sfia9: [], onet: ['4.A.4.b.4'], status: anchored, note: n }\n"
        "    seeded_by:\n"
        "      - { role: coo, competency: C-09, name: A }\n"
        "      - { role: ciso, competency: C-13, name: B }\n",
        encoding="utf-8",
    )
    manifest = {"sources": [{
        "id": "onet", "source_url": "u", "version": "1", "accessed": "2026-05-30",
        "raw": "_sources/onet/onet.tsv", "sha256": sha256_file(src),
        "generated": "anchors-onet.yaml", "id_col": "Element ID", "name_col": "Element Name",
    }]}
    (caps / "anchors-manifest.yaml").write_text(yaml.safe_dump(manifest), encoding="utf-8")
    return caps, src


def test_generate_and_provenance_helpers(tmp_path):
    caps, src = _make_caps(tmp_path)
    out = generate(caps)
    assert out is not None and out.name == "anchors-onet.yaml"
    assert yaml.safe_load(out.read_text())["elements"] == [
        {"id": "4.A.4.b.4", "title": "Establishing and Maintaining Interpersonal Relationships"}
    ]
    assert verify_manifest(caps) == []
    assert regenerate_matches(caps) == []
    # regeneration drift is caught
    out.write_text("elements: []\n", encoding="utf-8")
    assert regenerate_matches(caps) != []
    # checksum mismatch is caught
    src.write_text(src.read_text() + "9.9.9\tExtra\tx\n", encoding="utf-8")
    assert verify_manifest(caps) != []
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_build_anchors.py -v`
Expected: FAIL — `ModuleNotFoundError`.

- [ ] **Step 4: Implement `build_anchors.py`**

`tools/competency_tools/build_anchors.py`:
```python
from __future__ import annotations

import csv
import hashlib
from pathlib import Path

import yaml

from .capabilities import AnchorManifestSource, CapabilityLibrary, load_anchor_manifest, load_library


def sha256_file(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def build_onet_elements(export_path: Path, used_ids: set[str], id_col: str, name_col: str) -> dict[str, str]:
    elements: dict[str, str] = {}
    with Path(export_path).open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            eid = (row.get(id_col) or "").strip()
            if eid and eid in used_ids:
                elements[eid] = (row.get(name_col) or "").strip()
    return elements


def render_onet_registry(elements: dict[str, str]) -> str:
    items = [{"id": eid, "title": elements[eid]} for eid in sorted(elements)]
    # default_flow_style=False pinned so committed bytes == regenerated bytes (A8 regenerate_matches)
    return yaml.safe_dump({"elements": items}, sort_keys=False, allow_unicode=True, default_flow_style=False)


def used_onet_ids(library: CapabilityLibrary) -> set[str]:
    ids: set[str] = set()
    for cap in library.active:
        ids.update(cap.anchor.onet)
    return ids


def _onet_source(manifest: list[AnchorManifestSource]) -> AnchorManifestSource | None:
    return next((s for s in manifest if s.id == "onet"), None)


def generate(capabilities_dir: Path) -> Path | None:
    """Regenerate anchors-onet.yaml from the pinned export. Returns the written path, or None
    if there is no O*NET manifest source (no O*NET anchors used)."""
    manifest = load_anchor_manifest(capabilities_dir / "anchors-manifest.yaml")
    src = _onet_source(manifest)
    if src is None:
        return None
    library = load_library(capabilities_dir / "capability-library.yaml")
    export = capabilities_dir / src.raw
    elements = build_onet_elements(export, used_onet_ids(library), src.id_col, src.name_col)
    out = capabilities_dir / src.generated
    out.write_text(render_onet_registry(elements), encoding="utf-8")
    return out


def verify_manifest(capabilities_dir: Path) -> list[str]:
    """Each manifest source's pinned export bytes match its recorded sha256."""
    failures: list[str] = []
    for src in load_anchor_manifest(capabilities_dir / "anchors-manifest.yaml"):
        export = capabilities_dir / src.raw
        if not export.exists():
            failures.append(f"manifest source {src.id}: pinned export {src.raw} missing")
            continue
        actual = sha256_file(export)
        if actual != src.sha256:
            failures.append(f"manifest source {src.id}: sha256 mismatch ({actual} != {src.sha256})")
    return failures


def regenerate_matches(capabilities_dir: Path) -> list[str]:
    """Re-generate each registry in-memory and diff against the committed bytes."""
    failures: list[str] = []
    manifest = load_anchor_manifest(capabilities_dir / "anchors-manifest.yaml")
    src = _onet_source(manifest)
    if src is None:
        return failures
    library = load_library(capabilities_dir / "capability-library.yaml")
    export = capabilities_dir / src.raw
    if not export.exists():
        return [f"manifest source onet: pinned export {src.raw} missing"]
    expected = render_onet_registry(build_onet_elements(export, used_onet_ids(library), src.id_col, src.name_col))
    committed_path = capabilities_dir / src.generated
    committed = committed_path.read_text(encoding="utf-8") if committed_path.exists() else ""
    if committed != expected:
        failures.append(f"{src.generated} does not match regeneration from {src.raw}")
    return failures
```

- [ ] **Step 5: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_build_anchors.py -v && ruff check .`
Expected: PASS (the `tmp_path` test computes its own checksums, so nothing to fill in by hand); ruff clean.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/build_anchors.py tools/tests/test_build_anchors.py tools/tests/fixtures/mini_onet.tsv
git commit -m "Add deterministic O*NET registry generator and provenance helpers"
```

---

## Task 4: SFIA TTL parser + local verify (`verify_anchors.py`)

License-gated; never run in CI. Parses the gitignored SFIA TTL, extracts the authoritative skill-code set (exact `sfia:Skill` subjects under the `skills:` prefix — excludes `sfia:SkillLevel` and attributes), and checks the attestation + library codes against it.

**Files:**
- Create: `tools/competency_tools/verify_anchors.py`
- Create: `tools/tests/fixtures/mini_sfia.ttl`, `tools/tests/fixtures/mini_attestation.yaml`, `tools/tests/test_verify_anchors.py`

- [ ] **Step 1: Write the fixtures**

`tools/tests/fixtures/mini_sfia.ttl` (synthetic — NOT real SFIA content; includes a SkillLevel and an attribute decoy that must be excluded):
```turtle
@prefix sfia: <https://rdf.sfia-online.org/9/ontology/> .
@prefix skills: <https://rdf.sfia-online.org/9/skills/> .
@prefix skilllevels: <https://rdf.sfia-online.org/9/skilllevels/> .
@prefix attributes: <https://rdf.sfia-online.org/9/attributes/> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .

skills:ITSP a sfia:Skill ;
    skos:notation "ITSP" .

skills:ARCH a sfia:Skill ;
    skos:notation "ARCH" .

skilllevels:ARCH-3 a sfia:SkillLevel ;
    skos:notation "ARCH-3" .

attributes:ADAP a sfia:Attribute ;
    skos:notation "ADAP" .
```

`tools/tests/fixtures/mini_attestation.yaml`:
```yaml
sfia:
  version: "9"
  export: mini_sfia.ttl
  export_sha256: ""
  verified_on: 2026-05-30
  verified_by: test
  skill_codes: [ITSP, ARCH]
```

- [ ] **Step 2: Write the failing test**

`tools/tests/test_verify_anchors.py`:
```python
from pathlib import Path

from competency_tools.capabilities import load_attestation
from competency_tools.verify_anchors import parse_sfia_skill_codes

FIX = Path(__file__).parent / "fixtures"


def test_parse_extracts_only_skill_subjects():
    codes = parse_sfia_skill_codes((FIX / "mini_sfia.ttl").read_text(encoding="utf-8"))
    assert codes == {"ITSP", "ARCH"}   # SkillLevel ARCH-3 and attribute ADAP excluded


def test_load_attestation_parses_codes_as_set():
    att = load_attestation(FIX / "mini_attestation.yaml")
    assert att.skill_codes == {"ITSP", "ARCH"} and att.version == "9"
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_verify_anchors.py -v`
Expected: FAIL — `ModuleNotFoundError`.

- [ ] **Step 4: Implement `verify_anchors.py`**

`tools/competency_tools/verify_anchors.py`:
```python
from __future__ import annotations

import argparse
import datetime as _dt
import os
import re
import sys
from pathlib import Path

import yaml

from .build_anchors import sha256_file
from .capabilities import load_attestation, load_library

# Exact skill subjects only: `skills:CODE a sfia:Skill` on one line. Excludes sfia:SkillLevel
# (skilllevels: prefix) and behavioural-factor attributes (attributes: prefix).
_SKILL = re.compile(r"(?m)^skills:([A-Za-z0-9]+)\s+a\s+sfia:Skill\s*[;.]")


def parse_sfia_skill_codes(ttl_text: str) -> set[str]:
    return set(_SKILL.findall(ttl_text))


def _default_export(capabilities_dir: Path) -> Path | None:
    env = os.environ.get("SFIA_EXPORT")
    if env:
        return Path(env)
    licensed = capabilities_dir / "_sfia-licensed"
    ttls = sorted(licensed.glob("*.ttl"))
    return ttls[0] if ttls else None


def verify(capabilities_dir: Path, export_path: Path) -> tuple[list[str], set[str]]:
    """Returns (failures, authoritative_codes). Checks attestation sha256 + that every
    attestation skill_code and every library SFIA anchor code exists in the export."""
    failures: list[str] = []
    codes = parse_sfia_skill_codes(Path(export_path).read_text(encoding="utf-8"))
    att = load_attestation(capabilities_dir / "anchors-attestation.yaml")
    actual_sha = sha256_file(export_path)
    if att.export_sha256 and att.export_sha256 != actual_sha:
        failures.append(f"attestation export_sha256 != export ({att.export_sha256} != {actual_sha})")
    for code in sorted(att.skill_codes):
        if code not in codes:
            failures.append(f"attestation skill_code {code} not found in SFIA export")
    library = load_library(capabilities_dir / "capability-library.yaml")
    for cap in library.active:
        for code in cap.anchor.sfia9:
            if code not in codes:
                failures.append(f"{cap.id}: SFIA code {code} not found in SFIA export")
    return failures, codes


def refresh_attestation(capabilities_dir: Path, export_path: Path, codes: set[str], verified_by: str) -> None:
    library = load_library(capabilities_dir / "capability-library.yaml")
    used = sorted({c for cap in library.active for c in cap.anchor.sfia9})
    data = {
        "sfia": {
            "version": "9",
            "rdf_namespace": "https://rdf.sfia-online.org/9/",
            "export": Path(export_path).name,
            "export_sha256": sha256_file(export_path),
            "licensed_not_redistributable": True,
            "verified_on": _dt.date.today().isoformat(),
            "verified_by": verified_by,
            "skill_codes": used,
        }
    }
    (capabilities_dir / "anchors-attestation.yaml").write_text(
        yaml.safe_dump(data, sort_keys=False, allow_unicode=True), encoding="utf-8"
    )


def main(argv: list[str] | None = None) -> int:
    repo = Path(__file__).resolve().parents[2]
    caps = repo / "capabilities"
    parser = argparse.ArgumentParser(prog="verify-anchors")
    parser.add_argument("--sfia-export", default=None)
    parser.add_argument("--refresh", action="store_true", help="rewrite the attestation from the export")
    parser.add_argument("--verified-by", default=os.environ.get("USER", ""))
    args = parser.parse_args(argv)

    export = Path(args.sfia_export) if args.sfia_export else _default_export(caps)
    if not export or not export.exists():
        print("verify-anchors: no SFIA export found (set --sfia-export or $SFIA_EXPORT, "
              "or place the licensed TTL in capabilities/_sfia-licensed/)", file=sys.stderr)
        return 2
    failures, codes = verify(caps, export)
    if args.refresh and not failures:
        refresh_attestation(caps, export, codes, args.verified_by)
        print(f"verify-anchors: refreshed attestation from {export.name} ({len(codes)} SFIA skills)")
        return 0
    if failures:
        print("VERIFY-ANCHORS FAIL:\n  - " + "\n  - ".join(failures), file=sys.stderr)
        return 1
    print(f"VERIFY-ANCHORS PASS: {len(codes)} SFIA skills in export; all anchors + attestation codes present")
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 5: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_verify_anchors.py -v && ruff check .`
Expected: PASS (`{"ITSP","ARCH"}`); ruff clean.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/verify_anchors.py tools/tests/test_verify_anchors.py tools/tests/fixtures/mini_sfia.ttl tools/tests/fixtures/mini_attestation.yaml
git commit -m "Add SFIA TTL parser and license-gated verify-anchors"
```

---

## Task 5: Validator — Tier-A in-library checks A1/A2/A4/A5/A6 + `ValidationResult`

The checks that read only the library + the cio `maps_to`. (A3/A7/A8/A9 land in Task 6; Tier B in Task 7.)

**Files:**
- Modify: `tools/competency_tools/capabilities.py` (append the validator)
- Create: `tools/tests/fixtures/mini_role_maps.yaml`, `tools/tests/test_validate_tier_a_inlib.py`

- [ ] **Step 1: Write the fixture** (a minimal cio maps_to, reused by later tasks)

`tools/tests/fixtures/mini_role_maps.yaml`:
```yaml
cio:
  C-01: [CAP-strategy-translation]
  C-02: [CAP-strategy-translation, CAP-ops-risk]
  C-03: [CAP-strategy-translation]
  C-04: [CAP-strategy-translation]
  C-05: [CAP-ops-risk]
  C-06: [CAP-ops-risk]
```

- [ ] **Step 2: Write the failing test**

`tools/tests/test_validate_tier_a_inlib.py`:
```python
from pathlib import Path

import yaml

from competency_tools.capabilities import load_library
from competency_tools.capabilities import _tier_a_inlib  # internal helper under test

FIX = Path(__file__).parent / "fixtures"


def _maps():
    return yaml.safe_load((FIX / "mini_role_maps.yaml").read_text())


def test_clean_library_only_trips_count_and_cio_size():
    # the 2-capability fixture cannot satisfy A2 ([30,60]) or A5 (cio >=5 distinct);
    # every OTHER in-library check must be clean.
    lib = load_library(FIX / "mini_library.yaml")
    residual = [f for f in _tier_a_inlib(lib, _maps()) if not f.startswith(("A2", "A5"))]
    assert residual == [], residual


def test_one_role_seed_fails_a1():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].seeded_by = lib.capabilities[0].seeded_by[:1]  # only cio
    fails = _tier_a_inlib(lib, _maps())
    assert any("A1" in f for f in fails)


def test_count_out_of_band_fails_a2():
    lib = load_library(FIX / "mini_library.yaml")  # only 2 active -> below 30
    assert any("A2" in f for f in _tier_a_inlib(lib, _maps()))


def test_verbatim_rename_fails_a4():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].name = "Enterprise Technology Strategy and Roadmapping"  # == a seed name
    assert any("A4" in f for f in _tier_a_inlib(lib, _maps()))


def test_cio_under_5_fails_a5():
    lib = load_library(FIX / "mini_library.yaml")
    maps = {"cio": {"C-01": ["CAP-strategy-translation"]}}  # 1 distinct
    assert any("A5" in f for f in _tier_a_inlib(lib, maps))


def test_dangling_maps_to_fails_a5():
    lib = load_library(FIX / "mini_library.yaml")
    maps = _maps()
    maps["cio"]["C-01"] = ["CAP-does-not-exist"]
    assert any("A5" in f for f in _tier_a_inlib(lib, maps))


def test_bad_supersede_fails_a6():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].state = "superseded"  # no superseded_by, no migration
    assert any("A6" in f for f in _tier_a_inlib(lib, _maps()))
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_validate_tier_a_inlib.py -v`
Expected: FAIL — `ImportError: cannot import name '_tier_a_inlib'`.

- [ ] **Step 4: Append the validator helpers + `_tier_a_inlib` to `capabilities.py`**

Append to `tools/competency_tools/capabilities.py`:
```python
import re as _re

_CAP_ID = _re.compile(r"^CAP-[a-z0-9-]+$")
_COUNT_MIN, _COUNT_MAX = 30, 60


def _norm(s: str) -> str:
    """Normalize a name for A4: lowercase, collapse whitespace, drop non-alphanumerics."""
    return _re.sub(r"[^a-z0-9 ]+", "", s.lower()).strip()


def _tier_a_inlib(library: CapabilityLibrary, role_maps: dict[str, dict[str, list[str]]]) -> list[str]:
    fails: list[str] = []
    active = library.active
    by_id = library.by_id

    # A1: every active capability seeded by >=2 distinct roles
    for cap in active:
        roles = {s.role for s in cap.seeded_by}
        if len(roles) < 2:
            fails.append(f"A1 {cap.id}: seeded by {len(roles)} distinct role(s), need >=2")

    # A2: total active in [30, 60]
    if not (_COUNT_MIN <= len(active) <= _COUNT_MAX):
        fails.append(f"A2: {len(active)} active capabilities, need [{_COUNT_MIN}, {_COUNT_MAX}]")

    # A4: no 1:1 rename (name != any single seed's name, normalized)
    for cap in active:
        if any(_norm(cap.name) == _norm(s.name) for s in cap.seeded_by):
            fails.append(f"A4 {cap.id}: name is a verbatim rename of a single seed competency")

    # A5: cio maps_to: targets active, >=5 distinct, every cio competency maps to >=1
    cio = role_maps.get("cio", {})
    cio_targets: set[str] = set()
    for c_id, targets in cio.items():
        if not targets:
            fails.append(f"A5 cio {c_id}: maps to no capability (need >=1)")
        for t in targets:
            cap = by_id.get(t)
            if cap is None or cap.state != "active":
                fails.append(f"A5 cio {c_id}: maps_to {t} does not resolve to an active capability")
            else:
                cio_targets.add(t)
    if len(cio_targets) < 5:
        fails.append(f"A5 cio: maps to {len(cio_targets)} distinct active capabilities, need >=5")

    # A6: id format + uniqueness; superseded integrity; no dangling superseded_by
    seen: set[str] = set()
    migrated = {m.superseded for m in library.migrations}
    for cap in library.capabilities:
        if not _CAP_ID.match(cap.id):
            fails.append(f"A6 {cap.id}: malformed CAP id")
        if cap.id in seen:
            fails.append(f"A6 {cap.id}: duplicate CAP id")
        seen.add(cap.id)
        if cap.state == "superseded":
            if not cap.superseded_by:
                fails.append(f"A6 {cap.id}: superseded with empty superseded_by")
            if cap.id not in migrated:
                fails.append(f"A6 {cap.id}: superseded but absent from migrations log")
        for ref in cap.superseded_by:
            if ref not in by_id:
                fails.append(f"A6 {cap.id}: superseded_by {ref} does not resolve")
    return fails
```

- [ ] **Step 5: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_validate_tier_a_inlib.py -v && ruff check .`
Expected: all PASS; ruff clean. (The 2-capability fixture can't satisfy A2/A5, which is why `test_clean_library_only_trips_count_and_cio_size` filters those two prefixes; the dedicated A2/A5 tests cover them.)

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/capabilities.py tools/tests/test_validate_tier_a_inlib.py tools/tests/fixtures/mini_role_maps.yaml
git commit -m "Add Tier-A in-library capability checks (A1/A2/A4/A5/A6)"
```

---

## Task 6: Validator — Tier-A external-evidence checks A3/A7/A8/A9

These need the attestation, the O\*NET registry, the manifest + source dir, and the competency-source reader.

**Files:**
- Modify: `tools/competency_tools/capabilities.py` (append `_tier_a_external`)
- Create: `tools/tests/fixtures/mini_onet_registry.yaml`, `tools/tests/test_validate_tier_a_external.py`

- [ ] **Step 1: Write the O\*NET registry fixture** (matches `CAP-ops-risk`'s onet anchor)

`tools/tests/fixtures/mini_onet_registry.yaml`:
```yaml
elements:
  - id: 4.A.4.b.4
    title: Establishing and Maintaining Interpersonal Relationships
```

- [ ] **Step 2: Write the failing test** (a stub `Sources`-like object avoids depending on the real repo here)

`tools/tests/test_validate_tier_a_external.py`:
```python
from dataclasses import dataclass
from pathlib import Path

from competency_tools.capabilities import (
    OnetRegistry, SfiaAttestation, _tier_a_external, load_library, load_onet_registry,
)

FIX = Path(__file__).parent / "fixtures"


@dataclass
class _SC:  # stand-in for SourceCompetency
    role: str
    id: str
    name: str
    definition: str = ""


class _FakeSources:
    """Returns exactly the seeds the mini library cites, so A7/A9 can pass; tweakable per test."""
    def __init__(self, rows):
        self._rows = rows  # {(role, id): name}

    def competency(self, role, c_id):
        name = self._rows.get((role, c_id))
        return _SC(role, c_id, name) if name else None

    def all_competencies(self):
        return [_SC(r, c, n) for (r, c), n in self._rows.items()]


def _sources_covering_library():
    return _FakeSources({
        ("cio", "C-01"): "Enterprise Technology Strategy and Roadmapping",
        ("cto", "C-01"): "Technology Vision, Strategy and Bets",
        ("ciso", "C-13"): "Governance, Risk, Compliance and Regulatory Fluency",
        ("coo", "C-09"): "Operational Risk Management and Internal Control",
    })


def _att():
    return SfiaAttestation(version="9", export="x.ttl", export_sha256="", verified_on="2026-05-30",
                           skill_codes={"ITSP"})


def _onet():
    return load_onet_registry(FIX / "mini_onet_registry.yaml")


def test_clean_external_checks_pass():
    lib = load_library(FIX / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=_sources_covering_library(), attestation=_att(),
                             onet=_onet(), onet_provenance=[])
    assert fails == [], fails


def test_sfia_code_not_in_attestation_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    att = SfiaAttestation("9", "x", "", "2026-05-30", skill_codes=set())  # ITSP missing
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=att, onet=_onet(), onet_provenance=[]))


def test_onet_id_not_in_registry_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=OnetRegistry(), onet_provenance=[]))


def test_anchored_without_codes_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []  # now anchored but no resolved code
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_unverified_without_note_fails_a3():
    lib = load_library(FIX / "mini_library.yaml")
    cap = lib.by_id["CAP-ops-risk"]
    cap.anchor.onet = []
    cap.anchor.status = "unverified"
    cap.anchor.note = ""  # required for unverified
    assert any("A3" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_stale_seed_name_fails_a7():
    lib = load_library(FIX / "mini_library.yaml")
    lib.capabilities[0].seeded_by[0].name = "Totally Different Name"
    assert any("A7" in f for f in _tier_a_external(lib, sources=_sources_covering_library(),
              attestation=_att(), onet=_onet(), onet_provenance=[]))


def test_uncovered_competency_fails_a9():
    lib = load_library(FIX / "mini_library.yaml")
    sources = _sources_covering_library()
    sources._rows[("cpo", "C-06")] = "UX, Design and Product Craft"  # not in any seeded_by
    assert any("A9" in f for f in _tier_a_external(lib, sources=sources, attestation=_att(),
              onet=_onet(), onet_provenance=[]))


def test_onet_provenance_failure_is_a8():
    lib = load_library(FIX / "mini_library.yaml")
    fails = _tier_a_external(lib, sources=_sources_covering_library(), attestation=_att(),
                             onet=_onet(), onet_provenance=["onet: sha256 mismatch"])
    assert any("A8" in f for f in fails)
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_validate_tier_a_external.py -v`
Expected: FAIL — `ImportError: cannot import name '_tier_a_external'`.

- [ ] **Step 4: Append `_tier_a_external` to `capabilities.py`**

```python
def _tier_a_external(library, *, sources, attestation, onet, onet_provenance):
    """A3 (anchor resolution + status), A7 (seed-source), A8 (onet provenance passthrough +
    attestation well-formedness), A9 (full-corpus coverage). `sources` is a CompetencySources
    (or compatible) object; `onet_provenance` is the list of A8 O*NET failures from build_anchors."""
    fails: list[str] = []
    active = library.active

    # A3: every anchor code resolves to committed evidence; status consistency; notes
    for cap in active:
        resolved = 0
        for code in cap.anchor.sfia9:
            if code in attestation.skill_codes:
                resolved += 1
            else:
                fails.append(f"A3 {cap.id}: SFIA code {code} not in attestation skill_codes")
        for eid in cap.anchor.onet:
            if eid in onet.elements:
                resolved += 1
            else:
                fails.append(f"A3 {cap.id}: O*NET id {eid} not in anchors-onet.yaml")
        if cap.anchor.status == "anchored" and resolved == 0:
            fails.append(f"A3 {cap.id}: status 'anchored' but no resolved anchor code")
        if cap.anchor.status == "unverified":
            if resolved != 0:
                fails.append(f"A3 {cap.id}: status 'unverified' but a resolved code is present")
            if not cap.anchor.note.strip():
                fails.append(f"A3 {cap.id}: status 'unverified' requires a note")
        if cap.anchor.onet and not cap.anchor.note.strip():
            fails.append(f"A3 {cap.id}: O*NET-backed anchor requires a note")
        if cap.anchor.status not in ("anchored", "unverified"):
            fails.append(f"A3 {cap.id}: unknown anchor.status {cap.anchor.status!r}")

    # A7: every seed re-verified against the live source file
    for cap in active:
        for s in cap.seeded_by:
            src = sources.competency(s.role, s.competency)
            if src is None:
                fails.append(f"A7 {cap.id}: seed {s.role}/{s.competency} not found in source")
            elif _norm(src.name) != _norm(s.name):
                fails.append(f"A7 {cap.id}: seed {s.role}/{s.competency} name mismatch "
                             f"({s.name!r} != source {src.name!r})")
        seen = [(s.role, s.competency) for s in cap.seeded_by]
        if len(seen) != len(set(seen)):
            fails.append(f"A7 {cap.id}: duplicate seed in seeded_by")

    # A8: O*NET provenance failures (computed by build_anchors) surface here, tagged
    fails.extend(f"A8 {f}" for f in onet_provenance)
    if not attestation.version or not attestation.export or not attestation.verified_on:
        fails.append("A8 attestation: missing version/export/verified_on")
    seeded_sfia = {c for cap in active for c in cap.anchor.sfia9}
    outpacing = sorted(seeded_sfia - attestation.skill_codes)
    if outpacing:
        fails.append(f"A8 attestation: SFIA codes anchored but not attested: {outpacing}")

    # A9: every source (role, C-id) appears in some active seeded_by or coverage_exclusions
    seeded = {(s.role, s.competency) for cap in active for s in cap.seeded_by}
    excluded = {(e.role, e.competency) for e in library.coverage_exclusions}
    for src in sources.all_competencies():
        key = (src.role, src.id)
        if key not in seeded and key not in excluded:
            fails.append(f"A9: source competency {src.role}/{src.id} not covered by any capability")
    return fails
```

Note: A3's SFIA-code-in-attestation check and A8's "outpacing" check overlap by design (A3 reports per-capability, A8 reports the aggregate) — both are wanted (per-capability locality + an aggregate gate). The `test_sfia_code_not_in_attestation_fails_a3` asserts an `A3` line is present, which holds.

- [ ] **Step 5: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_validate_tier_a_external.py -v && ruff check .`
Expected: all PASS; ruff clean.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/capabilities.py tools/tests/test_validate_tier_a_external.py tools/tests/fixtures/mini_onet_registry.yaml
git commit -m "Add Tier-A external-evidence checks (A3/A7/A8/A9)"
```

---

## Task 7: Validator — Tier B (B1–B4) + status-aware `validate_capabilities`

**Files:**
- Modify: `tools/competency_tools/capabilities.py` (append `ValidationResult`, `_tier_b`, `validate_capabilities`)
- Create: `tools/tests/test_validate_orchestration.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_validate_orchestration.py`:
```python
from pathlib import Path

import yaml

from competency_tools.capabilities import load_library, validate_capabilities

FIX = Path(__file__).parent / "fixtures"


class _Src:
    def __init__(self, rows):
        self._rows = rows

    def competency(self, role, c_id):
        from types import SimpleNamespace
        n = self._rows.get((role, c_id))
        return SimpleNamespace(role=role, id=c_id, name=n) if n else None

    def all_competencies(self):
        from types import SimpleNamespace
        return [SimpleNamespace(role=r, id=c, name=n) for (r, c), n in self._rows.items()]


def _ctx():
    from competency_tools.capabilities import SfiaAttestation, load_onet_registry
    sources = _Src({
        ("cio", "C-01"): "Enterprise Technology Strategy and Roadmapping",
        ("cto", "C-01"): "Technology Vision, Strategy and Bets",
        ("ciso", "C-13"): "Governance, Risk, Compliance and Regulatory Fluency",
        ("coo", "C-09"): "Operational Risk Management and Internal Control",
    })
    att = SfiaAttestation("9", "x.ttl", "", "2026-05-30", skill_codes={"ITSP"})
    onet = load_onet_registry(FIX / "mini_onet_registry.yaml")
    maps = yaml.safe_load((FIX / "mini_role_maps.yaml").read_text())
    return sources, att, onet, maps


def test_provisional_lists_deferred_tier_b():
    lib = load_library(FIX / "mini_library.yaml")
    sources, att, onet, maps = _ctx()
    res = validate_capabilities(lib, mode="provisional", sources=sources, attestation=att,
                                onet=onet, onet_provenance=[], role_maps=maps)
    # the only Tier-A failures here are A2 (2 caps) / A5 (<5) from the tiny fixture
    assert all(f.startswith(("A2", "A5")) for f in res.tier_a_failures), res.tier_a_failures
    assert res.deferred_tier_b and any("B4" in d for d in res.deferred_tier_b)
    assert res.tier_b_failures == []  # not run in provisional


def test_promote_runs_tier_b_and_blocks_unverified():
    lib = load_library(FIX / "mini_library.yaml")
    lib.by_id["CAP-ops-risk"].anchor.onet = []
    lib.by_id["CAP-ops-risk"].anchor.status = "unverified"
    lib.by_id["CAP-ops-risk"].anchor.note = "no clean anchor yet"
    sources, att, onet, maps = _ctx()
    res = validate_capabilities(lib, mode="promote", sources=sources, attestation=att,
                                onet=onet, onet_provenance=[], role_maps=maps)
    assert any("B4" in f for f in res.tier_b_failures)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_validate_orchestration.py -v`
Expected: FAIL — `ImportError: cannot import name 'validate_capabilities'`.

- [ ] **Step 3: Append `ValidationResult`, `_tier_b`, `validate_capabilities` to `capabilities.py`**

```python
_TIER_B_NAMES = [
    "B1: every non-cio migrated role maps to >=5 capabilities",
    "B2: every active capability reachable from >=2 roles' authored maps_to",
    "B3: migrations map complete (every superseded id has a replacement)",
    "B4: no 'unverified' active capability survives promotion to stable",
]


@dataclass
class ValidationResult:
    tier_a_failures: list[str] = field(default_factory=list)
    tier_b_failures: list[str] = field(default_factory=list)
    deferred_tier_b: list[str] = field(default_factory=list)
    unverified: list[str] = field(default_factory=list)
    exclusions: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.tier_a_failures and not self.tier_b_failures


def _tier_b(library, role_maps):
    fails: list[str] = []
    active = library.active
    # B1: every non-cio role present in role_maps maps to >=5 distinct active capabilities
    by_id = library.by_id
    for role, comp_map in role_maps.items():
        if role == "cio":
            continue
        targets = {t for ts in comp_map.values() for t in ts if by_id.get(t) and by_id[t].state == "active"}
        if len(targets) < 5:
            fails.append(f"B1 {role}: maps to {len(targets)} capabilities, need >=5")
    # B2: every active capability reachable from >=2 roles' authored maps_to
    reach: dict[str, set[str]] = {}
    for role, comp_map in role_maps.items():
        for targets in comp_map.values():
            for t in targets:
                reach.setdefault(t, set()).add(role)
    for cap in active:
        if len(reach.get(cap.id, set())) < 2:
            fails.append(f"B2 {cap.id}: reachable from {len(reach.get(cap.id, set()))} roles' maps_to, need >=2")
    # B3: migrations complete
    for cap in library.capabilities:
        if cap.state == "superseded" and not any(m.superseded == cap.id and m.replacement
                                                  for m in library.migrations):
            fails.append(f"B3 {cap.id}: superseded but no complete migrations entry")
    # B4: no unverified active capability
    for cap in active:
        if cap.anchor.status != "anchored":
            fails.append(f"B4 {cap.id}: status {cap.anchor.status!r} blocks promotion to stable")
    return fails


def validate_capabilities(library, *, mode="provisional", sources, attestation, onet,
                          onet_provenance, role_maps):
    res = ValidationResult()
    res.tier_a_failures = (_tier_a_inlib(library, role_maps)
                           + _tier_a_external(library, sources=sources, attestation=attestation,
                                              onet=onet, onet_provenance=onet_provenance))
    res.unverified = [f"{c.id}: {c.anchor.note}" for c in library.active
                      if c.anchor.status == "unverified"]
    res.exclusions = [f"{e.role}/{e.competency}: {e.reason}" for e in library.coverage_exclusions]
    if mode == "promote":
        res.tier_b_failures = _tier_b(library, role_maps)
        if library.migrations and not res.tier_b_failures:
            pass  # migrations completeness already covered by B3
    else:
        res.deferred_tier_b = list(_TIER_B_NAMES)
    return res
```

- [ ] **Step 4: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_validate_orchestration.py -v && ruff check .`
Expected: PASS; ruff clean.

- [ ] **Step 5: Run the whole tool suite (nothing regressed)**

Run: `cd tools && python3 -m pytest -q && ruff check .`
Expected: all green.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/capabilities.py tools/tests/test_validate_orchestration.py
git commit -m "Add Tier-B checks and status-aware validate_capabilities"
```

---

## Task 8: CLI wiring + Makefile + README

**Files:**
- Modify: `tools/competency_tools/cli.py`, `Makefile`, `tools/README.md`
- Create: `tools/tests/test_cli_capabilities.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_cli_capabilities.py`:
```python
import subprocess
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]


def _run(*args):
    return subprocess.run(["python3", "-m", "competency_tools.cli", *args],
                          cwd=TOOLS, capture_output=True, text=True)


def test_capabilities_validate_cio_runs_and_lists_tier_b():
    r = _run("capabilities", "validate", "cio")
    # Exit code may be 0 (clean) or 1 (Tier-A gaps during authoring); either way it must
    # name the deferred Tier-B invariants and never crash.
    assert r.returncode in (0, 1), r.stderr
    assert "Tier B" in (r.stdout + r.stderr)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_cli_capabilities.py -v`
Expected: FAIL — the `capabilities` subcommand does not exist (argparse error / non-(0,1) exit).

- [ ] **Step 3: Rewrite `cli.py`** (adds the `capabilities` group; extends `validate`)

`tools/competency_tools/cli.py`:
```python
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .audit import audit_role
from .render import render_role

REPO = Path(__file__).resolve().parents[2]
CAPS = REPO / "capabilities"


def _role_yaml(role: str) -> Path:
    return REPO / f"{role}-framework" / "role.yaml"


def _cio_role_maps() -> dict[str, dict[str, list[str]]]:
    from .models import load_competencies
    comp = load_competencies(REPO / "cio-framework" / "spine" / "competencies.yaml")
    return {"cio": {c.id: list(c.maps_to) for c in comp.competencies}}


def _print_capabilities_result(res, mode: str) -> int:
    from_lines = []
    if res.unverified:
        from_lines.append("UNVERIFIED anchors (surfaced; block promotion):\n  - "
                          + "\n  - ".join(res.unverified))
    if res.exclusions:
        from_lines.append("COVERAGE EXCLUSIONS (surfaced):\n  - " + "\n  - ".join(res.exclusions))
    if res.tier_a_failures:
        print("TIER-A FAIL:\n  - " + "\n  - ".join(res.tier_a_failures))
    if mode == "promote" and res.tier_b_failures:
        print("TIER-B FAIL:\n  - " + "\n  - ".join(res.tier_b_failures))
    if res.deferred_tier_b:
        print("Tier B DEFERRED (not enforced in provisional mode):\n  - "
              + "\n  - ".join(res.deferred_tier_b))
    for block in from_lines:
        print(block)
    if res.ok:
        print(f"CAPABILITIES VALIDATE: PASS ({mode}); Tier B "
              + ("enforced" if mode == "promote" else "deferred"))
        return 0
    return 1


def _capabilities(args) -> int:
    from .build_anchors import generate, regenerate_matches, verify_manifest
    from .capabilities import load_attestation, load_library, load_onet_registry, validate_capabilities
    from .competency_sources import CompetencySources

    if args.action == "build-anchors":
        out = generate(CAPS)
        print(f"build-anchors: wrote {out.name}" if out else "build-anchors: no O*NET source; nothing to do")
        return 0
    if args.action == "verify-anchors":
        from .verify_anchors import main as verify_main
        return verify_main([])
    if args.action == "validate":
        library = load_library(CAPS / "capability-library.yaml")
        attestation = load_attestation(CAPS / "anchors-attestation.yaml")
        onet = load_onet_registry(CAPS / "anchors-onet.yaml")
        onet_prov = verify_manifest(CAPS) + regenerate_matches(CAPS)
        res = validate_capabilities(
            library, mode="promote" if args.promote else "provisional",
            sources=CompetencySources(REPO), attestation=attestation, onet=onet,
            onet_provenance=onet_prov, role_maps=_cio_role_maps(),
        )
        return _print_capabilities_result(res, "promote" if args.promote else "provisional")
    return 2


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="competency")
    sub = parser.add_subparsers(dest="cmd", required=True)
    for name in ("render", "audit", "validate", "assemble"):
        sp = sub.add_parser(name)
        sp.add_argument("role")
    cap = sub.add_parser("capabilities")
    cap.add_argument("action", choices=["validate", "build-anchors", "verify-anchors"])
    cap.add_argument("role", nargs="?", default="cio")
    cap.add_argument("--promote", action="store_true")
    args = parser.parse_args(argv)

    if args.cmd == "capabilities":
        return _capabilities(args)

    role_yaml = _role_yaml(args.role)
    if args.cmd in ("render", "assemble"):
        written = render_role(role_yaml)
        print(f"rendered {len(written)} parts for {args.role}")
        return 0
    if args.cmd == "audit":
        failures = audit_role(role_yaml)
        if failures:
            print("AUDIT FAIL:\n  - " + "\n  - ".join(failures))
            return 1
        print("AUDIT RESULT: PASS")
        return 0
    if args.cmd == "validate":
        from .capabilities import load_library
        from .models import load_competencies, load_kpis

        rc_dir = role_yaml.parent
        kr = load_kpis(rc_dir / "spine" / "kpi-registry.yaml")
        comp = load_competencies(rc_dir / "spine" / "competencies.yaml")
        # maps_to targets must resolve to an active capability; refuse "publishable" on a provisional lib
        lib_path = CAPS / "capability-library.yaml"
        problems: list[str] = []
        if lib_path.exists():
            lib = load_library(lib_path)
            active = {c.id for c in lib.active}
            for c in comp.competencies:
                for t in c.maps_to:
                    if t not in active:
                        problems.append(f"{c.id}: maps_to {t} not an active capability")
            if lib.status != "stable":
                print(f"validate {args.role}: capability library is '{lib.status}' "
                      "-> role is NOT certified publishable/stable")
        if problems:
            print("VALIDATE FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        print(f"validate {args.role}: {len(kr.metrics)} metrics, {len(comp.competencies)} competencies OK")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
```

- [ ] **Step 4: Update `Makefile`** — append a `capabilities` target

`Makefile` (add below `check:`):
```makefile
capabilities:
	cd tools && python3 -m competency_tools.cli capabilities validate $(ROLE)
```

- [ ] **Step 5: Update `tools/README.md`** — append

```markdown
## Capability layer (Plan 1b)

- `python3 -m competency_tools.cli capabilities validate [cio] [--promote]` — status-aware capability
  validation. Provisional (default): enforces Tier A (A1–A9) and lists the deferred Tier-B invariants.
  `--promote`: also enforces Tier B (B1–B4, incl. no unverified anchor) for `provisional -> stable`.
  Reads only committed artifacts; no SFIA license needed.
- `python3 -m competency_tools.cli capabilities build-anchors` — regenerate `anchors-onet.yaml` from the
  pinned public-domain O*NET export under `capabilities/_sources/` (deterministic; A8 checks it).
- `python3 -m competency_tools.cli capabilities verify-anchors` — LICENSE-GATED, run locally only.
  Checks the library's SFIA codes + the attestation against the licensed SFIA export in
  `capabilities/_sfia-licensed/` (gitignored). Use `--refresh` to rewrite the attestation. Never in CI.
- `make capabilities ROLE=cio`.
```

- [ ] **Step 6: Run test + lint**

Run: `cd tools && python3 -m pytest tests/test_cli_capabilities.py -v && ruff check .`
Expected: PASS (exit 0 or 1, "Tier B" present); ruff clean. (The real `capabilities/` files don't exist yet, so `load_library` will raise — guard: this test passes once Task 11 creates them. If running before Task 11, expect the FileNotFound; re-run this step after Task 11. Mark this step complete when it passes post-Task-11.)

- [ ] **Step 7: Commit**

```bash
git add tools/competency_tools/cli.py Makefile tools/README.md tools/tests/test_cli_capabilities.py
git commit -m "Wire capabilities CLI (validate/build-anchors/verify-anchors), Makefile, README"
```

---

## Task 9: Extend audit CAP-\* containment to `_shared/*.md`

Spec §3.8 guard 1 says `audit` fails if a `CAP-` token leaks into `output/` **or** `_shared/*.md`. Plan 1a only scanned `output/`.

**Files:**
- Modify: `tools/competency_tools/audit.py`
- Create: `tools/tests/test_audit_cap_containment.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_audit_cap_containment.py`:
```python
from pathlib import Path

from competency_tools.audit import audit_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"


def test_cap_token_in_shared_is_flagged(tmp_path, monkeypatch):
    # Inject a CAP- token into a temp copy of a _shared file and confirm audit flags it.
    shared = CIO / "_shared"
    target = shared / "_cap_leak_probe.md"
    target.write_text("leak CAP-strategy-translation here\n", encoding="utf-8")
    try:
        failures = audit_role(CIO / "role.yaml")
        assert any("CAP-" in f and "_shared" in f for f in failures)
    finally:
        target.unlink()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_audit_cap_containment.py -v`
Expected: FAIL — audit currently scans only `output/`, so no `_shared` failure is reported.

- [ ] **Step 3: Extend `audit.py`** — replace check 7

In `tools/competency_tools/audit.py`, replace the `# 7. CAP-* containment` block:
```python
    # 7. CAP-* containment (spec §3.8 guard 1): capability IDs must not leak into board docs
    #    OR into the _shared contract views.
    for fn, txt in parts:
        if "CAP-" in txt:
            fail.append(f"{fn}: CAP-* token leaked into rendered output")
    shared = rc.role_dir / "_shared"
    if shared.is_dir():
        for md in sorted(shared.glob("*.md")):
            if "CAP-" in md.read_text(encoding="utf-8"):
                fail.append(f"_shared/{md.name}: CAP-* token leaked into contract view")
```

- [ ] **Step 4: Run test + confirm cio audit still PASS**

Run: `cd tools && python3 -m pytest tests/test_audit_cap_containment.py tests/test_audit.py -v`
Expected: both PASS (the probe is flagged; the real cio `_shared/*.md` has no `CAP-` token, so `test_audit.py` still PASS).

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/audit.py tools/tests/test_audit_cap_containment.py
git commit -m "Extend CAP-* containment audit to _shared contract views"
```

---

## Task 10: Acquire + pin the public-domain O\*NET export

O\*NET DB releases are public domain (US DOL) and redistributable. Commit the relevant reference file(s) so `build-anchors` can regenerate `anchors-onet.yaml` and A8 can checksum + regenerate them.

**Files:**
- Create: `capabilities/_sources/onet/<reference>.txt`, `capabilities/anchors-manifest.yaml`

- [ ] **Step 1: Decide the O\*NET layer + download the reference**

During clustering (Task 11) the ops/leadership capabilities SFIA can't anchor will point at O\*NET **Content Model elements** (Work Activities / Detailed Work Activities / Skills / Knowledge). Download the matching public-domain reference file from the current O\*NET database release at `https://www.onetcenter.org/database.html` (e.g., `Content Model Reference.txt`, and/or `Work Activities.txt` / `Detailed Work Activities.txt`). These are tab-delimited with an Element ID + Element Name column.

```bash
mkdir -p capabilities/_sources/onet
# Download the chosen reference file(s) into capabilities/_sources/onet/ (whole file, as published).
# Record the exact release version (e.g. "O*NET 29.0") and download URL for the manifest.
```

- [ ] **Step 2: Record provenance in `anchors-manifest.yaml`**

`capabilities/anchors-manifest.yaml` (fill in real `version`, `accessed`, `raw` filename, and the `id_col`/`name_col` matching the file's header):
```yaml
sources:
  - id: onet
    source_url: https://www.onetcenter.org/database.html
    version: "O*NET <release>"
    accessed: 2026-05-30
    raw: _sources/onet/Content Model Reference.txt
    sha256: "<fill in step 3>"
    generated: anchors-onet.yaml
    id_col: Element ID
    name_col: Element Name
```

- [ ] **Step 3: Compute + record the checksum**

```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -c "from competency_tools.build_anchors import sha256_file; from pathlib import Path; print(sha256_file(Path('../capabilities/_sources/onet/Content Model Reference.txt')))"
```
Paste the hex into `anchors-manifest.yaml`'s `sha256`. Verify:
```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -c "from competency_tools.build_anchors import verify_manifest; from pathlib import Path; print(verify_manifest(Path('../capabilities')))"
```
Expected: `[]` (checksum matches).

- [ ] **Step 4: Commit**

```bash
git add capabilities/_sources/onet/ capabilities/anchors-manifest.yaml
git commit -m "Pin public-domain O*NET reference export with checksummed manifest"
```

**Fallback (if O\*NET acquisition is blocked at run time):** skip O\*NET anchors entirely — capabilities SFIA can't cover use `anchor.status: unverified` + a `note`. This passes the provisional Tier-A gate (A3 surfaces them loudly) and B4 ensures they must be anchored before any future `stable`. In that case, omit the `onet` manifest source and `anchors-onet.yaml`; A8's O\*NET branch is then vacuous. Record the decision in `_RUN-SUMMARY.md`.

---

## Task 11: Cluster the 70 competencies → `capability-library.yaml` + attestation

The core judgement work. Produce the library, then prove it with `capabilities validate cio`. This task is research + authoring; the validator is the feedback loop. Consider dispatching parallel subagents per domain cluster, but the orchestrator owns the final IDs (parallel agents diverge — same lesson as the contract-first pipeline in CLAUDE.md).

**Files:**
- Create: `capabilities/capability-library.yaml`, `capabilities/anchors-attestation.yaml`, `capabilities/anchors-onet.yaml` (generated)

- [ ] **Step 1: Extract the 70 competencies**

```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -c "
from competency_tools.competency_sources import CompetencySources, ROLES
from pathlib import Path
cs = CompetencySources(Path('..'))
for r in ROLES:
    for c in cs.iter_competencies(r):
        print(f'{c.role}\t{c.id}\t{c.name}')
" > /tmp/competencies.tsv
wc -l /tmp/competencies.tsv   # expect 70
```

- [ ] **Step 2: Cluster bottom-up into ~30–45 capabilities (§3 steps 2–3)**

Group the 70 by affinity into capabilities. Honor the invariants from the start so the validator passes:
- Every capability seeded by ≥2 **distinct roles** (A1).
- Every one of the 70 competencies appears in ≥1 capability's `seeded_by` — role-unique competencies *join* a broader capability's seeds, they do not mint a 1-role capability (A9, §3 step 3). A competency may seed several capabilities.
- Capability `name` is a genuine abstraction, never the verbatim name of a single seed (A4).
- Target 30–45 active capabilities (A2 band is [30, 60]).
- `seeded_by[].name` must be the **exact** source name (A7 re-checks it) — copy names from `/tmp/competencies.tsv`.
- Use immutable `CAP-<kebab-slug>` IDs.

- [ ] **Step 3: Anchor each capability (§3 step 4; integrity rules)**

For each capability, find its SFIA 9 skill code(s) — verify **live** against the licensed export and/or `sfia-online.org`. Record **bare codes** in `anchor.sfia9` (never names). For ops/leadership capabilities SFIA can't cover, anchor to a verified O\*NET element id (`anchor.onet`, with a `note`) — or set `anchor.status: unverified` + `note` if neither fits (A3 surfaces it; B4 blocks future stable). Never invent a code.

- [ ] **Step 4: Write `capabilities/capability-library.yaml`**

Shape (per spec §4; see the `mini_library.yaml` fixture for the exact field layout):
```yaml
status: provisional
capabilities:
  - id: CAP-strategy-translation
    state: active
    name: Strategy translation and roadmapping
    definition: <one-line role-agnostic abstraction>
    anchor: { sfia9: [<CODE>], onet: null, status: anchored, note: "" }
    seeded_by:
      - { role: cio, competency: C-01, name: Enterprise Technology Strategy and Roadmapping }
      - { role: cto, competency: C-01, name: Technology Vision, Strategy and Bets }
      - { role: cpo, competency: C-01, name: Product Vision and Strategy }
      - { role: coo, competency: C-01, name: Operating Strategy and Execution }
      - { role: ciso, competency: C-01, name: Enterprise Security Strategy and Roadmapping }
  # ... ~30-45 capabilities ...
migrations: []
coverage_exclusions: []   # add {role, competency, reason} ONLY for a competency that genuinely fits nowhere
```

- [ ] **Step 5: Create the SFIA attestation, then run `verify-anchors` against the licensed export**

Seed the attestation, then let `verify-anchors --refresh` fill `skill_codes`/`export_sha256`/`verified_on` from the gitignored licensed TTL:
```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
# minimal seed so the loader works (verify-anchors --refresh overwrites it):
printf 'sfia:\n  version: "9"\n  export: ""\n  export_sha256: ""\n  verified_on: ""\n  skill_codes: []\n' > ../capabilities/anchors-attestation.yaml
python3 -m competency_tools.cli capabilities verify-anchors --refresh
```
Expected: `VERIFY-ANCHORS ... refreshed attestation ... (147 SFIA skills)` — and it FAILS if any library SFIA code is absent from the export (fix the code; never invent one).

- [ ] **Step 6: Generate the O\*NET registry**

```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -m competency_tools.cli capabilities build-anchors
```
Expected: `build-anchors: wrote anchors-onet.yaml` (or `no O*NET source` if you took the Task-10 fallback). Verify regeneration is stable:
```bash
python3 -c "from competency_tools.build_anchors import regenerate_matches; from pathlib import Path; print(regenerate_matches(Path('../capabilities')))"
```
Expected: `[]`.

- [ ] **Step 7: Commit**

```bash
git add capabilities/capability-library.yaml capabilities/anchors-attestation.yaml capabilities/anchors-onet.yaml
git commit -m "Cluster five roles into provisional capability library; SFIA attestation + O*NET registry"
```

---

## Task 12: Author cio `maps_to`

**Files:**
- Modify: `cio-framework/spine/competencies.yaml`

- [ ] **Step 1: Map each cio competency to its capabilities**

For each of cio's 14 competencies, set `maps_to: [CAP-*, ...]` — every target an `active` capability in the library; every competency maps to ≥1; cio maps to ≥5 distinct overall (A5). Use the clustering provenance (cio appears in many capabilities' `seeded_by`) as the guide: a cio competency maps to the capabilities its themes belong to.

Example (edit in place — replace the empty `maps_to: []`):
```yaml
  - id: C-01
    name: Enterprise Technology Strategy and Roadmapping
    domain: A
    definition: Translate enterprise strategy into a coherent, sequenced technology vision, roadmap, and set of bets that are owned with the business, not for it.
    primary_kpi_refs: [M-01, M-08, M-07, M-03]
    weighting: "balanced; tilts TtB for bets and digital strategy."
    provenance: Absorbs candidate #1.
    maps_to: [CAP-strategy-translation, CAP-transformation-innovation]
```

- [ ] **Step 2: Verify spine still loads + no oracle regression yet**

```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -m pytest tests/test_cio_spine.py -v
```
Expected: PASS (adding `maps_to` values populates an existing field; the contiguity/ref tests are unaffected).

- [ ] **Step 3: Commit**

```bash
git add cio-framework/spine/competencies.yaml
git commit -m "Author cio competency maps_to against the capability library"
```

---

## Task 13: Run `capabilities validate cio` → Tier A green, Tier B deferred (gate part 1)

**Files:** none (iterate on `capability-library.yaml` / cio `maps_to` until green)

- [ ] **Step 1: Run the validator**

```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -m competency_tools.cli capabilities validate cio
```
Expected, when done: prints any UNVERIFIED anchors + COVERAGE EXCLUSIONS (surfaced), prints "Tier B DEFERRED" with B1–B4 named, and ends `CAPABILITIES VALIDATE: PASS (provisional)`. Exit 0.

- [ ] **Step 2: Fix every Tier-A failure at its source**

For each `A<n>` line, fix the **library/maps_to**, never the check:
- A1 → a capability has <2 roles: broaden it or merge it.
- A2 → out of [30,60]: merge (if <30) or push role-unique competencies up into shared capabilities (if >60).
- A3 → anchor unresolved / status inconsistent / missing note: fix the code, the status, or add the note; re-run `verify-anchors --refresh` after SFIA code changes and `build-anchors` after O\*NET id changes.
- A4 → rename collision: re-name the capability to a real abstraction.
- A5 → cio maps_to: add mappings; ensure ≥5 distinct and every cio competency maps to ≥1.
- A7 → seed name mismatch: copy the exact source name from `/tmp/competencies.tsv`.
- A8 → attestation/onet provenance: re-run `verify-anchors --refresh` / `build-anchors`; confirm `verify_manifest` + `regenerate_matches` return `[]`.
- A9 → uncovered competency: add it to a capability's `seeded_by`, or (rarely) add a justified `coverage_exclusions` entry.

Re-run Step 1 until PASS.

- [ ] **Step 3: Confirm the deferred Tier-B is listed (never silently passing)**

The output must contain "Tier B DEFERRED" with B1–B4. Confirm `--promote` correctly FAILS now (Tier B can't pass with one role's maps_to):
```bash
python3 -m competency_tools.cli capabilities validate cio --promote ; echo "exit=$?"
```
Expected: TIER-B FAIL (B1/B2 at least), `exit=1` — proving promotion is genuinely gated, not a no-op.

- [ ] **Step 4: Run the CLI test (now that real artifacts exist)**

```bash
cd tools && python3 -m pytest tests/test_cli_capabilities.py -v
```
Expected: PASS. (Complete Task 8 Step 6 now if it was deferred.)

- [ ] **Step 5: Commit any final library/maps_to fixes**

```bash
git add capabilities/ cio-framework/spine/competencies.yaml
git commit -m "Capability library passes Tier A; promotion gated on deferred Tier B"
```

---

## Task 14: No-regression gate

**Files:** none (verification only)

- [ ] **Step 1: cio render oracle still byte-matches**

```bash
cd /home/guardantix/workspace/vaults/competency-framework
python3 -c "from pathlib import Path; from competency_tools.render import render_role; render_role(Path('cio-framework/role.yaml'))"
git --no-pager diff --stat cio-framework/output/
```
Expected: **empty** diff (adding `maps_to` to the spine does not touch render output — render reads `prose/`, not spine competencies).

- [ ] **Step 2: cio audit still PASS (incl. new `_shared` CAP containment)**

```bash
cd tools && python3 -m competency_tools.cli audit cio
```
Expected: `AUDIT RESULT: PASS` (no `CAP-` token in `output/` or `_shared/*.md`).

- [ ] **Step 3: Full suite + ruff green**

```bash
cd tools && python3 -m pytest -q && ruff check .
```
Expected: all tests pass; ruff clean.

- [ ] **Step 4: Legacy oracle still agrees (unchanged from 1a)**

```bash
cd tools && python3 -m pytest tests/test_oracle_diff.py tests/test_oracle_legacy_scripts.py -v
```
Expected: PASS.

- [ ] **Step 5: Commit** (only if Step 1 regenerated identical bytes there is nothing to add; otherwise investigate — do NOT hand-edit output/)

```bash
git status --porcelain   # expect clean (no output/ changes)
```

---

## Task 15: Staleness updates (same branch, per repo rule)

The parent design spec was already reconciled on this branch. Now update the code-describing docs (the commands/dirs exist as of Task 8/11).

**Files:**
- Modify: `CLAUDE.md`, `cio-framework/_scratch/_orchestrator-notes.md`, `cio-framework/output/_RUN-SUMMARY.md`, `tools/README.md` (if not already complete)

- [ ] **Step 1: Update `CLAUDE.md`**

In "The two real commands" / cio section, add: the `capabilities/` corpus dir (`capability-library.yaml`; `anchors-attestation.yaml`; generated `anchors-onet.yaml`; `anchors-manifest.yaml` + `_sources/`; the gitignored `_sfia-licensed/` holding the licensed SFIA export); the `capabilities validate [--promote]` / `build-anchors` / `verify-anchors` commands and `make capabilities`; and the capability-layer summary (provisional library; cio `maps_to` authored; seeds verified against source (A7) + full-corpus coverage (A9); SFIA bare-codes-via-attestation + local `verify-anchors`; O\*NET reproducible registry; CAP-\* containment now also scans `_shared/*.md`).

- [ ] **Step 2: Update `cio-framework/_scratch/_orchestrator-notes.md`**

Add a "Capability layer (2026-05-30, Plan 1b)" note: cio `maps_to` authored against `capabilities/capability-library.yaml` (provisional); `capabilities validate cio` passes Tier A; library binds the personal layer only when promoted to `stable` (Phase 2).

- [ ] **Step 3: Update `cio-framework/output/_RUN-SUMMARY.md`**

Record: capability layer added (cio board-doc bytes unchanged); `verify-anchors` run against SFIA export `<filename>` sha256 `<hex>` on 2026-05-30; the Task-10 O\*NET decision (real registry, or the unverified fallback); any `unverified` capabilities + `coverage_exclusions` (surfaced).

- [ ] **Step 4: Confirm `tools/README.md`** has the capability section (Task 8 Step 5). If not, add it.

- [ ] **Step 5: Verify nothing drifted + commit**

```bash
cd /home/guardantix/workspace/vaults/competency-framework
cd tools && python3 -m pytest -q && ruff check . && cd ..
git --no-pager diff --stat cio-framework/output/cio-framework-part*.md   # expect no diff
git add CLAUDE.md cio-framework/_scratch/_orchestrator-notes.md cio-framework/output/_RUN-SUMMARY.md tools/README.md
git commit -m "Update docs for the capability layer (staleness, same branch)"
```

---

## Task 16: STOP — checkpoint with the user (the Plan-1b gate)

**Files:** none

- [ ] **Step 1: Assemble the gate evidence and STOP**

Per the spec §7 / issue #5 acceptance, present to the user and WAIT for approval before any merge/PR:
- `capabilities/capability-library.yaml`: report the active count (~30–45, in [30,60]), `status: provisional`, and confirm every capability seeded by ≥2 roles, anchored or explicitly `unverified`, no 1:1 rename.
- All 70 competencies covered (A9), every seed source-verified (A7).
- cio `maps_to` authored (≥5 distinct), targets active.
- `capabilities validate cio` → PASS (Tier A) + Tier B listed as DEFERRED; `--promote` → FAIL (gated).
- No regression: `git diff cio-framework/output/` empty; `audit cio` PASS; full pytest + ruff green; legacy oracle PASS.
- The `verify-anchors` run record (SFIA export + sha256 + date) from `_RUN-SUMMARY.md`.

Do not open the PR until the user approves the checkpoint.

---

## Definition of Done

- `capabilities validate cio` — PASS (provisional); Tier B explicitly DEFERRED; `--promote` FAILs (gated).
- `capability-library.yaml` — ~30–45 active capabilities in [30,60], `status: provisional`, every capability ≥2-role-seeded, anchored or explicit `unverified`, no 1:1 rename; all 70 competencies covered (A9).
- cio `maps_to` authored (≥5 distinct, targets active).
- SFIA: only bare codes committed; attestation present + `verify-anchors` run against the licensed (gitignored) export. O\*NET (if used): reproducibly generated, checksum + regeneration clean (A8). No SFIA bytes tracked by git.
- No regression: `git diff cio-framework/output/` empty; `audit cio` PASS (incl. `_shared` CAP containment); full `pytest` + `ruff check` green; legacy oracle PASS.
- Staleness: CLAUDE.md + orchestrator notes + run summary + README updated in-branch; parent spec already reconciled.
- User approved the §7 checkpoint.

**Next:** Phase 2 / issue #9 — migrate cto/cpo/ciso/coo into spine form, author their `maps_to`, run the Tier-B gate (incl. B4) and promote the library `provisional → stable`; native caio authoring.
