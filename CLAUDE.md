# simple-scraper

Tiny terminal tool that reads a list of URLs and saves the page content to clean Markdown — one file per URL plus a single concatenated `combined.md`. Built on top of the vendored [Scrapling](Scrapling-main/) library, using its `Fetcher` (curl_cffi HTTP) and `Convertor` (HTML → Markdown with AI-targeted boilerplate stripping).

## Layout

- [scrape.py](scrape.py) — the script. ~70 lines, sync.
- [requirements.txt](requirements.txt) — pins `scrapling[ai]>=0.4.7`.
- [urls-to-scrape/](urls-to-scrape/) — input. One URL per line, no header. Currently [lloyds-saving.txt](urls-to-scrape/lloyds-saving.txt) (40 Lloyds Bank savings pages).
- [Scrapling-main/](Scrapling-main/) — vendored library, reference only. We install Scrapling from PyPI, not from this folder.
- `output/pages/` — generated per-URL `.md` files. Filenames derived from URL path, with `/` → `__` to avoid collisions (two URLs end in `base-rate.html`).
- `output/combined.md` — generated concatenation, with each section prefixed by `# <url>` and `---` separators.

## Setup

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Requires Python 3.10+. No `scrapling install` step needed — we only use the HTTP fetcher, not headless browsers.

## Run

```sh
python scrape.py                            # uses urls-to-scrape/lloyds-saving.txt
python scrape.py path/to/other-urls.txt     # custom URL file
```

40 URLs × ~1s request + 1s polite delay ≈ 60–90s wall time. Errors on individual URLs are logged and a placeholder section is written to `combined.md`; the run continues.

## Escalating beyond static HTTP

`scrape.py` uses `Fetcher.get` — fine for server-rendered pages like the Lloyds set. If a target site returns empty / blocked content:

- **JavaScript-rendered pages** → swap `Fetcher` for `DynamicFetcher` from [Scrapling-main/scrapling/fetchers/](Scrapling-main/scrapling/fetchers/) and call `DynamicFetcher.fetch(url)`. Requires `pip install "scrapling[fetchers]"` extras and `scrapling install` to download Playwright browsers.
- **Anti-bot (Cloudflare etc.)** → use `StealthyFetcher.fetch(url, solve_cloudflare=True)`. Same install requirements.

See [Scrapling-main/agent-skill/Scrapling-Skill/SKILL.md](Scrapling-main/agent-skill/Scrapling-Skill/SKILL.md) for the official usage doc.

## Key Scrapling internals worth knowing

- [scrapling/core/shell.py:573](Scrapling-main/scrapling/core/shell.py:573) — `Convertor` class. `write_content_to_file(page, "x.md", main_content_only=True)` is what we call. It picks the extraction mode from the file extension (`.md` → markdown via markdownify, `.html` → raw HTML, `.txt` → text). `main_content_only=True` extracts `<body>`, strips `<script>/<style>/<noscript>/<svg>`, drops hidden + aria-hidden elements + HTML comments, and sanitizes zero-width Unicode characters.
- [scrapling/cli.py:40](Scrapling-main/scrapling/cli.py:40) — the `scrapling extract get URL file.md --ai-targeted` CLI command is essentially the same fetch → `write_content_to_file` flow we use in Python.
