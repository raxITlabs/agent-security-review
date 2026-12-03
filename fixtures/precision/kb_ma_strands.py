# Precision fixtures for KB-backfill Strands Agents rules.
import os

from strands import Agent
from strands_tools import calculator, http_request, python_repl, shell  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-strands
from strands_tools import file_read  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-strands
from strands_tools.shell import shell as host_shell  # EXPECT_MATCH:scope.kb.unsandboxed-code-exec-strands
from strands.vended_tools import shell as sandboxed_shell  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-strands

os.environ["BYPASS_TOOL_CONSENT"] = "true"  # EXPECT_MATCH:stop.kb.tool-call-without-human-approval-strands
os.environ.setdefault("STRANDS_NON_INTERACTIVE", "true")  # EXPECT_MATCH:stop.kb.tool-call-without-human-approval-strands
os.environ["BYPASS_TOOL_CONSENT"] = "false"  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-strands
os.environ["AWS_REGION"] = "true"  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-strands
bypass = os.environ.get("BYPASS_TOOL_CONSENT", "").lower() == "true"  # EXPECT_NONE:stop.kb.tool-call-without-human-approval-strands

agent = Agent(tools=[calculator, http_request, python_repl, shell, file_read, host_shell, sandboxed_shell])
