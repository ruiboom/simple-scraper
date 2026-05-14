"""High-level orchestration: discover() + scrape_urls(). Used by both CLI and UI."""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Optional

from .cleaners.registry import get_cleaner_for
from .crawl import crawl
from .fetch import fetch_to_markdown
from .sitemap import discover_sitemap_urls
from .urls import domain_dir, url_to_filename

OUTPUT_ROOT = Path("output")
DEFAULT_DELAY_SECONDS = 1.0


@dataclass
class DiscoverResult:
    urls: list[str]
    method: str  # "sitemap" or "crawl"


@dataclass
class ScrapeResult:
    urls: list[str]
    successes: int
    failures: int
    failed: list[tuple[str, str]] = field(default_factory=list)  # (url, error_message)
    output_dir: Path | None = None
    combined_path: Path | None = None
    # Cleaning fields ----------------------------------------------------------
    cleaner_used: Optional[str] = None       # "lloyds" / "regex" / None
    cleaned_dir: Optional[Path] = None
    cleaned_combined_path: Optional[Path] = None
    cleaned_count: int = 0
    cleaning_skipped: list[str] = field(default_factory=list)
    needs_derivation: bool = False           # True iff no cleaner config exists for this domain


def discover(
    seed_url: str,
    *,
    max_pages: int = 2000,
    max_depth: int = 6,
    concurrency: int = 8,
    obey_robots: bool = True,
    on_progress: Optional[Callable[..., None]] = None,
) -> DiscoverResult:
    """Discover URLs for a site: sitemap.xml first, BFS crawl if that's empty."""
    sitemap_urls = discover_sitemap_urls(seed_url, on_progress=_text_progress(on_progress))
    if sitemap_urls:
        return DiscoverResult(urls=sitemap_urls, method="sitemap")

    if on_progress:
        on_progress("crawl_start", "No sitemap content found — crawling links")

    crawl_urls = crawl(
        seed_url,
        max_pages=max_pages,
        max_depth=max_depth,
        concurrency=concurrency,
        obey_robots=obey_robots,
        on_progress=_count_progress(on_progress),
    )
    return DiscoverResult(urls=crawl_urls, method="crawl")


def scrape_urls(
    urls: list[str],
    *,
    output_root: Path = OUTPUT_ROOT,
    delay_seconds: float = DEFAULT_DELAY_SECONDS,
    on_progress: Optional[Callable[[int, int, str, str], None]] = None,
) -> ScrapeResult:
    """Scrape each URL to per-page Markdown + a single combined file under output/<domain>/.

    If a cleaner is configured for the domain (in `cleaners.json`), each fetched
    page also gets a cleaned twin written to `output/<domain>/cleaned/<slug>.md`,
    and a `cleaned_combined.md` is built alongside `combined.md`.

    `on_progress` receives status values: "fetching", "ok", "failed",
    "cleaned" (per-page after cleaning succeeded), "uncleanable" (cleaner
    returned empty for this page).
    """
    if not urls:
        return ScrapeResult(urls=[], successes=0, failures=0)

    domain = domain_dir(urls[0])
    out_dir = output_root / domain
    pages_dir = out_dir / "pages"
    pages_dir.mkdir(parents=True, exist_ok=True)
    combined_path = out_dir / "combined.md"

    # Save the URL list alongside output so the run is reproducible from the CLI.
    (out_dir / "sitemap.txt").write_text("\n".join(urls) + "\n")

    # Resolve the per-domain cleaner once, before the loop.
    cleaner = get_cleaner_for(domain)
    cleaned_dir = out_dir / "cleaned"
    cleaned_combined_path = out_dir / "cleaned_combined.md"
    if cleaner:
        cleaned_dir.mkdir(parents=True, exist_ok=True)

    combined_chunks: list[str] = []
    cleaned_chunks: list[str] = []
    successes = 0
    cleaned_count = 0
    failed: list[tuple[str, str]] = []
    cleaning_skipped: list[str] = []

    for i, url in enumerate(urls, 1):
        if on_progress:
            on_progress(i, len(urls), url, "fetching")
        try:
            out_path = pages_dir / url_to_filename(url)
            fetch_to_markdown(url, out_path)
            body = out_path.read_text()
            combined_chunks.append(f"# {url}\n\n{body}\n")
            successes += 1
            if on_progress:
                on_progress(i, len(urls), url, "ok")
        except Exception as exc:
            err = f"{type(exc).__name__}: {exc}"
            failed.append((url, err))
            combined_chunks.append(f"# {url}\n\n*Scrape failed: {err}*\n")
            if on_progress:
                on_progress(i, len(urls), url, "failed")
            # Skip cleaning for this URL — there's no body to clean.
        else:
            # Cleaning only runs on a successful fetch.
            if cleaner:
                try:
                    cleaned = cleaner.clean(body, url=url)
                except Exception as cexc:
                    cleaned = ""
                    cleaning_skipped.append(f"{url}: cleaner raised {type(cexc).__name__}: {cexc}")
                if cleaned:
                    cleaned_path = cleaned_dir / url_to_filename(url)
                    cleaned_path.write_text(cleaned)
                    cleaned_chunks.append(f"# {url}\n\n{cleaned}\n")
                    cleaned_count += 1
                    if on_progress:
                        on_progress(i, len(urls), url, "cleaned")
                else:
                    if url not in cleaning_skipped and not any(s.startswith(f"{url}:") for s in cleaning_skipped):
                        cleaning_skipped.append(url)
                    if on_progress:
                        on_progress(i, len(urls), url, "uncleanable")

        if i < len(urls) and delay_seconds > 0:
            time.sleep(delay_seconds)

    combined_path.write_text("\n---\n\n".join(combined_chunks))
    if cleaner and cleaned_chunks:
        cleaned_combined_path.write_text("\n---\n\n".join(cleaned_chunks))

    return ScrapeResult(
        urls=urls,
        successes=successes,
        failures=len(failed),
        failed=failed,
        output_dir=out_dir,
        combined_path=combined_path,
        cleaner_used=cleaner.name if cleaner else None,
        cleaned_dir=cleaned_dir if cleaner else None,
        cleaned_combined_path=cleaned_combined_path if (cleaner and cleaned_chunks) else None,
        cleaned_count=cleaned_count,
        cleaning_skipped=cleaning_skipped,
        needs_derivation=cleaner is None,
    )


# --- progress callback adapters ---

def _text_progress(cb):
    if cb is None:
        return None

    def adapter(message: str):
        cb("status", message)

    return adapter


def _count_progress(cb):
    if cb is None:
        return None

    def adapter(count: int, total: int, latest: str):
        cb("count", count, total, latest)

    return adapter
