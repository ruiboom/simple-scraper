"""Sitemap discovery: robots.txt → sitemap.xml → recursive parse."""

from __future__ import annotations

from urllib.parse import urljoin

from lxml import etree

from .fetch import fetch_bytes, fetch_text
from .urls import origin

SITEMAP_NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
DEFAULT_USER_AGENT = "*"
MAX_SITEMAP_DEPTH = 5  # how deep to recurse into <sitemapindex> chains


def robots_sitemap_urls(seed_url: str) -> list[str]:
    """Read /robots.txt at the seed's origin and return all `Sitemap:` URLs."""
    text = fetch_text(urljoin(origin(seed_url), "/robots.txt"))
    if not text:
        return []
    try:
        from protego import Protego

        return list(Protego.parse(text).sitemaps)
    except Exception:
        return []


def parse_sitemap_xml(url: str, _depth: int = 0, _seen: set[str] | None = None) -> list[str]:
    """Fetch and parse a sitemap. Recurses into <sitemapindex> children.

    Returns a list of page URLs found in any reachable <urlset>.
    """
    if _depth > MAX_SITEMAP_DEPTH:
        return []
    if _seen is None:
        _seen = set()
    if url in _seen:
        return []
    _seen.add(url)

    body = fetch_bytes(url)
    if not body:
        return []

    try:
        root = etree.fromstring(body)
    except etree.XMLSyntaxError:
        return []

    tag = etree.QName(root).localname  # strips namespace
    if tag == "sitemapindex":
        urls: list[str] = []
        for loc in root.findall(f".//{SITEMAP_NS}loc"):
            child = (loc.text or "").strip()
            if child:
                urls.extend(parse_sitemap_xml(child, _depth + 1, _seen))
        return urls
    elif tag == "urlset":
        return [
            (loc.text or "").strip()
            for loc in root.findall(f".//{SITEMAP_NS}loc")
            if (loc.text or "").strip()
        ]
    else:
        return []


def discover_sitemap_urls(seed_url: str, on_progress=None) -> list[str]:
    """Try robots.txt's Sitemap: directives first, then fall back to /sitemap.xml.

    Returns a deduped list of page URLs (preserving discovery order).
    Empty list means no sitemap content was found — caller should fall back to crawling.
    """
    if on_progress:
        on_progress("Reading robots.txt...")
    sitemap_urls = robots_sitemap_urls(seed_url)
    if not sitemap_urls:
        sitemap_urls = [urljoin(origin(seed_url), "/sitemap.xml")]
        if on_progress:
            on_progress("No Sitemap: directive in robots.txt — trying /sitemap.xml")
    else:
        if on_progress:
            on_progress(f"Found {len(sitemap_urls)} sitemap(s) in robots.txt")

    all_urls: list[str] = []
    for sm in sitemap_urls:
        if on_progress:
            on_progress(f"Parsing {sm}")
        all_urls.extend(parse_sitemap_xml(sm))

    seen: set[str] = set()
    unique: list[str] = []
    for u in all_urls:
        if u not in seen:
            seen.add(u)
            unique.append(u)
    return unique
