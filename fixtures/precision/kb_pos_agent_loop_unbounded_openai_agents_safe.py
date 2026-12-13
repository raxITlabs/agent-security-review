from agents.run import Runner


def execute(starting_agent, prompt):
    return Runner.run_sync(starting_agent, prompt, max_turns=None)
