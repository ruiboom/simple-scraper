"""Cleaner protocol + RegexSpec dataclass."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional, Protocol, runtime_checkable


@runtime_checkable
class Cleaner(Protocol):
    """Anything that takes raw Markdown and returns cleaned Markdown.

    Convention: returning `""` means "no clean version was produced for this page" —
    the pipeline writes only the raw file in that case.
    """

    name: str

    def clean(self, text: str, *, url: Optional[str] = None) -> str:
        ...


@dataclass
class RegexSpec:
    """Generic boundary-marker spec — generalises the Lloyds cleaner.

    The cleaner finds the first line matching `start_pattern`, treats the line
    `title_offset` lines before it as the title, then keeps everything down to
    (but not including) the line matching `end_pattern`. If `end_pattern` is
    None, content runs to EOF. Trailing blanks are trimmed.
    """

    start_pattern: str          # regex matched per-line; first match wins
    end_pattern: Optional[str]  # regex matched per-line after start; first match wins (None = EOF)
    title_offset: int = -1      # title line index relative to start (Lloyds: -1, the line above the setext underline)
    strip_trailing_blank: bool = True
