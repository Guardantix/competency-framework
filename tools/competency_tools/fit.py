from __future__ import annotations

from dataclasses import dataclass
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
    levels = [
        LadderLevel(level=int(lvl["level"]), name=lvl.get("name", ""), descriptor=lvl.get("descriptor", ""))
        for lvl in raw.get("ladder", [])
    ]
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
