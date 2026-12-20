
# ContextForge MCP - Installation Guide

This guide explains how to install and run ContextForge MCP locally.

## Requirements

- Python 3.12 or newer
- Git
- pip
- An MCP-compatible client (optional)

## 1. Clone the Repository

```bash
git clone https://github.com/Bhavesh-Chaudhary08/contextforge-mcp.git
cd contextforge-mcp
```

## 2. Create a Virtual Environment

```bash
python -m venv .venv
```

## 3. Activate the Environment

### Windows (PowerShell)

```powershell
.\.venv\Scripts\Activate.ps1
```

If script execution is restricted, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## 4. Install Dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install ContextForge in editable mode:

```bash
pip install -e ".[dev]"
```

## 5. Verify Installation

Check the package version:

```bash
python -c "import contextforge; print(contextforge.__version__)"
```

Expected output:

```text
0.1.0
```

## 6. Run Tests

Run the complete test suite:

```bash
pytest -v
```

All tests should pass before using the server.

## 7. Start the Local MCP Server

Run:

```bash
python -m contextforge.mcp.server
```

The server starts using STDIO transport.

Keep the terminal process running while your MCP client uses ContextForge.

## 8. Next Steps

- Configure Claude Desktop using [CLAUDE_DESKTOP.md](CLAUDE_DESKTOP.md).
- Explore features using [USAGE.md](USAGE.md).
- Explore the source code under `src/contextforge/`.

## Troubleshooting

### Python not found

Check your installation:

```bash
python --version
```

Install Python 3.12 or newer if required.

### Package import errors

Make sure the virtual environment is activated and dependencies are installed:

```bash
pip install -e ".[dev]"
```

### Tests fail

Run:

```bash
pytest -v
```

Review the error messages before starting the MCP server.
