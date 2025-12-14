# ==================================================
# ✅ AGENT RUNTIME: run.py
# Purpose: Standard agent interface for prompt + memory + context + input execution
# ==================================================

# --- Imports ---
from core_utils.file_ops import load_yaml
from core_utils.string_tools import clean_string
from communication.message_protocol import call_llm
from memory.memory_manager import MemoryManager
from context.context_engine import summarize_context
from data.feedback_logger import log_output


# --- 🔁 Agent Entry Point ---
def run(input: dict, context: dict) -> dict:
    """Execute this agent’s logic using prompt + input + context + memory."""
    try:
        # Load prompt from agent folder
        prompt_path = __file__.replace("run.py", "prompt.yaml")
        prompt_template = load_yaml(prompt_path)

        # Load memory + summarize context
        memory = MemoryManager()
        short_term_memory = memory.read_short_term()
        summarized_context = summarize_context(context)

        # Construct full input payload
        task_input = {
            "input": input,
            "context": summarized_context,
            "memory": short_term_memory,
            "mode": context.get("mode", "standard")
        }

        # LLM execution
        response = call_llm(prompt=prompt_template, input=task_input)

        # Log for feedback tracing
        log_output(agent_name=__file__.split("/")[-2], result=response)

        return response if isinstance(response, dict) else {"output": response}

    except Exception as e:
        return {
            "status": "fail",
            "error": str(e),
            "trace": [f"Agent failed at runtime: {str(e)}"]
        }