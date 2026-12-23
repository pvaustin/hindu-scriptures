import re
import time
import requests
from bs4 import BeautifulSoup

BASE_URL = "https://www.wisdomlib.org"
HEADERS = {
    "User-Agent": "HinduScripturesGraphBot/1.0 (https://github.com/pvaustin/hindu-scriptures)"
}

# Maps your existing Neo4j node IDs to their Wisdom Library index pages
WISDOMLIB_BOOKS = [
    ("smriti:itihasa:mahabharata", f"{BASE_URL}/hinduism/book/the-mahabharata-mohan"),
    ("smriti:itihasa:ramayana", f"{BASE_URL}/hinduism/book/the-ramayana-of-valmiki"),
    ("smriti:itihasa:mahabharata:gita", f"{BASE_URL}/hinduism/book/shrimad-bhagavad-gita"),
    ("smriti:purana:mahapurana:bhagavata", f"{BASE_URL}/hinduism/book/the-bhagavata-purana"),
    ("smriti:purana:mahapurana:vishnu", f"{BASE_URL}/hinduism/book/vishnu-purana-wilson"),
]


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def fetch_book_sections(book_url: str, max_items: int = 500) -> list[dict]:
    """
    Fetch top-level sections/chapters/parvas from a Wisdom Library book index page.
    """
    resp = requests.get(book_url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")

    sections = []
    seen_slugs = set()

    # Wisdom Library lists book TOC links inside content lists / #scontent
    container = soup.select_one("#scontent") or soup.select_one("main") or soup
    book_path = book_url.replace(BASE_URL, "").rstrip("/")

    for a in container.find_all("a", href=True):
        href = a["href"].split("#")[0].rstrip("/")
        # Keep only direct child pages under this book URL
        if not href.startswith(book_path + "/"):
            continue
        if href == book_path:
            continue

        title = a.get_text(" ", strip=True)
        if not title or len(title) < 2 or len(title) > 120:
            continue

        # Keep only the 18 chapters for the Bhagavad Gita (skip front matter & verses)
        if "shrimad-bhagavad-gita" in book_url:
            if not re.match(r"^Chapter\s+\d+", title, re.IGNORECASE):
                continue

        slug = slugify(title)
        if not slug or slug in seen_slugs:
            continue
        seen_slugs.add(slug)

        full_url = href if href.startswith("http") else f"{BASE_URL}{href}"
        sections.append(
            {
                "title": title,
                "slug": slug,
                "url": full_url,
                "source": "WisdomLib",
            }
        )
        if len(sections) >= max_items:
            break

    return sections

def fetch_all_wisdomlib_sections(delay_seconds: float = 1.0) -> list[dict]:
    """Fetch section hierarchies for all configured books politely."""
    all_items = []
    for parent_id, book_url in WISDOMLIB_BOOKS:
        try:
            sections = fetch_book_sections(book_url)
            print(f"WisdomLib: {len(sections)} sections found for {parent_id}")
            for sec in sections:
                sec["parent_id"] = parent_id
                all_items.append(sec)
        except Exception as exc:
            print(f"WisdomLib warning for {book_url}: {exc}")
        time.sleep(delay_seconds)
    return all_items