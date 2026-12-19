
import re


def estimate_tokens(text: str) -> int:
    """
    Estimate token count using a lightweight heuristic.

    This is not an exact model-specific tokenizer.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        return 0

    tokens = re.findall(r"\w+|[^\w\s]", text, re.UNICODE)

    estimated_count = 0

    for token in tokens:
        if token.isalnum():
            estimated_count += 1
        else:
            estimated_count += 1

    return estimated_count


def count_characters(text: str) -> int:
    """Return total character count."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    return len(text)
