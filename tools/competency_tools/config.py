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
    dora_rule: bool
    parts: list[Part]
    banners: dict[str, str]
    # Per-role, non-spine chrome for the _shared/*.md contract views (preambles,
    # orchestration metadata). Spine rows are generated; this is the surrounding text.
    contract_views: dict[str, dict[str, str]] = field(default_factory=dict)
    # Per-role §14 reference rendering (spec §3.2). Empty -> the default numbered,
    # grouped format (cio/coo); migrated roles override entry_template/grouped to
    # reproduce [S-NN]/[S#] reference shapes byte-exact.
    references: dict = field(default_factory=dict)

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
        Part(file=p["file"], banner_id=p["banner_id"], prose=p["prose"], normalize=p.get("normalize", []))
        for p in raw["parts"]
    ]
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
        dora_rule=raw["dora_rule"],
        parts=parts,
        banners=raw["banners"],
        contract_views=raw.get("contract_views", {}),
        references=raw.get("references", {}),
    )
