from src.graph_db import ScriptureGraph
from src.seed_catalogs import seed_catalogs

BACKBONE = [
    # (id, name, label, parent_id)
    ("root", "Hindu Scriptures", "Root", None),
    # Primary divisions
    ("sruti", "Śruti", "Division", "root"),
    ("smriti", "Smṛti", "Division", "root"),
    # Śruti -> Four Vedas
    ("sruti:rigveda", "Rigveda", "Text", "sruti"),
    ("sruti:yajurveda", "Yajurveda", "Text", "sruti"),
    ("sruti:samaveda", "Samaveda", "Text", "sruti"),
    ("sruti:atharvaveda", "Atharvaveda", "Text", "sruti"),
    # Smṛti -> Major Categories
    ("smriti:itihasa", "Itihasa", "Category", "smriti"),
    ("smriti:purana", "Purana", "Category", "smriti"),
    ("smriti:vedanga", "Vedanga", "Category", "smriti"),
    ("smriti:upaveda", "Upaveda", "Category", "smriti"),
    ("smriti:dharmashastra", "Dharmaśāstra", "Category", "smriti"),
    ("smriti:darsana", "Darśana / Sutras", "Category", "smriti"),
    ("smriti:agama", "Agamas & Tantras", "Category", "smriti"),
]

VEDA_LAYERS = ["Samhita", "Brahmana", "Aranyaka", "Upanishad"]

# 1. Rigveda Samhita: Surviving Shakhas + 10 Mandalas under Sakala
RIGVEDA_SAMHITA_SEED = [
    ("sruti:rigveda:samhita:sakala", "Śākala Śākhā", "Recension", "sruti:rigveda:samhita"),
    ("sruti:rigveda:samhita:baskala", "Bāṣkala Śākhā", "Recension", "sruti:rigveda:samhita"),
] + [
    (
        f"sruti:rigveda:samhita:sakala:mandala-{i}",
        f"Mandala {i}",
        "Section",
        "sruti:rigveda:samhita:sakala",
    )
    for i in range(1, 11)
]

# 2. Yajurveda Samhita: Shukla (White) & Krishna (Black) branches and their Shakhas
YAJURVEDA_SAMHITA_SEED = [
    # Major branches
    ("sruti:yajurveda:samhita:shukla", "Śukla Yajurveda (White)", "Recension", "sruti:yajurveda:samhita"),
    ("sruti:yajurveda:samhita:krishna", "Kṛṣṇa Yajurveda (Black)", "Recension", "sruti:yajurveda:samhita"),
    # Shukla Shakhas
    ("sruti:yajurveda:samhita:shukla:madhyandina", "Mādhyandina Śākhā", "Recension", "sruti:yajurveda:samhita:shukla"),
    ("sruti:yajurveda:samhita:shukla:kanva", "Kāṇva Śākhā", "Recension", "sruti:yajurveda:samhita:shukla"),
    # Krishna Shakhas
    ("sruti:yajurveda:samhita:krishna:taittiriya", "Taittirīya Śākhā", "Recension", "sruti:yajurveda:samhita:krishna"),
    ("sruti:yajurveda:samhita:krishna:maitrayani", "Maitrāyaṇī Śākhā", "Recension", "sruti:yajurveda:samhita:krishna"),
    ("sruti:yajurveda:samhita:krishna:katha", "Kaṭha (Caraka-Kaṭha) Śākhā", "Recension", "sruti:yajurveda:samhita:krishna"),
    ("sruti:yajurveda:samhita:krishna:kapishthala", "Kapiṣṭhala Śākhā", "Recension", "sruti:yajurveda:samhita:krishna"),
]

# 3. Samaveda Samhita: Surviving Shakhas + Kauthuma internal divisions
SAMAVEDA_SAMHITA_SEED = [
    ("sruti:samaveda:samhita:kauthuma", "Kauthuma Śākhā", "Recension", "sruti:samaveda:samhita"),
    ("sruti:samaveda:samhita:ranayaniya", "Rāṇāyanīya Śākhā", "Recension", "sruti:samaveda:samhita"),
    ("sruti:samaveda:samhita:jaiminiya", "Jaiminīya Śākhā", "Recension", "sruti:samaveda:samhita"),
    # Major divisions of the Samaveda Samhita
    ("sruti:samaveda:samhita:kauthuma:purvarcika", "Pūrvārcikā", "Section", "sruti:samaveda:samhita:kauthuma"),
    ("sruti:samaveda:samhita:kauthuma:uttararcika", "Uttarārcikā", "Section", "sruti:samaveda:samhita:kauthuma"),
]

# 4. Atharvaveda Samhita: Surviving Shakhas
ATHARVAVEDA_SAMHITA_SEED = [
    ("sruti:atharvaveda:samhita:shaunaka", "Śaunaka Śākhā", "Recension", "sruti:atharvaveda:samhita"),
    ("sruti:atharvaveda:samhita:paippalada", "Paippalāda Śākhā", "Recension", "sruti:atharvaveda:samhita"),
]

# 5. Brahmanas, Aranyakas, and Principal Upanishads under each Veda
VEDA_TEXTS_SEED = [
    # --- RIGVEDA ---
    # Brahmanas
    ("sruti:rigveda:brahmana:aitareya", "Aitareya Brahmana", "Text", "sruti:rigveda:brahmana"),
    ("sruti:rigveda:brahmana:kaushitaki", "Kaushitaki (Śāṅkhāyana) Brahmana", "Text", "sruti:rigveda:brahmana"),
    # Aranyakas
    ("sruti:rigveda:aranyaka:aitareya", "Aitareya Aranyaka", "Text", "sruti:rigveda:aranyaka"),
    ("sruti:rigveda:aranyaka:kaushitaki", "Kaushitaki (Śāṅkhāyana) Aranyaka", "Text", "sruti:rigveda:aranyaka"),
    # Upanishads (Principal)
    ("sruti:rigveda:upanishad:aitareya", "Aitareya Upanishad", "Text", "sruti:rigveda:upanishad"),
    ("sruti:rigveda:upanishad:kaushitaki", "Kaushitaki Upanishad", "Text", "sruti:rigveda:upanishad"),

    # --- YAJURVEDA ---
    # Brahmanas
    ("sruti:yajurveda:brahmana:shatapatha", "Śatapatha Brahmana (Śukla)", "Text", "sruti:yajurveda:brahmana"),
    ("sruti:yajurveda:brahmana:taittiriya", "Taittirīya Brahmana (Kṛṣṇa)", "Text", "sruti:yajurveda:brahmana"),
    # Aranyakas
    ("sruti:yajurveda:aranyaka:brihad", "Bṛhadāraṇyaka (Śukla)", "Text", "sruti:yajurveda:aranyaka"),
    ("sruti:yajurveda:aranyaka:taittiriya", "Taittirīya Aranyaka (Kṛṣṇa)", "Text", "sruti:yajurveda:aranyaka"),
    # Upanishads (Principal)
    ("sruti:yajurveda:upanishad:brihadaranyaka", "Bṛhadāraṇyaka Upanishad (Śukla)", "Text", "sruti:yajurveda:upanishad"),
    ("sruti:yajurveda:upanishad:isha", "Īśā Upanishad (Śukla)", "Text", "sruti:yajurveda:upanishad"),
    ("sruti:yajurveda:upanishad:taittiriya", "Taittirīya Upanishad (Kṛṣṇa)", "Text", "sruti:yajurveda:upanishad"),
    ("sruti:yajurveda:upanishad:katha", "Kaṭha Upanishad (Kṛṣṇa)", "Text", "sruti:yajurveda:upanishad"),
    ("sruti:yajurveda:upanishad:shvetashvatara", "Śvetāśvatara Upanishad (Kṛṣṇa)", "Text", "sruti:yajurveda:upanishad"),
    ("sruti:yajurveda:upanishad:maitrayaniya", "Maitrāyaṇīya Upanishad (Kṛṣṇa)", "Text", "sruti:yajurveda:upanishad"),

    # --- SAMAVEDA ---
    # Brahmanas
    ("sruti:samaveda:brahmana:tandya", "Tāṇḍya (Pañcaviṃśa) Brahmana", "Text", "sruti:samaveda:brahmana"),
    ("sruti:samaveda:brahmana:shadvimsha", "Ṣaḍviṃśa Brahmana", "Text", "sruti:samaveda:brahmana"),
    ("sruti:samaveda:brahmana:jaiminiya", "Jaiminīya Brahmana", "Text", "sruti:samaveda:brahmana"),
    # Aranyakas
    ("sruti:samaveda:aranyaka:talavakara", "Talavakāra (Jaiminīya) Aranyaka", "Text", "sruti:samaveda:aranyaka"),
    ("sruti:samaveda:aranyaka:chandogya", "Chāndogya Aranyaka", "Text", "sruti:samaveda:aranyaka"),
    # Upanishads (Principal)
    ("sruti:samaveda:upanishad:chandogya", "Chāndogya Upanishad", "Text", "sruti:samaveda:upanishad"),
    ("sruti:samaveda:upanishad:kena", "Kena Upanishad", "Text", "sruti:samaveda:upanishad"),

    # --- ATHARVAVEDA ---
    # Brahmanas
    ("sruti:atharvaveda:brahmana:gopatha", "Gopatha Brahmana", "Text", "sruti:atharvaveda:brahmana"),
    # (Note: Atharvaveda has no surviving separate Aranyaka text)
    # Upanishads (Principal)
    ("sruti:atharvaveda:upanishad:mundaka", "Muṇḍaka Upanishad", "Text", "sruti:atharvaveda:upanishad"),
    ("sruti:atharvaveda:upanishad:mandukya", "Māṇḍūkya Upanishad", "Text", "sruti:atharvaveda:upanishad"),
    ("sruti:atharvaveda:upanishad:prashna", "Praśna Upanishad", "Text", "sruti:atharvaveda:upanishad"),
]

# 6. Core Smṛti Hierarchy: Itihasas, 18 Mahapuranas, Vedangas, Upavedas, Darśanas
SMRITI_SEED = [
    # --- ITIHASAS (Epics) ---
    ("smriti:itihasa:ramayana", "Ramayana", "Text", "smriti:itihasa"),
    ("smriti:itihasa:mahabharata", "Mahabharata", "Text", "smriti:itihasa"),
    ("smriti:itihasa:mahabharata:gita", "Bhagavad Gita", "Text", "smriti:itihasa:mahabharata"),

    # --- PURANAS (18 Mahapuranas grouped by Sattva / Rajas / Tamas) ---
    ("smriti:purana:mahapurana", "Mahapuranas (18 Major)", "Category", "smriti:purana"),
    ("smriti:purana:upapurana", "Upapuranas (Minor)", "Category", "smriti:purana"),
    # Sattva (Vishnu-oriented)
    ("smriti:purana:mahapurana:sattva", "Sattva (Vishnu)", "Category", "smriti:purana:mahapurana"),
    ("smriti:purana:mahapurana:vishnu", "Vishnu Purana", "Text", "smriti:purana:mahapurana:sattva"),
    ("smriti:purana:mahapurana:bhagavata", "Bhagavata Purana", "Text", "smriti:purana:mahapurana:sattva"),
    ("smriti:purana:mahapurana:narada", "Narada Purana", "Text", "smriti:purana:mahapurana:sattva"),
    ("smriti:purana:mahapurana:garuda", "Garuda Purana", "Text", "smriti:purana:mahapurana:sattva"),
    ("smriti:purana:mahapurana:padma", "Padma Purana", "Text", "smriti:purana:mahapurana:sattva"),
    ("smriti:purana:mahapurana:varaha", "Varaha Purana", "Text", "smriti:purana:mahapurana:sattva"),
    # Rajas (Brahma-oriented)
    ("smriti:purana:mahapurana:rajas", "Rajas (Brahma)", "Category", "smriti:purana:mahapurana"),
    ("smriti:purana:mahapurana:brahma", "Brahma Purana", "Text", "smriti:purana:mahapurana:rajas"),
    ("smriti:purana:mahapurana:brahmanda", "Brahmanda Purana", "Text", "smriti:purana:mahapurana:rajas"),
    ("smriti:purana:mahapurana:brahmavaivarta", "Brahmavaivarta Purana", "Text", "smriti:purana:mahapurana:rajas"),
    ("smriti:purana:mahapurana:markandeya", "Markandeya Purana", "Text", "smriti:purana:mahapurana:rajas"),
    ("smriti:purana:mahapurana:bhavishya", "Bhavishya Purana", "Text", "smriti:purana:mahapurana:rajas"),
    ("smriti:purana:mahapurana:vamana", "Vamana Purana", "Text", "smriti:purana:mahapurana:rajas"),
    # Tamas (Shiva-oriented)
    ("smriti:purana:mahapurana:tamas", "Tamas (Shiva)", "Category", "smriti:purana:mahapurana"),
    ("smriti:purana:mahapurana:matsya", "Matsya Purana", "Text", "smriti:purana:mahapurana:tamas"),
    ("smriti:purana:mahapurana:kurma", "Kurma Purana", "Text", "smriti:purana:mahapurana:tamas"),
    ("smriti:purana:mahapurana:linga", "Linga Purana", "Text", "smriti:purana:mahapurana:tamas"),
    ("smriti:purana:mahapurana:shiva", "Shiva Purana", "Text", "smriti:purana:mahapurana:tamas"),
    ("smriti:purana:mahapurana:skanda", "Skanda Purana", "Text", "smriti:purana:mahapurana:tamas"),
    ("smriti:purana:mahapurana:agni", "Agni Purana", "Text", "smriti:purana:mahapurana:tamas"),

    # --- VEDANGAS (6 Auxiliary Limbs) ---
    ("smriti:vedanga:shiksha", "Śikṣā (Phonetics)", "Category", "smriti:vedanga"),
    ("smriti:vedanga:chandas", "Chandas (Meter)", "Category", "smriti:vedanga"),
    ("smriti:vedanga:vyakarana", "Vyākaraṇa (Grammar)", "Category", "smriti:vedanga"),
    ("smriti:vedanga:nirukta", "Nirukta (Etymology)", "Category", "smriti:vedanga"),
    ("smriti:vedanga:kalpa", "Kalpa (Ritual)", "Category", "smriti:vedanga"),
    ("smriti:vedanga:jyotisha", "Jyotiṣa (Astronomy)", "Category", "smriti:vedanga"),

    # --- UPAVEDAS (4 Applied Sciences) ---
    ("smriti:upaveda:ayurveda", "Āyurveda (Medicine)", "Category", "smriti:upaveda"),
    ("smriti:upaveda:dhanurveda", "Dhanurveda (Archery/Warfare)", "Category", "smriti:upaveda"),
    ("smriti:upaveda:gandharvaveda", "Gandharvaveda (Music & Arts)", "Category", "smriti:upaveda"),
    ("smriti:upaveda:arthashastra", "Arthaśāstra / Sthāpatyaveda", "Category", "smriti:upaveda"),

    # --- DARŚANAS (6 Orthodox Philosophical Schools) ---
    ("smriti:darsana:nyaya", "Nyāya (Nyāya Sūtras)", "Text", "smriti:darsana"),
    ("smriti:darsana:vaisheshika", "Vaiśeṣika (Vaiśeṣika Sūtras)", "Text", "smriti:darsana"),
    ("smriti:darsana:samkhya", "Sāṃkhya (Sāṃkhya Kārikā)", "Text", "smriti:darsana"),
    ("smriti:darsana:yoga", "Yoga (Yoga Sūtras)", "Text", "smriti:darsana"),
    ("smriti:darsana:mimamsa", "Mīmāṃsā (Mīmāṃsā Sūtras)", "Text", "smriti:darsana"),
    ("smriti:darsana:vedanta", "Vedānta (Brahma Sūtras)", "Text", "smriti:darsana"),
]

ALL_SAKHA_SEEDS = (
    RIGVEDA_SAMHITA_SEED
    + YAJURVEDA_SAMHITA_SEED
    + SAMAVEDA_SAMHITA_SEED
    + ATHARVAVEDA_SAMHITA_SEED
)


def seed(graph: ScriptureGraph):
    graph.init_constraints()

    for node_id, name, label, parent_id in BACKBONE:
        graph.upsert_node(node_id, name, label)
        if parent_id:
            graph.link_nodes(parent_id, node_id)

    # Add the 4 standard layers under every Veda
    for veda_slug in ["rigveda", "yajurveda", "samaveda", "atharvaveda"]:
        veda_id = f"sruti:{veda_slug}"
        for layer in VEDA_LAYERS:
            layer_id = f"{veda_id}:{layer.lower()}"
            graph.upsert_node(layer_id, layer, "Layer")
            graph.link_nodes(veda_id, layer_id)

    # Seed the Samhita Shakhas and core divisions for all four Vedas
    for node_id, name, label, parent_id in ALL_SAKHA_SEEDS:
        graph.upsert_node(node_id, name, label)
        if parent_id:
            graph.link_nodes(parent_id, node_id)

    # Seed the Brahmanas, Aranyakas, and Principal Upanishads
    for node_id, name, label, parent_id in VEDA_TEXTS_SEED:
        graph.upsert_node(node_id, name, label)
        if parent_id:
            graph.link_nodes(parent_id, node_id)


    # Seed core Smṛti branches
    for node_id, name, label, parent_id in SMRITI_SEED:
        graph.upsert_node(node_id, name, label)
        if parent_id:
            graph.link_nodes(parent_id, node_id)

    # Seed comprehensive canonical catalogs (108 Upanishads, Sutras, 18 Upapuranas, Itihasa/Agamas)
    seed_catalogs(graph)