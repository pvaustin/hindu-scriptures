# Hindu Scriptures Neo4j Knowledge Graph

A Python ETL pipeline that models the hierarchical classification of Hindu scriptures—from **Śruti** and **Smṛti** down through Vedas, *Śākhās*, *Maṇḍalas*, Upanishads, Puranas, and philosophical schools—and loads them into a local **Neo4j Desktop** database.

## Hierarchy Overview

```text
Hindu Scriptures (:Root)
├── Śruti (:Division)
│   └── Rigveda / Yajurveda / Samaveda / Atharvaveda (:Text)
│       ├── Samhita (:Layer) → Śākhās (:Recension) → Maṇḍalas / Sections (:Section)
│       ├── Brahmana (:Layer) → Texts (:Text)
│       ├── Aranyaka (:Layer) → Texts (:Text)
│       └── Upanishad (:Layer) → Texts (:Text)
└── Smṛti (:Division)
    ├── Itihasa (:Category) → Ramayana, Mahabharata (→ Bhagavad Gita)
    ├── Purana (:Category) → Mahapuranas (Sattva/Rajas/Tamas), Upapuranas
    ├── Vedanga (:Category) → Śikṣā, Chandas, Vyākaraṇa, Nirukta, Kalpa, Jyotiṣa
    ├── Upaveda (:Category) → Āyurveda, Dhanurveda, Gandharvaveda, Arthaśāstra
    ├── Dharmaśāstra (:Category)
    ├── Darśana / Sutras (:Category) → 6 Orthodox Schools
    └── Agamas & Tantras (:Category)