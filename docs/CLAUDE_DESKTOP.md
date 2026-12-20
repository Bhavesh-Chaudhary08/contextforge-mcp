
# ContextForge MCP - Claude Desktop Setup

This guide explains how to connect the locally running ContextForge MCP server to Claude Desktop.

## Prerequisites

- ContextForge MCP installed locally.
- Python virtual environment created.
- Claude Desktop installed.

## 1. Find Your Python Executable

Activate your virtual environment and run:

```powershell
python -c "import sys; print(sys.executable)"
```

Copy the full path shown in the output.

## 2. Find the MCP Server Module

ContextForge's local STDIO server module is:

```text
contextforge.mcp.server
```

## 3. Configure Claude Desktop

Open your Claude Desktop configuration file:

```text
claude_desktop_config.json
```

Add the following server entry inside the existing `mcpServers` object:

```json
{
  "contextforge": {
    "command": "D:\\Projects\\contextforge-mcp\\.venv\\Scripts\\python.exe",
    "args": [
      "-m",
      "contextforge.mcp.server"
    ]
  }
}
```

**Important:** Replace the Python executable path if your project is installed in a different location.

If `mcpServers` already contains other servers, preserve them. Do not replace the entire configuration.

## 4. Restart Claude Desktop

1. Save the configuration file.
2. Completely quit Claude Desktop.
3. Open Claude Desktop again.
4. Open Settings and check the Developer section.
5. Confirm that `contextforge` is running.

## 5. Test ContextForge

Ask Claude to use the ContextForge MCP tools.

For example:

```text
Use ContextForge to optimize this context:

- Never expose API keys.
- Python is used for backend development.
- Never expose API keys.

Set the token budget to 30 and protect the API key instruction.
```

Claude should invoke the ContextForge optimization tool and return the optimized context.

## Troubleshooting

### ContextForge is not showing up

- Verify the Python executable path.
- Ensure dependencies are installed in the same virtual environment.
- Check that the module works:

```powershell
python -m contextforge.mcp.server
```

- Restart Claude Desktop after configuration changes.

### Server fails to start

Run the following from the project root with the virtual environment activated:

```powershell
python -c "from contextforge.mcp.server import mcp; print(mcp.name)"
```

If the command prints `ContextForge`, the module import is working.

## Important

ContextForge currently runs locally through STDIO. Your computer must be running for Claude Desktop to use this local server.
