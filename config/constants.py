# ==================================================
# ✅ CONFIG CONSTANTS
# Location: AgentAura/config/constants.py
# Purpose: Define global constants for models, thresholds, tags, limits
# ==================================================

# --- 🌍 Global Paths ---
AGENTS_DIR = "agents"
LOGS_DIR = "data/logs"
MEMORY_DIR = "memory"
DATA_DIR = "data"


# --- 🔐 LLM Model Defaults ---
DEFAULT_LLM_MODEL = "gpt-4"
DEFAULT_TEMPERATURE = 0.3
DEFAULT_TOP_P = 1.0


# --- 🧠 Memory & Context Limits ---
MAX_SHORT_TERM_ITEMS = 5
MAX_CONTEXT_LENGTH = 4096  # tokens


# --- ✅ Agent Status Flags ---
AGENT_STATUS_ACTIVE = "active"
AGENT_STATUS_DISABLED = "disabled"


# --- 🧪 Runtime Modes ---
MODES = ["standard", "debug", "dev", "test"]


# --- 🏷️ Logging Tags ---
TAG_TEST = "test"
TAG_CLEANUP = "cleanup"
TAG_REFLECT = "reflection"
TAG_DEPLOY = "deploy"
TAG_SUMMARIZE = "summarize"


# --- 📦 Output Keys ---
KEY_OUTPUT = "output"
KEY_ERROR = "error"
KEY_TRACE = "trace"