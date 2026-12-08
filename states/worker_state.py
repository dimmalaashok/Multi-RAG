from states.base_state import BaseState


class WorkerState(BaseState):
    domain: str
    query: str
    original_query: str
    attempt: int
    top_score: float
    retrieval_confidence: float
    retrieval_verdict: str
    grade_reason: str