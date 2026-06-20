from config import (
    llm
)

from prompts.researcher_prompt import (
    RESEARCHER_PROMPT
)


def researcher_node(state):

    prompt = RESEARCHER_PROMPT.format(
        query=state["query"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== RESEARCH ====="
    )

    print(
        response.content
    )

    return {
        "research":
        response.content
    }