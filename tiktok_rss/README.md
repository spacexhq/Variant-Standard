# TikTok RSS Generator

A simple tool to generate RSS feeds for TikTok users.

## Features

- Fetches latest videos from a TikTok user.
- Generates a valid RSS 2.0 feed.
- (Optional) Generates screenshots of video covers.

## Installation

1. Clone or download the project.
2. Install the package and dependencies:

```bash
pip install .
python -m playwright install
```

3. Set your TikTok authentication token (MS_TOKEN):

```bash
export MS_TOKEN='your_ms_token_here'
```

You can get an MS_TOKEN from TikTok by inspecting browser cookies when logged into TikTok.
Alternatively, copy `.env.example` to `.env` and fill in your credentials.

## Usage

### CLI

Generate an RSS feed for a single user:

```bash
tiktok-rss username
```

This will generate `rss/username.xml`.

### Python Library

```python
import asyncio
from tiktok_rss.main import generate_user_feed

async def main():
    await generate_user_feed("username")

if __name__ == "__main__":
    asyncio.run(main())
```

## Structure

- `src/tiktok_rss/`: Source code
  - `fetcher.py`: TikTok API interaction
  - `rss_builder.py`: RSS feed generation
  - `config.py`: Configuration and constants
- `tests/`: Basic tests

## Environment Variables

Copy `.env.example` to `.env` (optional):

- `MS_TOKEN`: TikTok ms_token for authentication (if required).
- `GH_PAGES_URL`: Base URL for GitHub Pages (for RSS links).
- `GH_RAW_URL`: Base URL for raw GitHub content (for images).
