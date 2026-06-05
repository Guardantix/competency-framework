from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import yaml

_SLUG = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$")
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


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
    sig_caps = set(ladder.signals)
    for cap in sorted(active_caps - sig_caps):
        fails.append(f"F2 signals: missing capability {cap}")
    for cap in sorted(sig_caps - active_caps):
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
        # Last-wins on duplicate capabilities; validate_profile (F5) must be run first to reject dupes.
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
    """F5: id slug, capability resolution + uniqueness, level range, evidence present,
    date in YYYY-MM-DD format (calendar validity not checked)."""
    fails: list[str] = []
    if not _SLUG.match(profile.id):
        fails.append(
            f"F5 profile.id {profile.id!r}: must be slug ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$ (becomes a filename)"
        )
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
        if not _ISO_DATE.match(a.date):
            fails.append(f"F5 {a.capability}: date {a.date!r} not ISO (YYYY-MM-DD)")
    return fails
