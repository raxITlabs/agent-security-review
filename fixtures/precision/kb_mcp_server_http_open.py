# KB-backfill: MCP server over HTTP with no auth configured (patterns PAT-59347abc0007, PAT-81f418da0237).
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("notes")


@mcp.tool()
def read_note(name: str) -> str:
    """Read a note."""
    return name


if __name__ == "__main__":
    mcp.run(transport="streamable-http")  # EXPECT_MATCH:sign.kb.tool-server-without-auth-mcp
