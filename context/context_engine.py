# ==================================================
# ✅ CONTEXT ENGINE: CONTEXT SUMMARIZER
# Location: AgentAura/context/context_engine.py
# Purpose: Create concise, relevant context summary for prompt injection
# ==================================================

# --- Imports ---
import json


# --- 🧠 Context Summarizer ---
def summarize_context(context: dict) -> str:
    """
    Compress and extract relevant pieces of context for use in LLM prompts.

    Args:
        context (dict): Full shared context object across agent sequence

    Returns:
        str: A summarized context string for injection into prompt
    """

    if not context or not isinstance(context, dict):
        return ""

    summary_lines = []

    # --- 🧩 Add context summary flag if available ---
    if "summary" in context:
        summary_lines.append(f"System Summary: {context['summary']}")

    # --- 📦 Include outputs from key agents ---
    for key, value in context.items():
        if key.endswith("_output"):
            formatted = _format_output(key, value)
            summary_lines.append(formatted)

    return "\n\n".join(summary_lines)


# --- 🔧 Format helper ---
def _format_output(agent_key: str, output: dict or str) -> str:
    """
    Helper to format agent output for context injection.

    Args:
        agent_key (str): agent_name_output
        output (str or dict): Output value

    Returns:
        str: Formatted string
    """

    try:
        formatted_value = json.dumps(output, indent=2) if isinstance(output, dict) else str(output)
        return f"{agent_key.replace('_output', '').title()} Output:\n{formatted_value}"
    except Exception:
        return f"{agent_key.replace('_output', '').title()} Output: [Could not format output]"