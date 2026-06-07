# tools/competency_tools/qa/scan.py
"""The deterministic input side of QA: scan the spine + prose into a verification work-list.

Two products: the input *manifest* (sha256 of every file qa-prep consumes, so a post-prep
edit stales the run) and the *prose-claim scanner* (external %-stats, citation-attributed
dated/numbered claims, and pre-existing freshness tags), plus `build_worklist` that ties the
sources + prose claims together. Behaviour-defining detail lives in the per-function comments.
"""
from __future__ import annotations

import hashlib
import re
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

from .._yamlio import load_yaml_mapping
from ..config import RoleConfig, load_role
from ..models import load_sources
from ..render import format_citation
from .models import WorkList, WorkProseClaim, WorkSource

# Bump on any change to the prose scanner or the manifest file-set: a version change
# invalidates pre-existing work-lists, forcing a re-prep so committed findings cannot drift
# from the current scanner. The per-version rationale (what each bump changed and why) lives in
# git history — PRs #30 (computed/table-cell exclusions), #31 (the `claim` kind), #33 (the
# claim_anchor gate), #34/#35 (the §4 crosswalks hash). See `scan_prose_claims` for the live
# scope-and-exclusions contract.
QA_PREP_VERSION = 5
DEFAULT_RUN_WINDOW_HOURS = 48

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
    raw = load_yaml_mapping(role_yaml)
    qa_block = raw.get("qa") or {}
    window = qa_block.get("run_window_hours")  # explicit null -> default (else timedelta TypeErrors)
    return {
        "volatility_patterns": qa_block.get("volatility_patterns") or [],
        "run_window_hours": DEFAULT_RUN_WINDOW_HOURS if window is None else window,
    }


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


@dataclass
class _Feature:
    """A scanned prose feature before it becomes a WorkProseClaim: the [start, end) span of
    the feature within its file, its kind, and the file it came from. The file text is NOT
    carried here — it is stored once per file in scan_prose_claims' `texts` map and the span
    indexes into it (avoiding a copy of the whole file on every feature)."""
    rel: str
    start: int
    end: int
    kind: str


def _emit_clause_claim(text: str, m: re.Match, kind: str, rel: str,
                       feats: list[_Feature], end: int | None = None) -> None:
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
    feats.append(_Feature(rel, m.start(), end, kind))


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


def _claim_anchor_map(rc: RoleConfig) -> dict[str, bool | None]:
    """{source key -> its claim_anchor setting} for the role's sources: True (a benchmark the
    `claim` gate fires on), False (a reviewed internal cadence/standard), or None (unset — a
    candidate claim_anchor_notices surfaces as a possible missed external claim)."""
    return {s.key: s.claim_anchor
            for s in load_sources(rc.spine_path("sources.yaml")).iter_sources()}


def _iter_prose(rc: RoleConfig) -> Iterator[tuple[str, str]]:
    """Yield (role-dir-relative path, text) for every prose/*.md in sorted order — the single
    place the prose glob + read lives, shared by the scanner and the claim-anchor notice pass."""
    for md in sorted((rc.role_dir / "prose").glob("*.md")):
        yield f"prose/{md.name}", md.read_text(encoding="utf-8")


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
    anchor_map = _claim_anchor_map(rc)
    feats: list[_Feature] = []
    texts: dict[str, str] = {}  # rel -> file text, stored once and indexed by each _Feature span
    for rel, text in _iter_prose(rc):
        texts[rel] = text
        for m in _TAG_RE.finditer(text):
            kind = "volatile-tag" if m.group(0).startswith("[Volatile") else "unverified-tag"
            feats.append(_Feature(rel, m.start(), m.end(), kind))
        for m in _STAT_RE.finditer(text):
            if _is_computed_stat(text, m.start()) or _in_table_row(text, m.start()):
                continue  # internal: formula/worked-example arithmetic or table-cell value
            _emit_clause_claim(text, m, "stat", rel, feats)  # glyph % — no citation gate
        for m, end, key in _iter_claim_candidates(text):
            if anchor_map.get(key) is True:  # fail-closed: only an explicit benchmark fires
                _emit_clause_claim(text, m, "claim", rel, feats, end)
    feats.sort(key=lambda f: (f.rel, f.start))
    claims: list[WorkProseClaim] = []
    for i, ft in enumerate(feats, start=1):
        text = texts[ft.rel]
        anchor, lo = unique_anchor(text, ft.start, ft.end)
        claims.append(WorkProseClaim(
            id=f"PC-{i:03d}", kind=ft.kind, file=ft.rel,
            excerpt=_oneline(text[max(0, ft.start - 20):ft.end + 20]),
            anchor=anchor, tier="deep",
            # The clause end maps to offset (end - lo) inside the grown anchor; that, not the
            # anchor end, is where qa-fix splices the tag for a stat/claim.
            insert_at=(ft.end - lo) if ft.kind in ("stat", "claim") else None,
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
    anchor_map = _claim_anchor_map(rc)
    out: list[str] = []
    for rel, text in _iter_prose(rc):
        for m, _, key in _iter_claim_candidates(text):
            if anchor_map.get(key) is None:
                out.append(
                    f"{rel}: {m.group(0)!r} cites untagged source [{key}] — set "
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
