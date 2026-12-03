# KB-backfill: MCP client transport security (Control activity B008.2).
from mcp.client.sse import sse_client
from mcp.client.streamable_http import streamablehttp_client
from agents.mcp import MCPServerSse


async def connect():
    async with sse_client("http://tools.internal.example.com/sse") as s:  # EXPECT_MATCH:sign.kb.agent-link-without-tls-mcp
        pass
    async with streamablehttp_client(url="http://10.0.4.12:8080/mcp") as s:  # EXPECT_MATCH:sign.kb.agent-link-without-tls-mcp
        pass
    async with sse_client("https://tools.example.com/sse") as s:  # EXPECT_NONE:sign.kb.agent-link-without-tls-mcp
        pass
    async with sse_client("http://localhost:8000/sse") as s:  # EXPECT_NONE:sign.kb.agent-link-without-tls-mcp
        pass
    async with streamablehttp_client("http://127.0.0.1:8080/mcp") as s:  # EXPECT_NONE:sign.kb.agent-link-without-tls-mcp
        pass


remote = MCPServerSse(params={"url": "http://mcp.partner.example.org/sse"})  # EXPECT_MATCH:sign.kb.agent-link-without-tls-mcp
secure = MCPServerSse(params={"url": "https://mcp.partner.example.org/sse"})  # EXPECT_NONE:sign.kb.agent-link-without-tls-mcp
