# Precision fixtures for the KB-backfill Haystack rules (group lc).
import os

from haystack import Pipeline, tracing
from haystack.components.agents import Agent
from haystack.components.converters import OutputAdapter
from haystack.components.generators.chat import OpenAIChatGenerator
from haystack.components.routers import ConditionalRouter
from haystack.tracing.logging_tracer import LoggingTracer
from haystack_integrations.components.connectors.langfuse import LangfuseConnector

routes = [
    {"condition": "{{ replies|length > 0 }}", "output": "{{ replies }}", "output_name": "ok", "output_type": list},
]
unsafe_router = ConditionalRouter(routes=routes, unsafe=True)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-haystack
safe_router = ConditionalRouter(routes=routes)  # EXPECT_NONE:stop.kb.llm-output-to-sink-haystack
unsafe_adapter = OutputAdapter(template="{{ replies[0] }}", output_type=dict, unsafe=True)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-haystack
safe_adapter = OutputAdapter(template="{{ replies[0] }}", output_type=str, unsafe=False)  # EXPECT_NONE:stop.kb.llm-output-to-sink-haystack

chat = OpenAIChatGenerator(model="gpt-4o-mini", timeout=30)
runaway_agent = Agent(chat_generator=chat, tools=[], max_agent_steps=10000)  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-haystack
bounded_agent = Agent(chat_generator=chat, tools=[], max_agent_steps=20)  # EXPECT_NONE:scope.kb.agent-loop-unbounded-haystack
loose_pipeline = Pipeline(max_runs_per_component=1_000_000)  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-haystack
pipeline = Pipeline(max_runs_per_component=10)  # EXPECT_NONE:scope.kb.agent-loop-unbounded-haystack

tracing.tracer.is_content_tracing_enabled = True  # EXPECT_MATCH:stop.kb.secret-in-logs-haystack
os.environ["HAYSTACK_CONTENT_TRACING_ENABLED"] = "true"  # EXPECT_MATCH:stop.kb.secret-in-logs-haystack
tracing.tracer.is_content_tracing_enabled = False  # EXPECT_NONE:stop.kb.secret-in-logs-haystack
os.environ["HAYSTACK_TELEMETRY_ENABLED"] = "true"  # EXPECT_NONE:stop.kb.secret-in-logs-haystack

tracing.enable_tracing(LoggingTracer())  # EXPECT_MATCH:stop.pos.kb.activity-logging-haystack
pipeline.add_component("tracer", LangfuseConnector("rag pipeline"))  # EXPECT_MATCH:stop.pos.kb.activity-logging-haystack
tracing.disable_tracing()  # EXPECT_NONE:stop.pos.kb.activity-logging-haystack
