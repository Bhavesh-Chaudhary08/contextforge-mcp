
import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:

        print("Connected to ContextForge HTTP server!")

        tools = await client.list_tools()

        print("\nRegistered MCP tools:")
        for tool in tools:
            print("-", tool.name)

        # Health check
        result = await client.call_tool("health_check", {})

        print("\nHealth check response:")
        print(result)

        # Context optimization test
        optimization_result = await client.call_tool(
            "optimize_context_tool",
            {
                "items": [
                    "Never expose API keys.",
                    "Python is used for backend development.",
                    "Never expose API keys.",
                    "The application uses FastAPI.",
                    "The project uses PostgreSQL.",
                ],
                "max_tokens": 20,
                "protected_instructions": [
                    "Never expose API keys."
                ],
            },
        )

        print("\nOptimization result:")
        print(optimization_result)


if __name__ == "__main__":
    asyncio.run(main())
