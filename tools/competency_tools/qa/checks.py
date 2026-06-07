# tools/competency_tools/qa/checks.py
"""The verification gate: `validate_run` (input-freshness precondition + the registered check
suite) and `render_report`. Each check is a pure `(ctx: _RunCtx) -> list[str]`; they aggregate
independently so the report lists every problem at once rather than failing on the first."""
from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

from ..config import RoleConfig, load_role
from .models import (
    FINDINGS_NAME,
    UNVERIFIED_TAG,
    WORKLIST_NAME,
    Findings,
    ProseFinding,
    WorkList,
    load_findings,
    load_worklist,
)
from .scan import _oneline, build_manifest, load_qa_config

# _UNVERIFIED_RE is derived from models.UNVERIFIED_TAG so the canonical tag string and its
# validator cannot drift; _VOLATILE_RE pins the other canonical proposed-tag shape (style.md).
_UNVERIFIED_RE = re.compile(r"^" + re.escape(UNVERIFIED_TAG) + r"$")
_VOLATILE_RE = re.compile(r"^\[Volatile - verified ([A-Z][a-z]+) (\d{4}), reverify before use\]$")

_STATUSES = {"ok", "changed", "dead", "redirected", "unverifiable"}
_PROSE_CLAIM_CLASSES = {"external", "internal"}  # the agent's class for a stat/claim finding


def _now() -> datetime:
    # Indirection so tests can freeze the clock. The `frozen_now` fixture patches
    # `qa.checks._now` — THIS module's binding — because validate_run (the only caller) resolves
    # `_now` here; patching the `qa` façade attribute would not take effect on a moved function.
    return datetime.now(timezone.utc)  # noqa: UP017 — keep timezone.utc explicit


@dataclass
class _RunCtx:
    """The inputs every qa-report check shares. Bundled into one object so each check reads
    only the fields it needs (ctx.wl, ctx.fnd, ...) instead of carrying a uniform four-arg
    signature with unused parameters."""
    rc: RoleConfig
    wl: WorkList
    fnd: Findings
    now: datetime


# Registry of post-freshness checks, each (ctx: _RunCtx) -> list[str]. A check appends itself
# here via @_check at import time, so _CHECKS order == source-definition order == the order
# problems appear in validate_run's output. The checks aggregate independently, so that order is
# cosmetic, not load-bearing. check_input_freshness is deliberately NOT decorated: it is a
# precondition validate_run runs first and short-circuits on, not a peer check.
_CHECKS = []


def _check(fn):
    _CHECKS.append(fn)
    return fn


def _all_findings(fnd: Findings):
    yield from fnd.sources
    yield from fnd.prose_claims


def _is_internal(f) -> bool:
    """True for a prose finding the agent declared a non-web `internal` framework value
    (issue #32). The full invariant it must satisfy (status ok, null tag, no evidence, an
    observed note) is enforced once in check_claim_class; other checks read this named
    predicate instead of re-deriving the carve-out. Always False for a SourceFinding (no
    claim_class attribute), so the source path is unaffected."""
    return getattr(f, "claim_class", None) == "internal"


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
            fails.append(f"{f.fid}: malformed proposed_tag {t!r}")
    return fails


@_check
def check_evidence(ctx: _RunCtx) -> list[str]:
    wl, fnd = ctx.wl, ctx.fnd
    tier = {s.key: s.tier for s in wl.sources}
    tier.update({p.id: p.tier for p in wl.prose_claims})
    fails = []
    for f in _all_findings(fnd):
        # A declared-internal framework value (issue #32) has no live source to evidence;
        # check_claim_class owns enforcing that it carries none, so the deep-tier evidence
        # requirement must not also fire on it. (A mis-marked `internal` on a claim/tag kind is
        # still rejected by check_claim_class — which fails the run anyway — so skipping here
        # only avoids a redundant second complaint about the same finding.)
        if _is_internal(f):
            continue
        fid = f.fid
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
        fid = f.fid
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
        fid, st, tag = f.fid, f.status, f.proposed_tag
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


def _check_internal_value(f: ProseFinding) -> list[str]:
    """The status/tag/evidence/observed quartet a declared `internal` value must satisfy: a
    non-web framework figure has no live source, so it MUST be status ok, proposed_tag null,
    carry NO evidence, and explain itself in `observed`. The null tag is what guarantees qa-fix
    never splices a freshness/[UNVERIFIED] tag into canonical prose; forbidding evidence stops
    the agent improvising a quote."""
    fails = []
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
    `observed` (the quartet is enforced in `_check_internal_value`).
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
            fails += _check_internal_value(f)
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
