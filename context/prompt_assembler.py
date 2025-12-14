# ==================================================
# ✅ CONTEXT BUILDER: PROMPT ASSEMBLER
# Location: AgentAura/context/prompt_assembler.py
# Purpose: Assemble final messages (system + user) from prompt.yaml + context
# ==================================================

# --- Imports ---
import os
from core_utils.file_ops import load_yaml
from context.context_engine import summarize_context


# --- 🧠 Prompt Assembler ---
def assemble_prompt(agent_path: str, input_payload: dict, context: dict) -> dict:
    """
    Loads prompt.yaml from the agent folder, summarizes context, and assembles LLM-ready messages.

    Args:
        agent_path (str): Path to the agent's folder (e.g. 'agents/code_cleaner')
        input_payload (dict): Dictionary containing user input, code, specs, etc.
        context (dict): Shared context dict across agents

    Returns:
        dict: {
            "model": str,
            "messages": [ {role: system}, {role: user} ]
        }
    """

    prompt_path = os.path.join(agent_path, "prompt.yaml")

    # --- Load YAML Prompt File ---
    prompt = load_yaml(prompt_path)

    # --- Summarize Context ---
    summarized_context = summarize_context(context)

    # --- Construct User Block ---
    user_block = f"""
# Task:
{prompt.get('task', 'No task defined.')}

# Input:
{input_payload.get('input', '')}

# Context:
{summarized_context}

# Memory:
{input_payload.get('memory', '')}

# Expected Output:
{prompt.get('output', 'Return a valid response')}
""".strip()

    return {
        "model": context.get("model", "gpt-4"),
        "messages": [
            {
                "role": "system",
                "content": prompt.get("role", "You are a helpful and precise AI assistant.")
            },
            {
                "role": "user",
                "content": user_block
            }
        ]
    }