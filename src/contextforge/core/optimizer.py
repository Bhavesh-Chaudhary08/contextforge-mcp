
from contextforge.core.priority_analyzer import calculate_priority


def rank_context(
    items: list[str],
    protected_instructions: list[str] | None = None,
) -> list[dict]:
    """Rank context items by priority, keeping protected instructions first."""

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

    from contextforge.core.duplicate_detector import normalize_text

    protected_set = {
        normalize_text(item)
        for item in protected_instructions
        if normalize_text(item)
    }

    ranked_items = []

    for index, item in enumerate(items):
        analysis = calculate_priority(item)

        is_protected = normalize_text(item) in protected_set

        ranked_items.append({
            "index": index,
            "text": item,
            "score": analysis["score"],
            "priority": analysis["priority"],
            "protected": is_protected,
        })

    ranked_items.sort(
        key=lambda item: (
            item["protected"],
            item["score"],
        ),
        reverse=True,
    )

    return ranked_items



from contextforge.core.token_counter import estimate_tokens



def select_context(
    ranked_items: list[dict],
    max_tokens: int,
) -> dict:
    """Select context while always preserving protected instructions."""

    if not isinstance(ranked_items, list):
        raise TypeError("Ranked items must be a list.")

    if isinstance(max_tokens, bool) or not isinstance(max_tokens, int):
        raise TypeError("max_tokens must be an integer.")

    if max_tokens <= 0:
        raise ValueError("max_tokens must be greater than zero.")

    selected_items = []
    skipped_items = []
    used_tokens = 0

    # First, preserve all protected instructions.
    protected_items = [
        item for item in ranked_items
        if item.get("protected") is True
    ]

    normal_items = [
        item for item in ranked_items
        if item.get("protected") is not True
    ]

    for item in protected_items:
        if not isinstance(item, dict) or not isinstance(item.get("text"), str):
            raise ValueError("Every ranked item must contain text.")

        selected_items.append(item)
        used_tokens += estimate_tokens(item["text"])

    # Then select normal items within the remaining budget.
    for item in normal_items:
        if not isinstance(item, dict) or not isinstance(item.get("text"), str):
            raise ValueError("Every ranked item must contain text.")

        item_tokens = estimate_tokens(item["text"])

        if used_tokens + item_tokens <= max_tokens:
            selected_items.append(item)
            used_tokens += item_tokens
        else:
            skipped_items.append(item)

    return {
        "selected_items": selected_items,
        "skipped_items": skipped_items,
        "used_tokens": used_tokens,
        "max_tokens": max_tokens,
        "remaining_tokens": max(0, max_tokens - used_tokens),
        "budget_exceeded": used_tokens > max_tokens,
    }



def optimize_context(
    items: list[str],
    max_tokens: int,
    protected_instructions: list[str] | None = None,
) -> dict:
    """Rank and select context within a token budget."""

    ranked_items = rank_context(
        items,
        protected_instructions,
    )

    selection = select_context(
        ranked_items,
        max_tokens,
    )

    optimized_context = "\n".join(
        item["text"]
        for item in selection["selected_items"]
    )

    return {
        "optimized_context": optimized_context,
        "ranking": ranked_items,
        "selected_items": selection["selected_items"],
        "skipped_items": selection["skipped_items"],
        "used_tokens": selection["used_tokens"],
        "max_tokens": selection["max_tokens"],
        "remaining_tokens": selection["remaining_tokens"],
        "budget_exceeded": selection["budget_exceeded"],
    }
