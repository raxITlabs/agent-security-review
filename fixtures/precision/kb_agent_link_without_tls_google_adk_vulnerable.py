from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset

spec = {"openapi": "3.0.0", "info": {"title": "Tools", "version": "1.0.0"}, "paths": {}}
toolset = OpenAPIToolset(spec_dict=spec, ssl_verify=False)
