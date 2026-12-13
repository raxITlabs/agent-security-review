from agents.run import Runner


def execute(starting_agent):
    return Runner.run_sync(starting_agent, "Summarize the report", max_turns=None)
