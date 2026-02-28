import re

GITHUB_PATTERN = re.compile(
    r"https?://github\.com/[a-zA-Z0-9_.\-]+/[a-zA-Z0-9_.\-]+",
    re.IGNORECASE,
)


def extract_github_links(text):
    """Finds all GitHub repository links in a given text."""
    matches = GITHUB_PATTERN.findall(text)
    # Deduplicate, preserve order
    seen = set()
    unique = []
    for m in matches:
        clean = m.rstrip(".,);")
        if clean not in seen:
            seen.add(clean)
            unique.append(clean)
    return unique


def get_github_link(paper):
    """
    Checks abstract for a GitHub link.
    Returns the first found link or None.
    """
    links = extract_github_links(paper.get("abstract", ""))
    return links[0] if links else None
