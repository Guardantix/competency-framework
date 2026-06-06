# Goal 1: Assess → Match Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a lightweight, single-user "assess yourself → rank the six executive seats" capability on top of the existing 31-capability shared layer, per `docs/superpowers/specs/2026-06-05-goal1-assess-match-design.md`.

**Architecture:** Two public, committed-here data files extend the capability layer (a 1–7 ladder + per-capability signals; a role-demand matrix). A new `tools/competency_tools/fit.py` loads ladder + demand (public) and a private profile, computes a normalized weighted-shortfall ranking, and renders a private report into a **separate** profile repo. A `fit` CLI subcommand group and a `make fit` target expose it. The public scoring model is frozen + versioned before any profile run (D7).

**Tech Stack:** Python 3.11, PyYAML, pytest, ruff. Mirrors the existing `capabilities.py` loader/validator and `cli.py` subparser conventions.

**Two PRs (per spec §7):** PR1 = Phase A (public model + validators, Tasks 1–6). PR2 = Phase B+C (engine + report, Tasks 7–13). Phase D (take the assessment) is manual use of the shipped tool in the separate profile repo — no code, no task here.

---

## File structure

**Created (public, this repo):**
- `capabilities/capability-ladder.yaml` — the 1–7 own-voice ladder + one evidence-signal per active capability.
- `capabilities/role-demand.yaml` — required level per capability per seat, with spine-grounded rationale.
- `tools/competency_tools/fit.py` — loaders, validators (F1–F6), `compute_fit`, `render_report`, `scaffold_profile`, profile-path resolution + write guard. One module, one responsibility: the assess→match engine. Decoupled from `cli.py` (takes plain data in, returns dataclasses/strings out — no I/O of the private repo except the guarded writers).
- `tools/tests/test_fit_model.py`, `test_fit_validate.py`, `test_fit_compute.py`, `test_fit_paths.py`, `test_cli_fit.py` — the test suite.
- `tools/tests/fixtures/mini_ladder.yaml`, `mini_role_demand.yaml`, `mini_profile.yaml` — test fixtures (mirror `mini_library.yaml`).

**Modified:**
- `tools/competency_tools/cli.py` — register the `fit` subparser + `_fit` handler (mirrors `_capabilities`/`_facts`).
- `Makefile` — add the `fit` target.
- Docs (staleness, per spec §7): `docs/handbook/capability-layer.md`, `docs/handbook/tooling.md`, `docs/handbook/data-model.md`, `docs/handbook/index.md`, `CLAUDE.md`.

**The `fit.py` public API (defined in Task 1/7/8/10, referenced throughout — names are fixed here so later tasks stay consistent):**
- `load_ladder(path) -> Ladder` · `load_demand(path) -> DemandMatrix` · `load_profile(path) -> Profile`
- `validate_public(ladder, demand, *, active_caps, role_maps) -> list[str]` (F1–F4, F6)
- `validate_profile(profile, *, active_caps) -> list[str]` (F5)
- `compute_fit(demand, profile, *, include_incomplete=False) -> FitResult`
- `render_report(result, profile, provenance) -> str`
- `scaffold_profile(active_caps, ladder, profile_id, name) -> str`
- `resolve_profile_dir(repo_root, arg, env) -> Path` · `assert_writable(out_path, profile_dir, repo_root) -> None`

---

## PR 1 — Phase A: public model + validators

### Task 1: Ladder + demand loaders and dataclasses

**Files:**
- Create: `tools/competency_tools/fit.py`
- Create: `tools/tests/fixtures/mini_ladder.yaml`
- Create: `tools/tests/fixtures/mini_role_demand.yaml`
- Test: `tools/tests/test_fit_model.py`

- [ ] **Step 1: Write the fixtures**

`tools/tests/fixtures/mini_ladder.yaml`:
```yaml
version: v0-test
ladder:
  - { level: 1, name: L1, descriptor: "Applies on well-scoped tasks with close guidance." }
  - { level: 2, name: L2, descriptor: "Works semi-independently on familiar problems." }
  - { level: 3, name: L3, descriptor: "Owns a team workstream under broad direction." }
  - { level: 4, name: L4, descriptor: "Leads across a function; sets local standards." }
  - { level: 5, name: L5, descriptor: "Accountable at org scale; advises executives." }
  - { level: 6, name: L6, descriptor: "Drives across the enterprise; influences peers." }
  - { level: 7, name: L7, descriptor: "Sets enterprise strategy for the capability." }
signals:
  - { capability: CAP-strategy-translation, signal: "Owned a multi-year roadmap that moved real budget." }
  - { capability: CAP-ops-risk, signal: "Ran a control framework that survived audit." }
```

`tools/tests/fixtures/mini_role_demand.yaml`:
```yaml
version: v0-test
roles:
  - role: cio
    demand:
      - { capability: CAP-strategy-translation, level: 7, rationale: "C-01 headline." }
      - { capability: CAP-ops-risk, level: 5, rationale: "C-06 governance." }
  - role: ciso
    demand:
      - { capability: CAP-ops-risk, level: 7, rationale: "C-13 GRC core." }
      - { capability: CAP-strategy-translation, level: 5, rationale: "C-01 security strategy." }
```

- [ ] **Step 2: Write the failing test**

`tools/tests/test_fit_model.py`:
```python
from pathlib import Path

from competency_tools.fit import load_demand, load_ladder

FIX = Path(__file__).parent / "fixtures"


def test_load_ladder_shapes():
    lad = load_ladder(FIX / "mini_ladder.yaml")
    assert lad.version == "v0-test"
    assert [lvl.level for lvl in lad.levels] == [1, 2, 3, 4, 5, 6, 7]
    assert lad.levels[6].descriptor.startswith("Sets enterprise strategy")
    assert lad.signals["CAP-ops-risk"].startswith("Ran a control framework")


def test_load_demand_shapes():
    dm = load_demand(FIX / "mini_role_demand.yaml")
    assert dm.version == "v0-test"
    assert sorted(dm.by_role) == ["cio", "ciso"]
    cio = dm.by_role["cio"]
    assert cio.by_cap == {"CAP-strategy-translation": 7, "CAP-ops-risk": 5}
    assert cio.entries[0].rationale == "C-01 headline."
```

- [ ] **Step 3: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_fit_model.py -q`
Expected: FAIL with `ModuleNotFoundError: No module named 'competency_tools.fit'`

- [ ] **Step 4: Write the loaders**

`tools/competency_tools/fit.py`:
```python
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


def _load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


@dataclass
class LadderLevel:
    level: int
    name: str
    descriptor: str


@dataclass
class Ladder:
    version: str
    levels: list[LadderLevel]
    signals: dict[str, str]  # capability id -> evidence-signal line


def load_ladder(path: Path) -> Ladder:
    raw = _load(path)
    levels = [LadderLevel(level=int(l["level"]), name=l.get("name", ""), descriptor=l.get("descriptor", ""))
              for l in raw.get("ladder", [])]
    signals = {s["capability"]: s.get("signal", "") for s in raw.get("signals", [])}
    return Ladder(version=str(raw.get("version") or ""), levels=levels, signals=signals)


@dataclass
class DemandEntry:
    capability: str
    level: int
    rationale: str


@dataclass
class RoleDemand:
    role: str
    entries: list[DemandEntry]

    @property
    def by_cap(self) -> dict[str, int]:
        return {e.capability: e.level for e in self.entries}


@dataclass
class DemandMatrix:
    version: str
    roles: list[RoleDemand]

    @property
    def by_role(self) -> dict[str, RoleDemand]:
        return {r.role: r for r in self.roles}


def load_demand(path: Path) -> DemandMatrix:
    raw = _load(path)
    roles = [
        RoleDemand(
            role=r["role"],
            entries=[DemandEntry(capability=e["capability"], level=int(e["level"]),
                                 rationale=e.get("rationale") or "")
                     for e in r.get("demand", [])],
        )
        for r in raw.get("roles", [])
    ]
    return DemandMatrix(version=str(raw.get("version") or ""), roles=roles)
```

- [ ] **Step 5: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_fit_model.py -q`
Expected: PASS (2 passed)

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_model.py tools/tests/fixtures/mini_ladder.yaml tools/tests/fixtures/mini_role_demand.yaml
git commit -m "feat(fit): ladder + role-demand loaders"
```

---

### Task 2: Public validators F1–F4, F6

**Files:**
- Modify: `tools/competency_tools/fit.py` (append)
- Test: `tools/tests/test_fit_validate.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_fit_validate.py`:
```python
from pathlib import Path

from competency_tools.fit import load_demand, load_ladder, validate_public

FIX = Path(__file__).parent / "fixtures"
ACTIVE = {"CAP-strategy-translation", "CAP-ops-risk"}
# role -> set(maps_to union); demand must EQUAL this per role (F3)
ROLE_MAPS = {
    "cio": {"CAP-strategy-translation", "CAP-ops-risk"},
    "ciso": {"CAP-strategy-translation", "CAP-ops-risk"},
}


def _good():
    return load_ladder(FIX / "mini_ladder.yaml"), load_demand(FIX / "mini_role_demand.yaml")


def test_public_clean_passes():
    lad, dm = _good()
    assert validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS) == []


def test_f1_ladder_must_be_1_to_7():
    lad, dm = _good()
    lad.levels = lad.levels[:6]  # drop level 7
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F1" in p for p in probs)


def test_f2_signals_cover_every_active_cap_once():
    lad, dm = _good()
    del lad.signals["CAP-ops-risk"]
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F2" in p and "CAP-ops-risk" in p for p in probs)


def test_f3_demand_must_equal_maps_to_union():
    lad, dm = _good()
    dm.by_role["cio"].entries.pop()  # cio now missing CAP-ops-risk
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F3" in p and "cio" in p and "missing" in p for p in probs)


def test_f3_flags_extra_capability():
    lad, dm = _good()
    dm.by_role["cio"].entries.append(
        type(dm.by_role["cio"].entries[0])(capability="CAP-bogus", level=3, rationale="x"))
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F3" in p and "extra" in p for p in probs)


def test_f4_level_out_of_range_and_role_set():
    lad, dm = _good()
    dm.by_role["cio"].entries[0].level = 9
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F4" in p for p in probs)


def test_f6_rationale_required():
    lad, dm = _good()
    dm.by_role["ciso"].entries[0].rationale = ""
    probs = validate_public(lad, dm, active_caps=ACTIVE, role_maps=ROLE_MAPS)
    assert any("F6" in p for p in probs)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_fit_validate.py -q`
Expected: FAIL with `ImportError: cannot import name 'validate_public'`

- [ ] **Step 3: Append the validator**

Append to `tools/competency_tools/fit.py`:
```python
def validate_public(ladder: Ladder, demand: DemandMatrix, *, active_caps: set[str],
                    role_maps: dict[str, set[str]]) -> list[str]:
    """F1–F4 + F6 (public, CI-safe; no profile needed). `role_maps` maps each migrated role
    to its maps_to UNION — demand must EQUAL it per role (F3)."""
    fails: list[str] = []

    # F1: ladder is exactly levels 1..7, each with a non-empty descriptor.
    levels = sorted(lvl.level for lvl in ladder.levels)
    if levels != list(range(1, 8)):
        fails.append(f"F1 ladder: levels {levels}, need exactly 1..7")
    for lvl in ladder.levels:
        if not lvl.descriptor.strip():
            fails.append(f"F1 ladder: level {lvl.level} has an empty descriptor")

    # F2: signals cover every active capability exactly once.
    sig = set(ladder.signals)
    for cap in sorted(active_caps - sig):
        fails.append(f"F2 signals: missing capability {cap}")
    for cap in sorted(sig - active_caps):
        fails.append(f"F2 signals: capability {cap} not an active library capability")

    # F4 (role set): demand roles must be exactly the migrated roles.
    droles, mroles = set(demand.by_role), set(role_maps)
    for role in sorted(mroles - droles):
        fails.append(f"F4 role-demand: missing role {role}")
    for role in sorted(droles - mroles):
        fails.append(f"F4 role-demand: unknown role {role}")

    for rd in demand.roles:
        seen: set[str] = set()
        for e in rd.entries:
            # F4: level range; no duplicate capability within a seat.
            if not (1 <= e.level <= 7):
                fails.append(f"F4 {rd.role}/{e.capability}: level {e.level} out of 1..7")
            if e.capability in seen:
                fails.append(f"F4 {rd.role}: duplicate capability {e.capability}")
            seen.add(e.capability)
            # F6: rationale present (D7 provenance gate).
            if not e.rationale.strip():
                fails.append(f"F6 {rd.role}/{e.capability}: empty rationale")
        # F3: demand set EQUALS this seat's maps_to union (missing AND extra named).
        want = role_maps.get(rd.role, set())
        for cap in sorted(want - seen):
            fails.append(f"F3 {rd.role}: missing demand for mapped capability {cap}")
        for cap in sorted(seen - want):
            fails.append(f"F3 {rd.role}: extra demand capability {cap} not in maps_to union")
    return fails
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_fit_validate.py -q`
Expected: PASS (7 passed)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_validate.py
git commit -m "feat(fit): public validators F1-F4,F6"
```

---

### Task 3: Wire `fit validate` into the CLI + `make fit-validate`

**Files:**
- Modify: `tools/competency_tools/cli.py` (add `_fit` handler + subparser)
- Modify: `Makefile`
- Test: `tools/tests/test_cli_fit.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_cli_fit.py`:
```python
import subprocess
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1]
LADDER = TOOLS.parent / "capabilities" / "capability-ladder.yaml"


def _run(*args):
    return subprocess.run(["python3", "-m", "competency_tools.cli", *args],
                          cwd=TOOLS, capture_output=True, text=True)


def test_fit_validate_runs_when_model_present():
    if not LADDER.exists():
        import pytest
        pytest.skip("ladder not authored yet (Task 4)")
    r = _run("fit", "validate")
    assert r.returncode in (0, 1), r.stderr
    assert "FIT VALIDATE" in (r.stdout + r.stderr)


def test_fit_validate_missing_model_is_clean_error():
    # When the ladder is absent the CLI must exit 2 with a clear message, not crash.
    if LADDER.exists():
        import pytest
        pytest.skip("ladder present; missing-model path not exercised here")
    r = _run("fit", "validate")
    assert r.returncode == 2
    assert "not found" in (r.stdout + r.stderr)
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_cli_fit.py -q`
Expected: FAIL with `error: argument cmd: invalid choice: 'fit'`

- [ ] **Step 3: Add the `_fit` handler and helpers to `cli.py`**

Add after the `_capabilities` function (around `cli.py:294`):
```python
def _role_maps_union() -> dict[str, set[str]]:
    """Each migrated role -> the UNION of its competencies' maps_to (the demand domain, F3)."""
    return {role: {t for ts in comp_map.values() for t in ts}
            for role, comp_map in _role_maps().items()}


def _fit(args) -> int:
    from .capabilities import load_library
    from .fit import load_demand, load_ladder, validate_public

    ladder_path = CAPS / "capability-ladder.yaml"
    demand_path = CAPS / "role-demand.yaml"
    for p in (ladder_path, demand_path):
        if not p.exists():
            print(f"fit {args.action}: {p} not found — author the Phase-A model first", file=sys.stderr)
            return 2
    lib_path = CAPS / "capability-library.yaml"
    active = {c.id for c in load_library(lib_path).active}
    ladder = load_ladder(ladder_path)
    demand = load_demand(demand_path)

    if args.action == "validate":
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT VALIDATE FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        print(f"FIT VALIDATE: PASS ({len(demand.roles)} roles, {len(active)} capabilities)")
        return 0
    return 2
```

Register the subparser in `main()` (after the `facts` parser, around `cli.py:319`):
```python
ft = sub.add_parser("fit")
ft.add_argument("action", nargs="?", default="run", choices=["run", "init", "validate"])
ft.add_argument("--profile", default=None, help="path to the private profile repo/dir")
ft.add_argument("--name", default=None, help="fit init: display name for the profile")
ft.add_argument("--id", default=None, help="fit init: profile id (safe slug)")
ft.add_argument("--render", action="store_true", help="fit run: also write the report")
ft.add_argument("--include-incomplete", action="store_true",
                help="fit run: fold incomplete seats into the ranking as a labelled rough read")
```

And dispatch (after the `facts` dispatch, around `cli.py:326`):
```python
    if args.cmd == "fit":
        return _fit(args)
```

- [ ] **Step 4: Add the Makefile targets**

In `Makefile`, add `fit` and `fit-validate` to the `.PHONY` line, then append:
```makefile
fit:
	cd tools && python3 -m competency_tools.cli fit run --render
fit-validate:
	cd tools && python3 -m competency_tools.cli fit validate
```

- [ ] **Step 5: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_cli_fit.py -q`
Expected: PASS (1 passed, 1 skipped — the skip flips once Task 4 lands)

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/cli.py Makefile tools/tests/test_cli_fit.py
git commit -m "feat(fit): register fit CLI subcommand + make targets"
```

---

### Task 4: Author `capability-ladder.yaml`

**Files:**
- Create: `capabilities/capability-ladder.yaml`

This is research-authored content gated by F1/F2 (not a code task). The 7-level descriptors are own-voice (SFIA level *numbers* are the only anchor — reproduce no licensed SFIA text, per D2 / the Crosswalk Integrity Protocol). Each active capability gets one evidence-signal line.

- [ ] **Step 1: Write the ladder + one signal per active capability**

Get the active capability ids:
```bash
cd /home/guardantix/workspace/vaults/competency-framework
grep -E '^\s+- id: CAP-' capabilities/capability-library.yaml
```

Create `capabilities/capability-ladder.yaml`:
```yaml
version: v1.0
# Own-voice 1–7 responsibility ladder. The level NUMBERS are the only SFIA anchor; names and
# descriptors are authored here and reproduce no licensed SFIA text (D2 / Crosswalk Integrity).
ladder:
  - { level: 1, name: "Assisted",     descriptor: "Applies the capability on well-scoped tasks with close guidance." }
  - { level: 2, name: "Developing",   descriptor: "Works the capability semi-independently on familiar problems; escalates the unfamiliar." }
  - { level: 3, name: "Independent",  descriptor: "Owns the capability for a team or workstream end-to-end under broad direction." }
  - { level: 4, name: "Leading",      descriptor: "Leads the capability across a function; sets local standards and makes the trade-off calls." }
  - { level: 5, name: "Accountable",  descriptor: "Accountable for the capability at org scale; advises executives and shapes policy." }
  - { level: 6, name: "Shaping",      descriptor: "Drives the capability across the enterprise; influences peers and external direction." }
  - { level: 7, name: "Defining",     descriptor: "Sets enterprise strategy for the capability and defines how it is practised here." }
signals:
  # One entry per active CAP-* in capability-library.yaml. Each: what stronger proficiency
  # looks like / what evidence counts. Example (author the rest the same way):
  - { capability: CAP-strategy-roadmapping, signal: "Owned a multi-year roadmap that survived the board and reallocated real budget." }
  - { capability: CAP-financial-value, signal: "Ran the function's P&L / unit economics and can show value realized against a case." }
  # … continue for every remaining active capability (31 total)
```

- [ ] **Step 2: Verify F1/F2 pass via the CLI**

Run: `cd tools && python3 -m competency_tools.cli fit validate`
Expected: no `F1`/`F2` lines in the output. (`F3`/`F4`/`F6` will still fail until Task 5 — that is expected at this step.) If you see `F2 signals: missing capability CAP-…`, add that signal; if `F2 … not an active library capability`, remove the stray entry.

- [ ] **Step 3: Commit**

```bash
git add capabilities/capability-ladder.yaml
git commit -m "feat(fit): author capability ladder + per-capability signals"
```

---

### Task 5: Author `role-demand.yaml`

**Files:**
- Create: `capabilities/role-demand.yaml`

Research-authored content gated by F3/F4/F6. **Why this is not a hard-coded table in the plan:** D7 requires each level's `rationale` to be spine-grounded (derived from that seat's competency defs/weightings/KPIs), and F3 requires the demand set to *equal* the seat's `maps_to` union. Inventing all ~16–24 levels per seat up front — without working from each role's live spine — would violate the very provenance rule it must satisfy. So: enumerate each seat's exact demanded capabilities mechanically from the spine, then author a level + spine-grounded rationale per entry, with the user confirming (D4). The validator is the completeness gate.

- [ ] **Step 1: Enumerate each seat's demanded capabilities (the F3 domain)**

```bash
cd /home/guardantix/workspace/vaults/competency-framework
for r in cio cto cpo ciso coo caio; do
  echo "== $r =="
  grep -oE 'CAP-[a-z0-9-]+' "$r-framework/spine/competencies.yaml" | sort -u
done
```
Each seat's `demand:` list must contain **exactly** these capability ids (F3 equality).

- [ ] **Step 2: Author the file (level + spine-grounded rationale per entry)**

Create `capabilities/role-demand.yaml`. For each level, read the contributing competency(ies) in `<role>-framework/spine/competencies.yaml` (definition + `weighting`) and the KPIs it owns; set the level and cite that basis in `rationale`. Worked rows for cio (author every remaining row the same way; confirm levels with the user):
```yaml
version: v1.0
# Required capability level per seat. Each seat's demand set EQUALS its maps_to union (F3).
# `rationale` is spine-grounded provenance (D7) — cite the competency/KPI the level derives
# from, never a fit result. Level ∈ 1..7.
roles:
  - role: cio
    demand:
      - { capability: CAP-strategy-roadmapping, level: 7, rationale: "C-01 Enterprise Technology Strategy is the seat's headline competency; TtB-weighted." }
      - { capability: CAP-financial-value, level: 6, rationale: "C-02 IT Financial Management; owns M-01 IT-spend-%; central, below the apex strategy bet." }
      - { capability: CAP-stakeholder-influence, level: 6, rationale: "C-04 Stakeholder Influence and Executive Communication; board-facing." }
      # … one entry for EVERY capability in cio's maps_to union (Step 1), then cto/cpo/ciso/coo/caio
  - role: cto   # … etc.
```

- [ ] **Step 3: Verify the full public model passes**

Run: `cd tools && python3 -m competency_tools.cli fit validate`
Expected: `FIT VALIDATE: PASS (6 roles, 31 capabilities)`. If `F3 … missing/extra`, reconcile the seat's demand list with its `maps_to` union from Step 1; if `F6`, add the rationale; if `F4`, fix the level range/dupes.

- [ ] **Step 4: Run the full suite + lint**

Run: `cd tools && python3 -m pytest -q && ruff check .`
Expected: PASS, no lint errors.

- [ ] **Step 5: Commit**

```bash
git add capabilities/role-demand.yaml
git commit -m "feat(fit): author role-demand matrix (spine-grounded, F3-complete)"
```

---

### Task 6: Phase A docs + PR1 staleness

**Files:**
- Modify: `docs/handbook/capability-layer.md`
- Modify: `CLAUDE.md`

- [ ] **Step 1: Document the ladder + demand in the capability-layer note**

In `docs/handbook/capability-layer.md`, under "The files", add rows for `capability-ladder.yaml` (committed; the 1–7 own-voice ladder + per-capability signals) and `role-demand.yaml` (committed; required level per capability per seat, spine-grounded rationale, F3 = `maps_to` union). Add a short paragraph: these two files are the **pre-registered, versioned scoring model** for Goal-1 assess→match (D7) — frozen before any private profile run — and `fit validate` (F1–F4, F6) gates them.

- [ ] **Step 2: Note the new files + command in CLAUDE.md**

In `CLAUDE.md`, in the regeneration/verification section, add `fit validate` (public model gate) alongside `validate`/`capabilities`/`qa-*`, and note `capabilities/capability-ladder.yaml` + `capabilities/role-demand.yaml` as the assess→match public model.

- [ ] **Step 3: Verify docs build / links are intact**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && grep -n "role-demand" docs/handbook/capability-layer.md CLAUDE.md`
Expected: both files reference it.

- [ ] **Step 4: Commit (PR1 complete)**

```bash
git add docs/handbook/capability-layer.md CLAUDE.md
git commit -m "docs(fit): document Phase-A public scoring model"
```

PR1 is now shippable: the public model + its validator stand alone and are useful (the brief's named-but-missing "role demand as capability requirements/levels").

---

## PR 2 — Phase B+C: engine + report

### Task 7: Profile loader + F5 validation

**Files:**
- Modify: `tools/competency_tools/fit.py` (append)
- Create: `tools/tests/fixtures/mini_profile.yaml`
- Test: `tools/tests/test_fit_model.py` (append), `tools/tests/test_fit_validate.py` (append)

- [ ] **Step 1: Write the fixture**

`tools/tests/fixtures/mini_profile.yaml`:
```yaml
version: v0-test
profile:
  id: tester
  name: Test Person
assessments:
  - { capability: CAP-strategy-translation, level: 6, evidence: "Led roadmap X.", date: 2026-06-05 }
  - { capability: CAP-ops-risk, level: 4, evidence: "Ran controls Y.", date: 2026-06-05 }
```

- [ ] **Step 2: Write the failing tests**

Append to `tools/tests/test_fit_model.py`:
```python
def test_load_profile_shapes():
    from competency_tools.fit import load_profile
    prof = load_profile(FIX / "mini_profile.yaml")
    assert prof.id == "tester" and prof.name == "Test Person"
    assert prof.by_cap["CAP-ops-risk"].level == 4
    assert prof.by_cap["CAP-strategy-translation"].evidence == "Led roadmap X."
```

Append to `tools/tests/test_fit_validate.py`:
```python
def test_f5_clean_profile_passes():
    from competency_tools.fit import load_profile, validate_profile
    prof = load_profile(FIX / "mini_profile.yaml")
    assert validate_profile(prof, active_caps=ACTIVE) == []


def test_f5_rejects_bad_id_duplicate_and_empty_evidence():
    from competency_tools.fit import Assessment, Profile, validate_profile
    prof = Profile(id="../escape", name="x", assessments=[
        Assessment("CAP-ops-risk", 4, "e", "2026-06-05"),
        Assessment("CAP-ops-risk", 5, "", "2026-06-05"),   # duplicate + empty evidence
        Assessment("CAP-nope", 3, "e", "2026-06-05"),       # unknown capability
        Assessment("CAP-strategy-translation", 9, "e", "2026-06-05"),  # level out of range
    ])
    probs = validate_profile(prof, active_caps=ACTIVE)
    assert any("F5" in p and "id" in p for p in probs)
    assert any("F5" in p and "duplicate" in p for p in probs)
    assert any("F5" in p and "evidence" in p for p in probs)
    assert any("F5" in p and "CAP-nope" in p for p in probs)
    assert any("F5" in p and "level" in p for p in probs)
```

- [ ] **Step 3: Run tests to verify they fail**

Run: `cd tools && python3 -m pytest tests/test_fit_model.py tests/test_fit_validate.py -q`
Expected: FAIL with `ImportError` for `load_profile` / `validate_profile`.

- [ ] **Step 4: Append profile model + F5 to `fit.py`**

```python
import re

_SLUG = re.compile(r"^[a-z0-9][a-z0-9-]*$")


@dataclass
class Assessment:
    capability: str
    level: int
    evidence: str
    date: str


@dataclass
class Profile:
    id: str
    name: str
    assessments: list[Assessment]

    @property
    def by_cap(self) -> dict[str, Assessment]:
        return {a.capability: a for a in self.assessments}


def load_profile(path: Path) -> Profile:
    raw = _load(path)
    p = raw.get("profile", {})
    assessments = [
        Assessment(capability=a["capability"], level=int(a["level"]),
                   evidence=a.get("evidence") or "", date=str(a.get("date") or ""))
        for a in raw.get("assessments", [])
    ]
    return Profile(id=str(p.get("id") or ""), name=str(p.get("name") or ""), assessments=assessments)


def validate_profile(profile: Profile, *, active_caps: set[str]) -> list[str]:
    """F5: id slug, capability resolution + uniqueness, level range, evidence present, ISO date."""
    fails: list[str] = []
    if not _SLUG.match(profile.id):
        fails.append(f"F5 profile.id {profile.id!r}: must match ^[a-z0-9][a-z0-9-]*$ (it becomes a filename)")
    seen: set[str] = set()
    for a in profile.assessments:
        if a.capability not in active_caps:
            fails.append(f"F5 {a.capability}: not an active library capability")
        if a.capability in seen:
            fails.append(f"F5 {a.capability}: duplicate assessment")
        seen.add(a.capability)
        if not (1 <= a.level <= 7):
            fails.append(f"F5 {a.capability}: level {a.level} out of 1..7")
        if not a.evidence.strip():
            fails.append(f"F5 {a.capability}: empty evidence (ratings must be evidence-backed)")
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", a.date):
            fails.append(f"F5 {a.capability}: date {a.date!r} not ISO (YYYY-MM-DD)")
    return fails
```

(Move the `import re` to the top of the file with the other imports so ruff's `I` rule is satisfied — add `import re` under `from __future__` and delete the inline one.)

- [ ] **Step 5: Run tests to verify they pass**

Run: `cd tools && python3 -m pytest tests/test_fit_model.py tests/test_fit_validate.py -q && ruff check .`
Expected: PASS, no lint errors.

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_model.py tools/tests/test_fit_validate.py tools/tests/fixtures/mini_profile.yaml
git commit -m "feat(fit): profile loader + F5 validation"
```

---

### Task 8: `compute_fit` — the ranking engine

**Files:**
- Modify: `tools/competency_tools/fit.py` (append)
- Test: `tools/tests/test_fit_compute.py`

- [ ] **Step 1: Write the failing test (hand-worked fixtures)**

`tools/tests/test_fit_compute.py`:
```python
from competency_tools.fit import (
    Assessment,
    DemandEntry,
    DemandMatrix,
    Profile,
    RoleDemand,
    compute_fit,
)


def _demand():
    # broad seat (3 caps) vs narrow seat (2 caps), to exercise size-invariance + divergence
    return DemandMatrix(version="t", roles=[
        RoleDemand("broad", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r")]),
        RoleDemand("narrow", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),
    ])


def _profile(levels):  # levels: dict cap->level
    return Profile(id="t", name="t",
                   assessments=[Assessment(c, lv, "e", "2026-06-05") for c, lv in levels.items()])


def test_surplus_is_discarded_and_full_assessment_is_rankable():
    # 1 level short everywhere on both seats -> identical fit (size-invariant), broad has higher raw.
    res = compute_fit(_demand(), _profile({"A": 5, "B": 5, "C": 5}))
    by = {s.role: s for s in res.ranked}
    assert by["broad"].fit == by["narrow"].fit == 1.0          # (1*6)/6 == 1.0 for both
    assert by["broad"].raw == 18 and by["narrow"].raw == 12     # 3*6 vs 2*6
    over = compute_fit(_demand(), _profile({"A": 7, "B": 7, "C": 7}))   # over-qualified
    assert all(s.fit == 0.0 for s in over.ranked)               # surplus discarded


def test_incomplete_seat_held_out_unless_included():
    # Only A,B assessed -> 'broad' (needs C) is incomplete, 'narrow' is complete.
    res = compute_fit(_demand(), _profile({"A": 5, "B": 5}))
    assert [s.role for s in res.ranked] == ["narrow"]
    assert [s.role for s in res.insufficient] == ["broad"]
    inc = compute_fit(_demand(), _profile({"A": 5, "B": 5}), include_incomplete=True)
    assert {s.role for s in inc.ranked} == {"broad", "narrow"}


def test_no_data_seat_never_scored():
    # narrow's caps unassessed entirely -> no_data, never ranked even with --include-incomplete.
    res = compute_fit(_demand(), _profile({"C": 5}), include_incomplete=True)
    assert [s.role for s in res.no_data] == ["narrow"]
    assert all(s.role != "narrow" for s in res.ranked)


def test_raw_vs_fit_divergence_flagged():
    # Three seats of different breadth, all 1 level short everywhere: identical fit (1.0) but
    # raw differs (6/12/18). fit ties break by role id (broad<narrow<tiny); raw orders
    # tiny<narrow<broad -> the two orderings differ, so divergence must be flagged.
    dm = DemandMatrix(version="t", roles=[
        RoleDemand("broad", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r"), DemandEntry("C", 6, "r")]),
        RoleDemand("narrow", [DemandEntry("A", 6, "r"), DemandEntry("B", 6, "r")]),
        RoleDemand("tiny", [DemandEntry("A", 6, "r")]),
    ])
    prof = _profile({"A": 5, "B": 5, "C": 5})
    res = compute_fit(dm, prof)
    assert all(s.fit == 1.0 for s in res.ranked)          # size-invariant: identical fit
    assert {s.raw for s in res.ranked} == {6, 12, 18}     # raw differs purely by breadth
    assert res.divergent_roles                            # raw/fit ordering differs -> flagged
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_fit_compute.py -q`
Expected: FAIL with `ImportError: cannot import name 'compute_fit'`

- [ ] **Step 3: Append the engine to `fit.py`**

```python
@dataclass
class CapGap:
    capability: str
    required: int
    yours: int | None     # None = unassessed
    gap: int               # max(0, required - yours), 0 if unassessed (excluded from score)


@dataclass
class SeatScore:
    role: str
    demanded: int
    assessed: int
    raw: int               # Σ gap*required over assessed
    fit: float | None      # raw / Σ required over assessed; None if assessed == 0
    coverage: float | None  # met / assessed; None if assessed == 0
    gaps: list[CapGap]

    @property
    def completeness(self) -> float:
        return self.assessed / self.demanded if self.demanded else 0.0

    @property
    def rankable(self) -> bool:
        return self.assessed > 0 and self.completeness == 1.0


@dataclass
class FitResult:
    ranked: list[SeatScore] = field(default_factory=list)       # ordered best→worst
    insufficient: list[SeatScore] = field(default_factory=list)  # assessed>0 but incomplete, held out
    no_data: list[SeatScore] = field(default_factory=list)       # assessed==0
    divergent_roles: set[str] = field(default_factory=set)
    included_incomplete: bool = False


def score_seat(rd: RoleDemand, profile: Profile) -> SeatScore:
    have = profile.by_cap
    gaps: list[CapGap] = []
    raw = 0
    sum_req = 0
    met = 0
    assessed = 0
    for e in rd.entries:
        a = have.get(e.capability)
        yours = a.level if a else None
        if yours is None:
            gaps.append(CapGap(e.capability, e.level, None, 0))
            continue
        assessed += 1
        g = max(0, e.level - yours)
        gaps.append(CapGap(e.capability, e.level, yours, g))
        raw += g * e.level
        sum_req += e.level
        if yours >= e.level:
            met += 1
    fit = (raw / sum_req) if sum_req else None
    coverage = (met / assessed) if assessed else None
    return SeatScore(role=rd.role, demanded=len(rd.entries), assessed=assessed,
                     raw=raw, fit=fit, coverage=coverage, gaps=gaps)


def _positions(scores: list[SeatScore], key) -> dict[str, int]:
    return {s.role: i for i, s in enumerate(sorted(scores, key=key))}


def compute_fit(demand: DemandMatrix, profile: Profile, *, include_incomplete: bool = False) -> FitResult:
    scores = [score_seat(rd, profile) for rd in demand.roles]
    no_data = [s for s in scores if s.assessed == 0]
    scored = [s for s in scores if s.assessed > 0]
    if include_incomplete:
        eligible, deferred = scored, []
    else:
        eligible = [s for s in scored if s.rankable]
        deferred = [s for s in scored if not s.rankable]
    def fit_key(s):   # lower fit, then higher coverage, then role id
        return (s.fit, -s.coverage, s.role)

    def raw_key(s):
        return (s.raw, -s.coverage, s.role)

    ranked = sorted(eligible, key=fit_key)
    pos_fit = _positions(eligible, fit_key)
    pos_raw = _positions(eligible, raw_key)
    divergent = {r for r in pos_fit if pos_fit[r] != pos_raw[r]}
    return FitResult(ranked=ranked, insufficient=deferred, no_data=no_data,
                     divergent_roles=divergent, included_incomplete=include_incomplete)
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_fit_compute.py -q && ruff check .`
Expected: PASS (4 passed), no lint errors.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_compute.py
git commit -m "feat(fit): compute_fit ranking (normalized, surplus-discarded, divergence-flagged)"
```

---

### Task 9: Profile-path resolution + write guard + `scaffold_profile`

**Files:**
- Modify: `tools/competency_tools/fit.py` (append)
- Test: `tools/tests/test_fit_paths.py`

- [ ] **Step 1: Write the failing test**

`tools/tests/test_fit_paths.py`:
```python
import pytest

from competency_tools.fit import Ladder, LadderLevel, assert_writable, resolve_profile_dir, scaffold_profile


def test_resolve_precedence(tmp_path, monkeypatch):
    repo = tmp_path / "repo"
    repo.mkdir()
    # default = sibling ../competency-profile
    assert resolve_profile_dir(repo, None, {}) == (repo.parent / "competency-profile")
    # env overrides default
    assert resolve_profile_dir(repo, None, {"COMPETENCY_PROFILE_DIR": str(tmp_path / "env")}) == (tmp_path / "env")
    # explicit arg overrides env
    assert resolve_profile_dir(repo, str(tmp_path / "arg"), {"COMPETENCY_PROFILE_DIR": str(tmp_path / "env")}) == (tmp_path / "arg")


def test_write_guard_rejects_inside_repo_and_outside_profile_dir(tmp_path):
    repo = tmp_path / "repo"
    pdir = tmp_path / "profile"
    repo.mkdir()
    pdir.mkdir()
    # inside the repo tree -> rejected
    with pytest.raises(ValueError, match="inside the framework repo"):
        assert_writable(repo / "leak.md", pdir, repo)
    # escaping the profile dir -> rejected
    with pytest.raises(ValueError, match="outside the profile directory"):
        assert_writable(tmp_path / "elsewhere.md", pdir, repo)
    # legitimate target under the profile dir -> ok
    assert_writable(pdir / "tester-fit.md", pdir, repo)


def test_scaffold_lists_all_caps_with_signal_comments():
    lad = Ladder(version="v1", levels=[LadderLevel(i, f"L{i}", "d") for i in range(1, 8)],
                 signals={"CAP-a": "signal a", "CAP-b": "signal b"})
    text = scaffold_profile({"CAP-a", "CAP-b"}, lad, "tester", "Test Person")
    assert "id: tester" in text and "name: Test Person" in text
    assert "CAP-a" in text and "signal a" in text  # signal rendered as a guiding comment
    assert text.count("capability:") == 2
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_fit_paths.py -q`
Expected: FAIL with `ImportError` for the path helpers.

- [ ] **Step 3: Append path + scaffold helpers to `fit.py`**

```python
def resolve_profile_dir(repo_root: Path, arg: str | None, env: dict[str, str]) -> Path:
    """--profile  >  $COMPETENCY_PROFILE_DIR  >  default sibling ../competency-profile."""
    if arg:
        return Path(arg).expanduser()
    env_dir = env.get("COMPETENCY_PROFILE_DIR")
    if env_dir:
        return Path(env_dir).expanduser()
    return repo_root.parent / "competency-profile"


def assert_writable(out_path: Path, profile_dir: Path, repo_root: Path) -> None:
    """Belt-and-braces write guard (D6): the resolved path must stay UNDER the profile dir and
    must NOT fall inside the framework repo tree. Raises ValueError otherwise."""
    out = out_path.resolve()
    pdir = profile_dir.resolve()
    repo = repo_root.resolve()
    if out == repo or repo in out.parents:
        raise ValueError(f"refusing to write inside the framework repo: {out}")
    if out != pdir and pdir not in out.parents:
        raise ValueError(f"refusing to write outside the profile directory {pdir}: {out}")


def scaffold_profile(active_caps: set[str], ladder: Ladder, profile_id: str, name: str) -> str:
    lines = [
        "version: v1.0",
        "profile:",
        f"  id: {profile_id}",
        f"  name: {name}",
        "# Rate yourself 1–7 on each capability (see the ladder). Every rating needs evidence.",
        "assessments:",
    ]
    for cap in sorted(active_caps):
        signal = ladder.signals.get(cap, "")
        lines.append(f"  # {cap}: {signal}")
        lines.append(f"  - capability: {cap}")
        lines.append("    level:        # 1..7")
        lines.append('    evidence: ""  # concrete accomplishment — required')
        lines.append("    date: 2026-01-01")
    return "\n".join(lines) + "\n"
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_fit_paths.py -q`
Expected: PASS (3 passed)

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_paths.py
git commit -m "feat(fit): profile-path resolution, write guard, scaffold"
```

---

### Task 10: `render_report` — the three-block report with provenance

**Files:**
- Modify: `tools/competency_tools/fit.py` (append)
- Test: `tools/tests/test_fit_compute.py` (append)

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_fit_compute.py`:
```python
def test_render_report_blocks_and_provenance():
    from competency_tools.fit import render_report
    dm = _demand()
    prof = _profile({"A": 5, "B": 5, "C": 5})
    res = compute_fit(dm, prof)
    md = render_report(res, prof, {"ladder": "abc123", "demand": "def456", "library": "ghi789"})
    assert "# Fit report — Test Person" in md
    assert "abc123" in md and "def456" in md and "ghi789" in md   # provenance pinned
    assert "## Seat ranking" in md
    assert "narrow" in md and "broad" in md
    assert "fit" in md.lower() and "raw" in md.lower()


def test_render_report_marks_insufficient_and_divergence():
    from competency_tools.fit import render_report
    res = compute_fit(_demand(), _profile({"A": 5, "B": 5}))   # broad incomplete
    md = render_report(res, _profile({"A": 5, "B": 5}), {"ladder": "x", "demand": "y", "library": "z"})
    assert "Insufficient data" in md and "broad" in md
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_fit_compute.py -q`
Expected: FAIL with `ImportError: cannot import name 'render_report'`

- [ ] **Step 3: Append the renderer to `fit.py`**

```python
def _fmt(x: float | None) -> str:
    return "—" if x is None else f"{x:.2f}"


def render_report(result: FitResult, profile: Profile, provenance: dict[str, str]) -> str:
    out: list[str] = [f"# Fit report — {profile.name}", ""]
    out.append(f"- Profile: `{profile.id}` · {len(profile.assessments)} capabilities assessed")
    out.append(f"- Scoring model (pinned, D7): ladder `{provenance['ladder']}` · "
               f"demand `{provenance['demand']}` · library `{provenance['library']}`")
    if result.included_incomplete:
        out.append("- ⚠ `--include-incomplete`: incomplete seats are folded in as a rough read.")
    out += ["", "## Seat ranking", "", "| # | Seat | fit (mean gap) | raw (levels to close) | coverage | note |",
            "|---|------|----------------|-----------------------|----------|------|"]
    for i, s in enumerate(result.ranked, 1):
        note = "⚠ raw/fit order diverges" if s.role in result.divergent_roles else ""
        if not s.rankable:
            note = (note + " · incomplete rough read").strip(" ·")
        out.append(f"| {i} | {s.role} | {_fmt(s.fit)} | {s.raw} | {_fmt(s.coverage)} | {note} |")

    if result.insufficient:
        out += ["", "## Insufficient data (held out of ranking)", ""]
        for s in result.insufficient:
            unassessed = s.demanded - s.assessed
            out.append(f"- **{s.role}** — {unassessed} of {s.demanded} demanded capabilities unassessed")
    if result.no_data:
        out += ["", "## No data", ""]
        for s in result.no_data:
            out.append(f"- **{s.role}** — none of its {s.demanded} demanded capabilities assessed")

    out += ["", "## Per-seat gaps (ranked seats)", ""]
    for s in result.ranked:
        out += [f"### {s.role}", "", "| Capability | required | yours | gap |", "|---|---|---|---|"]
        for g in sorted(s.gaps, key=lambda g: (-g.gap, g.capability)):
            yours = "—" if g.yours is None else str(g.yours)
            out.append(f"| {g.capability} | {g.required} | {yours} | {g.gap} |")
        out.append("")
    return "\n".join(out) + "\n"
```

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_fit_compute.py -q && ruff check .`
Expected: PASS, no lint errors.

- [ ] **Step 5: Commit**

```bash
git add tools/competency_tools/fit.py tools/tests/test_fit_compute.py
git commit -m "feat(fit): render_report (ranking, insufficient/no-data, gaps, provenance)"
```

---

### Task 11: Wire `fit init` and `fit run` into the CLI

**Files:**
- Modify: `tools/competency_tools/cli.py` (extend `_fit`)
- Test: `tools/tests/test_cli_fit.py` (append)

- [ ] **Step 1: Write the failing test**

Append to `tools/tests/test_cli_fit.py`:
```python
def test_fit_init_then_run_render(tmp_path, monkeypatch):
    import competency_tools.cli as cli
    from competency_tools.fit import load_demand, load_ladder

    # Build a synthetic public model + library under a monkeypatched REPO so the test is
    # independent of the real (still-being-authored) model.
    repo = tmp_path / "repo"
    caps = repo / "capabilities"
    caps.mkdir(parents=True)
    (caps / "capability-library.yaml").write_text(
        "status: stable\ncapabilities:\n"
        "  - { id: CAP-a, state: active, name: A, definition: d, anchor: {sfia9: [X], status: anchored}, "
        "seeded_by: [{role: cio, competency: C-01, name: n}, {role: ciso, competency: C-01, name: n}] }\n",
        encoding="utf-8")
    (caps / "capability-ladder.yaml").write_text(
        "version: v1\nladder:\n" + "".join(
            f"  - {{level: {i}, name: L{i}, descriptor: d}}\n" for i in range(1, 8))
        + "signals:\n  - { capability: CAP-a, signal: s }\n", encoding="utf-8")
    (caps / "role-demand.yaml").write_text(
        "version: v1\nroles:\n"
        "  - { role: cio, demand: [{capability: CAP-a, level: 6, rationale: r}] }\n"
        "  - { role: ciso, demand: [{capability: CAP-a, level: 7, rationale: r}] }\n", encoding="utf-8")
    monkeypatch.setattr(cli, "REPO", repo)
    monkeypatch.setattr(cli, "CAPS", caps)
    # F3 needs role_maps; stub _role_maps to the synthetic roles' maps_to union.
    monkeypatch.setattr(cli, "_role_maps", lambda: {"cio": {"C-01": ["CAP-a"]}, "ciso": {"C-01": ["CAP-a"]}})

    pdir = tmp_path / "profile"
    assert cli.main(["fit", "init", "--profile", str(pdir), "--id", "tester", "--name", "Test"]) == 0
    prof = pdir / "tester.yaml"
    assert prof.exists()
    # Fill the scaffold in (replace the blank level/evidence).
    prof.write_text(
        "version: v1\nprofile:\n  id: tester\n  name: Test\nassessments:\n"
        "  - { capability: CAP-a, level: 5, evidence: e, date: 2026-06-05 }\n", encoding="utf-8")
    assert cli.main(["fit", "run", "--profile", str(pdir), "--render"]) == 0
    assert (pdir / "tester-fit.md").exists()
```

- [ ] **Step 2: Run test to verify it fails**

Run: `cd tools && python3 -m pytest tests/test_cli_fit.py -q`
Expected: FAIL — `fit init` not implemented (returns 2 or errors).

- [ ] **Step 3: Extend `_fit` in `cli.py`**

Replace the body of `_fit` (from Task 3) with the full version (the `validate` arm is unchanged; `init` and `run` are added):
```python
def _fit(args) -> int:
    import hashlib
    import os

    from .capabilities import load_library
    from .fit import (
        assert_writable,
        compute_fit,
        load_demand,
        load_ladder,
        load_profile,
        render_report,
        resolve_profile_dir,
        scaffold_profile,
        validate_profile,
        validate_public,
    )

    ladder_path = CAPS / "capability-ladder.yaml"
    demand_path = CAPS / "role-demand.yaml"
    lib_path = CAPS / "capability-library.yaml"
    for p in (ladder_path, demand_path, lib_path):
        if not p.exists():
            print(f"fit {args.action}: {p} not found — author the Phase-A model first", file=sys.stderr)
            return 2
    active = {c.id for c in load_library(lib_path).active}
    ladder = load_ladder(ladder_path)
    demand = load_demand(demand_path)

    if args.action == "validate":
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT VALIDATE FAIL:\n  - " + "\n  - ".join(problems))
            return 1
        print(f"FIT VALIDATE: PASS ({len(demand.roles)} roles, {len(active)} capabilities)")
        return 0

    profile_dir = resolve_profile_dir(REPO, args.profile, dict(os.environ))

    if args.action == "init":
        pid = args.id or "self"
        out = profile_dir / f"{pid}.yaml"
        try:
            assert_writable(out, profile_dir, REPO)
        except ValueError as exc:
            print(f"fit init: {exc}", file=sys.stderr)
            return 2
        if out.exists():
            print(f"fit init: {out} already exists — refusing to overwrite", file=sys.stderr)
            return 2
        profile_dir.mkdir(parents=True, exist_ok=True)
        out.write_text(scaffold_profile(active, ladder, pid, args.name or pid), encoding="utf-8")
        print(f"fit init: scaffolded {out}")
        return 0

    if args.action == "run":
        # Public model must be clean before any private run (D7 — no scoring against a broken target).
        problems = validate_public(ladder, demand, active_caps=active, role_maps=_role_maps_union())
        if problems:
            print("FIT RUN ABORTED (public model invalid):\n  - " + "\n  - ".join(problems), file=sys.stderr)
            return 1
        pid = args.id or "self"
        prof_path = profile_dir / f"{pid}.yaml"
        if not prof_path.exists():
            print(f"fit run: no profile at {prof_path} — run `fit init` first", file=sys.stderr)
            return 2
        profile = load_profile(prof_path)
        pp = validate_profile(profile, active_caps=active)
        if pp:
            print("FIT RUN ABORTED (invalid profile):\n  - " + "\n  - ".join(pp), file=sys.stderr)
            return 1
        result = compute_fit(demand, profile, include_incomplete=args.include_incomplete)
        for s in result.ranked:
            print(f"{s.role}: fit={s.fit:.2f} raw={s.raw} coverage={s.coverage:.2f}"
                  + ("  [incomplete]" if not s.rankable else ""))
        for s in result.insufficient:
            print(f"{s.role}: insufficient ({s.demanded - s.assessed}/{s.demanded} unassessed)")
        if args.render:
            def _h(p):
                return hashlib.sha256(p.read_bytes()).hexdigest()[:12]
            prov = {"ladder": _h(ladder_path), "demand": _h(demand_path), "library": _h(lib_path)}
            report = render_report(result, profile, prov)
            report_path = profile_dir / f"{pid}-fit.md"
            try:
                assert_writable(report_path, profile_dir, REPO)
            except ValueError as exc:
                print(f"fit run: {exc}", file=sys.stderr)
                return 2
            report_path.write_text(report, encoding="utf-8")
            print(f"fit run: wrote {report_path}")
        return 0
    return 2
```

(Keep the imports sorted for ruff's `I` rule — alphabetize within the `from .fit import (...)` block.)

- [ ] **Step 4: Run test to verify it passes**

Run: `cd tools && python3 -m pytest tests/test_cli_fit.py -q`
Expected: PASS

- [ ] **Step 5: Run the full suite + lint + audit**

Run: `cd tools && python3 -m pytest -q && ruff check . && python3 -m competency_tools.cli audit cio`
Expected: all PASS (the `fit` work must not regress any existing test or the audit).

- [ ] **Step 6: Commit**

```bash
git add tools/competency_tools/cli.py tools/tests/test_cli_fit.py
git commit -m "feat(fit): fit init + fit run --render/--include-incomplete"
```

---

### Task 12: Smoke-test against the real model + take the assessment path

**Files:** (no source changes — a real end-to-end check that the authored model + engine agree)

- [ ] **Step 1: Validate the real public model**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && make fit-validate`
Expected: `FIT VALIDATE: PASS (6 roles, 31 capabilities)`. If it fails, the fix is in `capabilities/role-demand.yaml` or `capability-ladder.yaml` (Tasks 4–5), not in `fit.py`.

- [ ] **Step 2: Scaffold a throwaway profile to prove `fit init` against the real model**

Run:
```bash
cd /home/guardantix/workspace/vaults/competency-framework/tools
python3 -m competency_tools.cli fit init --profile /tmp/cf-profile-smoke --id smoke --name Smoke
test -f /tmp/cf-profile-smoke/smoke.yaml && echo "scaffold OK (31 capabilities listed)"
```
Expected: the scaffold lists all 31 capabilities with their signal comments. (This is a smoke check; the real profile lives in your separate `competency-profile` repo — Phase D.)

- [ ] **Step 3: Clean up the smoke profile**

Run: `rm -rf /tmp/cf-profile-smoke`

- [ ] **Step 4: No commit** (verification only).

---

### Task 13: Phase B+C docs + PR2 staleness

**Files:**
- Modify: `docs/handbook/tooling.md`
- Modify: `docs/handbook/data-model.md`
- Modify: `docs/handbook/index.md`
- Modify: `docs/handbook/capability-layer.md`

- [ ] **Step 1: Document the `fit` commands in the tooling note**

In `docs/handbook/tooling.md`, add a `fit` section: `fit validate` (public model gate, F1–F4/F6, CI-safe), `fit init [--profile] [--id] [--name]` (scaffold a guided blank profile in the separate repo), `fit run [--profile] [--render] [--include-incomplete]` (rank the six seats; render the report). Note `make fit` ≡ `fit run --render`, `make fit-validate` ≡ `fit validate`, and that the profile dir resolves `--profile` > `$COMPETENCY_PROFILE_DIR` > sibling `../competency-profile`.

- [ ] **Step 2: Document the profile entity + demand in the data-model note**

In `docs/handbook/data-model.md`, add a short "Personal layer (private, separate repo)" subsection: the `profile` entity (`id`, `name`, `assessments[{capability, level, evidence, date}]`) and a pointer to `capabilities/role-demand.yaml`. State plainly: the profile + rendered report live **only** in the separate repo, never committed here.

- [ ] **Step 3: Add an assess→match overview to the capability-layer note + index**

In `docs/handbook/capability-layer.md`, add a short "Assess → match (Goal 1)" section: the public/private line, the normalized weighted-shortfall ranking (`fit_S = Σ(gap×req)/Σ req`), `raw_S` reported alongside, the divergence flag, and the D7 pre-registration rule. Link the spec (`docs/superpowers/specs/2026-06-05-goal1-assess-match-design.md`) and this plan. Add the note to `docs/handbook/index.md`'s list if it indexes sections.

- [ ] **Step 4: Verify links**

Run: `cd /home/guardantix/workspace/vaults/competency-framework && grep -rn "fit run\|role-demand\|assess.*match" docs/handbook/`
Expected: tooling, data-model, capability-layer all reference the new surface.

- [ ] **Step 5: Commit (PR2 complete)**

```bash
git add docs/handbook/tooling.md docs/handbook/data-model.md docs/handbook/index.md docs/handbook/capability-layer.md
git commit -m "docs(fit): document the assess→match engine, report, and profile layer"
```

---

## Self-review notes (author-checked before handoff)

- **Spec coverage:** Ladder + signals (Task 4 / spec §3.1) · role-demand (Task 5 / §3.2) · profile (Task 7 / §3.3) · fit math incl. normalization, surplus-discard, no-imputation, empty-set, determinism, divergence (Task 8 / §4, D5) · F1–F6 (Tasks 2,6,7 / §6) · `fit init`/`run`/`validate` + flags + write guard + report provenance (Tasks 3,9,10,11 / §5, D6, D7) · pre-registration/no-leakage (Tasks 5,6,11 / D7) · two-PR rollout + staleness (Tasks 6,13 / §7). Acceptance criteria 1–9 each map to a task.
- **Phase D** is deliberately not a task — it is manual use of the shipped tool in the separate repo (spec §7).
- **Type consistency:** `Ladder/LadderLevel`, `DemandMatrix/RoleDemand/DemandEntry`, `Profile/Assessment`, `SeatScore/CapGap/FitResult` names are fixed in the File-structure API block and used identically in every task. `validate_public(... role_maps=...)` takes the union form built by `_role_maps_union()`.
