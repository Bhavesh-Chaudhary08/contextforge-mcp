
from contextforge.core.duplicate_detector import normalize_text


def protect_instructions(
    items: list[str],
    protected_instructions: list[str]
) -> dict:
    """
    Identify protected instructions within a context.

    Protected instructions are matched using normalized text.
    """

    if not isinstance(items, list):
        raise TypeError("Items must be a list.")

    if not isinstance(protected_instructions, list):
        raise TypeError("Protected instructions must be a list.")

    if not all(isinstance(item, str) for item in items):
        raise TypeError("Every context item must be a string.")

    if not all(isinstance(item, str) for item in protected_instructions):
        raise TypeError("Every protected instruction must be a string.")

    protected_set = {
        normalize_text(instruction)
        for instruction in protected_instructions
        if normalize_text(instruction)
    }

    protected_items = []
    unprotected_items = []

    for item in items:
        normalized = normalize_text(item)

        if normalized in protected_set:
            protected_items.append(item)
        else:
            unprotected_items.append(item)

    return {
        "protected_items": protected_items,
        "unprotected_items": unprotected_items,
        "protected_count": len(protected_items),
        "unprotected_count": len(unprotected_items),
    }
