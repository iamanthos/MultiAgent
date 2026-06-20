from langgraph.graph import (
    StateGraph,
    END
)

from state.agent_state import (
    AgentState
)

from agents.supervisor import (
    supervisor_node
)

from agents.researcher import (
    researcher_node
)

from agents.writer import (
    writer_node
)

from agents.reviewer import (
    reviewer_node
)

from agents.calculator import (
    calculator_node
)

from agents.chat import (
    chat_node
)


def route_decision(state):

    return state["route"]


builder = StateGraph(
    AgentState
)

# ====================
# Nodes
# ====================

builder.add_node(
    "supervisor",
    supervisor_node
)

builder.add_node(
    "calculator",
    calculator_node
)

builder.add_node(
    "researcher",
    researcher_node
)

builder.add_node(
    "writer",
    writer_node
)

builder.add_node(
    "reviewer",
    reviewer_node
)

builder.add_node(
    "chat",
    chat_node
)

# ====================
# Entry Point
# ====================

builder.set_entry_point(
    "supervisor"
)

# ====================
# Conditional Routing
# ====================

builder.add_conditional_edges(
    "supervisor",
    route_decision,
    {
        "calculator": "calculator",
        "researcher": "researcher",
        "chat": "chat"
    }
)

# ====================
# Research Pipeline
# ====================

builder.add_edge(
    "researcher",
    "writer"
)

builder.add_edge(
    "writer",
    "reviewer"
)

builder.add_edge(
    "reviewer",
    END
)

# ====================
# Direct Routes
# ====================

builder.add_edge(
    "calculator",
    END
)

builder.add_edge(
    "chat",
    END
)

graph = builder.compile()