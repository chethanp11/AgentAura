# ==================================================
# ✅ EXECUTION COORDINATOR: TASK ORCHESTRATOR
# Location: AgentAura/execution/task_orchestrator.py
# Purpose: Orchestrate task execution from user input → multi-agent run
# ==================================================

# --- Imports ---
from runtime.sequence_runner import run_sequence
from execution.mode_dispatcher import get_mode_config
from config.constants import KEY_OUTPUT, KEY_ERROR


# --- 🚀 Task Orchestrator ---
def run_task(task: dict) -> dict:
    """
    Orchestrates a task by preparing inputs and invoking the agent sequence.

    Args:
        task (dict): Must include:
            - "agents": list of agent names to run
            - "goal": user-defined task or spec
            - Optional: "context", "mode", "metadata"

    Returns:
        dict: Final agent output, trace log, and execution status
    """

    # --- 🔧 Extract inputs ---
    agents = task.get("agents", [])
    goal = task.get("goal", "").strip()
    user_context = task.get("context", {})

    if not agents or not goal:
        return {
            KEY_ERROR: "Missing required fields: 'agents' or 'goal'.",
            "status": "fail"
        }

    # --- ⚙️ Load runtime mode settings ---
    runtime_cfg = get_mode_config()
    mode = runtime_cfg["mode"]

    # --- 🧠 Build context and input ---
    context = {
        **user_context,
        "mode": mode,
        "summary": f"Executing task: {goal}"
    }

    input_data = {
        "goal": goal,
        "context": context,
        "memory": ""  # ← To be filled later by memory manager if needed
    }

    # --- 🔁 Run agent sequence ---
    result = run_sequence(agents, input_data, context)

    # --- ✅ Final output struct ---
    return {
        "status": result.get("status", "unknown"),
        "output": result.get("final_output"),
        "trace": result.get("trace", []),
        "config": runtime_cfg
    }