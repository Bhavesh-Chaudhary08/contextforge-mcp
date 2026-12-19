
import re


CRITICAL_KEYWORDS = [
    "never",
    "must",
    "always",
    "important",
    "critical",
    "security",
    "password",
    "api key",
    "secret",
    "do not",
    "must not",
]

TECHNICAL_KEYWORDS = [
    "python",
    "database",
    "framework",
    "api",
    "server",
    "model",
    "architecture",
    "configuration",
]


def calculate_priority(text: str) -> dict:
    """
    Calculate a basic rule-based priority score.
    """

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    normalized = text.lower()

    critical_matches = []

    for keyword in CRITICAL_KEYWORDS:
        pattern = r"\b" + re.escape(keyword) + r"s?\b"

        if re.search(pattern, normalized):
            critical_matches.append(keyword)

    technical_matches = [
        keyword
        for keyword in TECHNICAL_KEYWORDS
        if re.search(r"\b" + re.escape(keyword) + r"\b", normalized)
    ]

    score = 1 + len(critical_matches) * 3
    score += len(technical_matches) * 2

    score = min(score, 10)

    if score >= 7:
        priority = "high"
    elif score >= 4:
        priority = "medium"
    else:
        priority = "low"

    return {
        "text": text,
        "score": score,
        "priority": priority,
        "matched_critical_keywords": critical_matches,
        "matched_technical_keywords": technical_matches,
    }
