# ==================================================
# ✅ INTERFACE: BASE AGENT
# Location: AgentAura/interfaces/base_agent.py
# Purpose: Define a standard callable interface for all agents
# ==================================================

# --- Base Agent Interface ---
class BaseAgent:
    """
    BaseAgent defines the expected interface for every agent in AgentAura.
    Agents should implement the `run()` method and handle structured input/output.
    """

    def __init__(self, name: str = None):
        self.name = name or self.__class__.__name__

    def run(self, input: dict, context: dict) -> dict:
        """
        Core agent execution method. Must be implemented by subclasses.

        Args:
            input (dict): Input payload from orchestrator
            context (dict): Context shared across agents (e.g. mode, memory, summary)

        Returns:
            dict: {
                "status": "success" | "error" | "warn",
                "output": dict | str,
                "tags": optional list of labels,
                "trace": optional internal state/logs
            }
        """
        raise NotImplementedError("Each agent must implement the `run()` method.")