
from contextforge.core.token_counter import estimate_tokens, count_characters
from contextforge.core.budget_analyzer import analyze_budget
from contextforge.core.duplicate_detector import detect_duplicates
from contextforge.core.priority_analyzer import calculate_priority
from contextforge.core.context_compressor import compress_context
from contextforge.core.context_analyzer import analyze_context
from contextforge.core.instruction_protector import protect_instructions
from contextforge.core.optimizer import (
    rank_context,
    select_context,
    optimize_context,
)

def test_token_counter():
    assert estimate_tokens("Hello world") == 2
    assert estimate_tokens("") == 0
    assert count_characters("Hello") == 5


def test_budget_analyzer():
    result = analyze_budget("Hello world", 100)

    assert result["used_tokens"] == 2
    assert result["remaining_tokens"] == 98
    assert result["usage_percentage"] == 2.0
    assert result["exceeded_budget"] is False


def test_budget_exceeded():
    result = analyze_budget("Hello world", 1)

    assert result["exceeded_budget"] is True
    assert result["remaining_tokens"] == 0


def test_duplicate_detector():
    items = [
        "Python version is 3.12.",
        "Python version is 3.12",
        "FastAPI is used.",
    ]

    result = detect_duplicates(items)

    assert result["total_items"] == 3
    assert result["unique_items"] == 2
    assert result["duplicate_groups"] == 1


def test_priority_analyzer():
    high = calculate_priority("Never expose API keys.")
    low = calculate_priority("I like blue websites.")

    assert high["priority"] == "high"
    assert low["priority"] == "low"


def test_context_compressor():
    items = [
        "Python version is 3.12.",
        "Python version is 3.12",
        "FastAPI is used.",
    ]

    result = compress_context(items)

    assert result["original_items"] == 3
    assert result["compressed_items"] == 2
    assert result["tokens_saved"] > 0


def test_compressor_without_duplicates():
    result = compress_context(["Python", "FastAPI", "MySQL"])

    assert result["compressed_items"] == 3
    assert result["tokens_saved"] == 0
    assert result["compression_percentage"] == 0



def test_unified_context_analyzer():
    items = [
        "Never expose API keys.",
        "Python version is 3.12.",
        "Python version is 3.12",
    ]

    result = analyze_context(items, 100)

    assert result["context_analysis"]["total_items"] == 3

    assert result["budget"]["max_tokens"] == 100

    assert result["duplicates"]["duplicate_groups"] == 1

    assert result["priorities"][0]["priority"] == "high"

    assert result["compression"]["compressed_items"] == 2



def test_protected_compression():
    items = [
        "Never expose API keys.",
        "Python version is 3.12.",
        "Python version is 3.12.",
        "Never expose API keys.",
    ]

    result = compress_context(
        items,
        protected_instructions=["Never expose API keys."]
    )

    assert result["original_items"] == 4
    assert result["compressed_items"] == 3
    assert result["protected_items"] == 2

    assert result["compressed_context"].count(
        "Never expose API keys."
    ) == 2


def test_instruction_protector():
    items = [
        "Never expose API keys.",
        "Python version is 3.12.",
    ]

    result = protect_instructions(
        items,
        ["Never expose API keys."]
    )

    assert result["protected_count"] == 1
    assert result["unprotected_count"] == 1



def test_rank_context():
    items = [
        "Python version is 3.12.",
        "Never expose API keys.",
        "Use FastAPI framework.",
    ]

    result = rank_context(
        items,
        ["Python version is 3.12."]
    )

    assert result[0]["protected"] is True
    assert result[0]["text"] == "Python version is 3.12."
    assert result[1]["text"] == "Never expose API keys."


def test_select_context():
    ranked_items = [
        {"text": "Never expose API keys.", "protected": True},
        {"text": "Use FastAPI framework.", "protected": False},
    ]

    result = select_context(ranked_items, 10)

    assert len(result["selected_items"]) == 2
    assert result["used_tokens"] <= 10
    assert result["budget_exceeded"] is False


def test_optimize_context_protected_instructions():
    items = [
        "Never expose API keys.",
        "Use FastAPI framework.",
        "Python version is 3.12.",
    ]

    result = optimize_context(
        items,
        2,
        ["Never expose API keys.", "Python version is 3.12."]
    )

    assert len(result["selected_items"]) == 2
    assert len(result["skipped_items"]) == 1
    assert result["budget_exceeded"] is True
    assert result["remaining_tokens"] == 0
