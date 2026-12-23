from src.graph_db import ScriptureGraph
from src.seed_hierarchy import seed
from src.scrapers.wikipedia_api import fetch_category_members
from src.scrapers.gretil_scraper import fetch_gretil_catalog
from src.scrapers.wisdomlib_scraper import fetch_all_wisdomlib_sections


CATEGORY_MAPPINGS = [
    ("smriti:purana:upapurana", "Category:Upapuranas", "Text"),
    ("smriti:dharmashastra", "Category:Dharmaśāstra", "Text"),
]


def main():
    graph = ScriptureGraph()
    try:
        # 1. Seed the core Śruti / Smṛti hierarchy first
        print("Seeding Śruti / Smṛti hierarchy...")
        seed(graph)

        # 2. Pull tight, text-focused Wikipedia categories
        for parent_id, wiki_cat, label in CATEGORY_MAPPINGS:
            print(f"Fetching {wiki_cat} -> attaching to {parent_id}...")
            items = fetch_category_members(wiki_cat)
            for item in items:
                node_id = f"{parent_id}:{item['slug']}"
                graph.upsert_node(
                    node_id=node_id,
                    name=item["title"],
                    label=label,
                    props={"source": "wikipedia", "url": item["url"]},
                )
                graph.link_nodes(parent_id, node_id)

        # 3. Pull GRETIL Sanskrit catalog
        print("Fetching GRETIL Sanskrit catalog...")
        gretil_items = fetch_gretil_catalog()
        print(f"Found {len(gretil_items)} mapped GRETIL entries.")

        for item in gretil_items:
            node_id = f"{item['parent_id']}:gretil:{item['slug']}"
            graph.upsert_node(
                node_id=node_id,
                name=item["title"],
                label="Text",
                props={
                    "source": item["source"],
                    "gretil_section": item["section"],
                    "url": item["url"],
                },
            )
            graph.link_nodes(item["parent_id"], node_id)

        # 4. Pull chapter/section depth from Wisdom Library
        print("Fetching Wisdom Library book sections...")
        wl_items = fetch_all_wisdomlib_sections()
        print(f"Found {len(wl_items)} Wisdom Library sections.")

        for item in wl_items:
            node_id = f"{item['parent_id']}:wl:{item['slug']}"
            graph.upsert_node(
                node_id=node_id,
                name=item["title"],
                label="Section",
                props={
                    "source": item["source"],
                    "url": item["url"],
                },
            )
            graph.link_nodes(item["parent_id"], node_id)

        print("Done! Open Neo4j Browser and run: MATCH (n)-[r]->(m) RETURN n, r, m LIMIT 100")
    finally:
        graph.close()


if __name__ == "__main__":
    main()