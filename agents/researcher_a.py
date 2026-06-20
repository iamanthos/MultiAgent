from config import llm

from prompts.researcher_a_prompt import (
    RESEARCHER_A_PROMPT
)


def researcher_a_node(state):

    response = llm.invoke(
        RESEARCHER_A_PROMPT.format(
            query=state["query"]
        )
    )

    print(
        "\n===== RESEARCHER A ====="
    )

    print(
        response.content
    )

    return {
        "research_a":
        response.content
    }