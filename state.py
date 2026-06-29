from typing import TypedDict, List

class TeamState(TypedDict):
    question: str
    research: str
    draft: str
    review: str
    quality_score: int
    approved: bool
    next_agent: str
    iterations: int
    history: List[str]