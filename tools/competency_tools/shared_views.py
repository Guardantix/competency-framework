"""Render the _shared/*.md contract views from the spine + per-role chrome.

The three contract views (competencies, kpi-registry, sources) are rendered VIEWS
of the spine, not hand-authored files, so the human/sub-agent contracts cannot drift
from the canonical YAML. The spine supplies the rows; role.yaml's `contract_views`
block supplies the preambles and the orchestration metadata the spine does not hold
(agent assignments, overlap-resolution, the orchestrator source NOTES).

CAP-* capability ids are an internal spine concern and are never surfaced here
(the audit fails if one leaks into a contract view).
"""

from __future__ import annotations

from pathlib import Path

from .models import Competencies, KpiRegistry, Sources


def _doc(*sections: str) -> str:
    """Join non-empty sections with a blank line; one trailing newline."""
    return "\n\n".join(s for s in sections if s).rstrip() + "\n"


def render_competencies_view(comp: Competencies, chrome: dict[str, str]) -> str:
    by_domain: dict[str, list] = {}
    for c in comp.competencies:
        by_domain.setdefault(c.domain, []).append(c)
    blocks: list[str] = []
    for d in comp.domains:
        blocks.append(f"## Domain {d.id} — {d.name}\n*{d.blurb}*")
        for c in by_domain.get(d.id, []):
            refs = ", ".join(c.primary_kpi_refs)
            block = (
                f"### {c.id} {c.name}\n"
                f"Definition: {c.definition}\n"
                f"Primary KPI refs: {refs}. Weighting: {c.weighting}"
            )
            if c.provenance:
                block += f"\n{c.provenance}"
            blocks.append(block)
    body = "\n\n".join(blocks)
    return _doc(
        "# _shared/competencies.md — Locked Competency Contract",
        chrome["preamble"].strip(),
        "---",
        body,
        "---",
        chrome["orchestration"].strip(),
    )


def render_kpi_view(kr: KpiRegistry, chrome: dict[str, str]) -> str:
    # Maturity is an optional column, present only when at least one metric carries a tag
    # (caio). The base columns are spelled once so the two layouts cannot desync.
    has_maturity = any(m.maturity for m in kr.metrics)
    mat_head = " Maturity |" if has_maturity else ""
    mat_sep = "----------|" if has_maturity else ""
    header = (
        f"| ID | Metric | One-line definition | Unit | Lead/Lag |{mat_head} Primary competency |\n"
        f"|----|--------|---------------------|------|----------|{mat_sep}--------------------|"
    )
    rows = [
        f"| {m.id} | {m.name} | {m.definition} | {m.unit} | {m.lead_lag} |"
        + (f" {m.maturity} |" if has_maturity else "")
        + f" {m.primary_competency} |"
        for m in kr.metrics
    ]
    table = header + "\n" + "\n".join(rows)
    return _doc(
        "# _shared/kpi-registry.md — Locked KPI/OKR Registry (skeleton)",
        chrome["preamble"].strip(),
        table,
        chrome["notes"].strip(),
    )


def render_sources_view(sources: Sources, chrome: dict[str, str]) -> str:
    # A leading-numeral ordered list renumbers by list POSITION in CommonMark / GitHub /
    # Obsidian reading view (only the first item's value is honored), so a source whose sid
    # is decoupled from its global position would display the WRONG number — issue #21. When
    # ANY sid is decoupled (coo's 53 at position 30) the whole list switches to bold-label
    # BULLETS ("- **53.** ..."): a bullet is its own block and carries no auto-numbered
    # marker, so the literal sid always shows and no entry folds into a numbered neighbor.
    # The switch is all-or-nothing per role so a decoupled entry can never sit next to an
    # auto-numbered one. Fully-coupled roles (cio/cpo: sid=None, or every sid == its
    # position) keep the numbered head -> byte-identical.
    flat = [s for grp in sources.groups for s in grp.sources]
    use_bullets = any(s.sid is not None and s.sid != pos for pos, s in enumerate(flat, 1))
    n = 0
    group_blocks: list[str] = []
    for i, g in enumerate(sources.groups, start=1):
        lines = [f"## Group {i} — {g.name}", ""]
        for s in g.sources:
            n += 1
            # Number by the source's explicit citation id (sid) when set, so the LOCKED
            # shared list agrees with §14 and the inline tokens (both sid-keyed via
            # render.render_references / Sources.citation_map). Position-keyed roles
            # (cio) have sid=None -> falls back to n.
            num = s.sid if s.sid is not None else n
            # The number is the bold bullet LABEL when bulletized (so "53." is literal text,
            # never parsed as a nested ordered-list marker); otherwise the plain ordered-list
            # numeral. Publisher and marker are both optional and role-shaped: publisher-keyed
            # roles (cio/coo) carry a publisher and render "— {publisher}.", while a sid-keyed
            # role like cto carries no publisher but an explicit [P]/[S] {marker} (the same
            # datum §14 renders). Emit each only when present, so cto shows its type marker
            # (and no empty "— ." artifact).
            head = f"- **{num}.** **{s.title}**" if use_bullets else f"{num}. **{s.title}**"
            if s.publisher:
                head += f" — {s.publisher}."
            head += f" {s.url}"
            if s.marker:
                head += f" {s.marker}"
            entry = [head]
            if s.ref_note:
                entry.append(f"— {s.ref_note}")
            if s.confidence:
                entry.append(f"Confidence: {s.confidence}.")
            lines.append(" ".join(entry))
        group_blocks.append("\n".join(lines))
    body = "\n\n".join(group_blocks)
    return _doc(
        "# _shared/sources.md — Master Verified Source List (LOCKED)",
        chrome["preamble"].strip(),
        "---",
        body,
        "---",
        chrome["notes"].strip(),
    )


def _archetype_block(a) -> str:
    """One archetype's locked roster entry: '### A-NN Name' followed by its definition."""
    return f"### {a.id} {a.name}\n{a.definition}".rstrip()


def _archetype_roster(arch) -> str:
    """The full A-id roster: every archetype block, blank-line separated."""
    return "\n\n".join(_archetype_block(a) for a in arch.archetypes)


def _archetype_section(arch) -> list[str]:
    """The shared archetype-roster section: the optional model line, the intro, a rule, then
    the roster. Returned as _doc() sections (empty ones are dropped) so the standalone/embedded
    archetypes view and the caio role-definition view render the locked roster identically and
    a layout change lands in exactly one place."""
    return [
        f"Model: {arch.model_name}." if arch.model_name else "",
        arch.intro.strip(),
        "---",
        _archetype_roster(arch),
    ]


def render_archetypes_view(arch, chrome: dict[str, str]) -> str:
    return _doc(
        "# _shared/archetypes.md — Locked Archetype Model",
        chrome.get("preamble", "").strip(),
        *_archetype_section(arch),
    )


def render_role_definition_view(arch, chrome: dict[str, str]) -> str:
    """caio's 6th locked contract: the role definition narrative + the archetype
    roster the §2 author inherits. `arch` may be None (role without archetypes)."""
    parts = [
        "# _shared/role-definition.md — Locked Role Definition and Archetypes",
        chrome.get("definition", "").strip(),
        chrome.get("scope", "").strip(),
    ]
    if arch is not None:
        parts += _archetype_section(arch)
    parts.append(chrome.get("notes", "").strip())
    return _doc(*parts)


# The three core views are mandatory and their chrome is accessed by index (cv[key]); the
# archetype/role-definition chrome is optional and stays .get(..., {})-tolerant.
_REQUIRED_CHROME = ("competencies", "kpi_registry", "sources")


def _require_chrome(cv: dict, role_id: str) -> None:
    """Validate the mandatory contract_views chrome up front, with a contextual error, rather
    than letting a missing block surface as a bare KeyError deep inside a view renderer."""
    missing = [k for k in _REQUIRED_CHROME if k not in cv]
    if missing:
        raise ValueError(f"{role_id}: contract_views missing required chrome: {', '.join(missing)}")


def _compute_views(rc) -> dict[str, str]:
    """The {filename: rendered_text} map for a role's _shared/ contract views, returned rather
    than written: it reads the spine but performs no disk WRITES (those stay in the
    write_shared_views wrapper), which is the testable seam. Empty for a role that carries no
    contract_views chrome. Archetype-view routing (embedded/separate/role_definition + the
    chrome escape hatch) is resolved here so the write loop stays trivial."""
    from .models import load_archetypes, load_competencies, load_kpis, load_sources

    cv = rc.contract_views
    if not cv:
        return {}
    _require_chrome(cv, rc.id)
    views = {
        "competencies.md": render_competencies_view(
            load_competencies(rc.spine_path("competencies.yaml")), cv["competencies"]
        ),
        "kpi-registry.md": render_kpi_view(
            load_kpis(rc.spine_path("kpi-registry.yaml")), cv["kpi_registry"]
        ),
        "sources.md": render_sources_view(
            load_sources(rc.spine_path("sources.yaml")), cv["sources"]
        ),
    }
    # Render whenever the role declares an archetypes spine — NOT gated on the optional
    # contract_views.archetypes chrome. A role with archetypes: but a missing/misspelled
    # chrome block would otherwise silently drop the roster (and its locked A-ids) from
    # _shared with no error or audit coverage.
    view = rc.archetypes.get("view") if rc.archetypes else None
    arch = load_archetypes(rc.spine_path("archetypes.yaml")) if rc.archetypes else None
    if arch is not None:
        if view == "embedded":
            rendered = render_archetypes_view(arch, cv.get("archetypes", {}))
            views["competencies.md"] = views["competencies.md"].rstrip() + "\n\n" + rendered
        elif view != "role_definition":   # "separate" (default) -> standalone file
            views["archetypes.md"] = render_archetypes_view(arch, cv.get("archetypes", {}))
        # view == "role_definition": roster folds into role-definition.md below
    # Emit when archetypes route here (view: role_definition) OR the role declares the chrome
    # directly. The former skips archetypes.md above, so a missing/misspelled role_definition
    # chrome would otherwise silently drop the roster (same guard as the archetypes branch).
    if view == "role_definition" or "role_definition" in cv:
        views["role-definition.md"] = render_role_definition_view(arch, cv.get("role_definition", {}))
    return views


def write_shared_views(rc) -> list[Path]:
    """Regenerate _shared/*.md from an already-loaded RoleConfig. Returns the written paths,
    or [] for a role that carries no contract_views chrome."""
    views = _compute_views(rc)
    if not views:
        return []
    shared = rc.role_dir / "_shared"
    shared.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    for name, text in views.items():
        out = shared / name
        out.write_text(text, encoding="utf-8")
        written.append(out)
    return written


def render_shared_views(role_yaml: Path) -> list[Path]:
    from .config import load_role

    return write_shared_views(load_role(role_yaml))
