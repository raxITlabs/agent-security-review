from crewai import ClientTransportConfig, TLSConfig

transport = ClientTransportConfig(tls=TLSConfig(verify=True, ca_cert_path="safe", client_cert_path="safe"))
