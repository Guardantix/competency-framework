"""Tight KPI phrase->M-id binding check (issue #7).

The config-driven audit ports the authoritative tight binder from the legacy
`cio-framework/_scratch/_kpicheck.py`: each distinctive metric phrase must bind
only to its correct `M-id`, in the `M-NN phrase` and `phrase (M-NN)` forms. The
phrases are now carried per-metric in the spine registry (`binding_phrase`), so
the check is driven by the spine, not a hand-maintained dict in a side script.
"""
from __future__ import annotations

from pathlib import Path

import yaml

from competency_tools.audit import audit_role, kpi_binding_failures
from competency_tools.models import load_kpis

CIO = Path(__file__).resolve().parents[2] / "cio-framework"


# --- the matcher in isolation -------------------------------------------------

def test_binding_passes_when_phrase_bound_to_correct_id():
    phrases = {15: "deployment frequency"}
    whole = "M-15 deployment frequency, and later deployment frequency (M-15) too."
    checked, fails = kpi_binding_failures(phrases, whole)
    assert checked == 2  # one of each form
    assert fails == []


def test_binding_catches_phrase_bound_to_wrong_id_form2():
    # "deployment frequency" is M-15; binding it to (M-16) is a mislabel.
    phrases = {15: "deployment frequency"}
    whole = "Teams report deployment frequency (M-16) every sprint."
    checked, fails = kpi_binding_failures(phrases, whole)
    assert checked == 1
    assert any("M-15" in f and "M-16" in f for f in fails), fails


def test_binding_catches_phrase_bound_to_wrong_id_form1():
    phrases = {15: "deployment frequency"}
    whole = "We track M-16 deployment frequency on the board."
    checked, fails = kpi_binding_failures(phrases, whole)
    assert checked == 1
    assert any("M-15" in f and "M-16" in f for f in fails), fails


# --- spine-driven equivalence with the legacy oracle --------------------------

def test_cio_binding_reproduces_legacy_tight_binder():
    # Equivalence proof: driven by the spine registry's `binding_phrase` fields,
    # the matcher reproduces _kpicheck.py exactly -> 111 direct bindings, 0 mislabels.
    kr = load_kpis(CIO / "spine" / "kpi-registry.yaml")
    phrases = {int(m.id.split("-")[1]): m.binding_phrase for m in kr.metrics if m.binding_phrase}
    whole = "\n".join(
        (CIO / "output" / f).read_text(encoding="utf-8")
        for f in (
            "cio-framework-part1-framework-and-crosswalks.md",
            "cio-framework-part2-assessment-and-metrics.md",
            "cio-framework-part3-plans-toolkits-references.md",
        )
    )
    checked, fails = kpi_binding_failures(phrases, whole)
    assert checked == 111, checked
    assert fails == []


# --- end-to-end: audit_role includes the check, with teeth --------------------

_SPINE_METRICS = [
    {"id": "M-01", "name": "Alpha", "definition": "a", "unit": "%",
     "lead_lag": "Leading", "primary_competency": "C-01", "binding_phrase": "alpha metric"},
    {"id": "M-02", "name": "Beta", "definition": "b", "unit": "%",
     "lead_lag": "Lagging", "primary_competency": "C-02", "binding_phrase": "beta metric"},
]

_BASE_ROLE = {
    "id": "t", "title": "T", "version": "v1.0", "date": "2026-05-29",
    "citation_style": "numeric", "anchor": "sfia-9",
    "kpi_range": {"prefix": "M", "first": 1, "last": 2},
    "competency_range": {"prefix": "C", "first": 1, "last": 2},
    "source_count": 2, "forbidden_dashes": ["—", "–"], "dora_rule": True,
    "parts": [{"file": "part1.md", "banner_id": "part1", "prose": [], "normalize": []}],
    "banners": {"part1": "# T\n"},
}


def _role_with_spine(tmp_path: Path, body: str) -> Path:
    (tmp_path / "output").mkdir(parents=True, exist_ok=True)
    (tmp_path / "output" / "part1.md").write_text(body, encoding="utf-8")
    (tmp_path / "spine").mkdir(parents=True, exist_ok=True)
    (tmp_path / "spine" / "kpi-registry.yaml").write_text(
        yaml.safe_dump({"metrics": _SPINE_METRICS}), encoding="utf-8"
    )
    role_yaml = tmp_path / "role.yaml"
    role_yaml.write_text(yaml.safe_dump(_BASE_ROLE), encoding="utf-8")
    return role_yaml


# A document that passes every OTHER audit check, so a binding failure is attributable.
_CLEAN_BODY = """# T
## Part 1

## Section 7. Metrics
**M-01** the alpha metric (M-01). **M-02** the beta metric (M-02).

### C-01 First
### C-02 Second

## Section 14. References
1. Source one, Pub. https://a (accessed 2026-05-29).
2. Source two, Pub. https://b (accessed 2026-05-29).
"""


def test_audit_role_clean_doc_with_spine_passes(tmp_path):
    assert audit_role(_role_with_spine(tmp_path, _CLEAN_BODY)) == []


def test_audit_role_catches_mislabeled_binding(tmp_path):
    # "alpha metric" is M-01 but is bound to (M-02): audit_role must surface it.
    body = _CLEAN_BODY.replace("the alpha metric (M-01)", "the alpha metric (M-02)")
    fails = audit_role(_role_with_spine(tmp_path, body))
    assert any("M-01" in f and "M-02" in f for f in fails), fails


def test_audit_role_without_spine_skips_binding_check(tmp_path):
    # Synthetic roles in test_audit_failures.py carry no spine; the check must no-op.
    (tmp_path / "output").mkdir(parents=True, exist_ok=True)
    (tmp_path / "output" / "part1.md").write_text(_CLEAN_BODY, encoding="utf-8")
    role_yaml = tmp_path / "role.yaml"
    role_yaml.write_text(yaml.safe_dump(_BASE_ROLE), encoding="utf-8")
    assert audit_role(role_yaml) == []  # no spine dir -> no crash, no binding failure
