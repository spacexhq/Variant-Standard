import os

# Default URLs (can be overridden by env vars)
DEFAULT_GH_PAGES_URL = "https://conoro.github.io/tiktok-rss-flat/"
DEFAULT_GH_RAW_URL = "https://raw.githubusercontent.com/conoro/tiktok-rss-flat/main/"

def get_ms_token():
    """Retrieve MS_TOKEN from environment variables."""
    return os.environ.get("MS_TOKEN", None)

def get_gh_pages_url():
    """Retrieve GitHub Pages URL from environment or defaults."""
    return os.environ.get("GH_PAGES_URL", DEFAULT_GH_PAGES_URL)

def get_gh_raw_url():
    """Retrieve GitHub Raw URL from environment or defaults."""
    return os.environ.get("GH_RAW_URL", DEFAULT_GH_RAW_URL)
