"""Lloyds Bank scraped-markdown cleaner.

Direct port of `output/cleaner/clean_page.py` — pure stdlib regex, no deps.

Strategy:
- START anchor: first H1 setext underline (line of `=`s). Title is the line above.
- END anchor: first line equal to `expandable section`. Walk back past blanks
  and the preceding footer heading.
- Returns "" if no H1 found (page is essentially nav-only).
- Idempotent: cleaning a cleaned string returns it unchanged.

Achieves ~78% size reduction on the Lloyds savings corpus (31 MB → 6.9 MB on
854 pages).
"""

from __future__ import annotations

import re
from typing import Optional

# Matches an H1 setext underline: a line of one-or-more '=' characters only.
_H1_SETEXT_RE = re.compile(r"^=+\s*$")

# Marker that opens every footer block in the scraped output.
_FOOTER_MARKER = "expandable section"


def _find_content_bounds(lines: list[str]) -> tuple[int | None, int | None]:
    """Locate the [start, end) line slice that contains real page content."""
    # --- find start: first H1 setext underline (and the line above is the title) ---
    start: int | None = None
    for i, line in enumerate(lines):
        if _H1_SETEXT_RE.match(line) and i > 0:
            start = i - 1
            break
    if start is None:
        return None, None

    # --- find end: first "expandable section" line, then walk back past blanks + footer heading ---
    end = len(lines)
    for j in range(start, len(lines)):
        if lines[j].strip() == _FOOTER_MARKER:
            k = j - 1
            while k > start and lines[k].strip() == "":
                k -= 1
            # k now points at the footer heading; cut from there.
            end = k
            break

    # Trim trailing blank lines.
    while end > start and lines[end - 1].strip() == "":
        end -= 1

    return start, end


def clean_markdown(text: str) -> str:
    """Functional API: take raw markdown, return cleaned markdown ('' on miss)."""
    if not text:
        return ""
    lines = text.splitlines()
    start, end = _find_content_bounds(lines)
    if start is None:
        return ""
    return "\n".join(lines[start:end]) + "\n"


class LloydsCleaner:
    """Cleaner protocol implementation. Stateless — instances are interchangeable."""

    name = "lloyds"

    def clean(self, text: str, *, url: Optional[str] = None) -> str:
        return clean_markdown(text)


# Re-exported for tests that want to poke the helper directly.
find_content_bounds = _find_content_bounds
