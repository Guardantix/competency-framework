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


def test_render_prompt_raises_distinct_error_on_non_convergence():
    # A delta block that re-emits its own token expands forever (each pass re-injects {{delta.a}}),
    # so the fixpoint loop exhausts its pass cap. That must raise a DISTINCT non-convergence error,
    # not the generic unresolved-placeholder error (issue #68 nit).
    with pytest.raises(ValueError, match="did not converge"):
        render_prompt("{{delta.a}}", {"a": "{{delta.a}} x"}, {})


def test_render_prompt_converges_exactly_at_pass_cap():
    # A FINITE nesting chain that fully resolves on exactly the last allowed pass must SUCCEED, not
    # be misreported as non-convergence. Guards the convergence-by-exhaustion boundary: a naive
    # for/else that raises whenever the loop runs to completion drops the max nesting depth N -> N-1.
    from competency_tools.prompt_engine import _MAX_EXPANSION_PASSES

    n = _MAX_EXPANSION_PASSES
    # k0 -> k1 -> ... -> k{n-1} -> "FINAL": exactly n substitution passes to fully resolve.
    blocks = {f"k{i}": "{{delta.k" + str(i + 1) + "}}" for i in range(n - 1)}
    blocks[f"k{n - 1}"] = "FINAL"
    assert render_prompt("{{delta.k0}}", blocks, {}) == "FINAL"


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


def test_assemble_prompt_caio_is_byte_identical_to_committed():
    # caio is the 15-section variant (it overrides the output_spec DEFAULT region), so it
    # cannot join the MIGRATED parametrize list (those keep the standard 14-section frame) —
    # a dedicated oracle, like cio's, is the clean shape. Pinning the assembled artifact
    # byte-for-byte means a stale caio core/delta edit that forgets `competency prompt caio`
    # fails the suite, closing the 5-of-6 coverage gap (issue #66).
    caio = ROOT / "caio-framework"
    committed = (ROOT / "prompts" / "caio-framework.md").read_text(encoding="utf-8")
    out = assemble_prompt(caio / "role.yaml").read_text(encoding="utf-8")
    assert out == committed


# --- migrated roles: cto/cpo/coo/ciso prompt-engine deltas -----------------
# Each of these four was migrated from a frozen monolithic prompt to core + delta.
# The engine proof is structural (equivalent in intent), not a byte oracle of the
# old monolith; but the assembled artifact IS pinned byte-for-byte to its committed
# copy so a stale core/delta edit (forgetting to re-run `competency prompt <role>`)
# fails CI. cto/cpo/coo additionally override the output_spec DEFAULT region (cto
# also overrides shared_contracts for its five-contract archetype model); ciso keeps
# the core default. All four keep the standard 14-section layout (7/14/12).

MIGRATED = ["cto", "cpo", "coo", "ciso"]


def _role_yaml(role: str) -> Path:
    return ROOT / f"{role}-framework" / "role.yaml"


@pytest.mark.parametrize("role", MIGRATED)
def test_assemble_prompt_migrated_role_has_no_unresolved_markers(role):
    out = assemble_prompt(_role_yaml(role))
    assert out == ROOT / "prompts" / f"{role}-framework.md"
    txt = out.read_text(encoding="utf-8")
    assert "{{" not in txt and "}}" not in txt  # every cfg/delta token resolved
    assert "<!--" not in txt  # every DEFAULT region / delta BLOCK marker consumed


@pytest.mark.parametrize("role", MIGRATED)
def test_assemble_prompt_migrated_role_is_byte_identical_to_committed(role):
    committed = (ROOT / "prompts" / f"{role}-framework.md").read_text(encoding="utf-8")
    out = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    assert out == committed


@pytest.mark.parametrize("role", MIGRATED)
def test_assemble_prompt_migrated_role_is_idempotent(role):
    a = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    b = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    assert a == b


@pytest.mark.parametrize("role", MIGRATED)
def test_assembled_migrated_prompt_has_14_section_frame_and_core_methodology(role):
    txt = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    for n in range(1, 15):
        assert f"**{n})" in txt, f"{role}: missing OUTPUT SPEC section {n}"
    # role-agnostic methodology that lives in the core
    assert "Crosswalk Integrity Protocol" in txt
    assert "Limitations and Confidence Note" in txt
    assert "contract-first" in txt
    assert "executive coach" in txt  # persona delta spliced in
    # the monolith is now the GENERATED artifact: the assembled-prompt header is
    # present and the old frozen-legacy caveat is gone.
    assert "Do not hand-edit this file" in txt
    assert "LEGACY PROMPT" not in txt


# A representative sample of each role's seeds that must survive the migration.
_ROLE_SEEDS = {
    "cto": [
        "Chief Technology Officer", "Archetype weighting", "A-01 Product / Engineering CTO",
        "Team Topologies", "DORA (DevOps, Four Keys)", "SWEBOK",
    ],
    "cpo": [
        "Chief Product Officer", "Product Discovery and Validation",
        "Silicon Valley Product Group", "Net Revenue Retention", "Product Manager",
    ],
    "coo": [
        "Chief Operating Officer", "Operational Excellence", "Bennett and Miles",
        "OpEx (operating expense)", "Overall Equipment Effectiveness",
    ],
    "ciso": [
        "Chief Information Security Officer", "Security Architecture and Zero Trust",
        "NIST CSF 2.0", "EU DORA",
    ],
}


@pytest.mark.parametrize("role", MIGRATED)
def test_assembled_migrated_prompt_carries_role_specific_seeds(role):
    txt = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    for seed in _ROLE_SEEDS[role]:
        assert seed in txt, f"{role}: dropped role-specific seed {seed!r}"


@pytest.mark.parametrize("role", MIGRATED)
def test_assembled_migrated_prompt_keeps_standard_14_section_cross_refs(role):
    # All four keep the standard layout (KPIs §7, References §14, failure modes §12),
    # unlike caio (8/15/13). Guards an output_spec override (cto/cpo/coo) from
    # accidentally shifting a section number, and confirms ciso's core default is right.
    txt = assemble_prompt(_role_yaml(role)).read_text(encoding="utf-8")
    assert "Part 2, Section 7" in txt
    assert "Section 14 (References) is built" in txt
    assert "full treatment only in Section 12" in txt
    assert "definition in Part 2, Section 8" not in txt  # caio's numbers must not leak
    assert "Section 15 (References)" not in txt


def test_assembled_cto_prompt_locks_five_contracts_with_archetypes_first():
    # cto is the one migrated role with a shared_contracts override: it locks FIVE
    # contracts (archetypes.md first) and weaves the four archetypes through Section 3.
    txt = assemble_prompt(ROOT / "cto-framework" / "role.yaml").read_text(encoding="utf-8")
    assert "FIVE contracts" in txt
    assert "archetypes.md" in txt
    for a in ("A-01", "A-02", "A-03", "A-04"):
        assert a in txt
    assert "Archetype weighting" in txt  # per-competency Section 3 row
