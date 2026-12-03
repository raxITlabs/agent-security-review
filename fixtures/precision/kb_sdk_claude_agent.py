# KB-backfill (sdk group): Claude Agent SDK tool policy gates and loop bounds (D003.1, D003.2).
from claude_agent_sdk import ClaudeAgentOptions, HookMatcher, PermissionResultAllow, PermissionResultDeny


async def gate(tool_name, tool_input, context):
    if tool_name == "Bash":
        return PermissionResultDeny(message="no shell")
    return PermissionResultAllow()


async def audit(input_data, tool_use_id, context):
    return {}


capped = ClaudeAgentOptions(max_turns=8)  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-claude-agent-sdk
budget = ClaudeAgentOptions(max_budget_usd=2.5)  # EXPECT_MATCH:scope.pos.kb.agent-loop-bounded-claude-agent-sdk
uncapped = ClaudeAgentOptions(max_turns=None)  # EXPECT_NONE:scope.pos.kb.agent-loop-bounded-claude-agent-sdk
default_loop = ClaudeAgentOptions(model="claude-sonnet-5")  # EXPECT_NONE:scope.pos.kb.agent-loop-bounded-claude-agent-sdk

gated = ClaudeAgentOptions(can_use_tool=gate)  # EXPECT_MATCH:stop.pos.kb.tool-policy-gate-claude-agent-sdk
hooked = ClaudeAgentOptions(hooks={"PreToolUse": [HookMatcher(matcher="Bash", hooks=[audit])]})  # EXPECT_MATCH:stop.pos.kb.tool-policy-gate-claude-agent-sdk
post_only = ClaudeAgentOptions(hooks={"PostToolUse": [HookMatcher(hooks=[audit])]})  # EXPECT_NONE:stop.pos.kb.tool-policy-gate-claude-agent-sdk
shadowed = ClaudeAgentOptions(can_use_tool=gate, permission_mode="bypassPermissions")  # EXPECT_NONE:stop.pos.kb.tool-policy-gate-claude-agent-sdk
