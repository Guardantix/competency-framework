# tools/tests/test_qa_validate.py
import pytest

from competency_tools import qa
from tests._qa import (
    _clean_findings,
    _ev,
    _internal_findings,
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


def test_validate_run_passes_clean(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    # freeze "now" so the future-check is stable
    assert qa.validate_run(role_yaml) == []


def test_validate_run_input_freshness_catches_prose_edit(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    (tmp_path / "prose" / "sec.md").write_text("totally different\n", encoding="utf-8")
    problems = qa.validate_run(role_yaml)
    assert any("prose/sec.md changed" in p for p in problems)


def test_validate_run_source_scope_ignores_prose_edit(tmp_path):
    # A --scope sources run never scans prose, so its manifest omits prose; editing
    # unrelated prose between qa-prep and qa-report must NOT reject the run (the inverse
    # of the tiered-scope freshness check above).
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml, scope="sources"),
                      tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "v4.x now effective",
             "evidence": _ev(), "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "current",
             "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[],  # source-only worklist has no prose claims
    )
    (tmp_path / "prose" / "sec.md").write_text("totally different\n", encoding="utf-8")
    assert qa.validate_run(role_yaml) == []


def test_validate_run_completeness_and_fabrication(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # drop nist-csf (incomplete), duplicate pci-dss, add a fabricated key
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "pci-dss", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
            {"key": "ghost", "status": "ok", "evidence": _ev(), "proposed_tag": None, "observed": ""},
        ],
        prose_claims=[],
    )
    problems = qa.validate_run(role_yaml)
    assert any("nist-csf missing" in p for p in problems)
    assert any("pci-dss" in p and "duplicated" in p for p in problems)
    assert any("ghost" in p and "unknown source" in p for p in problems)
    assert any("PC-001 missing" in p for p in problems)


def test_check_evidence_and_tag_shape(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # pci-dss is deep+ok but has NO evidence; nist-csf has a malformed tag
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": [], "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[Volatile - June 2026]"},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("pci-dss" in p and "no evidence" in p for p in problems)       # deep ok needs evidence
    assert any("nist-csf" in p and "malformed proposed_tag" in p for p in problems)


def test_check_date_consistency(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # tag says June 2026 but verified_at is May 2026 -> month mismatch;
    # also an evidence fetched_at AFTER verified_at
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "changed", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[Volatile - verified June 2026, reverify before use]"},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T23:00:00Z"),
             "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "unverifiable", "observed": "",
             "evidence": _ev("2026-05-10T10:00:00Z"),
             "proposed_tag": "[UNVERIFIED - confirm before use]",
             "anchor": "[UNVERIFIED - confirm before use]"},
        ],
        verified_at="2026-05-10T12:00:00Z",
    )
    problems = qa.validate_run(role_yaml)
    assert any("Volatile tag month" in p and "pci-dss" in p for p in problems)
    assert any("after verified_at" in p and "nist-csf" in p for p in problems)


def test_check_status_tag_binding_rejects_null_on_failed_verification(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            # PC-002 is an existing UNVERIFIED tag the agent now finds 'changed' but proposes no tag
            {"id": "PC-002", "status": "changed", "observed": "drifted", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("PC-002" in p and "status changed requires" in p for p in problems)


def test_check_date_consistency_rejects_naive_timestamps(tmp_path):
    # A timestamp without a timezone parses to a naive datetime; comparing it to the
    # tz-aware `now`/verified_at would raise TypeError (not ValueError) and crash qa-report.
    # validate_run must instead fail closed with a clean schema problem.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # naive verified_at (no trailing Z) -> caught early, no crash
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
        verified_at="2026-06-01T15:10:00",  # <- no timezone
    )
    problems = qa.validate_run(role_yaml)
    assert any("verified_at" in p and "timezone-aware" in p for p in problems)
    # a naive evidence fetched_at is likewise a clean problem, not a crash
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "",
             "evidence": [{"url": "https://example.org/x", "quote": "q",
                           "fetched_at": "2026-06-01T14:00:00"}],  # <- no timezone
             "proposed_tag": None},
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
        ],
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("pci-dss" in p and "fetched_at" in p and "timezone-aware" in p for p in problems)


def test_check_status_tag_binding_rejects_tag_on_verified_ok(tmp_path):
    # A claim the agent confirmed as ok must carry no proposed_tag (the only exception is a
    # volatile-tag re-stamp). Otherwise qa-fix would stamp a false warning onto a held claim.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _write_findings(
        tmp_path,
        sources=[
            {"key": "pci-dss", "status": "ok", "observed": "", "evidence": _ev(), "proposed_tag": None},
            # an ok source wrongly carrying a tag
            {"key": "nist-csf", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]"},
        ],
        prose_claims=[
            # an ok stat wrongly carrying a tag
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": "[UNVERIFIED - confirm before use]", "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("nist-csf" in p and "requires no proposed_tag" in p for p in problems)
    assert any("PC-001" in p and "requires no proposed_tag" in p for p in problems)


def test_render_report_summarizes(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _clean_findings(tmp_path)
    fnd = qa.load_findings(tmp_path / "_scratch" / qa.FINDINGS_NAME)
    report = qa.render_report(wl, fnd)
    assert "# QA research report: t" in report
    assert "pci-dss" in report and "[1]" in report            # source row with label
    assert "changed" in report                                # status surfaced
    assert "PC-002" in report                                 # flagged prose claim listed
    assert "Most important to reverify" in report


def test_top_reverify_surfaces_redirected_source():
    # Codex PR #30 review: `redirected` is a non-ok source status that check_status_tag_binding
    # requires a tag for, so the one-screen "Most important to reverify" summary must surface
    # it rather than fall through to "nothing flagged".
    fnd = qa.Findings(
        role="t", verified_at="2026-06-01T15:10:00Z",
        sources=[qa.SourceFinding(key="nist-csf", status="redirected",
                                  observed="301 to a new path", evidence=[],
                                  proposed_tag=qa.UNVERIFIED_TAG)],
        prose_claims=[])
    line = qa.checks._top_reverify(fnd)
    assert "nist-csf" in line and "redirected" in line and "nothing flagged" not in line


def test_cli_qa_prep_then_report(tmp_path, monkeypatch):
    # Build a role tree the CLI can resolve as REPO/<id>-framework/role.yaml by
    # pointing REPO at tmp_path via the package's module global.
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    assert cli.main(["qa-prep", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-worklist.yaml").exists()
    # craft passing findings, freeze clock, run qa-report
    _clean_findings(role_dir)
    assert cli.main(["qa-report", "t"]) == 0
    assert (role_dir / "_scratch" / "_qa-research-report.md").exists()


def test_cli_qa_report_fails_on_stale(tmp_path, monkeypatch):
    import competency_tools.cli as cli
    role_dir = tmp_path / "t-framework"
    write_fixture_role(role_dir)
    monkeypatch.setattr(cli, "REPO", tmp_path)
    cli.main(["qa-prep", "t"])
    _clean_findings(role_dir)
    (role_dir / "prose" / "sec.md").write_text("changed\n", encoding="utf-8")
    assert cli.main(["qa-report", "t"]) == 1


# --- claim_class: external | internal (issue #32) -------------------------------------
# A prose `stat`/`claim` may be an EXTERNAL benchmark (verify live) or an INTERNAL,
# non-web framework value — a target the framework sets ("target 100% for privileged
# accounts"), a worked-example result ("63%"), or an illustrative/hypothetical figure
# ("the Board cuts the budget by 20%"). The scanner cannot tell them apart syntactically
# (an external 22% and an internal 100% can share one sentence), so the agent declares it
# via `claim_class` and validate_run enforces the consequences: an `internal` value must
# carry status ok, proposed_tag null, and NO web evidence (so qa-fix can never stamp a
# freshness/[UNVERIFIED] tag into canonical prose, and the agent never improvises a quote).


def test_internal_claim_passes_clean_without_evidence(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # internal value: ok + null tag + NO evidence + an observed note -> clean run, and the
    # deep-tier evidence requirement does NOT apply (it is a non-web claim).
    _internal_findings(tmp_path, observed="internal worked-example result for M-08")
    assert qa.validate_run(role_yaml) == []


def test_internal_claim_requires_null_tag(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, proposed_tag="[UNVERIFIED - confirm before use]")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "proposed_tag null" in p for p in problems)


def test_internal_claim_requires_ok_status(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # status unverifiable + [UNVERIFIED] would satisfy the status<->tag binding, but an
    # internal value is never a failed web verification -> claim_class guard rejects it.
    _internal_findings(tmp_path, status="unverifiable",
                       proposed_tag="[UNVERIFIED - confirm before use]")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "status ok" in p for p in problems)


def test_internal_claim_forbids_evidence(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # attaching a web quote to an internal value is exactly the improvised-evidence
    # anti-pattern this guard exists to stop.
    _internal_findings(tmp_path, evidence=_ev())
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "evidence" in p for p in problems)


def test_internal_claim_requires_observed(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, observed="")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "internal" in p and "observed" in p for p in problems)


def test_claim_class_not_allowed_on_tag_kind(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    # PC-002 is an unverified-tag (a re-stamp), not a web/internal-value distinction.
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": "PC-001", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "30% of firms in 2025"},
            {"id": "PC-002", "status": "ok", "observed": "", "evidence": _ev(),
             "proposed_tag": None, "anchor": "[UNVERIFIED - confirm before use]",
             "claim_class": "internal"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any("PC-002" in p and "claim_class" in p and "unverified-tag" in p for p in problems)


def test_unknown_claim_class_rejected(tmp_path):
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, claim_class="bogus")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "claim_class" in p and "bogus" in p for p in problems)


def test_internal_class_rejected_on_claim_kind(tmp_path):
    # codex PR #36 review: a `claim` is external by construction (scan_prose_claims emits it
    # only when the clause cites a claim_anchor source), so it must not be markable `internal`
    # — that would exempt a dated SEC/IBM-style figure from live verification. Only a `stat`
    # may be internal. Here PC-001 is a `claim` (a regulatory window citing pci-dss); marking
    # it internal is rejected, even though it satisfies the status/tag/evidence shape.
    prose = "Filers must report within four business days of the determination [pci-dss].\n"
    role_yaml = write_fixture_role(tmp_path, prose=prose)
    wl = qa.build_worklist(role_yaml)
    qa.write_worklist(wl, tmp_path / "_scratch" / qa.WORKLIST_NAME)
    assert [p.kind for p in wl.prose_claims] == ["claim"]  # PC-001 is a claim, not a stat
    pc = wl.prose_claims[0]
    _write_findings(
        tmp_path,
        sources=ok_sources(),
        prose_claims=[
            {"id": pc.id, "status": "ok", "observed": "internal window", "evidence": [],
             "proposed_tag": None, "anchor": pc.anchor, "claim_class": "internal"},
        ],
    )
    problems = qa.validate_run(role_yaml)
    assert any(pc.id in p and "internal" in p and "claim" in p for p in problems)


def test_external_claim_class_still_requires_evidence(tmp_path):
    # The check_evidence exemption is internal-ONLY: an explicit `claim_class: external` is a
    # web-verifiable benchmark, so a deep-tier external stat with no evidence must still fail.
    # This locks the exemption boundary — broadening the qa.py guard from `== "internal"` to
    # set-membership (or adding `external` to it) would let this finding skip live verification,
    # and that regression must break a test rather than pass silently.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, claim_class="external", observed="external benchmark")
    problems = qa.validate_run(role_yaml)
    assert any("PC-001" in p and "no evidence" in p for p in problems)


def test_external_claim_class_passes_with_evidence(tmp_path):
    # The valid external path: an explicit `claim_class: external` stat verified live (status
    # ok + evidence + null tag) passes clean, exactly like the default (absent) behavior.
    role_yaml = write_fixture_role(tmp_path)
    qa.write_worklist(qa.build_worklist(role_yaml), tmp_path / "_scratch" / qa.WORKLIST_NAME)
    _internal_findings(tmp_path, claim_class="external", evidence=_ev(),
                       observed="external benchmark verified live")
    assert qa.validate_run(role_yaml) == []
