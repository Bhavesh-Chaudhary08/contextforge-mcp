
import pytest
import httpx2

from contextlib import asynccontextmanager

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

from contextforge.mcp.server import mcp


def create_http_client():
    app = mcp.http_app(
        path="/mcp",
        transport="streamable-http",
        stateless_http=True,
    )

    @asynccontextmanager
    async def app_with_lifespan():
        async with app.lifespan(app):
            yield

    def httpx_client_factory(**kwargs):
        return httpx2.AsyncClient(
            transport=httpx2.ASGITransport(app=app),
            **kwargs,
        )

    transport = StreamableHttpTransport(
        url="http://testserver/mcp",
        httpx_client_factory=httpx_client_factory,
    )

    client = Client(transport)

    return client, app_with_lifespan


@pytest.mark.asyncio
async def test_http_mcp_connection_and_tools():
    client, lifespan = create_http_client()

    async with lifespan():
        async with client:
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

            result = await client.call_tool("health_check", {})

            assert not result.is_error
            assert "running successfully" in str(result.data).lower()


@pytest.mark.asyncio
async def test_http_optimize_context():
    client, lifespan = create_http_client()

    async with lifespan():
        async with client:
            result = await client.call_tool(
                "optimize_context_tool",
                {
                    "items": [
                        "Never expose API keys.",
                        "Python is used for backend development.",
                        "Never expose API keys.",
                        "The application uses FastAPI.",
                    ],
                    "max_tokens": 20,
                    "protected_instructions": [
                        "Never expose API keys."
                    ],
                },
            )

            assert not result.is_error

            data = result.data

            assert "Never expose API keys." in data["optimized_context"]
            assert data["used_tokens"] <= 20
            assert data["budget_exceeded"] is False

            protected_items = [
                item for item in data["selected_items"]
                if item["protected"]
            ]

            assert len(protected_items) == 2
