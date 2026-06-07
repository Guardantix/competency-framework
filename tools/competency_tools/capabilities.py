from __future__ import annotations

import re as _re
from dataclasses import dataclass, field
from pathlib import Path

from ._yamlio import load_yaml_mapping


def _str(v) -> str:
    """str()-coerce (version may be an int, verified_on a date), but keep YAML null
    falsy — str(None) == "None" is truthy and would slip past the A8 well-formedness guard."""
    return "" if v is None else str(v)


@dataclass
class Anchor:
    sfia9: list[str] = field(default_factory=list)
    onet: list[str] = field(default_factory=list)
    status: str = "anchored"
    note: str = ""


@dataclass
class Seed:
    role: str
    competency: str
    name: str


@dataclass
class Capability:
    id: str
    state: str
    name: str
    definition: str
    anchor: Anchor
    seeded_by: list[Seed]
    superseded_by: list[str] = field(default_factory=list)


@dataclass
class CoverageExclusion:
    role: str
    competency: str
    reason: str


@dataclass
class Migration:
    superseded: str
    replacement: list[str]


@dataclass
class CapabilityLibrary:
    status: str
    capabilities: list[Capability]
    migrations: list[Migration] = field(default_factory=list)
    coverage_exclusions: list[CoverageExclusion] = field(default_factory=list)

    @property
    def active(self) -> list[Capability]:
        return [c for c in self.capabilities if c.state == "active"]

    @property
    def by_id(self) -> dict[str, Capability]:
        return {c.id: c for c in self.capabilities}


def _anchor(raw: dict | None) -> Anchor:
    raw = raw or {}
    return Anchor(
        sfia9=list(raw.get("sfia9") or []),
        onet=list(raw.get("onet") or []),
        # NOT `or "anchored"`: anchor.status is a validated enum (A3 `unknown anchor.status`) and
        # is never rendered, so a non-null falsy / null value must reach the validator and fail
        # loud rather than be silently coerced to a valid default (out of #83's scope; per review).
        status=raw.get("status", "anchored"),
        note=raw.get("note") or "",
    )


def load_library(path: Path) -> CapabilityLibrary:
    raw = load_yaml_mapping(path)
    # Required fields (no dataclass default) read with direct `raw["k"]` so a *missing* key fails
    # loud (issue #98) — matching load_sources/load_competencies' `raw["groups"]` etc.: the top-level
    # `status`/`capabilities` and each capability's `seeded_by`. The trailing `or <default>` still
    # coerces an explicit YAML null (a present `key:` -> None) so it neither renders "None" nor
    # crashes `for ... in None` (issue #83).
    # `.get(k) or default` stays for genuinely optional reads: fields WITH a dataclass default
    # (migrations/coverage_exclusions/superseded_by), `definition` (a capability may carry none yet),
    # and the `anchor` block (a missing/null anchor degrades to an empty Anchor via `_anchor`).
    # EXCEPTION: `state` (like `anchor.status`) is a validated enum matched with `== "active"` /
    # `== "superseded"`, so it keeps `.get(k, default)` — a non-null falsy ("" / false) must be
    # PRESERVED (and excluded from `.active`), not coerced to "active" where it would slip past the
    # active/Tier gates with no enum guard to catch it (per Codex review).
    caps = [
        Capability(
            id=c["id"],
            state=c.get("state", "active"),
            name=c["name"],
            definition=c.get("definition") or "",
            anchor=_anchor(c.get("anchor")),
            seeded_by=[Seed(role=s["role"], competency=s["competency"], name=s["name"])
                       for s in c["seeded_by"] or []],
            superseded_by=list(c.get("superseded_by") or []),
        )
        for c in raw["capabilities"] or []
    ]
    migrations = [Migration(superseded=m["superseded"], replacement=list(m.get("replacement") or []))
                  for m in raw.get("migrations") or []]
    exclusions = [CoverageExclusion(role=e["role"], competency=e["competency"], reason=e["reason"])
                  for e in raw.get("coverage_exclusions") or []]
    return CapabilityLibrary(
        status=raw["status"] or "provisional",   # required; null still coerces to the default
        capabilities=caps, migrations=migrations, coverage_exclusions=exclusions,
    )


@dataclass
class SfiaAttestation:
    version: str
    export: str
    export_sha256: str
    verified_on: str
    skill_codes: set[str]
    verified_by: str = ""


def load_attestation(path: Path) -> SfiaAttestation:
    raw = load_yaml_mapping(path)
    if "sfia" not in raw:
        raise ValueError(f"missing top-level 'sfia' key in {path}")
    s = raw["sfia"]
    # Required fields (no dataclass default) read with direct `s["k"]` so a *missing* key fails loud
    # (issue #98): version/verified_on through _str (str(None) == "None" is truthy, so a present
    # null still coerces to ""), export/export_sha256 via `or ""`, and the skill_codes set via
    # `or []`. `verified_by` has a dataclass default, so it stays `.get` (genuinely optional).
    return SfiaAttestation(
        version=_str(s["version"]),
        export=s["export"] or "",
        export_sha256=s["export_sha256"] or "",
        verified_on=_str(s["verified_on"]),
        skill_codes=set(s["skill_codes"] or []),
        verified_by=s.get("verified_by") or "",
    )


@dataclass
class OnetRegistry:
    elements: dict[str, str] = field(default_factory=dict)


def load_onet_registry(path: Path) -> OnetRegistry:
    if not Path(path).exists():
        return OnetRegistry()
    raw = load_yaml_mapping(path)
    # `or []` so a null `elements:` reads as empty rather than crashing `for e in None` (#83).
    return OnetRegistry(elements={e["id"]: e["title"] for e in raw.get("elements") or []})


@dataclass
class AnchorManifestSource:
    id: str
    source_url: str
    version: str
    accessed: str
    raw: str
    sha256: str
    generated: str
    id_col: str = "Element ID"
    name_col: str = "Element Name"


def load_anchor_manifest(path: Path) -> list[AnchorManifestSource]:
    if not Path(path).exists():
        return []
    raw = load_yaml_mapping(path)
    # Required per-source fields (no dataclass default) read with direct `s["k"]` so a *missing* key
    # fails loud (issue #98): `_str` for the str()-coerced scalars (version/accessed) since str(None)
    # is the truthy "None", `or ""` for the plain strings. A present null still coerces to the
    # default. `id_col`/`name_col` have dataclass defaults, so they stay `.get` (genuinely optional).
    return [
        AnchorManifestSource(
            id=s["id"], source_url=s["source_url"] or "", version=_str(s["version"]),
            accessed=_str(s["accessed"]), raw=s["raw"] or "", sha256=s["sha256"] or "",
            generated=s["generated"] or "",
            id_col=s.get("id_col") or "Element ID", name_col=s.get("name_col") or "Element Name",
        )
        for s in raw.get("sources") or []
    ]


_CAP_ID = _re.compile(r"^CAP-[a-z0-9-]+$")
_COUNT_MIN, _COUNT_MAX = 30, 60
_MIN_CAPS_PER_ROLE = 5  # A5 (cio) and B1 (every other migrated role) share this distinct-target floor


def _norm(s: str) -> str:
    """Normalize a name for A4/A7: lowercase, drop punctuation, collapse whitespace.
    Keeps whitespace through the punctuation strip (so "A & B" -> "a b", not "a  b"),
    then collapses any run of whitespace (incl. tabs/newlines) to a single space."""
    cleaned = _re.sub(r"[^a-z0-9\s]+", "", s.lower())
    return _re.sub(r"\s+", " ", cleaned).strip()


def _distinct_active_targets(comp_map: dict[str, list[str]],
                             by_id: dict[str, Capability]) -> set[str]:
    """The distinct maps_to targets in a role's competency->[CAP] map that resolve to an *active*
    capability. A5 (cio) and B1 (every other migrated role) both gate on `len(...) >= _MIN_CAPS_PER_ROLE`;
    this is the one expression of "distinct active targets" they share."""
    return {t for targets in comp_map.values() for t in targets
            if (cap := by_id.get(t)) is not None and cap.state == "active"}


@dataclass(frozen=True)
class ExternalEvidence:
    """The external inputs the Tier-A external checks (A3/A7/A8/A9) read, bundled so they travel as
    one value through validate_capabilities -> _tier_a_external instead of four parallel parameters.
    Built once in the CLI: the live spine `sources` (A7 seed re-verify, A9 coverage), the SFIA
    `attestation` (A3 anchor resolution, A8 well-formedness), the O*NET `onet` registry (A3), and the
    `onet_provenance` failures build_anchors computed (surfaced under A8)."""
    sources: object  # CompetencySources (or a competency()/all_competencies() compatible double)
    attestation: SfiaAttestation
    onet: OnetRegistry
    onet_provenance: list[str]


def _a1_seed_diversity(active: list[Capability]) -> list[str]:
    """A1: every active capability seeded by >=2 distinct roles."""
    fails: list[str] = []
    for cap in active:
        roles = {s.role for s in cap.seeded_by}
        if len(roles) < 2:
            fails.append(f"A1 {cap.id}: seeded by {len(roles)} distinct role(s), need >=2")
    return fails


def _a2_count(active: list[Capability]) -> list[str]:
    """A2: total active capabilities in [_COUNT_MIN, _COUNT_MAX]."""
    if not (_COUNT_MIN <= len(active) <= _COUNT_MAX):
        return [f"A2: {len(active)} active capabilities, need [{_COUNT_MIN}, {_COUNT_MAX}]"]
    return []


def _a4_no_rename(active: list[Capability]) -> list[str]:
    """A4: no 1:1 rename (name != any single seed's name, normalized)."""
    fails: list[str] = []
    for cap in active:
        if any(_norm(cap.name) == _norm(s.name) for s in cap.seeded_by):
            fails.append(f"A4 {cap.id}: name is a normalized rename of a single seed competency")
    return fails


def _a5_cio_maps(by_id: dict[str, Capability],
                 role_maps: dict[str, dict[str, list[str]]]) -> list[str]:
    """A5: cio maps_to — every cio competency maps to >=1 capability, each target resolves to an
    active capability, and the distinct active targets number >= _MIN_CAPS_PER_ROLE."""
    fails: list[str] = []
    cio = role_maps.get("cio", {})
    for c_id, targets in cio.items():
        if not targets:
            fails.append(f"A5 cio {c_id}: maps to no capability (need >=1)")
        for t in targets:
            cap = by_id.get(t)
            if cap is None or cap.state != "active":
                fails.append(f"A5 cio {c_id}: maps_to {t} does not resolve to an active capability")
    distinct = _distinct_active_targets(cio, by_id)
    if len(distinct) < _MIN_CAPS_PER_ROLE:
        fails.append(f"A5 cio: maps to {len(distinct)} distinct active capabilities, "
                     f"need >={_MIN_CAPS_PER_ROLE}")
    return fails


def _a6_ids_and_supersede(library: CapabilityLibrary) -> list[str]:
    """A6: id format + uniqueness; superseded integrity; no dangling superseded_by."""
    fails: list[str] = []
    by_id = library.by_id
    seen: set[str] = set()
    migrated = {m.superseded for m in library.migrations}
    for cap in library.capabilities:
        if not _CAP_ID.match(cap.id):
            fails.append(f"A6 {cap.id}: malformed CAP id")
        if cap.id in seen:
            fails.append(f"A6 {cap.id}: duplicate CAP id")
        seen.add(cap.id)
        if cap.state == "superseded":
            if not cap.superseded_by:
                fails.append(f"A6 {cap.id}: superseded with empty superseded_by")
            if cap.id not in migrated:
                fails.append(f"A6 {cap.id}: superseded but absent from migrations log")
        for ref in cap.superseded_by:
            if ref not in by_id:
                fails.append(f"A6 {cap.id}: superseded_by {ref} does not resolve")
    return fails


def _tier_a_inlib(library: CapabilityLibrary,
                  role_maps: dict[str, dict[str, list[str]]]) -> list[str]:
    """A1/A2/A4/A5/A6 — the in-library Tier-A checks, as a flat concatenation of per-rule functions
    (each independently unit-testable; mirrors how _TIER_B_NAMES enumerates the B-rules)."""
    active = library.active
    return (_a1_seed_diversity(active)
            + _a2_count(active)
            + _a4_no_rename(active)
            + _a5_cio_maps(library.by_id, role_maps)
            + _a6_ids_and_supersede(library))


def _a3_anchors(active: list[Capability], attestation: SfiaAttestation,
                onet: OnetRegistry) -> list[str]:
    """A3: every anchor code resolves to committed evidence; status consistency; notes."""
    fails: list[str] = []
    for cap in active:
        resolved = 0
        for code in cap.anchor.sfia9:
            if code in attestation.skill_codes:
                resolved += 1
            else:
                fails.append(f"A3 {cap.id}: SFIA code {code} not in attestation skill_codes")
        for eid in cap.anchor.onet:
            if eid in onet.elements:
                resolved += 1
            else:
                fails.append(f"A3 {cap.id}: O*NET id {eid} not in anchors-onet.yaml")
        if cap.anchor.status == "anchored" and resolved == 0:
            fails.append(f"A3 {cap.id}: status 'anchored' but no resolved anchor code")
        if cap.anchor.status == "unverified":
            if resolved != 0:
                fails.append(f"A3 {cap.id}: status 'unverified' but a resolved code is present")
            if not cap.anchor.note.strip():
                fails.append(f"A3 {cap.id}: status 'unverified' requires a note")
        if cap.anchor.onet and not cap.anchor.note.strip():
            fails.append(f"A3 {cap.id}: O*NET-backed anchor requires a note")
        if cap.anchor.status not in ("anchored", "unverified"):
            fails.append(f"A3 {cap.id}: unknown anchor.status {cap.anchor.status!r}")
    return fails


def _a7_seed_sources(active: list[Capability], sources) -> list[str]:
    """A7: every seed re-verified against the live source file; no duplicate seed in seeded_by."""
    fails: list[str] = []
    for cap in active:
        for s in cap.seeded_by:
            try:
                src = sources.competency(s.role, s.competency)
            except (ValueError, FileNotFoundError) as exc:
                fails.append(f"A7 {cap.id}: seed {s.role}/{s.competency} source lookup failed: {exc}")
                continue
            if src is None:
                fails.append(f"A7 {cap.id}: seed {s.role}/{s.competency} not found in source")
            elif _norm(src.name) != _norm(s.name):
                fails.append(f"A7 {cap.id}: seed {s.role}/{s.competency} name mismatch "
                             f"({s.name!r} != source {src.name!r})")
        seed_keys = [(s.role, s.competency) for s in cap.seeded_by]
        if len(seed_keys) != len(set(seed_keys)):
            fails.append(f"A7 {cap.id}: duplicate seed in seeded_by")
    return fails


def _a8_attestation(active: list[Capability], attestation: SfiaAttestation,
                    onet_provenance: list[str]) -> list[str]:
    """A8: O*NET provenance failures (computed by build_anchors) surface here, tagged; attestation
    well-formedness; no SFIA code anchored ahead of the attestation."""
    fails: list[str] = [f"A8 {f}" for f in onet_provenance]
    if (not attestation.version or not attestation.export
            or not attestation.export_sha256 or not attestation.verified_on):
        fails.append("A8 attestation: missing version/export/export_sha256/verified_on")
    seeded_sfia = {c for cap in active for c in cap.anchor.sfia9}
    outpacing = sorted(seeded_sfia - attestation.skill_codes)
    if outpacing:
        fails.append(f"A8 attestation: SFIA codes anchored but not attested: {outpacing}")
    return fails


def _a9_coverage(library: CapabilityLibrary, sources) -> list[str]:
    """A9: every source (role, C-id) appears in some active seeded_by or coverage_exclusions."""
    fails: list[str] = []
    seeded = {(s.role, s.competency) for cap in library.active for s in cap.seeded_by}
    excluded = {(e.role, e.competency) for e in library.coverage_exclusions}
    for src in sources.all_competencies():
        key = (src.role, src.id)
        if key not in seeded and key not in excluded:
            fails.append(f"A9: source competency {src.role}/{src.id} not covered by any capability")
    return fails


def _tier_a_external(library: CapabilityLibrary, evidence: ExternalEvidence) -> list[str]:
    """A3/A7/A8/A9 — the Tier-A checks against external evidence, as a flat concatenation of per-rule
    functions, each handed only the slice of `evidence` it reads."""
    active = library.active
    return (_a3_anchors(active, evidence.attestation, evidence.onet)
            + _a7_seed_sources(active, evidence.sources)
            + _a8_attestation(active, evidence.attestation, evidence.onet_provenance)
            + _a9_coverage(library, evidence.sources))


_TIER_B_NAMES = [
    "B1: every non-cio migrated role maps to >=5 capabilities",
    "B2: every active capability reachable from >=2 roles' authored maps_to",
    "B3: migrations map complete (every superseded id has a replacement)",
    "B4: no 'unverified' active capability survives promotion to stable",
]


@dataclass
class ValidationResult:
    tier_a_failures: list[str] = field(default_factory=list)
    tier_b_failures: list[str] = field(default_factory=list)
    deferred_tier_b: list[str] = field(default_factory=list)
    unverified: list[str] = field(default_factory=list)
    exclusions: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.tier_a_failures and not self.tier_b_failures


def _tier_b(library, role_maps) -> list[str]:
    fails: list[str] = []
    active = library.active
    by_id = library.by_id
    # B1: every non-cio role present in role_maps maps to >=_MIN_CAPS_PER_ROLE distinct active caps
    for role, comp_map in role_maps.items():
        if role == "cio":
            continue
        targets = _distinct_active_targets(comp_map, by_id)
        if len(targets) < _MIN_CAPS_PER_ROLE:
            fails.append(f"B1 {role}: maps to {len(targets)} capabilities, need >={_MIN_CAPS_PER_ROLE}")
    # B2: every active capability reachable from >=2 roles' authored maps_to
    reach: dict[str, set[str]] = {}
    for role, comp_map in role_maps.items():
        for targets in comp_map.values():
            for t in targets:
                reach.setdefault(t, set()).add(role)
    for cap in active:
        n_roles = len(reach.get(cap.id, set()))
        if n_roles < 2:
            fails.append(f"B2 {cap.id}: reachable from {n_roles} roles' maps_to, need >=2")
    # B3: migrations complete
    for cap in library.capabilities:
        if cap.state == "superseded" and not any(m.superseded == cap.id and m.replacement
                                                  for m in library.migrations):
            fails.append(f"B3 {cap.id}: superseded but no complete migrations entry")
    # B4: no unverified active capability
    for cap in active:
        if cap.anchor.status != "anchored":
            fails.append(f"B4 {cap.id}: status {cap.anchor.status!r} blocks promotion to stable")
    return fails


def validate_capabilities(library, *, mode="provisional", evidence: ExternalEvidence,
                          role_maps) -> ValidationResult:
    if mode not in ("provisional", "promote"):
        raise ValueError(f"unknown mode {mode!r} (expected 'provisional' or 'promote')")
    res = ValidationResult()
    res.tier_a_failures = _tier_a_inlib(library, role_maps) + _tier_a_external(library, evidence)
    res.unverified = [f"{c.id}: {c.anchor.note}" for c in library.active
                      if c.anchor.status == "unverified"]
    res.exclusions = [f"{e.role}/{e.competency}: {e.reason}" for e in library.coverage_exclusions]
    if mode == "promote":
        res.tier_b_failures = _tier_b(library, role_maps)
    else:
        res.deferred_tier_b = list(_TIER_B_NAMES)
    return res
