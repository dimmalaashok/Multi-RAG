from states.parent_state import ParentState


def retry_node(state: ParentState):
    retries = state["retries"] + 1

    return {
        "retries": retries,
        "trace_log": [
            {"node": "retry", "retry_count": retries}
        ],
    }