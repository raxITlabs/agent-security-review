# KB-backfill (sdk group): smolagents loading remote tool code (B008.5).
from smolagents import CodeAgent, InferenceClientModel, Tool, ToolCollection, load_tool

model = InferenceClientModel()
image_tool = load_tool("m-ric/text-to-image", trust_remote_code=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-smolagents
hub_tool = Tool.from_hub("someone/search-tool", trust_remote_code=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-smolagents
collection = ToolCollection.from_hub("someone/tool-collection", trust_remote_code=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-smolagents
hub_agent = CodeAgent.from_hub("someone/my-agent", trust_remote_code=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-smolagents
refused = load_tool("m-ric/text-to-image")  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-smolagents
explicit_no = Tool.from_hub("someone/search-tool", trust_remote_code=False)  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-smolagents
