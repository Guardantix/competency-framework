import pytest

from competency_tools.facts import (
    ROLES,
    Fact,
    FactsLibrary,
    SharedSource,
    Verification,
    _encode_field,
    _write_source_fields,
    check_library,
    fact_render_map,
    load_facts_library,
    status_tag,
    sync_library,
    validate_library,
)
from tests.conftest import FIXTURES


def test_load_library_parses_sources_and_facts():
    lib = load_facts_library(FIXTURES / "mini_facts_library.yaml")
    assert lib.version == "v1.0"
    assert [s.key for s in lib.sources] == ["eu-ai-act"]
    src = lib.source_by_key["eu-ai-act"]
    assert src.publisher == "European Commission"
    assert src.used_by == ["cto", "cio"]
    assert src.verification.status == "live"
    assert [f.id for f in lib.facts] == ["eu-ai-act-annex3-date"]
    assert lib.fact_by_id["eu-ai-act-annex3-date"].value == "2 December 2027"


def test_status_tag_computed_from_verification():
    lib = load_facts_library(FIXTURES / "mini_facts_library.yaml")
    fact = lib.fact_by_id["eu-ai-act-annex3-date"]
    assert status_tag(fact.verification) == "[Volatile - verified June 2026, reverify before use]"
    assert status_tag(lib.source_by_key["eu-ai-act"].verification) == ""  # status: live -> no tag


def test_fact_render_map_maps_id_to_value_and_tag():
    lib = load_facts_library(FIXTURES / "mini_facts_library.yaml")
    m = fact_render_map(lib)
    assert m["eu-ai-act-annex3-date"] == (
        "2 December 2027", "[Volatile - verified June 2026, reverify before use]"
    )


def test_roles_constant():
    assert ROLES == ("cio", "cto", "cpo", "ciso", "coo", "caio")


def test_status_constants_single_source():
    from competency_tools.facts import _STATUS_REQUIRES_DATE, _STATUSES

    assert _STATUSES == ("live", "volatile", "unverified")
    assert _STATUS_REQUIRES_DATE == frozenset({"volatile"})


def test_status_tag_and_check_verification_agree_on_legal_statuses():
    # Both gates read the same _STATUSES / _STATUS_REQUIRES_DATE, so every legal status renders
    # without status_tag raising "unknown" and without _check_verification flagging it. Issue #68:
    # the legal set + the volatile-needs-date rule used to be duplicated and could silently drift.
    from competency_tools.facts import _STATUS_REQUIRES_DATE, _STATUSES, _check_verification

    for status in _STATUSES:
        v = Verification(status=status,
                         verified_at="2026-06-01" if status in _STATUS_REQUIRES_DATE else "")
        status_tag(v)  # must not raise on a legal status
        fails: list[str] = []
        _check_verification("x", v, fails)
        assert not any("unknown verification status" in f for f in fails), status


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
    lib = load_facts_library(FIXTURES / "mini_facts_library.yaml")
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


def test_validate_library_flags_duplicate_source_key():
    # The fact-id dup path is covered above; this locks the source-key path of the shared
    # _check_duplicates helper (same Counter pass, different label).
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="dup", title="T", url="u", used_by=["cio", "cto"]),
                 SharedSource(key="dup", title="T2", url="u2", used_by=["cio", "cto"])],
        facts=[],
    )
    assert any("duplicate source key 'dup'" in f for f in validate_library(lib))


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
    text = (FIXTURES / "mini_sources_sync.yaml").read_text(encoding="utf-8")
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
    text = (FIXTURES / "mini_sources_sync.yaml").read_text(encoding="utf-8")
    out, changed = _write_source_fields(text, "not-here", {"title": "x"})
    assert (out, changed) == (text, 0)


def test_write_source_fields_clears_stale_when_master_empty():
    # Master blanks ref_note -> a stale role ref_note must be CLEARED (not left to render into §14),
    # but an already-absent empty field must NOT be inserted (no churn).
    text = (FIXTURES / "mini_sources_sync.yaml").read_text(encoding="utf-8").replace(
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


def test_write_source_fields_rejects_multiline_block_scalar():
    # A managed field stored as a multi-line (block) scalar must fail closed: the single-line
    # rewrite would orphan its continuation lines and silently corrupt the file.
    text = (
        "groups:\n  - name: S\n    sources:\n"
        "      - key: eu-ai-act\n        title: T\n"
        "        ref_note: >\n          a long multi-line\n          note that wraps\n"
        "        url: https://x.example/eu-ai-act\n"
    )
    with pytest.raises(ValueError, match="multi-line scalar"):
        _write_source_fields(text, "eu-ai-act", {"ref_note": "new note"})


def test_write_source_fields_rejects_block_scalar_with_leading_blank_line():
    # A block scalar that opens with a blank line must still fail closed: checking only the
    # immediate next line saw the blank and slipped the guard (gemini-code-assist, PR #92).
    text = (
        "groups:\n  - name: S\n    sources:\n"
        "      - key: eu-ai-act\n        title: T\n"
        "        ref_note: >\n\n          a long multi-line\n          note that wraps\n"
        "        url: https://x.example/eu-ai-act\n"
    )
    with pytest.raises(ValueError, match="multi-line scalar"):
        _write_source_fields(text, "eu-ai-act", {"ref_note": "new note"})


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


def _mini_repo(tmp_path, *, ciso_url="https://new.example/eu-ai-act", with_token=True):
    """Build a 2-role mini repo (cto, ciso) with a stamped sources.yaml + optional fact token."""
    for role in ("cto", "ciso"):
        spine = tmp_path / f"{role}-framework" / "spine"
        spine.mkdir(parents=True)
        url = ciso_url if role == "ciso" else "https://new.example/eu-ai-act"
        (spine / "sources.yaml").write_text(
            "access_date: 2026-05-29\nintro: x\ngroups:\n  - name: S\n    sources:\n"
            f"      - key: eu-ai-act\n        title: T\n        url: {url}\n"
            "        publisher: ''\n", encoding="utf-8")
        prose = tmp_path / f"{role}-framework" / "prose"
        prose.mkdir(parents=True)
        body = "applies from {{fact:eu-ai-act-annex3-date}}.\n" if with_token else "no token.\n"
        (prose / "s.md").write_text(body, encoding="utf-8")
    return tmp_path


def _two_role_lib():
    return FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="eu-ai-act", title="T", url="https://new.example/eu-ai-act",
                              used_by=["cto", "ciso"])],
        facts=[Fact(id="eu-ai-act-annex3-date", label="L", value="2 December 2027",
                    source="eu-ai-act", used_by=["cto", "ciso"])],
    )


def test_check_library_passes_when_synced(tmp_path):
    repo = _mini_repo(tmp_path)
    assert check_library(_two_role_lib(), repo) == []


def test_check_library_flags_drift(tmp_path):
    repo = _mini_repo(tmp_path, ciso_url="https://STALE.example/eu-ai-act")
    fails = check_library(_two_role_lib(), repo)
    assert any("ciso url drifted" in f for f in fails)


def test_check_library_flags_missing_token(tmp_path):
    repo = _mini_repo(tmp_path, with_token=False)
    fails = check_library(_two_role_lib(), repo)
    assert any("no value token in cto" in f for f in fails)


def test_check_library_tag_only_does_not_satisfy_value_presence(tmp_path):
    # A role with only the :tag variant (value token deleted) renders the hedge but not the value,
    # so used_by is NOT satisfied — yet the :tag token is resolvable (not flagged as malformed).
    repo = _mini_repo(tmp_path, with_token=False)
    (tmp_path / "cto-framework" / "prose" / "tagonly.md").write_text(
        "hedge {{fact:eu-ai-act-annex3-date:tag}}.\n", encoding="utf-8")
    fails = check_library(_two_role_lib(), repo)
    assert not any("does not resolve" in f for f in fails)          # :tag is resolvable
    assert any("no value token in cto" in f for f in fails)         # but the value is still missing


def test_check_library_flags_source_carried_but_not_in_used_by(tmp_path):
    # cto's sources.yaml carries eu-ai-act, but the library lists only ciso/coo in used_by.
    repo = _mini_repo(tmp_path)
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="eu-ai-act", title="T", url="https://new.example/eu-ai-act",
                              used_by=["ciso", "coo"])],
        facts=[],
    )
    fails = check_library(lib, repo)
    assert any("cto carries this shared key but is not in used_by" in f for f in fails)


def test_check_library_flags_token_present_but_not_in_used_by(tmp_path):
    # cto's prose carries the fact token, but the fact lists only ciso/coo in used_by.
    repo = _mini_repo(tmp_path)
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="eu-ai-act", title="T", url="https://new.example/eu-ai-act",
                              used_by=["cto", "ciso"])],
        facts=[Fact(id="eu-ai-act-annex3-date", label="L", value="2 December 2027",
                    source="eu-ai-act", used_by=["ciso", "coo"])],
    )
    fails = check_library(lib, repo)
    assert any("token present in cto" in f and "not in used_by" in f for f in fails)


def test_load_library_null_fields_are_safe(tmp_path):
    # A YAML null in any field must become "" (not the truthy "None") and never crash the loader.
    p = tmp_path / "lib.yaml"
    p.write_text(
        "version: v1.0\n"
        "sources:\n"
        "  - key: s1\n    title: T\n    url: u\n    publisher:\n    ref_note:\n    used_by: [cio, cto]\n"
        "    verification:\n      status: volatile\n      verified_at:\n      evidence:\n"
        "facts: []\n", encoding="utf-8")
    lib = load_facts_library(p)
    src = lib.source_by_key["s1"]
    assert src.publisher == "" and src.ref_note == ""
    assert src.verification.verified_at == "" and src.verification.evidence == ""  # null -> "", not "None"
    assert any("requires verified_at" in f for f in validate_library(lib))  # empty volatile date flagged


def test_validate_library_flags_malformed_verified_at():
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio", "cto"])],
        facts=[Fact(id="f1", label="L", value="x", source="s1", used_by=["cio", "cto"],
                    verification=Verification(status="volatile", verified_at="June 2026"))],
    )
    assert any("not a valid ISO date" in f for f in validate_library(lib))


def test_check_library_flags_unknown_token_in_prose(tmp_path):
    # A typo/stale {{fact:...}} in prose that resolves to no library fact must be flagged directly
    # (render would raise on it, but standalone `facts check` must catch it without a render).
    repo = _mini_repo(tmp_path)  # cto/ciso prose carry {{fact:eu-ai-act-annex3-date}}
    (tmp_path / "cto-framework" / "prose" / "typo.md").write_text(
        "stray {{fact:does-not-exist}}.\n", encoding="utf-8")
    fails = check_library(_two_role_lib(), repo)
    assert any("does-not-exist" in f and "library fact" in f for f in fails)


def test_check_library_flags_malformed_token_in_surface(tmp_path):
    # A malformed token (uppercase / underscore) is ignored by render's strict regex and only caught
    # by audit after a render; the gate must flag it directly via the broad scan.
    repo = _mini_repo(tmp_path)
    (tmp_path / "cto-framework" / "prose" / "bad.md").write_text(
        "bad {{fact:Eu-AI-Act}} and {{fact:bad_id}}.\n", encoding="utf-8")
    fails = check_library(_two_role_lib(), repo)
    assert any("{{fact:Eu-AI-Act}}" in f for f in fails)
    assert any("{{fact:bad_id}}" in f for f in fails)


def test_validate_library_flags_fact_role_not_in_source_used_by():
    # A fact may not be used by a role its source is not stamped into (sync wouldn't write the source).
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio", "cto"])],
        facts=[Fact(id="f1", label="L", value="x", source="s1", used_by=["cio", "ciso"])],
    )
    assert any("'ciso'" in f and "not in source 's1' used_by" in f for f in validate_library(lib))


def test_validate_library_flags_table_breaking_value():
    # A `|` (or newline) in a fact value would corrupt the §4 crosswalk table it injects into.
    lib = FactsLibrary(
        version="v1.0",
        sources=[SharedSource(key="s1", title="T", url="u", used_by=["cio", "cto"])],
        facts=[Fact(id="f1", label="L", value="Run | Grow | Transform", source="s1",
                    used_by=["cio", "cto"])],
    )
    assert any("table-breaking" in f for f in validate_library(lib))


def test_read_fact_surface_includes_crosswalks(tmp_path):
    # check_library must scan crosswalks.yaml too (_render_section4 resolves facts there now).
    from competency_tools.facts import _read_fact_surface
    role = tmp_path / "cto-framework"
    (role / "prose").mkdir(parents=True)
    (role / "prose" / "s.md").write_text("prose {{fact:a}}\n", encoding="utf-8")
    (role / "spine").mkdir(parents=True)
    (role / "spine" / "crosswalks.yaml").write_text("note: cw {{fact:b}}\n", encoding="utf-8")
    surface = _read_fact_surface(tmp_path, "cto")
    assert "{{fact:a}}" in surface and "{{fact:b}}" in surface
