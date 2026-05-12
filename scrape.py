"""Scrape a list of URLs to Markdown using Scrapling.

Usage:
    python scrape.py [url_file]

Defaults to `urls-to-scrape/lloyds-saving.txt`. Writes one `.md` per URL into
`output/pages/` and a single concatenated `output/combined.md`.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path
from urllib.parse import urlparse

from scrapling.fetchers import Fetcher
from scrapling.core.shell import Convertor

DEFAULT_URL_FILE = Path("urls-to-scrape/lloyds-saving.txt")
OUTPUT_DIR = Path("output")
PAGES_DIR = OUTPUT_DIR / "pages"
COMBINED_FILE = OUTPUT_DIR / "combined.md"
DELAY_SECONDS = 1.0


def url_to_filename(url: str) -> str:
    path = urlparse(url).path.lstrip("/").removesuffix(".html") or "index"
    return path.replace("/", "__") + ".md"


def load_urls(url_file: Path) -> list[str]:
    return [ln.strip() for ln in url_file.read_text().splitlines() if ln.strip()]


def main() -> int:
    url_file = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_URL_FILE
    if not url_file.exists():
        print(f"URL file not found: {url_file}", file=sys.stderr)
        return 1

    PAGES_DIR.mkdir(parents=True, exist_ok=True)
    urls = load_urls(url_file)
    print(f"Loaded {len(urls)} URLs from {url_file}")

    combined_chunks: list[str] = []
    failures = 0

    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] {url}")
        try:
            page = Fetcher.get(url)
            out_path = PAGES_DIR / url_to_filename(url)
            Convertor.write_content_to_file(page, str(out_path), main_content_only=True)
            body = out_path.read_text()
            combined_chunks.append(f"# {url}\n\n{body}\n")
        except Exception as exc:
            failures += 1
            print(f"  ERROR: {exc}", file=sys.stderr)
            combined_chunks.append(f"# {url}\n\n*Scrape failed: {exc}*\n")

        if i < len(urls):
            time.sleep(DELAY_SECONDS)

    COMBINED_FILE.write_text("\n---\n\n".join(combined_chunks))
    print(
        f"\nDone. {len(urls) - failures}/{len(urls)} succeeded. "
        f"Per-page files: {PAGES_DIR}/  Combined: {COMBINED_FILE}"
    )
    return 0 if failures == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
