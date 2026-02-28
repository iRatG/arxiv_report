import json
import os

SEEN_FILE = os.path.join(os.path.dirname(__file__), "seen_papers.json")


def load_seen():
    """Returns set of already processed paper IDs."""
    if not os.path.exists(SEEN_FILE):
        return set()
    with open(SEEN_FILE, "r", encoding="utf-8") as f:
        return set(json.load(f))


def save_seen(seen_ids):
    """Saves set of paper IDs to disk."""
    with open(SEEN_FILE, "w", encoding="utf-8") as f:
        json.dump(list(seen_ids), f)


def mark_seen(paper_id, seen_ids):
    """Adds paper_id to seen set and saves."""
    seen_ids.add(paper_id)
    save_seen(seen_ids)
