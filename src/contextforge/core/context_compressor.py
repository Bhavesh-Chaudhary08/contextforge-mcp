
from contextforge.core.duplicate_detector import normalize_text
from contextforge.core.token_counter import estimate_tokens


def compress_context(
    items: list[str],
    protected_instructions: list[str] | None = None
) -> dict:
    """
    Compress context by removing unprotected duplicates.

    Protected instructions are always preserved,
    including repeated occurrences.
    """

    if not isinstance(items, list):
        raise TypeError("Items must be a list.")

    if not all(isinstance(item, str) for item in items):
        raise TypeError("Every item must be a string.")

    if protected_instructions is None:
        protected_instructions = []

    if not isinstance(protected_instructions, list):
        raise TypeError("Protected instructions must be a list.")

    if not all(
        isinstance(item, str)
        for item in protected_instructions
    ):
        raise TypeError("Every protected instruction must be a string.")

    protected_set = {
        normalize_text(instruction)
        for instruction in protected_instructions
        if normalize_text(instruction)
    }

    original_context = "\n".join(items)

    seen = set()
    compressed_items = []
    protected_count = 0

    for item in items:
        normalized = normalize_text(item)

        if not normalized:
            continue

        if normalized in protected_set:
            compressed_items.append(item)
            protected_count += 1

        elif normalized not in seen:
            seen.add(normalized)
            compressed_items.append(item)

    compressed_context = "\n".join(compressed_items)

    original_tokens = estimate_tokens(original_context)
    compressed_tokens = estimate_tokens(compressed_context)

    tokens_saved = original_tokens - compressed_tokens

    compression_percentage = (
        round((tokens_saved / original_tokens) * 100, 2)
        if original_tokens > 0
        else 0
    )

    return {
        "original_context": original_context,
        "compressed_context": compressed_context,
        "original_items": len(items),
        "compressed_items": len(compressed_items),
        "protected_items": protected_count,
        "original_tokens": original_tokens,
        "compressed_tokens": compressed_tokens,
        "tokens_saved": tokens_saved,
        "compression_percentage": compression_percentage,
    }
