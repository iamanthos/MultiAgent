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


builder = StateGraph(
    AgentState
)

builder.add_node(
    "supervisor",
    supervisor_node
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

builder.set_entry_point(
    "supervisor"
)

builder.add_edge(
    "supervisor",
    "researcher"
)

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

graph = builder.compile()