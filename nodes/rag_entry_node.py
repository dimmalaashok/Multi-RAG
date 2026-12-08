from states.parent_state import ParentState


def rag_entry_node(state: ParentState):
    return {
        "trace_log": [
            {"node": "rag_entry", "task_count": len(state["tasks"])}
        ]
    }