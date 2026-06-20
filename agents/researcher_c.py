from config import llm

from prompts.researcher_c_prompt import (
    RESEARCHER_C_PROMPT
)


def researcher_c_node(state):

    response = llm.invoke(
        RESEARCHER_C_PROMPT.format(
            query=state["query"]
        )
    )

    print(
        "\n===== RESEARCHER C ====="
    )

    print(
        response.content
    )

    return {
        "research_c":
        response.content
    }