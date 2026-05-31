from __future__ import annotations

import re
from pathlib import Path

from .config import load_role
from .render import _CITE_PLACEHOLDERS

# Section 14 (References) is sliced out of the last part before its numbered
# entries are counted, so numbered lists elsewhere in the part (the §8 action
# plan, the §11 deck outline, ...) are not miscounted as reference entries. The
# anchor is line-start ^## ; ### subsections *inside* §14 are not matched, and
# the slice ends at the next top-level heading or end-of-text.
_SEC14 = re.compile(r"(?ms)^#{2}\s*Section\s+14\b.*?(?=^#{2}\s|\Z)")
# Section 7 is the single source of truth for metric definitions (CLAUDE.md):
# a metric counts as "defined" only when bolded here, not wherever **M-NN** may
# also appear (a toolkit reference must not mask a deleted §7 definition).
_SEC7 = re.compile(r"(?ms)^#{2,4}\s*Section\s+7\b.*?(?=^#{2}\s|\Z)")
# A citation key that survived rendering (any lowercase slug). Any match did not
# resolve to a source in sources.yaml and would leak into the board document.
# The single documented exception is the "[n]" citation-convention placeholder
# (_CITE_PLACEHOLDERS); every other slug — including a truncated single-char key
# — is flagged. Mirrors render.apply_citations so the two guards stay in lockstep.
_UNRESOLVED_CITE = re.compile(r"\[([a-z][a-z0-9-]*)\]")


def _section(pattern: re.Pattern, texts: list[str]) -> str:
    for txt in texts:
        m = pattern.search(txt)
        if m:
            return m.group(0)
    return ""


def term_rule_failures(rules: list[dict], parts: list[tuple[str, str]]) -> list[str]:
    """A banned bare term is a failure unless an allowed disambiguated form appears
    in a small window around it. Generalizes the cio-only DORA check (spec §3.3)."""
    fails: list[str] = []
    for rule in rules:
        pattern, allow = rule["banned"], rule.get("allow_when", [])
        label = rule.get("label", pattern)
        for fn, txt in parts:
            for m in re.finditer(pattern, txt):
                window = txt[max(0, m.start() - 6):m.end() + 24]
                if any(a in window for a in allow):
                    continue
                snippet = txt[max(0, m.start() - 15):m.end() + 10].strip()
                fails.append(f"{fn}: banned term {label!r} near '...{snippet}...'")
    return fails


_INLINE_CITE = {
    "numeric": r"\[(\d+)\]",
    "s-id-padded": r"\[S-(\d+)\]",
    "s-id-bare": r"\[S(\d+)\]",
}


def citation_failures(style: str, entry_id_regex: str, source_count: int,
                      whole: str, sec14_text: str) -> list[str]:
    """Style-aware, width-safe citation resolution (spec §3.3). Replaces the
    \\d{1,2}-capped numeric-only checks so cto (109 sources) / cpo (103) and the
    [S-NN]/[S#] styles resolve correctly."""
    fails: list[str] = []
    inline_re = _INLINE_CITE.get(style, _INLINE_CITE["numeric"])
    cites = {int(x) for x in re.findall(inline_re, whole)}
    refs14 = {int(x) for x in re.findall(entry_id_regex, sec14_text, re.M)}
    dangling = sorted(cites - refs14)
    if dangling:
        fails.append(f"citations not in Section 14: {dangling}")
    if len(refs14) != source_count:
        fails.append(f"Section 14 has {len(refs14)} entries, expected {source_count}")
    oor = sorted(n for n in cites if n < 1 or n > source_count)
    if oor:
        fails.append(f"citations out of range: {oor}")
    return fails


def kpi_binding_failures(phrases: dict[int, str], whole: str) -> tuple[int, list[str]]:
    """Tight KPI phrase->M-id binding check (ports legacy _kpicheck.py).

    For each metric, its distinctive phrase must bind only to its own M-id in the
    two DIRECT forms ``M-NN <phrase>`` and ``<phrase> (M-NN)``. ``phrases`` maps
    the numeric id to a phrase regex (sourced from the spine's ``binding_phrase``).
    Returns (bindings_tested, failure_messages). Deliberately omits _audit.py's
    +/-22-char swap heuristic, which false-positives on in-sequence M-id lists.
    """
    checked = 0
    fails: list[str] = []
    for cid, ph in phrases.items():
        # form 1: M-NN [optional short connector word] <phrase>
        for m in re.finditer(rf"M-0*(?P<id>\d+)\s+(?:[a-zA-Z][\w/&%.\- ]{{0,4}} )?(?:{ph})", whole, re.I):
            checked += 1
            got = int(m.group("id"))
            if got != cid:
                ctx = whole[m.start():m.start() + 50].strip()
                fails.append(f"KPI mislabel: phrase for M-{cid:02d} bound to M-{got:02d}: ...{ctx}...")
        # form 2: <phrase> (M-NN)
        for m in re.finditer(rf"(?:{ph})[\w/&%.\- ]{{0,3}}\(M-0*(?P<id>\d+)\)", whole, re.I):
            checked += 1
            got = int(m.group("id"))
            if got != cid:
                ctx = whole[max(0, m.start()):m.start() + 50].strip()
                fails.append(f"KPI mislabel: phrase for M-{cid:02d} bound to (M-{got:02d}): ...{ctx}...")
    return checked, fails


def audit_role(role_yaml: Path) -> list[str]:
    rc = load_role(role_yaml)
    parts = [(p.file, rc.output_path(p.file).read_text(encoding="utf-8")) for p in rc.parts]
    whole = "\n".join(t for _, t in parts)
    fail: list[str] = []

    # 1. forbidden dashes
    for fn, txt in parts:
        for ch in rc.forbidden_dashes:
            if ch in txt:
                fail.append(f"{fn}: contains forbidden dash {ch!r} ({txt.count(ch)}x)")

    # 2. role-configured term rules (banned bare terms; e.g. DORA, "PM", OpEx)
    fail += term_rule_failures(rc.term_rules, parts)

    # 3. every metric defined as bold in Section 7; 4. refs in range
    last = rc.kpi_last
    sec7 = _section(_SEC7, [t for _, t in parts])
    defined = {int(x) for x in re.findall(r"\*\*M-0*(\d+)", sec7)}
    for i in range(rc.kpi_first, last + 1):
        if i not in defined:
            fail.append(f"M-{i:02d} not defined in bold in Section 7")
    refs = {int(x) for x in re.findall(r"M-0*(\d+)", whole)}
    oor = sorted(n for n in refs if n < rc.kpi_first or n > last)
    if oor:
        fail.append(f"KPI refs out of range: {oor}")
    undef = sorted(n for n in refs if rc.kpi_first <= n <= last and n not in defined)
    if undef:
        fail.append(f"KPI referenced but not defined: {undef}")

    # 5. competency headings present
    comps = {int(x) for x in re.findall(r"#{3,4} C-0*(\d+)", whole)}
    miss = [n for n in range(rc.comp_first, rc.comp_last + 1) if n not in comps]
    if miss:
        fail.append(f"missing competency headings: {miss}")

    # 6. citation resolution. Unresolved lowercase keys must not leak (style-independent),
    #    then style/width-safe numeric resolution of the role's inline tokens to §14.
    unresolved = sorted(set(_UNRESOLVED_CITE.findall(whole)) - _CITE_PLACEHOLDERS)
    if unresolved:
        fail.append(f"unresolved citation keys in output: {unresolved}")
    entry_id_regex = rc.references.get("entry_id_regex", r"^(\d+)\.\s")
    fail += citation_failures(
        rc.citation_style, entry_id_regex, rc.source_count,
        whole, _section(_SEC14, [parts[-1][1]]),
    )

    # 7. CAP-* containment (spec §3.8 guard 1): capability IDs must not leak into board docs
    #    OR into the _shared contract views.
    for fn, txt in parts:
        if "CAP-" in txt:
            fail.append(f"{fn}: CAP-* token leaked into rendered output")
    shared = rc.role_dir / "_shared"
    if shared.is_dir():
        for md in sorted(shared.glob("*.md")):
            if "CAP-" in md.read_text(encoding="utf-8"):
                fail.append(f"_shared/{md.name}: CAP-* token leaked into contract view")

    # 8. tight KPI phrase->M-id binding (issue #7). Spine-driven: each metric's
    #    distinctive `binding_phrase` must bind only to its own M-id. Roles whose
    #    spine has not been authored yet (or synthetic test roles) carry no
    #    registry file, so the check no-ops rather than erroring.
    kpi_yaml = rc.spine_path("kpi-registry.yaml")
    if kpi_yaml.exists():
        from .models import load_kpis

        kr = load_kpis(kpi_yaml)
        phrases = {int(m.id.split("-")[1]): m.binding_phrase for m in kr.metrics if m.binding_phrase}
        _, binding_fails = kpi_binding_failures(phrases, whole)
        fail.extend(binding_fails)

    return fail
