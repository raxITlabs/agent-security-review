from dspy.predict.react import ReAct


def lookup(query: str) -> str:
    return query


agent = ReAct("question -> answer", tools=[lookup], max_iters=5)
