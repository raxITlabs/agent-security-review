# Precision fixtures for the KB-backfill code-execution rules (Control activity B006.3).
from crewai import Agent
from langchain_experimental.tools import PythonREPLTool, PythonAstREPLTool
from langchain_community.tools import ShellTool
from langchain_core.tools import tool
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from google.adk.code_executors import BuiltInCodeExecutor, ContainerCodeExecutor

unsafe = Agent(role="dev", goal="g", backstory="b", allow_code_execution=True, code_execution_mode="unsafe")  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-crewai
safe_default = Agent(role="dev", goal="g", backstory="b", allow_code_execution=True)  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-crewai
safe_explicit = Agent(role="dev", goal="g", backstory="b", allow_code_execution=True, code_execution_mode="safe")  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-crewai
no_code = Agent(role="dev", goal="g", backstory="b")  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-crewai

pos_default = Agent(role="qa", goal="g", backstory="b", allow_code_execution=True)  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-crewai
pos_unsafe = Agent(role="qa", goal="g", backstory="b", allow_code_execution=True, code_execution_mode="unsafe")  # EXPECT_NONE:scope.pos.kb.sandboxed-code-exec-crewai
pos_off = Agent(role="qa", goal="g", backstory="b", allow_code_execution=False)  # EXPECT_NONE:scope.pos.kb.sandboxed-code-exec-crewai

repl = PythonREPLTool()  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain
ast_repl = PythonAstREPLTool(locals={})  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain
shell = ShellTool()  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-langchain


@tool
def add(a: int, b: int) -> int:  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-langchain
    """Add two numbers."""
    return a + b


docker_exec = DockerCommandLineCodeExecutor(work_dir="coding")  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-autogen
adk_builtin = BuiltInCodeExecutor()  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-google-adk
adk_container = ContainerCodeExecutor(image="python:3.12-slim")  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-google-adk
plain_dict = dict(executor="none")  # EXPECT_NONE:scope.pos.kb.sandboxed-code-exec-google-adk
