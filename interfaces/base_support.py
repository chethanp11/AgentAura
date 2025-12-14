# ==================================================
# ✅ INTERFACE: BASE SUPPORT MODULE
# Location: AgentAura/interfaces/base_support.py
# Purpose: Define standard interface and metadata for support components
# ==================================================

class BaseSupport:
    """
    BaseSupport defines a standard structure for AgentAura support modules.
    Each support function should implement an `execute()` method and optionally provide metadata.
    """

    def __init__(self, name: str = None):
        self.name = name or self.__class__.__name__
        self.support_type = "generic"

    def execute(self, *args, **kwargs) -> dict:
        """
        Execute the core logic of the support module.

        Returns:
            dict: {
                "status": "success" | "fail" | "warn",
                "output": any,
                "meta": optional metadata,
                "tags": optional list
            }
        """
        raise NotImplementedError("Support module must implement `execute()`.")

    def metadata(self) -> dict:
        """
        Return metadata about this support module.

        Returns:
            dict: {
                "type": "memory" | "context" | "governance" | etc.,
                "version": "1.0",
                "access": "internal" | "public"
            }
        """
        return {
            "type": self.support_type,
            "version": "1.0",
            "access": "internal"
        }