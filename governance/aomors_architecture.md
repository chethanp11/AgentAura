# ⚙️ AOMORS Architecture

**AOMORS** stands for:

> **Agent-Oriented Modular Operating Runtime System**

It is the architectural backbone of AgentAura.  
All components — agents, orchestration, memory, communication — are treated as **modular, autonomous, interchangeable agents**.

---

## 🧱 Key Principles

| Principle        | Description |
|------------------|-------------|
| **Agent-Oriented** | Every unit is a focused, callable agent — even utilities, testers, and planners. |
| **Modular**        | Each agent has its own folder, `run.py`, and `prompt.yaml`. It can be tested and executed independently. |
| **Runtime-Based**  | No static pipelines — all execution is driven dynamically via `task_router`, `sequence_runner`, and user intent. |
| **Context-Driven** | Agents receive full context + memory + prompt, not just narrow inputs. |
| **Scalable**       | Agents can grow in number without changing system architecture — no nested hierarchies or monoliths. |
| **Governed**       | All behavior is constrained by `permissions_matrix.json`, `ethics_checker`, and system memory. |

---

## 🧠 Component Responsibilities

| Component       | Role |
|------------------|------|
| `agents/`        | Modular task agents |
| `runtime/`       | Orchestration, task routing |
| `memory/`        | Short-term, long-term, episodic memory |
| `context/`       | Prompt assembly and summarization |
| `communication/` | Messaging and dispatch logic |
| `execution/`     | Lifecycle, mode switching |
| `governance/`    | Ethics, identity, permissions, philosophy |
| `data/`          | Feedback logs, test records, analytics |

---

## 🧩 Execution Flow

User Input → task_orchestrator →
sequence_runner → task_router →
agents//run.py
↓
context + memory + prompt injected
↓
agent produces result → logs → passes to next agent

---

## 📌 Vision

> Build a living, composable system that can evolve its intelligence and behavior — while staying grounded in mission, ethics, and purpose.