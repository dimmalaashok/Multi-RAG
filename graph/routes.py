from states.parent_state import ParentState


def route_question(state: ParentState):
    return state["mode"]


def route_after_evaluation(state: ParentState):
    if state["is_final"]:
        return "PASS"
    return "RETRY"