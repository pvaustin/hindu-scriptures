from neo4j import GraphDatabase
import config


class ScriptureGraph:
    def __init__(self):
        self.driver = GraphDatabase.driver(
            config.NEO4J_URI, auth=(config.NEO4J_USER, config.NEO4J_PASSWORD)
        )

    def close(self):
        self.driver.close()

    def init_constraints(self):
        """Ensure node IDs are unique across the hierarchy."""
        query = """
        CREATE CONSTRAINT scripture_node_id IF NOT EXISTS
        FOR (n:ScriptureNode) REQUIRE n.id IS UNIQUE
        """
        with self.driver.session(database=config.NEO4J_DATABASE) as session:
            session.run(query)

    def upsert_node(self, node_id: str, name: str, label: str, props: dict | None = None):
        """Create or update a node with both :ScriptureNode and its specific label."""
        props = props or {}
        query = f"""
        MERGE (n:ScriptureNode {{id: $id}})
        SET n:{label}, n.name = $name, n += $props
        """
        with self.driver.session(database=config.NEO4J_DATABASE) as session:
            session.run(query, id=node_id, name=name, props=props)

    def link_nodes(self, parent_id: str, child_id: str, rel_type: str = "CONTAINS"):
        query = f"""
        MATCH (p:ScriptureNode {{id: $parent_id}})
        MATCH (c:ScriptureNode {{id: $child_id}})
        MERGE (p)-[:{rel_type}]->(c)
        """
        with self.driver.session(database=config.NEO4J_DATABASE) as session:
            session.run(query, parent_id=parent_id, child_id=child_id)