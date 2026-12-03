# Precision fixtures for KB-backfill AutoGen / AG2 rules (legacy autogen and autogen_agentchat).
from autogen import AssistantAgent as LegacyAssistant, UserProxyAgent as LegacyUserProxy
from autogen_agentchat.agents import AssistantAgent, CodeExecutorAgent, ApprovalRequest, ApprovalResponse
from autogen_agentchat.conditions import MaxMessageTermination, TextMentionTermination
from autogen_agentchat.teams import RoundRobinGroupChat, SelectorGroupChat, Swarm
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from autogen_ext.code_executors.jupyter import JupyterCodeExecutor
from autogen_ext.models.openai import OpenAIChatCompletionClient

llm_config = {"config_list": [{"model": "gpt-4o"}]}

# --- legacy: code_execution_config on the host ---
host_cfg = {"work_dir": "coding", "use_docker": False}  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-autogen-legacy
docker_cfg = {"work_dir": "coding", "use_docker": True}  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-legacy
image_cfg = {"work_dir": "coding", "use_docker": "python:3.12-slim"}  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-legacy
local_exec_cfg = {"executor": "commandline-local", "commandline-local": {"work_dir": "coding"}}  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-autogen-legacy
other_exec_cfg = {"executor": DockerCommandLineCodeExecutor(work_dir="coding")}  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-legacy
http_cfg = {"use_tls": False}  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-legacy

# --- legacy: human_input_mode ---
runner = LegacyUserProxy(
    "runner",
    human_input_mode="NEVER",
    code_execution_config={"work_dir": "coding", "use_docker": True},  # EXPECT_MATCH:stop.kb.tool-call-without-human-approval-autogen-legacy
)
runner_var = LegacyUserProxy("runner2", human_input_mode="NEVER", code_execution_config=docker_cfg)  # EXPECT_MATCH:stop.kb.tool-call-without-human-approval-autogen-legacy
no_code = LegacyUserProxy("chat", human_input_mode="NEVER", code_execution_config=False)  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-autogen-legacy
asked = LegacyUserProxy("asked", human_input_mode="ALWAYS", code_execution_config=docker_cfg)  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-autogen-legacy
assistant = LegacyAssistant("assistant", llm_config=llm_config, human_input_mode="NEVER")  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-autogen-legacy

reviewer = LegacyUserProxy("reviewer", human_input_mode="ALWAYS", code_execution_config=docker_cfg)  # EXPECT_MATCH:stop.pos.kb.human-approval-autogen-legacy
auto = LegacyUserProxy("auto", human_input_mode="TERMINATE", code_execution_config=docker_cfg)  # EXPECT_NONE:stop.pos.kb.human-approval-autogen-legacy

# --- autogen_ext Jupyter executor (local kernel) ---
local_kernel = JupyterCodeExecutor()  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-autogen-jupyter
docker_exec = DockerCommandLineCodeExecutor(work_dir="coding")  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-jupyter

# --- autogen_agentchat teams ---
model_client = OpenAIChatCompletionClient(model="gpt-4o")
writer = AssistantAgent("writer", model_client=model_client)
critic = AssistantAgent("critic", model_client=model_client)

open_team = RoundRobinGroupChat([writer, critic])  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-autogen
open_selector = SelectorGroupChat([writer, critic], model_client=model_client)  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-autogen
bounded_team = RoundRobinGroupChat([writer, critic], termination_condition=MaxMessageTermination(10))  # EXPECT_NONE:scope.kb.agent-loop-unbounded-autogen
turn_capped = SelectorGroupChat([writer, critic], model_client=model_client, max_turns=8)  # EXPECT_NONE:scope.kb.agent-loop-unbounded-autogen
swarm = Swarm([writer], termination_condition=TextMentionTermination("TERMINATE"))  # EXPECT_NONE:scope.kb.agent-loop-unbounded-autogen
nested = RoundRobinGroupChat(  # EXPECT_MATCH:scope.kb.agent-loop-unbounded-autogen
    [RoundRobinGroupChat([writer, critic], termination_condition=MaxMessageTermination(4)), critic]
)


def approve(request: ApprovalRequest) -> ApprovalResponse:
    answer = input(f"Run this code?\n{request.code}\n(y/n): ")
    return ApprovalResponse(approved=answer.strip().lower() == "y", reason="user decision")


gated = CodeExecutorAgent("exec", code_executor=docker_exec, approval_func=approve)  # EXPECT_MATCH:stop.pos.kb.human-approval-autogen
ungated = CodeExecutorAgent("exec2", code_executor=docker_exec)  # EXPECT_NONE:stop.pos.kb.human-approval-autogen
explicit_none = CodeExecutorAgent("exec3", code_executor=docker_exec, approval_func=None)  # EXPECT_NONE:stop.pos.kb.human-approval-autogen
