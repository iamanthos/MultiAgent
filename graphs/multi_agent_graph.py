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

from agents.research_agent import (
    research_agent_node
)

from agents.finance_agent import (
    finance_agent_node
)

from agents.rag_agent import (
    rag_agent_node
)

from agents.aggregator import (
    aggregator_node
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

builder.add_node(
    "research_agent",
    research_agent_node
)

builder.add_node(
    "finance_agent",
    finance_agent_node
)

builder.add_node(
    "rag_agent",
    rag_agent_node
)

builder.add_node(
    "aggregator",
    aggregator_node
)

builder.add_node(
    "reviewer",
    reviewer_node
)

builder.add_node(
    "evaluator",
    evaluator_node
)

builder.set_entry_point(
    "supervisor"
)

builder.add_conditional_edges(
    "supervisor",
    route_decision,
    {
        "chat": "chat",
        "calculator": "calculator",
        "researcher": "research_agent"
    }
)

builder.add_edge(
    "research_agent",
    "finance_agent"
)

builder.add_edge(
    "finance_agent",
    "rag_agent"
)

builder.add_edge(
    "rag_agent",
    "aggregator"
)

builder.add_edge(
    "aggregator",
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

builder.add_edge(
    "chat",
    END
)

builder.add_edge(
    "calculator",
    END
)

graph = builder.compile()