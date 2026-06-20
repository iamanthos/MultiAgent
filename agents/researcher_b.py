from config import llm

from prompts.researcher_b_prompt import (
    RESEARCHER_B_PROMPT
)


def researcher_b_node(state):

    response = llm.invoke(
        RESEARCHER_B_PROMPT.format(
            query=state["query"]
        )
    )

    print(
        "\n===== RESEARCHER B ====="
    )

    print(
        response.content
    )

    return {
        "research_b":
        response.content
    }