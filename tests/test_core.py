
from contextforge.core.token_counter import estimate_tokens, count_characters
from contextforge.core.budget_analyzer import analyze_budget
from contextforge.core.duplicate_detector import detect_duplicates
from contextforge.core.priority_analyzer import calculate_priority
from contextforge.core.context_compressor import compress_context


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
