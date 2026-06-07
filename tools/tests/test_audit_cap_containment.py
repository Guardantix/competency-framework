from competency_tools.audit import _residue_failures, audit_role, containment_failures
from tests.conftest import REPO

CIO = REPO / "cio-framework"


def test_cap_token_in_shared_is_flagged():
    # Inject a CAP- token directly into the real _shared/ dir and confirm audit flags it.
    # (Must be the real dir: audit_role resolves _shared from role.yaml, not a tmp path.)
    shared = CIO / "_shared"
    target = shared / "_cap_leak_probe.md"
    target.write_text("leak CAP-strategy-translation here\n", encoding="utf-8")
    try:
        failures = audit_role(CIO / "role.yaml")
        assert any("CAP-" in f and "_shared" in f for f in failures)
    finally:
        target.unlink()


def test_residue_failures_flags_all_three_patterns_with_context():
    # One scanner, all three residue patterns; the destination noun is parameterized.
    out = _residue_failures("part1.md", "x CAP-foo [S-07] {{fact:bar}} y", "output")
    assert any("CAP-* token leaked into output" in f and "part1.md" in f for f in out)
    assert any("legacy S-ID" in f and "[S-07]" in f and "output" in f for f in out)
    assert any("unresolved fact token" in f and "bar" in f and "output" in f for f in out)
    shared = _residue_failures("_shared/v.md", "x CAP-y z", "contract view")
    assert any("CAP-* token leaked into contract view" in f for f in shared)
    assert _residue_failures("part1.md", "all clean here", "output") == []


def test_containment_failures_scans_both_parts_and_shared(tmp_path):
    # The single guard that the divergent loops used to split: a fact-token leak in a
    # board part AND a CAP- leak in a _shared view must both surface from one call.
    (tmp_path / "_shared").mkdir()
    (tmp_path / "_shared" / "view.md").write_text("contract has CAP-leak\n", encoding="utf-8")
    out = containment_failures([("part1.md", "body {{fact:oops}}")], tmp_path)
    assert any("part1.md" in f and "fact token" in f and "output" in f for f in out)
    assert any("_shared/view.md" in f and "CAP-" in f and "contract view" in f for f in out)
    # No _shared dir -> parts only, no crash.
    assert containment_failures([("p.md", "clean")], tmp_path / "nope") == []
