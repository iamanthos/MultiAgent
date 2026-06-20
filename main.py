from graphs.multi_agent_graph import (
    graph
)

query = input(
    "Enter your question: "
)

result = graph.invoke(
    {
        "query": query
    }
)

print(
    "\n===== FINAL ANSWER ====="
)

print(
    result["answer"]
)