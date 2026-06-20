from typing import TypedDict


class AgentState(TypedDict, total=False):

    query: str

    task: str

    research: str

    report: str

    answer: str