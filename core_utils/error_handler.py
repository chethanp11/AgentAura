# ==================================================
# ✅ CORE UTILITY: ERROR HANDLER
# Location: AgentAura/core_utils/error_handler.py
# Purpose: Central function to catch, format, and log all exceptions
# ==================================================

# --- Imports ---
import os
import traceback
from datetime import datetime

# --- 🔁 Log Path ---
LOG_PATH = "data/logs/error_log.txt"


# --- ❌ Error Handler ---
def handle_error(source: str, error: Exception, context: dict = None) -> dict:
    """
    Handle and format exceptions with logging.

    Args:
        source (str): Agent or module name where error occurred
        error (Exception): Caught exception
        context (dict): Optional context snapshot

    Returns:
        dict: Structured error object
    """

    timestamp = datetime.utcnow().isoformat()
    trace = traceback.format_exc()

    # --- 🪵 Format Log Entry ---
    log_entry = f"""
# === ❌ ERROR LOG ===
- Timestamp : {timestamp}
- Source    : {source}
- Error     : {str(error)}
- Trace     :
{trace}
- Context   : {str(context)[:500]}  # Truncated
========================
"""

    # --- 💾 Write to Log File ---
    os.makedirs(os.path.dirname(LOG_PATH), exist_ok=True)
    with open(LOG_PATH, "a") as f:
        f.write(log_entry + "\n")

    # --- 🔁 Return structured result ---
    return {
        "status": "error",
        "source": source,
        "message": str(error),
        "trace": trace
    }