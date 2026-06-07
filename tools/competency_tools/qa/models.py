# tools/competency_tools/qa/models.py
"""QA data model: the work-list / findings dataclasses and their YAML (de)serialization.

The work-list is tool-authored (`qa-prep`); the findings file is agent-authored (the live
verification pass). Both round-trip through here. The loaders deliberately tolerate explicit
YAML nulls (see `_ts`/`_evidence`) so an agent-written null surfaces as a clean validation
problem downstream rather than a `TypeError` at load time.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import yaml

from .._yamlio import load_yaml_mapping

WORKLIST_NAME = "_qa-worklist.yaml"
FINDINGS_NAME = "_qa-findings.yaml"
REPORT_NAME = "_qa-research-report.md"

# Canonical proposed-tag shape (style.md). qa-prep/agent must emit exactly this string; the
# `checks` module derives `_UNVERIFIED_RE` from it so the literal and its validator cannot drift.
UNVERIFIED_TAG = "[UNVERIFIED - confirm before use]"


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

    @property
    def fid(self) -> str:
        return self.key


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

    @property
    def fid(self) -> str:
        return self.id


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
    raw = load_yaml_mapping(Path(path))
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
    raw = load_yaml_mapping(Path(path))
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


def write_worklist(wl: WorkList, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(
        yaml.safe_dump(asdict(wl), sort_keys=False, allow_unicode=True), encoding="utf-8")
