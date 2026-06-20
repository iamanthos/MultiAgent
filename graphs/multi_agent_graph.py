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

from agents.chat import (
    chat_node
)

from agents.calculator import (
    calculator_node
)

from agents.research_dispatcher import (
    research_dispatcher_node
)

from agents.researcher_a import (
    researcher_a_node
)

from agents.researcher_b import (
    researcher_b_node
)

from agents.researcher_c import (
    researcher_c_node
)

from agents.research_merger import (
    research_merger_node
)

from agents.writer import (
    writer_node
)

from agents.reviewer import (
    reviewer_node
)

from agents.evaluator import (
    evaluator_node
)


def route_decision(state):

    return state["route"]


builder = StateGraph(
    AgentState
)

# =====================
# Core Nodes
# =====================

builder.add_node(
    "supervisor",
    supervisor_node
)

builder.add_node(
    "chat",
    chat_node
)

builder.add_node(
    "calculator",
    calculator_node
)

# =====================
# Research Nodes
# =====================

builder.add_node(
    "research_dispatcher",
    research_dispatcher_node
)

builder.add_node(
    "researcher_a",
    researcher_a_node
)

builder.add_node(
    "researcher_b",
    researcher_b_node
)

builder.add_node(
    "researcher_c",
    researcher_c_node
)

builder.add_node(
    "research_merger",
    research_merger_node
)

# =====================
# Writing Nodes
# =====================

builder.add_node(
    "writer",
    writer_node
)

builder.add_node(
    "reviewer",
    reviewer_node
)

builder.add_node(
    "evaluator",
    evaluator_node
)

# =====================
# Entry Point
# =====================

builder.set_entry_point(
    "supervisor"
)

# =====================
# Dynamic Routing
# =====================

builder.add_conditional_edges(
    "supervisor",
    route_decision,
    {
        "chat": "chat",
        "calculator": "calculator",
        "researcher": "research_dispatcher"
    }
)

# =====================
# Parallel Research
# =====================

builder.add_edge(
    "research_dispatcher",
    "researcher_a"
)

builder.add_edge(
    "research_dispatcher",
    "researcher_b"
)

builder.add_edge(
    "research_dispatcher",
    "researcher_c"
)

builder.add_edge(
    "researcher_a",
    "research_merger"
)

builder.add_edge(
    "researcher_b",
    "research_merger"
)

builder.add_edge(
    "researcher_c",
    "research_merger"
)

# =====================
# Report Pipeline
# =====================

builder.add_edge(
    "research_merger",
    "writer"
)

builder.add_edge(
    "writer",
    "reviewer"
)

builder.add_edge(
    "reviewer",
    "evaluator"
)

builder.add_edge(
    "evaluator",
    END
)

# =====================
# Direct Routes
# =====================

builder.add_edge(
    "chat",
    END
)

builder.add_edge(
    "calculator",
    END
)

graph = builder.compile()