from crewai.a2a.auth.client_schemes import BearerTokenAuth


def build_auth():
    return BearerTokenAuth(token="example-token")
