from src.graph_db import ScriptureGraph
from src.seed_relationships import seed_relationships


def main():
    graph = ScriptureGraph()
    try:
        seed_relationships(graph)
    finally:
        graph.close()


if __name__ == "__main__":
    main()