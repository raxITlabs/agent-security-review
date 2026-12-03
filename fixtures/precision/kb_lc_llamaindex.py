# Precision fixtures for the KB-backfill LlamaIndex rules (group lc).
import llama_index.core
import pandas as pd
from llama_index.core import set_global_handler
from llama_index.experimental.query_engine import PandasQueryEngine
from llama_index.llms.openai import OpenAI
from llama_index.tools.code_interpreter import CodeInterpreterToolSpec

llm = OpenAI(model="gpt-4o-mini")
df = pd.DataFrame({"city": ["Toronto", "Tokyo"], "population": [2930000, 13960000]})

pandas_engine = PandasQueryEngine(df=df, llm=llm, verbose=False)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-llamaindex-pandas
code_tools = CodeInterpreterToolSpec().to_tool_list()  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-llamaindex

set_global_handler("simple")  # EXPECT_MATCH:stop.kb.secret-in-logs-llamaindex
set_global_handler("arize_phoenix")  # EXPECT_MATCH:stop.pos.kb.activity-logging-llamaindex
llama_index.core.set_global_handler("langfuse")  # EXPECT_MATCH:stop.pos.kb.activity-logging-llamaindex
set_global_handler("langfuse")  # EXPECT_NONE:stop.kb.secret-in-logs-llamaindex
set_global_handler("simple")  # EXPECT_NONE:stop.pos.kb.activity-logging-llamaindex
