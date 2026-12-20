
import os

from contextforge.mcp.server import mcp


if __name__ == "__main__":
    host = os.getenv("CONTEXTFORGE_HOST", "127.0.0.1")
    port = int(os.getenv("PORT", "8000"))
    path = os.getenv("CONTEXTFORGE_MCP_PATH", "/mcp")

    mcp.run(
        transport="streamable-http",
        host=host,
        port=port,
        path=path,
        stateless_http=True,
    )
