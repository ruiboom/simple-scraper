"""Domain → Cleaner resolution. Persists choices to `cleaners.json` at repo root."""

from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path
from typing import Optional

from .base import Cleaner, RegexSpec
from .lloyds import LloydsCleaner
from .regex_cleaner import RegexCleaner

CONFIG_PATH = Path("cleaners.json")

# Shipped defaults — Lloyds maps to its hand-tuned cleaner.
_DEFAULT_CONFIG: dict = {
    "_default_provider": "anthropic",
    "domains": {
        "www.lloydsbank.com": {"type": "lloyds"},
        "lloydsbank.com": {"type": "lloyds"},
    },
}


def load_config(path: Path = CONFIG_PATH) -> dict:
    """Read `cleaners.json`. Returns the shipped defaults if the file is missing."""
    if path.exists():
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError as e:
            raise ValueError(f"{path} is not valid JSON: {e}") from e
    return dict(_DEFAULT_CONFIG)


def save_config(cfg: dict, path: Path = CONFIG_PATH) -> None:
    """Write `cleaners.json` with stable formatting (sorted keys, 2-space indent)."""
    path.write_text(json.dumps(cfg, indent=2, sort_keys=True) + "\n")


def get_cleaner_for(domain: str, *, path: Path = CONFIG_PATH) -> Optional[Cleaner]:
    """Resolve a domain to a Cleaner. Returns None if no cleaner is configured."""
    cfg = load_config(path).get("domains", {}).get(domain)
    if not cfg:
        return None
    kind = cfg.get("type")
    if kind == "none":
        return None
    if kind == "lloyds":
        return LloydsCleaner()
    if kind == "regex":
        spec_dict = cfg.get("spec") or {}
        return RegexCleaner(RegexSpec(**spec_dict))
    raise ValueError(f"Unknown cleaner type for {domain}: {kind!r}")


def set_cleaner(domain: str, entry: dict, *, path: Path = CONFIG_PATH) -> None:
    """Persist a cleaner choice for `domain`. Creates the config file if needed."""
    cfg = load_config(path)
    cfg.setdefault("domains", {})[domain] = entry
    save_config(cfg, path)


def set_regex_spec(domain: str, spec: RegexSpec, *, path: Path = CONFIG_PATH) -> None:
    """Convenience: store a derived RegexSpec for `domain`."""
    set_cleaner(domain, {"type": "regex", "spec": asdict(spec)}, path=path)


def get_default_provider(*, path: Path = CONFIG_PATH) -> str:
    """LLM provider preference from `cleaners.json` (default: anthropic)."""
    return load_config(path).get("_default_provider", "anthropic")
