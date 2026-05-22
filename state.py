from typing import TypedDict, List


class LegalState(TypedDict):
    query: str
    tasks: List[str]
    retrieved_docs: List[str]
    analysis: str
    strategy: str
    review: str
    final_response: str