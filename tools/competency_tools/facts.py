from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

import yaml

from ._yamlio import load_yaml_mapping
from .models import ROLES, Source, load_sources

# ROLES is the shared six-seat tuple (single source of truth in models; issue #68).
# The library owns the four shared "what it is" fields (see _MANAGED in the sync section); the
# role keeps marker/sid/confidence/claim_anchor.
# Em-dash (U+2014) + the always-forbidden exotic dashes (every role bans U+2015/U+2012/U+2212).
# Fact values inject into any section incl. Part 2, where the legacy oracle bans em-dash too.
_VALUE_DASHES = {"—", "―", "‒", "−"}
# Source title/ref_note render only into §14 (Part 3), where em-dash is allowed; ban only the exotics.
_REF_DASHES = {"―", "‒", "−"}

# The legal verification statuses + the subset whose rendered hedge embeds a date (so verified_at is
# mandatory). SINGLE SOURCE OF TRUTH (issue #68): both gates — status_tag (render-time) and
# _check_verification (the facts-check library gate) — read these, so the legal set and the
# volatile-needs-date rule can no longer drift apart and pass a library that status_tag then raises on.
_STATUSES = ("live", "volatile", "unverified")
_STATUS_REQUIRES_DATE = frozenset({"volatile"})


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


def _safe_str(v) -> str:
    """Map a YAML null to "" (not the truthy literal "None") and coerce a non-str scalar
    (a date or int) to its string form. Mirrors capabilities._str: a bare str(None) would slip
    "None" past the dash-lint/volatile-date guards, and a None field would crash _lint_dashes."""
    return "" if v is None else str(v)


def _verification(raw: dict | None) -> Verification | None:
    if not raw:
        return None
    return Verification(
        status=raw.get("status") or "live",
        verified_at=_safe_str(raw.get("verified_at")),
        evidence=_safe_str(raw.get("evidence")),
        fetched_at=_safe_str(raw.get("fetched_at")),
    )


def load_facts_library(path: Path) -> FactsLibrary:
    raw = load_yaml_mapping(path)
    sources = [
        SharedSource(
            key=_safe_str(s["key"]), title=_safe_str(s["title"]), url=_safe_str(s["url"]),
            publisher=_safe_str(s.get("publisher")), ref_note=_safe_str(s.get("ref_note")),
            used_by=list(s.get("used_by") or []), verification=_verification(s.get("verification")),
        )
        for s in raw.get("sources") or []
    ]
    facts = [
        Fact(
            id=_safe_str(f["id"]), label=_safe_str(f.get("label")), value=_safe_str(f["value"]),
            source=_safe_str(f["source"]),
            used_by=list(f.get("used_by") or []), verification=_verification(f.get("verification")),
        )
        for f in raw.get("facts") or []
    ]
    return FactsLibrary(version=_safe_str(raw.get("version")), sources=sources, facts=facts)


def _month_year(iso: str) -> str:
    y, m, _ = (iso.split("-") + ["1", "1"])[:3]
    return f"{date(int(y), int(m), 1):%B %Y}"


def status_tag(v: Verification | None) -> str:
    """Compute the rendered hedge from verification status (spec §3.2). Plain hyphens only."""
    if v is None or v.status == "live":
        return ""
    if v.status not in _STATUSES:
        raise ValueError(f"unknown verification status {v.status!r}")
    if v.status in _STATUS_REQUIRES_DATE and not v.verified_at:
        raise ValueError(f"{v.status} verification requires a verified_at date")
    if v.status == "volatile":
        return f"[Volatile - verified {_month_year(v.verified_at)}, reverify before use]"
    if v.status == "unverified":
        return "[UNVERIFIED - confirm before use]"
    # In _STATUSES but with no hedge mapping here: a status was added to the shared set without a
    # render branch. Fail loud rather than emit a wrong/blank tag (the drift this fix prevents).
    raise ValueError(f"status {v.status!r} has no rendered hedge — add a branch to status_tag")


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
    if v.status not in _STATUSES:
        fails.append(f"{label}: unknown verification status {v.status!r}")
    # Only date-embedding statuses (_STATUS_REQUIRES_DATE = volatile) need verified_at: status_tag
    # reads it to render the dated hedge (and raises without it). `unverified` renders a static tag
    # and needs no date (spec §3.3). Both rules read the shared constants so they cannot drift.
    if v.status in _STATUS_REQUIRES_DATE and not v.verified_at:
        fails.append(f"{label}: status {v.status!r} requires verified_at")
    # Any present verified_at must be a parseable ISO date, so the gate certifies the library is
    # renderable: status_tag -> _month_year would otherwise raise at render on "June 2026"/"2026-13-01".
    if v.verified_at:
        try:
            date.fromisoformat(v.verified_at)
        except ValueError:
            fails.append(f"{label}: verified_at {v.verified_at!r} is not a valid ISO date (YYYY-MM-DD)")


def _check_duplicates(ids: list[str], label: str, fails: list[str]) -> None:
    """Flag any id that appears more than once. Counter is one O(n) pass; the prior
    `ids.count(x) for x in ids` idiom rescanned the list per element (O(n²))."""
    for dup in sorted(k for k, n in Counter(ids).items() if n > 1):
        fails.append(f"duplicate {label} {dup!r}")


def _check_used_by(label: str, used_by: list[str], roleset: set[str], fails: list[str]) -> None:
    """A used_by list must name only real seats and ≥2 of them — a fact/source cited by a single
    role belongs in that role's own spine, not the cross-role library. Shared by sources and facts."""
    used_set = set(used_by)
    unknown = sorted(used_set - roleset)
    if unknown:
        fails.append(f"{label}: used_by has unknown role(s) {unknown}")
    if len(used_set) < 2:
        fails.append(f"{label}: used_by lists <2 roles")


def validate_library(lib: FactsLibrary) -> list[str]:
    fails: list[str] = []
    skeys = [s.key for s in lib.sources]
    _check_duplicates(skeys, "source key", fails)
    _check_duplicates([f.id for f in lib.facts], "fact id", fails)
    skset = set(skeys)
    src_by_key = lib.source_by_key
    roleset: set[str] = set(ROLES)
    for s in lib.sources:
        _check_used_by(f"source {s.key}", s.used_by, roleset, fails)
        _lint_dashes(f"source {s.key} title", s.title, _REF_DASHES, fails)
        _lint_dashes(f"source {s.key} ref_note", s.ref_note, _REF_DASHES, fails)
        _check_verification(f"source {s.key}", s.verification, fails)
    for f in lib.facts:
        if f.source not in skset:
            fails.append(f"fact {f.id}: source {f.source!r} not a library source key")
        else:
            # Every role using the fact must also be a role its source is stamped into, else sync
            # never writes the source there and the role renders the fact with an unresolved citation.
            uncovered = sorted(set(f.used_by) - set(src_by_key[f.source].used_by))
            if uncovered:
                fails.append(f"fact {f.id}: used_by role(s) {uncovered} not in source {f.source!r} "
                             f"used_by (sync would not stamp the source into them)")
        _check_used_by(f"fact {f.id}", f.used_by, roleset, fails)
        _lint_dashes(f"fact {f.id} value", f.value, _VALUE_DASHES, fails)
        # Fact values inject into prose AND §4 crosswalk tables; a `|` or newline (post-`_cell()`
        # escaping in _render_section4) would corrupt the generated Markdown table.
        if "|" in f.value or "\n" in f.value:
            fails.append(f"fact {f.id}: value has a table-breaking char (| or newline) — "
                         f"fact values inject into §4 tables and prose")
        _check_verification(f"fact {f.id}", f.verification, fails)
    return fails


# ---------------------------------------------------------------------------
# Comment-preserving sync writer
# ---------------------------------------------------------------------------


def _encode_field(name: str, value: str) -> str:
    """Encode "name: value" exactly as PyYAML would (consistent quoting; round-trips through
    load_sources). width huge so a long URL/note never wraps; strip the trailing doc newline."""
    if "\n" in value:
        raise ValueError(f"{name}: value contains a newline; sync does not support multi-line scalars")
    return yaml.safe_dump(
        {name: value}, default_flow_style=False, allow_unicode=True, sort_keys=False, width=1_000_000
    ).strip()


def _entry_bounds(lines: list[str], key: str) -> tuple[int, int, int] | None:
    """(start_line_idx, end_line_idx, field_indent) for the `- key: <key>` list item, or None.
    The block runs until the next sibling dash at the same indent or a dedent (new group / EOF)."""
    pat = re.compile(rf"^( *)-[ \t]+key:[ \t]*['\"]?{re.escape(key)}['\"]?[ \t]*$")
    for i, ln in enumerate(lines):
        m = pat.match(ln)
        if not m:
            continue
        dash_indent = len(m.group(1))
        j = i + 1
        while j < len(lines):
            s = lines[j]
            if s.strip() == "":
                j += 1
                continue
            if len(s) - len(s.lstrip(" ")) <= dash_indent:
                break
            j += 1
        return i, j, dash_indent + 2
    return None


def _assert_single_line_scalar(
    lines: list[str], found: int, end: int, field_indent: int, label: str
) -> None:
    """Fail closed if the field at `found` is a multi-line (block) scalar. Scan to the first
    non-blank line within the entry's `end`: indented past `field_indent` it is a continuation (a
    single-line rewrite would orphan it, silently corrupting the file); at or below `field_indent`
    it is the next sibling field, so the scalar was single-line. Leading blank lines are skipped —
    a block scalar may open with them, and checking only `found + 1` let such a scalar slip the
    guard."""
    for idx in range(found + 1, end):
        nxt = lines[idx]
        if not nxt.strip():
            continue
        if (len(nxt) - len(nxt.lstrip(" "))) > field_indent:
            raise ValueError(f"{label}: multi-line scalar not supported by sync")
        break


def _write_source_fields(text: str, key: str, fields: dict[str, str]) -> tuple[str, int]:
    """Replace (or insert after the key line) each managed field for the entry `key`, preserving
    every other line incl. comments. Returns (new_text, n_changed). Absent key -> unchanged.

    Empty master value: CLEAR a stale role value (rewrite the line to `name: ''`) but do NOT
    insert an empty field that was already absent (no churn). A non-empty master value is
    replaced-or-inserted. Fails closed on a multi-line (block) scalar so it never silently
    corrupts the file."""
    lines = text.split("\n")
    bounds = _entry_bounds(lines, key)
    if bounds is None:
        return text, 0
    i, j, fi = bounds
    pad = " " * fi
    changed = 0
    for name, value in fields.items():
        fpat = re.compile(rf"^{pad}{re.escape(name)}:(?:[ \t].*)?$")
        found = next((k for k in range(i + 1, j) if fpat.match(lines[k])), None)
        if value == "" and found is None:
            continue  # nothing to clear; never insert an empty field
        new_line = pad + _encode_field(name, value)
        if found is not None:
            _assert_single_line_scalar(lines, found, j, fi, f"{key}/{name}")
            if lines[found] != new_line:
                lines[found] = new_line
                changed += 1
        else:
            lines.insert(i + 1, new_line)
            j += 1
            changed += 1
    return "\n".join(lines), changed


# All four shared "what it is" fields are managed, INCLUDING when the canonical value is empty
# (so a deliberately-blanked ref_note/publisher cannot leave stale role metadata in §14 — the
# drift hole the gate exists to close). The role keeps marker/sid/confidence/claim_anchor.
_MANAGED = ("title", "url", "publisher", "ref_note")


def _managed_fields(src: SharedSource) -> dict[str, str]:
    return {name: getattr(src, name) for name in _MANAGED}


def sync_library(lib: FactsLibrary, repo: Path) -> list[str]:
    """Stamp each shared source's managed fields into every role in its used_by. Returns a
    human-readable change log. Idempotent: a no-drift library produces an empty log."""
    log: list[str] = []
    for s in lib.sources:
        fields = _managed_fields(s)
        for role in s.used_by:
            path = repo / f"{role}-framework" / "spine" / "sources.yaml"
            if not path.exists():
                log.append(f"WARN {role}: no sources.yaml")
                continue
            text = path.read_text(encoding="utf-8")
            new_text, changed = _write_source_fields(text, s.key, fields)
            if changed:
                path.write_text(new_text, encoding="utf-8")
                log.append(f"{role}/{s.key}: {changed} field(s) updated")
    return log


def _read_fact_surface(repo: Path, role: str) -> str:
    """All text render runs apply_facts over for a role: prose/*.md PLUS spine/crosswalks.yaml —
    _render_section4 resolves fact tokens in §4 crosswalk cell/chrome content too (parity with citations)."""
    parts: list[str] = []
    prose_dir = repo / f"{role}-framework" / "prose"
    if prose_dir.is_dir():
        parts += [p.read_text(encoding="utf-8") for p in sorted(prose_dir.glob("*.md"))]
    cw = repo / f"{role}-framework" / "spine" / "crosswalks.yaml"
    if cw.exists():
        parts.append(cw.read_text(encoding="utf-8"))
    return "\n".join(parts)


# check_library scans the fact surface for BOTH: (a) any {{fact:...}} occurrence (broad, lockstep
# with audit._FACT_TOKEN_RESIDUE), and (b) whether each is a *resolvable* token (strict, lockstep with
# render._FACT_TOKEN — a library id, optionally :tag). A non-resolvable token (malformed shape OR
# unknown id) is flagged, so standalone `facts check` catches what render+audit would, without a render.
_ANY_FACT_TOKEN = re.compile(r"\{\{fact:[^}]+\}\}")
# group(1) = id; group(2) = ":tag" for the tag form (renders only the hedge), None for the value form.
_RESOLVABLE_FACT_TOKEN = re.compile(r"^\{\{fact:([a-z][a-z0-9-]*)(:tag)?\}\}$")


def _check_shared_sources(lib: FactsLibrary, repo: Path, fails: list[str]) -> None:
    """Per role: every shared source's stamped managed fields match master, and used_by ↔ presence
    in the role's sources.yaml is bidirectional (a listed role missing the entry, or an unlisted
    role carrying it, both fail). Caches each role's sources.yaml — only this pass reads them."""
    src_cache: dict[str, dict[str, Source]] = {}

    def sources_by_key(role: str) -> dict:
        if role not in src_cache:
            p = repo / f"{role}-framework" / "spine" / "sources.yaml"
            src_cache[role] = load_sources(p).by_key if p.exists() else {}
        return src_cache[role]

    for s in lib.sources:
        managed = _managed_fields(s)
        for role in ROLES:
            by = sources_by_key(role)
            if role in s.used_by:
                if s.key not in by:
                    fails.append(
                        f"source {s.key}: used_by lists {role} but {role}/sources.yaml has no such entry"
                    )
                    continue
                got = by[s.key]
                for name, value in managed.items():
                    if getattr(got, name) != value:
                        fails.append(f"source {s.key}: {role} {name} drifted "
                                     f"({getattr(got, name)!r} != master {value!r})")
            elif s.key in by:
                fails.append(f"source {s.key}: {role} carries this shared key but is not in used_by")


def _check_fact_tokens(lib: FactsLibrary, repo: Path, fails: list[str]) -> None:
    """Classify every {{fact:...}} token in each role's fact surface (prose + §4 crosswalks): a
    resolvable value token adds its id to that role's present set; any non-resolvable token (malformed
    shape OR unknown id) is flagged. Then check used_by ↔ value-token presence is bidirectional."""
    fact_ids = {f.id for f in lib.facts}
    present: dict[str, set[str]] = {}   # per role: ids whose VALUE token {{fact:ID}} is rendered
    for role in ROLES:
        ids: set[str] = set()
        for tok in sorted(set(_ANY_FACT_TOKEN.findall(_read_fact_surface(repo, role)))):
            m = _RESOLVABLE_FACT_TOKEN.match(tok)
            if m is None or m.group(1) not in fact_ids:
                fails.append(f"fact token {tok} in {role} prose/crosswalks "
                             f"does not resolve to a library fact")
            elif m.group(2) is None:   # value form {{fact:ID}}; the :tag form renders only the hedge
                ids.add(m.group(1))
        present[role] = ids
    for f in lib.facts:
        for role in ROLES:
            is_present = f.id in present[role]
            if role in f.used_by and not is_present:
                fails.append(f"fact {f.id}: used_by lists {role} but no value token "
                             f"in {role} prose/crosswalks")
            elif role not in f.used_by and is_present:
                fails.append(f"fact {f.id}: value token present in {role} prose/crosswalks "
                             f"but {role} not in used_by")


def check_library(lib: FactsLibrary, repo: Path) -> list[str]:
    """The drift gate (spec §6.1.3). Structural validity + every role's stamped shared fields
    match master + bidirectional used_by ↔ (source presence / fact token). Mirrors capabilities A7."""
    fails = list(validate_library(lib))
    _check_shared_sources(lib, repo, fails)
    _check_fact_tokens(lib, repo, fails)
    return fails
