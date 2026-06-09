"""Publish a role's committed output/*.md as one GitHub-rendered, navigable Markdown document.

A sibling of publish.py. The HTML path is a token-RENDER; this is a verbatim TEXT TRANSFORM
(demote heading lines, linkify inline cross-references, stitch with a synthesized cover/Contents),
so it is a separate focused module. Packaging only — no framework content is generated or changed;
the only content removed is each part's legacy banner chrome (the same validated, pinned strip the
HTML uses). Every transform is a pure function of its inputs; disk reads/writes are confined to
build_published_md.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from .config import RoleConfig, load_role
from .publish import (
    _COVER_NOTE,
    _NUM_SEC,
    _heading_text,
    _label_from_filename,
    _unique,
    demote_level,
    md_to_tokens,
    part_header_text,
    sha256_12,
    split_banner,
    validate_prefix,
)

# github-slugger removes a fixed punctuation set, then maps each space to a hyphen. It does NOT
# transliterate (accented Latin survives), NOT collapse repeated hyphens, and NOT trim edges — the
# last pair is exactly what diverges from publish.slugify, and why an em-dash leaves a `--` in the
# slug. The class keeps word chars (letters/digits/underscore — github-slugger keeps `_`), the
# hyphen, and the ASCII space; everything else (`)/,.:;!?'"()`, the em/en dashes the corpus uses) is
# dropped. Faithful for the ASCII-English C-suite corpus; true GitHub-renderer parity is the §3.2
# limitation covered by the one-time manual spot-check, not by this gate.
_GH_REMOVE = re.compile(r"[^\w\- ]")


def gh_slugify(text: str, seen: dict[str, int]) -> str:
    """Replicate github-slugger: lowercase, strip the punctuation set, spaces -> hyphens, then
    de-duplicate in document order via the shared `seen` counter (the first occurrence of a repeated
    heading keeps the bare slug; later ones get -1, -2, …). `seen` is threaded across the whole
    stitched document so ids are unique across all three parts. Only the BASE differs from
    publish.slugify (github-slugger's char strip, not NFKD); the first-wins/-N-suffix/reserve dedup
    is identical to the HTML slugger's, so it shares publish._unique rather than re-deriving it."""
    base = _GH_REMOVE.sub("", text.lower()).replace(" ", "-")
    return _unique(base, seen)


@dataclass
class Heading:
    level: int          # original markdown level 1-6 (pre-demotion)
    nesting: int        # markdown-it block nesting (0 = top-level; >0 = inside a blockquote/list)
    text: str           # plain heading text (inline markup flattened, via publish._heading_text)
    line: int           # 0-based source line in the part body
    slug: str = ""      # filled by the gh_slugify document pass (build_published_md)


def iter_headings(body: str) -> list[Heading]:
    """Every ATX heading in a part body, in document order, with its original level, block nesting,
    plain text, and 0-based source line. A `#`-leading line inside a fenced code block is not a
    heading (markdown-it emits no heading_open for it) so it is never collected. Raises on a Setext
    heading — the corpus is ATX-only (verified), and failing loud beats silently mishandling the
    underline form."""
    tokens, _ = md_to_tokens(body)
    out: list[Heading] = []
    for i, tok in enumerate(tokens):
        if tok.type != "heading_open":
            continue
        if set(tok.markup) != {"#"}:
            raise ValueError(f"non-ATX (Setext) heading at line {tok.map[0]}: markup {tok.markup!r}")
        inline = tokens[i + 1]
        out.append(Heading(level=int(tok.tag[1]), nesting=tok.level,
                           text=_heading_text(inline), line=tok.map[0]))
    return out


# An ATX heading line: up to 3 leading spaces, a run of '#', then the rest. The run is located on
# the line (not assumed at column 0) so a future indented heading is handled too.
_ATX = re.compile(r"^(\s{0,3})(#+)(.*)$")


def demote_headings(body: str, headings: list[Heading] | None = None) -> str:
    """Add one level to every body heading (mirrors publish._demote via demote_level: a stray
    in-body h1 drops to h4; every other heading +1, clamped at h6) by rewriting the `#` run on each
    heading line. Heading lines are located via the parsed token map, so a `#`-leading line inside a
    fenced code block is never touched. Line count is preserved (only the `#` prefix changes). Pass
    `headings` (already parsed from this same `body`) to reuse them; otherwise the body is parsed
    here."""
    lines = body.split("\n")  # split/join round-trips exactly: only `#` prefixes change
    for h in (iter_headings(body) if headings is None else headings):
        m = _ATX.match(lines[h.line])
        if m is None or len(m.group(2)) != h.level:
            raise ValueError(
                f"heading line {h.line} did not match its token markup: {lines[h.line]!r}"
            )
        indent, _hashes, rest = m.group(1), m.group(2), m.group(3)
        lines[h.line] = f"{indent}{'#' * demote_level(h.level)}{rest}"
    return "\n".join(lines)


def flatten_heading_text(raw: str) -> str:
    """Flatten a SYNTHESIZED heading's text (the cover H1 from role.yaml `title`, a part-header H2
    from `part_header_text`) through the same markdown-it + _heading_text path iter_headings applies
    to body headings. build_published_md emits these as `# {title}` / `## {header_text}` verbatim,
    so slugging the flattened text makes the build slug-pass and check_md_anchors agree on an
    IDENTICAL string for EVERY heading — body headings already agree (both route through
    _heading_text); without this the two synthesized headings were slugged from the raw author
    string, which diverges from the rendered GitHub anchor the moment a title/label carries inline
    markup (emphasis, an HTML entity) or edge whitespace."""
    flattened = iter_headings(f"# {raw}")
    return flattened[0].text if flattened else raw


# A numbered section heading: "N) {title}". A competency heading: "C-NN …". Section homes are keyed
# by TITLE (number-agnostic, so CAIO's §8/§15 offset is generic), never by the registry's internal
# shape (table / bold paragraph / #### heading — all three occur; see ground-truth facts).
_SECTION_TITLE = re.compile(r"^\d+\)\s+(.*)$")
_COMP_HEADING = re.compile(r"^(C-\d{2})\b")
_KPI_TITLE = "KPI/OKR and Formulas Library"
_REFS_TITLE = "References"


@dataclass
class Homes:
    competency: dict[str, str]   # "C-01" -> slug of its FIRST definition heading
    kpi_section: str             # slug of the "N) KPI/OKR and Formulas Library" section heading
    references_section: str      # slug of the "N) References" section heading


def detect_homes(headings: list[Heading]) -> Homes:
    """Structural, slug-agnostic canonical-home detection (spec §3.3/D10). `headings` must already
    carry the slug the caller's slugger produced (gh_slugify here; the deferred HTML M2 linker calls
    this with publish.slugify-filled slugs and maps the homes to its own id scheme). Returns the
    home slug for each C-NN (first definition heading, document order) and for the KPI-library and
    References sections (found BY TITLE — number- and shape-agnostic). Fails loudly if either
    section title is absent or matches more than one heading, so a future title drift is a hard
    error, never silently-missing navigation."""
    competency: dict[str, str] = {}
    kpi: list[str] = []
    refs: list[str] = []
    for h in headings:
        cm = _COMP_HEADING.match(h.text)
        if cm is not None:
            competency.setdefault(cm.group(1), h.slug)   # first occurrence wins
        sm = _SECTION_TITLE.match(h.text)
        if sm is not None:
            if sm.group(1) == _KPI_TITLE:
                kpi.append(h.slug)
            elif sm.group(1) == _REFS_TITLE:
                refs.append(h.slug)
    if len(kpi) != 1:
        raise ValueError(f"expected exactly one '{_KPI_TITLE}' section heading, found {len(kpi)}")
    if len(refs) != 1:
        raise ValueError(f"expected exactly one '{_REFS_TITLE}' section heading, found {len(refs)}")
    return Homes(competency=competency, kpi_section=kpi[0], references_section=refs[0])


# Protected inline spans, left verbatim: code spans (backtick runs) and existing inline
# links/images. Reference-style links are forbidden in the body (validate_prefix rejects banner
# ref-defs), so a flat `[text](url)` / `![alt](url)` match is complete. One capturing group so
# re.split keeps the protected spans at odd indices.
_PROTECT = re.compile(r"(`+[^`]*`+|!?\[[^\]]*\]\([^)]*\))")
# Range shorthand in any family — BOTH endpoints stay plain text (a span, not a single target).
# `to` and `through` both occur in the corpus, across C, M, and citations. One capturing group.
_RANGE = re.compile(
    r"([CM]-\d{2}\s+(?:to|through)\s+[CM]-\d{2}|\[\d+\]\s+(?:to|through)\s+\[\d+\])"
)
# A single linkable token: a competency id, a metric id, or a bracketed numeric citation. `M-XX`
# placeholders (literal uppercase X) and `A-NN` archetypes never match (digits / no `A` arm). The
# `(?![\d-])` after each 2-digit id forbids matching a 2-digit PREFIX of a longer identifier: a
# multi-part number like an OMB memo `M-25-21` / `M-24-10` (M-YY-NN, which the CAIO corpus cites) or
# a future `M-100` is left whole, never mangled into `[M-25](…)-21` (which also corrupted the
# reference PDF URLs). This mirrors the audit's KPI-ref scan (audit.py `M-0*(\d+)(?![\d-])`), so
# publish and audit agree on what a KPI id is. Citations use unbounded `\d+`, consuming all digits.
_TOKEN = re.compile(r"C-\d{2}(?![\d-])|M-\d{2}(?![\d-])|\[\d+\]")


def _link_token(tok: str, homes: Homes, missing: list[str]) -> str:
    if tok[0] == "C":
        slug = homes.competency.get(tok)
        if slug is None:
            missing.append(tok)             # no definition heading -> never linked to a guess
            return tok
        return f"[{tok}](#{slug})"           # deep link to the competency definition
    if tok[0] == "M":
        return f"[{tok}](#{homes.kpi_section})"          # section-level
    return f"[{tok}](#{homes.references_section})"        # citation [n], section-level


def _linkify_line(line: str, homes: Homes, missing: list[str]) -> str:
    out: list[str] = []
    for j, seg in enumerate(_PROTECT.split(line)):
        if j % 2 == 1:                       # a protected code span / existing link
            out.append(seg)
            continue
        for k, sub in enumerate(_RANGE.split(seg)):
            if k % 2 == 1:                   # a protected range shorthand
                out.append(sub)
                continue
            out.append(_TOKEN.sub(lambda m: _link_token(m.group(0), homes, missing), sub))
    return "".join(out)


def linkify_refs(body: str, homes: Homes) -> tuple[str, list[str]]:
    """Wrap every qualifying inline C-NN / M-NN / [n] occurrence in `[token](#home-slug)`. Skips
    heading lines and fenced code blocks (located via the token map), inline code spans and existing
    links (regex-protected), and range shorthand in every family. A C-NN whose definition heading is
    missing is collected (never linked to a guess) and returned so the build fails; M-NN and [n]
    always resolve to their section home (detect_homes already proved both sections exist).

    A `[n]` becomes `[[n]](#refs)` — CommonMark allows balanced brackets in link text, so GitHub
    renders a clickable `[n]`. Regular `[text](#slug)` links render inside GitHub table cells, so
    cross-references in crosswalk/registry tables (e.g. CPO's M-NN table) link normally."""
    tokens, _ = md_to_tokens(body)
    protected_lines: set[int] = set()
    for tok in tokens:
        if tok.map is None:
            continue
        if tok.type in ("fence", "code_block"):
            protected_lines.update(range(tok.map[0], tok.map[1]))   # map end is exclusive
        elif tok.type == "heading_open":
            protected_lines.add(tok.map[0])
    missing: list[str] = []
    lines = body.split("\n")
    for i, line in enumerate(lines):
        if i not in protected_lines:
            lines[i] = _linkify_line(line, homes, missing)
    return "\n".join(lines), missing


@dataclass
class _MdPart:
    """One prepared part, filled progressively across build_published_md's passes."""
    index: int
    label: str
    header_text: str
    orig_headings: list[Heading]
    demoted_body: str
    header_slug: str = ""
    sections: list[tuple[int | None, str, str]] = field(default_factory=list)  # (number|None, text, slug)
    sec_lo: int = 0
    sec_hi: int = 0
    body: str = ""                                                             # demoted + linkified


def build_cover_md(rc: RoleConfig, pins: list[tuple[str, str]]) -> str:
    """The Markdown cover: the sole H1 title, the version·date line, the shared one-document note as
    a blockquote, and a collapsible <details> provenance block of the three part sha256[:12] pins
    (NO theme pin — the Markdown inlines no theme). Pure: data in, text out, no clock."""
    rows = "\n".join(f"- `{name}` `{h}`" for name, h in pins)
    return "\n".join([
        f"# {rc.title}",
        f"{rc.version} · {rc.date}",
        "",
        f"> {_COVER_NOTE}",
        "",
        "<details><summary>Provenance</summary>",
        "",
        rows,
        "",
        "</details>",
        "",
    ])


def build_contents_md(parts: list[_MdPart]) -> str:
    """The Contents block — a bold `**Contents**` line (NOT a heading, so Parts stay the only H2s
    and the platform outline is clean), then each part as a top-level bullet linking to its
    synthesized header, with its numbered sections (and any unnumbered closing h2) nested beneath,
    each an in-document GitHub-slug link."""
    lines = ["**Contents**", ""]
    for p in parts:
        lines.append(f"- [{p.header_text}](#{p.header_slug})")
        for _num, text, slug in p.sections:
            lines.append(f"  - [{text}](#{slug})")
    return "\n".join(lines) + "\n"


def stitch_md(cover: str, contents: str, parts: list[_MdPart]) -> str:
    """Assemble the file: cover + Contents + each prepared part (a synthesized `## Part i of n —
    {label}` header, a `*Sections X–Y*` line below it (a separate line so it never changes the
    header slug), then the demoted, linkified body). Blocks are single-blank-line separated; the
    file ends in exactly one newline. Deterministic byte layout."""
    chunks = [cover.rstrip("\n"), contents.rstrip("\n")]
    for p in parts:
        header = f"## {p.header_text}"
        span = f"*Sections {p.sec_lo}–{p.sec_hi}*"        # en-dash; published artifacts are not dash-audited
        chunks.append("\n\n".join([header, span, p.body.rstrip("\n")]))
    return "\n\n".join(chunks) + "\n"


def check_md_anchors(markdown: str) -> list[str]:
    """The Markdown analog of publish.check_published_anchors: every emitted `](#slug)` must resolve
    to a heading slug gh_slugify generates for THIS document (internal resolvability + correct-home;
    spec §6). Re-parses the final stitched markdown with markdown-it (so fenced code is ignored and
    only real links count), gh_slugifies all ATX headings in document order under one shared `seen`
    — the same sequence and dedup the build used — and reports every internal href with no matching
    heading slug. Scope honesty: this proves internal consistency + determinism, NOT GitHub-side
    rendering correctness (that rests on gh_slugify's faithfulness + the §3.2 manual spot-check)."""
    tokens, _ = md_to_tokens(markdown)
    seen: dict[str, int] = {}
    valid: set[str] = set()
    hrefs: list[str] = []
    for i, tok in enumerate(tokens):
        if tok.type == "heading_open":
            valid.add(gh_slugify(_heading_text(tokens[i + 1]), seen))
        elif tok.type == "inline" and tok.children:
            for child in tok.children:
                if child.type == "link_open":
                    href = child.attrGet("href") or ""
                    if href.startswith("#") and len(href) > 1:   # ignore a bare "#" top-of-doc link
                        hrefs.append(href[1:])
    return [f"dangling internal link #{h} (no matching heading slug)" for h in hrefs if h not in valid]


def _section_number(text: str) -> int | None:
    m = _NUM_SEC.match(text)
    return int(m.group(1)) if m is not None else None


def build_published_md(role_yaml: Path) -> tuple[Path, str]:
    """Build (output_path, markdown) for a role WITHOUT writing. Reads the role's committed
    output/*.md, strips+validates each banner (shared with the HTML), demotes headings, gh-slugs the
    whole document in one pass, detects the cross-reference homes, linkifies, and stitches a single
    GitHub-rendered document, then self-validates (no dangling anchor, no unhomed reference) before
    returning. Splitting build from write lets a batch build every role first (all-or-nothing)."""
    rc = load_role(role_yaml)
    total = len(rc.parts)

    # 1) Read + prepare each part (banner strip/validate, demote, collect original headings).
    pins: list[tuple[str, str]] = []
    parts: list[_MdPart] = []
    for i, part in enumerate(rc.parts, start=1):
        data = rc.output_path(part.file).read_bytes()
        pins.append((part.file, sha256_12(data)))
        label_id = f"part {i}"
        prefix, body = split_banner(data.decode("utf-8"), part_label=label_id)
        validate_prefix(prefix, part_label=label_id)
        label = part.label or _label_from_filename(part.file)
        headings = iter_headings(body)   # parsed once; reused by demote_headings (no second parse)
        parts.append(_MdPart(index=i, label=label,
                             header_text=part_header_text(i, total, label),
                             orig_headings=headings,
                             demoted_body=demote_headings(body, headings)))

    # 2) Slug the whole final document in document order under ONE shared `seen`: the cover H1,
    #    then each part's synthesized header H2 + its body headings. The synthesized headings are
    #    flattened via flatten_heading_text and demotion changes only the `#` run (not heading TEXT),
    #    so every slug here matches what check_md_anchors re-derives from the final markdown.
    seen: dict[str, int] = {}
    cover_h = Heading(level=1, nesting=0, text=flatten_heading_text(rc.title), line=-1)
    cover_h.slug = gh_slugify(cover_h.text, seen)
    all_headings = [cover_h]
    for p in parts:
        ph = Heading(level=2, nesting=0, text=flatten_heading_text(p.header_text), line=-1)
        ph.slug = gh_slugify(ph.text, seen)
        p.header_slug = ph.slug
        all_headings.append(ph)
        for h in p.orig_headings:
            h.slug = gh_slugify(h.text, seen)
            all_headings.append(h)

    # 3) Cross-reference homes (fails loudly on a missing/duplicate section title).
    homes = detect_homes(all_headings)

    # 4) Per-part Contents sections (originally-h2, top-level only — the stray in-body title is h1,
    #    so it is excluded; an unnumbered closing Limitations h2 is included with number None) + span.
    for p in parts:
        p.sections = [(_section_number(h.text), h.text, h.slug)
                      for h in p.orig_headings if h.level == 2 and h.nesting == 0]
        nums = [n for n, _, _ in p.sections if n is not None]
        if not nums:                       # split_banner guarantees a leading "## N)"
            raise ValueError(f"part {p.index}: no '## N)' section heading found")
        p.sec_lo, p.sec_hi = min(nums), max(nums)

    # 5) Linkify each demoted body; a C-NN with no definition heading fails the build.
    missing: list[str] = []
    for p in parts:
        p.body, part_missing = linkify_refs(p.demoted_body, homes)
        missing += part_missing
    if missing:
        raise ValueError(f"{rc.id}: cross-reference tokens with no home: {sorted(set(missing))}")

    # 6) Assemble + self-validate.
    markdown = stitch_md(build_cover_md(rc, pins), build_contents_md(parts), parts)
    errs = check_md_anchors(markdown)
    if errs:
        raise ValueError(f"{rc.id}: unresolved internal anchors: {errs}")
    return rc.role_dir / "published" / f"{rc.id}-framework.md", markdown
