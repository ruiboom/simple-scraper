"""Tests for the generic RegexCleaner — driven by hand-built RegexSpecs."""

import textwrap

from scraper.cleaners.base import RegexSpec
from scraper.cleaners.regex_cleaner import RegexCleaner


def test_basic_spec_strips_chrome():
    spec = RegexSpec(start_pattern=r"^=+\s*$", end_pattern=r"^FOOTER$", title_offset=-1)
    raw = textwrap.dedent("""\
        nav 1
        nav 2

        Real Title
        ==========

        Body line one.
        Body line two.

        FOOTER
        legal stuff
        """)
    out = RegexCleaner(spec).clean(raw)
    assert out.startswith("Real Title\n==========")
    assert "Body line one" in out
    assert "FOOTER" not in out
    assert "legal stuff" not in out
    assert "nav 1" not in out


def test_no_match_returns_empty_string():
    spec = RegexSpec(start_pattern=r"^IMPOSSIBLE$", end_pattern=None)
    assert RegexCleaner(spec).clean("just some text\nno match here\n") == ""


def test_no_end_pattern_keeps_to_eof():
    spec = RegexSpec(start_pattern=r"^# ", end_pattern=None, title_offset=0)
    raw = "junk\n\n# Title\n\nBody.\nMore body.\n"
    out = RegexCleaner(spec).clean(raw)
    assert out.startswith("# Title")
    assert "More body." in out
    assert "junk" not in out


def test_title_offset_zero_starts_at_match():
    spec = RegexSpec(start_pattern=r"^Article: ", end_pattern=r"^---$", title_offset=0)
    raw = "preamble\nArticle: Foo\nbody\n---\nfooter\n"
    out = RegexCleaner(spec).clean(raw)
    assert out.startswith("Article: Foo")
    assert "preamble" not in out
    assert "footer" not in out


def test_idempotent_on_clean_input():
    spec = RegexSpec(start_pattern=r"^=+\s*$", end_pattern=r"^FOOTER$", title_offset=-1)
    cleaner = RegexCleaner(spec)
    raw = "Title\n=====\n\nBody.\n\nFOOTER\nx\n"
    once = cleaner.clean(raw)
    twice = cleaner.clean(once)
    assert once == twice
