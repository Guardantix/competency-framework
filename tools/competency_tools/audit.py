from __future__ import annotations

import re
from pathlib import Path

from .config import RoleConfig, load_role
from .models import load_kpis
from .render import _CITE_PLACEHOLDERS

# A citation key that survived rendering (any lowercase slug). Any match did not
# resolve to a source in sources.yaml and would leak into the board document.
# The single documented exception is the "[n]" citation-convention placeholder
# (_CITE_PLACEHOLDERS); every other slug — including a truncated single-char key
# — is flagged. Mirrors render.apply_citations so the two guards stay in lockstep.
_UNRESOLVED_CITE = re.compile(r"\[([a-z][a-z0-9-]*)\]")

# A legacy S-ID citation token ([S-07] s-id-padded, [S7] s-id-bare). Every role now
# renders numeric [n]; any uppercase-S id form in a board document or contract view is
# an un-migrated or hand-edited stale citation. _UNRESOLVED_CITE covers the lowercase
# [s-07] form; this is the uppercase-S complement. render.apply_citations rejects the
# same shape (_POSITIONAL_CITE) but only on re-render — not on a stale committed file
# or a manual edit, which is exactly what the audit gate reads. The digit is required,
# so cto's bare [P]/[S] §14 markers and valid numeric [n] are not matched.
_SID_RESIDUE = re.compile(r"\[S-?\d+\]")

# An unresolved fact token surviving into a rendered part or contract view (render.apply_facts
# substitutes them; a residue means render did not run or was hand-edited). DELIBERATELY broader
# than render._FACT_TOKEN (`[^}]+`, not `[a-z…]`): a mixed-case/malformed typo like {{fact:Foo}}
# won't match render's strict token (render neither resolves nor raises on it) and would otherwise
# ship silently — the backstop must catch ANY {{fact:...}} residue. Same posture as the CAP-*/S-ID guards.
_FACT_TOKEN_RESIDUE = re.compile(r"\{\{fact:[^}]+\}\}")


def texts_of(parts: list[tuple[str, str]]) -> list[str]:
    """The rendered text of each ``(filename, text)`` part, in order. Lets callers
    feed ``slice_section`` (and the §-resolution checks) without re-deriving
    ``[t for _, t in parts]`` — or, for §14, ``texts_of(parts[-1:])`` instead of
    ``[parts[-1][1]]`` — at every call site."""
    return [t for _, t in parts]


def slice_section(num: int, texts: list[str]) -> str:
    """Return the text of section ``num`` (e.g. 7 or 14), tolerant of role heading
    conventions: ``## Section 7.``, ``# 7)`` (H1), ``## 7)`` (H2), ``### Section 14``.
    The slice ends at the next heading of the SAME-OR-SHALLOWER level, so ``### 7.1``
    subsections stay inside §7 while the next sibling (``# 8)`` / ``## 8)`` /
    ``## Section 8.``) ends it. §14, being the last section, runs to end-of-text.

    Section 14 is sliced before counting reference entries so numbered lists elsewhere
    (the §8 action plan, the §11 deck outline, ...) are not miscounted; Section 7 is
    sliced so a metric counts as 'defined' only when bolded in §7 itself.
    """
    head = re.compile(rf"(?m)^(#{{1,4}})[ \t]*(?:Section[ \t]+)?0*{num}\b[.):]?")
    for txt in texts:
        m = head.search(txt)
        if not m:
            continue
        level = len(m.group(1))
        rest = txt[m.end():]
        nxt = re.compile(rf"(?m)^#{{1,{level}}}[ \t]").search(rest)
        return txt[m.start():] if nxt is None else txt[m.start():m.end() + nxt.start()]
    return ""


def term_rule_failures(rules: list[dict], parts: list[tuple[str, str]]) -> list[str]:
    """A banned bare term is a failure unless that occurrence is *contained within*
    an allowed disambiguated form. Generalizes the cio-only DORA check (spec §3.3).

    Containment (the match's span lies inside an actual occurrence span of an
    ``allow_when`` form) replaces a fixed proximity window, which was exact only
    for the cio DORA forms: too small a window false-FAILS a long prefixed form
    (``Operational Excellence (OpEx)``, the bare term at the end), while widening
    it false-PASSES a genuinely bare term that merely sits near a disambiguated
    one. Containment is correct for any prefix length and never excuses a separate
    bare occurrence. ``allow_when`` forms are matched literally (they contain regex
    metacharacters like ``(``); ``banned`` stays a raw regex.
    """
    fails: list[str] = []
    for rule in rules:
        pattern, allow = rule["banned"], rule.get("allow_when", [])
        label = rule.get("label", pattern)
        for fn, txt in parts:
            allowed_spans = [
                (am.start(), am.end())
                for a in allow
                for am in re.finditer(re.escape(a), txt)
            ]
            for m in re.finditer(pattern, txt):
                if any(s <= m.start() and m.end() <= e for s, e in allowed_spans):
                    continue
                snippet = txt[max(0, m.start() - 15):m.end() + 10].strip()
                fails.append(f"{fn}: banned term {label!r} near '...{snippet}...'")
    return fails


def citation_failures(entry_id_regex: str, source_count: int,
                      whole: str, sec14_text: str) -> list[str]:
    """Width-safe citation resolution (spec §3.3). All roles now use numeric [n]
    inline tokens; entry_id_regex extracts the id from each §14 entry (supports
    decoupled sids, e.g. coo's bold-labeled entries)."""
    fails: list[str] = []
    inline_re = r"\[(\d+)\]"
    cites = {int(x) for x in re.findall(inline_re, whole)}
    refs14 = {int(x) for x in re.findall(entry_id_regex, sec14_text, re.M)}
    dangling = sorted(cites - refs14)
    if dangling:
        fails.append(f"citations not in Section 14: {dangling}")
    if len(refs14) != source_count:
        fails.append(f"Section 14 has {len(refs14)} entries, expected {source_count}")
    # The valid id range is the set actually DEFINED in §14 (refs14), not 1..count:
    # a role can number §14 by a decoupled sid — coo uses `{sid}` labels that are
    # non-contiguous (e.g. a label of 53 while source_count is smaller), so bounding
    # at source_count would false-fail such a label. `dangling` already catches any
    # unresolved id; the range arm keeps a distinct message for an id below 1 or above
    # the highest §14 label. For a dense positional role max(refs14) == source_count,
    # so cio is unchanged.
    max_id = max(refs14) if refs14 else source_count
    oor = sorted(n for n in cites if n < 1 or n > max_id)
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


def kpi_binding_failures_for_role(rc: RoleConfig, whole: str) -> list[str]:
    """Spine-driven adapter for :func:`kpi_binding_failures` (issue #7): load the role's
    KPI registry, build the ``{M-id: binding_phrase}`` map, and run the tight binding
    check so each metric's distinctive phrase binds only to its own M-id. Roles whose
    spine isn't authored yet (or synthetic test roles) carry no registry file, so the
    check no-ops rather than erroring."""
    kpi_yaml = rc.spine_path("kpi-registry.yaml")
    if not kpi_yaml.exists():
        return []
    kr = load_kpis(kpi_yaml)
    phrases = {int(m.id.split("-")[1]): m.binding_phrase for m in kr.metrics if m.binding_phrase}
    _, fails = kpi_binding_failures(phrases, whole)
    return fails


def _residue_failures(label: str, txt: str, context: str) -> list[str]:
    """Scan one rendered text for the three residue patterns the audit must never let
    survive: a CAP-* capability id, a legacy ``[S-NN]``/``[S7]`` citation token, or an
    unresolved ``{{fact:...}}`` token. ``label`` prefixes each message (a part filename
    or ``_shared/<name>``); ``context`` is the destination noun ("output" for a board
    part, "contract view" for a ``_shared`` view). One scanner over all three patterns
    keeps them in lockstep across both collections — the divergence this replaces
    applied S-ID to one parts loop and CAP-/fact to another while ``_shared`` did all
    three, so a pattern added to parts could be silently forgotten for ``_shared``: the
    exact leak the audit exists to prevent."""
    out: list[str] = []
    if "CAP-" in txt:
        out.append(f"{label}: CAP-* token leaked into {context}")
    if sids := sorted(set(_SID_RESIDUE.findall(txt))):
        out.append(f"{label}: legacy S-ID citation token(s) leaked into {context}: {sids}")
    if facts := sorted(set(_FACT_TOKEN_RESIDUE.findall(txt))):
        out.append(f"{label}: unresolved fact token(s) leaked into {context}: {facts}")
    return out


def containment_failures(parts: list[tuple[str, str]], role_dir: Path) -> list[str]:
    """Spec §3.8 containment guard: scan every rendered board part (context "output") and
    every ``_shared`` contract view (context "contract view") through the single
    :func:`_residue_failures` scanner, which defines the residue patterns guarded."""
    out: list[str] = []
    for fn, txt in parts:
        out += _residue_failures(fn, txt, "output")
    # glob() yields nothing for a role without a _shared dir, so no is_dir() guard is
    # needed (matches the unguarded _shared/prose globs in qa/fix.py and qa/scan.py).
    for md in sorted((role_dir / "_shared").glob("*.md")):
        out += _residue_failures(f"_shared/{md.name}", md.read_text(encoding="utf-8"), "contract view")
    return out


def dash_failures(dashes: list[str], parts: list[tuple[str, str]]) -> list[str]:
    """Each forbidden dash character (e.g. em/en dash) is a failure wherever it appears
    in a rendered part — the board-document house style bans them."""
    out: list[str] = []
    for fn, txt in parts:
        for ch in dashes:
            if ch in txt:
                out.append(f"{fn}: contains forbidden dash {ch!r} ({txt.count(ch)}x)")
    return out


def kpi_definition_failures(first: int, last: int, section: int,
                            parts: list[tuple[str, str]], whole: str) -> list[str]:
    """Every metric M-`first`..M-`last` is defined in §`section`, and every M-id
    referenced anywhere resolves within range and to one of those definitions."""
    out: list[str] = []
    # A metric counts as "defined" when it appears in the §`section` slice in any of the
    # role conventions: bolded (**M-NN ...**, cio), a leading registry-table cell
    # (| M-NN | ..., cto), or a heading (#### M-NN ..., coo). Each is a single-definition
    # signal; none is matched outside the slice. The bold/heading forms carry the same
    # (?![\d-]) memo guard as the ref scan below, so an OMB memo "M-24-10" inside the
    # slice is not read as DEFINING M-24 (the table form already can't: needs a closing "|").
    sec = slice_section(section, texts_of(parts))
    defined = {int(x) for x in re.findall(r"\*\*M-0*(\d+)(?![\d-])", sec)}
    defined |= {int(x) for x in re.findall(r"(?m)^\|\s*M-0*(\d+)\s*\|", sec)}
    defined |= {int(x) for x in re.findall(r"(?m)^#{1,6}\s+M-0*(\d+)\b(?![\d-])", sec)}
    for i in range(first, last + 1):
        if i not in defined:
            out.append(f"M-{i:02d} not defined in Section {section}")
    # (?![\d-]) so a memorandum identifier like "OMB M-25-21" / "M-24-10" (M-YY-NN) is not
    # read as a KPI ref "M-25"/"M-24": a metric id is M-NN not followed by another digit or
    # a "-digit" continuation. caio is the first role to cite the federal OMB AI memos.
    refs = {int(x) for x in re.findall(r"M-0*(\d+)(?![\d-])", whole)}
    oor = sorted(n for n in refs if n < first or n > last)
    if oor:
        out.append(f"KPI refs out of range: {oor}")
    undef = sorted(n for n in refs if first <= n <= last and n not in defined)
    if undef:
        out.append(f"KPI referenced but not defined: {undef}")
    return out


def competency_heading_failures(first: int, last: int, whole: str) -> list[str]:
    """Every competency C-`first`..C-`last` must carry an H3/H4 heading somewhere in the
    document; a missing heading means a competency section was dropped."""
    comps = {int(x) for x in re.findall(r"#{3,4} C-0*(\d+)", whole)}
    miss = [n for n in range(first, last + 1) if n not in comps]
    return [f"missing competency headings: {miss}"] if miss else []


def unresolved_citation_failures(whole: str) -> list[str]:
    """Any lowercase citation key that survived rendering — other than the documented
    "[n]" convention placeholder — did not resolve to a source and would leak into the
    board document (style-independent). The width-safe numeric [n]->§14 resolution is a
    separate check (:func:`citation_failures`)."""
    unresolved = sorted(set(_UNRESOLVED_CITE.findall(whole)) - _CITE_PLACEHOLDERS)
    return [f"unresolved citation keys in output: {unresolved}"] if unresolved else []


def audit_role(role_yaml: Path) -> list[str]:
    """Static cross-file integrity gate for a role's rendered framework. Each check is a
    pure ``(...) -> list[str]`` function; audit_role loads the role, assembles the parts,
    and accumulates their failures in order."""
    rc = load_role(role_yaml)
    parts = [(p.file, rc.output_path(p.file).read_text(encoding="utf-8")) for p in rc.parts]
    whole = "\n".join(texts_of(parts))

    fail: list[str] = []
    fail += dash_failures(rc.forbidden_dashes, parts)
    fail += term_rule_failures(rc.term_rules, parts)
    fail += kpi_definition_failures(rc.kpi_first, rc.kpi_last, rc.kpi_section, parts, whole)
    fail += competency_heading_failures(rc.comp_first, rc.comp_last, whole)
    fail += unresolved_citation_failures(whole)
    entry_id_regex = rc.references.get("entry_id_regex", r"^(\d+)\.\s")
    fail += citation_failures(
        entry_id_regex, rc.source_count, whole,
        slice_section(rc.references_section, texts_of(parts[-1:])),
    )
    fail += containment_failures(parts, rc.role_dir)
    fail += kpi_binding_failures_for_role(rc, whole)
    return fail
