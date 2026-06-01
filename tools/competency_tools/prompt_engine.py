"""Assemble a role research prompt from the shared engine core + a per-role delta.

A role prompt = `_engine/core.md` (role-agnostic methodology: pipeline, integrity
rules, dispatch preamble, the 14-section OUTPUT SPEC frame) + `_deltas/<role>.md`
(role-specific seeds: persona, competency candidates, regulatory landscape,
benchmark sources, role integrity rules). Run-config numbers are substituted from
`role.yaml`. The engine proof is structural (the assembled prompt is equivalent in
intent to the prior monolithic prompt), not a byte oracle — prompts are not
diff-tested; outputs are.
"""

from __future__ import annotations

import re
from pathlib import Path

_BLOCK = re.compile(r"<!--\s*BLOCK:\s*(\w+)\s*-->\n?(.*?)\n?<!--\s*END\s*-->", re.S)
_TOKEN = re.compile(r"\{\{\s*(cfg|delta)\.(\w+)\s*\}\}")
_LEFTOVER = re.compile(r"\{\{[^{}]*\}\}")


def parse_delta_blocks(text: str) -> dict[str, str]:
    return {name: body.strip() for name, body in _BLOCK.findall(text)}


def render_prompt(core: str, blocks: dict[str, str], cfg: dict[str, str]) -> str:
    tables = {"cfg": cfg, "delta": blocks}

    def repl(m: re.Match[str]) -> str:
        return tables[m.group(1)].get(m.group(2), m.group(0))

    result = _TOKEN.sub(repl, core)
    leftover = sorted(set(_LEFTOVER.findall(result)))
    if leftover:
        raise ValueError("unresolved prompt placeholders: " + ", ".join(leftover))
    return result


def build_cfg(rc) -> dict[str, str]:
    def rng(prefix: str, first: int, last: int) -> str:
        return f"{prefix}-{first:02d} to {prefix}-{last:02d}"

    cfg = {
        "title": rc.title,
        "version": rc.version,
        "date": rc.date,
        "role_id": rc.id,
        "role_dir": f"{rc.id}-framework",
        "comp_first": f"{rc.comp_prefix}-{rc.comp_first:02d}",
        "comp_range": rng(rc.comp_prefix, rc.comp_first, rc.comp_last),
        "comp_count": str(rc.comp_last - rc.comp_first + 1),
        "kpi_first": f"{rc.kpi_prefix}-{rc.kpi_first:02d}",
        "kpi_range": rng(rc.kpi_prefix, rc.kpi_first, rc.kpi_last),
        "kpi_count": str(rc.kpi_last - rc.kpi_first + 1),
        "source_count": str(rc.source_count),
    }
    for i, part in enumerate(rc.parts, start=1):
        cfg[f"part{i}_file"] = part.file
    return cfg


def assemble_prompt(role_yaml: Path) -> Path:
    from .config import load_role

    rc = load_role(role_yaml)
    prompts = rc.role_dir.parent / "prompts"
    core = (prompts / "_engine" / "core.md").read_text(encoding="utf-8")
    blocks = parse_delta_blocks((prompts / "_deltas" / f"{rc.id}.md").read_text(encoding="utf-8"))
    text = render_prompt(core, blocks, build_cfg(rc))
    out = prompts / f"{rc.id}-framework.md"
    out.write_text(text.rstrip() + "\n", encoding="utf-8")
    return out
