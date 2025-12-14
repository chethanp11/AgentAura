# ==================================================
# ✅ RUNTIME ROUTER: TASK DISPATCHER
# Location: AgentAura/runtime/task_router.py
# Purpose: Dynamically import and invoke any agent’s run.py
# ==================================================

# --- Imports ---
import importlib.util
import os
import traceback


# --- 🧠 Task Router ---
def route_task(agent_name: str, input_data: dict, context: dict) -> dict:
    """
    Dynamically load and execute the run() function of a given agent.

    Args:
        agent_name (str): Folder name of the agent inside /agents/
        input_data (dict): The user or upstream input payload
        context (dict): Runtime context, memory snapshot, mode, etc.

    Returns:
        dict: Agent's output or a structured error message
    """

    # --- 🔍 Resolve path to run.py ---
    base_path = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    run_file_path = os.path.join(base_path, "agents", agent_name, "run.py")

    if not os.path.exists(run_file_path):
        return {
            "error": f"Agent '{agent_name}' does not exist at expected path: {run_file_path}",
            "status": "fail"
        }

    try:
        # --- 📦 Dynamically import run.py ---
        spec = importlib.util.spec_from_file_location(f"{agent_name}_module", run_file_path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)

        # --- ✅ Ensure 'run' function exists ---
        if not hasattr(module, "run"):
            return {
                "error": f"No 'run' function found in agent '{agent_name}'.",
                "status": "fail"
            }

        # --- 🚀 Execute agent.run() ---
        return module.run(input=input_data, context=context)

    except Exception as e:
        # --- ❌ Error Handling ---
        return {
            "error": f"Exception occurred while routing task to '{agent_name}'.",
            "exception": str(e),
            "trace": traceback.format_exc(),
            "status": "error"
        }