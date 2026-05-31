from pathlib import Path

from competency_tools.shared_views import render_shared_views

CIO = Path(__file__).resolve().parents[2] / "cio-framework"


def test_render_shared_views_writes_three_contract_files():
    written = render_shared_views(CIO / "role.yaml")
    assert {p.name for p in written} == {"competencies.md", "kpi-registry.md", "sources.md"}


def test_competencies_view_has_every_id_and_orchestration_metadata():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "competencies.md").read_text(encoding="utf-8")
    # every locked competency id + name resolves
    for n in range(1, 15):
        assert f"### C-{n:02d} " in txt, f"missing C-{n:02d} heading"
    # four domain blurbs
    for d in ("Domain A", "Domain B", "Domain C", "Domain D"):
        assert d in txt
    # orchestration metadata the issue requires we not lose
    assert "Domain-to-agent assignment" in txt
    assert "Overlap-resolution summary" in txt
    # capability ids are an internal spine concern; never surfaced on the contract view
    assert "CAP-" not in txt


def test_competency_provenance_candidate_numbers_survive():
    # provenance carries the originating candidate number; an unquoted "#N" in the
    # spine YAML would be parsed as a comment and silently dropped from the view.
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "competencies.md").read_text(encoding="utf-8")
    assert "Absorbs candidate #1." in txt
    assert "Absorbs candidate #9." in txt


def test_kpi_view_has_every_metric_and_dora_and_worked_examples():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "kpi-registry.md").read_text(encoding="utf-8")
    for n in range(1, 32):
        assert f"| M-{n:02d} |" in txt, f"missing M-{n:02d} row"
    assert "DORA (DevOps, Four Keys)" in txt
    assert "Suggested worked examples" in txt
    assert "CAP-" not in txt


def test_sources_view_numbers_every_source_and_keeps_orchestrator_notes():
    render_shared_views(CIO / "role.yaml")
    txt = (CIO / "_shared" / "sources.md").read_text(encoding="utf-8")
    # contiguous [1]..[49] numbered entries, reproducing the committed numerals
    for n in (1, 9, 25, 49):
        assert f"\n{n}. " in txt, f"missing source entry {n}"
    # DORA disambiguation pins the two collision sources by number
    assert "source [9] is" in txt
    assert "source [25] is" in txt
    # orchestrator hand-off metadata preserved
    assert "NOTES (orchestrator" in txt
    assert "CAP-" not in txt


def test_shared_views_are_idempotent():
    first = (CIO / "_shared" / "sources.md")
    render_shared_views(CIO / "role.yaml")
    a = first.read_text(encoding="utf-8")
    render_shared_views(CIO / "role.yaml")
    b = first.read_text(encoding="utf-8")
    assert a == b


def test_render_archetypes_view_lists_every_id_and_model():
    from competency_tools.models import load_archetypes
    from competency_tools.shared_views import render_archetypes_view

    fix = Path(__file__).parent / "fixtures"
    arch = load_archetypes(fix / "mini_archetypes.yaml")
    out = render_archetypes_view(arch, {"preamble": "Two archetypes."})
    assert "Two archetypes." in out
    assert "Mini Archetypes" in out
    assert "### A-01 The Builder" in out and "### A-02 The Scaler" in out
    assert "CAP-" not in out
    assert "A small archetype set for tests." in out  # intro now rendered
