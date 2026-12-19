
# ContextForge MCP

**Intelligent Context Optimization Infrastructure for AI Applications and Agents.**

ContextForge is an open-source context optimization engine designed to help AI developers analyze, organize, prioritize, and compress large context inputs while preserving important information.

## Features

- Token consumption estimation
- Duplicate information detection
- Context relevance ranking
- Intelligent context compression
- Important instruction preservation
- Compression strategy comparison
- Before-and-after optimization reports

## Project Goals

ContextForge aims to provide a model-independent context optimization layer that developers can integrate into:

- AI agents
- MCP-compatible clients
- Retrieval-Augmented Generation (RAG) pipelines
- LLM-powered applications
- Custom AI assistants

## Technology Stack

- Python 3.12+
- FastMCP
- FastAPI
- Pydantic
- Pytest

## Project Structure

```text
src/contextforge/
    core/
    models/
    mcp/
    api/

tests/
examples/
docs/
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/contextforge-mcp.git
cd contextforge-mcp
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the project:

```bash
pip install -e ".[dev]"
```

## Project Status

Currently under active development.

## License

MIT License (planned).



## Context Optimization

ContextForge can rank context by priority and select relevant items
within a token budget while preserving protected instructions.

### Python Usage

```python
from contextforge.core import optimize_context

context = [
    "Python version is 3.12.",
    "Never expose API keys.",
    "Use FastAPI framework.",
    "Python version is 3.12.",
]

result = optimize_context(
    items=context,
    max_tokens=100,
    protected_instructions=[
        "Never expose API keys."
    ],
)

print(result["optimized_context"])
print("Tokens used:", result["used_tokens"])
print("Budget exceeded:", result["budget_exceeded"])
print("Remaining tokens:", result["remaining_tokens"])
```

### Features

- Priority-based context ranking
- Token-budget-aware context selection
- Protected instruction preservation
- Selected and skipped context reporting
- Budget overflow detection

**Note:** Token counts currently use a lightweight heuristic,
not an exact model-specific tokenizer.
