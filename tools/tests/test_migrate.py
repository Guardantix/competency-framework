from competency_tools.migrate import rewrite_numeric_citations, strip_manifest


def test_strip_manifest():
    txt = "body text\n\n=== MANIFEST ===\nFile: x\n"
    assert strip_manifest(txt) == "body text\n"


def test_rewrite_numeric_citations_only_known_numbers():
    n2k = {1: "itil-4", 7: "togaf-10th"}
    txt = "see [1] and [7]; scale 0-4; keep [M-01, M-02]; [99] stays."
    expected = "see [itil-4] and [togaf-10th]; scale 0-4; keep [M-01, M-02]; [99] stays."
    assert rewrite_numeric_citations(txt, n2k) == expected
