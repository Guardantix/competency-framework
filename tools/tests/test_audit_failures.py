"""Regression tests for the audit guards hardened in PR #4 review.

Each test plants one integrity violation that the pre-hardening audit would have
*silently passed* and asserts the guard now catches it. A baseline test proves
the crafted document is otherwise clean, so each failure is attributable.
"""
from __future__ import annotations

from pathlib import Path

from competency_tools.audit import _FACT_TOKEN_RESIDUE, audit_role
from tests.conftest import REPO, make_role

_BASE_ROLE = {
    "id": "t",
    "title": "T",
    "version": "v1.0",
    "date": "2026-05-29",
    "anchor": "sfia-9",
    "kpi_range": {"prefix": "M", "first": 1, "last": 2},
    "competency_range": {"prefix": "C", "first": 1, "last": 2},
    "source_count": 2,
    "forbidden_dashes": ["—", "–"],
    "term_rules": [{"label": "DORA", "banned": "DORA", "allow_when": ["EU DORA", "DORA (DevOps"]}],
    "parts": [{"file": "part1.md", "banner_id": "part1", "prose": [], "normalize": []}],
    "banners": {"part1": "# T\n"},
}

# A single self-contained part that passes every audit check.
_VALID = """# T
## Part 1

## Section 7. Metrics
**M-01** definition. **M-02** definition.

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""


def _role(tmp_path: Path, body: str, **overrides) -> Path:
    # The audit fixtures are pre-rendered: one output part + a role.yaml, no spine/prose. The
    # shared factory writes both; _BASE_ROLE carries this suite's distinct shape (two metrics,
    # both em-dashes forbidden, a DORA term rule, a single `part1.md` part).
    return make_role(tmp_path, output={"part1.md": body}, **{**_BASE_ROLE, **overrides})


def test_baseline_valid_document_passes(tmp_path):
    assert audit_role(_role(tmp_path, _VALID)) == []


def test_documented_n_placeholder_is_not_flagged_as_unresolved(tmp_path):
    # The "[n]" citation-convention note is legitimate prose, not a leaked key.
    body = _VALID.replace("## Section 7. Metrics\n", "## Section 7. Metrics\nCited as [n].\n")
    assert audit_role(_role(tmp_path, body)) == []


def test_unresolved_citation_key_is_caught(tmp_path):  # Issue C
    body = _VALID.replace("definition.\n", "definition. See [itil-4].\n")
    fails = audit_role(_role(tmp_path, body))
    assert any("unresolved citation keys" in f and "itil-4" in f for f in fails), fails


def test_single_char_unresolved_citation_key_is_caught(tmp_path):  # Issue #10 review
    # Only "[n]" is the documented placeholder; a truncated/typo'd single-char
    # key like "[x]" must still be flagged, not masked by the >=2-char shape.
    body = _VALID.replace("definition.\n", "definition. See [x].\n")
    fails = audit_role(_role(tmp_path, body))
    assert any("unresolved citation keys" in f and "'x'" in f for f in fails), fails


def test_out_of_range_citation_is_caught(tmp_path):  # Issue D
    body = _VALID.replace("definition.\n", "definition. See [50].\n")
    fails = audit_role(_role(tmp_path, body))
    assert any("not in Section 14" in f and "50" in f for f in fails), fails


def test_legacy_s_id_token_is_caught(tmp_path):  # PR #43 review (codex P2)
    # Post-migration, only numeric [n] is valid; a stale [S-07]/[S7] in an output
    # file (a partial regen or manual edit) is invisible to the numeric [(\d+)] scan
    # and to _UNRESOLVED_CITE (lowercase only). The residue guard must reject it.
    body = _VALID.replace("definition.\n", "definition. See [S-07] and [S7].\n")
    fails = audit_role(_role(tmp_path, body))
    assert any("legacy S-ID" in f and "[S-07]" in f and "[S7]" in f for f in fails), fails


def test_bare_p_s_markers_are_not_flagged_as_s_id_residue(tmp_path):
    # cto keeps bare [P]/[S] §14 markers (primary/secondary), which carry no digits;
    # the residue guard (\[S-?\d+\]) must not false-fire on them.
    body = _VALID.replace(
        "1. Source one, Pub. https://a (accessed 2026-05-29).\n",
        "1. Source one, Pub. https://a [P] (accessed 2026-05-29).\n",
    ).replace(
        "2. Source two, Pub. https://b (accessed 2026-05-29).\n",
        "2. Source two, Pub. https://b [S] (accessed 2026-05-29).\n",
    )
    fails = audit_role(_role(tmp_path, body))
    assert not any("legacy S-ID" in f for f in fails), fails


def test_section14_count_not_masked_by_earlier_numbered_list(tmp_path):  # Issue A
    # source_count=3, but §14 lists only 1-2. An earlier §8 list 1.-3. would have
    # inflated the old whole-part scan to {1,2,3} and masked the missing source.
    body = """# T
## Part 1

## Section 7. Metrics
**M-01** d. **M-02** d.

## Section 8: Plan
1. first action.
2. second action.
3. third action.

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""
    fails = audit_role(_role(tmp_path, body, source_count=3))
    assert any("Section 14 has 2 entries, expected 3" in f for f in fails), fails


def test_metric_definition_must_live_in_section7(tmp_path):  # Issue E
    # M-02 is bolded in §8 but deleted from §7; it must not count as defined.
    body = """# T
## Part 1

## Section 7. Metrics
**M-01** definition.

## Section 8: Toolkit
**M-02** appears here but is not a §7 definition.

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""
    fails = audit_role(_role(tmp_path, body))
    assert any("M-02 not defined in Section 7" in f for f in fails), fails


def test_metric_definition_accepts_section7_registry_table(tmp_path):
    # cto's §7 defines each metric in a registry table (| M-NN | ... |) rather than a
    # bold heading; a leading-cell M-NN inside §7 counts as defined.
    body = """# T

## Section 7. Metrics
| M-ID | Name |
|---|---|
| M-01 | Alpha |
| M-02 | Beta |

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""
    fails = audit_role(_role(tmp_path, body))
    assert not any("not defined in Section 7" in f for f in fails), fails


def test_metric_definition_accepts_section7_heading(tmp_path):
    # coo's §7 defines each metric under a heading (#### M-NN ...) rather than bold or a
    # registry table; a heading-form M-NN inside §7 counts as defined.
    body = """# T

## Section 7. Metrics
#### M-01 Alpha
Alpha definition text.
#### M-02 Beta
Beta definition text.

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""
    fails = audit_role(_role(tmp_path, body))
    assert not any("not defined in Section 7" in f for f in fails), fails


def test_bare_dora_context_window_is_anchored_at_start(tmp_path):  # Issue B
    # DORA within the first 15 chars: the old negative slice produced an empty
    # context; the fixed slice reports the real surrounding text.
    body = """# T

DORA without disambiguation here.

## Section 7. Metrics
**M-01** d. **M-02** d.

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""
    fails = audit_role(_role(tmp_path, body))
    dora = [f for f in fails if "banned term 'DORA'" in f]
    assert dora and "DORA without" in dora[0], fails


def test_term_rule_flags_bare_but_allows_disambiguated_forms():
    from competency_tools.audit import term_rule_failures

    rules = [{"label": "DORA", "banned": "DORA", "allow_when": ["EU DORA", "DORA (DevOps"]}]
    clean = [("f.md", "We use DORA (DevOps, Four Keys) and EU DORA today.")]
    assert term_rule_failures(rules, clean) == []
    bad = [("f.md", "We track DORA metrics weekly.")]
    fails = term_rule_failures(rules, bad)
    assert len(fails) == 1 and "DORA" in fails[0]


def test_term_rule_allows_long_prefix_disambiguator():
    # Containment, not a fixed window: a disambiguator whose bare term sits at the
    # END (long prefix) must still be excused. A small proximity window false-failed
    # this; e.g. coo's planned "Operational Excellence (OpEx)" (23-char prefix).
    from competency_tools.audit import term_rule_failures

    rules = [{"label": "OpEx", "banned": "OpEx", "allow_when": ["Operational Excellence (OpEx)"]}]
    clean = [("f.md", "We drive Operational Excellence (OpEx) across the org.")]
    assert term_rule_failures(rules, clean) == []
    bad = [("f.md", "We drive OpEx across the org.")]
    assert len(term_rule_failures(rules, bad)) == 1


def test_term_rule_flags_bare_near_a_disambiguated_form():
    # Containment must NOT excuse a genuinely bare term that merely sits near a
    # disambiguated one — the false negative a wide proximity window introduces.
    from competency_tools.audit import term_rule_failures

    rules = [{"label": "DORA", "banned": "DORA", "allow_when": ["EU DORA", "DORA (DevOps"]}]
    txt = [("f.md", "DORA (DevOps, Four Keys) and also bare DORA here.")]
    fails = term_rule_failures(rules, txt)
    assert len(fails) == 1 and "bare DORA" in fails[0]


def test_citation_failures_numeric_and_width():
    from competency_tools.audit import citation_failures

    sec14 = "1. A\n2. B\n3. C\n"
    assert citation_failures(r"^(\d+)\.\s", 3, "see [2] and [3]", sec14) == []
    # 3-digit citation must not be silently dropped (the old \d{1,2} cap)
    big = "".join(f"{i}. e\n" for i in range(1, 110))
    assert citation_failures(r"^(\d+)\.\s", 109, "ref [109]", big) == []
    # dangling citation is reported
    assert any("not in Section 14" in f for f in
               citation_failures(r"^(\d+)\.\s", 3, "ref [9]", sec14))


def test_citation_failures_resolves_decoupled_numeric_ids():
    from competency_tools.audit import citation_failures

    # coo shape: §14 numbered by a decoupled sid via "- **{sid}.**" (53 sits between 29
    # and 30). entry_id_regex reads the bold label; citations resolve against it.
    sec14 = "- **29.** A\n- **53.** B\n- **30.** C\n"
    eid = r"^- \*\*(\d+)\.\*\*\s"
    assert citation_failures(eid, 3, "see [53] and [30]", sec14) == []
    fails = citation_failures(eid, 3, "see [99]", sec14)
    assert any("not in Section 14" in f for f in fails)


def test_texts_of_extracts_part_text_in_order():
    from competency_tools.audit import texts_of

    parts = [("part1.md", "alpha"), ("part2.md", "beta"), ("part3.md", "gamma")]
    assert texts_of(parts) == ["alpha", "beta", "gamma"]
    # the §14 idiom: last part only, still wrapped as the list slice_section expects
    assert texts_of(parts[-1:]) == ["gamma"]
    assert texts_of([]) == []


def test_slice_section_heading_formats():
    from competency_tools.audit import slice_section

    # cio/coo: "## Section 7." (H2), ### subsections inside, ends at "## Section 8."
    cio = "## Section 7. KPIs\n**M-01** x.\n### M-01 detail\nbody\n## Section 8. Plans\nz\n"
    s = slice_section(7, [cio])
    assert "**M-01**" in s and "### M-01 detail" in s and "Section 8" not in s

    # cto: "# 7)" (H1), ## subsections inside, ends at next H1 "# 8)"
    cto = "# 7) KPIs\n**M-01** x.\n## 7.1 table\n**M-02** y.\n# 8) Plans\nz\n"
    s = slice_section(7, [cto])
    assert "**M-01**" in s and "## 7.1 table" in s and "**M-02**" in s and "8) Plans" not in s

    # cpo/ciso: "## 7)" (H2), ### subsections inside, ends at "## 8)"
    cpo = "## 7) KPIs\n**M-01** x.\n### 7.1 table\n**M-02** y.\n## 8) Plans\nz\n"
    s = slice_section(7, [cpo])
    assert "**M-01**" in s and "### 7.1 table" in s and "**M-02**" in s and "8) Plans" not in s

    # §14 is the last section -> runs to EOF
    doc = "## 1) Intro\nx\n## 14) References\n1. A\n2. B\n"
    s = slice_section(14, [doc])
    assert "1. A" in s and "2. B" in s

    # number boundary: section 7 must not match "17)" or "7.1)" subsection-as-start when a
    # real "## 7)" precedes; and "## 17)" alone is not section 7
    assert slice_section(7, ["## 17) Seventeen\nbody\n"]) == ""


def test_slice_section_matches_committed_role_outputs():
    from competency_tools.audit import slice_section

    root = REPO
    for role in ("cto", "cpo", "ciso", "cio"):
        parts = sorted((root / f"{role}-framework" / "output").glob(f"{role}-framework-part*.md"))
        assert parts, f"{role}: no output parts found"
        texts = [p.read_text(encoding="utf-8") for p in parts]
        s7 = slice_section(7, texts)
        assert "M-0" in s7, f"{role}: §7 slice missing metrics (heading not matched?)"
        s14 = slice_section(14, [texts[-1]])
        assert s14.strip(), f"{role}: §14 slice empty (heading not matched?)"


def test_fact_token_residue_regex_matches_any_residue():
    assert _FACT_TOKEN_RESIDUE.findall("ok {{fact:eu-ai-act-annex3-date}} {{fact:x:tag}}") == [
        "{{fact:eu-ai-act-annex3-date}}", "{{fact:x:tag}}"
    ]
    # Mixed-case/malformed tokens (which render's strict _FACT_TOKEN would NOT resolve or raise
    # on) must also be caught, so they can never silently survive into output.
    assert _FACT_TOKEN_RESIDUE.findall("typo {{fact:Eu-AI-Act}}") == ["{{fact:Eu-AI-Act}}"]
    assert _FACT_TOKEN_RESIDUE.findall("no tokens here [itil-4]") == []


def test_fact_token_leaked_into_output_is_caught(tmp_path):
    # An unresolved {{fact:...}} surviving into a rendered output/*.md must be flagged
    # by audit_role (e.g. render was not re-run after a facts file edit, or the file
    # was hand-edited). Mirror the S-ID residue test pattern exactly.
    body = _VALID.replace("definition.\n", "definition. {{fact:eu-ai-act-annex3-date}}.\n")
    fails = audit_role(_role(tmp_path, body))
    assert any("unresolved fact token" in f and "eu-ai-act-annex3-date" in f for f in fails), fails
