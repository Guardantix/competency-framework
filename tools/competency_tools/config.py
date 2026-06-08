from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from ._yamlio import drop_nulls, load_yaml_mapping


@dataclass
class Part:
    file: str
    banner_id: str
    prose: list[str]
    normalize: list[str] = field(default_factory=list)
    # Section spacing, per part, defaulting to cio's convention so every existing role is
    # byte-identical. piece_blanks: blank lines BETWEEN rendered pieces (cio 2; cto's
    # "---"-ruled parts 1). post_banner_blanks: blank lines AFTER the part banner before
    # the first piece (cio 1; coo 2). Migrated roles set these from their committed oracle.
    piece_blanks: int = 2
    post_banner_blanks: int = 1
    # Optional board-facing part label for the published HTML header/TOC (e.g. "Plans, Toolkits
    # and References"). Empty -> publish derives the label from the filename slug, which is fine
    # when the slug is grammatical but drops commas/"and" for abbreviated stems; set this to the
    # banner's grammatical phrasing where derivation would read wrong. Publish-only; render ignores it.
    label: str = ""


@dataclass
class RoleConfig:
    role_dir: Path
    id: str
    title: str
    version: str
    date: str
    anchor: str
    kpi_prefix: str
    kpi_first: int
    kpi_last: int
    comp_prefix: str
    comp_first: int
    comp_last: int
    source_count: int
    forbidden_dashes: list[str]
    parts: list[Part]
    banners: dict[str, str]
    # Banned-bare-term rules enforced by the audit (spec §3.3). Each: {label, banned,
    # allow_when:[...]}. Replaces the cio-only dora_rule bool.
    term_rules: list[dict] = field(default_factory=list)
    # Per-role, non-spine chrome for the _shared/*.md contract views (preambles,
    # orchestration metadata). Spine rows are generated; this is the surrounding text.
    contract_views: dict[str, dict[str, str]] = field(default_factory=dict)
    # Per-role §14 reference rendering (spec §3.2). Empty -> the default numbered,
    # grouped format (cio/coo); roles override entry_template/grouped to reproduce
    # their §14 chrome byte-exact (coo's bold-label ``{sid}`` list; cto's ``{marker}``).
    references: dict = field(default_factory=dict)
    # Optional archetype block (spec §3.1). None for roles without archetypes (cio/cpo/ciso).
    # {view: separate} -> standalone _shared/archetypes.md (cto); {view: embedded} ->
    # the roster folds into the competencies view (coo).
    archetypes: dict | None = None
    # Per-role Section 4 crosswalk format chrome (spec §3.2). Empty -> cio defaults
    # (section heading, ### tables, Competency/Tag headers, "{id} {name}" cells,
    # Medium->Med). Legacy override only; new roles leave this empty.
    crosswalks: dict = field(default_factory=dict)
    # Section numbers the audit slices for KPI definitions and References, plus the
    # failure-modes section the prompt engine cross-references. Default to cio's layout
    # (KPI §7, References §14, Failure Modes §12); caio overrides to 8 / 15 / 13 because
    # its §2 Role Definition pushes every later section down one. The prompt core renders
    # these as {{cfg.kpi_section}} / {{cfg.references_section}} / {{cfg.failure_modes_section}}
    # so its methodology cross-refs match each role's overridden OUTPUT SPEC.
    kpi_section: int = 7
    references_section: int = 14
    failure_modes_section: int = 12

    def spine_path(self, name: str) -> Path:
        return self.role_dir / "spine" / name

    def prose_path(self, prose_id: str) -> Path:
        return self.role_dir / "prose" / f"{prose_id}.md"

    def output_path(self, file: str) -> Path:
        return self.role_dir / "output" / file

    def facts_library_path(self) -> Path:
        # The shared facts library is repo-level (a sibling of every <role>-framework dir),
        # so it derives from role_dir's parent rather than being re-indexed off role.yaml.
        return self.role_dir.parent / "facts" / "facts-library.yaml"


def load_role(role_yaml: Path) -> RoleConfig:
    role_yaml = Path(role_yaml)
    raw = load_yaml_mapping(role_yaml)
    kr, cr = raw["kpi_range"], raw["competency_range"]
    parts = [Part(**drop_nulls(p)) for p in raw["parts"]]
    # Pass only the present, non-null optional keys so each RoleConfig default is declared once,
    # on the field. drop_nulls maps an explicit YAML null — `crosswalks:` / `kpi_section:` with no
    # value — to "absent" so the typed default applies rather than None overriding a non-nullable
    # hint (the int sections the audit slices; the dict/list chrome fields).
    optional = drop_nulls({k: raw.get(k) for k in (
        "term_rules", "contract_views", "references", "archetypes", "crosswalks",
        "kpi_section", "references_section", "failure_modes_section",
    )})
    return RoleConfig(
        role_dir=role_yaml.parent,
        id=raw["id"],
        title=raw["title"],
        version=raw["version"],
        date=str(raw["date"]),
        anchor=raw["anchor"],
        kpi_prefix=kr["prefix"],
        kpi_first=kr["first"],
        kpi_last=kr["last"],
        comp_prefix=cr["prefix"],
        comp_first=cr["first"],
        comp_last=cr["last"],
        source_count=raw["source_count"],
        forbidden_dashes=raw["forbidden_dashes"],
        parts=parts,
        banners=raw["banners"],
        **optional,
    )
