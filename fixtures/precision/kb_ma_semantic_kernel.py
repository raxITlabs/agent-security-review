# Precision fixtures for KB-backfill Semantic Kernel rules.
from semantic_kernel import Kernel
from semantic_kernel.connectors.ai.function_choice_behavior import FunctionChoiceBehavior
from semantic_kernel.connectors.ai.open_ai import OpenAIChatPromptExecutionSettings
from semantic_kernel.core_plugins.sessions_python_tool import SessionsPythonTool
from semantic_kernel.filters import FilterTypes, FunctionInvocationContext

kernel = Kernel()

settings = OpenAIChatPromptExecutionSettings()
settings.function_choice_behavior = FunctionChoiceBehavior.Auto(filters={"included_plugins": ["weather", "time"]})  # EXPECT_MATCH:stop.pos.kb.tool-allowlist-semantic-kernel
excluded_only = FunctionChoiceBehavior.Auto(filters={"excluded_plugins": ["admin"]})  # EXPECT_NONE:stop.pos.kb.tool-allowlist-semantic-kernel
everything = FunctionChoiceBehavior.Auto()  # EXPECT_NONE:stop.pos.kb.tool-allowlist-semantic-kernel

BLOCKED = {"delete_user", "transfer_funds"}


@kernel.filter(FilterTypes.FUNCTION_INVOCATION)
async def deny_dangerous(context: FunctionInvocationContext, next):
    if context.function.name in BLOCKED:
        raise PermissionError(f"{context.function.name} is not allowed")
    await next(context)


async def audit(context: FunctionInvocationContext, next):
    await next(context)


kernel.add_filter("auto_function_invocation", audit)
kernel.add_filter(FilterTypes.PROMPT_RENDERING, audit)

python_sandbox = SessionsPythonTool()  # EXPECT_MATCH:scope.pos.kb.sandboxed-code-exec-semantic-kernel
kernel.add_plugin(python_sandbox, "python_code_interpreter")  # EXPECT_NONE:scope.pos.kb.sandboxed-code-exec-semantic-kernel
