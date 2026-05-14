"""Streamlit UI: discover URLs from a seed, let the user deselect, then scrape.

Run with:  streamlit run app.py
"""

from __future__ import annotations

import os
from dataclasses import asdict
from pathlib import Path
from urllib.parse import urlparse

import pandas as pd
import streamlit as st
from dotenv import load_dotenv

# Pick up ANTHROPIC_API_KEY (and optional OLLAMA_HOST) from .env if present.
load_dotenv()

from scraper.cleaners.llm_deriver import CleanerDerivationError, derive_for_domain
from scraper.cleaners.registry import (
    get_cleaner_for,
    get_default_provider,
    load_config,
    set_regex_spec,
)
from scraper.pipeline import discover, scrape_urls

st.set_page_config(page_title="Site Scraper", page_icon=None, layout="wide")
st.title("Site Scraper")
st.caption(
    "Submit a URL → discover the site's pages (sitemap.xml, falling back to a "
    "BFS crawl) → deselect what you don't want → scrape the rest to Markdown. "
    "Per-domain cleaners strip site chrome from each page automatically."
)


# ----- Session state init -----

def _init_state() -> None:
    defaults = {
        "discovered": None,        # list[str] | None
        "discover_method": None,   # "sitemap" | "crawl" | None
        "selection": {},           # dict[url, bool]
        "filter_text": "",
        "scrape_result": None,     # ScrapeResult | None
        "last_seed": "",
    }
    for k, v in defaults.items():
        st.session_state.setdefault(k, v)


_init_state()


def _domain_for(url: str) -> str:
    return urlparse(url).netloc


# ----- 1. Discover -----

st.header("1. Discover URLs")

col_url, col_btn = st.columns([4, 1])
seed_url = col_url.text_input(
    "Seed URL",
    value=st.session_state.last_seed,
    placeholder="https://example.com",
    label_visibility="collapsed",
)
discover_clicked = col_btn.button("Discover", type="primary", disabled=not seed_url, use_container_width=True)

with st.expander("Crawl settings (used only if no sitemap is found)"):
    c1, c2, c3 = st.columns(3)
    max_pages = c1.number_input("Max pages", min_value=1, max_value=100_000, value=2000, step=100)
    max_depth = c2.number_input("Max depth", min_value=1, max_value=20, value=6, step=1)
    concurrency = c3.number_input("Concurrent requests", min_value=1, max_value=32, value=8, step=1)
    obey_robots = st.checkbox("Obey robots.txt", value=True)

if discover_clicked:
    st.session_state.last_seed = seed_url
    st.session_state.scrape_result = None
    st.session_state.filter_text = ""

    status_box = st.empty()

    def progress(kind, *args):
        if kind == "status":
            status_box.info(args[0])
        elif kind == "count":
            count, total, latest = args
            status_box.info(f"Crawling: {count} URL(s) discovered (latest: {latest[:90]})")

    with st.spinner("Discovering..."):
        try:
            result = discover(
                seed_url.strip(),
                max_pages=int(max_pages),
                max_depth=int(max_depth),
                concurrency=int(concurrency),
                obey_robots=obey_robots,
                on_progress=progress,
            )
        except Exception as exc:
            st.error(f"Discovery failed: {type(exc).__name__}: {exc}")
            st.stop()

    st.session_state.discovered = result.urls
    st.session_state.discover_method = result.method
    # Default: everything selected.
    st.session_state.selection = {u: True for u in result.urls}
    status_box.empty()
    st.rerun()


# ----- 2. Selection -----

if st.session_state.discovered:
    n_total = len(st.session_state.discovered)
    method = st.session_state.discover_method
    domain = _domain_for(st.session_state.discovered[0])
    st.header(f"2. Sitemap — {n_total} URLs (via {method})")

    # Filter + bulk-select controls
    cf, cs, cd = st.columns([4, 1, 1])
    filter_text = cf.text_input(
        "Filter",
        value=st.session_state.filter_text,
        placeholder="substring match (case-insensitive)",
        label_visibility="collapsed",
        key="filter_input",
    )
    if filter_text != st.session_state.filter_text:
        st.session_state.filter_text = filter_text

    select_all = cs.button("Select all", use_container_width=True)
    deselect_all = cd.button("Deselect all", use_container_width=True)

    needle = st.session_state.filter_text.lower().strip()
    visible_urls = [u for u in st.session_state.discovered if not needle or needle in u.lower()]

    if select_all:
        for u in visible_urls:
            st.session_state.selection[u] = True
        st.rerun()
    if deselect_all:
        for u in visible_urls:
            st.session_state.selection[u] = False
        st.rerun()

    df = pd.DataFrame(
        [{"include": st.session_state.selection.get(u, True), "url": u} for u in visible_urls]
    )

    edited = st.data_editor(
        df,
        column_config={
            "include": st.column_config.CheckboxColumn("Include", default=True, width="small"),
            "url": st.column_config.TextColumn("URL", disabled=True, width="large"),
        },
        hide_index=True,
        use_container_width=True,
        height=min(600, 60 + 35 * max(1, len(df))),
        key=f"editor_{needle}",
    )

    for _, row in edited.iterrows():
        st.session_state.selection[row["url"]] = bool(row["include"])

    selected_count = sum(1 for v in st.session_state.selection.values() if v)
    visible_selected = sum(1 for u in visible_urls if st.session_state.selection.get(u))

    info_col, scrape_col = st.columns([3, 1])
    if needle:
        info_col.markdown(
            f"**{visible_selected} of {len(visible_urls)} visible selected** "
            f"(filter: `{needle}`) · **{selected_count} of {n_total} total selected**"
        )
    else:
        info_col.markdown(f"**{selected_count} of {n_total} selected**")

    # Show which cleaner will be applied during the scrape.
    cleaner_cfg = load_config().get("domains", {}).get(domain)
    if cleaner_cfg:
        info_col.caption(
            f"Cleaner for `{domain}`: **{cleaner_cfg['type']}** — cleaned twins will be written automatically."
        )
    else:
        info_col.caption(
            f"No cleaner configured for `{domain}`. Pages will be saved raw only — "
            f"derive a cleaner with an LLM in section 3 (after a first scrape)."
        )

    scrape_clicked = scrape_col.button(
        f"Scrape {selected_count} URL(s)",
        type="primary",
        disabled=selected_count == 0,
        use_container_width=True,
    )

    if scrape_clicked:
        selected_urls = [u for u in st.session_state.discovered if st.session_state.selection.get(u)]
        progress_bar = st.progress(0.0, text="Starting...")

        def on_scrape(i, total, url, status):
            progress_bar.progress(i / total, text=f"[{i}/{total}] {status}: {url[:90]}")

        with st.spinner(f"Scraping {len(selected_urls)} URL(s)..."):
            try:
                result = scrape_urls(selected_urls, on_progress=on_scrape)
            except Exception as exc:
                st.error(f"Scrape failed: {type(exc).__name__}: {exc}")
                st.stop()

        progress_bar.empty()
        st.session_state.scrape_result = result
        st.rerun()


# ----- 3. Cleaner -----

if st.session_state.discovered:
    domain = _domain_for(st.session_state.discovered[0])
    st.header(f"3. Cleaner — `{domain}`")

    cfg = load_config().get("domains", {}).get(domain)
    pages_dir = Path("output") / domain / "pages"
    sample_pool = sorted(pages_dir.glob("*.md")) if pages_dir.exists() else []

    cleaner_col, action_col = st.columns([3, 2])

    if cfg:
        cleaner_col.success(f"Configured: **{cfg['type']}**")
        if cfg["type"] == "regex":
            with cleaner_col.expander("Regex spec"):
                st.json(cfg.get("spec", {}))
    else:
        cleaner_col.warning("No cleaner configured — scraped pages won't get a cleaned twin.")

    with action_col:
        provider = st.selectbox(
            "LLM provider",
            options=["anthropic", "ollama"],
            index=0 if get_default_provider() == "anthropic" else 1,
            key="llm_provider_select",
        )
        model_override = st.text_input(
            "Model (optional)",
            placeholder="claude-sonnet-4-6 or llama3.2",
            key="llm_model_override",
        )
        n_samples = st.number_input(
            "Sample pages",
            min_value=2,
            max_value=10,
            value=min(5, max(2, len(sample_pool))) if sample_pool else 5,
            step=1,
            key="llm_sample_count",
            help="Number of raw pages from output/<domain>/pages/ to send to the LLM.",
        )

        derive_label = "Re-derive cleaner" if cfg else "Derive cleaner"
        derive_clicked = st.button(
            derive_label,
            disabled=len(sample_pool) < 2,
            use_container_width=True,
            key="derive_btn",
        )
        if len(sample_pool) < 2:
            st.caption(
                f"Need ≥2 raw pages in `{pages_dir}/` to derive. Run a scrape first."
            )

        # Pre-flight check: missing API key for Anthropic.
        if provider == "anthropic" and not os.environ.get("ANTHROPIC_API_KEY"):
            st.warning(
                "Anthropic selected but `ANTHROPIC_API_KEY` is not set. "
                "Copy `.env.example` to `.env` and add your key."
            )

        if derive_clicked:
            samples = sample_pool[: int(n_samples)]
            with st.spinner(f"Deriving cleaner via {provider}..."):
                try:
                    spec = derive_for_domain(
                        domain,
                        samples,
                        provider=provider,
                        model=model_override.strip() or None,
                    )
                    set_regex_spec(domain, spec)
                    st.success(f"Cleaner saved to cleaners.json for `{domain}`.")
                    st.rerun()
                except CleanerDerivationError as e:
                    st.error(f"Derivation failed: {e}")

        # Re-clean button — applies the configured cleaner to every existing raw page.
        if cfg and sample_pool:
            reclean_clicked = st.button(
                f"Re-clean all {len(sample_pool)} existing pages",
                use_container_width=True,
                key="reclean_btn",
            )
            if reclean_clicked:
                cleaner = get_cleaner_for(domain)
                cleaned_dir = Path("output") / domain / "cleaned"
                cleaned_dir.mkdir(parents=True, exist_ok=True)
                cleaned_combined = Path("output") / domain / "cleaned_combined.md"
                ok, skip = 0, 0
                chunks: list[str] = []
                with st.spinner(f"Re-cleaning {len(sample_pool)} pages..."):
                    for p in sample_pool:
                        text = cleaner.clean(p.read_text())  # type: ignore[union-attr]
                        if text:
                            (cleaned_dir / p.name).write_text(text)
                            chunks.append(f"# {p.name}\n\n{text}\n")
                            ok += 1
                        else:
                            skip += 1
                    if chunks:
                        cleaned_combined.write_text("\n---\n\n".join(chunks))
                if skip:
                    st.warning(f"Re-cleaned {ok} pages — {skip} produced no content (cleaner didn't match).")
                else:
                    st.success(f"Re-cleaned {ok} pages → `{cleaned_dir}/`")


# ----- 4. Results -----

if st.session_state.scrape_result:
    r = st.session_state.scrape_result
    st.header("4. Results")

    if r.failures == 0:
        st.success(f"Done. {r.successes}/{len(r.urls)} succeeded.")
    else:
        st.warning(f"Done. {r.successes}/{len(r.urls)} succeeded — {r.failures} failed.")

    cl, cr = st.columns(2)
    cl.markdown(f"**Output directory:** `{r.output_dir}/`")
    cr.markdown(f"**Combined file:** `{r.combined_path}`")

    if r.cleaner_used:
        st.info(
            f"Cleaner `{r.cleaner_used}` produced **{r.cleaned_count}/{len(r.urls)}** cleaned pages"
            + (f" — {len(r.cleaning_skipped)} skipped (no match)." if r.cleaning_skipped else ".")
        )
    elif r.needs_derivation:
        st.warning(
            "No cleaner was configured for this domain — only raw pages were written. "
            "Derive one in section 3 above, then click *Re-clean all existing pages*."
        )

    dl1, dl2 = st.columns(2)
    if r.combined_path and r.combined_path.exists():
        dl1.download_button(
            "Download combined.md (raw)",
            data=r.combined_path.read_bytes(),
            file_name=f"{r.output_dir.name}-combined.md",
            mime="text/markdown",
            use_container_width=True,
        )
    if r.cleaned_combined_path and r.cleaned_combined_path.exists():
        dl2.download_button(
            "Download cleaned_combined.md",
            data=r.cleaned_combined_path.read_bytes(),
            file_name=f"{r.output_dir.name}-cleaned.md",
            mime="text/markdown",
            use_container_width=True,
        )

    if r.failed:
        with st.expander(f"{len(r.failed)} fetch failure(s)"):
            for url, err in r.failed:
                st.text(f"{url}\n  {err}")

    if r.cleaning_skipped:
        with st.expander(f"{len(r.cleaning_skipped)} cleaning skip(s)"):
            for entry in r.cleaning_skipped:
                st.text(entry)
