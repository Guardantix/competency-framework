import re
from pathlib import Path

from competency_tools.render import render_role

CIO = Path(__file__).resolve().parents[2] / "cio-framework"

# A citation key that survived rendering: lowercase slug, >=2 chars (mirrors the
# audit's _UNRESOLVED_CITE; the single-char "[n]" convention placeholder and the
# uppercase tags like [Inferred]/[UNVERIFIED] are deliberately excluded).
_CITE_SHAPE = re.compile(r"\[[a-z][a-z0-9-]+\]")


def test_render_role_writes_three_parts(tmp_path):
    written = render_role(CIO / "role.yaml")
    assert {p.name for p in written} == {
        "cio-framework-part1-framework-and-crosswalks.md",
        "cio-framework-part2-assessment-and-metrics.md",
        "cio-framework-part3-plans-toolkits-references.md",
    }
    p1 = (CIO / "output" / "cio-framework-part1-framework-and-crosswalks.md").read_text()
    assert p1.count("\n# ") == 0 and p1.startswith("# The World-Class CIO Competency Framework")
    assert "## Section 4. Crosswalk Tables" in p1
    assert "CAP-" not in p1


def test_tight_join_part_uses_single_blank_between_pieces(tmp_path):
    # A part with tight_join: true joins its pieces with a single blank line (the
    # convention some committed oracles use: "---" rules + single blanks between
    # sections), instead of the default two-blank piece separation. Opt-in per part;
    # default-off keeps every existing role (cio) byte-identical.
    import yaml

    from competency_tools.render import render_role

    role_dir = tmp_path / "r-framework"
    (role_dir / "spine").mkdir(parents=True)
    (role_dir / "prose").mkdir()
    (role_dir / "spine" / "sources.yaml").write_text(
        "access_date: 2026-05-29\nintro: x\ngroups: []\n", encoding="utf-8"
    )
    (role_dir / "prose" / "a.md").write_text("# A\n\nbody A\n\n---", encoding="utf-8")
    (role_dir / "prose" / "b.md").write_text("# B\n\nbody B", encoding="utf-8")
    role = {
        "id": "r", "title": "R", "version": "v1", "date": "2026-05-29",
        "citation_style": "numeric", "anchor": "sfia-9",
        "kpi_range": {"prefix": "M", "first": 1, "last": 1},
        "competency_range": {"prefix": "C", "first": 1, "last": 1},
        "source_count": 0, "forbidden_dashes": ["—"],
        "parts": [{"file": "p.md", "banner_id": "bn", "prose": ["a", "b"],
                   "normalize": [], "tight_join": True}],
        "banners": {"bn": "# R\n"},
    }
    (role_dir / "role.yaml").write_text(yaml.safe_dump(role), encoding="utf-8")
    out = render_role(role_dir / "role.yaml")[0].read_text(encoding="utf-8")
    # tight: a single blank line between the two pieces (---\n\n# B), not two
    assert "---\n\n# B" in out
    assert "---\n\n\n# B" not in out


def test_rendered_parts_have_no_unconverted_citation_keys():
    # Issue #10: every source-key token must be converted to its numeric [n]
    # citation at render time; an unconverted key must never reach a board part.
    written = render_role(CIO / "role.yaml")
    for p in written:
        leaked = _CITE_SHAPE.findall(p.read_text(encoding="utf-8"))
        assert leaked == [], f"{p.name} leaked unconverted citation keys: {leaked}"
