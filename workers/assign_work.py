from langgraph.types import Send
from states.parent_state import ParentState


def assign_work(state: ParentState):
    return [
        Send(
            "research_subgraph",
            {
                "domain": task.domain,
                "query": task.query,
                "original_query": task.query,
                "attempt": 0,
                "top_score": 0.0,
                "retrieval_confidence": 0.0,
                "grade_reason": "",
                "node_trace": [],
            },
        )
        for task in state["tasks"]
    ]