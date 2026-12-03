# KB-backfill (sdk group): same keyword names in a non-ADK library must not fire the ADK rules.
from myframework.agents import Agent


def hook(*args):
    return None


other = Agent(name="x", before_model_callback=hook, after_model_callback=hook, before_tool_callback=hook)  # EXPECT_NONE:stop.pos.kb.input-guardrail-google-adk
other_out = Agent(name="y", after_model_callback=hook)  # EXPECT_NONE:stop.pos.kb.output-guardrail-google-adk
other_tool = Agent(name="z", before_tool_callback=hook)  # EXPECT_NONE:stop.pos.kb.tool-policy-gate-google-adk
