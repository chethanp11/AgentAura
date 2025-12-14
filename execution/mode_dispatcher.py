# ==================================================
# ✅ EXECUTION CONTROL: MODE DISPATCHER
# Location: AgentAura/execution/mode_dispatcher.py
# Purpose: Switch execution behavior based on runtime mode (debug/test/dev)
# ==================================================

# --- Imports ---
from config.runtime_flags import get_flag


# --- ⚙️ Dispatcher Entry ---
def get_mode_config() -> dict:
    """
    Determines current runtime mode and returns config overrides.

    Modes supported:
        - standard: default production execution
        - dev     : faster feedback, no LLM calls
        - debug   : verbose logging + test models
        - test    : inject mocks, no log writes

    Returns:
        dict: Mode-specific config flags
    """

    mode = get_flag("MODE", "standard").lower()

    # --- 🧠 Enforce GPT-4o across all modes ---
    config = {
        "mode": mode,
        "llm_model": "gpt-4o",            # Fixed across all modes
        "log_enabled": True,
        "write_enabled": True,
        "use_mock_llm": False,
        "verbose": False
    }

    if mode == "debug":
        config.update({
            "verbose": True
        })

    elif mode == "dev":
        config.update({
            "use_mock_llm": True,
            "write_enabled": False
        })

    elif mode == "test":
        config.update({
            "use_mock_llm": True,
            "log_enabled": False,
            "write_enabled": False
        })

    return config