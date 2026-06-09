"""Publish a role's committed output/*.md as one self-contained, themed HTML document.

Packaging only — no framework content is generated or changed. Every transform is a pure
function of its inputs (role.yaml data, the part markdown, the theme bytes); the disk reads
and writes are confined to publish_role, the same read/assemble/write seam render.py uses.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token

from .config import RoleConfig, load_role

# The exact renderer version the committed published bytes were generated against. Asserted in
# the test (never embedded in committed bytes, which would self-inflict environment drift). A
# renderer upgrade is an explicit republish: bump this, re-publish all six, commit.
_MD_VERSION = "4.2.0"
_ASSETS = Path(__file__).parent / "assets"


def _md() -> MarkdownIt:
    # CommonMark + the GFM table rule; html:false escapes raw-HTML/angle-bracket prose to
    # literal text; linkify stays off (it would auto-linkify URLs non-deterministically). This
    # is the single library-swap point and the pinned configuration (spec §5). Constructed fresh
    # per call by design: a one-shot CLI tool's ~3 ms aggregate over `publish all` is immaterial,
    # and a fresh instance keeps parses deterministic with no shared parser state to leak.
    return MarkdownIt("commonmark", {"html": False}).enable("table")


def md_to_tokens(text: str) -> tuple[list[Token], dict]:
    """Parse markdown to the token stream + its env (threaded into render_tokens)."""
    md = _md()
    env: dict = {}
    return md.parse(text, env), env


def render_tokens(tokens: list[Token], env: dict) -> str:
    """Render a (possibly transformed) token stream to HTML."""
    md = _md()
    return md.renderer.render(tokens, md.options, env)


# Our own slug algorithm (no plugin's slug in the byte path, so nothing external can drift the
# committed bytes). NFKD-fold so accented Latin transliterates ("Résumé" -> "resume", not
# "r-sum"); then lowercase, runs of non-alphanumerics -> a single hyphen, trimmed. Scripts with no
# ASCII decomposition (e.g. CJK) fold to nothing and fall back to "section" — acceptable for the
# English C-suite corpus; transliteration of non-Latin scripts is intentionally out of scope.
_SLUG_SUB = re.compile(r"[^a-z0-9]+")


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    slug = _SLUG_SUB.sub("-", text.strip().lower()).strip("-")
    return slug or "section"


# The issue-#42 canonical section marker: real content begins at the first "## N)" heading. This
# is a line-based scan, not markdown-structure-aware: a "## N)"-shaped line inside a fenced code
# block in a banner would mis-split — but validate_prefix's chrome allowlist then rejects the stray
# fence loudly, so that pathological input fails fast rather than silently (a tokenize-first split
# is deliberately not worth the complexity for a case the allowlist already catches).
_SECTION_RE = re.compile(r"(?m)^## \d+\)")


def split_banner(markdown: str, *, part_label: str) -> tuple[str, str]:
    """Return (discarded banner prefix, body). The body begins at the first "## N)" heading;
    everything above it is legacy banner chrome the cover replaces. Fail fast if a part has no
    numbered section at all (far more robust than a banner-shape match; spec §3.4)."""
    m = _SECTION_RE.search(markdown)
    if m is None:
        raise ValueError(f"{part_label}: no '## N)' section heading found")
    return markdown[: m.start()], markdown[m.start():]


# The block token types allowed above the first "## N)": headings (constrained to h1/h2 below),
# paragraphs, a blockquote, and thematic-break rules. Anything else — a table, list, code block,
# image, or a heading that is neither the title H1 nor the part-label H2 — is a hard error, so
# authored content placed before the first numbered section FAILS publish (never silently dropped).
_ALLOWED_PREFIX = {
    "heading_open", "heading_close", "inline",
    "paragraph_open", "paragraph_close",
    "blockquote_open", "blockquote_close", "hr",
}


def validate_prefix(prefix: str, *, part_label: str) -> None:
    """Validate the discarded banner prefix is only recognized chrome (spec §3.4). Raise on the
    first unrecognized block. Coarse node-TYPE validation only — the per-role pinned prefix
    fixture (the oracle) catches a chrome-SHAPED prose change."""
    env: dict = {}
    for tok in _md().parse(prefix, env):
        if tok.type not in _ALLOWED_PREFIX:
            raise ValueError(f"unexpected pre-section {tok.type} in {part_label}")
        if tok.type == "heading_open" and tok.tag not in ("h1", "h2"):
            raise ValueError(f"unexpected pre-section <{tok.tag}> heading in {part_label}")
    # A CommonMark link-reference definition (`[label]: url`) parses into env and is then discarded
    # with the prefix; a body `[label]` use would render as broken literal text. Fail loudly so the
    # latent break can never ship silently (the corpus cites numbered registry [n], never ref-links).
    if env.get("references"):
        labels = sorted(env["references"])
        raise ValueError(f"{part_label}: banner defines link reference(s) {labels} — move them into the body")


def _unique(slug: str, seen: dict[str, int]) -> str:
    """First occurrence keeps the bare slug; later collisions get -1, -2, … deterministically.
    `seen` is shared across the whole document so ids are unique across all three parts. The
    generated suffix is itself checked against `seen` (and reserved) so a natural slug that
    already looks like `foo-1` can never be duplicated by a later `foo` collision."""
    if slug not in seen:
        seen[slug] = 0
        return slug
    seen[slug] += 1
    candidate = f"{slug}-{seen[slug]}"
    while candidate in seen:
        seen[slug] += 1
        candidate = f"{slug}-{seen[slug]}"
    seen[candidate] = 0  # reserve it so a future bare-slug heading can't claim it either
    return candidate


# A numbered section's heading text starts "N)". The label small-words stay lowercase (mid-title).
_NUM_SEC = re.compile(r"^(\d+)\)")
_SMALL = {"and", "of", "to", "the", "for", "a", "an", "in", "on", "or"}


@dataclass
class PreparedPart:
    index: int
    total: int
    label: str                          # board-facing part name (role.yaml label or filename-derived)
    body_tokens: list[Token]            # demoted + anchored token stream (rendered by stitch)
    env: dict                           # the markdown-it env threaded into render_tokens
    sections: list[tuple[int | None, str, str]]  # (number|None, text, id); None = unnumbered closing h2
    discard: str                        # the stripped banner prefix (pinned by the oracle)

    # Derived, not stored — properties so they can never drift from index/sections.
    @property
    def anchor(self) -> str:            # "part-1" — the <section> id the TOC links to
        return f"part-{self.index}"

    @property
    def sec_lo(self) -> int:            # min numbered section in the body
        return min(n for n, _, _ in self.sections if n is not None)

    @property
    def sec_hi(self) -> int:            # max numbered section in the body
        return max(n for n, _, _ in self.sections if n is not None)


def _label_from_filename(filename: str) -> str:
    stem = filename.rsplit("/", 1)[-1].removesuffix(".md")
    m = re.search(r"part\d+-(.+)$", stem)
    words = (m.group(1) if m else stem).split("-")
    return " ".join(w if (j and w in _SMALL) else w.capitalize() for j, w in enumerate(words))


def demote_level(n: int) -> int:
    """A body heading's demoted level: a stray in-body h1 drops to h4 (below section level); every
    other heading goes +1, clamped at h6. Shared by the HTML token demoter and the Markdown text
    demoter so both outlines match."""
    return 4 if n == 1 else min(n + 1, 6)


def _demote(tag: str) -> str:
    return f"h{demote_level(int(tag[1]))}"


def _heading_text(inline: Token) -> str:
    """The heading's display text: the concatenated content of its inline children, so a heading
    with inline markup yields plain text (`**bold**` -> `bold`) for the TOC label and the slug,
    while the rendered body keeps the markup. Falls back to the raw content if the inline token was
    not expanded into children. Literal text the corpus uses (citation `[43]`, `->`) is unchanged."""
    if inline.children is None:
        return inline.content
    return "".join(c.content for c in inline.children)


def _demote_and_anchor(tokens: list[Token], seen: dict[str, int]) -> list[tuple[int | None, str, str]]:
    """Demote every body heading (+1; a stray in-body h1 -> h4), assign a deterministic id, and
    collect (number, text, id) for each TOP-LEVEL originally-h2 section: the numbered "## N)"
    sections plus any unnumbered closing h2 such as "## Limitations and Confidence Note" (number
    None). A heading nested in a blockquote/list (tok.level > 0) is still demoted + anchored but is
    NOT a TOC section. The in-body restated *title* is an h1, so it stays excluded too."""
    sections: list[tuple[int | None, str, str]] = []
    i = 0
    while i < len(tokens):
        tok = tokens[i]
        if tok.type == "heading_open":
            inline, close = tokens[i + 1], tokens[i + 2]   # heading is always open, inline, close
            text, original = _heading_text(inline), tok.tag
            tok.tag = close.tag = _demote(original)
            slug = _unique(slugify(text), seen)
            tok.attrSet("id", slug)
            if original == "h2" and tok.level == 0:
                m = _NUM_SEC.match(text)
                sections.append((int(m.group(1)) if m is not None else None, text, slug))
            i += 3
            continue
        i += 1
    return sections


def prepare_part(markdown: str, *, index: int, total: int, filename: str,
                 label: str = "", seen: dict[str, int]) -> PreparedPart:
    """Strip + validate the banner, demote + anchor body headings, and compute the synthesized
    part header data. The curated role.yaml `label` wins; an empty label falls back to the
    filename slug. Pure: no disk I/O (publish_role reads the file and passes the text)."""
    label_id = f"part {index}"
    prefix, body = split_banner(markdown, part_label=label_id)
    validate_prefix(prefix, part_label=label_id)
    tokens, env = md_to_tokens(body)
    sections = _demote_and_anchor(tokens, seen)
    nums = [n for n, _, _ in sections if n is not None]
    if not nums:   # belt-and-suspenders: split_banner guarantees a leading numbered "## N)"
        raise ValueError(f"{label_id}: no '## N)' section heading found")
    return PreparedPart(index, total, label or _label_from_filename(filename),
                        tokens, env, sections, prefix)


# The note the heterogeneous part banners already state — authored once here (never parsed from a
# banner). The C-…/M-…/[n] glyphs use … and a literal "n" (not digits) so the M2 cross-ref linker
# and the anchor audit never mistake them for real C-NN/M-NN/[n] reference tokens.
_COVER_NOTE = ("This framework is delivered as three parts that form one document. "
               "Competency IDs (C-…), KPI IDs (M-…), and citations ([n]) are consistent across "
               "all three parts.")


def sha256_12(data: bytes) -> str:
    """SHA-256[:12] of bytes — the shared provenance-pin idiom (cli's fit-run handler reuses it)."""
    return hashlib.sha256(data).hexdigest()[:12]


def part_header_text(index: int, total: int, label: str) -> str:
    """`Part i of n — {label}` — the synthesized part-header text shared by the HTML <h2> and the
    Markdown `## ` header so both read identically (em-dash separator kept on purpose)."""
    return f"Part {index} of {total} — {label}"


def _part_header_text(p: PreparedPart) -> str:
    return part_header_text(p.index, p.total, p.label)


def _part_header_html(p: PreparedPart) -> str:
    span = f"Sections {p.sec_lo}–{p.sec_hi}"   # en-dash; published HTML is not audited for dashes
    return (f'<h2 class="part-title">{escape(_part_header_text(p))} '
            f'<span class="sec-span">{escape(span)}</span></h2>')


def build_toc(prepared: list[PreparedPart]) -> str:
    """A nested TOC built ONLY from the synthesized part headers + the originally-h2 sections
    (every numbered "## N)" section plus an unnumbered closing h2 like the Limitations note; a
    demoted in-body *title* is h1, so it's excluded and the outline never shows duplicate
    role-title entries; spec §3.3). Every entry is an in-document anchor link. The "Contents"
    label is a <p>, not a heading, so part titles stay the only <h2>s."""
    lines = ['<nav class="toc">', '  <p class="toc-title">Contents</p>', '  <ul>']
    for p in prepared:
        lines.append(f'    <li><a href="#{p.anchor}">{escape(_part_header_text(p))}</a>')
        lines.append('      <ul>')
        for _, text, sid in p.sections:
            lines.append(f'        <li><a href="#{sid}">{escape(text)}</a></li>')
        lines.append('      </ul>')
        lines.append('    </li>')
    lines += ['  </ul>', '</nav>']
    return "\n".join(lines)


def stitch(rc: RoleConfig, theme_css: str, cover_html: str, toc_html: str,
           prepared: list[PreparedPart]) -> str:
    """Assemble the single self-contained document: <html> + inlined theme + cover (sole <h1>) +
    TOC + each prepared part rendered and wrapped in <section class="part">."""
    sections = []
    for p in prepared:
        body = render_tokens(p.body_tokens, p.env)
        sections.append(f'<section class="part" id="{p.anchor}">\n{_part_header_html(p)}\n{body}</section>')
    title = f"{escape(rc.title)} — {escape(rc.version)}"
    return (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f'<title>{title}</title>\n'
        f'<style>\n{theme_css}</style>\n'
        '</head>\n'
        '<body>\n'
        f'{cover_html}\n'
        f'{toc_html}\n'
        '<main>\n'
        + "\n".join(sections)
        + '\n</main>\n'
        '</body>\n'
        '</html>\n'
    )


# Every internal href ("#x") resolves to a matching id="x". The M1 slice of the broken-anchor
# check; M2 adds correct-target + coverage over the cross-reference links (spec §6). The leading
# (?<![\w-]) guard pins the match to a real attribute start (preceded by '<', a space, or a quote)
# so a hyphenated cousin like data-id="…"/data-href="…" can't be harvested as a phantom id/link
# and silently mask a genuinely dangling internal reference.
_ID_RE = re.compile(r'(?<![\w-])id="([^"]+)"')
# [^"]+ requires a non-empty fragment, so a bare href="#" is intentionally ignored: an empty
# fragment is a valid "top of document" link, not a dangling internal reference.
_HREF_RE = re.compile(r'(?<![\w-])href="#([^"]+)"')
# The inlined theme <style> can carry CSS attribute selectors (a[href="#x"], [id="y"]) that are NOT
# real links/ids; strip it before scanning so the swappable theme can never false-trip the check.
_STYLE_RE = re.compile(r"<style[^>]*>.*?</style>", re.DOTALL)


def check_published_anchors(html: str) -> list[str]:
    scannable = _STYLE_RE.sub("", html)
    ids = set(_ID_RE.findall(scannable))
    return [f"dangling internal link #{h} (no matching id)"
            for h in _HREF_RE.findall(scannable) if h not in ids]


def build_published(role_yaml: Path) -> tuple[Path, str]:
    """Build (output_path, html) for a role WITHOUT writing. Reads the role's committed output/*.md
    + the theme, assembles the document, and self-validates it. Splitting build from write lets a
    batch (`publish all`) build every role first, so a failure writes nothing (all-or-nothing)."""
    rc = load_role(role_yaml)
    theme_bytes = (_ASSETS / "theme.css").read_bytes()
    theme_css = theme_bytes.decode("utf-8")
    seen: dict[str, int] = {}
    prepared: list[PreparedPart] = []
    pins: list[tuple[str, str]] = []
    total = len(rc.parts)
    for i, part in enumerate(rc.parts, start=1):
        data = rc.output_path(part.file).read_bytes()
        prepared.append(prepare_part(data.decode("utf-8"), index=i, total=total,
                                     filename=part.file, label=part.label, seen=seen))
        pins.append((part.file, sha256_12(data)))
    pins.append(("theme.css", sha256_12(theme_bytes)))
    cover = build_cover(rc, pins)
    toc = build_toc(prepared)
    html = stitch(rc, theme_css, cover, toc, prepared)
    # Publish self-validates its OWN output: every internal href must resolve to an id. This is the
    # generated document's intrinsic referential integrity (unlike `audit`, a separate semantic gate
    # on output/), so we fail here rather than write a document carrying a dead anchor.
    errs = check_published_anchors(html)
    if errs:
        raise ValueError(f"{rc.id}: unresolved internal anchors: {errs}")
    return rc.role_dir / "published" / f"{rc.id}-framework.html", html


def write_published(out: Path, html: str) -> Path:
    """Write a built document to disk and return its path (the sole disk-write seam)."""
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    return out


def publish_role(role_yaml: Path) -> list[Path]:
    """Build + write BOTH published artifacts (.html and .md) for one role, all-or-nothing within
    the role: build both first (a failure in either writes neither), then write both. Returns the
    two written paths. `publish all` (cli._publish) builds every role's pair before writing any, so
    a mid-batch failure leaves the whole committed set untouched."""
    from .publish_md import build_published_md  # lazy: publish_md imports from publish (avoid cycle)

    html_out, html = build_published(role_yaml)
    md_out, md = build_published_md(role_yaml)
    write_published(html_out, html)
    write_published(md_out, md)
    return [html_out, md_out]


def build_cover(rc: RoleConfig, pins: list[tuple[str, str]]) -> str:
    """The deterministic cover: role.yaml's title/version/date + the provenance pins. The sole
    <h1>. No wall-clock — the date is the framework's authored date (spec §3.2/D8)."""
    items = "\n".join(
        f'    <li><code>{escape(name)}</code> <span class="pin">{escape(h)}</span></li>'
        for name, h in pins
    )
    return (
        '<header class="cover">\n'
        f'  <h1>{escape(rc.title)}</h1>\n'
        f'  <p class="version">{escape(rc.version)} · {escape(rc.date)}</p>\n'
        f'  <p class="note">{escape(_COVER_NOTE)}</p>\n'
        '  <ul class="provenance">\n'
        f'{items}\n'
        '  </ul>\n'
        '</header>'
    )
