# KB-backfill (sdk group): Google ADK guardrail callbacks and tool confirmation.
from google.adk.agents import Agent, LlmAgent
from google.adk.tools import FunctionTool


def screen_request(callback_context, llm_request):
    return None


def screen_response(callback_context, llm_response):
    return None


def check_tool(tool, args, tool_context):
    return None


def transfer_funds(account: str, amount: float) -> dict:
    """Move money between accounts."""
    return {"ok": True}


guarded_in = LlmAgent(name="support", model="gemini-2.5-flash", before_model_callback=screen_request)  # EXPECT_MATCH:stop.pos.kb.input-guardrail-google-adk
no_in = LlmAgent(name="support", model="gemini-2.5-flash", before_model_callback=None)  # EXPECT_NONE:stop.pos.kb.input-guardrail-google-adk
guarded_out = Agent(name="writer", model="gemini-2.5-flash", after_model_callback=screen_response)  # EXPECT_MATCH:stop.pos.kb.output-guardrail-google-adk
no_out = Agent(name="writer", model="gemini-2.5-flash", before_model_callback=screen_request)  # EXPECT_NONE:stop.pos.kb.output-guardrail-google-adk
tool_gate = Agent(name="ops", model="gemini-2.5-flash", before_tool_callback=check_tool)  # EXPECT_MATCH:stop.pos.kb.tool-policy-gate-google-adk
after_only = Agent(name="ops", model="gemini-2.5-flash", after_tool_callback=check_tool)  # EXPECT_NONE:stop.pos.kb.tool-policy-gate-google-adk

confirmed = FunctionTool(transfer_funds, require_confirmation=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-google-adk
unconfirmed = FunctionTool(transfer_funds, require_confirmation=False)  # EXPECT_NONE:stop.pos.kb.human-approval-google-adk
default_tool = FunctionTool(transfer_funds)  # EXPECT_NONE:stop.pos.kb.human-approval-google-adk
