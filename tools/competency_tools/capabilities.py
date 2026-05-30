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
