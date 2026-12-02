from __future__ import annotations

import re
from pathlib import Path

from ._yamlio import merge_cfg
from .models import CrosswalkCell, Crosswalks, Sources

# The canonical crosswalk format (issue #42: all roles use "## N)" h2 section
# headings), used as the per-role default so a role that sets no `crosswalks:` block
# inherits the house style. A role overrides `section_heading` only when its crosswalk
# section number differs from 4 (e.g. caio's "## 5) Crosswalk Tables").
_DEFAULT_CROSSWALKS = {
    "section_heading": "## 4) Crosswalk Tables",
    "table_heading_prefix": "###",
    "competency_header": "Competency",
    "tag_header": "Tag",
    "competency_cell": "{id} {name}",
    # Medium abbreviates to Med in the rendered Confidence column; the spine stores the enum.
    "confidence_display": {"High": "High", "Medium": "Med", "Low": "Low"},
    # separator_style: "compact" (default, cio/coo/cto) → |---|---|---|---|
    #                  "padded" → dash run per column = len(header) + 2, for cpo/ciso legacy outputs.
    "separator_style": "compact",
}

_MANIFEST = re.compile(r"^\s*===\s*MANIFEST\s*===\s*$", re.M)
_SEC4_HDR = re.compile(r"^\s*#{2,4}\s*(Section\s+)?4[.:]?\s*Crosswalk Tables\s*$")
# Any lowercase-slug bracket token is treated as a citation key (uppercase tags
# like [Inferred]/[UNVERIFIED] and numeric [n] refs are not matched).
_CITE_KEY = re.compile(r"\[([a-z][a-z0-9-]*)\]")
# The only lowercase-slug token that is NOT a citation key: "[n]" is the
# documented citation-style placeholder (the Section 7 convention note). Every
# other unresolved slug — including a truncated single-char key — must fail
# fast. audit's _UNRESOLVED_CITE applies the same exemption as a backstop.
_CITE_PLACEHOLDERS = frozenset({"n"})
# A positional citation token — a plain numeric [7] or a now-invalid legacy [S-07]/[S7]
# form (only numeric [n] is produced; any s-id form in canonical prose is an un-migrated
# or invalid citation). These are the forms _CITE_KEY does NOT match.
_POSITIONAL_CITE = re.compile(r"\[(?:S-?)?\d+\]")


def format_citation(n: int) -> str:
    """Render a 1-based citation number as the inline token, e.g. 7 -> "[7]"."""
    return f"[{n}]"


_DEFAULT_REF = {
    "grouped": True,
    "entry_template": "{n}. {title}, {publisher}. {url} (accessed {date}).",
    # §14 chrome: the canonical section heading is "## 14) References" (issue #42).
    # The per-group label still varies across roles (cto bold "**{name}**", cpo bold
    # butted, cio/ciso "### {name}"), so it stays per-role config; the default group
    # form reproduces cio. A role overrides `section_heading` only when its References
    # section number differs from 14 (e.g. caio's "## 15) References").
    "section_heading": "## 14) References",
    "group_heading": "### {name}",
    # Blank lines after each group heading before its entries (cio 1; coo butts entries
    # directly against the heading -> 0).
    "group_heading_blanks": 1,
}


def _terminate_title(title: str) -> str:
    """Ensure a §14 title ends with terminal punctuation, for templates that place
    ``{title}`` directly before the URL with only a space (cpo/ciso/coo's ``{title} {url}``).
    Those templates assume the title carries its own trailing period — true for locally
    authored titles, but NOT for the bare canonical titles synced from the shared facts
    library (e.g. "... January 2023", "... (Regulation (EU) 2024/1689)"), which would
    otherwise run straight into the URL. A no-op when the title already ends in sentence
    punctuation, including a period tucked inside a closing quote/paren ("... Six Sigma.").
    Templates that own their own separator (cto's ``{title}.``, cio/caio's ``{title},
    {publisher}.``) keep using ``{title}`` and are unaffected."""
    s = title.rstrip()
    if not s or s[-1] in ".!?":
        return title
    if len(s) >= 2 and s[-1] in '")\']' and s[-2] in ".!?":
        return title
    return s + "."


def render_references(sources: Sources, ref_cfg: dict | None = None) -> str:
    # merge_cfg drops the role block's nulls so e.g. a `group_heading_blanks: null` falls back to
    # the typed default rather than reaching `[""] * None`. (.get(k, default) would not help — the
    # key is still present with value None after the role's block is supplied.)
    cfg = merge_cfg(_DEFAULT_REF, ref_cfg)
    tmpl, grouped = cfg["entry_template"], cfg["grouped"]
    lines = [cfg["section_heading"], "", sources.intro]
    n = 0
    for group in sources.groups:
        if grouped:
            lines += ["", cfg["group_heading"].format(name=group.name)]
            lines += [""] * cfg["group_heading_blanks"]
        for src in group.sources:
            n += 1
            # {n} is the positional §14 list numeral; {sid} is the source's explicit
            # citation id (decoupled from position; defaults to {n}); {marker} is the
            # source's per-entry label ([P]/[S] for cto). A role whose entry_template
            # omits {sid}/{marker} renders byte-identically to before. {date} is the
            # source's own `accessed` date when set, else the role-wide access date.
            entry = tmpl.format(
                n=n, sid=src.sid if src.sid is not None else n,
                title=src.title, title_terminated=_terminate_title(src.title),
                publisher=src.publisher,
                url=src.url, date=src.accessed or sources.access_date, marker=src.marker,
            )
            if src.ref_note:
                entry += f" {src.ref_note}"
            lines.append(entry)
    return "\n".join(lines)


def apply_citations(text: str, number_map: dict[str, int]) -> str:
    """Rewrite ``[source-key]`` tokens to their numeric ``[n]`` citations.

    A lowercase-slug bracket token (see ``_CITE_KEY``) that is neither a known
    source key nor a documented placeholder (``_CITE_PLACEHOLDERS``) is a
    misspelled or stale citation; we raise rather than silently passing it
    through as literal text into the board document (issue #10 — the repo's
    no-silent-failure posture). ``apply_citations`` is therefore the primary
    guard; ``audit``'s unresolved-key check remains a backstop.
    """
    positional = sorted(set(_POSITIONAL_CITE.findall(text)))
    if positional:
        raise ValueError(
            f"positional citation token(s) must be source keys, not numbers: {positional}"
        )
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        key = m.group(1)
        if key in number_map:
            return format_citation(number_map[key])
        if key not in _CITE_PLACEHOLDERS:
            unknown.add(key)
        return m.group(0)

    out = _CITE_KEY.sub(repl, text)
    if unknown:
        raise ValueError(f"unknown citation key(s) not in sources: {', '.join(sorted(unknown))}")
    return out


# A fact-injection token: {{fact:KEY}} -> the canonical value, {{fact:KEY:tag}} -> the computed
# status tag (spec §4). Double-brace delimiter is disjoint from [slug] citations and Obsidian
# [[links]]. Mirrors apply_citations' no-silent-failure posture; audit's _FACT_TOKEN_RESIDUE is the backstop.
_FACT_TOKEN = re.compile(r"\{\{fact:([a-z][a-z0-9-]*)(?::(tag))?\}\}")


def apply_facts(text: str, fact_map: dict[str, tuple[str, str]]) -> str:
    """Resolve {{fact:KEY}} / {{fact:KEY:tag}} tokens. ``fact_map`` maps id -> (value, tag)."""
    unknown: set[str] = set()

    def repl(m: re.Match) -> str:
        fid, mode = m.group(1), m.group(2)
        if fid not in fact_map:
            unknown.add(fid)
            return m.group(0)
        value, tag = fact_map[fid]
        return tag if mode == "tag" else value

    out = _FACT_TOKEN.sub(repl, text)
    if unknown:
        raise ValueError(f"unknown fact id(s) not in facts-library: {', '.join(sorted(unknown))}")
    return out


def _resolve_tokens(text: str, number_map: dict[str, int], fact_map: dict[str, tuple[str, str]]) -> str:
    """Resolve a rendered piece's inline tokens: citation keys, then fact tokens.

    Order matters and is spelled once here so the §4 crosswalk renderer and the prose
    loop cannot drift: citations resolve first so a `{cell.source_key}` baked into a §4
    tag becomes its numeric `[n]` before fact injection runs. Both underlying calls keep
    their no-silent-failure posture (issue #10); callers wrap this in their own
    source-context ``ValueError`` (``crosswalks.yaml: …`` / ``<prose-file>: …``).
    """
    return apply_facts(apply_citations(text, number_map), fact_map)


def normalize_section4(text: str) -> str:
    lines = text.split("\n")
    while lines and _SEC4_HDR.match(lines[0]):
        lines.pop(0)
    while lines and lines[0].strip() == "":
        lines.pop(0)
    while lines and lines[-1].strip() == "":
        lines.pop()
    return "## Section 4. Crosswalk Tables\n\n" + "\n".join(lines)


def _crosswalk_tag(cell: CrosswalkCell) -> str:
    if cell.tag:                       # literal author-written tag (coo/cpo) wins
        return cell.tag
    if not cell.mapped:
        return "no public basis"
    label = "Public-documented" if cell.basis == "public-documented" else "Inferred"
    parts = [f"[{label}]"]
    if cell.source_key:
        parts.append(f"[{cell.source_key}]")  # -> [n] after apply_citations
    if cell.basis_note:
        parts.append(cell.basis_note)
    return " ".join(parts)


def _cell(text: str) -> str:
    # Cell values are author-editable YAML now, so render owns row integrity: escape the
    # column delimiter and flatten any embedded newline so a stray "|" (e.g. a target like
    # "Run | Grow | Transform") or a multi-line value cannot silently corrupt the table.
    return text.replace("\n", " ").replace("|", "\\|")


def _crosswalk_columns(table, comp_names: dict[str, str], cfg: dict):
    """The ordered (header, cell_fn) schema for one crosswalk table — the single source
    that the header row and every body row derive from, so the two cannot desync. Each
    cell_fn maps a CrosswalkCell to its rendered text. Competency/tag headers are fixed by
    default (cfg); the Note column is present only when the table opts in (note_header is
    per-table configurable); the Confidence column is fixed.
    """
    disp = cfg["confidence_display"]
    columns = [
        (cfg["competency_header"],
         lambda cell: cfg["competency_cell"].format(id=cell.competency, name=comp_names[cell.competency])),
        (table.target_header,
         lambda cell: cell.target if cell.mapped else "no public basis"),
    ]
    if table.note_column:
        columns.append((table.note_header, lambda cell: cell.note))
    columns += [
        ("Confidence",
         lambda cell: disp.get(cell.confidence, cell.confidence) if cell.mapped else "n/a"),
        (cfg["tag_header"], lambda cell: _crosswalk_tag(cell)),
    ]
    return columns


def _crosswalk_row(cell: CrosswalkCell, comp_names: dict[str, str], columns) -> str:
    """Render one crosswalk table row from the column schema. Labels are looked up from the
    competency spine so they cannot drift; an id that is NOT in the spine is a fail-fast (a
    silent "" name would ship a blank-named row when `render` runs without `validate`, which
    is a separate command). render_role wraps this in ValueError -> "crosswalks.yaml: ...".
    """
    if cell.competency not in comp_names:
        raise ValueError(f"crosswalk cell references unknown competency {cell.competency!r}")
    return "| " + " | ".join(_cell(cell_fn(cell)) for _, cell_fn in columns) + " |"


def render_crosswalks(cw: Crosswalks, comp_names: dict[str, str], cfg: dict | None = None) -> str:
    """Render Section 4 from the structured crosswalk spine (keys, not numbers).

    Competency labels are looked up from the competency spine so they cannot drift.
    `cfg` is the role's `crosswalks:` block; absent -> cio defaults. Empty chrome blocks
    are dropped so they add no blank lines; the literal `tag` (coo/cpo) overrides the
    generated builder. Citation keys are mapped to numbers by the caller (apply_citations).
    """
    # Top-level keys are a shallow merge over the cio defaults (merge_cfg drops the role block's
    # nulls so an explicit `key: null` falls back to the default rather than overriding it).
    cfg = merge_cfg(_DEFAULT_CROSSWALKS, cfg)
    # confidence_display is merged PER KEY over the default (via merge_cfg, so a `High: null`
    # override falls back to the default label rather than rendering "None"), so a role overriding
    # just one confidence label (or none) keeps the others' display rather than dropping omitted
    # keys to the raw enum. The full-map roles (cto/cpo/ciso) are unaffected — they supply all
    # three keys, which win identically.
    cfg["confidence_display"] = merge_cfg(
        _DEFAULT_CROSSWALKS["confidence_display"], cfg["confidence_display"])
    blocks: list[str] = [cfg["section_heading"], cw.intro, cw.integrity_protocol]
    for table in cw.tables:
        columns = _crosswalk_columns(table, comp_names, cfg)
        header_cells = [h for h, _ in columns]
        header = "| " + " | ".join(header_cells) + " |"
        if cfg["separator_style"] == "padded":
            # +2: one space padding each side of header text; max(3, …) keeps a short/empty
            # header from producing fewer than the 3 dashes GFM requires for a valid table.
            sep = "|" + "|".join("-" * max(3, len(h) + 2) for h in header_cells) + "|"
        else:
            sep = "|" + "|".join("---" for _ in header_cells) + "|"
        rows = [_crosswalk_row(c, comp_names, columns) for c in table.cells]
        table_md = "\n".join([header, sep, *rows])
        blocks += [f"{cfg['table_heading_prefix']} {table.title}", table.preamble, table_md,
                   table.postamble, table.load_bearing]
    blocks.append(cw.closing)
    # Drop empty chrome (integrity_protocol/closing/postamble a role omits) so the join
    # never emits a stray blank block; table rows and headings are always non-empty.
    return "\n\n".join(b.strip() for b in blocks if b and b.strip())


def read_prose(path: Path) -> str:
    txt = Path(path).read_text(encoding="utf-8")
    m = _MANIFEST.search(txt)
    if m:
        txt = txt[: m.start()]
    return txt.rstrip() + "\n"


def _render_section4(rc, number_map: dict[str, int], fact_map: dict[str, tuple[str, str]]) -> str:
    """Render §4 (Crosswalk Tables) from the structured spine, tokens resolved.

    §4 crosswalk cell content (target/note/basis_note/tag) is author chrome rendered into
    the board doc, so fact tokens resolve here too — parity with citations. §14 (the
    generated reference list) stays citation-only.
    """
    from .models import load_competencies, load_crosswalks
    cw = load_crosswalks(rc.spine_path("crosswalks.yaml"))
    names = {c.id: c.name for c in load_competencies(rc.spine_path("competencies.yaml")).competencies}
    try:
        return _resolve_tokens(render_crosswalks(cw, names, rc.crosswalks), number_map, fact_map)
    except ValueError as e:  # hardened apply_citations (issue #10); add source context
        raise ValueError(f"crosswalks.yaml: {e}") from e


# A part-piece whose id is a "§N:<kind>" token is generated, not read from a prose file: the
# kind (the segment after the last ":") selects its renderer here. The handler signature is
# uniform (rc, sources, number_map, fact_map) so the dispatch site stays branch-free; any
# prose_id that is not a known generated token is treated as a prose filename.
_GENERATED_PIECES = {
    "generated": lambda rc, sources, number_map, fact_map: render_references(sources, rc.references),
    "crosswalks": lambda rc, sources, number_map, fact_map: _render_section4(rc, number_map, fact_map),
}


def _render_piece(rc, part, prose_id: str, sources, number_map, fact_map) -> str:
    """Render one part-piece: a §N:generated / §N:crosswalks token dispatches to its
    renderer (``_GENERATED_PIECES``); anything else is a prose file, normalized if the part
    asks and token-resolved with its filename as the error context."""
    if prose_id.startswith("§"):
        generate = _GENERATED_PIECES.get(prose_id.split(":")[-1])
        if generate is not None:
            return generate(rc, sources, number_map, fact_map)
    piece = read_prose(rc.prose_path(prose_id))
    if prose_id in part.normalize:
        piece = normalize_section4(piece)
    try:
        return _resolve_tokens(piece, number_map, fact_map)
    except ValueError as e:
        raise ValueError(f"{rc.prose_path(prose_id).name}: {e}") from e


def assemble_part(rc, part, sources, number_map, fact_map) -> str:
    """Assemble one board part's full text from its pieces and return it: it reads prose/spine
    but performs no disk WRITES (those stay in the thin ``render_role`` wrapper, which writes
    the returned text), which is the testable seam this split exists to create."""
    # Each piece is rstripped to a single trailing "\n" (body() semantics). Spacing is then
    # config-driven, defaulting to cio: N blank lines between pieces is a join separator of N
    # "\n"s; N blank lines after the (rstripped) banner is "\n" * (N + 1).
    pieces = [
        _render_piece(rc, part, prose_id, sources, number_map, fact_map).rstrip() + "\n"
        for prose_id in part.prose
    ]
    sep = "\n" * part.piece_blanks
    banner_sep = "\n" * (part.post_banner_blanks + 1)
    return rc.banners[part.banner_id].rstrip("\n") + banner_sep + sep.join(pieces)


def render_role(role_yaml: Path) -> list[Path]:
    from .config import load_role
    from .facts import fact_render_map, load_facts_library
    from .models import load_sources
    from .shared_views import write_shared_views

    rc = load_role(role_yaml)
    sources = load_sources(rc.spine_path("sources.yaml"))
    number_map = sources.number_map()
    lib_path = rc.facts_library_path()
    fact_map = fact_render_map(load_facts_library(lib_path)) if lib_path.exists() else {}

    written: list[Path] = []
    for part in rc.parts:
        doc = assemble_part(rc, part, sources, number_map, fact_map)
        out = rc.output_path(part.file)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(doc.rstrip() + "\n", encoding="utf-8")
        written.append(out)
    # The _shared/*.md contract views are rendered VIEWS of the same spine, so a
    # single `render` keeps them from drifting (spec §4). The board parts remain
    # the hard oracle and the sole return value.
    write_shared_views(rc)
    return written
