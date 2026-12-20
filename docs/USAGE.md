
# ContextForge MCP - Usage Guide

This guide explains the tools provided by ContextForge MCP and how to use them.

## Available MCP Tools

ContextForge currently exposes six MCP tools.

### 1. health_check

Checks whether the ContextForge MCP server is running.

Example request:

```text
Run the ContextForge health check.
```

### 2. estimate_context_tokens

Estimates the token count of supplied text.

Example:

```text
Estimate the tokens in this text:

Python is a programming language used for AI development.
```

Note: Token estimation currently uses a lightweight heuristic. It is not an exact model-specific tokenizer.

### 3. analyze_context_tool

Analyzes context and provides information about:

- Estimated token usage
- Token budget
- Duplicate information
- Instruction priorities
- Protected instructions
- Compression results

Example:

```text
Analyze this context:

- Never expose API keys.
- Python is used for backend development.
- Python is used for backend development.

Use a token budget of 100.
```

### 4. optimize_context_tool

Optimizes context by ranking information, removing duplicate entries, and selecting relevant items within a token budget.

Protected instructions are retained even when they cause the budget to be exceeded.

Example:

```text
Optimize this context:

- Never expose API keys.
- Python is used for backend development.
- Python is used for backend development.
- The application uses FastAPI.

Set the token budget to 50.
Protect the instruction: Never expose API keys.
```

### 5. detect_context_duplicates

Detects exact or normalized duplicate entries.

Example:

```text
Find duplicates in these entries:

- Python is useful for AI.
- Python is useful for AI!
- FastAPI is a Python framework.
```

### 6. protect_context_instructions

Identifies which supplied instructions should be protected from removal.

Example:

```text
Identify protected instructions in this context:

- Never expose API keys.
- Use Python for backend development.

Protect: Never expose API keys.
```

## Using ContextForge with Claude Desktop

1. Install ContextForge locally.
2. Configure it in Claude Desktop.
3. Restart Claude Desktop.
4. Ask Claude to use the ContextForge tools.

See [Claude Desktop Setup](CLAUDE_DESKTOP.md).

## Running the MCP Server Manually

Activate your virtual environment and run:

```powershell
python -m contextforge.mcp.server
```

This starts the local STDIO MCP server.

Keep the process running while using an MCP client connected to it.

## Python API

You can also use ContextForge directly from Python:

```python
from contextforge.core import optimize_context

items = [
    "Never expose API keys.",
    "Python is used for backend development.",
    "Python is used for backend development.",
]

result = optimize_context(
    items=items,
    max_tokens=50,
    protected_instructions=["Never expose API keys."]
)

print(result)
```

## Current Limitations

- Token counts are heuristic estimates, not exact model-specific counts.
- Duplicate detection currently focuses on exact and normalized text matches.
- Semantic similarity detection is not currently implemented.
- The MCP server currently supports local STDIO usage as the primary setup.
- A public hosted remote MCP endpoint is not currently provided.

## Contributing

Contributions, bug reports, and feature suggestions are welcome.

See the project's [GitHub repository](https://github.com/Bhavesh-Chaudhary08/contextforge-mcp).
