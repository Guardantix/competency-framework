# tools/competency_tools/qa.py
from __future__ import annotations

import hashlib
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

import yaml

from .config import RoleConfig, load_role
from .models import load_sources
from .render import format_citation, render_role

# 5: manifest_files hashes spine/crosswalks.yaml (the §4 source after PR #34 moved the
#    crosswalk tables out of prose) for prose-inclusive scopes (issue #35 gap a). Before #34
#    §4 lived in prose and was hashed, so a post-qa-prep crosswalk-cell edit tripped the
#    freshness check; the migration silently dropped that coverage. The §4 figures themselves
#    are NOT separately claim-scanned (gap b, deferred) — see scan_prose_claims for why.
# 4: the `kind: claim` citation gate now also requires the cited source to be a
#    `claim_anchor: true` benchmark (PR #33 review). Bare citation-adjacency over-fired on
#    internal cadences whose clause happens to end on a framework/standard citation
#    ("Practice drill (30-60 days) [wcag]", "Over 90 to 180 days ... [svpg]"): real in cpo
#    (×3) and cio (×1), not just the ciso the PR validated. Keying on the source's type
#    (fail-closed: untagged never fires) suppresses those without losing single-value
#    benchmarks (241 days [ibm], four business days [sec], 48 percent [gartner]).
# 3: scan_prose_claims also emits `kind: claim` for citation-attributed dated/numbered
#    assertions the `%`-glyph stat scanner misses — day-counts/regulatory windows ("241
#    days", "four business days") and spelled-out percentages ("10.9 percent") (issue #31).
# 2: scan_prose_claims excludes inline-arithmetic % (worked examples / KPI formula calcs)
#    and gives stats a separate insert offset (PR #30 review). A version change invalidates
#    pre-existing work-lists, forcing a re-prep so committed findings cannot drift from the
#    current scanner.
QA_PREP_VERSION = 5
DEFAULT_RUN_WINDOW_HOURS = 48

WORKLIST_NAME = "_qa-worklist.yaml"
FINDINGS_NAME = "_qa-findings.yaml"
REPORT_NAME = "_qa-research-report.md"

UNVERIFIED_TAG = "[UNVERIFIED - confirm before use]"
# Canonical proposed-tag shapes (style.md). qa-prep/agent must emit exactly these.
# _UNVERIFIED_RE is derived from UNVERIFIED_TAG so the two cannot drift.
_UNVERIFIED_RE = re.compile(r"^" + re.escape(UNVERIFIED_TAG) + r"$")
_VOLATILE_RE = re.compile(r"^\[Volatile - verified ([A-Z][a-z]+) (\d{4}), reverify before use\]$")

_STATUSES = {"ok", "changed", "dead", "redirected", "unverifiable"}


@dataclass
class WorkSource:
    key: str
    citation_label: str
    url: str
    group: str
    claim: str
    volatility_class: str | None
    tier: str  # "deep" | "cheap"


@dataclass
class WorkProseClaim:
    id: str
    kind: str  # "stat" | "claim" | "volatile-tag" | "unverified-tag"
    file: str  # role-dir-relative, e.g. "prose/sections1-4.md"
    excerpt: str
    anchor: str  # exact, unique substring of `file` — qa-fix's locate target
    tier: str  # always "deep"
    # For a `stat`/`claim`, the offset WITHIN `anchor` where qa-fix splices the freshness
    # tag (the claim's clause end). The anchor may grow rightward past the clause for
    # uniqueness, so the locate target and the write point are not the same position —
    # splicing at `insert_at` keeps the tag at the claim and never mid-word in the
    # disambiguation context. None for tag kinds (those re-stamp in place) and for
    # legacy work-lists (qa-fix then falls back to appending at the anchor end).
    insert_at: int | None = None


@dataclass
class WorkList:
    role: str
    access_date: str
    inputs: dict  # {"qa_prep_version": int, "scope": str, "files": {rel_path: "sha256:..."}}
    sources: list[WorkSource]
    prose_claims: list[WorkProseClaim]


@dataclass
class Evidence:
    url: str
    quote: str
    fetched_at: str  # ISO 8601 with timezone


@dataclass
class SourceFinding:
    key: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None


@dataclass
class ProseFinding:
    id: str
    status: str
    observed: str
    evidence: list[Evidence]
    proposed_tag: str | None
    anchor: str
    # The agent's classification of a `stat`/`claim` prose item: "external" (a web-verifiable
    # benchmark — the default when absent, the historical behavior) or "internal" (a non-web
    # framework value: a target the framework sets, a worked-example result, or an
    # illustrative/hypothetical figure). The scanner cannot separate the two syntactically —
    # an external 22% and an internal 100% can share one sentence — so the agent declares it
    # and check_claim_class makes the declaration safe: an "internal" value has no live source,
    # so it must carry status ok, proposed_tag null, and NO evidence, which is exactly what
    # keeps qa-fix from stamping a freshness/[UNVERIFIED] tag into canonical prose and stops
    # the agent improvising a quote (issue #32). Null on tag kinds (a re-stamp has no such
    # external/internal distinction).
    claim_class: str | None = None


@dataclass
class Findings:
    role: str
    verified_at: str
    sources: list[SourceFinding] = field(default_factory=list)
    prose_claims: list[ProseFinding] = field(default_factory=list)


def _ts(v: Any) -> str:
    """Coerce a YAML date/timestamp field to a string. PyYAML parses an unquoted ISO
    date/timestamp as a date/datetime, so str() brings it back; an explicit YAML null
    maps to "" (not the truthy literal "None"), so downstream falsiness checks still
    treat it as missing rather than letting "None" slip past."""
    return "" if v is None else str(v)


def load_worklist(path: str | Path) -> WorkList:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return WorkList(
        role=raw["role"],
        access_date=_ts(raw["access_date"]),
        inputs=raw["inputs"],
        sources=[WorkSource(**s) for s in (raw.get("sources") or [])],
        prose_claims=[WorkProseClaim(**p) for p in (raw.get("prose_claims") or [])],
    )


def _evidence(items: list[dict] | None) -> list[Evidence]:
    # _ts coerces fetched_at back to a string and maps a YAML null to "" so check_evidence
    # flags it as missing; url/quote `or ""` keeps the str type hint honest on explicit nulls.
    return [Evidence(url=e.get("url") or "", quote=e.get("quote") or "",
                     fetched_at=_ts(e.get("fetched_at"))) for e in (items or [])]


def load_findings(path: str | Path) -> Findings:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return Findings(
        role=raw["role"],
        verified_at=_ts(raw["verified_at"]),
        sources=[SourceFinding(key=s["key"], status=s["status"], observed=s.get("observed") or "",
                               evidence=_evidence(s.get("evidence")),
                               proposed_tag=s.get("proposed_tag")) for s in (raw.get("sources") or [])],
        prose_claims=[ProseFinding(id=p["id"], status=p["status"], observed=p.get("observed") or "",
                                   evidence=_evidence(p.get("evidence")),
                                   proposed_tag=p.get("proposed_tag"), anchor=p["anchor"],
                                   claim_class=p.get("claim_class"))
                      for p in (raw.get("prose_claims") or [])],
    )


def _sha256(path: Path) -> str:
    return "sha256:" + hashlib.sha256(Path(path).read_bytes()).hexdigest()


def manifest_files(rc: RoleConfig, scope: str = "tiered") -> dict[str, str]:
    """sha256 of every file qa-prep consumes for `scope`, by role-dir-relative path.
    A source-only run (scope == "sources") never scans prose or §4, so its manifest omits
    both the prose glob and spine/crosswalks.yaml — otherwise an unrelated prose/crosswalk
    edit between qa-prep and qa-report would falsely reject the run. For prose-inclusive
    scopes: spine/crosswalks.yaml (the §4 source after PR #34 moved the crosswalk tables out
    of prose) is hashed when present, so a post-qa-prep crosswalk-cell edit is detected by
    validate_run's input-freshness check (issue #35 gap a — restores coverage the migration
    dropped; the §4 figures are not separately claim-scanned, see scan_prose_claims); and the
    prose dir is globbed in sorted order so an ADDED prose file shows up as a new key. The
    crosswalks hash is existence-guarded for the same reason the prose glob is implicit: an
    absent file simply contributes no key (and an added one is later caught as 'added')."""
    out = {
        "role.yaml": _sha256(rc.role_dir / "role.yaml"),
        "spine/sources.yaml": _sha256(rc.spine_path("sources.yaml")),
    }
    if scope != "sources":
        crosswalks = rc.spine_path("crosswalks.yaml")
        if crosswalks.exists():
            out["spine/crosswalks.yaml"] = _sha256(crosswalks)
        for md in sorted((rc.role_dir / "prose").glob("*.md")):
            out[f"prose/{md.name}"] = _sha256(md)
    return out


def build_manifest(rc: RoleConfig, scope: str = "tiered") -> dict:
    # `scope` is persisted so check_input_freshness rebuilds the SAME file set at report
    # time (a source-only manifest must stay prose-free, or report would see prose as added).
    return {"qa_prep_version": QA_PREP_VERSION, "scope": scope, "files": manifest_files(rc, scope)}


# Universal volatile categories from prompts/caio-framework.md:59 (spec §4). A role
# extends this via role.yaml `qa.volatility_patterns`; role patterns are tried first.
DEFAULT_VOLATILITY_PATTERNS = [
    {"class": "eu-ai-act", "match": r"EU AI Act|Digital Omnibus|Regulation \(EU\) 2024/1689|AI Office"},
    {"class": "us-federal-ai", "match": r"\bOMB\b|Executive Order|\bEO \d|federal CAIO|White House"},
    {"class": "us-state-ai", "match": r"Colorado AI Act|state AI law|\bSB ?\d|California.*\bAI\b"},
    {"class": "atlas-owasp", "match": r"MITRE ATLAS|OWASP"},
    {"class": "credential-bok", "match": r"body of knowledge|\bCBK\b|prerequisite|credential"},
    {"class": "adoption-stat", "match": r"\d{1,3}\s?%|adoption|prevalence|surveyed"},
]


def classify_volatility(text: str, extra: list[dict] | None = None) -> str | None:
    for rule in (extra or []) + DEFAULT_VOLATILITY_PATTERNS:
        if re.search(rule["match"], text, re.I):
            return rule["class"]
    return None


def load_qa_config(role_yaml: Path) -> dict:
    raw = yaml.safe_load(Path(role_yaml).read_text(encoding="utf-8")) or {}
    qa_block = raw.get("qa") or {}
    window = qa_block.get("run_window_hours")  # explicit null -> default (else timedelta TypeErrors)
    return {
        "volatility_patterns": qa_block.get("volatility_patterns") or [],
        "run_window_hours": DEFAULT_RUN_WINDOW_HOURS if window is None else window,
    }


_STAT_RE = re.compile(r"\d+(?:\.\d+)?\s?%")
# A dated/numbered claim the glyph-`%` stat scanner misses (issue #31): a spelled-out
# percentage ("10.9 percent"), or a day-count / regulatory window ("241 days", "241-day",
# "four business days"). Hours/weeks/months are deliberately out — in this corpus those
# are exclusively internal worked-example results (MTTD/MTTR) and methodology cadences,
# not externally-attributed benchmarks. These forms are ambiguous with internal usage
# ("60-day plan", "100 percent target"), so scan_prose_claims gates them on a citation to
# a `claim_anchor` benchmark source (the external-attribution signal) — see there.
# The (?<![\w-]) on the day-count branch stops a spelled-out number from matching as the
# suffix of a larger hyphenated one ("four days" inside "twenty-four days") (PR #33 review).
_CLAIM_RE = re.compile(
    r"\b\d+(?:\.\d+)?\s+percent\b"
    r"|(?<![\w-])\b(?:\d+(?:\.\d+)?|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)"
    r"[\s-]+(?:business[\s-]+)?days?\b",
    re.I,
)
_TAG_RE = re.compile(r"\[(?:Volatile|UNVERIFIED)\b[^\]]*\]")
# An arithmetic right-hand side: only numbers, operators, and grouping — no letters.
# Used to spot a % that is the *result of a calculation* on its line.
_ARITH_RHS_RE = re.compile(r"[\d\s().,/x×*+\-]*")


def _is_computed_stat(text: str, start: int) -> bool:
    """True when the % at `start` is an inline-arithmetic result — the right-hand side of
    an '=' whose left operand (on this line) is only numbers/operators. These are worked
    examples and KPI formula calculations (e.g. '(230 / 250) x 100 = 92%', 'SLA = 92%'),
    not external benchmarks, so the live web agent cannot verify them and qa-fix must
    never stamp a freshness/[UNVERIFIED] tag onto canonical illustrative arithmetic. A
    cited benchmark like '30% of breaches [verizon-dbir]' has prose (letters) between any
    '=' and the %, so it is correctly NOT treated as computed."""
    line_start = text.rfind("\n", 0, start) + 1
    left = text[line_start:start]
    if "=" not in left:
        return False
    after_eq = left[left.rfind("=") + 1:]
    return _ARITH_RHS_RE.fullmatch(after_eq) is not None


def _in_table_row(text: str, start: int) -> bool:
    """True when the % at `start` sits in a markdown table row (a line whose first
    non-space char is '|', with multiple column delimiters). Table-cell percentages are
    internal framework values — competency-domain weights, crosswalk scoring/alignment
    cells — not external web claims, so qa-fix must not stamp a tag into a table cell
    (which would also break the row's column structure). NOTE: this excludes the
    syntactically-clean internal class only; internal 'targets' stated in running prose
    (e.g. 'target 100% for privileged accounts') have no such signal and are deferred
    (see scan_prose_claims)."""
    line_start = text.rfind("\n", 0, start) + 1
    nl = text.find("\n", start)
    line = text[line_start: nl if nl != -1 else len(text)]
    return line.lstrip().startswith("|") and line.count("|") >= 2


def _oneline(s: str) -> str:
    return " ".join((s or "").split()).replace("|", "\\|")


def unique_anchor(text: str, start: int, end: int, cap: int = 200) -> tuple[str, int]:
    """Grow the [start, end) window (right, then left) until the slice occurs exactly
    once in `text`, or `cap` chars is reached. Return (anchor, lo) where lo is the
    window's left index, so a caller can map the original [start, end) feature back to
    an offset within the grown anchor. The anchor is qa-fix's locate target; tags like
    '[UNVERIFIED - confirm before use]' repeat across a file, so a bare feature span is
    not unique on its own — surrounding context makes it so. Because growth can move the
    right edge past the feature's clause end, the locate target is NOT necessarily the
    write point (see WorkProseClaim.insert_at)."""
    lo, hi = start, end
    while text.count(text[lo:hi]) > 1 and (hi - lo) < cap:
        grew = False
        if hi < len(text):
            hi += 1
            grew = True
        if text.count(text[lo:hi]) > 1 and lo > 0:
            lo -= 1
            grew = True
        if not grew:
            break
    return text[lo:hi], lo


def _stat_clause_end(text: str, end: int) -> int:
    """Extend a stat span right to a natural clause boundary: the next '[' (a
    citation), a newline, or a sentence-ending '. ' — so a tag inserted after the
    anchor lands at the end of the claim, not mid-word."""
    i = end
    while i < len(text):
        ch = text[i]
        if ch in "[\n":
            break
        if ch == "." and i + 1 < len(text) and text[i + 1] == " ":
            break
        i += 1
    return i


def _emit_clause_claim(text: str, m: re.Match, kind: str, rel: str,
                       feats: list[tuple[str, int, int, str, str]],
                       end: int | None = None) -> None:
    """Append a clause-terminated feature (a `stat` glyph-% or a `claim` dated/numbered
    assertion). Both splice their tag at the clause end, so both go through the same
    extraction: drop computed/table-cell internals, find the clause end, and trim trailing
    space. The kind-specific gate (which terminator counts as "external") is applied by the
    caller before calling in. The caller may pass a pre-computed `end` (the claim path
    already locates the clause end for its citation gate) to avoid re-scanning."""
    if end is None:
        end = _stat_clause_end(text, m.end())
    # A freshness tag immediately after the feature (the clause terminates on a
    # [Volatile]/[UNVERIFIED]) means that tag claim already owns re-stamping for this
    # number. Emitting a separate feature too would let qa-fix append a second, redundant
    # tag in front of the existing one on a repeat cycle, so skip it.
    if end < len(text) and _TAG_RE.match(text, end):
        return
    while end > m.end() and text[end - 1].isspace():  # no trailing space in the anchor
        end -= 1
    feats.append((rel, m.start(), end, kind, text))


def _iter_claim_candidates(text: str):
    """Yield (m, end, source_key) for every _CLAIM_RE match whose clause is citation-
    terminated — i.e. it is not a computed/table-cell internal, and its clause end (the
    next '['/'\\n'/'. ') lands on a real source citation '[key]', not a freshness tag and
    not a sentence/EOF boundary. `source_key` is the key inside that bracket; the caller
    applies the claim_anchor gate (scan_prose_claims emits, claim_anchor_notices reports).
    A non-citation terminator means an internal cadence/worked-example/target and is not
    yielded at all."""
    for m in _CLAIM_RE.finditer(text):
        if _is_computed_stat(text, m.start()) or _in_table_row(text, m.start()):
            continue
        end = _stat_clause_end(text, m.end())
        if end >= len(text) or text[end] != "[" or _TAG_RE.match(text, end):
            continue  # internal cadence/example/target, or subsumed by an existing tag
        close = text.find("]", end)
        if close == -1:
            continue
        yield m, end, text[end + 1:close]


def scan_prose_claims(rc: RoleConfig) -> list[WorkProseClaim]:
    # Scope: external %-glyph stats; citation-attributed dated/numbered `claim`s (issue #31);
    # and pre-existing [Volatile]/[UNVERIFIED] tags. Exclusions keep qa-fix from corrupting
    # canonical prose: (1) a % that is an inline arithmetic result (a worked example / KPI
    # formula calc) is internal, not a web claim (_is_computed_stat); (2) a % or claim inside
    # a markdown table cell is an internal framework value — a domain weight or crosswalk
    # scoring cell (_in_table_row); (3) a feature already carrying a freshness tag is subsumed
    # by that tag.
    #
    # The `claim` kind (day-counts/regulatory windows + spelled-out percentages, _CLAIM_RE)
    # is gated TWICE: its clause must terminate on a `[source-key]` citation (_iter_claim_
    # candidates) AND that source must be a `claim_anchor: true` benchmark. Bare citation-
    # adjacency alone over-fired (PR #33 review): an internal cadence whose clause happens to
    # end on a framework/standard citation — "Practice drill (30-60 days) [wcag]", "Over 90 to
    # 180 days, transition teams ... [svpg]", "Practice drill (30 to 60 days): ... [sfia-9]" —
    # looks identical to an external benchmark. Real in cpo (×3) and cio (×1), not just the
    # ciso the PR first validated. The cited source's TYPE is the discriminator: a benchmark/
    # report/regulation that publishes the figure (ibm-breach-cost, ians-budget-benchmark,
    # sec-cyber-disclosure, gartner-cio-agenda, dora-devops) fires; a framework/standard cited
    # for its method (wcag, sfia-9, svpg, nist-ai-rmf), where the adjacent number is the role's
    # own cadence, does not. The gate is FAIL-CLOSED: an untagged source never fires, so qa-fix
    # can never stamp a tag onto canonical prose by accident; validate surfaces untagged-but-
    # claim-adjacent sources as "possible missed claim" (claim_anchor_notices) so a new
    # benchmark left untagged does not drift silently. Glyph `%` stats are NOT gated at all (the
    # glyph is itself a strong statistic signal); the spelled-out "N percent" form is weaker, so
    # it rides this gated claim path rather than broadening _STAT_RE.
    #
    # One internal class remains deferred: stated internal "targets" written WITH a glyph %
    # (e.g. "target 100% for privileged accounts") still match _STAT_RE and lack a non-web-claim
    # convention to separate them from external figures (issue #32). Any change here bumps
    # QA_PREP_VERSION.
    #
    # Section 4 (the crosswalk tables) is deliberately NOT scanned here (issue #35 gap b),
    # even though after PR #34 it renders from spine/crosswalks.yaml rather than prose. Three
    # reasons: (1) crosswalk CELLS are framework MAPPINGS — competency->target, a confidence
    # rating, a [Public-documented]/[Inferred] provenance tag — the same internal class
    # _in_table_row already excludes, and they render as table rows (so they would be excluded
    # even if §4 were scanned); (2) the only external figures in §4 sit in free-text chrome
    # (a load_bearing/preamble line) and RESTATE figures already scanned in prose — e.g. ciso's
    # "69% / ~3x [gartner-odm]" is the same datum as the prose "about 69% of top performers"
    # stat — so scanning §4 would duplicate, not extend, coverage; (3) §4 is rendered from
    # structured YAML, so there is no editable prose anchor for qa-fix to splice a tag into
    # (output/ is never hand-edited), making any §4 claim report-only — a weaker contract than
    # this prose-claim path's find->verify->validate->auto-fix. The real exposure (a post-prep
    # crosswalk edit going unnoticed) is closed by hashing spine/crosswalks.yaml in
    # manifest_files (gap a), which stales the run and forces a re-prep + re-verification.
    anchor = {s.key: s.claim_anchor for s in load_sources(rc.spine_path("sources.yaml")).iter_sources()}
    feats: list[tuple[str, int, int, str, str]] = []  # (relpath, start, end, kind, text)
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        text = md.read_text(encoding="utf-8")
        rel = f"prose/{md.name}"
        for m in _TAG_RE.finditer(text):
            kind = "volatile-tag" if m.group(0).startswith("[Volatile") else "unverified-tag"
            feats.append((rel, m.start(), m.end(), kind, text))
        for m in _STAT_RE.finditer(text):
            if _is_computed_stat(text, m.start()) or _in_table_row(text, m.start()):
                continue  # internal: formula/worked-example arithmetic or table-cell value
            _emit_clause_claim(text, m, "stat", rel, feats)  # glyph % — no citation gate
        for m, end, key in _iter_claim_candidates(text):
            if anchor.get(key) is True:  # fail-closed: only an explicit benchmark fires
                _emit_clause_claim(text, m, "claim", rel, feats, end)
    feats.sort(key=lambda f: (f[0], f[1]))
    claims: list[WorkProseClaim] = []
    for i, (rel, s, e, kind, text) in enumerate(feats, start=1):
        anchor, lo = unique_anchor(text, s, e)
        claims.append(WorkProseClaim(
            id=f"PC-{i:03d}", kind=kind, file=rel,
            excerpt=_oneline(text[max(0, s - 20):e + 20]),
            anchor=anchor, tier="deep",
            # The clause end e maps to offset (e - lo) inside the grown anchor; that, not the
            # anchor end, is where qa-fix splices the tag for a stat/claim.
            insert_at=(e - lo) if kind in ("stat", "claim") else None,
        ))
    return claims


def claim_anchor_notices(rc: RoleConfig) -> list[str]:
    """Non-fatal diagnostic for `validate`: a dated/numbered figure whose clause cites a
    source with NO `claim_anchor` setting (state None). Such a figure neither fires (fail-
    closed) nor is confirmed internal, so it may be a real external claim left undiscovered.
    Surfacing it means a newly-added benchmark that someone forgot to tag shows up as a
    "possible missed claim" instead of drifting silently. An explicit `claim_anchor: false`
    (a reviewed internal cadence/standard) is silent here, so once every claim-adjacent
    source is classified this list is empty."""
    anchor = {s.key: s.claim_anchor for s in load_sources(rc.spine_path("sources.yaml")).iter_sources()}
    out: list[str] = []
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        text = md.read_text(encoding="utf-8")
        for m, _, key in _iter_claim_candidates(text):
            if anchor.get(key) is None:
                out.append(
                    f"prose/{md.name}: {m.group(0)!r} cites untagged source [{key}] — set "
                    f"claim_anchor: true (external benchmark) or false (internal) in sources.yaml")
    return out


def build_worklist(role_yaml: Path, scope: str = "tiered") -> WorkList:
    """Deterministically derive the verification work-list from the spine + prose.
    scope: 'tiered' (default — deep iff volatile, else cheap; prose included),
    'all' (every source deep), 'volatile' (only volatility-matched sources),
    'sources' (skip prose scanning)."""
    rc = load_role(role_yaml)
    sources = load_sources(rc.spine_path("sources.yaml"))
    nmap = sources.number_map()
    group_of = {s.key: g.name for g in sources.groups for s in g.sources}
    extra = load_qa_config(rc.role_dir / "role.yaml")["volatility_patterns"]

    work_sources: list[WorkSource] = []
    for src in sources.iter_sources():
        vclass = classify_volatility(f"{src.title} {src.url}", extra)
        if scope == "volatile" and vclass is None:
            continue
        tier = "deep" if (scope == "all" or vclass is not None) else "cheap"
        work_sources.append(WorkSource(
            key=src.key, citation_label=format_citation(nmap[src.key]),
            url=src.url, group=group_of[src.key], claim=src.title,
            volatility_class=vclass, tier=tier,
        ))

    prose_claims = [] if scope == "sources" else scan_prose_claims(rc)
    return WorkList(
        role=rc.id, access_date=sources.access_date, inputs=build_manifest(rc, scope),
        sources=work_sources, prose_claims=prose_claims,
    )


def write_worklist(wl: WorkList, path: Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        yaml.safe_dump(asdict(wl), sort_keys=False, allow_unicode=True), encoding="utf-8")


def _now() -> datetime:  # indirection so tests can freeze the clock
    return datetime.now(timezone.utc)  # noqa: UP017 — keep timezone importable as qa.timezone


@dataclass
class _RunCtx:
    """The inputs every qa-report check shares. Bundled into one object so each check reads
    only the fields it needs (ctx.wl, ctx.fnd, ...) instead of carrying a uniform four-arg
    signature with unused parameters."""
    rc: RoleConfig
    wl: WorkList
    fnd: Findings
    now: datetime


_CHECKS = []  # registry of post-freshness checks: (ctx: _RunCtx) -> list[str]


def _check(fn):
    _CHECKS.append(fn)
    return fn


def _all_findings(fnd: Findings):
    yield from fnd.sources
    yield from fnd.prose_claims


def _fid(f) -> str:
    # SourceFinding always has a (non-empty) `key`, ProseFinding an `id`; the `or ""` only
    # narrows the type away from None for the dict-key/format-string uses below.
    return getattr(f, "key", None) or getattr(f, "id", None) or ""


def check_input_freshness(ctx: _RunCtx) -> list[str]:
    # Rebuild the manifest for the work-list's own scope so a source-only run (prose-free
    # manifest) is not rejected by an unrelated prose edit; pre-scope work-lists default to
    # "tiered" (the full file set), so they validate exactly as before.
    wl = ctx.wl
    current = build_manifest(ctx.rc, wl.inputs.get("scope", "tiered"))
    fails: list[str] = []
    if wl.inputs.get("qa_prep_version") != current["qa_prep_version"]:
        fails.append(
            f"qa_prep_version changed ({wl.inputs.get('qa_prep_version')} -> "
            f"{current['qa_prep_version']}); re-run qa-prep")
    old, new = wl.inputs.get("files") or {}, current["files"]  # null files -> {} (else set() TypeErrors)
    for path in sorted(set(old) | set(new)):
        if path not in old:
            fails.append(f"{path} added since qa-prep; re-run qa-prep")
        elif path not in new:
            fails.append(f"{path} removed since qa-prep; re-run qa-prep")
        elif old[path] != new[path]:
            fails.append(f"{path} changed since qa-prep; re-run qa-prep")
    return fails


def _exactly_once(label: str, want: list[str], got: list[str]) -> list[str]:
    gc = Counter(got)
    fails = [f"{label} {k} missing from findings" for k in want if gc[k] == 0]
    dups = sorted(k for k, n in gc.items() if n > 1)
    if dups:
        fails.append(f"{label} duplicated in findings: {dups}")
    return fails


@_check
def check_completeness(ctx: _RunCtx) -> list[str]:
    wl, fnd = ctx.wl, ctx.fnd
    fails = _exactly_once("source", [s.key for s in wl.sources], [f.key for f in fnd.sources])
    fails += _exactly_once("prose-claim", [p.id for p in wl.prose_claims],
                           [f.id for f in fnd.prose_claims])
    return fails


@_check
def check_no_fabrication(ctx: _RunCtx) -> list[str]:
    wl, fnd = ctx.wl, ctx.fnd
    want_src = {s.key for s in wl.sources}
    want_pc = {p.id for p in wl.prose_claims}
    fails = [f"findings has unknown source key {f.key!r} (not in work-list)"
             for f in fnd.sources if f.key not in want_src]
    fails += [f"findings has unknown prose-claim id {f.id!r} (not in work-list)"
              for f in fnd.prose_claims if f.id not in want_pc]
    return fails


@_check
def check_tags_wellformed(ctx: _RunCtx) -> list[str]:
    fails = []
    for f in _all_findings(ctx.fnd):
        t = f.proposed_tag
        if t is not None and not (_UNVERIFIED_RE.match(t) or _VOLATILE_RE.match(t)):
            fails.append(f"{_fid(f)}: malformed proposed_tag {t!r}")
    return fails


@_check
def check_evidence(ctx: _RunCtx) -> list[str]:
    wl, fnd = ctx.wl, ctx.fnd
    tier = {s.key: s.tier for s in wl.sources}
    tier.update({p.id: p.tier for p in wl.prose_claims})
    fails = []
    for f in _all_findings(fnd):
        # An internal, non-web framework value (issue #32) has no live source to evidence;
        # check_claim_class requires it to carry NO evidence and an explanatory `observed`
        # instead, so the deep-tier evidence requirement must not also fire on it. The checks
        # run independently and aggregate, so this `continue` also skips a mis-marked `internal`
        # on a claim/tag kind rather than catching it here — that stays safe because
        # check_claim_class independently rejects those, failing the run anyway; suppressing the
        # evidence error here only avoids a redundant second complaint about the same finding.
        if getattr(f, "claim_class", None) == "internal":
            continue
        fid = _fid(f)
        t = tier.get(fid)
        if not f.evidence:
            fails.append(f"{fid}: no evidence ({t}-tier, status {f.status})")
            continue
        for i, e in enumerate(f.evidence):
            if not e.url or not e.fetched_at:
                fails.append(f"{fid}: evidence[{i}] missing url/fetched_at")
            if t == "deep" and not e.quote:
                fails.append(f"{fid}: deep evidence[{i}] missing quote")
    return fails


def validate_run(role_yaml: Path) -> list[str]:
    rc = load_role(role_yaml)
    scratch = rc.role_dir / "_scratch"
    wl_path, fnd_path = scratch / WORKLIST_NAME, scratch / FINDINGS_NAME
    if not wl_path.exists():
        return [f"no work-list at {wl_path}; run `qa-prep {rc.id}`"]
    if not fnd_path.exists():
        return [f"no findings at {fnd_path}; run the verification agent first"]
    wl, fnd = load_worklist(wl_path), load_findings(fnd_path)
    if wl.role != rc.id:
        return [f"work-list role {wl.role!r} != {rc.id!r}"]
    if fnd.role != rc.id:
        return [f"findings role {fnd.role!r} != {rc.id!r}"]
    ctx = _RunCtx(rc=rc, wl=wl, fnd=fnd, now=_now())
    fresh = check_input_freshness(ctx)
    if fresh:  # precondition: a stale work-list invalidates every other check
        return fresh
    out: list[str] = []
    for fn in _CHECKS:
        out += fn(ctx)
    return out


def _parse_ts(s: str) -> datetime:
    dt = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
    # The QA prompt requires a timezone on verified_at/fetched_at. A naive datetime would
    # raise TypeError (not ValueError) when compared to the tz-aware now/verified_at, crashing
    # qa-report; rejecting it here routes the failure through the callers' ValueError handlers.
    if dt.tzinfo is None:
        raise ValueError("timestamp is missing a timezone")
    return dt


@_check
def check_anchor_uniqueness(ctx: _RunCtx) -> list[str]:
    rc, wl, fnd = ctx.rc, ctx.wl, ctx.fnd
    wl_by_id = {p.id: p for p in wl.prose_claims}
    cache: dict[Path, str] = {}
    fails = []
    for f in fnd.prose_claims:
        wp = wl_by_id.get(f.id)
        if wp is None:  # fabrication handled by check_no_fabrication
            continue
        if f.anchor != wp.anchor:
            fails.append(f"{f.id}: findings anchor does not match work-list anchor")
            continue
        path = rc.role_dir / wp.file
        text = cache.setdefault(path, path.read_text(encoding="utf-8"))
        n = text.count(f.anchor)
        if n != 1:
            fails.append(f"{f.id}: anchor matches {n}x in {wp.file} (need exactly 1)")
    return fails


@_check
def check_date_consistency(ctx: _RunCtx) -> list[str]:
    rc, fnd, now = ctx.rc, ctx.fnd, ctx.now
    fails = []
    try:
        vat = _parse_ts(fnd.verified_at)
    except ValueError:
        return [f"verified_at not a timezone-aware ISO 8601 timestamp: {fnd.verified_at!r}"]
    if vat > now:
        fails.append(f"verified_at {fnd.verified_at} is in the future")
    window = timedelta(hours=load_qa_config(rc.role_dir / "role.yaml")["run_window_hours"])
    vmonth = vat.astimezone(timezone.utc).strftime("%B %Y")  # noqa: UP017
    for f in _all_findings(fnd):
        fid = _fid(f)
        for i, e in enumerate(f.evidence):
            try:
                ft = _parse_ts(e.fetched_at)
            except ValueError:
                fails.append(
                    f"{fid}: evidence[{i}].fetched_at not a timezone-aware ISO 8601 timestamp: "
                    f"{e.fetched_at!r}")
                continue
            if ft > vat:
                fails.append(f"{fid}: evidence[{i}] fetched_at after verified_at")
            elif ft < vat - window:
                fails.append(f"{fid}: evidence[{i}] fetched_at outside run window")
        if f.proposed_tag:
            m = _VOLATILE_RE.match(f.proposed_tag)
            if m and f"{m.group(1)} {m.group(2)}" != vmonth:
                fails.append(
                    f"{fid}: Volatile tag month {m.group(1)} {m.group(2)} != verified_at month {vmonth}")
    return fails


@_check
def check_status_tag_binding(ctx: _RunCtx) -> list[str]:
    wl, fnd = ctx.wl, ctx.fnd
    kind = {p.id: p.kind for p in wl.prose_claims}
    fails = []
    for f in _all_findings(fnd):
        fid, st, tag = _fid(f), f.status, f.proposed_tag
        if st not in _STATUSES:
            fails.append(f"{fid}: unknown status {st!r}")
            continue
        if st in ("dead", "unverifiable"):
            if not (tag and _UNVERIFIED_RE.match(tag)):
                fails.append(f"{fid}: status {st} requires {UNVERIFIED_TAG}, got {tag!r}")
        elif st in ("changed", "redirected"):
            if not (tag and (_UNVERIFIED_RE.match(tag) or _VOLATILE_RE.match(tag))):
                fails.append(f"{fid}: status {st} requires a canonical Volatile/UNVERIFIED tag, got {tag!r}")
        elif st == "ok":
            if kind.get(fid) == "volatile-tag":
                if not (tag and _VOLATILE_RE.match(tag)):
                    fails.append(f"{fid}: ok re-stamp of a volatile-tag requires a Volatile tag, got {tag!r}")
            elif tag is not None:
                # a verified-ok stat/source/unverified-tag must carry no tag; otherwise qa-fix
                # would stamp a false [UNVERIFIED]/[Volatile] onto a claim that actually holds.
                fails.append(f"{fid}: status ok requires no proposed_tag, got {tag!r}")
    return fails


_PROSE_CLAIM_CLASSES = {"external", "internal"}  # the agent's class for a stat/claim finding


@_check
def check_claim_class(ctx: _RunCtx) -> list[str]:
    """Guard the external/internal classification the agent puts on each `stat`/`claim`
    prose finding (issue #32). An "internal" value is a non-web framework figure — a target
    the framework sets ("target 100% for privileged accounts"), a worked-example result
    ("63%"), or an illustrative/hypothetical number ("the Board cuts the budget by 20%") —
    that the scanner cannot tell apart from an external benchmark syntactically (an external
    22% and an internal 100% can share one sentence), so the live agent declares it. This
    makes the declaration safe and consistent: an internal value has no live source, so it
    MUST be status ok, proposed_tag null, carry NO web evidence, and explain itself in
    `observed`. The null tag is what guarantees qa-fix never splices a freshness/[UNVERIFIED]
    tag into canonical prose; forbidding evidence stops the agent improvising a quote.
    `external` (or absent) is valid on both stat and claim kinds; `internal` is valid only on
    a `stat` — a `claim` is external by construction (scan_prose_claims emits it only when the
    clause cites a claim_anchor source that publishes the figure), so `internal` on a claim
    (which would exempt it from live verification) is rejected. On a tag-kind (re-stamp)
    finding any claim_class is meaningless and is rejected."""
    wl, fnd = ctx.wl, ctx.fnd
    kind = {p.id: p.kind for p in wl.prose_claims}
    fails = []
    for f in fnd.prose_claims:
        k = kind.get(f.id)
        if k is None:  # a fabricated id -> check_no_fabrication owns it
            continue
        cc = f.claim_class
        if k in ("volatile-tag", "unverified-tag"):
            if cc is not None:
                fails.append(f"{f.id}: claim_class {cc!r} not allowed on a {k} (re-stamp) finding")
            continue
        if cc is None:  # default: an external, web-verifiable claim (unchanged behavior)
            continue
        if cc not in _PROSE_CLAIM_CLASSES:
            fails.append(f"{f.id}: unknown claim_class {cc!r} (expected external or internal)")
            continue
        if k == "claim" and cc == "internal":
            # A `claim` is external by construction (scan_prose_claims emits it only when the
            # clause cites a claim_anchor benchmark/regulation that publishes the figure).
            # `internal` would exempt it from the live-verification + evidence requirement, so a
            # misclassified SEC/IBM-style figure could pass unverified. Only a `stat`, which the
            # scanner genuinely cannot tell from an internal target, may be internal.
            fails.append(
                f"{f.id}: claim_class internal not allowed on a claim finding "
                f"(a claim cites a claim_anchor source and is external by construction)")
            continue
        if cc == "internal":
            if f.status != "ok":
                fails.append(f"{f.id}: claim_class internal requires status ok, got {f.status!r}")
            if f.proposed_tag is not None:
                fails.append(
                    f"{f.id}: claim_class internal requires proposed_tag null, got {f.proposed_tag!r}")
            if f.evidence:
                fails.append(
                    f"{f.id}: claim_class internal must carry no evidence "
                    f"(a non-web framework value has no live source)")
            if not f.observed.strip():
                fails.append(
                    f"{f.id}: claim_class internal requires an observed note naming the internal value")
    return fails


def _top_reverify(fnd: Findings) -> str:
    # "ok" is the only status with no human follow-up; every other status in _STATUSES
    # (changed/dead/redirected/unverifiable) requires a proposed tag per
    # check_status_tag_binding, so any of them belongs in this one-screen summary. Match
    # render_report's `flagged` filter (status != "ok") rather than an enumerated subset,
    # which silently dropped `redirected`.
    for f in fnd.sources:
        if f.status != "ok":
            return f"`{f.key}` is **{f.status}** — {_oneline(f.observed)}"
    for f in fnd.prose_claims:
        if f.status != "ok":
            return f"`{f.id}` is **{f.status}** — {_oneline(f.observed)}"
    return "_nothing flagged; every source resolved and every claim held._"


def render_report(wl: WorkList, fnd: Findings) -> str:
    counts = Counter(f.status for f in _all_findings(fnd))
    label = {s.key: s.citation_label for s in wl.sources}
    lines = [
        f"# QA research report: {wl.role}", "",
        f"- verified_at: {fnd.verified_at}",
        f"- framework access_date: {wl.access_date}",
        f"- sources: {len(fnd.sources)} | prose claims: {len(fnd.prose_claims)}",
        "- status counts: " + ", ".join(f"{k}={counts[k]}" for k in sorted(counts)),
        "", "## Sources", "",
        "| key | label | status | proposed tag | observed |",
        "|---|---|---|---|---|",
    ]
    for f in fnd.sources:
        lines.append(
            f"| {f.key} | {label.get(f.key, '')} | {f.status} | "
            f"{f.proposed_tag or ''} | {_oneline(f.observed)} |")
    lines += ["", "## Flagged prose claims", ""]
    flagged = [f for f in fnd.prose_claims if f.status != "ok" or f.proposed_tag]
    if not flagged:
        lines.append("_none_")
    for f in flagged:
        lines.append(f"- **{f.id}** [{f.status}] {f.proposed_tag or ''} — {_oneline(f.observed)}")
        for e in f.evidence:
            lines.append(f"  - evidence: {e.url} ({e.fetched_at})")
    lines += ["", "## Most important to reverify", "", _top_reverify(fnd)]
    return "\n".join(lines).rstrip() + "\n"


def _apply_one(text: str, wp: WorkProseClaim, tag: str) -> tuple[str, bool]:
    """Apply one tag to `text`; return (new_text, did_write). Acts only on an exact,
    unique anchor; non-unique/absent -> no write. Idempotent."""
    if text.count(wp.anchor) != 1:
        return text, False
    if wp.kind in ("stat", "claim"):
        # Splice the tag at the claim's clause end inside the anchor, not at the anchor
        # end — the anchor may have grown rightward past the claim for uniqueness, and
        # appending there would land mid-word in the disambiguation context. A `claim`
        # (dated/numbered assertion) shares this insertion path with `stat`, never the
        # tag-replacement path below. Legacy work-lists (insert_at is None) fall back to
        # appending at the anchor end.
        off = wp.insert_at if wp.insert_at is not None else len(wp.anchor)
        tagged = f"{wp.anchor[:off]} {tag}{wp.anchor[off:]}"
        if tagged in text:  # already tagged
            return text, False
        return text.replace(wp.anchor, tagged, 1), True
    # volatile-tag / unverified-tag: replace the embedded [..] tag inside the anchor
    new_anchor = _TAG_RE.sub(lambda _: tag, wp.anchor, count=1)
    if new_anchor == wp.anchor:  # same tag already present
        return text, False
    return text.replace(wp.anchor, new_anchor, 1), True


def apply_fix(role_yaml: Path) -> tuple[bool, Any]:
    """Fail-closed, transactional. Returns (True, {"applied":[...], "skipped":[...]})
    on success, or (False, [problems]) when validate_run rejects the run or a write/
    render fails (in which case prose, output, AND the _shared views are restored
    byte-for-byte)."""
    rc = load_role(role_yaml)
    problems = validate_run(role_yaml)
    if problems:
        return False, problems

    scratch = rc.role_dir / "_scratch"
    wl = load_worklist(scratch / WORKLIST_NAME)
    fnd = load_findings(scratch / FINDINGS_NAME)
    wl_by_id = {p.id: p for p in wl.prose_claims}

    edits_by_file: dict[Path, list[tuple[WorkProseClaim, str]]] = {}
    for f in fnd.prose_claims:
        wp = wl_by_id.get(f.id)
        if wp is None or not f.proposed_tag:
            continue
        edits_by_file.setdefault(rc.role_dir / wp.file, []).append((wp, f.proposed_tag))

    prose_backup = {p: p.read_text(encoding="utf-8") for p in edits_by_file}
    # render_role writes the output parts AND re-renders the _shared/*.md contract views
    # (for roles with contract_views), so snapshot both — a render failure must restore the
    # shared views alongside the output. The glob covers every role with a committed
    # _shared/ (the only roles qa-fix runs against) and is empty for a contract_views-free
    # fixture, so it is a no-op there.
    out_files = [rc.output_path(part.file) for part in rc.parts]
    out_files += sorted((rc.role_dir / "_shared").glob("*.md"))
    out_backup = {p: (p.read_text(encoding="utf-8") if p.exists() else None) for p in out_files}

    applied: list[str] = []
    skipped: list[str] = []
    try:
        for path, edits in edits_by_file.items():
            text = path.read_text(encoding="utf-8")
            for wp, tag in edits:
                text, did = _apply_one(text, wp, tag)
                (applied if did else skipped).append(wp.id)
            path.write_text(text, encoding="utf-8")
        render_role(role_yaml)
    except Exception as e:  # broad on purpose: any write/render error triggers full rollback
        for p, t in prose_backup.items():
            p.write_text(t, encoding="utf-8")
        for p, t in out_backup.items():
            if t is None:
                if p.exists():
                    p.unlink()
            else:
                p.write_text(t, encoding="utf-8")
        return False, [f"qa-fix failed, rolled back (no files changed): {e}"]
    return True, {"applied": applied, "skipped": skipped}
