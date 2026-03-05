# robots

Polite HTTP scraping utilities for news articles.

## Structure

```
fetch.py          # Core fetch library
robots.py         # robots.txt checker
scripts/
  convert.py      # Parse RTF-style document dumps → JSON
  date_convert.py # Date string → ISO 8601 helper (used by convert.py)
  match.py        # Merge batch classifications → output CSV
```

## Usage

```python
from fetch import fetch_html_with_respect

soup = fetch_html_with_respect(url="/some/article/path", base_url="https://tucson.com")
```

`fetch_html_with_respect` handles randomised delays (1–5s), exponential backoff on failure, and 429 rate-limit handling. Returns a `BeautifulSoup` object.

`robots.py` exposes `check_robots_txt(url)` to verify crawling is permitted before fetching.

## Scripts

Run from the repo root:

```bash
python scripts/convert.py   # SanDiego4.txt → san_diego_2.json
python scripts/match.py     # out/batch_*.json + article_content.json → output.csv
```

## Stack

Python 3.11+, `requests`, `beautifulsoup4`, `pandas`, managed with `uv`.
