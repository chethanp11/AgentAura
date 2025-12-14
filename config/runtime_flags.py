# ==================================================
# ✅ CONFIG FLAGS: RUNTIME BEHAVIOR OVERRIDES
# Location: AgentAura/config/runtime_flags.py
# Purpose: Centralized getter for runtime flags, mode switches, and model overrides
# ==================================================

# --- Imports ---
import os


# --- ⚙️ Runtime Flag Getter ---
def get_flag(key: str, default: str = "") -> str:
    """
    Safely fetch a runtime flag from environment variables.

    Args:
        key (str): The env variable or runtime key to fetch
        default (str): Fallback if key not found

    Returns:
        str: The value of the flag
    """
    return os.environ.get(key.upper(), default)


# --- 🔁 Common Shortcut Getters ---
def is_debug_mode() -> bool:
    return get_flag("MODE", "standard") == "debug"


def is_dev_mode() -> bool:
    return get_flag("MODE", "standard") == "dev"


def current_model() -> str:
    return get_flag("LLM_MODEL", "gpt-4o")