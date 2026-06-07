# tools/tests/test_qa_fix.py
import pytest

from competency_tools import qa
from tests._qa import (
    _ev,
    _internal_findings,
    _prep_clean_for_fix,
    _write_findings,
    ok_sources,
    write_fixture_role,
)


@pytest.fixture(autouse=True)
def _frozen_clock(frozen_now):
    """Freeze qa's clock (the shared conftest `frozen_now`) for every test in this module.
    Originally one autouse opt-in atop the monolithic test_qa.py (issue #77); re-declared
    verbatim in each file by the #89 split. Inert for tests that never resolve qa.checks._now;
    load-bearing wherever a test drives validate_run / apply_fix, since the date-window,
    future-date, and verified-month checks all read the frozen 2026-06-02."""


def test_apply_fix_inserts_claim_tag_at_clause_end(tmp_path):
    # The new `claim` kind shares the `stat` insertion path: qa-fix splices the freshness
    # tag at the claim's clause end (before the terminating citation), never as a tag
    # replacement.
    prose = "Filers must report within four business days of the determination [pci-dss].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    assert [p.kind for p in wl.prose_claims] == ["claim"]
    pc = wl.prose_claims[0]
    assert pc.insert_at is not None
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": pc.id, "status": "changed", "observed": "window changed", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]", "anchor": pc.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert ("four business days of the determination "
            "[Volatile - verified June 2026, reverify before use] [pci-dss].") in text
    assert pc.id in result["applied"]


def test_apply_fix_inserts_stat_tag_and_rerenders(tmp_path):
    role_yaml = _prep_clean_for_fix(tmp_path)
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    # PC-001 (changed stat) -> Volatile tag inserted right after the stat anchor
    assert "30% of firms in 2025 [Volatile - verified June 2026, reverify before use]" in text
    assert "PC-001" in result["applied"]
    # PC-002 proposes the same UNVERIFIED tag it already has -> no-op skip
    assert "PC-002" in result["skipped"]
    # output was re-rendered from the mutated prose
    assert (tmp_path / "output" / "p.md").exists()


def test_apply_fix_restamps_volatile_tag(tmp_path):
    prose = "AI Act timeline [Volatile - verified March 2026, reverify before use].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "still holds", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]",
             "anchor": "[Volatile - verified March 2026, reverify before use]"},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert "verified June 2026" in text and "March 2026" not in text  # re-stamped in place
    assert "PC-001" in result["applied"]


def test_apply_no_double_tag_on_changed_stat(tmp_path):
    # End-to-end repeat-cycle guard (Codex PR #30 review): an already-tagged stat must end
    # up with exactly ONE freshness tag after qa-fix, never two adjacent ones. The stat is
    # subsumed by its adjacent tag at scan time, so the lone prose claim is the tag re-stamp.
    prose = "Adoption hit 30% [Volatile - verified March 2026, reverify before use] in 2025.\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    assert [p.kind for p in wl.prose_claims] == ["volatile-tag"]  # the stat is subsumed
    pc = wl.prose_claims[0]
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": pc.id, "status": "ok", "observed": "still holds", "evidence": _ev(),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]", "anchor": pc.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert text.count("[Volatile") == 1  # one freshness tag, never two adjacent ones
    assert "verified June 2026" in text and "March 2026" not in text


def test_apply_fix_stat_tag_lands_at_clause_end_not_in_grown_anchor(tmp_path):
    # Codex PR #30 review: when a repeated stat forces unique_anchor to grow rightward past
    # the claim, the tag must still splice at the stat's clause end (insert_at), never at
    # the grown anchor end — otherwise qa-fix lands mid-word in the disambiguation context.
    prose = (
        "Closure rate hit 80%.\n\n    - Result: Alpha follows here.\n"
        "Closure rate hit 80%.\n\n    - Result: Beta follows here.\n"
    )
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    first, second = wl.prose_claims  # two stat claims, one per repeated 80%
    assert first.kind == "stat" and first.insert_at is not None
    assert first.insert_at < len(first.anchor)  # anchor grew right past the clause
    tag = "[Volatile - verified June 2026, reverify before use]"
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": first.id, "status": "changed", "observed": "drifted", "evidence": _ev(),
             "proposed_tag": tag, "anchor": first.anchor},
            {"id": second.id, "status": "ok", "observed": "holds", "evidence": _ev(),
             "proposed_tag": None, "anchor": second.anchor},
        ],
    )
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    text = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    assert first.id in result["applied"]
    assert f"Closure rate hit 80%. {tag}\n\n    - Result: Alpha follows here." in text  # at clause end
    assert "Result: A [Volatile" not in text  # the bug: tag appended after the grown 'A'


def test_apply_fix_fails_closed_on_stale_inputs(tmp_path):
    role_yaml = _prep_clean_for_fix(tmp_path)
    (tmp_path / "prose" / "sec.md").write_text(
        "Adoption reached 30% of firms in 2025 [pci-dss]. extra\n", encoding="utf-8")
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("changed since qa-prep" in p for p in problems)
    # nothing was written
    assert not (tmp_path / "output" / "p.md").exists()


def test_apply_fix_rolls_back_on_render_failure(tmp_path, monkeypatch):
    role_yaml = _prep_clean_for_fix(tmp_path)
    before_prose = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")

    def boom(*_):
        raise RuntimeError("render exploded")

    monkeypatch.setattr(qa.fix, "render_role", boom)
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("rolled back" in p for p in problems)
    # prose restored byte-for-byte; no output left behind
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before_prose
    assert not (tmp_path / "output" / "p.md").exists()


def test_apply_fix_rolls_back_shared_views_on_render_failure(tmp_path, monkeypatch):
    # render_role also re-renders _shared/*.md (for roles with contract_views). A render
    # that mutates a shared view and THEN fails must have that view restored by rollback.
    role_yaml = _prep_clean_for_fix(tmp_path)
    shared = tmp_path / "_shared"
    shared.mkdir(exist_ok=True)
    (shared / "competencies.md").write_text("ORIGINAL VIEW\n", encoding="utf-8")
    before_prose = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")

    def boom_after_shared(*_):
        (shared / "competencies.md").write_text("MUTATED BY RENDER\n", encoding="utf-8")
        raise RuntimeError("render exploded after writing a shared view")

    monkeypatch.setattr(qa.fix, "render_role", boom_after_shared)
    ok, problems = qa.apply_fix(role_yaml)
    assert ok is False
    assert any("rolled back" in p for p in problems)
    # the mutated _shared view is restored byte-for-byte, not left half-written
    assert (shared / "competencies.md").read_text(encoding="utf-8") == "ORIGINAL VIEW\n"
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before_prose


def test_apply_fix_never_tags_internal_claim(tmp_path):
    # End-to-end safety: an internal value whose anchor still matches uniquely is left
    # byte-for-byte untouched by qa-fix (proposed_tag null is enforced for internal, so no
    # freshness/[UNVERIFIED] tag is ever spliced into canonical prose).
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, observed="hypothetical interview-case figure")
    before = (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8")
    ok, result = qa.apply_fix(role_yaml)
    assert ok, result
    assert (tmp_path / "prose" / "sec.md").read_text(encoding="utf-8") == before  # untouched
    assert "PC-001" not in result["applied"]
