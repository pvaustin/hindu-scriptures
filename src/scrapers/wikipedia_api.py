import re
import requests

WIKI_API = "https://en.wikipedia.org/w/api.php"
HEADERS = {"User-Agent": "HinduScripturesGraphBot/1.0 (https://github.com/yourusername/hindu-scriptures-neo4j)"}


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def fetch_category_members(category_title: str, limit: int = 200) -> list[dict]:
    """
    Fetch articles inside a Wikipedia category.
    Example category_title: 'Category:Mahapuranas' or 'Category:Principal_Upanishads'
    """
    members = []
    params = {
        "action": "query",
        "list": "categorymembers",
        "cmtitle": category_title,
        "cmtype": "page",
        "cmlimit": limit,
        "format": "json",
    }

    while True:
        resp = requests.get(WIKI_API, params=params, headers=HEADERS, timeout=20)
        resp.raise_for_status()
        data = resp.json()

        for item in data.get("query", {}).get("categorymembers", []):
            title = item["title"]
            members.append({
                "title": title,
                "url": f"https://en.wikipedia.org/wiki/{title.replace(' ', '_')}",
                "slug": slugify(title),
            })

        if "continue" in data:
            params.update(data["continue"])
        else:
            break

    return members