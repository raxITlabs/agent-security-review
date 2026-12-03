# Near-miss fixtures: same-named classes outside CrewAI must not trip the CrewAI rules.
from my_pipeline.llm import LLM
from my_pipeline.tasks import Task

local_llm = LLM(model="local", max_tokens=512)  # EXPECT_NONE:scope.pos.kb.llm-output-limit-crewai
job = Task(name="nightly", guardrail="disk-space")  # EXPECT_NONE:stop.pos.kb.output-guardrail-crewai
