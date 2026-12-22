# AgentAura

AgentAura explores how specialist AI agents can share the work of building software. A Streamlit interface organizes the process into eight stages, from reflecting on an idea to delivering a product.

## Explore the prototype

| To understand | Start here |
| --- | --- |
| How the user moves through each stage | [Streamlit interface](app.py) |
| How a task reaches an agent | [Sequence runner](runtime/sequence_runner.py) and [task router](runtime/task_router.py) |
| How an agent uses instructions and context | [Code review prompt](agents/code_reviewer/prompt.yaml) and [implementation](agents/code_reviewer/run.py) |
| What agents remember between steps | [Memory manager](memory/memory_manager.py) |

## Try the interface

From the repository root, run `python -m streamlit run app.py` with Streamlit installed. Select **Requirements**, then **Design**, to explore the stage navigation.

The interface is a prototype. To follow execution separately, trace one review request through the sequence runner. Its logging dependency, `data.feedback_logger`, is external to this checkout.
