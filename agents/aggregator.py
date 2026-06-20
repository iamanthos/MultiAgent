from config import llm

from prompts.aggregator_prompt import (
    AGGREGATOR_PROMPT
)


def aggregator_node(state):

    prompt = AGGREGATOR_PROMPT.format(
        research=state.get(
            "research_output",
            ""
        ),
        finance=state.get(
            "finance_output",
            ""
        ),
        rag=state.get(
            "rag_output",
            ""
        )
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== AGGREGATED REPORT ====="
    )

    print(
        response.content
    )

    return {
        "report":
        response.content
    }