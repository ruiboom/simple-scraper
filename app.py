"""Streamlit UI: discover URLs from a seed, let the user deselect, then scrape.

Run with:  streamlit run app.py
"""

from __future__ import annotations

import pandas as pd
import streamlit as st

from scraper.pipeline import discover, scrape_urls

st.set_page_config(page_title="Site Scraper", page_icon=None, layout="wide")
st.title("Site Scraper")
st.caption(
    "Submit a URL → discover the site's pages (sitemap.xml, falling back to a "
    "BFS crawl) → deselect what you don't want → scrape the rest to Markdown."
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

    # Bulk actions only affect the currently visible (filtered) subset.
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

    # Build the table view from the master selection dict.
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

    # Sync edits from the visible subset back into the master selection dict.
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

    scrape_clicked = scrape_col.button(
        f"Scrape {selected_count} URL(s)",
        type="primary",
        disabled=selected_count == 0,
        use_container_width=True,
    )

    if scrape_clicked:
        selected_urls = [u for u in st.session_state.discovered if st.session_state.selection.get(u)]
        progress_bar = st.progress(0.0, text="Starting...")
        status_box = st.empty()

        def on_scrape(i, total, url, status):
            progress_bar.progress(i / total, text=f"[{i}/{total}] {status}: {url[:90]}")

        with st.spinner(f"Scraping {len(selected_urls)} URL(s)..."):
            try:
                result = scrape_urls(selected_urls, on_progress=on_scrape)
            except Exception as exc:
                st.error(f"Scrape failed: {type(exc).__name__}: {exc}")
                st.stop()

        progress_bar.empty()
        status_box.empty()
        st.session_state.scrape_result = result
        st.rerun()


# ----- 3. Results -----

if st.session_state.scrape_result:
    r = st.session_state.scrape_result
    st.header("3. Results")

    if r.failures == 0:
        st.success(f"Done. {r.successes}/{len(r.urls)} succeeded.")
    else:
        st.warning(f"Done. {r.successes}/{len(r.urls)} succeeded — {r.failures} failed.")

    cl, cr = st.columns(2)
    cl.markdown(f"**Output directory:** `{r.output_dir}/`")
    cr.markdown(f"**Combined file:** `{r.combined_path}`")

    if r.combined_path and r.combined_path.exists():
        st.download_button(
            "Download combined.md",
            data=r.combined_path.read_bytes(),
            file_name=f"{r.output_dir.name}-combined.md",
            mime="text/markdown",
        )

    if r.failed:
        with st.expander(f"{len(r.failed)} failure(s)"):
            for url, err in r.failed:
                st.text(f"{url}\n  {err}")
