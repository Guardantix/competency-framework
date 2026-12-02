import pytest

from competency_tools.models import load_sources
from competency_tools.render import apply_citations, normalize_section4, render_references
from tests.conftest import FIXTURES


def test_render_references_format():
    s = load_sources(FIXTURES / "mini_sources.yaml")
    out = render_references(s)
    assert out.startswith("## 14) References\n\nNumbered endnotes, grouped by type.\n")
    assert (
        "### Group One\n\n1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4"
        " (accessed 2026-05-29). Current generation."
    ) in out
    assert "### Group Two\n\n2. TOGAF Standard, 10th Edition, The Open Group." in out


def test_apply_citations_maps_keys_to_numbers():
    nm = {"itil-4": 1, "togaf-10th": 2}
    text = "Use ITIL [itil-4] and TOGAF [togaf-10th]; keep [Inferred] and [UNVERIFIED]."
    assert apply_citations(text, nm) == "Use ITIL [1] and TOGAF [2]; keep [Inferred] and [UNVERIFIED]."


def test_apply_citations_raises_on_unknown_key():
    # A misspelled/stale citation key must fail at render time, not survive as a
    # literal [key] in the board doc (issue #10 — repo no-silent-failure posture).
    nm = {"itil-4": 1}
    with pytest.raises(ValueError) as exc:
        apply_citations("Good [itil-4], typo [itil-5].", nm)
    assert "itil-5" in str(exc.value)
    assert "itil-4" not in str(exc.value)  # resolved keys are not reported


def test_apply_citations_preserves_n_convention_placeholder():
    # "[n]" is the documented citation-style placeholder (Section 7 convention
    # note), not a citation key: it is left untouched and must not raise.
    nm = {"itil-4": 1}
    assert apply_citations("Cited as [n], e.g. [itil-4].", nm) == "Cited as [n], e.g. [1]."


def test_apply_citations_raises_on_single_char_typo():
    # Only "[n]" is exempt. Any OTHER single-char lowercase bracket (e.g. a
    # truncated/typo'd key) must still fail fast, not slip through as a literal.
    with pytest.raises(ValueError) as exc:
        apply_citations("metric [x] target", {})
    assert "sources: x" in str(exc.value)


def test_normalize_section4_collapses_header():
    raw = "#### Section 4: Crosswalk Tables\n\nbody line\n"
    assert normalize_section4(raw) == "## Section 4. Crosswalk Tables\n\nbody line"


def test_format_citation_numeric():
    from competency_tools.render import format_citation

    assert format_citation(7) == "[7]"
    assert format_citation(109) == "[109]"


def test_render_references_default_matches_cio_shape():
    s = load_sources(FIXTURES / "mini_sources.yaml")
    out = render_references(s)  # no ref_cfg -> default numbered grouped
    assert (
        "### Group One\n\n1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4"
        " (accessed 2026-05-29). Current generation."
    ) in out


def test_render_references_s_id_template():
    s = load_sources(FIXTURES / "mini_sources.yaml")
    cfg = {"grouped": True, "entry_template": "{n}. (S-{n}) {title}. {url} [S] Accessed {date}."}
    out = render_references(s, cfg)
    expected = (
        "1. (S-1) ITIL 4. https://www.peoplecert.org/itil-4"
        " [S] Accessed 2026-05-29. Current generation."
    )
    assert expected in out


def test_render_references_configurable_section_and_group_chrome():
    # cto/cpo shape: "# 14) References" (or "## 14) References") + bold group labels,
    # not cio's "## Section 14. References" + "### {name}". Both are config now.
    s = load_sources(FIXTURES / "mini_sources.yaml")
    cfg = {
        "section_heading": "# 14) References",
        "group_heading": "**{name}**",
        "entry_template": "{n}. {title}",
    }
    out = render_references(s, cfg)
    assert out.startswith("# 14) References\n")
    assert "**Group One**" in out and "### Group One" not in out
    assert "## Section 14. References" not in out


def test_render_references_chrome_defaults_reproduce_cio():
    # No references block -> the canonical "## 14)" section heading and ### group label.
    s = load_sources(FIXTURES / "mini_sources.yaml")
    out = render_references(s)
    assert out.startswith("## 14) References\n")
    assert "### Group One" in out


def test_render_references_bulleted_ungrouped_template():
    s = load_sources(FIXTURES / "mini_sources.yaml")
    cfg = {"grouped": False, "entry_template": "- **[S{n}]** {title}, {publisher}. {url}"}
    out = render_references(s, cfg)
    expected = (
        "- **[S1]** ITIL 4, PeopleCert (Axelos)."
        " https://www.peoplecert.org/itil-4 Current generation."
    )
    assert expected in out
    assert "### Group One" not in out  # ungrouped: no group headings


def test_terminate_title_appends_period_only_when_missing():
    from competency_tools.render import _terminate_title

    # Bare canonical titles synced from the shared facts library (no trailing punctuation)
    # gain a period so a "{title_terminated} {url}" template does not run into the URL.
    assert _terminate_title("NIST AI RMF (AI 100-1), January 2023") == (
        "NIST AI RMF (AI 100-1), January 2023."
    )
    assert _terminate_title("EU AI Act (Regulation (EU) 2024/1689)") == (
        "EU AI Act (Regulation (EU) 2024/1689)."
    )
    # Already-terminated titles are a byte-exact no-op, including a period tucked inside a
    # closing quote/paren (coo's locally authored quoted titles) and ! / ? terminators.
    assert _terminate_title("TOGAF Standard, 10th Edition, The Open Group.") == (
        "TOGAF Standard, 10th Edition, The Open Group."
    )
    assert _terminate_title('ASQ, "What Is Six Sigma? / Lean Six Sigma."') == (
        'ASQ, "What Is Six Sigma? / Lean Six Sigma."'
    )
    assert _terminate_title("A claim!") == "A claim!"
    assert _terminate_title("Is it so?") == "Is it so?"


def test_render_references_title_terminated_template():
    # cpo/ciso/coo shape: "{title_terminated} {url}" — the template owns no separator, so the
    # title must end in punctuation. A bare title gains a period; a period-ending one does not.
    s = load_sources(FIXTURES / "mini_sources.yaml")
    cfg = {"grouped": True, "entry_template": "{n}. {title_terminated} {url}"}
    out = render_references(s, cfg)
    # Both fixture titles are bare (no trailing punctuation) -> each gains a single period.
    assert "1. ITIL 4. https://www.peoplecert.org/itil-4" in out          # "ITIL 4" -> "ITIL 4."
    assert "2. TOGAF Standard, 10th Edition. https://" in out             # "...Edition" -> "...Edition."
    assert "ITIL 4.. " not in out  # no double period (no-op cases covered by _terminate_title test)


def test_render_references_marker_template():
    # cto oracle shape: each source carries a per-entry marker ([P] primary / [S] secondary)
    # threaded into the §14 entry. The marker is a per-source datum, not a fixed literal.
    s = load_sources(FIXTURES / "mini_sources_marker.yaml")
    cfg = {
        "grouped": True,
        "section_heading": "# 14) References",
        "group_heading": "**{name}**",
        "entry_template": "{n}. (S-{sid}) {title}. {url} {marker} Accessed {date}.",
    }
    out = render_references(s, cfg)
    assert "1. (S-1) Alpha. https://example.org/a [P] Accessed 2026-05-29." in out
    assert "2. (S-7) Bravo. https://example.org/b [S] Accessed 2026-05-29." in out


def test_render_references_marker_defaults_empty_for_cio():
    # cio-safe: a source with no marker field + a template that omits {marker} renders
    # byte-identically to before (default empty marker, never interpolated).
    s = load_sources(FIXTURES / "mini_sources.yaml")
    out = render_references(s)
    assert (
        "1. ITIL 4, PeopleCert (Axelos). https://www.peoplecert.org/itil-4"
        " (accessed 2026-05-29). Current generation."
    ) in out
    assert "[P]" not in out and "[S]" not in out


def test_render_references_group_heading_blanks_default_one():
    # cio default: one blank line after each §14 group heading before its entries.
    s = load_sources(FIXTURES / "mini_sources.yaml")
    assert "### Group One\n\n1. ITIL 4" in render_references(s)


def test_render_references_group_heading_blanks_zero():
    # coo convention: §14 entries butt directly against the group heading (0 blanks).
    out = render_references(load_sources(FIXTURES / "mini_sources.yaml"), {"group_heading_blanks": 0})
    assert "### Group One\n1. ITIL 4" in out


def test_load_sources_blank_or_missing_ref_note():
    # A migrating role may write `ref_note:` (explicit null) or omit it. load_sources' null
    # filter drops the key; ref_note's "" default must absorb that without a TypeError, and
    # the renderer must emit no trailing note (entry ends at the access-date parenthetical).
    s = load_sources(FIXTURES / "mini_sources_null_refnote.yaml")
    assert all(src.ref_note == "" for src in s.iter_sources())
    out = render_references(s)
    assert "1. Alpha, Pub A. https://example.org/a (accessed 2026-05-29).\n" in out + "\n"
    assert "(accessed 2026-05-29). " not in out  # no note appended


def test_number_map_uses_explicit_sid_when_present():
    # Decoupled sid (coo-style path): key -> sid, not list position.
    s = load_sources(FIXTURES / "mini_sources_sid.yaml")
    assert s.number_map() == {"alpha": 3, "bravo": 1, "charlie": 2}
    # No sid anywhere -> unchanged key -> position.
    plain = load_sources(FIXTURES / "mini_sources.yaml")
    assert plain.number_map() == {"itil-4": 1, "togaf-10th": 2}


def test_decoupled_sid_renders_and_cites_consistently():
    # coo path: the number is decoupled from list position (sid), rendered as numeric.
    # list numeral can stay positional while the citation number is the sid; the inline
    # token and the §14 label agree end-to-end.
    s = load_sources(FIXTURES / "mini_sources_sid.yaml")  # alpha sid3, bravo sid1, charlie sid2
    cfg = {"grouped": False, "entry_template": "- **{sid}.** {title}, {publisher}. {url}"}
    refs = render_references(s, cfg)
    assert "- **3.** Alpha, Pub A. https://example.org/a" in refs  # sid 3
    assert "- **2.** Charlie, Pub C. https://example.org/c" in refs  # sid 2

    inline = apply_citations("see [alpha] and [charlie]", s.number_map())
    assert inline == "see [3] and [2]"

    from competency_tools.audit import citation_failures

    assert citation_failures(r"^- \*\*(\d+)\.\*\*\s", 3, inline, refs) == []


def test_apply_citations_raises_on_positional_token():
    with pytest.raises(ValueError) as exc:
        apply_citations("stale [7] ref", {"itil-4": 1})
    assert "positional" in str(exc.value)
    with pytest.raises(ValueError):
        apply_citations("stale [S-07] ref", {})


def test_render_references_per_source_accessed_overrides_role_date(tmp_path):
    # A source verified after the role-wide access date (e.g. a regulation published
    # later) carries its own `accessed`; every other entry keeps the role-wide date.
    p = tmp_path / "sources.yaml"
    p.write_text(
        "access_date: 2026-05-29\n"
        "intro: Intro.\n"
        "groups:\n"
        "  - name: G\n"
        "    sources:\n"
        "      - {key: a, title: A, publisher: P, url: https://a.example}\n"
        "      - {key: b, title: B, publisher: P, url: https://b.example, accessed: 2026-12-02}\n",
        encoding="utf-8",
    )
    s = load_sources(p)
    assert s.by_key["b"].accessed == "2026-12-02"  # unquoted YAML date coerced to ISO str
    out = render_references(s)
    assert "1. A, P. https://a.example (accessed 2026-05-29)." in out
    assert "2. B, P. https://b.example (accessed 2026-12-02)." in out
