from langchain_classic.agents.agent import AgentExecutor


def build_executor(agent, tools):
    return AgentExecutor(agent=agent, tools=tools, max_iterations=None)
