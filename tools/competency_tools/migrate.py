from __future__ import annotations

import re

_NUMCITE = re.compile(r"\[(\d{1,2})\]")


def strip_manifest(text: str) -> str:
    return read_prose_str(text)


def read_prose_str(text: str) -> str:
    m = re.search(r"^\s*===\s*MANIFEST\s*===\s*$", text, flags=re.M)
    if m:
        text = text[: m.start()]
    return text.rstrip() + "\n"


def rewrite_numeric_citations(text: str, number_to_key: dict[int, str]) -> str:
    def repl(m: re.Match) -> str:
        n = int(m.group(1))
        return f"[{number_to_key[n]}]" if n in number_to_key else m.group(0)

    return _NUMCITE.sub(repl, text)
