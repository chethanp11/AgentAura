# ==================================================
# ✅ RUNTIME SEQUENCER: AGENT CHAIN EXECUTION
# Location: AgentAura/runtime/sequence_runner.py
# Purpose: Executes a list of agents in sequence with shared input + context
# ==================================================

# --- Imports ---
from runtime.task_router import route_task
from data.feedback_logger import log_output
import traceback


# --- 🔁 Agent Sequence Runner ---
def run_sequence(agent_list: list, input_data: dict, context: dict = None) -> dict:
    """
    Run a sequence of agents with shared input and evolving context.

    Args:
        agent_list (list): Ordered list of agent folder names
        input_data (dict): Initial input passed to the first agent
        context (dict): Shared runtime context (memory, mode, etc.)

    Returns:
        dict: Final output from the last agent or error log
    """

    context = context or {}
    last_output = {}
    trace_log = []

    for agent_name in agent_list:
        try:
            trace_log.append(f"➡️ Running agent: {agent_name}")
            result = route_task(agent_name, input_data, context)

            # Log output
            log_output(agent_name=agent_name, result=result)

            if "error" in result:
                trace_log.append(f"❌ Agent {agent_name} failed: {result['error']}")
                return {
                    "status": "fail",
                    "error": result.get("error"),
                    "trace": trace_log
                }

            # Update input and context
            input_data = result.get("output", result)
            context[f"{agent_name}_output"] = input_data
            trace_log.append(f"✅ Agent {agent_name} completed.")

            last_output = input_data

        except Exception as e:
            trace_log.append(f"🔥 Exception in {agent_name}: {str(e)}")
            trace_log.append(traceback.format_exc())
            return {
                "status": "crash",
                "agent": agent_name,
                "exception": str(e),
                "trace": trace_log
            }

    return {
        "status": "success",
        "final_output": last_output,
        "trace": trace_log
    }