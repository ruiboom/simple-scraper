"""Generic Cleaner driven by a RegexSpec — used by LLM-derived per-domain rules."""

from __future__ import annotations

import re
from typing import Optional

from .base import RegexSpec


class RegexCleaner:
    """Generalised Lloyds-style cleaner.

    Finds the first line matching `spec.start_pattern`, slices from
    `start + spec.title_offset` down to (but not including) the first line
    matching `spec.end_pattern` (or EOF if `end_pattern` is None).
    """

    name = "regex"

    def __init__(self, spec: RegexSpec):
        self.spec = spec
        self._start_re = re.compile(spec.start_pattern)
        self._end_re = re.compile(spec.end_pattern) if spec.end_pattern else None

    def clean(self, text: str, *, url: Optional[str] = None) -> str:
        if not text:
            return ""
        lines = text.splitlines()

        start_idx: int | None = None
        for i, line in enumerate(lines):
            if self._start_re.search(line):
                start_idx = i
                break
        if start_idx is None:
            return ""

        title_idx = max(0, start_idx + self.spec.title_offset)

        end_idx = len(lines)
        if self._end_re is not None:
            for j in range(start_idx + 1, len(lines)):
                if self._end_re.search(lines[j]):
                    # Walk back past blank lines, then past the heading line that
                    # introduces the footer (mirrors the Lloyds logic).
                    k = j - 1
                    while k > start_idx and lines[k].strip() == "":
                        k -= 1
                    end_idx = k
                    break

        if self.spec.strip_trailing_blank:
            while end_idx > title_idx and lines[end_idx - 1].strip() == "":
                end_idx -= 1

        if end_idx <= title_idx:
            return ""
        return "\n".join(lines[title_idx:end_idx]) + "\n"
