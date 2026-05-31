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
