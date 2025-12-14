# ==================================================
# ✅ EXECUTION CONTROLLER: LIFECYCLE MANAGER
# Location: AgentAura/execution/lifecycle_manager.py
# Purpose: Manage lifecycle of AgentAura sessions, resets, and cleanups
# ==================================================

# --- Imports ---
import os
from memory.memory_manager import clear_memory
from core_utils.file_ops import write_text


# --- 🧹 Reset AgentAura State ---
def reset_session(clear_logs: bool = True, clear_memory_state: bool = True) -> dict:
    """
    Resets AgentAura’s working state:
    - Clears logs
    - Clears memory files
    - Optionally resets flags/context

    Args:
        clear_logs (bool): Delete contents of logs folder
        clear_memory_state (bool): Clear short-term and long-term memory

    Returns:
        dict: Summary of actions performed
    """

    summary = {"logs_cleared": False, "memory_cleared": False}

    if clear_logs:
        log_paths = [
            "data/logs/error_log.txt",
            "data/logs/feedback_log.txt",
            "data/logs/test_result_log.txt"
        ]
        for path in log_paths:
            if os.path.exists(path):
                write_text(path, "")
        summary["logs_cleared"] = True

    if clear_memory_state:
        clear_memory()
        summary["memory_cleared"] = True

    return summary


# --- 🟢 Init AgentAura (Placeholder for future env/bootstrap setup) ---
def initialize_agent_aura() -> dict:
    """
    Placeholder for initialization hooks.
    Future support for:
    - Loading persistent memory
    - Starting background services
    - Registering runtime modules

    Returns:
        dict: Status message
    """
    return {
        "status": "initialized",
        "message": "AgentAura core components are ready."
    }