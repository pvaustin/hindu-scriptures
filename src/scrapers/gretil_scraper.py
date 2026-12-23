import re
import requests
from bs4 import BeautifulSoup

GRETIL_INDEX_URL = "https://gretil.sub.uni-goettingen.de/gretil.html"
HEADERS = {
    "User-Agent": "HinduScripturesGraphBot/1.0 (https://github.com/pvaustin/hindu-scriptures)"
}

# Primary heading-to-node mapping
SECTION_TO_NODE_ID = {
    "rigveda": "sruti:rigveda:samhita",
    "black yajurveda": "sruti:yajurveda:samhita:krishna",
    "white yajurveda": "sruti:yajurveda:samhita:shukla",
    "yajurveda": "sruti:yajurveda:samhita",
    "samaveda": "sruti:samaveda:samhita",
    "atharvaveda": "sruti:atharvaveda:samhita",
    "brahmana": "sruti:rigveda:brahmana",
    "aranyaka": "sruti:rigveda:aranyaka",
    "atharvana-upanisad": "sruti:atharvaveda:upanishad",
    "upanisad": "sruti:rigveda:upanishad",
    "upanishad": "sruti:rigveda:upanishad",
    "srauta": "smriti:vedanga:kalpa",
    "sulba": "smriti:vedanga:kalpa",
    "grhya": "smriti:vedanga:kalpa",
    "dharma": "smriti:dharmashastra",
    "pratisakhya": "smriti:vedanga:shiksha",
    "vyakarana": "smriti:vedanga:vyakarana",
    "grammar": "smriti:vedanga:vyakarana",
    "nirukta": "smriti:vedanga:nirukta",
    "jyotisa": "smriti:vedanga:jyotisha",
    "chandas": "smriti:vedanga:chandas",
    "purana": "smriti:purana",
    "mahabharata": "smriti:itihasa:mahabharata",
    "ramayana": "smriti:itihasa:ramayana",
    "darsana": "smriti:darsana",
    "philosophy": "smriti:darsana",
    "vedanta": "smriti:darsana:vedanta",
    "mimamsa": "smriti:darsana:mimamsa",
    "samkhya": "smriti:darsana:samkhya",
    "yoga": "smriti:darsana:yoga",
    "nyaya": "smriti:darsana:nyaya",
    "vaisesika": "smriti:darsana:vaisheshika",
    "ayurveda": "smriti:upaveda:ayurveda",
    "arthasastra": "smriti:upaveda:arthashastra",
    "gandharva": "smriti:upaveda:gandharvaveda",
    "agama": "smriti:agama",
    "tantra": "smriti:agama",
}

TEXT_VEDA_OVERRIDES = {
    "aitareya": "sruti:rigveda",
    "kaushitaki": "sruti:rigveda",
    "kausitaki": "sruti:rigveda",
    "sankhayana": "sruti:rigveda",
    "satapatha": "sruti:yajurveda",
    "taittiriya": "sruti:yajurveda",
    "kathaka": "sruti:yajurveda",
    "jaiminiya": "sruti:samaveda",
    "chandogya": "sruti:samaveda",
    "tandya": "sruti:samaveda",
    "pancavimsa": "sruti:samaveda",
    "mantra": "sruti:samaveda",
    "vamsa": "sruti:samaveda",
    "gopatha": "sruti:atharvaveda",
    "mundaka": "sruti:atharvaveda",
    "mandukya": "sruti:atharvaveda",
    "prasna": "sruti:atharvaveda",
    "brihadaranyaka": "sruti:yajurveda",
    "isa": "sruti:yajurveda",
    "kena": "sruti:samaveda",
}

# Tighter Purana routing into Mahapurana Guna groups or Upapurana
PURANA_OVERRIDES = {
    # Sattva
    "vishnu": "smriti:purana:mahapurana:sattva",
    "visnu": "smriti:purana:mahapurana:sattva",
    "bhagavata": "smriti:purana:mahapurana:sattva",
    "narada": "smriti:purana:mahapurana:sattva",
    "naradiya": "smriti:purana:mahapurana:sattva",
    "garuda": "smriti:purana:mahapurana:sattva",
    "padma": "smriti:purana:mahapurana:sattva",
    "varaha": "smriti:purana:mahapurana:sattva",
    # Rajas
    "brahmanda": "smriti:purana:mahapurana:rajas",
    "brahmavaivarta": "smriti:purana:mahapurana:rajas",
    "markandeya": "smriti:purana:mahapurana:rajas",
    "bhavishya": "smriti:purana:mahapurana:rajas",
    "bhavisya": "smriti:purana:mahapurana:rajas",
    "vamana": "smriti:purana:mahapurana:rajas",
    "brahma-purana": "smriti:purana:mahapurana:rajas",
    "brahmapurana": "smriti:purana:mahapurana:rajas",
    # Tamas
    "matsya": "smriti:purana:mahapurana:tamas",
    "kurma": "smriti:purana:mahapurana:tamas",
    "linga": "smriti:purana:mahapurana:tamas",
    "shiva": "smriti:purana:mahapurana:tamas",
    "siva": "smriti:purana:mahapurana:tamas",
    "skanda": "smriti:purana:mahapurana:tamas",
    "agni": "smriti:purana:mahapurana:tamas",
}

# Tighter Darśana routing by keyword in title or heading
DARSANA_OVERRIDES = {
    "advaita": "smriti:darsana:vedanta",
    "dvaita": "smriti:darsana:vedanta",
    "visistadvaita": "smriti:darsana:vedanta",
    "vedanta": "smriti:darsana:vedanta",
    "brahmasutra": "smriti:darsana:vedanta",
    "sankara": "smriti:darsana:vedanta",
    "ramanuja": "smriti:darsana:vedanta",
    "madhva": "smriti:darsana:vedanta",
    "mimamsa": "smriti:darsana:mimamsa",
    "jaimini": "smriti:darsana:mimamsa",
    "samkhya": "smriti:darsana:samkhya",
    "sankhya": "smriti:darsana:samkhya",
    "yoga": "smriti:darsana:yoga",
    "patanjali": "smriti:darsana:yoga",
    "nyaya": "smriti:darsana:nyaya",
    "tarka": "smriti:darsana:nyaya",
    "vaisesika": "smriti:darsana:vaisheshika",
    "vaisheshika": "smriti:darsana:vaisheshika",
}

# Tighter Yajurveda Samhita split
YAJURVEDA_BRANCH_OVERRIDES = {
    "taittiriya": "sruti:yajurveda:samhita:krishna",
    "maitrayani": "sruti:yajurveda:samhita:krishna",
    "kathaka": "sruti:yajurveda:samhita:krishna",
    "katha": "sruti:yajurveda:samhita:krishna",
    "kapishthala": "sruti:yajurveda:samhita:krishna",
    "vajasaneyi": "sruti:yajurveda:samhita:shukla",
    "madhyandina": "sruti:yajurveda:samhita:shukla",
    "kanva": "sruti:yajurveda:samhita:shukla",
}

SKIP_PREFIXES = (
    "download",
    "for other formats",
    "restricted download",
    "file(s)",
    "tei-conformant",
    "analytic",
    "plain transformation",
    "converted file",
)


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def resolve_parent_id(section_heading: str, text_title: str) -> str | None:
    heading_lower = section_heading.lower()
    title_lower = text_title.lower()
    combined = f"{heading_lower} {title_lower}"

    # 1. Route Brahmanas / Aranyakas / Upanishads to the right Veda
    for layer in ("brahmana", "aranyaka", "upanishad", "upanisad"):
        if layer in heading_lower or layer in title_lower:
            norm_layer = "upanishad" if "upanis" in layer else layer
            for keyword, veda_id in TEXT_VEDA_OVERRIDES.items():
                if keyword in title_lower and veda_id.startswith("sruti:"):
                    return f"{veda_id}:{norm_layer}"

    # 2. Match base section heading
    base_node = None
    for key, node_id in SECTION_TO_NODE_ID.items():
        if key in heading_lower:
            base_node = node_id
            break

    if not base_node:
        return None

    # 3. Tighten generic buckets using title + heading keywords
    if base_node == "smriti:purana":
        if "upapurana" in combined:
            return "smriti:purana:upapurana"
        for keyword, target in PURANA_OVERRIDES.items():
            if keyword in title_lower:
                return target
        return "smriti:purana:upapurana"

    if base_node == "smriti:darsana":
        for keyword, target in DARSANA_OVERRIDES.items():
            if keyword in combined:
                return target
        return base_node

    if base_node == "sruti:yajurveda:samhita":
        for keyword, target in YAJURVEDA_BRANCH_OVERRIDES.items():
            if keyword in title_lower:
                return target
        return base_node

    return base_node


def fetch_gretil_catalog(url: str = GRETIL_INDEX_URL) -> list[dict]:
    resp = requests.get(url, headers=HEADERS, timeout=30)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    soup = BeautifulSoup(resp.text, "html.parser")

    entries = []
    current_heading = ""
    matched_headings = set()
    seen_keys = set()

    for tag in soup.find_all(["h1", "h2", "h3", "h4", "h5", "li"]):
        if tag.name in ("h1", "h2", "h3", "h4", "h5"):
            heading_text = tag.get_text(" ", strip=True)
            if heading_text:
                current_heading = heading_text
            continue

        if not current_heading:
            continue

        raw_text = tag.get_text(" ", strip=True)
        if not raw_text or raw_text.lower().startswith(SKIP_PREFIXES):
            continue

        title = re.split(
            r"\s*\(|\s*\[|Download|TEI-conformant|Restricted", raw_text, maxsplit=1
        )[0].strip(" :-|")
        if not title or len(title) < 3 or len(title) > 120:
            continue

        parent_id = resolve_parent_id(current_heading, title)
        if not parent_id:
            continue

        file_url = url
        for a in tag.find_all("a", href=True):
            href = a["href"]
            link_text = a.get_text(" ", strip=True).lower()
            if (
                any(href.lower().endswith(ext) for ext in (".xml", ".htm", ".html", ".txt"))
                or "tei" in link_text
                or "html" in link_text
                or "txt" in link_text
            ):
                file_url = (
                    href
                    if href.startswith("http")
                    else f"{url.rsplit('/', 1)[0]}/{href.lstrip('/')}"
                )
                break

        slug = slugify(title)
        if not slug or (parent_id, slug) in seen_keys:
            continue

        seen_keys.add((parent_id, slug))
        matched_headings.add(current_heading)

        entries.append(
            {
                "parent_id": parent_id,
                "title": title,
                "slug": slug,
                "section": current_heading,
                "url": file_url,
                "source": "GRETIL",
            }
        )

    print(f"GRETIL matched headings ({len(matched_headings)}): {sorted(matched_headings)[:15]}")
    return entries