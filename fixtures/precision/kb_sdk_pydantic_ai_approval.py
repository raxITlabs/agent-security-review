# KB-backfill (sdk group): Pydantic AI human approval on tools (D003.4).
from pydantic_ai import Agent, DeferredToolRequests, RunContext, Tool

agent = Agent("openai:gpt-5", output_type=[str, DeferredToolRequests])


@agent.tool(requires_approval=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-pydantic-ai
def delete_file(ctx: RunContext[None], path: str) -> str:
    return path


@agent.tool_plain(requires_approval=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-pydantic-ai
def send_email(to: str, body: str) -> str:
    return to


@agent.tool_plain  # EXPECT_NONE:stop.pos.kb.human-approval-pydantic-ai
def get_time() -> str:
    return "now"


@agent.tool(retries=2)  # EXPECT_NONE:stop.pos.kb.human-approval-pydantic-ai
def read_file(ctx: RunContext[None], path: str) -> str:
    return path


def wipe(path: str) -> str:
    return path


wipe_tool = Tool(wipe, requires_approval=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-pydantic-ai
safe_tool = Tool(wipe, requires_approval=False)  # EXPECT_NONE:stop.pos.kb.human-approval-pydantic-ai
