"""Assemble a role research prompt from the shared engine core + a per-role delta.

A role prompt = `_engine/core.md` (role-agnostic methodology: pipeline, integrity
rules, dispatch preamble, the 14-section OUTPUT SPEC frame) + `_deltas/<role>.md`
(role-specific seeds: persona, competency candidates, regulatory landscape,
benchmark sources, role integrity rules). Run-config numbers are substituted from
`role.yaml`. Equivalence to the prior monolithic prompt was proven structurally, and
every role's assembled prompt is additionally pinned byte-for-byte to its committed
`prompts/<role>-framework.md` by `tests/test_prompt_engine.py` (all six, caio included)
— so a stale core/delta edit that forgets to re-run `competency prompt <role>` fails
the suite.
"""

from __future__ import annotations

import re
from pathlib import Path

_BLOCK = re.compile(r"<!--\s*BLOCK:\s*(\w+)\s*-->\n?(.*?)\n?<!--\s*END\s*-->", re.S)
_TOKEN = re.compile(r"\{\{\s*(cfg|delta)\.(\w+)\s*\}\}")
_LEFTOVER = re.compile(r"\{\{[^{}]*\}\}")
# A core region wrapped in DEFAULT markers carries verbatim default text that a
# delta block of the same name may REPLACE. When no override is supplied the body
# is kept with the marker lines (and their trailing newlines) stripped, so a core
# with no override renders byte-identical to one with no markers at all.
# Limitation: a region body must not itself contain the text "<!-- END DEFAULT -->"
# (the non-greedy match would close the region early and truncate the body).
_DEFAULT_REGION = re.compile(
    r"<!--\s*DEFAULT:\s*(\w+)\s*-->\n?(.*?)\n?<!--\s*END DEFAULT\s*-->", re.S
)
# Fixpoint cap for token substitution: an injected block/region may itself embed more cfg/delta
# tokens, so we re-substitute until stable. Real prompts converge in one or two passes; the cap is a
# guard against a pathological self-referential block expanding forever (issue #68 nit).
_MAX_EXPANSION_PASSES = 10


def parse_delta_blocks(text: str) -> dict[str, str]:
    # Trim only the block's surrounding blank lines and trailing whitespace; preserve
    # LEADING indentation on the first content line. A block whose body is an indented
    # sub-list (e.g. `fanout`, two-space-indented agent bullets nested under Step 2)
    # would otherwise have its first bullet de-indented by a blanket .strip(), making
    # Markdown parse it as a sibling of the step rather than a child.
    return {name: body.lstrip("\n").rstrip() for name, body in _BLOCK.findall(text)}


def render_prompt(core: str, blocks: dict[str, str], cfg: dict[str, str]) -> str:
    def region(m: re.Match[str]) -> str:
        name, body = m.group(1), m.group(2)
        return blocks.get(name, body)  # delta override wins, else default body (markers gone)

    text = _DEFAULT_REGION.sub(region, core)
    tables = {"cfg": cfg, "delta": blocks}

    def expand(s: str) -> str:
        return _TOKEN.sub(lambda m: tables[m.group(1)].get(m.group(2), m.group(0)), s)

    for _ in range(_MAX_EXPANSION_PASSES):  # fixpoint: an injected block/region may embed more tokens
        new = expand(text)
        if new == text:
            break
        text = new
    else:
        # Exhausted the cap without an observed no-op pass. Only a STILL-expanding pass means
        # genuine non-convergence (a self-referential or pathologically deep block); a chain that
        # resolved fully on the very last pass is fine — fall through to the leftover check so the
        # max nesting depth stays N, not N-1. Distinct from the unresolved-placeholder error below
        # so a runaway expansion is reported unambiguously rather than as leftover tokens.
        if expand(text) != text:
            raise ValueError(
                f"token expansion did not converge after {_MAX_EXPANSION_PASSES} passes "
                "(likely a self-referential or excessively nested delta block/region)"
            )
    leftover = sorted(set(_LEFTOVER.findall(text)))
    if leftover:
        raise ValueError("unresolved prompt placeholders: " + ", ".join(leftover))
    return text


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
        # Section numbers for the core's methodology cross-refs (outside the override
        # regions), so a role's prompt matches its own OUTPUT SPEC: cio 7/14/12, caio 8/15/13.
        "kpi_section": str(rc.kpi_section),
        "references_section": str(rc.references_section),
        "failure_modes_section": str(rc.failure_modes_section),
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
