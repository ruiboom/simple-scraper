"""CLI entry point for the scraper.

Usage:
    python scrape.py [url_file]

Defaults to `urls-to-scrape/lloyds-saving.txt`. Output lands under
`output/<domain>/pages/*.md` plus `output/<domain>/combined.md`.

For interactive discovery + selection, use `streamlit run app.py` instead.
"""

from __future__ import annotations

import sys
from pathlib import Path

from scraper.pipeline import scrape_urls
from scraper.urls import load_url_file

DEFAULT_URL_FILE = Path("urls-to-scrape/lloyds-saving.txt")


def main() -> int:
    url_file = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_URL_FILE
    if not url_file.exists():
        print(f"URL file not found: {url_file}", file=sys.stderr)
        return 1

    urls = load_url_file(url_file)
    print(f"Loaded {len(urls)} URLs from {url_file}")

    def progress(i: int, total: int, url: str, status: str) -> None:
        if status == "fetching":
            print(f"[{i}/{total}] {url}")
        elif status == "failed":
            print(f"  -> failed: {url}", file=sys.stderr)
        elif status == "uncleanable":
            print(f"  -> uncleanable: {url}", file=sys.stderr)
        # "ok" and "cleaned" are silent — avoids noise per page.

    result = scrape_urls(urls, on_progress=progress)
    print(
        f"\nDone. {result.successes}/{len(result.urls)} succeeded. "
        f"Output: {result.output_dir}/  Combined: {result.combined_path}"
    )
    if result.cleaner_used:
        print(
            f"Cleaner: {result.cleaner_used}  Cleaned: {result.cleaned_count}/{len(result.urls)}"
        )
        if result.cleaned_dir:
            print(f"Cleaned dir: {result.cleaned_dir}/")
        if result.cleaned_combined_path:
            print(f"Cleaned combined: {result.cleaned_combined_path}")
    elif result.needs_derivation:
        print(
            "No cleaner configured for this domain. "
            "Use the Streamlit UI to derive one with an LLM, "
            "or add an entry to cleaners.json by hand."
        )
    return 0 if result.failures == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
