from __future__ import annotations

import re
from collections import Counter
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml

from ._yamlio import load_yaml_mapping

_SLUG = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$")
_ISO_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def _rows(x: Any) -> tuple[list[dict], list[int]]:
    """Split a YAML sequence into (mapping rows, indices of non-mapping rows). A non-mapping row is
    held out of the parsed result — so a hand-edit can't AttributeError on `.get` before
    validate_public runs — AND its index is recorded, so the public gate can REJECT the artifact by
    name instead of silently dropping junk. (Dropping alone is unsafe: an otherwise-complete artifact
    plus one stray row leaves no structural gap, so the F-checks would pass and ignore the malformed
    YAML.) This is the record-and-surface treatment load_profile already gives assessment rows,
    extended to the public artifacts. A non-list value (absent/null key) yields ([], [])."""
    if not isinstance(x, list):
        return [], []
    rows: list[dict] = []
    malformed: list[int] = []
    for i, r in enumerate(x):
        if isinstance(r, dict):
            rows.append(r)
        else:
            malformed.append(i)
    return rows, malformed


def _flag_malformed(prefix: str, indices: list[int], *, noun: str = "row") -> list[str]:
    """One phrasing for the non-mapping rows a loader held out (record-and-surface): the gate names
    each by index so a complete artifact plus a stray scalar is REJECTED, not silently dropped (the
    drop leaves no structural gap the F-checks would otherwise see). `noun` distinguishes a seat's
    'demand row' from a top-level 'row'; F1/F2/F4/F5 all share this builder."""
    return [f"{prefix}: {noun} {i} is not a mapping (fix the YAML structure)" for i in indices]


INVALID_LEVEL = -1  # a rating that isn't a whole number 1..7; the F-checks reject it cleanly


def _to_level(raw: Any) -> int:
    """Parse a 1..7 rating WITHOUT coercion. int() truncates (int(3.5)==3) and accepts bools
    (int(True)==1), so it must never gate a rating. Accept a genuine int (not bool) or an
    integer-valued string; everything else (float, bool, junk) becomes INVALID_LEVEL so F1/F4/F5
    name it instead of scoring a silently-wrong number."""
    if isinstance(raw, bool):
        return INVALID_LEVEL
    if isinstance(raw, int):
        return raw
    if isinstance(raw, str):
        try:
            return int(raw)          # int("5") -> 5; int("3.5")/int("x") raise -> sentinel
        except ValueError:
            return INVALID_LEVEL
    return INVALID_LEVEL             # float / list / dict / None


@dataclass
class LadderLevel:
    level: int
    name: str
    descriptor: str


@dataclass
class Ladder:
    version: str
    levels: list[LadderLevel]
    signal_rows: list[tuple[str, str]]  # (capability, signal) in file order, dupes kept (F2 gate)
    malformed_levels: list[int] = field(default_factory=list)   # non-mapping `ladder:` rows, by index (F1)
    malformed_signals: list[int] = field(default_factory=list)  # non-mapping `signals:` rows, by index (F2)

    @property
    def signals(self) -> dict[str, str]:
        # Derived, last-wins — matches RoleDemand.by_cap / Profile.by_cap. A doubled row collapses
        # here; F2 inspects signal_rows (not this) to reject it.
        return dict(self.signal_rows)


def load_ladder(path: Path) -> Ladder:
    raw = load_yaml_mapping(path)
    level_rows, mal_levels = _rows(raw.get("ladder"))
    levels = [
        LadderLevel(level=_to_level(lvl.get("level")), name=str(lvl.get("name") or ""),
                    descriptor=str(lvl.get("descriptor") or ""))
        for lvl in level_rows
    ]
    # str(... or "") (not a bare `or ""`): a non-string scalar (descriptor: 1, signal: true) would
    # otherwise reach the F1/F2 `.strip()` and AttributeError instead of the advertised F-check —
    # the same coercion load_profile already applies to evidence/date.
    signal_dicts, mal_signals = _rows(raw.get("signals"))
    signal_rows = [(str(s.get("capability") or ""), str(s.get("signal") or ""))
                   for s in signal_dicts]
    return Ladder(version=str(raw.get("version") or ""), levels=levels, signal_rows=signal_rows,
                  malformed_levels=mal_levels, malformed_signals=mal_signals)


@dataclass
class DemandEntry:
    capability: str
    level: int
    rationale: str


@dataclass
class RoleDemand:
    role: str
    entries: list[DemandEntry]
    malformed_entries: list[int] = field(default_factory=list)  # non-mapping `demand:` rows, by index (F4)

    @property
    def by_cap(self) -> dict[str, int]:
        return {e.capability: e.level for e in self.entries}


@dataclass
class DemandMatrix:
    version: str
    roles: list[RoleDemand]
    malformed_roles: list[int] = field(default_factory=list)  # non-mapping `roles:` rows, by index (F4)

    @property
    def by_role(self) -> dict[str, RoleDemand]:
        return {r.role: r for r in self.roles}


def load_demand(path: Path) -> DemandMatrix:
    raw = load_yaml_mapping(path)
    role_rows, mal_roles = _rows(raw.get("roles"))
    roles = []
    for r in role_rows:
        demand_rows, mal_entries = _rows(r.get("demand"))
        roles.append(RoleDemand(
            # str(... or "") guards a non-string scalar (rationale: 42) from the F6 `.strip()` — parity
            # with the ladder loader / load_profile; a bare `or ""` would leave the int and AttributeError.
            role=str(r.get("role") or ""),
            entries=[DemandEntry(capability=str(e.get("capability") or ""), level=_to_level(e.get("level")),
                                 rationale=str(e.get("rationale") or ""))
                     for e in demand_rows],
            malformed_entries=mal_entries,
        ))
    return DemandMatrix(version=str(raw.get("version") or ""), roles=roles, malformed_roles=mal_roles)


def _f1_ladder(ladder: Ladder) -> list[str]:
    """F1: ladder is exactly levels 1..7, each with a non-empty descriptor."""
    fails: list[str] = []
    levels = sorted(lvl.level for lvl in ladder.levels)
    if levels != list(range(1, 8)):
        fails.append(f"F1 ladder: levels {levels}, need exactly 1..7")
    if any(lvl.level == INVALID_LEVEL for lvl in ladder.levels):
        fails.append("F1 ladder: a level row is not a whole number 1..7")
    for lvl in ladder.levels:
        if not lvl.descriptor.strip():
            fails.append(f"F1 ladder: level {lvl.level} has an empty descriptor")
    # A non-mapping ladder row is held out of `levels` by the loader; name it so a complete 1..7 set
    # plus a stray item is rejected, not silently accepted (the no-gap case `_rows` dropping alone misses).
    return fails + _flag_malformed("F1 ladder", ladder.malformed_levels)


def _f2_signals(ladder: Ladder, active_caps: set[str]) -> list[str]:
    """F2: signals cover every active capability exactly once, each with a non-empty evidence signal."""
    fails: list[str] = []
    sig_caps = set(ladder.signals)
    for cap in sorted(active_caps - sig_caps):
        fails.append(f"F2 signals: missing capability {cap}")
    for cap in sorted(sig_caps - active_caps):
        fails.append(f"F2 signals: capability {cap} not an active library capability")
    # A doubled signal row last-wins in the derived dict above; the raw rows catch the duplicate.
    sig_cap_list = [c for c, _ in ladder.signal_rows]
    for cap in sorted(c for c, n in Counter(sig_cap_list).items() if n > 1):
        fails.append(f"F2 signals: duplicate capability {cap}")
    # Coverage alone is not enough: the ladder must give one *non-empty* evidence signal per active
    # capability (mirrors F1's descriptor / F6's rationale gate), else `fit init` scaffolds blank guidance.
    for cap, sig in ladder.signal_rows:
        if cap in active_caps and not sig.strip():
            fails.append(f"F2 signals: capability {cap} has an empty evidence signal")
    # A non-mapping signal row is held out of signal_rows by the loader; name it so full coverage plus
    # a stray item is rejected rather than silently accepted.
    return fails + _flag_malformed("F2 signals", ladder.malformed_signals)


def _f4_roleset(demand: DemandMatrix, role_maps: dict[str, set[str]]) -> list[str]:
    """F4 (role set): demand roles must be exactly the migrated roles, each declared once."""
    fails: list[str] = []
    droles, mroles = set(demand.by_role), set(role_maps)
    for role in sorted(mroles - droles):
        fails.append(f"F4 role-demand: missing role {role}")
    for role in sorted(droles - mroles):
        fails.append(f"F4 role-demand: unknown role {role}")
    # A doubled seat collapses in by_role/set; count raw ids so it can't pass and get ranked twice.
    role_ids = [r.role for r in demand.roles]
    for role in sorted(r for r, n in Counter(role_ids).items() if n > 1):
        fails.append(f"F4 role-demand: duplicate role {role}")
    # A non-mapping role row is held out of demand.roles by the loader; name it so the full six seats
    # plus a stray item is rejected rather than silently accepted.
    return fails + _flag_malformed("F4 role-demand", demand.malformed_roles)


def _check_seat_demand(rd: RoleDemand, role_maps: dict[str, set[str]],
                       active_caps: set[str]) -> list[str]:
    """Per-seat F4 (level range, in-seat duplicate), F6 (rationale), and F3 (demand set EQUALS this
    seat's maps_to union, and every demanded cap is an active library capability)."""
    # A non-mapping demand row is held out of rd.entries; name it (by seat + index) so a complete
    # demand set plus a stray item is rejected rather than silently accepted.
    fails = _flag_malformed(f"F4 {rd.role}", rd.malformed_entries, noun="demand row")
    seen: set[str] = set()
    for e in rd.entries:
        # F4: level range; no duplicate capability within a seat.
        if e.level == INVALID_LEVEL:
            fails.append(f"F4 {rd.role}/{e.capability}: level rating must be a whole number 1..7")
        elif not (1 <= e.level <= 7):
            fails.append(f"F4 {rd.role}/{e.capability}: level {e.level} out of 1..7")
        if e.capability in seen:
            fails.append(f"F4 {rd.role}: duplicate capability {e.capability}")
        seen.add(e.capability)
        # F6: rationale present (D7 provenance gate).
        if not e.rationale.strip():
            fails.append(f"F6 {rd.role}/{e.capability}: empty rationale")
    # F3: demand set EQUALS this seat's maps_to union (missing AND extra named).
    want = role_maps.get(rd.role, set())
    for cap in sorted(want - seen):
        fails.append(f"F3 {rd.role}: missing demand for mapped capability {cap}")
    for cap in sorted(seen - want):
        fails.append(f"F3 {rd.role}: extra demand capability {cap} not in maps_to union")
    # A demanded capability must also resolve to an ACTIVE library capability. A spine `maps_to`
    # typo/retired id mirrored into demand passes the set-equality check above (demand == maps_to
    # union) yet leaves the seat permanently unrankable, because validate_profile rejects every
    # assessment for a non-active cap. Catch it here so the public model can't validate "clean"
    # while quietly demanding a capability nobody can ever satisfy.
    for cap in sorted(seen - active_caps):
        fails.append(f"F3 {rd.role}: demand capability {cap} not an active library capability")
    return fails


def validate_public(ladder: Ladder, demand: DemandMatrix, *, active_caps: set[str],
                    role_maps: dict[str, set[str]]) -> list[str]:
    """F1–F4 + F6 (public, CI-safe; no profile needed), as a flat concatenation of the per-rule
    checks plus one per-seat pass. `role_maps` maps each migrated role to its maps_to UNION — demand
    must EQUAL it per role (F3)."""
    fails = _f1_ladder(ladder) + _f2_signals(ladder, active_caps) + _f4_roleset(demand, role_maps)
    for rd in demand.roles:
        fails += _check_seat_demand(rd, role_maps, active_caps)
    return fails


@dataclass
class Assessment:
    capability: str
    level: int
    evidence: str
    date: str


@dataclass
class Profile:
    id: str
    name: str
    assessments: list[Assessment]
    malformed_rows: list[int] = field(default_factory=list)  # non-mapping rows, by file index (F5)
    malformed_header: bool = False  # `profile:` present but not a mapping (e.g. a scalar/list) (F5)
    malformed_assessments: bool = False  # `assessments:` present but not a list (scalar/mapping) (F5)

    @property
    def by_cap(self) -> dict[str, Assessment]:
        # Last-wins on duplicate capabilities; validate_profile (F5) must be run first to reject dupes.
        return {a.capability: a for a in self.assessments}


def load_profile(path: Path) -> Profile:
    raw = load_yaml_mapping(path)
    # A non-mapping `profile:` header (`profile: tester`, `profile: [tester]`) is truthy, so `or {}`
    # would not catch it and `p.get(...)` would traceback before F5 runs. Coerce + flag it so F5 names
    # the structural problem cleanly. An explicit null header (None) is the legit empty case, not malformed.
    raw_p = raw.get("profile")
    malformed_header = raw_p is not None and not isinstance(raw_p, dict)
    p = raw_p if isinstance(raw_p, dict) else {}
    # A non-list `assessments:` (`assessments: 1`, or a mapping) is truthy, so `or []` can't catch it
    # and enumerate() would traceback on a non-iterable / walk a mapping as keys before F5 runs. Coerce
    # + flag it so F5 names the structural problem cleanly (mirrors the header guard above).
    raw_a = raw.get("assessments")
    malformed_assessments = raw_a is not None and not isinstance(raw_a, list)
    assessments = []
    malformed: list[int] = []
    for i, a in enumerate(raw_a if isinstance(raw_a, list) else []):
        if not isinstance(a, dict):
            malformed.append(i)  # a non-mapping row: F5 surfaces it instead of a silent drop
            continue
        level = a.get("level")
        # A blank/absent level marks an unassessed capability (the scaffold default): it is
        # excluded from scoring, never imputed. Only rows the user has rated (level present)
        # become assessments; F5 then validates them.
        if level is None or (isinstance(level, str) and not level.strip()):
            continue
        # Soft-load the remaining fields so F5 reports a clean message rather than tracebacking on a
        # hand-edited profile. str(... or "") (not a bare `or ""`) on every text field: a non-string
        # capability is the sharp one — a list/dict value is UNHASHABLE, so the bare form would reach
        # validate_profile's `capability in active_caps`/`in seen` and raise `TypeError: unhashable
        # type` instead of the advertised F5. Coercing it to its str form makes it a clean
        # "not an active library capability" (parity with evidence/date and the public loaders).
        assessments.append(Assessment(
            capability=str(a.get("capability") or ""), level=_to_level(level),
            evidence=str(a.get("evidence") or ""), date=str(a.get("date") or ""),
        ))
    return Profile(id=str(p.get("id") or ""), name=str(p.get("name") or ""),
                   assessments=assessments, malformed_rows=malformed,
                   malformed_header=malformed_header, malformed_assessments=malformed_assessments)


def validate_profile(profile: Profile, *, active_caps: set[str]) -> list[str]:
    """F5: id slug, capability resolution + uniqueness, level range, evidence present,
    date in YYYY-MM-DD format (calendar validity not checked)."""
    fails: list[str] = []
    if profile.malformed_header:
        # A coerced non-mapping header zeroes the id; report the structural problem, not a misleading
        # "id '' must be slug" (the user wrote `profile: tester`, their id isn't what's wrong).
        fails.append("F5 profile: header is not a mapping — expected id/name keys (fix the YAML structure)")
    elif not _SLUG.match(profile.id):
        fails.append(
            f"F5 profile.id {profile.id!r}: must be slug ^[a-z0-9]([a-z0-9-]*[a-z0-9])?$ (becomes a filename)"
        )
    if profile.malformed_assessments:
        fails.append("F5 profile: assessments is not a list — expected a sequence of capability rows "
                     "(fix the YAML structure)")
    fails += _flag_malformed("F5 assessment", profile.malformed_rows)
    seen: set[str] = set()
    for a in profile.assessments:
        if a.capability not in active_caps:
            fails.append(f"F5 {a.capability}: not an active library capability")
        if a.capability in seen:
            fails.append(f"F5 {a.capability}: duplicate assessment")
        seen.add(a.capability)
        if a.level == INVALID_LEVEL:
            fails.append(f"F5 {a.capability}: level rating must be a whole number 1..7")
        elif not (1 <= a.level <= 7):
            fails.append(f"F5 {a.capability}: level {a.level} out of 1..7")
        if not a.evidence.strip():
            fails.append(f"F5 {a.capability}: empty evidence (ratings must be evidence-backed)")
        if not _ISO_DATE.match(a.date):
            fails.append(f"F5 {a.capability}: date {a.date!r} not ISO (YYYY-MM-DD)")
    return fails


@dataclass
class CapGap:
    capability: str
    required: int
    yours: int | None     # None = unassessed
    gap: int               # max(0, required - yours), 0 if unassessed (excluded from score)


@dataclass
class SeatScore:
    role: str
    demanded: int
    assessed: int
    raw: int               # Σ gap*required over assessed
    fit: float | None      # raw / Σ required over assessed; None if assessed == 0
    coverage: float | None  # met / assessed; None if assessed == 0
    gaps: list[CapGap]

    @property
    def rankable(self) -> bool:
        # Every demanded capability rated (assessed == demanded), stated as an integer compare
        # rather than an assessed/demanded ratio so the intent is plain without float reasoning.
        return self.assessed > 0 and self.assessed == self.demanded


@dataclass
class FitResult:
    ranked: list[SeatScore] = field(default_factory=list)       # ordered best→worst
    insufficient: list[SeatScore] = field(default_factory=list)  # assessed>0 but incomplete, held out
    no_data: list[SeatScore] = field(default_factory=list)       # assessed==0
    divergent_roles: set[str] = field(default_factory=set)
    included_incomplete: bool = False


def score_seat(rd: RoleDemand, profile: Profile) -> SeatScore:
    have = profile.by_cap
    gaps: list[CapGap] = []
    raw = 0
    sum_req = 0
    met = 0
    assessed = 0
    for e in rd.entries:
        a = have.get(e.capability)
        yours = a.level if a else None
        if yours is None:
            gaps.append(CapGap(e.capability, e.level, None, 0))
            continue
        assessed += 1
        g = max(0, e.level - yours)
        gaps.append(CapGap(e.capability, e.level, yours, g))
        raw += g * e.level
        sum_req += e.level
        if yours >= e.level:
            met += 1
    fit = (raw / sum_req) if sum_req else None
    coverage = (met / assessed) if assessed else None
    return SeatScore(role=rd.role, demanded=len(rd.entries), assessed=assessed,
                     raw=raw, fit=fit, coverage=coverage, gaps=gaps)


def _positions(scores: list[SeatScore], key: Callable[[SeatScore], Any]) -> dict[str, int]:
    return {s.role: i for i, s in enumerate(sorted(scores, key=key))}


def _fit_key(s: SeatScore) -> tuple:
    """Primary ranking key: lower fit, then higher coverage, then lower raw, then role id. Both keys
    are module-level so the tie-break / raw-vs-fit divergence policy is directly testable. An eligible
    seat always has assessed>0, so fit/coverage are floats here; `or 0.0` only keeps the unary-minus
    total for the type-checker (None never reaches a key in practice)."""
    return (s.fit, -(s.coverage or 0.0), s.raw, s.role)


def _raw_key(s: SeatScore) -> tuple:
    """Alternate ordering by raw levels-to-close; where it disagrees with _fit_key the seat is flagged
    divergent (the report surfaces that the two readings rank it differently)."""
    return (s.raw, -(s.coverage or 0.0), s.role)


def compute_fit(demand: DemandMatrix, profile: Profile, *, include_incomplete: bool = False) -> FitResult:
    """Rank seats by fit. Assumes validate_public + validate_profile have already passed; scoring
    does NOT re-validate, so an unvalidated profile (e.g. an INVALID_LEVEL rating) scores garbage."""
    scores = [score_seat(rd, profile) for rd in demand.roles]
    no_data = [s for s in scores if s.assessed == 0]
    scored = [s for s in scores if s.assessed > 0]
    if include_incomplete:
        eligible, deferred = scored, []
    else:
        eligible = [s for s in scored if s.rankable]
        deferred = [s for s in scored if not s.rankable]

    ranked = sorted(eligible, key=_fit_key)
    pos_fit = {s.role: i for i, s in enumerate(ranked)}  # ranked is already the _fit_key ordering
    pos_raw = _positions(eligible, _raw_key)
    divergent = {r for r in pos_fit if pos_fit[r] != pos_raw[r]}
    return FitResult(ranked=ranked, insufficient=deferred, no_data=no_data,
                     divergent_roles=divergent, included_incomplete=include_incomplete)


def resolve_profile_dir(repo_root: Path, arg: str | None, env: dict[str, str]) -> Path:
    """--profile  >  $COMPETENCY_PROFILE_DIR  >  default sibling ../competency-profile."""
    if arg:
        return Path(arg).expanduser()
    env_dir = env.get("COMPETENCY_PROFILE_DIR")
    if env_dir:
        return Path(env_dir).expanduser()
    return repo_root.parent / "competency-profile"


def assert_writable(out_path: Path, profile_dir: Path, repo_root: Path) -> None:
    """Belt-and-braces write guard (D6): the resolved path must stay UNDER the profile dir and
    must NOT fall inside the framework repo tree. Raises ValueError otherwise."""
    out = out_path.resolve()
    pdir = profile_dir.resolve()
    repo = repo_root.resolve()
    if out == repo or repo in out.parents:
        raise ValueError(f"refusing to write inside the framework repo: {out}")
    if out != pdir and pdir not in out.parents:
        raise ValueError(f"refusing to write outside the profile directory {pdir}: {out}")


def scaffold_profile(active_caps: set[str], ladder: Ladder, profile_id: str, name: str) -> str:
    header = yaml.safe_dump({"id": profile_id, "name": name}, default_flow_style=False,
                            sort_keys=False, allow_unicode=True).strip()
    lines = ["version: v1.0", "profile:"]
    lines += [f"  {ln}" for ln in header.splitlines()]
    lines += [
        "# Rate yourself 1–7 on each capability (see the ladder). Every rating needs evidence.",
        "# Leave a capability's level blank to mark it unassessed (excluded from scoring).",
        "assessments:",
    ]
    for cap in sorted(active_caps):
        signal = ladder.signals.get(cap, "")
        lines.append(f"  # {cap}: {signal}".rstrip())
        lines.append(f"  - capability: {cap}")
        lines.append("    level:        # 1..7")
        lines.append('    evidence: ""  # concrete accomplishment — required')
        lines.append("    date: 2026-01-01")
    return "\n".join(lines) + "\n"


def _fmt(x: float | None) -> str:
    return "—" if x is None else f"{x:.2f}"


def _completeness_phrase(seat: SeatScore, *, framing: str = "assessed") -> str:
    """One builder for a seat's partial-coverage phrase, shared by all four spots that used to
    hand-build it (ranking note, insufficient bullet, both incomplete gap headings). The default
    `framing="assessed"` ("{assessed} of {demanded} assessed") states the partial basis a rough-read
    fit was scored over; `framing="unassessed"` ("{unassessed} of {demanded} unassessed") foregrounds
    the blocking gap for a seat held out of the ranking. Same assessed/unassessed split the inline
    strings made — now in one place, and matching the `fit run` console summary's framing per case."""
    if framing == "unassessed":
        return f"{seat.demanded - seat.assessed} of {seat.demanded} unassessed"
    return f"{seat.assessed} of {seat.demanded} assessed"


def _seat_gap_lines(seat: SeatScore, heading: str) -> list[str]:
    lines = [f"### {heading}", "", "| Capability | required | yours | gap |", "|---|---|---|---|"]
    for g in sorted(seat.gaps, key=lambda g: (-g.gap, g.capability)):
        yours = "—" if g.yours is None else str(g.yours)
        lines.append(f"| {g.capability} | {g.required} | {yours} | {g.gap} |")
    lines.append("")
    return lines


def _ranking_table(result: FitResult) -> list[str]:
    header = "| # | Seat | fit (mean gap) | raw (levels to close) | coverage | note |"
    out = ["", "## Seat ranking", "", header,
           "|---|------|----------------|-----------------------|----------|------|"]
    for i, s in enumerate(result.ranked, 1):
        note = "⚠ raw/fit order diverges" if s.role in result.divergent_roles else ""
        if not s.rankable:
            # Surface completeness (comp_S = assessed/demanded) inline: a rough-read seat scored over
            # 1 of many demanded caps must not read like an authoritative fit (design §4, legibility).
            note = (note + f" · incomplete rough read ({_completeness_phrase(s)})").strip(" ·")
        out.append(f"| {i} | {s.role} | {_fmt(s.fit)} | {s.raw} | {_fmt(s.coverage)} | {note} |")
    return out


def _insufficient_block(result: FitResult) -> list[str]:
    if not result.insufficient:
        return []
    out = ["", "## Insufficient data (held out of ranking)", ""]
    for s in result.insufficient:
        out.append(f"- **{s.role}** — {_completeness_phrase(s, framing='unassessed')}")
    return out


def _no_data_block(result: FitResult) -> list[str]:
    if not result.no_data:
        return []
    out = ["", "## No data", ""]
    for s in result.no_data:
        out.append(f"- **{s.role}** — none of its {s.demanded} demanded capabilities assessed")
    return out


def render_report(result: FitResult, profile: Profile, provenance: dict[str, str]) -> str:
    out: list[str] = [f"# Fit report — {profile.name}", ""]
    out.append(f"- Profile: `{profile.id}` · {len(profile.assessments)} capabilities assessed")
    out.append(f"- Scoring model (pinned, D7): ladder `{provenance['ladder']}` · "
               f"demand `{provenance['demand']}` · library `{provenance['library']}`")
    if result.included_incomplete:
        out.append("- ⚠ `--include-incomplete`: incomplete seats are folded in as a rough read.")
    out += _ranking_table(result) + _insufficient_block(result) + _no_data_block(result)
    if result.ranked or result.insufficient:
        out += ["", "## Per-seat gaps", ""]
        for s in result.ranked:
            # A rough-read seat folded into the ranking carries its completeness in the heading too,
            # mirroring the insufficient-block headings — the gap table alone wouldn't show how partial it is.
            heading = s.role if s.rankable else f"{s.role} (incomplete — {_completeness_phrase(s)})"
            out += _seat_gap_lines(s, heading)
        for s in result.insufficient:
            out += _seat_gap_lines(
                s, f"{s.role} (incomplete — {_completeness_phrase(s, framing='unassessed')})")
    return "\n".join(out) + "\n"
