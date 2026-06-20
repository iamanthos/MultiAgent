from config import (
    llm
)

from prompts.reviewer_prompt import (
    REVIEWER_PROMPT
)


def reviewer_node(state):

    prompt = REVIEWER_PROMPT.format(
        report=state["report"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== REVIEWED REPORT ====="
    )

    print(
        response.content
    )

    return {

        "answer":
        response.content
    }