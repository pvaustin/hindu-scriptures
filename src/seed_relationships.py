"""
Seed horizontal semantic cross-references across the Hindu Scriptures Neo4j graph.
All operations use MERGE and are safe to re-run idempotently.
"""

from config import NEO4J_DATABASE

# ---------------------------------------------------------------------------
# 1. Upaveda -> Parent Veda
# ---------------------------------------------------------------------------
UPAVEDA_LINKS = [
    ("smriti:upaveda:ayurveda", "sruti:atharvaveda"),
    ("smriti:upaveda:dhanurveda", "sruti:yajurveda"),
    ("smriti:upaveda:gandharvaveda", "sruti:samaveda"),
    ("smriti:upaveda:arthashastra", "sruti:rigveda"),
]

# ---------------------------------------------------------------------------
# 2. Structural / Derivational Cross-References
# (source_id, rel_type, target_id, properties)
# ---------------------------------------------------------------------------
DIRECT_RELATIONSHIPS = [
    # Appendices & embedded texts
    (
        "smriti:itihasa:harivamsa",
        "APPENDIX_TO",
        "smriti:itihasa:mahabharata",
        {"note": "Traditional khila (appendix) to the Mahabharata"},
    ),
    (
        "smriti:itihasa:mahabharata:gita",
        "PART_OF",
        "smriti:itihasa:mahabharata",
        {"note": "Bhishma Parva, chapters 25-42"},
    ),
    (
        "smriti:itihasa:adhyatmaramayana",
        "EMBEDDED_IN",
        "smriti:purana:mahapurana:brahmanda",
        {"note": "Traditionally situated within the Brahmanda Purana"},
    ),
    (
        "smriti:itihasa:ramcharitmanas",
        "INSPIRED_BY",
        "smriti:itihasa:ramayana",
        {"note": "16th-century Awadhi retelling by Tulsidas"},
    ),
    (
        "smriti:itihasa:yogavasistha",
        "DIALOGUE_WITHIN",
        "smriti:itihasa:ramayana",
        {"note": "Philosophical dialogue attributed to Valmiki"},
    ),
    # Canonical / Philosophical pairings
    (
        "smriti:darsana:vedanta",
        "SYSTEMATIZES",
        "sruti:rigveda:upanishad",
        {"note": "Brahma Sutras systematize the teachings of the Upanishads"},
    ),
    (
        "smriti:darsana:mimamsa",
        "INTERPRETS",
        "sruti:rigveda:brahmana",
        {"note": "Purva Mimamsa interprets Vedic ritual injunctions"},
    ),
    (
        "smriti:darsana:yoga",
        "COMPANION_TO",
        "smriti:darsana:samkhya",
        {"note": "Classical Samkhya-Yoga allied darshanas"},
    ),
    (
        "smriti:darsana:vaisheshika",
        "COMPANION_TO",
        "smriti:darsana:nyaya",
        {"note": "Classical Nyaya-Vaisheshika allied darshanas"},
    ),
    # Major Upanishad -> Veda / Guna associations
    (
        "sruti:yajurveda:upanishad:muktika",
        "DEFINES_CANON",
        "sruti:rigveda:upanishad",
        {"note": "Enumerates the 108 Upanishads canon"},
    ),
]

# ---------------------------------------------------------------------------
# 3. Tradition Hub Nodes
# ---------------------------------------------------------------------------
TRADITIONS = [
    ("tradition:vaishnava", "Vaishnava"),
    ("tradition:shaiva", "Shaiva"),
    ("tradition:shakta", "Shakta"),
    ("tradition:advaita", "Advaita Vedānta"),
    ("tradition:samkhya_yoga", "Sāṃkhya-Yoga"),
    ("tradition:nyaya_vaisheshika", "Nyāya-Vaiśeṣika"),
    ("tradition:mimamsa", "Mīmāṃsā"),
    ("tradition:smarta", "Smārta / Pan-Hindu"),
]


def seed_relationships(graph):
    """Create :Tradition hub nodes and horizontal semantic edges."""
    with graph.driver.session(database=NEO4J_DATABASE) as session:
        # 1. Create Tradition hub nodes
        for tid, name in TRADITIONS:
            session.run(
                """
                MERGE (t:Tradition {id: $id})
                SET t.name = $name
                """,
                id=tid,
                name=name,
            )

        # 2. Upaveda -> Parent Veda
        upaveda_count = 0
        for src, dst in UPAVEDA_LINKS:
            res = session.run(
                """
                MATCH (a:ScriptureNode {id: $src})
                MATCH (b:ScriptureNode {id: $dst})
                MERGE (a)-[r:UPAVEDA_OF]->(b)
                RETURN count(r) AS c
                """,
                src=src,
                dst=dst,
            ).single()
            if res:
                upaveda_count += res["c"]

        # 3. Direct cross-references
        direct_count = 0
        for src, rel_type, dst, props in DIRECT_RELATIONSHIPS:
            # Safe parameterized Cypher using explicit rel_type from constant list
            res = session.run(
                f"""
                MATCH (a:ScriptureNode {{id: $src}})
                MATCH (b:ScriptureNode {{id: $dst}})
                MERGE (a)-[r:{rel_type}]->(b)
                SET r += $props
                RETURN count(r) AS c
                """,
                src=src,
                dst=dst,
                props=props,
            ).single()
            if res:
                direct_count += res["c"]

        # 4. Auto-link existing :Text nodes by their veda_affiliation property
        veda_res = session.run(
            """
            MATCH (t:Text)
            WHERE t.veda_affiliation IS NOT NULL
            WITH t, toLower(t.veda_affiliation) AS v
            WITH t,
                 CASE
                   WHEN v CONTAINS 'rig' THEN 'sruti:rigveda'
                   WHEN v CONTAINS 'yajur' THEN 'sruti:yajurveda'
                   WHEN v CONTAINS 'sama' THEN 'sruti:samaveda'
                   WHEN v CONTAINS 'atharva' THEN 'sruti:atharvaveda'
                   ELSE NULL
                 END AS veda_id
            WHERE veda_id IS NOT NULL
            MATCH (veda:ScriptureNode {id: veda_id})
            MERGE (t)-[r:AFFILIATED_WITH_VEDA]->(veda)
            RETURN count(r) AS c
            """
        ).single()
        veda_count = veda_res["c"] if veda_res else 0

        # 5. Auto-link existing :Text nodes to :Tradition hubs
        trad_res = session.run(
            """
            MATCH (t:Text)
            WITH t,
                 toLower(coalesce(t.tradition, '') + ' ' + coalesce(t.upanishad_category, '')) AS tag
            WITH t,
                 CASE
                   WHEN tag CONTAINS 'vaishnava' OR tag CONTAINS 'pancharatra' OR tag CONTAINS 'vaikhanasa' THEN 'tradition:vaishnava'
                   WHEN tag CONTAINS 'shaiva' THEN 'tradition:shaiva'
                   WHEN tag CONTAINS 'shakta' OR tag CONTAINS 'kaula' OR tag CONTAINS 'sri vidya' THEN 'tradition:shakta'
                   WHEN tag CONTAINS 'yoga' THEN 'tradition:samkhya_yoga'
                   WHEN tag CONTAINS 'mukhya' OR tag CONTAINS 'sannyasa' THEN 'tradition:advaita'
                   WHEN tag CONTAINS 'samanya' THEN 'tradition:smarta'
                   ELSE NULL
                 END AS tid
            WHERE tid IS NOT NULL
            MATCH (tr:Tradition {id: tid})
            MERGE (t)-[r:BELONGS_TO_TRADITION]->(tr)
            RETURN count(r) AS c
            """
        ).single()
        trad_count = trad_res["c"] if trad_res else 0

        # 6. Link Guna-based Mahapuranas to primary traditions
        purana_res = session.run(
            """
            MATCH (p:ScriptureNode {id: 'smriti:purana:mahapurana:sattva'})-[:CONTAINS]->(t)
            MATCH (tr:Tradition {id: 'tradition:vaishnava'})
            MERGE (t)-[r:BELONGS_TO_TRADITION]->(tr)
            RETURN count(r) AS c
            """
        ).single()
        tamas_res = session.run(
            """
            MATCH (p:ScriptureNode {id: 'smriti:purana:mahapurana:tamas'})-[:CONTAINS]->(t)
            MATCH (tr:Tradition {id: 'tradition:shaiva'})
            MERGE (t)-[r:BELONGS_TO_TRADITION]->(tr)
            RETURN count(r) AS c
            """
        ).single()

        purana_count = (purana_res["c"] if purana_res else 0) + (
            tamas_res["c"] if tamas_res else 0
        )

    print(
        f"Semantic relationships seeded:\n"
        f"  - UPAVEDA_OF: {upaveda_count}\n"
        f"  - Direct cross-references: {direct_count}\n"
        f"  - AFFILIATED_WITH_VEDA: {veda_count}\n"
        f"  - BELONGS_TO_TRADITION (texts): {trad_count}\n"
        f"  - BELONGS_TO_TRADITION (puranas): {purana_count}"
    )