from competency_tools._yamlio import drop_nulls, load_yaml_mapping, merge_cfg


def test_drop_nulls_removes_only_none_keeping_falsy():
    # Only an explicit None is dropped; "" / [] / 0 / False are meaningful values that stay,
    # so a dataclass default applies for a YAML null but a legitimate empty value still wins.
    got = drop_nulls({"a": None, "b": "", "c": [], "d": 0, "e": False, "f": "x"})
    assert got == {"b": "", "c": [], "d": 0, "e": False, "f": "x"}


def test_merge_cfg_override_wins_but_null_falls_back_to_default():
    # A present, non-null override replaces the default; an explicit null in the override is
    # dropped so the default survives (the whole reason render merges this way); an extra
    # override key is added; a None override arg is treated as no overrides.
    assert merge_cfg({"a": 1, "b": 2}, {"b": 3, "c": 4}) == {"a": 1, "b": 3, "c": 4}
    assert merge_cfg({"x": 5}, {"x": None}) == {"x": 5}
    assert merge_cfg({"x": 5}, None) == {"x": 5}


def test_load_yaml_mapping_reads_a_mapping(tmp_path):
    p = tmp_path / "m.yaml"
    p.write_text("a: 1\nb: two\n", encoding="utf-8")
    assert load_yaml_mapping(p) == {"a": 1, "b": "two"}


def test_load_yaml_mapping_coerces_every_non_mapping_root_to_empty(tmp_path):
    # Empty/null doc, or a hand-edit whose root is a list or scalar, must coerce to {} so a
    # caller's raw.get(...) / raw["k"] surfaces a clean validation failure instead of an
    # AttributeError/TypeError before any validator runs.
    for body in ("", "~", "- one\n- two\n", "just a scalar\n"):
        p = tmp_path / "x.yaml"
        p.write_text(body, encoding="utf-8")
        assert load_yaml_mapping(p) == {}
