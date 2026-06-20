from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    route: str

    task: str

    research: str

    report: str

    answer: str