from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    route: str

    research_a: str
    research_b: str
    research_c: str

    research: str

    report: str

    evaluation: str

    answer: str