"""Shared fit/ladder test text builders (issue #87).

The fit-CLI and fit-validate tests rebuilt the same valid 7-level `ladder:` block inline ~8×.
`ladder_levels` is the one copy of that block, and `write_ladder` writes a complete valid ladder
for the integration fixtures. The malformed-input tests in `test_fit_validate.py` still spell
their defect out inline — a builder is the wrong abstraction for text whose whole point is to be
malformed (the same call recorded for `test_audit.py` / `test_config.py`); those tests reuse
`ladder_levels`/`signal_rows` only for the *valid* prefix they layer the defect onto.
"""
from __future__ import annotations

from pathlib import Path

_DEFAULT_LEVELS = range(1, 8)  # the locked 1..7 responsibility ladder (module singleton: ruff B008)


def ladder_levels(levels=_DEFAULT_LEVELS) -> str:
    """The valid `ladder:` level rows (1..7 by default) as YAML text — the block rebuilt across the
    fit tests. Compose with your own `signals:` and any stray rows a malformed-input test injects."""
    return "".join(f"  - {{ level: {i}, name: L{i}, descriptor: d }}\n" for i in levels)


def signal_rows(pairs) -> str:
    """`signals:` rows from (capability, signal_text) pairs. `signal_text` is interpolated verbatim,
    so a test can pass an explicit empty string (`'\"\"'`) distinct from a bare YAML null."""
    return "".join(f"  - {{ capability: {c}, signal: {s} }}\n" for c, s in pairs)


def write_ladder(path: Path, *, levels=_DEFAULT_LEVELS, signals, version: str = "v1") -> Path:
    """Write a complete ladder YAML (version + valid levels + signals) to `path`; return it. For the
    valid-baseline integration fixtures; the malformed-ladder unit tests build their text inline."""
    path.write_text(
        f"version: {version}\nladder:\n{ladder_levels(levels)}signals:\n{signal_rows(signals)}",
        encoding="utf-8",
    )
    return path
