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
  - [`cleaners/`](scraper/cleaners/) — per-domain content cleaners (see "Cleaning" below).
- [tests/](tests/) — pytest suite for the cleaners. Run with `pytest tests/`.
- [cleaners.json](cleaners.json) — per-domain cleaner config. Ships with `lloydsbank.com → lloyds`. The Streamlit UI writes derived regex specs back to this file.
- [.env.example](.env.example) — template for `.env` (gitignored). `ANTHROPIC_API_KEY` lives here.
- [requirements.txt](requirements.txt) — pins `scrapling[ai]>=0.4.7`, `streamlit>=1.40`, `pandas>=2.0`, `anthropic>=0.40`, `ollama>=0.4`, `python-dotenv>=1.0`, `pytest>=8.0`.
- [urls-to-scrape/](urls-to-scrape/) — input files for the CLI. One URL per line; blanks and `#` comments OK.
- [Scrapling-main/](Scrapling-main/) — vendored library, reference only. We install Scrapling from PyPI.
- `output/<domain>/` — generated output, partitioned per domain:
  - `pages/*.md` — one file per scraped URL (raw, full Markdown). Filenames are the URL path with `/` → `__`.
  - `cleaned/*.md` — cleaner output, only present when a cleaner is configured for the domain and produced non-empty output.
  - `combined.md` — concatenation of `pages/`, with each section prefixed by `# <url>` and `---` separators.
  - `cleaned_combined.md` — concatenation of `cleaned/`, same shape.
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

## Cleaning

Each fetched page lands at `output/<domain>/pages/<slug>.md` as raw Markdown — full of nav menus and footer chrome. If a cleaner is configured for the domain (in [cleaners.json](cleaners.json)), the pipeline also writes a chrome-stripped twin to `output/<domain>/cleaned/<slug>.md` and builds `cleaned_combined.md` alongside it.

**Architecture:**

- [`scraper/cleaners/lloyds.py`](scraper/cleaners/lloyds.py) — hand-tuned regex cleaner for `lloydsbank.com` (port of the original `output/cleaner/clean_page.py`). Anchors on the first H1 setext underline (`^=+$`) for the title and the literal string `expandable section` for the footer cut. ~78% size reduction on the Lloyds savings corpus.
- [`scraper/cleaners/regex_cleaner.py`](scraper/cleaners/regex_cleaner.py) — generic `RegexCleaner(spec)` driven by a `RegexSpec(start_pattern, end_pattern, title_offset)`. Same shape as Lloyds, configurable per-domain.
- [`scraper/cleaners/llm_deriver.py`](scraper/cleaners/llm_deriver.py) — for new domains, asks an LLM to infer a `RegexSpec` from 3–5 sample raw pages. Validates by running the spec back over the samples; requires ≥80% to produce non-empty output.
- [`scraper/cleaners/llm_client.py`](scraper/cleaners/llm_client.py) — provider abstraction. `anthropic` (`claude-sonnet-4-6` by default; reads `ANTHROPIC_API_KEY` from env / `.env`) and `ollama` (defaults to `llama3.2` at `http://localhost:11434`).
- [`scraper/cleaners/registry.py`](scraper/cleaners/registry.py) — resolves a domain to a `Cleaner` via `cleaners.json`. Provides `get_cleaner_for(domain)`, `set_regex_spec(domain, spec)`.

**Adding a cleaner for a new domain:**

1. Run a scrape on the domain via the CLI or UI. Pages land at `output/<domain>/pages/`.
2. In the Streamlit UI's **Cleaner** panel, pick a provider (Anthropic / Ollama), optionally override the model, click **Derive cleaner**. The LLM samples the raw pages and writes a regex spec back to `cleaners.json`.
3. Click **Re-clean all existing pages** to apply the new cleaner to the already-scraped pages without re-fetching. Future scrapes apply the cleaner automatically.

You can also hand-edit `cleaners.json`:

```json
{
  "_default_provider": "anthropic",
  "domains": {
    "lloydsbank.com": {"type": "lloyds"},
    "example.com": {
      "type": "regex",
      "spec": {
        "start_pattern": "^# ",
        "end_pattern": "^Related articles$",
        "title_offset": 0,
        "strip_trailing_blank": true
      }
    },
    "noisy-site.example": {"type": "none"}
  }
}
```

`{"type": "none"}` disables cleaning for that domain explicitly.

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
- Per-page LLM cleaning fallback when rule derivation can't find shared markers.
- Auto-derive cleaners on first encounter of a new domain (currently explicit user action).
- Cleaner-spec versioning / migrations as the schema evolves.
