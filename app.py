# ==================================================
# ✅ FRONTEND: AgentAura Streamlit UI
# Location: AgentAura/app.py
# Purpose: Navigate the 8-stage product development lifecycle
# ==================================================

import streamlit as st

# --- Page Config ---
st.set_page_config(page_title="AgentAura 2.0", page_icon="🧠", layout="wide")

# --- Navigation Steps (corrected order) ---
steps = [
    "Reflect",
    "Vision",
    "Requirements",
    "Refinement",
    "Design",
    "Development",
    "Testing",
    "Delivery"
]

# --- Initialize session state ---
if "step" not in st.session_state:
    st.session_state.step = 0

# --- Sidebar Navigation ---
st.sidebar.title("🧭 Navigate")
for i, label in enumerate(steps):
    if st.sidebar.button(f"{i+1}. {label}", key=f"step_{i}"):
        st.session_state.step = i

# --- Stage Header ---
st.title(f"🧠 AgentAura – {steps[st.session_state.step]} Stage")

# --- Render UI for Current Step ---
current = steps[st.session_state.step]

if current == "Reflect":
    st.subheader("🔍 Reflection")
    st.markdown("Analyze existing product state, past feedback, and known gaps.")

elif current == "Vision":
    st.subheader("🌅 Vision")
    st.text_area("Define Product Vision", height=150)

elif current == "Requirements":
    st.subheader("📝 Requirements")
    st.text_area("Input User Requirements", height=150)

elif current == "Refinement":
    st.subheader("🔧 Refinement")
    st.text("Improve, expand, and prioritize raw requirements into actionable features.")

elif current == "Design":
    st.subheader("🧩 Design System")
    st.text_input("High-level Architecture")
    st.text_input("Expected Modules or APIs")

elif current == "Development":
    st.subheader("💻 Development")
    st.text_input("Enter task for agent (e.g., build calculator UI)")
    st.button("Run Code Generator")

elif current == "Testing":
    st.subheader("🧪 Testing")
    st.text("Auto-generated tests will appear here (future integration).")

elif current == "Delivery":
    st.subheader("🚀 Delivery & Deployment")
    st.text("Package, validate, and prepare tool for release.")

# --- Footer ---
st.markdown("---")
st.caption("AgentAura V2 • Modular Product Builder • Powered by GPT-4o")