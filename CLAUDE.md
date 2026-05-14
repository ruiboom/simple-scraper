# simple-scraper

Tiny terminal + browser tool that scrapes web pages to clean Markdown. Two front-ends, one shared core:

- **Streamlit UI** ([app.py](app.py)) — submit a seed URL, the app discovers the site's pages (sitemap.xml first, BFS crawl as fallback), shows a checkbox list, and scrapes whatever stays selected.
- **CLI** ([scrape.py](scrape.py)) — feed it a text file of URLs (one per line). Same scrape pipeline, no discovery step.

Built on the vendored [Scrapling](Scrapling-main/) library, using its `Fetcher` (curl_cffi HTTP) and `Convertor` (HTML → Markdown with AI-targeted boilerplate stripping).

## Layout

- [app.py](app.py) — Streamlit UI.
- [scrape.py](scrape.py) — CLI.
- [scraper/](scraper/) — shared core package:
  - [`fetch.py`](scraper/fetch.py) — wraps `Fetcher.get` + `Convertor.write_content_to_file`.
  - [`sitemap.py`](scraper/sitemap.py) — robots.txt sitemap discovery + sitemap.xml parsing (recurses into `<sitemapindex>`).
  - [`crawl.py`](scraper/crawl.py) — BFS link-following crawler used as fallback when no sitemap exists. Uses `concurrent.futures.ThreadPoolExecutor`; obeys robots.txt by default.
  - [`urls.py`](scraper/urls.py) — URL normalization, same-origin check, filename derivation.
  - [`pipeline.py`](scraper/pipeline.py) — high-level `discover()` and `scrape_urls()` orchestrators.
- [requirements.txt](requirements.txt) — pins `scrapling[ai]>=0.4.7`, `streamlit>=1.40`, `pandas>=2.0`.
- [urls-to-scrape/](urls-to-scrape/) — input files for the CLI. One URL per line; blanks and `#` comments OK.
- [Scrapling-main/](Scrapling-main/) — vendored library, reference only. We install Scrapling from PyPI.
- `output/<domain>/` — generated output, partitioned per domain:
  - `pages/*.md` — one file per scraped URL. Filenames are the URL path with `/` → `__`.
  - `combined.md` — concatenation, with each section prefixed by `# <url>` and `---` separators.
  - `sitemap.txt` — the URL list that drove the run, reusable as CLI input.

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Requires Python 3.10+. No `scrapling install` step needed — we only use the HTTP fetcher, not headless browsers.

## Run

### UI

```sh
streamlit run app.py
```

Opens `http://localhost:8501`. Three sections: Discover (URL + crawl settings) → Sitemap (filterable, multi-selectable URL list) → Results (progress + download).

### CLI

```sh
python scrape.py                            # uses urls-to-scrape/lloyds-saving.txt
python scrape.py path/to/other-urls.txt     # custom URL file
python scrape.py output/www.example.com/sitemap.txt   # re-run from a previous discovery
```

The CLI is sequential with a 1s polite delay between requests (~1.5s/URL wall time). Errors on individual URLs are logged and a placeholder section is written to `combined.md`; the run continues.

## How discovery works

1. `GET {origin}/robots.txt` → parse with `protego` (transitive dep) → collect `Sitemap:` directive URLs.
2. If none, fall back to `GET {origin}/sitemap.xml`.
3. Parse each sitemap as XML. `<sitemapindex>` entries recurse (up to depth 5); `<urlset>` entries yield page URLs.
4. If still no URLs, BFS-crawl from the seed: `Fetcher.get` each page, extract `<a href>`, normalize, filter to same-origin + HTML-looking + robots-allowed, push novel URLs onto the queue with `depth+1`. Stops at `max_pages` (default 2000) or `max_depth` (default 6) or queue-empty.

## Escalating beyond static HTTP

`scraper/fetch.py` uses `Fetcher.get` — fine for server-rendered pages. If a target site returns empty / blocked content, swap in a heavier fetcher:

- **JavaScript-rendered pages** → use `DynamicFetcher.fetch(url)` from [Scrapling-main/scrapling/fetchers/](Scrapling-main/scrapling/fetchers/). Requires `pip install "scrapling[fetchers]"` extras and `scrapling install` to download Playwright browsers.
- **Anti-bot (Cloudflare etc.)** → `StealthyFetcher.fetch(url, solve_cloudflare=True)`. Same install requirements.

See [Scrapling-main/agent-skill/Scrapling-Skill/SKILL.md](Scrapling-main/agent-skill/Scrapling-Skill/SKILL.md) for the official usage doc.

## Key Scrapling internals worth knowing

- [scrapling/core/shell.py:573](Scrapling-main/scrapling/core/shell.py:573) — `Convertor` class. `write_content_to_file(page, "x.md", main_content_only=True)` is what `scraper/fetch.py` calls. It picks the extraction mode from the file extension (`.md` → markdown via markdownify), strips `<script>/<style>/<noscript>/<svg>`, drops hidden + aria-hidden elements + HTML comments, and sanitizes zero-width Unicode characters.
- [scrapling/cli.py:40](Scrapling-main/scrapling/cli.py:40) — the `scrapling extract get URL file.md --ai-targeted` CLI command is essentially the same fetch → `write_content_to_file` flow we use.
- `Fetcher.get(url).body` returns raw response bytes — used in `scraper/fetch.py::fetch_text/fetch_bytes` for non-HTML resources like robots.txt and sitemap.xml.

## Out of scope (future work)

- Gzipped sitemaps (`.xml.gz`).
- Authentication / cookies for protected pages.
- Persisting discovered sitemaps across UI sessions (we write `sitemap.txt` to disk but don't surface a "load previous" picker in the UI).
- Concurrent fetches in the scrape phase (today: sequential with a 1s delay).
