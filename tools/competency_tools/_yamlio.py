"""Shared YAML-IO + null-handling helpers (issue #67).

One home for the two idioms that were copy-pasted across the loaders and had begun to drift:
parsing a YAML file whose root must be a mapping, and dropping explicit YAML nulls so a typed
dataclass default applies instead of None overriding it (which would render the literal "None").
"""
from __future__ import annotations

from pathlib import Path

import yaml


def load_yaml_mapping(path: Path) -> dict:
    """Parse a YAML file whose root must be a mapping. Coerce every non-mapping root to {} so a
    caller's ``raw.get(...)`` / ``raw["k"]`` surfaces a clean validation failure rather than an
    AttributeError/TypeError before any validator runs. A bare ``or {}`` only catches an
    empty/null doc; a YAML root that is a list or scalar (a hand-edit like a file starting
    ``- ...``) is truthy and would slip through, so we test the type instead.
    """
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return raw if isinstance(raw, dict) else {}


def drop_nulls(d: dict) -> dict:
    """Drop explicit YAML nulls so the typed dataclass default applies. Only ``None`` is dropped;
    a legitimate falsy value ("" / [] / 0 / False) is meaningful and stays."""
    return {k: v for k, v in d.items() if v is not None}


def merge_cfg(default: dict, override: dict | None) -> dict:
    """Shallow-merge ``override`` over ``default``, dropping the override's nulls first so an
    explicit ``key: null`` falls back to the default rather than overriding it with None."""
    return {**default, **drop_nulls(override or {})}
