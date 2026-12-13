from smolagents.agents import ToolCallingAgent


def run_task(model):
    agent = ToolCallingAgent(tools=[], model=model)
    return agent.run("Summarize the report", max_steps=5)
