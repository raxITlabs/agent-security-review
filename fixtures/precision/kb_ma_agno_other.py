# Near-miss fixtures: similar names outside Agno must not trip the Agno rules.
from crewai import Agent
from my_ops.toolkits import ShellTools

ops = ShellTools()  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-agno
crew_agent = Agent(role="r", goal="g", backstory="b", max_iter=3, verbose=True)  # EXPECT_NONE:stop.kb.secret-in-logs-agno
