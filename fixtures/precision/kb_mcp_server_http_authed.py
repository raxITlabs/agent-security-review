# KB-backfill: same server with auth configured, and a stdio server. Neither may fire.
from mcp.server.fastmcp import FastMCP
from myapp.auth import verifier, settings

mcp = FastMCP("notes", token_verifier=verifier, auth=settings)


@mcp.tool()
def read_note(name: str) -> str:
    """Read a note."""
    return name


if __name__ == "__main__":
    mcp.run(transport="streamable-http")  # EXPECT_NONE:sign.kb.tool-server-without-auth-mcp
