from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from ._yamlio import load_yaml_mapping

from .models import ROLES  # shared six-seat tuple (single source of truth; issue #68)

# Every role carries exactly C-01..C-14 — the locked competency-ID invariant. Named so the parse
# guard reads one constant instead of a bare literal (issue #68).
EXPECTED_COMPETENCIES = 14


@dataclass(frozen=True)
class SourceCompetency:
    role: str
    id: str
    name: str
    definition: str


class CompetencySources:
    def __init__(self, repo_root: Path):
        self.root = Path(repo_root)
        self._cache: dict[str, list[SourceCompetency]] = {}

    def _path(self, role: str) -> Path:
        # Every role's canonical competency source is its spine YAML; the
        # _shared/competencies.md view is rendered from it and never parsed back (#75).
        return self.root / f"{role}-framework" / "spine" / "competencies.yaml"

    def iter_competencies(self, role: str) -> list[SourceCompetency]:
        if role not in ROLES:
            raise ValueError(f"unknown role {role!r}")
        if role in self._cache:
            return self._cache[role]
        raw = load_yaml_mapping(self._path(role))
        # `or ""` not `.get(..., "")`: an explicit `definition: null` in YAML makes
        # the key present with value None, which would violate SourceCompetency's str
        # field; map that (and a missing key) to "".
        rows = [(c["id"], c["name"], c.get("definition") or "") for c in (raw["competencies"] or [])]
        comps = [SourceCompetency(role, cid, name, dfn) for cid, name, dfn in rows]
        if len(comps) != EXPECTED_COMPETENCIES:
            raise ValueError(
                f"{role}: expected {EXPECTED_COMPETENCIES} competencies, parsed {len(comps)}"
            )
        self._cache[role] = comps
        return comps

    def competency(self, role: str, c_id: str) -> SourceCompetency | None:
        return next((c for c in self.iter_competencies(role) if c.id == c_id), None)

    def all_competencies(self) -> list[SourceCompetency]:
        out: list[SourceCompetency] = []
        for role in ROLES:
            out.extend(self.iter_competencies(role))
        return out
