"""Regression tests for the audit guards hardened in PR #4 review.

Each test plants one integrity violation that the pre-hardening audit would have
*silently passed* and asserts the guard now catches it. A baseline test proves
the crafted document is otherwise clean, so each failure is attributable.
"""
from __future__ import annotations

from pathlib import Path

import yaml

from competency_tools.audit import audit_role

_BASE_ROLE = {
    "id": "t",
    "title": "T",
    "version": "v1.0",
    "date": "2026-05-29",
    "citation_style": "numeric",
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
    cfg = {**_BASE_ROLE, **overrides}
    (tmp_path / "output").mkdir(parents=True, exist_ok=True)
    (tmp_path / "output" / "part1.md").write_text(body, encoding="utf-8")
    role_yaml = tmp_path / "role.yaml"
    role_yaml.write_text(yaml.safe_dump(cfg), encoding="utf-8")
    return role_yaml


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
    assert any("M-02 not defined in bold in Section 7" in f for f in fails), fails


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


def test_citation_failures_numeric_and_s_id_and_width():
    from competency_tools.audit import citation_failures

    sec14 = "1. A\n2. B\n3. C\n"
    assert citation_failures("numeric", r"^(\d+)\.\s", 3, "see [2] and [3]", sec14) == []
    # S-ID style resolves against an (S-N)-labelled numbered list
    sec14b = "1. (S-1) A\n2. (S-2) B\n"
    assert citation_failures("s-id-padded", r"^(\d+)\.\s", 2, "see [S-01] and [S-02]", sec14b) == []
    # 3-digit citation must not be silently dropped (the old \d{1,2} cap)
    big = "".join(f"{i}. e\n" for i in range(1, 110))
    assert citation_failures("numeric", r"^(\d+)\.\s", 109, "ref [109]", big) == []
    # dangling citation is reported
    assert any("not in Section 14" in f for f in
               citation_failures("numeric", r"^(\d+)\.\s", 3, "ref [9]", sec14))
