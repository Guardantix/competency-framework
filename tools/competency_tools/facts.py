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
