from __future__ import annotations

import re as _re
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
    raw = _load(path)
    if "sfia" not in raw:
        raise ValueError(f"missing top-level 'sfia' key in {path}")
    s = raw["sfia"]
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


_CAP_ID = _re.compile(r"^CAP-[a-z0-9-]+$")
_COUNT_MIN, _COUNT_MAX = 30, 60


def _norm(s: str) -> str:
    """Normalize a name for A4/A7: lowercase, drop punctuation, collapse whitespace.
    Keeps whitespace through the punctuation strip (so "A & B" -> "a b", not "a  b"),
    then collapses any run of whitespace (incl. tabs/newlines) to a single space."""
    cleaned = _re.sub(r"[^a-z0-9\s]+", "", s.lower())
    return _re.sub(r"\s+", " ", cleaned).strip()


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
            fails.append(f"A4 {cap.id}: name is a normalized rename of a single seed competency")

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
