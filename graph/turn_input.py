from states.reducers import RESET


def build_turn_input(question: str) -> dict:
    """Initial values for every new question.
    """
    return {
        "question": question,
        "mode": "",
        "tasks": [],
        "answer": "",
        "confidence": 0.0,
        "retries": 0,
        "feedback": "",
        "grounded": False,
        "is_final": False,
        "documents": [RESET],
        "trace_log": [RESET],
        "node_trace": [RESET],
    }
