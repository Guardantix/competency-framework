from competency_tools.publish_md import gh_slugify


def test_gh_slugify_worked_examples():
    # The §3.2 fixtures — these are the slugs GitHub generates for the corpus's heading texts.
    seen: dict[str, int] = {}
    assert gh_slugify("7) KPI/OKR and Formulas Library", seen) == "7-kpiokr-and-formulas-library"
    assert gh_slugify("14) References", seen) == "14-references"
    # The em-dash is dropped and its surrounding spaces collapse to a DOUBLE hyphen — the exact
    # slug the synthesized part header carries on GitHub (publish.slugify would collapse it to one).
    assert (
        gh_slugify("Part 1 of 3 — Framework and Crosswalks", seen)
        == "part-1-of-3--framework-and-crosswalks"
    )
    # Punctuation set: quotes and parens dropped, the internal hyphen kept.
    assert gh_slugify('What "world-class" means (definition)', seen) == "what-world-class-means-definition"


def test_gh_slugify_document_order_dedup():
    # First occurrence keeps the bare slug; later identical headings get -1, -2 in document order.
    seen: dict[str, int] = {}
    a = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    b = gh_slugify("C-01 Technology Vision, Strategy and Bets", seen)
    assert a == "c-01-technology-vision-strategy-and-bets"
    assert b == "c-01-technology-vision-strategy-and-bets-1"


def test_gh_slugify_dedup_against_natural_collision():
    # A natural "...-1" heading reserves that slug, so a later collision skips to -2 (github-slugger
    # semantics: the generated suffix is itself checked against seen).
    seen: dict[str, int] = {}
    assert gh_slugify("Foo", seen) == "foo"
    assert gh_slugify("Foo 1", seen) == "foo-1"
    assert gh_slugify("Foo", seen) == "foo-2"
