"""Tests for the Lloyds cleaner — ported from output/cleaner/test_clean_page.py.

The scraper produces messy .md files that wrap a small core of real
page content in a thick layer of site chrome:

    [accessibility nav]
    [primary nav]
    [mega-menu with hundreds of links]
    [breadcrumb]

    Real Page Title         <-- this is where content starts
    ===============         <-- H1 setext underline marks the boundary

    ...page body...

    Existing customers      <-- start of footer block
    expandable section      <-- this literal string only appears in the footer

    [more footer columns]

Strategy: keep everything from the H1 setext title down to the line
just before the first footer heading (the one immediately preceding
the first `expandable section` line).
"""

import textwrap

from scraper.cleaners.lloyds import LloydsCleaner, clean_markdown, find_content_bounds

clean = LloydsCleaner().clean


# ---------- find_content_bounds ----------

def test_finds_h1_setext_as_start():
    md = textwrap.dedent("""\
        * [nav link 1](/foo)
        * [nav link 2](/bar)

        Real Title
        ==========

        Body paragraph.

        Existing customers
        expandable section
        """)
    start, end = find_content_bounds(md.splitlines())
    assert md.splitlines()[start] == "Real Title"
    assert md.splitlines()[start + 1] == "=========="


def test_end_cuts_before_footer_heading():
    md = textwrap.dedent("""\
        Real Title
        ==========

        Body paragraph that should survive.

        Existing customers
        expandable section

        Existing customers
        ------------------
        """)
    lines = md.splitlines()
    start, end = find_content_bounds(lines)
    kept = "\n".join(lines[start:end])
    assert "Body paragraph that should survive." in kept
    assert "Existing customers" not in kept
    assert "expandable section" not in kept


def test_no_h1_means_no_content():
    md = "just a nav list\n* link\n* link\n"
    start, end = find_content_bounds(md.splitlines())
    assert start is None and end is None


def test_no_footer_marker_keeps_to_end():
    md = textwrap.dedent("""\
        nav stuff

        Title
        =====

        Body that runs to the end of file.
        """)
    lines = md.splitlines()
    start, end = find_content_bounds(lines)
    assert lines[start] == "Title"
    assert end == len(lines)


# ---------- clean (end-to-end via the class) ----------

def test_clean_strips_chrome():
    raw = textwrap.dedent("""\
        * [Accessibility statement](/help/access)
        * [Skip to Content](#main)

        * [Personal](/)
        * [Business](/business/home.html)

        * [Home](/business.html)
        * Savings Account

        Savings Account
        ===============

        Earn interest on your money with our savings accounts.

        Key features
        ------------

        * Easy access
        * Competitive rates

        Existing customers
        expandable section

        Existing customers
        ------------------

        * [Help](/help)
        """)
    cleaned = clean(raw)
    assert cleaned.startswith("Savings Account\n===============")
    assert "Earn interest on your money" in cleaned
    assert "Key features" in cleaned
    assert "Competitive rates" in cleaned
    assert "Accessibility statement" not in cleaned
    assert "Skip to Content" not in cleaned
    assert "Existing customers" not in cleaned


def test_clean_idempotent():
    raw = textwrap.dedent("""\
        Title
        =====

        Body.
        """)
    once = clean(raw)
    twice = clean(once)
    assert once == twice


def test_clean_preserves_inline_links():
    raw = textwrap.dedent("""\
        * [nav link](/foo)

        Title
        =====

        See our [terms](/terms.html) for details.

        Existing customers
        expandable section
        """)
    cleaned = clean(raw)
    assert "[terms](/terms.html)" in cleaned


def test_clean_handles_empty_input():
    assert clean("") == ""


def test_clean_returns_empty_when_no_content():
    raw = "* [link a](/a)\n* [link b](/b)\n"
    assert clean(raw) == ""


# ---------- functional API still works ----------

def test_module_level_clean_markdown_works():
    raw = "Title\n=====\n\nBody.\n"
    assert clean_markdown(raw) == raw
