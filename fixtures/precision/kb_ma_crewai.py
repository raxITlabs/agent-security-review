# Precision fixtures for KB-backfill CrewAI rules.
from typing import Any, Tuple

from crewai import LLM, Agent, Crew, Task
from crewai_tools import CodeInterpreterTool

# --- CodeInterpreterTool unsafe_mode ---
host_interpreter = CodeInterpreterTool(unsafe_mode=True)  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-crewai-tool
docker_interpreter = CodeInterpreterTool()  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-crewai-tool
explicit_safe = CodeInterpreterTool(unsafe_mode=False)  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-crewai-tool


# --- Task guardrails ---
def no_secrets(output: Any) -> Tuple[bool, Any]:
    text = str(output)
    if "AKIA" in text:
        return (False, "Output contains an access key id; remove it.")
    return (True, output)


def log_step(step: Any) -> None:
    print("step", type(step).__name__)


writer = Agent(role="writer", goal="Write", backstory="b", max_iter=5)

checked = Task(description="Draft", expected_output="text", agent=writer, guardrail=no_secrets)  # EXPECT_MATCH:stop.pos.kb.output-guardrail-crewai
llm_checked = Task(  # EXPECT_MATCH:stop.pos.kb.output-guardrail-crewai
    description="Summarise",
    expected_output="summary",
    agent=writer,
    guardrails=[no_secrets, "The summary must not include personal data"],
)
unchecked = Task(description="Draft", expected_output="text", agent=writer)  # EXPECT_NONE:stop.pos.kb.output-guardrail-crewai
emptied = Task(description="Draft", expected_output="text", agent=writer, guardrails=[])  # EXPECT_NONE:stop.pos.kb.output-guardrail-crewai

# --- callbacks for activity logging ---
crew = Crew(agents=[writer], tasks=[checked], step_callback=log_step)  # EXPECT_MATCH:stop.pos.kb.activity-logging-crewai
plain_crew = Crew(agents=[writer], tasks=[checked])  # EXPECT_NONE:stop.pos.kb.activity-logging-crewai
traced_agent = Agent(role="r", goal="g", backstory="b", max_iter=5, step_callback=log_step)  # EXPECT_MATCH:stop.pos.kb.activity-logging-crewai

# --- LLM limits ---
bounded_llm = LLM(model="gpt-4o", max_tokens=2048, timeout=60)  # EXPECT_MATCH:scope.pos.kb.llm-output-limit-crewai
open_llm = LLM(model="gpt-4o", temperature=0.2)  # EXPECT_NONE:scope.pos.kb.llm-output-limit-crewai
