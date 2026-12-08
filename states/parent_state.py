from schemas.structured_schemas import Task
from states.base_state import BaseState


class ParentState(BaseState):
    question: str
    mode: str
    answer: str
    tasks: list[Task]
    confidence: float
    retries: int
    feedback: str
    grounded: bool
    is_final: bool