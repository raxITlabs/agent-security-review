import { randomUUID } from "node:crypto";
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { SSEServerTransport } from "@modelcontextprotocol/sdk/server/sse.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { SSEClientTransport } from "@modelcontextprotocol/sdk/client/sse.js";

const server = new McpServer({ name: "notes", version: "1.0.0" });

export function openTransport() {
  const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: () => randomUUID(), enableDnsRebindingProtection: false }); // EXPECT_MATCH:sign.kb.dns-rebinding-protection-disabled-mcp-ts
  return transport;
}

export function guardedTransport() {
  const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: () => randomUUID(), enableDnsRebindingProtection: true, allowedHosts: ["127.0.0.1:3000"] }); // EXPECT_MATCH:sign.pos.kb.dns-rebinding-protection-mcp-ts
  return transport;
}

export function plainTransport() {
  const transport = new StreamableHTTPServerTransport({ sessionIdGenerator: undefined }); // EXPECT_NONE:sign.kb.dns-rebinding-protection-disabled-mcp-ts
  return transport;
}

export function legacySse(res: any) {
  const t = new SSEServerTransport("/messages", res, { enableDnsRebindingProtection: true, allowedHosts: ["localhost:3000"] }); // EXPECT_NONE:sign.kb.dns-rebinding-protection-disabled-mcp-ts
  return t;
}

export async function connectRemote() {
  const transport = new StreamableHTTPClientTransport(new URL("http://tools.internal.example.com/mcp")); // EXPECT_MATCH:sign.kb.agent-link-without-tls-mcp-ts
  const sse = new SSEClientTransport(new URL("http://10.0.4.12:8080/sse")); // EXPECT_MATCH:sign.kb.agent-link-without-tls-mcp-ts
  return [transport, sse];
}

export async function connectSafe(port: number) {
  const tls = new StreamableHTTPClientTransport(new URL("https://tools.example.com/mcp")); // EXPECT_NONE:sign.kb.agent-link-without-tls-mcp-ts
  const local = new StreamableHTTPClientTransport(new URL("http://localhost:3000/mcp")); // EXPECT_NONE:sign.kb.agent-link-without-tls-mcp-ts
  const dyn = new SSEClientTransport(new URL(`http://${process.env.MCP_HOST}/sse`)); // EXPECT_NONE:sign.kb.agent-link-without-tls-mcp-ts
  return [tls, local, dyn, port, server];
}
