
from contextforge.core.token_counter import estimate_tokens


def analyze_budget(text: str, max_tokens: int) -> dict:

    """
    Analyze context usage against a token budget.
    """

    if not isinstance(text, str):
        raise TypeError("Text must be a string.")

    if not isinstance(max_tokens, int) or isinstance(max_tokens, bool):
        raise TypeError("max_tokens must be an integer.")

    if max_tokens <= 0:
        raise ValueError("max_tokens must be greater thaan zero.")

    used_tokens = estimate_tokens(text)
    remaining_tokens = max(0, max_tokens-used_tokens)

    usage_percentage = round((used_tokens/max_tokens)*100,2)

    return {
        "used_tokens": used_tokens,
        "max_tokens": max_tokens,
        "remaining_tokens": remaining_tokens,
        "usage_percentage": usage_percentage,
        "exceeded_budget": used_tokens > max_tokens
    }
