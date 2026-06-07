"""Shared test scaffolding (issue #77).

Until now there was no `conftest.py` anywhere under `tools/`, so the minimal-but-complete role
tree, the QA clock-freeze, and the repo/fixtures paths were each re-implemented across ~8 test
files (with drifting `forbidden_dashes` and serialization styles). This is the single source of
truth: `make_role`/`role_dict` build the role tree, `frozen_now` freezes the QA clock, and
`REPO`/`FIXTURES` are the shared paths. Plain helpers are importable (`from tests.conftest import
make_role`); `frozen_now` is a pytest fixture.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]  # repo root (…/competency-framework)
TOOLS = REPO / "tools"                       # the package dir the CLI runs from
FIXTURES = Path(__file__).parent / "fixtures"


def cli_run(*args: str) -> subprocess.CompletedProcess:
    """Run `competency_tools.cli <args>` from the tools dir as a subprocess and return the
    CompletedProcess (stdout/stderr captured as text). Invokes `sys.executable` (the same
    interpreter/venv running the tests) so the child can import the package, rather than a PATH
    `python3` that might resolve elsewhere. The single copy of the subprocess incantation the CLI
    integration tests share — `test_cli_fit.py` and `test_cli_capabilities.py` each re-declared an
    identical `_run` (issue #87)."""
    return subprocess.run([sys.executable, "-m", "competency_tools.cli", *args],
                          cwd=TOOLS, capture_output=True, text=True)


def role_dict(**overrides) -> dict:
    """The minimal role.yaml mapping every tool accepts, as a plain dict. Callers override any
    field (e.g. `source_count=2`, `forbidden_dashes=["—", "–"]`, a custom `parts`/`banners`,
    `kpi_section`); the default carries one part `p.md` keyed by banner `b`, no prose, no sources.
    `forbidden_dashes` defaults to the single em-dash — the value most builders used before they
    drifted to `["―"]`/`["—","–"]`/`[]`; pass it explicitly when a test needs a different set."""
    base = {
        "id": "t", "title": "T", "version": "v1", "date": "2026-05-29",
        "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 0,
        "forbidden_dashes": ["—"],
        "term_rules": [],
        "parts": [{"file": "p.md", "banner_id": "b", "prose": [], "normalize": []}],
        "banners": {"b": "# T\n"},
    }
    base.update(overrides)
    return base


def make_role(root: Path, *, prose: dict[str, str] | None = None,
              spine: dict[str, str | dict] | None = None,
              output: dict[str, str] | None = None, scratch: bool = False,
              **overrides) -> Path:
    """Write a minimal role tree under `root` and return its role.yaml path. The one factory the
    per-file builders wrap (issue #77), so the role shape lives in exactly one place.

    - prose:  {name: text}        -> root/prose/<name>.md   (bare name, no extension)
    - spine:  {filename: str|dict} -> root/spine/<filename>  (a dict value is yaml-dumped)
    - output: {filename: text}    -> root/output/<filename> (a pre-rendered part for audit tests)
    - scratch: create root/_scratch (for qa work-lists/findings)
    - **overrides: merged into the role.yaml mapping (see role_dict)
    """
    root.mkdir(parents=True, exist_ok=True)
    if prose is not None:
        (root / "prose").mkdir(exist_ok=True)
        for name, text in prose.items():
            (root / "prose" / f"{name}.md").write_text(text, encoding="utf-8")
    if spine is not None:
        (root / "spine").mkdir(exist_ok=True)
        for fname, content in spine.items():
            text = content if isinstance(content, str) else yaml.safe_dump(content, sort_keys=False)
            (root / "spine" / fname).write_text(text, encoding="utf-8")
    if output is not None:
        (root / "output").mkdir(exist_ok=True)
        for fname, text in output.items():
            (root / "output" / fname).write_text(text, encoding="utf-8")
    if scratch:
        (root / "_scratch").mkdir(exist_ok=True)
    role_yaml = root / "role.yaml"
    role_yaml.write_text(yaml.safe_dump(role_dict(**overrides), sort_keys=False), encoding="utf-8")
    return role_yaml


@pytest.fixture
def frozen_now(monkeypatch):
    """Freeze qa's clock to 2026-06-02 so the date-window / future-date checks are stable. Patches
    `qa.checks._now` — THIS is the binding validate_run resolves; patching the `qa` façade would
    not take effect (the function moved into the `checks` submodule in the #71 split). The qa
    import is lazy so non-qa tests that merely load this conftest pay nothing."""
    from competency_tools import qa

    monkeypatch.setattr(qa.checks, "_now",
                        lambda: qa.datetime(2026, 6, 2, tzinfo=qa.timezone.utc))
