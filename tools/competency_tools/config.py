from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

import yaml


@dataclass
class Part:
    file: str
    banner_id: str
    prose: list[str]
    normalize: list[str]
    # Section spacing, per part, defaulting to cio's convention so every existing role is
    # byte-identical. piece_blanks: blank lines BETWEEN rendered pieces (cio 2; cto's
    # "---"-ruled parts 1). post_banner_blanks: blank lines AFTER the part banner before
    # the first piece (cio 1; coo 2). Migrated roles set these from their committed oracle.
    piece_blanks: int = 2
    post_banner_blanks: int = 1


@dataclass
class RoleConfig:
    role_dir: Path
    id: str
    title: str
    version: str
    date: str
    citation_style: str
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
    # grouped format (cio/coo); migrated roles override entry_template/grouped to
    # reproduce [S-NN]/[S#] reference shapes byte-exact.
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


def load_role(role_yaml: Path) -> RoleConfig:
    role_yaml = Path(role_yaml)
    raw = yaml.safe_load(role_yaml.read_text(encoding="utf-8"))
    kr, cr = raw["kpi_range"], raw["competency_range"]
    parts = [
        Part(
            file=p["file"], banner_id=p["banner_id"], prose=p["prose"],
            normalize=p.get("normalize", []),
            piece_blanks=p.get("piece_blanks", 2),
            post_banner_blanks=p.get("post_banner_blanks", 1),
        )
        for p in raw["parts"]
    ]
    # Map an explicit YAML null (`kpi_section:` with no value) to the default, same as
    # `crosswalks` below: `raw.get(k, default)` only covers a missing key, not a present
    # null, which would leave None on the non-nullable int hint the audit slices.
    ksec, rsec = raw.get("kpi_section"), raw.get("references_section")
    fsec = raw.get("failure_modes_section")
    return RoleConfig(
        role_dir=role_yaml.parent,
        id=raw["id"],
        title=raw["title"],
        version=raw["version"],
        date=str(raw["date"]),
        citation_style=raw["citation_style"],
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
        term_rules=raw.get("term_rules", []),
        contract_views=raw.get("contract_views", {}),
        references=raw.get("references", {}),
        archetypes=raw.get("archetypes"),
        # `... or {}`: an explicit `crosswalks:` (null) in role.yaml parses to None, which
        # would violate the non-nullable `crosswalks: dict` hint; map it to {} at the loader.
        crosswalks=raw.get("crosswalks") or {},
        kpi_section=ksec if ksec is not None else 7,
        references_section=rsec if rsec is not None else 14,
        failure_modes_section=fsec if fsec is not None else 12,
    )
