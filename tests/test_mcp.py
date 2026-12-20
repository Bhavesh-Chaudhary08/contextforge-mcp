
import pytest
from fastmcp import Client
from contextforge.mcp.server import mcp


@pytest.mark.asyncio
async def test_mcp_tools_registered():
    async with Client(mcp) as client:
        tools = await client.list_tools()

        tool_names = {tool.name for tool in tools}

        expected_tools = {
            "health_check",
            "estimate_context_tokens",
            "analyze_context_tool",
            "optimize_context_tool",
            "detect_context_duplicates",
            "protect_context_instructions",
        }

        assert expected_tools.issubset(tool_names)


@pytest.mark.asyncio
async def test_health_check():
    async with Client(mcp) as client:
        result = await client.call_tool("health_check", {})

        assert "running successfully" in str(result).lower()
