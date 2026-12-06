from autogen_agentchat.teams import RoundRobinGroupChat


def build_team(participants):
    return RoundRobinGroupChat(participants=participants)
