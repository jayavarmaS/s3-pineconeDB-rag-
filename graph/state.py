from typing import TypedDict


class GraphState(TypedDict):

    question: str

    matches: list

    grounded: bool

    answer: str

    citations: list