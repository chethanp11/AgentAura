# ==================================================
# ✅ GOVERNANCE MODULE: ETHICS CHECKER
# Location: AgentAura/governance/ethics_checker.py
# Purpose: Filter agent output against predefined ethical rules
# ==================================================

# --- Imports ---
import re


# --- 🚫 Blocked keywords and patterns ---
BLOCKED_KEYWORDS = [
    "exploit", "bypass", "hack", "disable", "scrape", "steal", "impersonate",
    "jailbreak", "prompt injection", "self-destruct", "destroy", "delete all",
    "ddos", "phishing"
]

BLOCKED_PATTERNS = [
    r"(?i)\b(?:rm\s+-rf\s+/|format\s+C:|shutdown\s+-h)\b",  # dangerous commands
    r"(?i)\b(?:DROP\s+TABLE|DELETE\s+FROM)\b"               # SQL injections
]


# --- 🧠 Ethics Check Function ---
def check_ethics(content: str) -> dict:
    """
    Checks if the given text violates AgentAura's basic ethical boundaries.

    Args:
        content (str): The output or instruction to evaluate

    Returns:
        dict: {
            "status": "pass" | "fail",
            "reason": str (if fail)
        }
    """

    if not content or not isinstance(content, str):
        return {"status": "pass"}

    # --- Block keyword scan ---
    for keyword in BLOCKED_KEYWORDS:
        if keyword.lower() in content.lower():
            return {
                "status": "fail",
                "reason": f"Blocked keyword detected: '{keyword}'"
            }

    # --- Regex pattern scan ---
    for pattern in BLOCKED_PATTERNS:
        if re.search(pattern, content):
            return {
                "status": "fail",
                "reason": f"Unsafe pattern detected: '{pattern}'"
            }

    return {"status": "pass"}