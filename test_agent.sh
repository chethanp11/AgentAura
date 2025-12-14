#!/bin/bash
# ==================================================
# ✅ SCRIPT: test_agent.sh
# Location: ~/Dev/AgentAura/test_agent.sh
# Purpose: Manually test any agent or support module using test_manual.py
# Usage: ./test_agent.sh agents/code_cleaner/run.py
# ==================================================

# --- ENV SETUP ---
source ~/Dev/envs/jupyter_dev/bin/activate
cd ~/Dev/AgentAura

# --- CHECK ARGUMENT ---
if [ -z "$1" ]; then
  echo "❌ Usage: ./test_agent.sh <relative_path_to_file.py>"
  echo "Example: ./test_agent.sh agents/code_cleaner/run.py"
  exit 1
fi

# --- RUN TEST ---
echo "🔁 Running test for: $1"
python3 manual_test.py "$1"