
# ContextForge MCP

**Intelligent Context Optimization Infrastructure for AI Applications and Agents.**

ContextForge is an open-source context optimization engine that helps developers analyze, organize, prioritize, and compress context supplied to AI applications and agents.

## Features

- Token consumption estimation
- Duplicate information detection
- Context priority analysis
- Token-budget-aware context optimization
- Important instruction preservation
- Context compression reports
- MCP tools for AI assistants and compatible clients

## Technology Stack

- Python 3.12+
- FastMCP
- Pydantic
- Pytest

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Bhavesh-Chaudhary08/contextforge-mcp.git
cd contextforge-mcp
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Install ContextForge

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

## Run the MCP Server

Start the local MCP server:

```bash
python -m contextforge.mcp.server
```

The server uses STDIO transport and can be connected to MCP-compatible clients.

See [Claude Desktop Setup](docs/CLAUDE_DESKTOP.md) for configuration instructions.

## Python Usage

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
    protected_instructions=["Never expose API keys."]
)

print(result["optimized_context"])
print("Tokens used:", result["used_tokens"])
print("Budget exceeded:", result["budget_exceeded"])
```

## Project Structure

```text
src/contextforge/
    core/
    mcp/
    api/
    models/

tests/
docs/
examples/
scripts/
```

## Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [Claude Desktop Setup](docs/CLAUDE_DESKTOP.md)
- [Usage Guide](docs/USAGE.md)

## Important Note

Token estimation currently uses a lightweight heuristic and is not an exact model-specific tokenizer.

ContextForge is currently under active development.

## License

MIT License. See [LICENSE](LICENSE).
