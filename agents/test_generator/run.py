from core_utils.file_ops import load_yaml
from core_utils.string_tools import clean_string
from communication.message_protocol import call_llm
from memory.memory_manager import read_short_term
from context.context_engine import summarize_context
from data.feedback_logger import log_output

def run(input: dict, context: dict) -> dict:
    """Execute this agent’s logic using prompt + input + context + memory."""
    
    try:
        # Load prompt
        prompt_path = __file__.replace("run.py", "prompt.yaml")
        prompt_template = load_yaml(prompt_path)

        # Enhance context
        short_term_memory = read_short_term()
        summarized_context = summarize_context(context)

        # Construct input
        task_input = {
            "input": input,
            "context": summarized_context,
            "memory": short_term_memory,
            "mode": context.get("mode", "standard")
        }

        # Run LLM call
        response = call_llm(prompt=prompt_template, input=task_input)

        # Log output for feedback loop
        log_output(agent_name=__file__.split('/')[-2], result=response)

        return response if isinstance(response, dict) else {"output": response}

    except Exception as e:
        return {"error": str(e)}
