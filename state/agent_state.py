from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    route: str

    research_output: str

    finance_output: str

    rag_output: str

    report: str

    evaluation: str

    answer: str