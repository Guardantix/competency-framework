from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ._yamlio import drop_nulls, load_yaml_mapping

# The six executive seats, in canonical order. SINGLE SOURCE OF TRUTH (issue #68):
# facts.py, competency_sources.py, and cli._role_maps all `from .models import ROLES`.
# Never re-declare the literal — an add/remove-role edits this tuple once and every
# consumer (the facts drift gate AND the CLI capabilities/fit validators) follows.
ROLES = ("cio", "cto", "cpo", "ciso", "coo", "caio")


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
    # Optional per-source access date (ISO YYYY-MM-DD), threaded into the §14 entry
    # template as ``{date}`` in place of the role-wide ``Sources.access_date``. Needed
    # when one entry was verified after the rest of the list (e.g. a regulation published
    # after the role's access date, which must not show an earlier access date).
    # Absent -> the role-wide access date, so every other entry renders as before.
    accessed: str = ""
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


def _coerce_accessed(src: dict) -> dict:
    # YAML parses an unquoted 2026-12-02 as a date; keep the ISO string the template expects.
    if "accessed" in src:
        src = {**src, "accessed": str(src["accessed"])}
    return src


def load_sources(path: Path) -> Sources:
    raw = load_yaml_mapping(path)
    groups = [
        SourceGroup(
            name=g["name"],
            sources=[Source(**_coerce_accessed(drop_nulls(src))) for src in g["sources"]],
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
    raw = load_yaml_mapping(path)
    # Required fields (no dataclass default) read with direct `raw["k"]` so a *missing* key fails
    # loud (issue #98) — matching load_sources/load_competencies' `raw["groups"]` etc.; the trailing
    # `or ""` still coerces an explicit YAML null (a present `key:` -> None) to the default, so it
    # neither renders the literal "None" nor breaks `for ... in None` (issue #83).
    # `worked_example_suggestions` has a dataclass default, so it stays `.get` (genuinely optional).
    return KpiRegistry(
        dora_note=raw["dora_note"] or "",
        metrics=[Metric(**drop_nulls(m)) for m in raw["metrics"]],
        worked_example_suggestions=raw.get("worked_example_suggestions") or [],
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
    raw = load_yaml_mapping(path)
    return Competencies(
        domains=[Domain(**drop_nulls(d)) for d in raw["domains"]],
        competencies=[Competency(**drop_nulls(c)) for c in raw["competencies"]],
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
    raw = load_yaml_mapping(path)
    # Pass only the present, non-null optional keys so each CrosswalkTable default
    # (note_column/note_header/full_coverage/postamble) is declared once, on the dataclass.
    tables = [
        CrosswalkTable(
            id=t["id"],
            title=t["title"],
            target_header=t["target_header"],
            preamble=t["preamble"],
            load_bearing=t["load_bearing"],
            cells=[CrosswalkCell(**drop_nulls(c)) for c in t["cells"]],
            **drop_nulls({k: t.get(k) for k in
                          ("note_column", "note_header", "full_coverage", "postamble")}),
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
    raw = load_yaml_mapping(path)
    # `model_name`/`intro` are required (no dataclass default): direct `raw["k"]` fails loud on a
    # *missing* key (issue #98); `or ""` still coerces an explicit null to "" (not None) per #83.
    return Archetypes(
        model_name=raw["model_name"] or "",
        intro=raw["intro"] or "",
        archetypes=[Archetype(**drop_nulls(a)) for a in raw["archetypes"]],
    )
