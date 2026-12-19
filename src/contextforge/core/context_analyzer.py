
from contextforge.core.budget_analyzer import analyze_budget
from contextforge.core.duplicate_detector import detect_duplicates
from contextforge.core.priority_analyzer import calculate_priority
from contextforge.core.context_compressor import compress_context
from contextforge.core.instruction_protector import protect_instructions


def analyze_context(
    items: list[str],
    max_tokens: int,
    protected_instructions: list[str] | None = None,
) -> dict:
    """Run all context analysis modules together."""

    if not isinstance(items, list):
        raise TypeError("Items must be a list.")

    if not all(isinstance(item, str) for item in items):
        raise TypeError("Every item must be a string.")

    if protected_instructions is None:
        protected_instructions = []

    if not isinstance(protected_instructions, list):
        raise TypeError("Protected instructions must be a list.")

    if not all(isinstance(item, str) for item in protected_instructions):
        raise TypeError("Every protected instruction must be a string.")

    context = "\n".join(items)

    budget = analyze_budget(context, max_tokens)
    duplicates = detect_duplicates(items)

    priorities = [
        calculate_priority(item)
        for item in items
    ]

    protection = protect_instructions(
        items,
        protected_instructions,
    )

    compression = compress_context(
        items,
        protected_instructions=protected_instructions,
    )

    return {
        "context_analysis": {
            "total_items": len(items),
            "max_tokens": max_tokens,
        },
        "budget": budget,
        "duplicates": duplicates,
        "priorities": priorities,
        "protection": protection,
        "compression": compression,
    }
