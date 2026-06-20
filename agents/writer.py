from config import (
    llm
)

from prompts.writer_prompt import (
    WRITER_PROMPT
)


def writer_node(state):

    prompt = WRITER_PROMPT.format(
        research=state["research"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== REPORT ====="
    )

    print(
        response.content
    )

    return {

        "report":
        response.content,

        "answer":
        response.content
    }