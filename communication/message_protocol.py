# ==================================================
# ✅ COMMUNICATION LAYER: MESSAGE PROTOCOL
# Location: AgentAura/communication/message_protocol.py
# Purpose: Single interface to call the LLM (OpenAI) using a prompt + input
# ==================================================

# --- Imports ---
from openai import OpenAI
from core_utils.string_tools import clean_string
from AgentAura.config.runtime_flags import get_flag
from Dev.configs.env_config import OPENAI_API_KEY

# --- 🔑 OpenAI Client Initialization ---
client = OpenAI(api_key=OPENAI_API_KEY)

# --- 🧠 Message Protocol Dispatcher ---
def call_llm(prompt: dict, input: dict) -> dict:
    """
    Universal function to call LLM with prompt template and input payload.

    Args:
        prompt (dict): Prompt loaded from prompt.yaml (contains role, task, output)
        input (dict): Input dictionary passed to the agent

    Returns:
        dict: LLM response in structured format
    """

    # --- 🧩 Build user input ---
    user_input = f"""
# Instruction:
{prompt.get('task', '')}

# Input:
{input.get('input', '')}

# Context:
{input.get('context', '')}

# Memory:
{input.get('memory', '')}

# Expected Output:
{prompt.get('output', '')}
""".strip()

    messages = [
        {
            "role": "system",
            "content": prompt.get("role", "You are a helpful assistant.")
        },
        {
            "role": "user",
            "content": clean_string(user_input)
        }
    ]

    # --- ⚙️ Model from config ---
    model = get_flag("llm_model", default="gpt-4o")

    try:
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.3,
            max_tokens=1024
        )

        content = response.choices[0].message.content.strip()
        return {
            "status": "success",
            "output": content,
            "tags": ["llm", "openai", model]
        }

    except Exception as e:
        return {
            "status": "fail",
            "output": {},
            "error": f"LLM call failed: {str(e)}",
            "trace": ["call_llm() in message_protocol.py"]
        }