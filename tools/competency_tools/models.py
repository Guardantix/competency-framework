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
    # Optional in practice: renderers append it only `if src.ref_note`. A default lets a
    # blank `ref_note:` (explicit YAML null) — dropped by load_sources' null filter — and a
    # wholly omitted ref_note both fall back to "" rather than missing a required arg. The
    # four fields above stay genuinely required, so a null on *them* still fails loud.
    ref_note: str = ""
    confidence: str = ""
    verification_note: str = ""
    # Optional explicit citation id, decoupled from list position. coo carries
    # sources whose inline citation number differs from their list position — e.g. a
    # source at list position 30 carries sid=53, so both the inline token and the §14
    # bold-label entry emit "53". When present, ``sid`` is the number emitted in the
    # inline citation token AND exposed to the §14 entry template; the §14 list
    # numeral stays positional. Absent (cio and any position-keyed role) -> the
    # citation number is the 1-based position, exactly as before.
    sid: int | None = None
    # Optional per-source §14 marker, threaded into the entry template as ``{marker}``.
    # cto's committed oracle labels each entry [P] (primary, ~36) or [S] (secondary,
    # ~16) — a per-source datum, not a fixed template literal. Default empty + a
    # template that omits ``{marker}`` (cio/coo) renders byte-identically to before.
    marker: str = ""
    # QA claim gate (issue #31/#33): does a dated/numbered figure whose clause cites this
    # source count as an EXTERNAL claim to re-verify? Three states, read only by qa.py:
    #   True  -> a benchmark/report/regulation that publishes verifiable figures or windows
    #            (IBM breach-cost days, IANS budget %, SEC's "four business days") — fires.
    #   False -> a framework/standard/method cited for its structure, where an adjacent
    #            number is the role's own internal cadence ("Practice drill (30-60 days)
    #            [wcag]") — never fires; the explicit False also silences validate's notice.
    #   None (absent) -> unreviewed; never fires (fail-closed, so qa-fix cannot stamp a tag
    #            onto canonical prose), but validate surfaces it as a "possible missed claim"
    #            so a new benchmark left untagged does not drift silently. Never rendered.
    claim_anchor: bool | None = None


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
        """Map each source key to the number used in its inline citation token.

        That number is the source's explicit ``sid`` when set (the citation id is
        decoupled from list order — see ``Source.sid``), otherwise its 1-based
        position. Roles with no ``sid`` (cio and every position-keyed role) are
        unchanged: key -> position.
        """
        return {
            src.key: (src.sid if src.sid is not None else i)
            for i, src in enumerate(self.iter_sources(), start=1)
        }

    @property
    def by_key(self) -> dict[str, Source]:
        return {src.key: src for src in self.iter_sources()}


def load_sources(path: Path) -> Sources:
    raw = _load(path)
    groups = [
        SourceGroup(
            name=g["name"],
            # Drop explicit YAML nulls so an e.g. `marker: null` falls back to the typed
            # default ("") instead of overriding it with None (which would render the
            # literal "None" via the §14 entry template). Mirrors load_crosswalks.
            sources=[Source(**{k: v for k, v in src.items() if v is not None}) for src in g["sources"]],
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
    # Optional per-metric maturity tag (Established/Emerging/Proxy), authored for roles
    # whose metrics are not yet standardized (caio). Empty default keeps existing
    # registries (no `maturity:`) unchanged; rendered into the kpi-registry view only
    # when at least one metric sets it. validate enforces the enum when present.
    maturity: str = ""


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
        metrics=[Metric(**{k: v for k, v in m.items() if v is not None}) for m in raw["metrics"]],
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
    # Drop explicit YAML nulls so an e.g. `maps_to: null` falls back to the typed default
    # (empty list) instead of overriding it with None — `list(c.maps_to)` at the usage
    # sites would otherwise crash. Mirrors load_crosswalks.
    return Competencies(
        domains=[Domain(**{k: v for k, v in d.items() if v is not None}) for d in raw["domains"]],
        competencies=[
            Competency(**{k: v for k, v in c.items() if v is not None})
            for c in raw["competencies"]
        ],
    )


@dataclass
class CrosswalkCell:
    competency: str
    target: str = ""        # the mapped construct; empty when not mapped
    note: str = ""          # one-line note (Tables A/B/C); unused by note-less Table D
    confidence: str = ""    # High | Medium | Low; empty when not mapped (renders "n/a")
    basis: str = "none"     # public-documented | inferred | none ("no public basis")
    basis_note: str = ""    # trailing tag rationale (inferred cells)
    source_key: str = ""    # source ref carried inside the tag (B/C public-documented)
    tag: str = ""           # literal author-written tag (coo/cpo); overrides the generated builder

    @property
    def mapped(self) -> bool:
        return self.basis != "none"


@dataclass
class CrosswalkTable:
    id: str
    title: str
    target_header: str
    preamble: str
    load_bearing: str
    cells: list[CrosswalkCell]
    note_column: bool = True
    note_header: str = "Note"    # column header for the note column (coo uses "Alignment note" etc.)
    full_coverage: bool = True   # False -> table maps a subset (cpo Table C); validate skips the all-14 check
    postamble: str = ""          # chrome between the table and load_bearing (cpo notes)


@dataclass
class Crosswalks:
    intro: str
    integrity_protocol: str
    closing: str
    tables: list[CrosswalkTable]


def load_crosswalks(path: Path) -> Crosswalks:
    raw = _load(path)
    tables = [
        CrosswalkTable(
            id=t["id"],
            title=t["title"],
            target_header=t["target_header"],
            preamble=t["preamble"],
            load_bearing=t["load_bearing"],
            note_column=t.get("note_column", True),
            note_header=t.get("note_header", "Note"),
            full_coverage=t.get("full_coverage", True),
            postamble=t.get("postamble", ""),
            # Drop explicit YAML nulls so they fall back to the typed default ("")
            # instead of a None overriding it and crashing render/validate.
            cells=[CrosswalkCell(**{k: v for k, v in c.items() if v is not None}) for c in t["cells"]],
        )
        for t in raw["tables"]
    ]
    return Crosswalks(
        intro=raw["intro"],
        integrity_protocol=raw["integrity_protocol"],
        closing=raw["closing"],
        tables=tables,
    )


@dataclass
class Archetype:
    id: str
    name: str
    definition: str = ""
    source_key: str = ""


@dataclass
class Archetypes:
    model_name: str
    intro: str
    archetypes: list[Archetype]


def load_archetypes(path: Path) -> Archetypes:
    raw = _load(path)
    return Archetypes(
        model_name=raw.get("model_name", ""),
        intro=raw.get("intro", ""),
        archetypes=[Archetype(**a) for a in raw["archetypes"]],
    )
