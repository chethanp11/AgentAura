# ==================================================
# ✅ MANUAL TEST ENTRYPOINT
# Location: AgentAura/test_manual.py
# Purpose: Run any agent or support module manually
# ==================================================

import importlib.util
import sys
import os
import json

# --- Default mock input/context ---
DEFAULT_INPUT = {
    "goal": "Write a simple function that returns square of a number"
}

DEFAULT_CONTEXT = {
    "mode": "test",
    "summary": "Manual CLI test",
    "memory": {
        "prior_tasks": [],
        "config_flags": {"verbose": True}
    }
}

# --- Dynamic Module Import ---
def load_module(path):
    path = os.path.abspath(path)
    module_name = os.path.splitext(os.path.basename(path))[0]
    spec = importlib.util.spec_from_file_location(module_name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

# --- Manual Execution ---
def run_manual(file_path):
    try:
        mod = load_module(file_path)

        if hasattr(mod, "run"):
            return mod.run(DEFAULT_INPUT, DEFAULT_CONTEXT)
        elif hasattr(mod, "execute"):
            return mod.execute(**DEFAULT_INPUT)
        else:
            return {
                "status": "fail",
                "error": "No `run()` or `execute()` method found.",
                "output": {},
                "trace": [f"Missing method in {file_path}"]
            }

    except Exception as e:
        return {
            "status": "fail",
            "error": str(e),
            "output": {},
            "trace": [f"Exception occurred while running {file_path}"]
        }

# --- CLI Entry ---
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 manual_test.py <relative_path_to_file.py>")
        sys.exit(1)

    filepath = sys.argv[1]
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        sys.exit(1)

    result = run_manual(filepath)

    # --- Display Output ---
    print("\n=== 🧠 Manual Execution Summary ===")
    print("Module    :", filepath)
    print("Status    :", result.get("status", "unknown"))
    print("Output    :", json.dumps(result.get("output", {}), indent=2))

    if "error" in result:
        print("\nError     :", result["error"])
    if "trace" in result:
        print("Trace:")
        for line in result["trace"]:
            print(" -", line)