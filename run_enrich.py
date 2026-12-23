from src.graph_db import ScriptureGraph
from src.enrich.wikipedia_enricher import enrich_texts_from_wikipedia


def main():
    graph = ScriptureGraph()
    try:
        enrich_texts_from_wikipedia(graph, limit=200, delay_seconds=0.5)
    finally:
        graph.close()


if __name__ == "__main__":
    main()