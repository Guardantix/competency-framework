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
    header = (
        "| ID | Metric | One-line definition | Unit | Lead/Lag | Primary competency |\n"
        "|----|--------|---------------------|------|----------|--------------------|"
    )
    rows = [
        f"| {m.id} | {m.name} | {m.definition} | {m.unit} | {m.lead_lag} | {m.primary_competency} |"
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
    n = 0
    group_blocks: list[str] = []
    for i, g in enumerate(sources.groups, start=1):
        lines = [f"## Group {i} — {g.name}", ""]
        for s in g.sources:
            n += 1
            # Number by the source's explicit citation id (sid) when set, so the LOCKED
            # shared list agrees with §14 and the inline tokens (both sid-keyed via
            # render.render_references / Sources.citation_map). A decoupled sid (coo's
            # eu-ai-act-framework: sid 53 at list position 30) would otherwise publish
            # here as 30 and shift every later id, so an agent resolving a citation
            # against this list would land on the wrong source. Position-keyed roles
            # (cio) have sid=None -> falls back to n -> byte-identical.
            num = s.sid if s.sid is not None else n
            # Publisher and marker are both optional and role-shaped: publisher-keyed
            # roles (cio/coo) carry a publisher and render "— {publisher}.", while a
            # sid-keyed role like cto carries no publisher but an explicit [P]/[S]
            # {marker} (the same datum §14 renders). Emit each only when present, so
            # cto shows its type marker (and no empty "— ." artifact) and the
            # publisher-keyed roles render byte-identically to before.
            if s.sid is not None and s.sid != n:
                head = f"{num}\\. **{s.title}**"
            else:
                head = f"{num}. **{s.title}**"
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


def render_archetypes_view(arch, chrome: dict[str, str]) -> str:
    rows = [f"### {a.id} {a.name}\n{a.definition}".rstrip() for a in arch.archetypes]
    return _doc(
        "# _shared/archetypes.md — Locked Archetype Model",
        chrome.get("preamble", "").strip(),
        f"Model: {arch.model_name}." if arch.model_name else "",
        arch.intro.strip(),
        "---",
        "\n\n".join(rows),
    )


def write_shared_views(rc) -> list[Path]:
    """Regenerate _shared/*.md from an already-loaded RoleConfig. Returns the
    written paths, or [] for a role that carries no contract_views chrome."""
    from .models import load_archetypes, load_competencies, load_kpis, load_sources

    cv = rc.contract_views
    if not cv:
        return []
    shared = rc.role_dir / "_shared"
    shared.mkdir(parents=True, exist_ok=True)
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
    # Render whenever the role declares an archetypes spine — NOT gated on the
    # optional contract_views.archetypes chrome. A role with archetypes: but a
    # missing/misspelled chrome block would otherwise silently drop the roster
    # (and its locked A-ids) from _shared with no error or audit coverage.
    if rc.archetypes:
        arch = load_archetypes(rc.spine_path("archetypes.yaml"))
        rendered = render_archetypes_view(arch, cv.get("archetypes", {}))
        if rc.archetypes.get("view") == "embedded":
            views["competencies.md"] = views["competencies.md"].rstrip() + "\n\n" + rendered
        else:
            views["archetypes.md"] = rendered
    written: list[Path] = []
    for name, text in views.items():
        out = shared / name
        out.write_text(text, encoding="utf-8")
        written.append(out)
    return written


def render_shared_views(role_yaml: Path) -> list[Path]:
    from .config import load_role

    return write_shared_views(load_role(role_yaml))
