# ==================================================
# ✅ MEMORY MANAGER
# Location: AgentAura/memory/memory_manager.py
# Purpose: Read/write/clear short-term, long-term, and episodic memory
# ==================================================

# --- Imports ---
import os
import json
from datetime import datetime
from core_utils.file_ops import load_json, write_json


# --- Paths ---
SHORT_TERM_PATH = "memory/short_term.json"
LONG_TERM_PATH = "memory/long_term.json"
EPISODIC_DIR = "data/logs/episodic/"


# --- 🧠 Memory Manager ---
class MemoryManager:
    def __init__(self):
        os.makedirs(os.path.dirname(SHORT_TERM_PATH), exist_ok=True)
        os.makedirs(EPISODIC_DIR, exist_ok=True)

    # === SHORT TERM ===
    def read_short_term(self) -> dict:
        return load_json(SHORT_TERM_PATH)

    def write_short_term(self, data: dict) -> bool:
        return write_json(SHORT_TERM_PATH, data)

    def clear_short_term(self) -> None:
        write_json(SHORT_TERM_PATH, {})

    # === LONG TERM ===
    def read_long_term(self) -> dict:
        return load_json(LONG_TERM_PATH)

    def write_long_term(self, data: dict) -> bool:
        return write_json(LONG_TERM_PATH, data)

    def clear_long_term(self) -> None:
        write_json(LONG_TERM_PATH, {})

    # === EPISODIC MEMORY ===
    def append_to_episodic(self, event: dict) -> None:
        timestamp = datetime.utcnow().strftime("%Y%m%d_%H%M%S")
        filepath = os.path.join(EPISODIC_DIR, f"episodic_{timestamp}.jsonl")
        with open(filepath, "a") as f:
            f.write(json.dumps(event) + "\n")


# --- 🔁 Static clear for lifecycle_manager ---
def clear_memory() -> None:
    MemoryManager().clear_short_term()
    MemoryManager().clear_long_term()