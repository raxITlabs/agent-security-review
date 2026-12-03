from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings

open_settings = TransportSecuritySettings(enable_dns_rebinding_protection=False)  # EXPECT_MATCH:sign.kb.dns-rebinding-protection-disabled-mcp
safe_settings = TransportSecuritySettings(enable_dns_rebinding_protection=True, allowed_hosts=["notes.example.com"])  # EXPECT_NONE:sign.kb.dns-rebinding-protection-disabled-mcp

exposed = FastMCP("notes", host="0.0.0.0", port=8000)  # EXPECT_MATCH:sign.kb.tool-server-bound-all-interfaces-mcp
pinned = FastMCP("notes-pinned", host="0.0.0.0", transport_security=safe_settings)  # EXPECT_NONE:sign.kb.tool-server-bound-all-interfaces-mcp
local = FastMCP("notes-local", host="127.0.0.1")  # EXPECT_NONE:sign.kb.tool-server-bound-all-interfaces-mcp


@exposed.tool()
def add_note(text: str) -> str:
    return text


if __name__ == "__main__":
    local.run(transport="streamable-http")
