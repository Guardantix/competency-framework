from pathlib import Path

import pytest

from competency_tools.facts import (
    ROLES,
    Fact,
    FactsLibrary,
    SharedSource,
    Verification,
    _encode_field,
    _write_source_fields,
    fact_render_map,
    load_facts_library,
    status_tag,
    sync_library,
    validate_library,
)

FIX = Path(__file__).parent / "fixtures"


def test_load_library_parses_sources_and_facts():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    assert lib.version == "v1.0"
    assert [s.key for s in lib.sources] == ["eu-ai-act"]
    src = lib.source_by_key["eu-ai-act"]
    assert src.publisher == "European Commission"
    assert src.used_by == ["cto", "cio"]
    assert src.verification.status == "live"
    assert [f.id for f in lib.facts] == ["eu-ai-act-annex3-date"]
    assert lib.fact_by_id["eu-ai-act-annex3-date"].value == "2 December 2027"


def test_status_tag_computed_from_verification():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    fact = lib.fact_by_id["eu-ai-act-annex3-date"]
    assert status_tag(fact.verification) == "[Volatile - verified June 2026, reverify before use]"
    assert status_tag(lib.source_by_key["eu-ai-act"].verification) == ""  # status: live -> no tag


def test_fact_render_map_maps_id_to_value_and_tag():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    m = fact_render_map(lib)
    assert m["eu-ai-act-annex3-date"] == (
        "2 December 2027", "[Volatile - verified June 2026, reverify before use]"
    )


def test_roles_constant():
    assert ROLES == ("cio", "cto", "cpo", "ciso", "coo", "caio")


def test_status_tag_none_and_live_return_empty():
    assert status_tag(None) == ""
    assert status_tag(Verification(status="live")) == ""


def test_status_tag_unknown_status_raises():
    with pytest.raises(ValueError):
        status_tag(Verification(status="bogus"))


def test_status_tag_volatile_missing_verified_at_raises():
    with pytest.raises(ValueError):
        status_tag(Verification(status="volatile", verified_at=""))


def test_validate_library_clean_passes():
    lib = load_facts_library(FIX / "mini_facts_library.yaml")
    assert validate_library(lib) == []


def test_validate_library_flags_bad_fk_dup_used_by_and_dash():
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio"])],  # <2 roles
        facts=[
            Fact(id="f1", label="L", value="x", source="missing", used_by=["cio", "cto"]),  # bad FK
            Fact(id="f1", label="L", value="a — b", source="s1", used_by=["cio", "cto"]),  # dup id + em-dash
        ],
    )
    fails = validate_library(lib)
    assert any("source s1: used_by lists <2 roles" in f for f in fails)
    assert any("source 'missing' not a library source key" in f for f in fails)
    assert any("duplicate fact id" in f for f in fails)
    assert any("forbidden dash" in f for f in fails)


def test_validate_library_verification_and_role_branches():
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio", "cto"])],
        facts=[
            Fact(id="ok-unverified", label="L", value="v", source="s1", used_by=["cio", "cto"],
                 verification=Verification(status="unverified")),  # no verified_at -> must be accepted
            Fact(id="bad-volatile", label="L", value="v", source="s1", used_by=["cio", "cto"],
                 verification=Verification(status="volatile", verified_at="")),  # must be flagged
            Fact(id="bad-role", label="L", value="v", source="s1", used_by=["cio", "nope"],
                 verification=Verification(status="weird")),  # unknown role + unknown status
        ],
    )
    fails = validate_library(lib)
    assert not any("ok-unverified" in f for f in fails)
    assert any("bad-volatile" in f and "requires verified_at" in f for f in fails)
    assert any("bad-role" in f and "unknown role" in f for f in fails)
    assert any("bad-role" in f and "unknown verification status" in f for f in fails)


def test_encode_field_quotes_like_pyyaml():
    assert _encode_field("url", "https://x.example/a") == "url: https://x.example/a"
    assert _encode_field("ref_note", "") == "ref_note: ''"
    assert _encode_field("title", "A: B") == "title: 'A: B'"


def test_write_source_fields_replaces_inserts_and_preserves_comment(tmp_path):
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8")
    out, changed = _write_source_fields(
        text, "eu-ai-act",
        {"title": "NEW TITLE", "url": "https://new.example/eu-ai-act",
         "ref_note": "Added note."},
    )
    assert changed == 3  # title replaced, url replaced, ref_note inserted
    assert "title: NEW TITLE" in out
    assert "url: https://new.example/eu-ai-act" in out
    assert "ref_note: Added note." in out
    assert "# a human comment that MUST survive a sync" in out  # comment preserved
    assert "title: Untouched" in out  # sibling entry untouched
    # Idempotent: a second identical write makes no change
    out2, changed2 = _write_source_fields(out, "eu-ai-act",
        {"title": "NEW TITLE", "url": "https://new.example/eu-ai-act", "ref_note": "Added note."})
    assert changed2 == 0
    assert out2 == out


def test_write_source_fields_absent_key_is_noop():
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8")
    out, changed = _write_source_fields(text, "not-here", {"title": "x"})
    assert (out, changed) == (text, 0)


def test_write_source_fields_clears_stale_when_master_empty():
    # Master blanks ref_note -> a stale role ref_note must be CLEARED (not left to render into §14),
    # but an already-absent empty field must NOT be inserted (no churn).
    text = (FIX / "mini_sources_sync.yaml").read_text(encoding="utf-8").replace(
        "        url: https://old.example/eu-ai-act",
        "        url: https://old.example/eu-ai-act\n        ref_note: STALE", 1)
    out, changed = _write_source_fields(
        text, "eu-ai-act",
        {"title": "T", "url": "https://old.example/eu-ai-act", "publisher": "", "ref_note": ""})
    assert "ref_note: STALE" not in out and "ref_note: ''" in out  # stale ref_note cleared
    # eu-ai-act already had publisher: "" -> normalized to '' (managed), keep-me entry untouched
    assert "title: Untouched" in out
    # keep-me has no ref_note line and master is empty there too -> none inserted for it
    out2, _ = _write_source_fields(out, "keep-me",
        {"title": "Untouched", "url": "https://example/keep", "publisher": "Acme", "ref_note": ""})
    assert "https://example/keep\n        ref_note:" not in out2  # no empty ref_note inserted


def test_encode_field_rejects_newline():
    with pytest.raises(ValueError):
        _encode_field("ref_note", "line1\nline2")


def test_sync_library_stamps_and_warns(tmp_path):
    spine = tmp_path / "cto-framework" / "spine"
    spine.mkdir(parents=True)
    (spine / "sources.yaml").write_text(
        "access_date: 2026-05-29\nintro: x\ngroups:\n  - name: S\n    sources:\n"
        "      - key: eu-ai-act\n        title: OLD\n        url: https://old/x\n", encoding="utf-8")
    lib = FactsLibrary(version="v1.0", sources=[SharedSource(
        key="eu-ai-act", title="NEW", url="https://new/x", used_by=["cto", "cio"])], facts=[])
    log = sync_library(lib, tmp_path)
    text = (spine / "sources.yaml").read_text(encoding="utf-8")
    assert "title: NEW" in text and "url: https://new/x" in text
    assert any("cto/eu-ai-act" in line for line in log)   # cto stamped
    assert any("WARN cio" in line for line in log)        # cio has no sources.yaml
