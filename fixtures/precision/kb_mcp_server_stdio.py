# KB-backfill: stdio MCP server with no auth is fine (no network listener).
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes")

if __name__ == "__main__":
    mcp.run(transport="stdio")  # EXPECT_NONE:sign.kb.tool-server-without-auth-mcp
    mcp.run()  # EXPECT_NONE:sign.kb.tool-server-without-auth-mcp
