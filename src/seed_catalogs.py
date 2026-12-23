"""
Canonical seed catalogs for:
  1. All 108 Upanishads (Muktika canon) mapped to their Veda + Upanishadic category
  2. Kalpa Sutra literature (Srautasutras, Grhyasutras, Dharmasutras, Sulbasutras)
  3. The 18 Traditional Upapuranas
  4. Secondary Itihasas & Major Agama/Tantra traditions (Shaiva, Vaishnava, Shakta)
"""

# ---------------------------------------------------------------------------
# 1. FULL 108 UPANISHADS (Muktikā Canon)
# Tuple format: (slug, title, veda_id, sub_category)
# Note: Principal Upanishads already seeded are safely merged/enriched by ID
# ---------------------------------------------------------------------------
MUKTIKA_108_UPANISHADS = [
    # --- RIGVEDA (10) ---
    ("aitareya", "Aitareya Upanishad", "sruti:rigveda", "Mukhya"),
    ("kaushitaki", "Kaushitaki Upanishad", "sruti:rigveda", "Samanya"),
    ("nadabindu", "Nādabindu Upanishad", "sruti:rigveda", "Yoga"),
    ("atmaprabodha", "Ātmaprabodha Upanishad", "sruti:rigveda", "Samanya"),
    ("nirvana", "Nirvāṇa Upanishad", "sruti:rigveda", "Sannyasa"),
    ("mudgala", "Mudgala Upanishad", "sruti:rigveda", "Samanya"),
    ("akshamala", "Akṣamālikā Upanishad", "sruti:rigveda", "Shaiva"),
    ("tripura", "Tripura Upanishad", "sruti:rigveda", "Shakta"),
    ("saubhagyalakshmi", "Saubhāgyalakṣmī Upanishad", "sruti:rigveda", "Shakta"),
    ("bahvricha", "Bahvṛca Upanishad", "sruti:rigveda", "Shakta"),

    # --- SHUKLA YAJURVEDA (19) ---
    ("isha", "Īśā Upanishad", "sruti:yajurveda", "Mukhya"),
    ("brihadaranyaka", "Bṛhadāraṇyaka Upanishad", "sruti:yajurveda", "Mukhya"),
    ("jabala", "Jābāla Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("hamsa", "Haṃsa Upanishad", "sruti:yajurveda", "Yoga"),
    ("paramahamsa", "Paramahaṃsa Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("subala", "Subāla Upanishad", "sruti:yajurveda", "Samanya"),
    ("mantrika", "Māntrika Upanishad", "sruti:yajurveda", "Samanya"),
    ("niralamba", "Nirālamba Upanishad", "sruti:yajurveda", "Samanya"),
    ("trishikhibrahmana", "Triśikhibrāhmaṇa Upanishad", "sruti:yajurveda", "Yoga"),
    ("mandalabrahmana", "Maṇḍalabrāhmaṇa Upanishad", "sruti:yajurveda", "Yoga"),
    ("advayataraka", "Advayatāraka Upanishad", "sruti:yajurveda", "Yoga"),
    ("paingala", "Paiṅgala Upanishad", "sruti:yajurveda", "Samanya"),
    ("bhikshuka", "Bhikṣuka Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("turiyatitavadhuta", "Turīyātītāvadhūta Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("adhyatma", "Adhyātma Upanishad", "sruti:yajurveda", "Samanya"),
    ("tarasara", "Tārasāra Upanishad", "sruti:yajurveda", "Vaishnava"),
    ("yajnavalkya", "Yājñavalkya Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("shatyayaniya", "Śāṭyāyanīya Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("muktika", "Muktikā Upanishad", "sruti:yajurveda", "Samanya"),

    # --- KRISHNA YAJURVEDA (32) ---
    ("katha", "Kaṭha Upanishad", "sruti:yajurveda", "Mukhya"),
    ("taittiriya", "Taittirīya Upanishad", "sruti:yajurveda", "Mukhya"),
    ("brahma", "Brahma Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("kaivalya", "Kaivalya Upanishad", "sruti:yajurveda", "Shaiva"),
    ("shvetashvatara", "Śvetāśvatara Upanishad", "sruti:yajurveda", "Mukhya"),
    ("garbha", "Garbha Upanishad", "sruti:yajurveda", "Samanya"),
    ("narayana", "Nārāyaṇa Upanishad", "sruti:yajurveda", "Vaishnava"),
    ("amritabindu", "Amṛtabindu Upanishad", "sruti:yajurveda", "Yoga"),
    ("amritanada", "Amṛtanāda Upanishad", "sruti:yajurveda", "Yoga"),
    ("kalagnirudra", "Kālāgnirudra Upanishad", "sruti:yajurveda", "Shaiva"),
    ("kshurika", "Kṣurikā Upanishad", "sruti:yajurveda", "Yoga"),
    ("sarvasara", "Sarvasāra Upanishad", "sruti:yajurveda", "Samanya"),
    ("shukarahasya", "Śukarahasya Upanishad", "sruti:yajurveda", "Samanya"),
    ("tejobindu", "Tejobindu Upanishad", "sruti:yajurveda", "Yoga"),
    ("dhyanabindu", "Dhyānabindu Upanishad", "sruti:yajurveda", "Yoga"),
    ("brahmavidya", "Brahmavidyā Upanishad", "sruti:yajurveda", "Yoga"),
    ("yogatattva", "Yogatattva Upanishad", "sruti:yajurveda", "Yoga"),
    ("dakshinamurti", "Dakṣiṇāmūrti Upanishad", "sruti:yajurveda", "Shaiva"),
    ("skanda", "Skanda Upanishad", "sruti:yajurveda", "Samanya"),
    ("shariraka", "Śārīraka Upanishad", "sruti:yajurveda", "Samanya"),
    ("yogashikha", "Yogaśikhā Upanishad", "sruti:yajurveda", "Yoga"),
    ("ekakshara", "Ekākṣara Upanishad", "sruti:yajurveda", "Samanya"),
    ("akshi", "Akṣi Upanishad", "sruti:yajurveda", "Samanya"),
    ("avadhuta", "Avadhūta Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("katharudra", "Kaṭharudra Upanishad", "sruti:yajurveda", "Sannyasa"),
    ("rudrahridaya", "Rudrahṛdaya Upanishad", "sruti:yajurveda", "Shaiva"),
    ("yogakundalini", "Yogakuṇḍalinī Upanishad", "sruti:yajurveda", "Yoga"),
    ("panchabrahma", "Pañcabrahma Upanishad", "sruti:yajurveda", "Shaiva"),
    ("pranagnihotra", "Prāṇāgnihotra Upanishad", "sruti:yajurveda", "Samanya"),
    ("varaha", "Varāha Upanishad", "sruti:yajurveda", "Yoga"),
    ("kalisantarana", "Kalisantaraṇa Upanishad", "sruti:yajurveda", "Vaishnava"),
    ("sarasvatirahasya", "Sarasvatīrahasya Upanishad", "sruti:yajurveda", "Shakta"),

    # --- SAMAVEDA (16) ---
    ("kena", "Kena Upanishad", "sruti:samaveda", "Mukhya"),
    ("chandogya", "Chāndogya Upanishad", "sruti:samaveda", "Mukhya"),
    ("aruni", "Āruṇi Upanishad", "sruti:samaveda", "Sannyasa"),
    ("maitrayaniya", "Maitrāyaṇīya Upanishad", "sruti:samaveda", "Samanya"),
    ("maitreya", "Maitreyī Upanishad", "sruti:samaveda", "Sannyasa"),
    ("vajrasuchika", "Vajrasūcikā Upanishad", "sruti:samaveda", "Samanya"),
    ("yogachudamani", "Yogacūḍāmaṇi Upanishad", "sruti:samaveda", "Yoga"),
    ("vasudeva", "Vāsudeva Upanishad", "sruti:samaveda", "Vaishnava"),
    ("mahat", "Mahā Upanishad", "sruti:samaveda", "Samanya"),
    ("sannyasa", "Sannyāsa Upanishad", "sruti:samaveda", "Sannyasa"),
    ("avyakta", "Avyakta Upanishad", "sruti:samaveda", "Vaishnava"),
    ("kundika", "Kuṇḍikā Upanishad", "sruti:samaveda", "Sannyasa"),
    ("savitri", "Sāvitrī Upanishad", "sruti:samaveda", "Samanya"),
    ("rudrakshajabala", "Rudrākṣajābāla Upanishad", "sruti:samaveda", "Shaiva"),
    ("jabaladarshana", "Jābāladarśana Upanishad", "sruti:samaveda", "Yoga"),
    ("jabali", "Jābāli Upanishad", "sruti:samaveda", "Shaiva"),

    # --- ATHARVAVEDA (31) ---
    ("prashna", "Praśna Upanishad", "sruti:atharvaveda", "Mukhya"),
    ("mundaka", "Muṇḍaka Upanishad", "sruti:atharvaveda", "Mukhya"),
    ("mandukya", "Māṇḍūkya Upanishad", "sruti:atharvaveda", "Mukhya"),
    ("atharvashiras", "Atharvaśiras Upanishad", "sruti:atharvaveda", "Shaiva"),
    ("atharvashikha", "Atharvaśikhā Upanishad", "sruti:atharvaveda", "Shaiva"),
    ("brihajjabala", "Bṛhajjābāla Upanishad", "sruti:atharvaveda", "Shaiva"),
    ("nrisimhatapani", "Nṛsiṃhatāpanī Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("naradaparivrajaka", "Nāradaparivrājaka Upanishad", "sruti:atharvaveda", "Sannyasa"),
    ("sita", "Sītā Upanishad", "sruti:atharvaveda", "Shakta"),
    ("sharabha", "Śarabha Upanishad", "sruti:atharvaveda", "Shaiva"),
    ("mahanarayana", "Mahānārāyaṇa Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("ramarahasya", "Rāmarahasya Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("ramatapani", "Rāmatāpanī Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("shandilya", "Śāṇḍilya Upanishad", "sruti:atharvaveda", "Yoga"),
    ("paramahamsaparivrajaka", "Paramahaṃsaparivrājaka Upanishad", "sruti:atharvaveda", "Sannyasa"),
    ("annapurna", "Annapūrṇā Upanishad", "sruti:atharvaveda", "Shakta"),
    ("surya", "Sūrya Upanishad", "sruti:atharvaveda", "Samanya"),
    ("atma", "Ātma Upanishad", "sruti:atharvaveda", "Samanya"),
    ("pashupatabrahma", "Pāśupatabrahma Upanishad", "sruti:atharvaveda", "Yoga"),
    ("parabrahma", "Parabrahma Upanishad", "sruti:atharvaveda", "Sannyasa"),
    ("tripuratapani", "Tripurātāpanī Upanishad", "sruti:atharvaveda", "Shakta"),
    ("devi", "Devī Upanishad", "sruti:atharvaveda", "Shakta"),
    ("bhavana", "Bhāvanā Upanishad", "sruti:atharvaveda", "Shakta"),
    ("bhasmajabala", "Bhasmajābāla Upanishad", "sruti:atharvaveda", "Shaiva"),
    ("ganapati", "Gaṇapati Upanishad", "sruti:atharvaveda", "Samanya"),
    ("mahavakya", "Mahāvākya Upanishad", "sruti:atharvaveda", "Yoga"),
    ("gopalatapani", "Gopālatāpanī Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("krishna", "Kṛṣṇa Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("hayagriva", "Hayagrīva Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("dattatreya", "Dattātreya Upanishad", "sruti:atharvaveda", "Vaishnava"),
    ("garuda", "Garuḍa Upanishad", "sruti:atharvaveda", "Vaishnava"),
]

# ---------------------------------------------------------------------------
# 2. KALPA SUTRA LITERATURE
# Sub-categories under smriti:vedanga:kalpa
# ---------------------------------------------------------------------------
KALPA_SUBCATEGORIES = [
    ("smriti:vedanga:kalpa:srauta", "Śrautasūtras (Public Vedic Rituals)", "Category", "smriti:vedanga:kalpa"),
    ("smriti:vedanga:kalpa:grhya", "Gṛhyasūtras (Domestic Rituals)", "Category", "smriti:vedanga:kalpa"),
    ("smriti:vedanga:kalpa:dharma", "Dharmasūtras (Law & Conduct)", "Category", "smriti:vedanga:kalpa"),
    ("smriti:vedanga:kalpa:sulba", "Śulbasūtras (Altar Geometry)", "Category", "smriti:vedanga:kalpa"),
]

SUTRA_LITERATURE = [
    # Śrautasūtras
    ("asvalayana", "Āśvalāyana Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Rigveda"),
    ("sankhayana", "Śāṅkhāyana Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Rigveda"),
    ("katyayana", "Kātyāyana Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Shukla Yajurveda"),
    ("baudhayana", "Baudhāyana Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Krishna Yajurveda"),
    ("apastamba", "Āpastamba Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Krishna Yajurveda"),
    ("hiranyakesin", "Hiraṇyakeśin Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Krishna Yajurveda"),
    ("latyayana", "Lāṭyāyana Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Samaveda"),
    ("drahyayana", "Drāhyāyaṇa Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Samaveda"),
    ("vaitana", "Vaitāna Śrautasūtra", "smriti:vedanga:kalpa:srauta", "Atharvaveda"),

    # Gṛhyasūtras
    ("asvalayana", "Āśvalāyana Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Rigveda"),
    ("sankhayana", "Śāṅkhāyana Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Rigveda"),
    ("paraskara", "Pāraskara Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Shukla Yajurveda"),
    ("baudhayana", "Baudhāyana Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Krishna Yajurveda"),
    ("apastamba", "Āpastamba Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Krishna Yajurveda"),
    ("gobhila", "Gobhila Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Samaveda"),
    ("khadira", "Khādira Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Samaveda"),
    ("kausika", "Kauśika Gṛhyasūtra", "smriti:vedanga:kalpa:grhya", "Atharvaveda"),

    # Dharmasūtras
    ("gautama", "Gautama Dharmasūtra", "smriti:vedanga:kalpa:dharma", "Samaveda"),
    ("baudhayana", "Baudhāyana Dharmasūtra", "smriti:vedanga:kalpa:dharma", "Krishna Yajurveda"),
    ("apastamba", "Āpastamba Dharmasūtra", "smriti:vedanga:kalpa:dharma", "Krishna Yajurveda"),
    ("vasistha", "Vasiṣṭha Dharmasūtra", "smriti:vedanga:kalpa:dharma", "Rigveda"),

    # Śulbasūtras
    ("baudhayana", "Baudhāyana Śulbasūtra", "smriti:vedanga:kalpa:sulba", "Krishna Yajurveda"),
    ("apastamba", "Āpastamba Śulbasūtra", "smriti:vedanga:kalpa:sulba", "Krishna Yajurveda"),
    ("katyayana", "Kātyāyana Śulbasūtra", "smriti:vedanga:kalpa:sulba", "Shukla Yajurveda"),
    ("manava", "Mānava Śulbasūtra", "smriti:vedanga:kalpa:sulba", "Krishna Yajurveda"),
]

# ---------------------------------------------------------------------------
# 3. THE 18 TRADITIONAL UPAPURANAS
# ---------------------------------------------------------------------------
UPAPURANAS_18 = [
    ("sanatkumara", "Sanatkumāra Upapurāṇa"),
    ("narasimha", "Narasimha Upapurāṇa"),
    ("brihannaradiya", "Bṛhannāradīya Upapurāṇa"),
    ("shivarahasya", "Śivarahasya Upapurāṇa"),
    ("durvasa", "Dūrvāsā Upapurāṇa"),
    ("kapila", "Kapila Upapurāṇa"),
    ("vamana", "Vāmana Upapurāṇa"),
    ("bhargava", "Bhārgava Upapurāṇa"),
    ("varuna", "Vāruṇa Upapurāṇa"),
    ("kalika", "Kālikā Upapurāṇa"),
    ("samba", "Sāmba Upapurāṇa"),
    ("nandi", "Nandi Upapurāṇa"),
    ("surya", "Sūrya Upapurāṇa"),
    ("parashara", "Parāśara Upapurāṇa"),
    ("vasistha", "Vasiṣṭha Upapurāṇa"),
    ("devibhagavata", "Devī Bhāgavata Upapurāṇa"),
    ("ganesha", "Gaṇeśa Upapurāṇa"),
    ("mudgala", "Mudgala Upapurāṇa"),
]

# ---------------------------------------------------------------------------
# 4. SECONDARY ITIHASAS & AGAMA / TANTRA CATALOGS
# ---------------------------------------------------------------------------
SECONDARY_ITIHASAS = [
    ("harivamsa", "Harivaṃśa", "Appendix to Mahabharata (Vaishnava)"),
    ("yogavasistha", "Yoga Vāsiṣṭha", "Philosophical dialogue attributed to Valmiki"),
    ("adhyatmaramayana", "Adhyātma Rāmāyaṇa", "Embedded within the Brahmanda Purana"),
    ("ramcharitmanas", "Rāmcaritmānas", "16th-century Awadhi retelling by Tulsidas"),
]

AGAMA_CATEGORIES = [
    ("smriti:agama:shaiva", "Śaiva Āgamas (28 Mūla Āgamas)", "Category", "smriti:agama"),
    ("smriti:agama:vaishnava", "Vaiṣṇava Āgamas (Pañcarātra & Vaikhānasa)", "Category", "smriti:agama"),
    ("smriti:agama:shakta", "Śākta Tantras & Āgamas", "Category", "smriti:agama"),
]

AGAMA_TEXTS = [
    # Major Shaiva Agamas
    ("kamika", "Kāmika Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("yogaja", "Yogaja Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("cintya", "Cintya Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("karana", "Kāraṇa Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("ajita", "Ajita Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("dipta", "Dīpta Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("sukshma", "Sūkṣma Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("sahasra", "Sahasra Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("kirana", "Kiraṇa Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("paramesvara", "Pārameśvara Āgama", "smriti:agama:shaiva", "Shaiva Siddhanta"),
    ("vijnanabhairava", "Vijñānabhairava Tantra", "smriti:agama:shaiva", "Kashmir Shaivism"),
    ("malinivijayottara", "Mālinīvijayottara Tantra", "smriti:agama:shaiva", "Kashmir Shaivism"),

    # Major Vaishnava Agamas (Samhitas)
    ("satvata", "Sātvata Saṃhitā", "smriti:agama:vaishnava", "Pancharatra"),
    ("paushkara", "Pauṣkara Saṃhitā", "smriti:agama:vaishnava", "Pancharatra"),
    ("jayakhya", "Jayākhya Saṃhitā", "smriti:agama:vaishnava", "Pancharatra"),
    ("ahirbudhnya", "Ahirbudhnya Saṃhitā", "smriti:agama:vaishnava", "Pancharatra"),
    ("lakshmitantra", "Lakṣmī Tantra", "smriti:agama:vaishnava", "Pancharatra"),
    ("vaikhanasa", "Vaikhānasa Āgama", "smriti:agama:vaishnava", "Vaikhanasa"),

    # Major Shakta Tantras
    ("kularnava", "Kulārṇava Tantra", "smriti:agama:shakta", "Kaula / Shakta"),
    ("mahanirvana", "Mahānirvāṇa Tantra", "smriti:agama:shakta", "Shakta"),
    ("yoginihridaya", "Yoginīhṛdaya Tantra", "smriti:agama:shakta", "Sri Vidya"),
    ("rudrayamala", "Rudrayāmala Tantra", "smriti:agama:shakta", "Shakta"),
    ("sardhatrisatikalottara", "Śāradātilaka Tantra", "smriti:agama:shakta", "Shakta"),
]


def seed_catalogs(graph):
    """Seed the 108 Upanishads, Sutra literature, 18 Upapuranas, and Itihasa/Agama catalogs."""
    # 1. 108 Upanishads
    for slug, title, veda_id, sub_cat in MUKTIKA_108_UPANISHADS:
        parent_id = f"{veda_id}:upanishad"
        node_id = f"{parent_id}:{slug}"
        graph.upsert_node(
            node_id=node_id,
            name=title,
            label="Text",
            props={
                "canon": "Muktikā 108",
                "upanishad_category": sub_cat,
                "veda_affiliation": veda_id.split(":")[1].capitalize(),
                "source": "seed_catalog",
            },
        )
        graph.link_nodes(parent_id, node_id)

    # 2. Kalpa Sutra Literature
    for node_id, name, label, parent_id in KALPA_SUBCATEGORIES:
        graph.upsert_node(node_id, name, label)
        graph.link_nodes(parent_id, node_id)

    for slug, title, parent_id, veda_affil in SUTRA_LITERATURE:
        node_id = f"{parent_id}:{slug}"
        graph.upsert_node(
            node_id=node_id,
            name=title,
            label="Text",
            props={
                "veda_affiliation": veda_affil,
                "source": "seed_catalog",
            },
        )
        graph.link_nodes(parent_id, node_id)

    # 3. 18 Upapuranas
    for slug, title in UPAPURANAS_18:
        node_id = f"smriti:purana:upapurana:{slug}"
        graph.upsert_node(
            node_id=node_id,
            name=title,
            label="Text",
            props={
                "canon": "18 Traditional Upapuranas",
                "source": "seed_catalog",
            },
        )
        graph.link_nodes("smriti:purana:upapurana", node_id)

    # 4. Secondary Itihasas
    for slug, title, note in SECONDARY_ITIHASAS:
        node_id = f"smriti:itihasa:{slug}"
        graph.upsert_node(
            node_id=node_id,
            name=title,
            label="Text",
            props={
                "description": note,
                "source": "seed_catalog",
            },
        )
        graph.link_nodes("smriti:itihasa", node_id)

    # 5. Agama / Tantra Catalogs
    for node_id, name, label, parent_id in AGAMA_CATEGORIES:
        graph.upsert_node(node_id, name, label)
        graph.link_nodes(parent_id, node_id)

    for slug, title, parent_id, tradition in AGAMA_TEXTS:
        node_id = f"{parent_id}:{slug}"
        graph.upsert_node(
            node_id=node_id,
            name=title,
            label="Text",
            props={
                "tradition": tradition,
                "source": "seed_catalog",
            },
        )
        graph.link_nodes(parent_id, node_id)