
import re
from collections import defaultdict


def normalize_text(text: str) -> str:

    """
    Normalize text for duplicate comparison.
    """

    text = text.lower().strip()

    # Remove unnecesary punctuation
    text = re.sub(r"[^\w\s]", "", text)

    # Normalize multiple spaces.
    text = re.sub(r"\s+", " ", text)

    return text


def detect_duplicates(items: list[str]) -> dict:
    
    """
    Detect exact and normalized duplicate information.
    """

    if not isinstance(items, list):
        raise TypeError("Items must be a list.")

    if not all(isinstance(item, str) for item in items):
        raise TypeError("Every item must be a string.")

    groups = defaultdict(list)

    for index, item in enumerate(items):
        normalized = normalize_text(item)

        if normalized:
            groups[normalized].append({
                "index": index,
                "text": item
            })

    duplicates = []

    for group in groups.values():
        if len(group) > 1:
            duplicates.append({
                "count": len(group),
                "items": group
            })

    return {
        "total_items": len(items),
        "unique_items": len(groups),
        "duplicate_groups": len(duplicates),
        "duplicates": duplicates
    }
