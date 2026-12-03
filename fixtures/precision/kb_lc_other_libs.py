# Near-miss fixtures for the KB-backfill lc rules: same names, other libraries.
import json
import os

from crewai import Agent
from myproject.debugging import set_debug
from myproject.observability import enable_tracing, set_global_handler
from myproject.workflow import interrupt
from myproject.tables import PandasQueryEngine
from myproject.tools import CodeInterpreterToolSpec

set_debug(True)  # EXPECT_NONE:stop.kb.secret-in-logs-langchain
interrupt("stop the batch job")  # EXPECT_NONE:stop.pos.kb.human-approval-langgraph-interrupt
engine = PandasQueryEngine(df=None)  # EXPECT_NONE:stop.kb.llm-output-to-sink-llamaindex-pandas
set_global_handler("simple")  # EXPECT_NONE:stop.kb.secret-in-logs-llamaindex
enable_tracing(None)  # EXPECT_NONE:stop.pos.kb.activity-logging-haystack
data = json.loads("{}")  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-langchain-core
worker = Agent(role="r", goal="g", backstory="b", max_iter=5)  # EXPECT_NONE:scope.kb.agent-loop-unbounded-haystack
settings = {"recursion_limit": 100000}  # EXPECT_NONE:scope.kb.agent-loop-unbounded-langgraph
os.environ["HAYSTACK_CONTENT_TRACING_ENABLED"] = "false"  # EXPECT_NONE:stop.kb.secret-in-logs-haystack
sandboxed_tools = CodeInterpreterToolSpec(endpoint="https://sandbox.internal")  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-llamaindex
