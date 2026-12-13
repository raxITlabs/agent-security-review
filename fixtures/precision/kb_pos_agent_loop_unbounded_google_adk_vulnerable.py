from google.adk.agents.loop_agent import LoopAgent

agent = LoopAgent(
    name="worker_loop",
    sub_agents=[],
    max_iterations=5,
)
