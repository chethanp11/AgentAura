#!/bin/bash

# Activate virtualenv
source ~/Dev/envs/jupyter_dev/bin/activate
cd ~/Dev/AgentAura/

# Set PYTHONPATH so Streamlit can import AgentAura modules
export PYTHONPATH="/home/ubuntu/Dev"

# Port to use
PORT=8501

# Kill any existing Streamlit instance on that port
PID=$(lsof -ti tcp:$PORT)
if [ -n "$PID" ]; then
  echo "⚠️ Killing existing Streamlit process on port $PORT (PID=$PID)"
  kill -9 $PID
fi

# Start the portal (admin_control/portal.py) using correct port
echo "🖥️ Starting AgentAura 2.0 on port $PORT..."
streamlit run app.py --server.port $PORT --server.address 0.0.0.0