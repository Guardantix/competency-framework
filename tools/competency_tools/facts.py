from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

ROLES = ("cio", "cto", "cpo", "ciso", "coo", "caio")
# The library owns the four shared "what it is" fields (see _MANAGED in the sync section); the
# role keeps marker/sid/confidence/claim_anchor.
# Em-dash (U+2014) + the always-forbidden exotic dashes (every role bans U+2015/U+2012/U+2212).
# Fact values inject into any section incl. Part 2, where the legacy oracle bans em-dash too.
_VALUE_DASHES = {"—", "―", "‒", "−"}
# Source title/ref_note render only into §14 (Part 3), where em-dash is allowed; ban only the exotics.
_REF_DASHES = {"―", "‒", "−"}


def _load(path: Path) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8")) or {}


@dataclass
class Verification:
    status: str = "live"  # live | volatile | unverified
    verified_at: str = ""
    evidence: str = ""
    fetched_at: str = ""


@dataclass
class SharedSource:
    key: str
    title: str
    url: str
    publisher: str = ""
    ref_note: str = ""
    used_by: list[str] = field(default_factory=list)
    verification: Verification | None = None


@dataclass
class Fact:
    id: str
    label: str
    value: str
    source: str
    used_by: list[str] = field(default_factory=list)
    verification: Verification | None = None


@dataclass
class FactsLibrary:
    version: str
    sources: list[SharedSource]
    facts: list[Fact]

    @property
    def source_by_key(self) -> dict[str, SharedSource]:
        return {s.key: s for s in self.sources}

    @property
    def fact_by_id(self) -> dict[str, Fact]:
        return {f.id: f for f in self.facts}


def _verification(raw: dict | None) -> Verification | None:
    if not raw:
        return None
    return Verification(
        status=raw.get("status", "live"),
        verified_at=str(raw.get("verified_at", "")),
        evidence=raw.get("evidence", "") or "",
        fetched_at=str(raw.get("fetched_at", "")),
    )


def load_facts_library(path: Path) -> FactsLibrary:
    raw = _load(path)
    sources = [
        SharedSource(
            key=s["key"], title=s["title"], url=s["url"],
            publisher=s.get("publisher", "") or "", ref_note=s.get("ref_note", "") or "",
            used_by=list(s.get("used_by") or []), verification=_verification(s.get("verification")),
        )
        for s in raw.get("sources") or []
    ]
    facts = [
        Fact(
            id=f["id"], label=f.get("label", ""), value=f["value"], source=f["source"],
            used_by=list(f.get("used_by") or []), verification=_verification(f.get("verification")),
        )
        for f in raw.get("facts") or []
    ]
    return FactsLibrary(version=str(raw.get("version", "")), sources=sources, facts=facts)


def _month_year(iso: str) -> str:
    y, m, _ = (iso.split("-") + ["1", "1"])[:3]
    return f"{date(int(y), int(m), 1):%B %Y}"


def status_tag(v: Verification | None) -> str:
    """Compute the rendered hedge from verification status (spec §3.2). Plain hyphens only."""
    if v is None or v.status == "live":
        return ""
    if v.status == "volatile":
        if not v.verified_at:
            raise ValueError("volatile verification requires a verified_at date")
        return f"[Volatile - verified {_month_year(v.verified_at)}, reverify before use]"
    if v.status == "unverified":
        return "[UNVERIFIED - confirm before use]"
    raise ValueError(f"unknown verification status {v.status!r}")


def fact_render_map(lib: FactsLibrary) -> dict[str, tuple[str, str]]:
    """id -> (value, computed status tag), consumed by render.apply_facts."""
    return {f.id: (f.value, status_tag(f.verification)) for f in lib.facts}


def _lint_dashes(label: str, text: str, banned: set[str], fails: list[str]) -> None:
    bad = sorted({c for c in text if c in banned})
    if bad:
        codes = ", ".join(f"U+{ord(c):04X}" for c in bad)
        fails.append(f"{label}: forbidden dash char(s) {codes} — use a plain hyphen")


def _check_verification(label: str, v: Verification | None, fails: list[str]) -> None:
    if v is None:
        return
    if v.status not in ("live", "volatile", "unverified"):
        fails.append(f"{label}: unknown verification status {v.status!r}")
    # Only `volatile` requires verified_at: status_tag reads it to render the dated hedge (and
    # raises without it). `unverified` renders a static tag and needs no date (spec §3.3).
    if v.status == "volatile" and not v.verified_at:
        fails.append(f"{label}: status 'volatile' requires verified_at")


def validate_library(lib: FactsLibrary) -> list[str]:
    fails: list[str] = []
    skeys = [s.key for s in lib.sources]
    for k in sorted({k for k in skeys if skeys.count(k) > 1}):
        fails.append(f"duplicate source key {k!r}")
    fids = [f.id for f in lib.facts]
    for i in sorted({i for i in fids if fids.count(i) > 1}):
        fails.append(f"duplicate fact id {i!r}")
    skset = set(skeys)
    roleset = set(ROLES)
    for s in lib.sources:
        if not set(s.used_by) <= roleset:
            fails.append(f"source {s.key}: used_by has unknown role(s) {sorted(set(s.used_by) - roleset)}")
        if len(set(s.used_by)) < 2:
            fails.append(f"source {s.key}: used_by lists <2 roles")
        _lint_dashes(f"source {s.key} title", s.title, _REF_DASHES, fails)
        _lint_dashes(f"source {s.key} ref_note", s.ref_note, _REF_DASHES, fails)
        _check_verification(f"source {s.key}", s.verification, fails)
    for f in lib.facts:
        if f.source not in skset:
            fails.append(f"fact {f.id}: source {f.source!r} not a library source key")
        if not set(f.used_by) <= roleset:
            fails.append(f"fact {f.id}: used_by has unknown role(s) {sorted(set(f.used_by) - roleset)}")
        if len(set(f.used_by)) < 2:
            fails.append(f"fact {f.id}: used_by lists <2 roles")
        _lint_dashes(f"fact {f.id} value", f.value, _VALUE_DASHES, fails)
        _check_verification(f"fact {f.id}", f.verification, fails)
    return fails
