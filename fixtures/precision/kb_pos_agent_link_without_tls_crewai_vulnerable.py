from crewai.a2a.auth.client_schemes import BearerTokenAuth


def build_auth(tls_config):
    return BearerTokenAuth(token="example-token", tls=tls_config)
