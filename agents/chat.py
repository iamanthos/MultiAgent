from config import (
    llm
)


def chat_node(state):

    response = llm.invoke(
        state["query"]
    )

    print(
        "\n===== CHAT ====="
    )

    print(
        response.content
    )

    return {
        "answer":
        response.content
    }