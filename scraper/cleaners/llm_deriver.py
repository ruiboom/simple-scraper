"""Derive a per-domain RegexSpec by sampling a few raw pages and asking an LLM.

One LLM call per *new* domain — subsequent pages are cleaned with pure regex
(see `regex_cleaner.RegexCleaner`). Validation requires the spec to produce
non-empty output for >=80% of the supplied samples.
"""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Optional

from .base import RegexSpec
from .llm_client import make_client
from .regex_cleaner import RegexCleaner

VALIDATION_HIT_RATE_THRESHOLD = 0.8
SAMPLE_TRUNCATE_BYTES = 4000  # cap per-sample bytes to keep the prompt tight

SYSTEM_PROMPT = """\
You analyse 3-5 markdown documents scraped from one website. They share \
boilerplate (nav, breadcrumbs, footer, cookie banner) but each has unique \
main content.

Your job: find two regex patterns that together let us slice out the main \
content of any page on this site.

- start_pattern: a regex matching the line where main content STARTS on each \
sample. Examples: an H1 setext underline `^=+$`, a unique recurring heading \
pattern like `^# [A-Z]`, or a literal marker that always appears just above \
the page title.
- end_pattern: a regex matching the line where main content ENDS on each \
sample. Typically the first line of a recurring footer block (e.g. \
`^Related products$`, `expandable section`, `^Footer$`). Use null if no \
shared end marker exists — we will keep content to end-of-file.

Constraints:
- Patterns must match in EVERY sample. If you cannot find a single pattern \
that matches all of them, return {"error": "..."}.
- Prefer specific markers (literal strings or anchored regex) over loose ones.
- Use Python `re` syntax. Patterns are matched per-line via `re.search`.
- title_offset: how many lines BEFORE start_pattern is the page title (often \
-1 for setext H1 underlines, 0 if start_pattern matches the title itself).

Reply with JSON only. Either:
{"start_pattern": "...", "end_pattern": "...", "title_offset": -1}
{"start_pattern": "...", "end_pattern": null, "title_offset": 0}
or:
{"error": "no shared markers across samples"}
"""


class CleanerDerivationError(Exception):
    """Raised when the LLM cannot produce a usable RegexSpec."""


def _extract_json(raw: str) -> dict:
    """Tolerate JSON wrapped in ```json ... ``` fences or surrounding prose."""
    raw = raw.strip()
    # Strip code fences if present.
    fence = re.search(r"```(?:json)?\s*(\{.*?\})\s*```", raw, re.DOTALL | re.IGNORECASE)
    if fence:
        raw = fence.group(1)
    else:
        # Otherwise grab the first {...} object in the response.
        brace = re.search(r"\{.*\}", raw, re.DOTALL)
        if brace:
            raw = brace.group(0)
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        raise CleanerDerivationError(f"LLM returned non-JSON: {e}: {raw[:200]!r}") from e


def _validate_against_samples(spec: RegexSpec, samples: list[str]) -> None:
    cleaner = RegexCleaner(spec)
    hits = sum(1 for s in samples if cleaner.clean(s).strip())
    rate = hits / len(samples) if samples else 0
    if rate < VALIDATION_HIT_RATE_THRESHOLD:
        raise CleanerDerivationError(
            f"Spec only matched {hits}/{len(samples)} samples "
            f"({rate:.0%} < {VALIDATION_HIT_RATE_THRESHOLD:.0%} threshold). "
            f"Patterns produced empty output for too many pages."
        )


def derive_for_domain(
    domain: str,
    sample_files: list[Path],
    *,
    provider: str = "anthropic",
    model: Optional[str] = None,
) -> RegexSpec:
    """Read sample files, call the LLM, validate, return a RegexSpec.

    Raises CleanerDerivationError on any failure (LLM error, bad JSON, validation miss).
    """
    if len(sample_files) < 2:
        raise CleanerDerivationError(
            f"Need at least 2 sample pages, got {len(sample_files)}. "
            f"Run a scrape on {domain} first."
        )

    samples: list[str] = []
    for p in sample_files:
        try:
            samples.append(p.read_text())
        except Exception as e:
            raise CleanerDerivationError(f"Failed to read {p}: {e}") from e

    user_msg_parts = [f"Domain: {domain}\n\n"]
    for i, sample in enumerate(samples, 1):
        truncated = sample[:SAMPLE_TRUNCATE_BYTES]
        user_msg_parts.append(f"### Sample {i} (path: {sample_files[i-1].name})\n{truncated}\n")
    user_msg = "\n---SAMPLE DELIMITER---\n\n".join(user_msg_parts)

    try:
        client = make_client(provider, model=model)
    except Exception as e:
        raise CleanerDerivationError(f"Failed to init {provider} client: {e}") from e

    try:
        raw = client.complete(SYSTEM_PROMPT, user_msg, max_tokens=600)
    except Exception as e:
        raise CleanerDerivationError(f"{provider} call failed: {type(e).__name__}: {e}") from e

    parsed = _extract_json(raw)
    if "error" in parsed:
        raise CleanerDerivationError(f"LLM declined: {parsed['error']}")

    try:
        spec = RegexSpec(
            start_pattern=parsed["start_pattern"],
            end_pattern=parsed.get("end_pattern"),
            title_offset=int(parsed.get("title_offset", -1)),
        )
    except KeyError as e:
        raise CleanerDerivationError(f"LLM JSON missing field: {e}: {parsed!r}") from e

    # Compile-check the patterns now so we surface a clean error.
    try:
        re.compile(spec.start_pattern)
        if spec.end_pattern:
            re.compile(spec.end_pattern)
    except re.error as e:
        raise CleanerDerivationError(f"LLM produced invalid regex: {e}: {spec!r}") from e

    _validate_against_samples(spec, samples)
    return spec
