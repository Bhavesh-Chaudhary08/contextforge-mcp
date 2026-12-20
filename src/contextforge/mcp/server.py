
from fastmcp import FastMCP
from contextforge.core.token_counter import estimate_tokens
from contextforge.core.context_analyzer import analyze_context
from contextforge.core.optimizer import optimize_context
from contextforge.core.duplicate_detector import detect_duplicates
from contextforge.core.instruction_protector import protect_instructions

mcp = FastMCP(
    "ContextForge",
    instructions=(
        "ContextForge is an intelligent context optimization server. "
        "It helps developers analyze, rank, and optimize LLM context."
    ),
)


@mcp.tool
def health_check() -> str:
    """Check whether the ContextForge MCP server is running."""
    return "ContextForge MCP Server is running successfully!"



@mcp.tool
def estimate_context_tokens(text: str) -> dict:
    """
    Estimate the token count of supplied context text.

    Note: This uses a lightweight heuristic,
    not an exact model-specific tokenizer.
    """
    token_count = estimate_tokens(text)

    return {
        "estimated_tokens": token_count,
        "characters": len(text),
        "method": "heuristic",
    }



@mcp.tool
def analyze_context_tool(
    items: list[str],
    max_tokens: int,
    protected_instructions: list[str] | None = None,
) -> dict:
    """
    Analyze context budget, duplicates, priorities,
    protected instructions, and compression.
    """
    return analyze_context(
        items=items,
        max_tokens=max_tokens,
        protected_instructions=protected_instructions,
    )



@mcp.tool
def optimize_context_tool(
    items: list[str],
    max_tokens: int,
    protected_instructions: list[str] | None = None,
) -> dict:
    """
    Optimize context using priority ranking and token budget selection.
    Protected instructions are preserved even if the budget is exceeded.
    """
    return optimize_context(
        items=items,
        max_tokens=max_tokens,
        protected_instructions=protected_instructions,
    )



@mcp.tool
def detect_context_duplicates(items: list[str]) -> dict:
    """
    Detect duplicate or repeated context entries.
    """
    return detect_duplicates(items)


@mcp.tool
def protect_context_instructions(
    items: list[str],
    protected_instructions: list[str],
) -> dict:
    """
    Identify and separate protected instructions from normal context.
    """
    return protect_instructions(
        items=items,
        protected_instructions=protected_instructions,
    )


if __name__ == "__main__":
    mcp.run()
