import time
import unicodedata
import requests
from config import NEO4J_DATABASE

WIKI_API = "https://en.wikipedia.org/w/api.php"
WIKIDATA_API = "https://www.wikidata.org/w/api.php"
HEADERS = {
    "User-Agent": "HinduScripturesGraphBot/1.0 (https://github.com/pvaustin/hindu-scriptures)"
}


def strip_diacritics(text: str) -> str:
    """Convert IAST/diacritic titles (e.g., Bṛhadāraṇyaka) to plain ASCII for better search matching."""
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c))


def search_wikipedia_title(query: str) -> str | None:
    """Find the closest matching English Wikipedia page title for a scripture."""
    params = {
        "action": "query",
        "list": "search",
        "srsearch": query,
        "srlimit": 1,
        "format": "json",
    }
    resp = requests.get(WIKI_API, params=params, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    results = resp.json().get("query", {}).get("search", [])
    if not results:
        return None
    return results[0]["title"]


def fetch_wikipedia_metadata(page_title: str) -> dict | None:
    """Fetch summary extract, canonical URL, and Wikidata ID for a Wikipedia page."""
    params = {
        "action": "query",
        "titles": page_title,
        "prop": "extracts|info|pageprops",
        "exintro": True,
        "explaintext": True,
        "exsentences": 3,
        "inprop": "url",
        "redirects": 1,
        "format": "json",
    }
    resp = requests.get(WIKI_API, params=params, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    pages = resp.json().get("query", {}).get("pages", {})
    if not pages:
        return None

    page = next(iter(pages.values()))
    if "missing" in page:
        return None

    extract = (page.get("extract") or "").strip()
    if not extract:
        return None

    props = {
        "summary": extract,
        "wikipedia_title": page.get("title"),
        "wikipedia_url": page.get("fullurl"),
        "wiki_enriched": True,
    }
    wikidata_id = (page.get("pageprops") or {}).get("wikibase_item")
    if wikidata_id:
        props["wikidata_id"] = wikidata_id

    return props


def fetch_wikidata_aliases(wikidata_id: str) -> dict:
    """Pull English aliases and short description from Wikidata."""
    params = {
        "action": "wbgetentities",
        "ids": wikidata_id,
        "props": "descriptions|aliases",
        "languages": "en",
        "format": "json",
    }
    resp = requests.get(WIKIDATA_API, params=params, headers=HEADERS, timeout=20)
    resp.raise_for_status()
    entity = resp.json().get("entities", {}).get(wikidata_id, {})

    out = {}
    desc = (entity.get("descriptions", {}).get("en") or {}).get("value")
    if desc:
        out["short_description"] = desc

    aliases = [a["value"] for a in entity.get("aliases", {}).get("en", []) if a.get("value")]
    if aliases:
        out["alternate_names"] = aliases[:10]

    return out


def enrich_texts_from_wikipedia(graph, limit: int = 100, delay_seconds: float = 0.5):
    """
    Query Neo4j for :Text nodes lacking a summary, fetch metadata from Wikipedia/Wikidata,
    and merge the new properties directly onto the existing node.
    """
    query = """
    MATCH (n:Text)
    WHERE n.summary IS NULL AND coalesce(n.wiki_enriched, false) = false
    RETURN n.id AS id, n.name AS name
    LIMIT $limit
    """
    with graph.driver.session(database=NEO4J_DATABASE) as session:
        rows = list(session.run(query, limit=limit))

    print(f"Found {len(rows)} unenriched :Text nodes (limit={limit}).")
    enriched_count = 0

    for idx, row in enumerate(rows, start=1):
        node_id = row["id"]
        name = row["name"]
        ascii_name = strip_diacritics(name)

        try:
            wiki_title = search_wikipedia_title(ascii_name)
            if not wiki_title:
                print(f"[{idx}/{len(rows)}] No Wikipedia match for: {name}")
                _mark_attempted(graph, node_id)
                continue

            meta = fetch_wikipedia_metadata(wiki_title)
            if not meta:
                print(f"[{idx}/{len(rows)}] Empty metadata for: {name} -> {wiki_title}")
                _mark_attempted(graph, node_id)
                continue

            if meta.get("wikidata_id"):
                wd_meta = fetch_wikidata_aliases(meta["wikidata_id"])
                meta.update(wd_meta)

            update_query = """
            MATCH (n:ScriptureNode {id: $id})
            SET n += $props
            """
            with graph.driver.session(database=NEO4J_DATABASE) as session:
                session.run(update_query, id=node_id, props=meta)

            enriched_count += 1
            print(f"[{idx}/{len(rows)}] Enriched: {name} -> {meta['wikipedia_title']}")
        except Exception as exc:
            print(f"[{idx}/{len(rows)}] Warning for {name}: {exc}")

        time.sleep(delay_seconds)

    print(f"Wikipedia enrichment complete: {enriched_count}/{len(rows)} nodes updated.")


def _mark_attempted(graph, node_id: str):
    """Flag nodes with no match so subsequent runs don't keep retrying them."""
    with graph.driver.session(database=NEO4J_DATABASE) as session:
        session.run(
            "MATCH (n:ScriptureNode {id: $id}) SET n.wiki_enriched = true",
            id=node_id,
        )