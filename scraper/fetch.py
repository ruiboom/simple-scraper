"""Thin wrappers around Scrapling's Fetcher + Convertor."""

from __future__ import annotations

from pathlib import Path

from scrapling.core.shell import Convertor
from scrapling.fetchers import Fetcher


def fetch(url: str):
    """Fetch a URL and return Scrapling's response/Selector object."""
    return Fetcher.get(url)


def fetch_to_markdown(url: str, out_path: Path) -> None:
    """Fetch `url`, convert to AI-targeted Markdown, write to `out_path`."""
    page = fetch(url)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    Convertor.write_content_to_file(page, str(out_path), main_content_only=True)


def fetch_links(url: str) -> list[str]:
    """Fetch a page and return all <a href> values (raw, may be relative)."""
    page = fetch(url)
    return page.css("a::attr(href)").getall()


def fetch_text(url: str) -> str:
    """Fetch a URL and return the response body decoded as UTF-8.

    Used for robots.txt and similar plain-text resources where Scrapling's
    HTML-parsing wrappers (`page.text`, `page.html_content`) are unhelpful.
    Returns "" if the fetch fails or returns a non-2xx status.
    """
    try:
        page = fetch(url)
    except Exception:
        return ""
    if not (200 <= page.status < 300):
        return ""
    body = page.body or b""
    return body.decode("utf-8", errors="replace")


def fetch_bytes(url: str) -> bytes:
    """Fetch a URL and return raw response body bytes (b'' on failure)."""
    try:
        page = fetch(url)
    except Exception:
        return b""
    if not (200 <= page.status < 300):
        return b""
    return page.body or b""
