# Lloyds Bank Savings — Cleaned Knowledge Base

This folder contains a **cleaned, deduplicated, RAG-ready knowledge base**
built from a raw web scrape of Lloyds Bank's public personal-savings
pages.

## Files in this folder

| File | What it is |
| --- | --- |
| `lloyds-savings-knowledge-base.md` | The deliverable — a single, structured Markdown knowledge base for use with a RAG chatbot. **This is the file to feed into the chatbot.** |
| `README.md` | This file — how the knowledge base was built and how to use / refresh it. |
| `combined.md` | Original raw scrape (40 pages concatenated). Kept for traceability and as the source of truth if the cleaned KB needs rebuilding. |
| `pages/` | Original raw scrape, split one file per page (40 files). Source paths in the KB cite filenames in here. |

## What the cleaned KB is

`lloyds-savings-knowledge-base.md` is a single Markdown document
organised under a clear information architecture, with web-navigation
chrome stripped and content deduplicated. It covers:

1. **About this document** — scope, source, freshness, glossary at a glance.
2. **Savings at Lloyds — overview.**
3. **Savings accounts — full catalogue** of nine product pages, each in
   a uniform schema (rate, eligibility, deposits, withdrawals, interest,
   term, how to apply, key terms).
4. **Comparison tables** — master table plus tables for instant-access,
   fixed-rate, children's, Club Lloyds, and joint savings.
5. **Savings concepts & terminology** — AER, gross, tax-free, variable
   vs fixed, Bank of England base rate, per annum, lump sum.
6. **ISAs & tax** — what an ISA is, the annual allowance, top-ups, PSA,
   tax on interest, and the save-or-invest framework.
7. **Safety & regulation** — FSCS protection and the policy for non-UK
   residents.
8. **Planning & decision guides** — the Savings support hub and savings
   tips.
9. **Managing your account** — closing an account, fixed-rate maturity,
   variable-rate renewal.
10. **Features & tools** — Save the Change and the four savings calculators.
11. **Existing-customer information** — base-rate change communications.
12. **Current promotions** — the date-stamped cashback offer.

Three appendices follow: a source-file index (page → KB section
mapping), a list of known duplications in the source, and a list of
coverage gaps.

## How it was built

### Step 1 — Survey the raw scrape

`combined.md` was profiled to confirm size (~30,000 lines, ~116,000
words, ~1.3 MB), structure (40 pages, ~50% web chrome), and content
categories.

### Step 2 — Agree the information architecture

A 12-section outline was proposed and confirmed before any content was
extracted.

### Step 3 — Parallel page extraction

Five concurrent passes were run over the 40 source pages in `pages/`,
each focused on a logical cluster:

- Product pages (9 products).
- Hub / comparison pages (8 pages).
- ISA & tax explainers (5 pages).
- Concept / planning / safety explainers (10 pages).
- Account-management how-tos and tools (8 pages).

Each pass stripped chrome (skip links, mega-menu, login CTAs, footer,
FSCS sidebar, "you might also like" tiles, cashback banners) and
returned structured content in a consistent schema.

### Step 4 — Assembly and deduplication

The cleaned content was reassembled into the 12-section outline. Four
notable deduplications were performed at this stage:

- **FSCS blurb** — repeated on every product page in the source —
  consolidated to a single canonical section (§7.1).
- **AER / gross definitions** — repeated inside every product page's
  "Additional information" expandable — consolidated to §5.1 and §5.2.
- **Tax on interest = Personal Savings Allowance** — two URLs serve the
  same article — consolidated to §6.4.
- **"Savings support" hub** — four URLs serve the same landing page —
  consolidated to §8.1 (with the existing-customer view noted in §11.1).

### Step 5 — Verification

The final document was reviewed against the source-file inventory to
ensure every scraped page maps to at least one knowledge-base section
(see Appendix A of the KB). Specific figures (rates, dates, allowances,
balance limits) were preserved verbatim from the source.

## Refresh strategy

The Lloyds website changes over time. The knowledge base should be
rebuilt when any of these happen:

- **Bank of England base rate moves** (Lloyds typically reviews
  variable rates afterwards).
- **The cashback promotion in §12 expires** (current window closes
  30 September 2026).
- **A new UK tax year starts** (April) — the ISA allowance may change.
- **Lloyds launches or withdraws a product**.

To refresh:

1. Re-scrape `www.lloydsbank.com/savings/...` into `pages/` and
   regenerate `combined.md`.
2. Re-run the extraction passes (steps 3–4 above).
3. Update §12 (promotions) and §5.5 / §11.2 (base rate) first, since
   they are the most date-sensitive.
4. Update the build date and scrape window in Appendix D.

## Coverage gaps to be aware of

The scrape covers all 40 pages it was given, but a few referenced items
do **not** have their own pages in the source and therefore appear only
via cross-reference or comparison tables:

- Individual Cash ISA product pages (Cash ISA Saver, Club Lloyds
  Advantage ISA Saver, 1 / 2-Year Fixed Rate Cash ISA, Instant Cash
  ISA, Junior Cash ISA) and Smart Start.
- Per-account old-rate → new-rate tables following base-rate changes
  (these live in Lloyds' separate rates and charges PDFs).
- Investment products (share dealing, Ready-Made Investments) —
  explicitly out of scope.
- Help to Buy ISA detail — referenced only.
- The "Guide to inflation" article — referenced only.

These are listed in Appendix C of the KB. If full coverage is needed,
scrape those URLs and integrate using the same five-step process above.

## Notes on RAG behaviour

A few document-design choices worth knowing when wiring this into a
retrieval pipeline:

- **Headings are stable chunk boundaries.** Each numbered subsection
  (e.g. §3.4 Club Lloyds Advantage Saver) is intended to be a
  self-contained retrieval chunk. Most sections begin with a one-line
  summary the embedder can hook onto.
- **Specific figures are preserved verbatim.** Rates, allowances, dates,
  balance limits, penalty terms, and phone numbers are quoted directly
  from the source. The chatbot can be instructed to lean on the cited
  numbers and to verify any contested figure against the Lloyds website.
- **Time-sensitive items are explicitly stamped.** §5.5, §6.2, §11.2,
  and §12 all carry "as of" dates. §12 is the most volatile and is
  isolated at the end of the document for easy filtering.
- **Cross-references use section numbers** (e.g. _see §5.1_) rather
  than Markdown anchors, so they survive chunking.
- **Product schema is identical across §3.1–§3.9.** A RAG can rely on
  the same field labels (Headline rate, Eligibility, Balance limits,
  Deposits, Withdrawals, Interest, Term, How to apply, Key terms &
  notes, Source) in every product entry.
