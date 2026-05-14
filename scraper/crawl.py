"""BFS link-following crawler. Used as fallback when no sitemap exists."""

from __future__ import annotations

from collections import deque
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Callable, Optional
from urllib.parse import urljoin, urlparse

from .fetch import fetch_links, fetch_text
from .urls import looks_like_html, normalize_url, origin, same_origin


def _make_robots_check(seed_url: str) -> Callable[[str], bool]:
    """Return a `can_fetch(url)` predicate based on the site's robots.txt.

    Falls open (always True) if robots.txt is unreachable or unparseable.
    """
    text = fetch_text(urljoin(origin(seed_url), "/robots.txt"))
    if not text:
        return lambda _url: True
    try:
        from protego import Protego

        parser = Protego.parse(text)
        return lambda url: parser.can_fetch(url, "*")
    except Exception:
        return lambda _url: True


def crawl(
    seed_url: str,
    max_pages: int = 2000,
    max_depth: int = 6,
    concurrency: int = 8,
    obey_robots: bool = True,
    on_progress: Optional[Callable[..., None]] = None,
) -> list[str]:
    """BFS-crawl from `seed_url`, same-origin only, return discovered URLs in BFS order.

    `on_progress(count, max_pages, latest_url)` is called every time a new URL is added.
    """
    host = urlparse(seed_url).netloc
    can_fetch = _make_robots_check(seed_url) if obey_robots else (lambda _u: True)

    visited: set[str] = {seed_url}
    discovered: list[str] = [seed_url]
    queue: deque[tuple[str, int]] = deque([(seed_url, 0)])

    if on_progress:
        on_progress(1, max_pages, seed_url)

    with ThreadPoolExecutor(max_workers=concurrency) as pool:
        while queue and len(discovered) < max_pages:
            # Drain a batch from the queue
            batch: list[tuple[str, int]] = []
            while queue and len(batch) < concurrency:
                batch.append(queue.popleft())

            futures = {pool.submit(_safe_fetch_links, url): (url, depth) for url, depth in batch}
            for future in as_completed(futures):
                url, depth = futures[future]
                next_depth = depth + 1
                if next_depth > max_depth:
                    continue
                raw_links = future.result()
                for link in raw_links:
                    if not link:
                        continue
                    norm = normalize_url(link, base=url)
                    if norm in visited:
                        continue
                    if not same_origin(norm, host):
                        continue
                    if not looks_like_html(norm):
                        continue
                    if not can_fetch(norm):
                        continue
                    visited.add(norm)
                    discovered.append(norm)
                    queue.append((norm, next_depth))
                    if on_progress:
                        on_progress(len(discovered), max_pages, norm)
                    if len(discovered) >= max_pages:
                        break
                if len(discovered) >= max_pages:
                    break

    return discovered


def _safe_fetch_links(url: str) -> list[str]:
    try:
        return fetch_links(url)
    except Exception:
        return []
