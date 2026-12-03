# KB-backfill positive-evidence rules: guardrails (B002.4, B005.1, C005.3, C007.2) and human approval (D003.4).
from agents import Agent, InputGuardrail, OutputGuardrail
from crewai import Task
from langgraph.graph import StateGraph


def check_in(ctx, agent, text): ...
def check_out(ctx, agent, output): ...


guarded = Agent(name="support", instructions="help", input_guardrails=[InputGuardrail(guardrail_function=check_in)])  # EXPECT_MATCH:stop.pos.kb.input-guardrail-openai-agents
empty_in = Agent(name="support", instructions="help", input_guardrails=[])  # EXPECT_NONE:stop.pos.kb.input-guardrail-openai-agents
bare = Agent(name="support", instructions="help")  # EXPECT_NONE:stop.pos.kb.input-guardrail-openai-agents

out_guarded = Agent(name="writer", instructions="write", output_guardrails=[OutputGuardrail(guardrail_function=check_out)])  # EXPECT_MATCH:stop.pos.kb.output-guardrail-openai-agents
out_bare = Agent(name="writer", instructions="write", input_guardrails=[InputGuardrail(guardrail_function=check_in)])  # EXPECT_NONE:stop.pos.kb.output-guardrail-openai-agents

builder = StateGraph(dict)
paused = builder.compile(checkpointer=None, interrupt_before=["run_tools"])  # EXPECT_MATCH:stop.pos.kb.human-approval-langgraph
free = builder.compile(checkpointer=None)  # EXPECT_NONE:stop.pos.kb.human-approval-langgraph
empty = builder.compile(interrupt_before=[])  # EXPECT_NONE:stop.pos.kb.human-approval-langgraph

reviewed = Task(description="refund the customer", expected_output="receipt", human_input=True)  # EXPECT_MATCH:stop.pos.kb.human-approval-crewai
auto = Task(description="summarise", expected_output="summary")  # EXPECT_NONE:stop.pos.kb.human-approval-crewai
off = Task(description="summarise", expected_output="summary", human_input=False)  # EXPECT_NONE:stop.pos.kb.human-approval-crewai
