# KB-backfill: a ShellTool from another SDK must not be read as LangChain's.
# Found on a real repo: the OpenAI Agents SDK exports its own ShellTool.
from agents import Agent, ShellTool
from mcp.client.sse import sse_client


def run(request):
    return ""


shell = ShellTool(executor=run)  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-langchain


async def connect(host):
    async with sse_client(f"http://{host}/sse") as s:  # EXPECT_NONE:sign.kb.agent-link-without-tls-mcp
        pass
