# Near-miss fixtures: same class names from other libraries must not trip the AutoGen rules.
from swarm import Swarm
from jupyter_client.manager import KernelManager


class JupyterCodeExecutor:
    def __init__(self, km: KernelManager) -> None:
        self.km = km


client = Swarm()  # EXPECT_NONE:scope.kb.agent-loop-unbounded-autogen
runner = JupyterCodeExecutor(KernelManager())  # EXPECT_NONE:scope.kb.unsandboxed-code-exec-autogen-jupyter
