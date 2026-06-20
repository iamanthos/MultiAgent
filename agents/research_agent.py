from config import llm

from prompts.research_prompt import (
    RESEARCH_PROMPT
)


def research_agent_node(state):

    response = llm.invoke(
        RESEARCH_PROMPT.format(
            query=state["query"]
        )
    )

    print(
        "\n===== RESEARCH AGENT ====="
    )

    print(
        response.content
    )

    return {
        "research_output":
        response.content
    }