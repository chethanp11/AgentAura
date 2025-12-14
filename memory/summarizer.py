# ==================================================
# ✅ MEMORY UTILITY: SUMMARIZER
# Location: AgentAura/memory/summarizer.py
# Purpose: Generate summaries from long memory or output traces
# ==================================================

# --- Imports ---
from communication.message_protocol import call_llm


# --- 🧠 Context Summarizer ---
def summarize_text(text: str, instruction: str = None) -> str:
    """
    Summarizes long text into a compact insight using LLM.

    Args:
        text (str): Full text to be summarized
        instruction (str): Optional custom summarization goal

    Returns:
        str: Concise summary
    """
    if not text.strip():
        return ""

    prompt = instruction or "Summarize this text to extract key insights and core functionality."

    input_block = {
        "instruction": prompt,
        "content": text
    }

    result = call_llm(prompt=prompt, input=input_block)
    return result.get("output", "")