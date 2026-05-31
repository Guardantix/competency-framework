from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


def _load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


@dataclass
class Source:
    key: str
    title: str
    publisher: str
    url: str
    ref_note: str
    confidence: str = ""
    verification_note: str = ""


@dataclass
class SourceGroup:
    name: str
    sources: list[Source]


@dataclass
class Sources:
    access_date: str
    intro: str
    groups: list[SourceGroup]

    def iter_sources(self):
        for g in self.groups:
            yield from g.sources

    def number_map(self) -> dict[str, int]:
        return {src.key: i for i, src in enumerate(self.iter_sources(), start=1)}

    @property
    def by_key(self) -> dict[str, Source]:
        return {src.key: src for src in self.iter_sources()}


def load_sources(path: Path) -> Sources:
    raw = _load(path)
    groups = [
        SourceGroup(
            name=g["name"],
            sources=[Source(**{k: v for k, v in src.items()}) for src in g["sources"]],
        )
        for g in raw["groups"]
    ]
    return Sources(access_date=str(raw["access_date"]), intro=raw["intro"], groups=groups)


@dataclass
class Metric:
    id: str
    name: str
    definition: str
    unit: str
    lead_lag: str
    primary_competency: str
    # Distinctive-phrase regex for the audit's tight phrase->M-id binding check
    # (issue #7). Like `Competency.maps_to`, this is spine metadata the audit
    # consumes and the renderer never emits. Empty = non-distinctive, so skipped.
    binding_phrase: str = ""


@dataclass
class KpiRegistry:
    dora_note: str
    metrics: list[Metric]
    worked_example_suggestions: list[str] = field(default_factory=list)

    @property
    def ids(self) -> list[str]:
        return [m.id for m in self.metrics]


def load_kpis(path: Path) -> KpiRegistry:
    raw = _load(path)
    return KpiRegistry(
        dora_note=raw.get("dora_note", ""),
        metrics=[Metric(**m) for m in raw["metrics"]],
        worked_example_suggestions=raw.get("worked_example_suggestions", []),
    )


@dataclass
class Domain:
    id: str
    name: str
    blurb: str


@dataclass
class Competency:
    id: str
    name: str
    domain: str
    definition: str
    primary_kpi_refs: list[str]
    weighting: str = ""
    provenance: str = ""
    maps_to: list[str] = field(default_factory=list)


@dataclass
class Competencies:
    domains: list[Domain]
    competencies: list[Competency]


def load_competencies(path: Path) -> Competencies:
    raw = _load(path)
    return Competencies(
        domains=[Domain(**d) for d in raw["domains"]],
        competencies=[Competency(**c) for c in raw["competencies"]],
    )
