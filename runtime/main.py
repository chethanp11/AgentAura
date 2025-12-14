# ==================================================
# ✅ RUNTIME ENTRYPOINT: MAIN RUNNER
# Location: AgentAura/runtime/main.py
# Purpose: Parse CLI args, build context, execute agent chain
# ==================================================

# --- Imports ---
import argparse
import json
from runtime.sequence_runner import run_sequence
from memory.memory_manager import MemoryManager
from execution.mode_dispatcher import get_mode_config


# --- 🚀 Main Execution ---
def main():
    # --- 🧾 CLI Argument Parser ---
    parser = argparse.ArgumentParser(description="Run AgentAura V2 task sequence.")
    parser.add_argument("--agents", type=str, required=True, help="Comma-separated list of agents to run.")
    parser.add_argument("--goal", type=str, required=True, help="Primary goal or instruction for the sequence.")
    parser.add_argument("--mode", type=str, default="standard", help="Optional execution mode (standard/dev/test/debug).")

    args = parser.parse_args()

    # --- 🧠 Runtime Mode Config ---
    runtime_cfg = get_mode_config()

    # --- 🧠 Build Input and Context ---
    agent_list = [a.strip() for a in args.agents.split(",") if a.strip()]
    goal = args.goal.strip()

    input_data = {
        "goal": goal
    }

    context = {
        "mode": args.mode.strip(),
        "summary": f"Executing task: {goal}",
        "runtime": runtime_cfg
    }

    # --- 💾 Load Short-Term Memory ---
    memory = MemoryManager()
    context["memory"] = memory.read_short_term()

    # --- 🔁 Run Agent Sequence ---
    result = run_sequence(agent_list, input_data, context)

    # --- 💾 Save Updated Memory ---
    memory.write_short_term(context.get("memory", {}))

    # --- 📤 Output Final Result ---
    print("\n=== 🧠 AgentAura Execution Summary ===")
    print("Status       :", result.get("status"))
    print("Final Output :", json.dumps(result.get("final_output", {}), indent=2))
    print("\nTrace Log:")
    for line in result.get("trace", []):
        print(" -", line)


# --- 🟢 Entrypoint ---
if __name__ == "__main__":
    main()