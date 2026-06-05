import pytest

from competency_tools.render import apply_facts


def test_apply_facts_value_and_tag_variants():
    fm = {"d": ("2 December 2027", "[Volatile - verified June 2026, reverify before use]")}
    assert apply_facts("applies from {{fact:d}}.", fm) == "applies from 2 December 2027."
    assert apply_facts("date {{fact:d}} {{fact:d:tag}}", fm) == (
        "date 2 December 2027 [Volatile - verified June 2026, reverify before use]"
    )


def test_apply_facts_no_tokens_is_identity():
    assert apply_facts("plain text [itil-4]", {}) == "plain text [itil-4]"


def test_apply_facts_raises_on_unknown_id():
    with pytest.raises(ValueError) as exc:
        apply_facts("bad {{fact:nope}}", {})
    assert "nope" in str(exc.value)
