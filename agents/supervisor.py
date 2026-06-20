import json

from config import (
    llm
)

from prompts.supervisor_prompt import (
    SUPERVISOR_PROMPT
)


def supervisor_node(state):

    prompt = SUPERVISOR_PROMPT.format(
        query=state["query"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== SUPERVISOR ====="
    )

    print(
        response.content
    )

    data = json.loads(
        response.content
    )

    return {
        "route":
        data["route"]
    }