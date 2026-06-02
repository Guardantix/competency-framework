from pathlib import Path

import pytest

from competency_tools.prompt_engine import assemble_prompt, parse_delta_blocks, render_prompt

ROOT = Path(__file__).resolve().parents[2]
CIO = ROOT / "cio-framework"


# --- pure substitution unit ------------------------------------------------

def test_render_prompt_substitutes_cfg_and_delta():
    out = render_prompt("Title: {{cfg.title}}\n{{delta.body}}", {"body": "Hello"}, {"title": "X"})
    assert out == "Title: X\nHello"


def test_render_prompt_raises_on_unknown_placeholder():
    with pytest.raises(ValueError) as e:
        render_prompt("{{cfg.nope}} and {{delta.missing}}", {}, {"title": "X"})
    msg = str(e.value)
    assert "cfg.nope" in msg and "delta.missing" in msg


# --- DEFAULT-region override + fixpoint substitution -----------------------

def test_render_prompt_default_region_kept_when_no_override():
    core = "A\n<!-- DEFAULT: spec -->\ndefault body\n<!-- END DEFAULT -->\nB"
    assert render_prompt(core, {}, {}) == "A\ndefault body\nB"


def test_render_prompt_default_region_replaced_by_delta_block():
    core = "A\n<!-- DEFAULT: spec -->\ndefault body\n<!-- END DEFAULT -->\nB"
    assert render_prompt(core, {"spec": "OVERRIDE {{cfg.k}}"}, {"k": "9"}) == "A\nOVERRIDE 9\nB"


def test_render_prompt_resolves_cfg_token_inside_delta_block():
    assert render_prompt("X {{delta.body}}", {"body": "n={{cfg.n}}"}, {"n": "5"}) == "X n=5"


def test_render_prompt_default_region_body_tokens_resolve_when_no_override():
    # The ordering guarantee: a cfg token inside a KEPT (non-overridden) default body
    # is resolved by the fixpoint loop, exactly as it was before regions existed.
    core = "A\n<!-- DEFAULT: sect -->\nSections {{cfg.n}}\n<!-- END DEFAULT -->\nB"
    assert render_prompt(core, {}, {"n": "14"}) == "A\nSections 14\nB"


def test_default_region_override_supports_15_section_spec():
    core = ("pre\n<!-- DEFAULT: output_spec -->\n## OUTPUT SPEC (14 sections)\n**1)** A\n"
            "<!-- END DEFAULT -->\npost")
    fifteen = "## OUTPUT SPEC (15 sections)\n**2) Role Definition** ...\n**15) References** ..."
    out = render_prompt(core, {"output_spec": fifteen}, {})
    assert "15 sections" in out and "Role Definition" in out and "14 sections" not in out


def test_parse_delta_blocks_reads_named_blocks():
    txt = "<!-- BLOCK: a -->\none\n<!-- END -->\n<!-- BLOCK: b -->\ntwo\n<!-- END -->\n"
    assert parse_delta_blocks(txt) == {"a": "one", "b": "two"}


# --- cio assembly integration ----------------------------------------------

def test_assemble_prompt_writes_cio_prompt_with_no_unresolved_placeholders():
    out = assemble_prompt(CIO / "role.yaml")
    assert out == ROOT / "prompts" / "cio-framework.md"
    txt = out.read_text(encoding="utf-8")
    assert "{{" not in txt and "}}" not in txt


def test_assembled_cio_prompt_substitutes_run_config():
    txt = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    assert "The World-Class CIO Competency Framework" in txt
    assert "C-01 to C-14" in txt
    assert "M-01 to M-31" in txt
    # deliverable filenames come from role.yaml parts
    assert "cio-framework-part1-framework-and-crosswalks.md" in txt
    assert "cio-framework-part3-plans-toolkits-references.md" in txt


def test_assembled_cio_prompt_is_structurally_equivalent_in_intent():
    txt = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    # the 14-section OUTPUT SPEC frame (core)
    for n in range(1, 15):
        assert f"**{n})" in txt, f"missing OUTPUT SPEC section {n}"
    # methodology that lives in the core
    assert "Crosswalk Integrity Protocol" in txt
    assert "Limitations and Confidence Note" in txt
    assert "contract-first" in txt
    # role-specific deltas spliced in
    assert "executive coach" in txt                      # persona
    assert "Enterprise Technology Strategy and Roadmapping" in txt  # competency seeds
    assert "DORA (DevOps, Four Keys)" in txt             # role integrity rule
    assert "Korn Ferry" in txt                           # crosswalk targets
    assert "EU AI Act" in txt                            # regulatory landscape


def test_assemble_prompt_is_idempotent():
    a = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    b = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    assert a == b


def test_assemble_prompt_cio_is_byte_identical_to_committed():
    committed = (ROOT / "prompts" / "cio-framework.md").read_text(encoding="utf-8")
    out = assemble_prompt(CIO / "role.yaml").read_text(encoding="utf-8")
    assert out == committed


def test_assembled_caio_prompt_cross_refs_use_caio_section_numbers():
    # Methodology cross-refs that live OUTSIDE the override regions (the "one report"
    # integrity rule, the Step 3/4 reconciliation, the de-dup-by-reference rule) must
    # reflect caio's section numbers (KPI §8, References §15, failure modes §13), not
    # cio's literal 7/14/12 — else the assembled caio prompt contradicts its own
    # overridden 15-section OUTPUT SPEC.
    caio = ROOT / "caio-framework"
    txt = assemble_prompt(caio / "role.yaml").read_text(encoding="utf-8")
    assert "definition in Part 2, Section 8" in txt
    assert "Section 15 (References) is built" in txt
    assert "KPI/OKR Library (Section 8)" in txt
    assert "full treatment only in Section 13" in txt
    assert "Part 2, Section 7" not in txt
    assert "Section 14 (References)" not in txt
