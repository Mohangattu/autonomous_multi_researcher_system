from typing import Literal
from pydantic import BaseModel

class SupervisorDecision(BaseModel):
    reasoning: str
    next_agent: Literal[
        "researcher",
        "writer",
        "reviewer",
        "finish"
    ]

class ReviewResult(BaseModel):
    score: int
    approved: bool
    feedback: str