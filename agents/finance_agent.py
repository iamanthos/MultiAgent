from config import llm

from prompts.finance_prompt import (
    FINANCE_PROMPT
)


def finance_agent_node(state):

    response = llm.invoke(
        FINANCE_PROMPT.format(
            query=state["query"]
        )
    )

    print(
        "\n===== FINANCE AGENT ====="
    )

    print(
        response.content
    )

    return {
        "finance_output":
        response.content
    }