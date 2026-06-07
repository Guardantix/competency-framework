"""Shared capability-validation fakes (issue #77).

`test_validate_tier_a_external.py`, `test_validate_orchestration.py`, and
`test_validate_tier_a_inlib.py` each re-declared the same Sources double, the same four library
seed rows, and the same attestation / O*NET / role-map mini-loaders. This is the one copy.
"""
from __future__ import annotations

from dataclasses import dataclass

import yaml

from competency_tools.capabilities import ExternalEvidence, SfiaAttestation, load_onet_registry
from tests.conftest import FIXTURES


@dataclass
class SourceCompetency:
    """Stand-in for the real SourceCompetency the capability checks read off a role's spine
    (role / id / name, with an optional definition)."""
    role: str
    id: str
    name: str
    definition: str = ""


class FakeSources:
    """Minimal Sources double: competency()/all_competencies() over a {(role, c_id): name} map.
    Seed it with library_seed_rows() (the four competencies the mini library is seeded by) so the
    A7 seed-name and A9 coverage checks pass; mutate `._rows` per test to inject an
    uncovered/renamed competency."""

    def __init__(self, rows: dict[tuple[str, str], str]):
        self._rows = dict(rows)

    def competency(self, role: str, c_id: str):
        name = self._rows.get((role, c_id))
        return SourceCompetency(role, c_id, name) if name else None

    def all_competencies(self):
        return [SourceCompetency(r, c, n) for (r, c), n in self._rows.items()]


def library_seed_rows() -> dict[tuple[str, str], str]:
    """The four (role, competency) -> name rows the mini library's two caps are seeded by."""
    return {
        ("cio", "C-01"): "Enterprise Technology Strategy and Roadmapping",
        ("cto", "C-01"): "Technology Vision, Strategy and Bets",
        ("ciso", "C-13"): "Governance, Risk, Compliance and Regulatory Fluency",
        ("coo", "C-09"): "Operational Risk Management and Internal Control",
    }


def sources_covering_library() -> FakeSources:
    """A FakeSources seeded exactly with the rows the mini library cites."""
    return FakeSources(library_seed_rows())


def mini_attestation(export_sha256: str = "0" * 64) -> SfiaAttestation:
    """The clean SFIA attestation (skill code ITSP present); pass a sha to vary A8 cases."""
    return SfiaAttestation(version="9", export="x.ttl", export_sha256=export_sha256,
                           verified_on="2026-05-30", skill_codes={"ITSP"})


def mini_onet():
    return load_onet_registry(FIXTURES / "mini_onet_registry.yaml")


def mini_role_maps() -> dict:
    return yaml.safe_load((FIXTURES / "mini_role_maps.yaml").read_text())


def mini_evidence(*, sources=None, attestation=None, onet=None, onet_provenance=None) -> ExternalEvidence:
    """A clean ExternalEvidence over the mini library's fakes; override one field per test to inject a
    defect. The aggregate _tier_a_external / validate_capabilities take this bundle (the four external
    inputs travel together); the per-rule A3/A7/A8/A9 functions take only their own slice."""
    return ExternalEvidence(
        sources=sources_covering_library() if sources is None else sources,
        attestation=mini_attestation() if attestation is None else attestation,
        onet=mini_onet() if onet is None else onet,
        onet_provenance=[] if onet_provenance is None else onet_provenance,
    )
