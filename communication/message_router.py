# ==================================================
# ✅ COMMUNICATION ROUTER: MESSAGE DISPATCHER
# Location: AgentAura/communication/message_router.py
# Purpose: Broadcast or direct messages to one or more agents dynamically
# ==================================================

# --- Imports ---
from runtime.task_router import route_task
from data.feedback_logger import log_output


# --- 🔁 Message Router ---
def route_to_agents(agent_names: list, shared_input: dict, shared_context: dict = None) -> dict:
    """
    Sends the same input/context to multiple agents in parallel (sequentially for now).

    Args:
        agent_names (list): List of agent folder names to invoke
        shared_input (dict): The same input payload sent to each agent
        shared_context (dict): Optional shared context

    Returns:
        dict: Dictionary with results from each agent
    """

    shared_context = shared_context or {}
    results = {}

    for name in agent_names:
        result = route_task(name, shared_input, shared_context)
        log_output(agent_name=name, result=result)
        results[name] = result

    return results


# --- 🧠 Single Task Dispatcher (Alias) ---
def route_to_one(agent_name: str, input_data: dict, context: dict = None) -> dict:
    """
    Shorthand for dispatching to a single agent with context and logging.

    Args:
        agent_name (str): Target agent
        input_data (dict): Task input
        context (dict): Optional context

    Returns:
        dict: Response from agent
    """
    context = context or {}
    result = route_task(agent_name, input_data, context)
    log_output(agent_name=agent_name, result=result)
    return result