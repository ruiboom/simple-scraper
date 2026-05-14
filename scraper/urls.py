"""URL helpers: normalization, same-origin check, filename derivation, etc."""

from __future__ import annotations

from pathlib import Path
from urllib.parse import urldefrag, urljoin, urlparse

# Extensions we never want to fetch as "pages" — binary or non-HTML resources.
NON_HTML_EXTS = frozenset({
    ".pdf", ".jpg", ".jpeg", ".png", ".gif", ".svg", ".ico", ".webp", ".bmp",
    ".zip", ".tar", ".gz", ".tgz", ".rar", ".7z",
    ".mp3", ".mp4", ".webm", ".mov", ".avi", ".wav", ".ogg",
    ".css", ".js", ".map",
    ".woff", ".woff2", ".ttf", ".eot", ".otf",
    ".json", ".xml", ".rss", ".atom",
    ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".csv", ".tsv",
    ".dmg", ".exe", ".pkg", ".deb", ".rpm",
})

# Schemes we'll consider crawlable.
HTTP_SCHEMES = frozenset({"http", "https"})


def normalize_url(url: str, base: str | None = None) -> str:
    """Resolve relative URLs against base, strip fragments, drop trailing slash on non-root paths."""
    if base:
        url = urljoin(base, url)
    url, _ = urldefrag(url)
    # Tidy: trailing slash on non-root path is the same page as without — pick one form.
    parsed = urlparse(url)
    if parsed.path.endswith("/") and parsed.path != "/":
        url = url.rstrip("/")
    return url


def same_origin(url: str, host: str) -> bool:
    """True if `url`'s netloc matches `host` exactly (scheme-agnostic)."""
    return urlparse(url).netloc == host


def looks_like_html(url: str) -> bool:
    """Cheap heuristic: extensions we know aren't HTML are skipped; everything else gets a chance."""
    parsed = urlparse(url)
    if parsed.scheme not in HTTP_SCHEMES:
        return False
    ext = Path(parsed.path).suffix.lower()
    return ext not in NON_HTML_EXTS


def url_to_filename(url: str) -> str:
    """Convert URL path to a filesystem-safe `.md` filename.

    Examples:
        https://x.com/                              -> index.md
        https://x.com/savings.html                  -> savings.md
        https://x.com/savings/help/base-rate.html   -> savings__help__base-rate.md
        https://x.com/savings/help/base-rate        -> savings__help__base-rate.md
    """
    path = urlparse(url).path.strip("/")
    if path.endswith(".html"):
        path = path[:-5]
    if not path:
        path = "index"
    return path.replace("/", "__") + ".md"


def domain_dir(url: str) -> str:
    """Folder name for per-domain output, e.g. www.lloydsbank.com."""
    return urlparse(url).netloc


def origin(url: str) -> str:
    """`scheme://host` for the given URL."""
    parsed = urlparse(url)
    return f"{parsed.scheme}://{parsed.netloc}"


def load_url_file(path: Path) -> list[str]:
    """Read a text file with one URL per line. Blank lines and `#` comments are ignored."""
    out: list[str] = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        out.append(line)
    return out
