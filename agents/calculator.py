from config import (
    llm
)

from tools.calculator import (
    calculate
)

from prompts.calculator_prompt import (
    CALCULATOR_PROMPT
)


def calculator_node(state):

    prompt = CALCULATOR_PROMPT.format(
        query=state["query"]
    )

    response = llm.invoke(
        prompt
    )

    expression = response.content.strip()

    print(
        "\n===== EXPRESSION ====="
    )

    print(
        expression
    )

    result = calculate(
        expression
    )

    print(
        "\n===== CALCULATOR ====="
    )

    print(
        result
    )

    return {
        "answer":
        result
    }