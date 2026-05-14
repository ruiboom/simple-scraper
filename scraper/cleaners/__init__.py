"""Per-domain cleaners that strip site chrome from scraped Markdown.

Public API:
    from scraper.cleaners.registry import get_cleaner_for, set_cleaner, load_config
    from scraper.cleaners.llm_deriver import derive_for_domain, CleanerDerivationError
    from scraper.cleaners.base import Cleaner, RegexSpec
"""
