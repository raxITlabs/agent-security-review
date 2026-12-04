from google.adk import StreamableHTTPServerParams, configure_ssl_verify

agent_link = StreamableHTTPServerParams(url="https://peer-agent.internal/mcp")
configure_ssl_verify(agent_link, ssl_verify=False)
