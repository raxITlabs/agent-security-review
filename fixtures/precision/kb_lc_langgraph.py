# Precision fixtures for the KB-backfill LangGraph rules (group lc).
import sys
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class State(TypedDict):
    action: str
    approved: bool


def approval_node(state: State) -> State:
    decision = interrupt({"question": "Run this action?", "action": state["action"]})  # EXPECT_MATCH:stop.pos.kb.human-approval-langgraph-interrupt
    return {"action": state["action"], "approved": bool(decision)}


builder = StateGraph(State)
builder.add_node("approval", approval_node)
builder.add_edge(START, "approval")
builder.add_edge("approval", END)
graph = builder.compile(checkpointer=InMemorySaver())

bounded = {"configurable": {"thread_id": "t1"}, "recursion_limit": 25}  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-langgraph
graph.invoke({"action": "refund", "approved": False}, config=bounded)

runaway = {"configurable": {"thread_id": "t2"}, "recursion_limit": 100000}  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-langgraph
graph.invoke({"action": "refund", "approved": False}, config=runaway)

maxed = graph.with_config(recursion_limit=sys.maxsize)  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-langgraph
small = graph.with_config(recursion_limit=40)  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-langgraph
small_again = graph.with_config(recursion_limit=40)  # EXPECT_NONE:scope.kb.agent-loop-unbounded-langgraph
large_not_pos = {"recursion_limit": 5000}  # EXPECT_NONE:scope.pos.kb.agent-loop-bounded-langgraph

graph.invoke(Command(resume=True), config=bounded)  # EXPECT_NONE:stop.pos.kb.human-approval-langgraph-interrupt
