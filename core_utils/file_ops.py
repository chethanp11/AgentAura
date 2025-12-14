# ==================================================
# ✅ CORE UTILITY: FILE OPS
# Location: AgentAura/core_utils/file_ops.py
# Purpose: Read/write YAML, JSON, TXT files across the system
# ==================================================

# --- Imports ---
import json
import yaml
import os


# --- 📥 Load YAML ---
def load_yaml(filepath: str) -> dict:
    """
    Load a YAML file and return its contents.

    Args:
        filepath (str): Full path to .yaml file

    Returns:
        dict: Parsed YAML content or empty dict
    """
    try:
        with open(filepath, "r") as f:
            return yaml.safe_load(f) or {}
    except Exception:
        return {}


# --- 📤 Write YAML ---
def write_yaml(filepath: str, data: dict) -> bool:
    try:
        with open(filepath, "w") as f:
            yaml.dump(data, f, default_flow_style=False)
        return True
    except Exception:
        return False


# --- 📥 Load JSON ---
def load_json(filepath: str) -> dict:
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except Exception:
        return {}


# --- 📤 Write JSON ---
def write_json(filepath: str, data: dict) -> bool:
    try:
        with open(filepath, "w") as f:
            json.dump(data, f, indent=2)
        return True
    except Exception:
        return False


# --- 📥 Load Text ---
def load_text(filepath: str) -> str:
    try:
        with open(filepath, "r") as f:
            return f.read()
    except Exception:
        return ""


# --- 📤 Write Text ---
def write_text(filepath: str, text: str) -> bool:
    try:
        with open(filepath, "w") as f:
            f.write(text)
        return True
    except Exception:
        return False