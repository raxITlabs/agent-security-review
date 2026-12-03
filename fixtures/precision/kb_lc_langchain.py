# Precision fixtures for the KB-backfill LangChain rules (group lc).
import pandas as pd
from langchain_community.vectorstores import FAISS
from langchain_community.agent_toolkits import SQLDatabaseToolkit, create_sql_agent
from langchain_community.agent_toolkits.openapi.toolkit import RequestsToolkit
from langchain_community.agent_toolkits.load_tools import load_tools
from langchain_community.tools.sql_database.tool import QuerySQLDatabaseTool
from langchain_community.utilities import SQLDatabase
from langchain_community.utilities.requests import TextRequestsWrapper
from langchain_core.globals import set_debug, set_verbose
from langchain_core.load import dumpd, load, loads
from langchain_experimental.agents import create_pandas_dataframe_agent
from langchain_experimental.pal_chain import PALChain
from langchain_experimental.sql import SQLDatabaseChain
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.agents import create_agent
from langchain.agents.middleware import (
    DockerExecutionPolicy,
    HostExecutionPolicy,
    HumanInTheLoopMiddleware,
    ModelCallLimitMiddleware,
    PIIMiddleware,
    ShellToolMiddleware,
    ToolCallLimitMiddleware,
)

llm = ChatOpenAI(model="gpt-4o-mini", timeout=30)
embeddings = OpenAIEmbeddings()

# --- unsafe_model_or_data_load: allow_dangerous_deserialization ---
store = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-langchain
safe_store = FAISS.load_local("faiss_index", embeddings)  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-langchain
explicit_off = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=False)  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-langchain

# --- unsafe_model_or_data_load: langchain_core.load ---
payload = dumpd(llm)
revived = load(payload, secrets_from_env=True)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-langchain-core
unchecked = loads('{"lc": 1}', allowed_objects="core", init_validator=None)  # EXPECT_MATCH:scope.kb.unsafe-model-or-data-load-langchain-core
safe_revive = loads('{"lc": 1}', allowed_objects="messages", secrets_map={"OPENAI_API_KEY": "x"})  # EXPECT_NONE:scope.kb.unsafe-model-or-data-load-langchain-core

# --- unsandboxed_code_exec: allow_dangerous_code ---
df = pd.DataFrame({"a": [1, 2]})
df_agent = create_pandas_dataframe_agent(llm, df, allow_dangerous_code=True, max_iterations=5)  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain-dataframe
pal = PALChain.from_math_prompt(llm, allow_dangerous_code=True)  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain-dataframe
df_agent_off = create_pandas_dataframe_agent(llm, df, allow_dangerous_code=False, max_iterations=5)  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-langchain-dataframe

# --- over_broad_agent_permissions: allow_dangerous_requests / allow_dangerous_tools ---
requests_toolkit = RequestsToolkit(requests_wrapper=TextRequestsWrapper(headers={}), allow_dangerous_requests=True)  # EXPECT_MATCH:scope.kb.over-broad-agent-permissions-langchain
loaded = load_tools(["terminal"], llm=llm, allow_dangerous_tools=True)  # EXPECT_MATCH:scope.kb.over-broad-agent-permissions-langchain
loaded_safe = load_tools(["llm-math"], llm=llm)  # EXPECT_NONE:scope.kb.over-broad-agent-permissions-langchain

# --- llm_output_to_sink: SQL helpers ---
db = SQLDatabase.from_uri("sqlite:///chinook.db")  # EXPECT_NONE:stop.kb.llm-output-to-sink-langchain-sql
toolkit = SQLDatabaseToolkit(db=db, llm=llm)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-langchain-sql
sql_agent = create_sql_agent(llm, toolkit=toolkit, max_iterations=5)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-langchain-sql
query_tool = QuerySQLDatabaseTool(db=db)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-langchain-sql
sql_chain = SQLDatabaseChain.from_llm(llm, db)  # EXPECT_MATCH:stop.kb.llm-output-to-sink-langchain-sql

# --- secret_in_logs: global debug / verbose ---
set_debug(True)  # EXPECT_MATCH:stop.kb.secret-in-logs-langchain
set_verbose(True)  # EXPECT_MATCH:stop.kb.secret-in-logs-langchain
set_debug(False)  # EXPECT_NONE:stop.kb.secret-in-logs-langchain

# --- v1 middleware: shell sandboxing ---
host_shell = ShellToolMiddleware(workspace_root="/tmp/ws")  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain-shell-middleware
host_shell_explicit = ShellToolMiddleware(execution_policy=HostExecutionPolicy())  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain-shell-middleware
docker_shell = ShellToolMiddleware(execution_policy=DockerExecutionPolicy(image="python:3.12-slim"))  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-langchain-shell-middleware
docker_shell_again = ShellToolMiddleware(execution_policy=DockerExecutionPolicy(image="python:3.12-slim"))  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-langchain-shell-middleware
host_shell_not_pos = ShellToolMiddleware(execution_policy=HostExecutionPolicy())  # EXPECT_NONE:scope.pos.kb.sandboxed-code-exec-langchain-shell-middleware

# --- v1 middleware: human approval, call limits, PII guardrail ---
hitl = HumanInTheLoopMiddleware(interrupt_on={"send_email": True, "delete_file": True})  # EXPECT_MATCH:stop.pos.kb.human-approval-langchain
hitl_empty = HumanInTheLoopMiddleware(interrupt_on={})  # EXPECT_NONE:stop.pos.kb.human-approval-langchain
model_cap = ModelCallLimitMiddleware(run_limit=10, exit_behavior="end")  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-langchain
tool_cap = ToolCallLimitMiddleware(thread_limit=20)  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-langchain
tool_cap_none = ToolCallLimitMiddleware(run_limit=None)  # EXPECT_NONE:scope.pos.kb.agent-loop-bounded-langchain
pii = PIIMiddleware("email", strategy="redact")  # EXPECT_MATCH:stop.pos.kb.input-guardrail-langchain
pii_output_only = PIIMiddleware("email", strategy="redact", apply_to_input=False, apply_to_output=True)  # EXPECT_NONE:stop.pos.kb.input-guardrail-langchain

agent = create_agent(model=llm, tools=[], middleware=[hitl, model_cap, tool_cap, pii, docker_shell])
