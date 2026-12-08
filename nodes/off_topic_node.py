from langchain_core.messages import AIMessage
from states.parent_state import ParentState

OFF_TOPIC_MESSAGE = (
    "This assistant currently supports "
    "HR, Finance and IT questions only."
)


def off_topic_node(state: ParentState):
    return {
        "answer": OFF_TOPIC_MESSAGE,
        "messages": [AIMessage(content=OFF_TOPIC_MESSAGE)],
        "trace_log": [{"node": "off_topic", "question": state["question"]}],
    }