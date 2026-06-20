from config import (
    llm
)

from prompts.evaluator_prompt import (
    EVALUATOR_PROMPT
)


def evaluator_node(state):

    prompt = EVALUATOR_PROMPT.format(
        report=state["answer"]
    )

    response = llm.invoke(
        prompt
    )

    print(
        "\n===== EVALUATION ====="
    )

    print(
        response.content
    )

    final_answer = f"""
{state["answer"]}

=======================

EVALUATION

{response.content}
"""

    return {
        "evaluation":
        response.content,

        "answer":
        f"""
    {state["answer"]}

    ====================

    EVALUATION

    {response.content}
    """
    }