# Precision fixtures for KB-backfill Agno rules.
from pathlib import Path

from agno.agent import Agent
from agno.guardrails import PIIDetectionGuardrail, PromptInjectionGuardrail
from agno.models.openai import OpenAIChat
from agno.team import Team
from agno.tools import tool
from agno.tools.python import PythonTools
from agno.tools.shell import ShellTools
from agno.tools.yfinance import YFinanceTools


@tool(requires_confirmation=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-agno
def delete_record(record_id: str) -> str:
    """Delete a record by id."""
    return f"deleted {record_id}"


@tool(show_result=True)  # EXPECT_NONE:stop.pos.kb.human-approval-agno
def lookup(record_id: str) -> str:
    """Look up a record by id."""
    return record_id


coder = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[PythonTools(base_dir=Path("tmp/python"))],  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-agno
    tool_call_limit=5,  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-agno
)
ops = Agent(
    model=OpenAIChat(id="gpt-4o"),
    tools=[ShellTools(requires_confirmation_tools=["run_shell_command"])],  # EXPECT_MATCH:stop.pos.kb.human-approval-agno
)
ops_tools = ShellTools()  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-agno
finance = YFinanceTools()  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-agno
no_confirm = ShellTools(requires_confirmation_tools=[])  # EXPECT_NONE:stop.pos.kb.human-approval-agno

unbounded = Agent(model=OpenAIChat(id="gpt-4o"), tools=[finance])  # EXPECT_NONE:scope.pos.kb.agent-loop-bounded-agno

noisy = Agent(model=OpenAIChat(id="gpt-4o"), debug_mode=True)  # EXPECT_MATCH:stop.kb.secret-in-logs-agno
quiet = Agent(model=OpenAIChat(id="gpt-4o"), debug_mode=False)  # EXPECT_NONE:stop.kb.secret-in-logs-agno
noisy_team = Team(members=[coder, ops], debug_mode=True, tool_call_limit=10)  # EXPECT_MATCH:stop.kb.secret-in-logs-agno

guarded = Agent(
    model=OpenAIChat(id="gpt-4o"),
    pre_hooks=[PromptInjectionGuardrail(), PIIDetectionGuardrail()],  # EXPECT_MATCH:stop.pos.kb.input-guardrail-agno
)
unguarded = Agent(model=OpenAIChat(id="gpt-4o"), pre_hooks=[])  # EXPECT_NONE:stop.pos.kb.input-guardrail-agno
