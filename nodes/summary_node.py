from langchain_core.messages import RemoveMessage
from llms.llm_clients import summary_llm
from prompts.summary_prompt import SUMMARY_PROMPT
from states.parent_state import ParentState

KEEP_MESSAGES = 6


def summary_node(state: ParentState):
    messages = state.get("messages") or []

    if not messages:
        return {
            "conversation_summary": "",
            "trace_log": [{"node": "summary", "skipped": True}],
        }

    messages_text = "\n".join(
        f"{message.type}: {message.content}" for message in messages
    )

    previous_summary = state.get("conversation_summary", "")

    if previous_summary:
        human_text = (
            f"Previous summary:\n{previous_summary}\n\n"
            f"Recent messages:\n{messages_text}"
        )
    else:
        human_text = messages_text

    response = summary_llm.invoke(
        [
            ("system", SUMMARY_PROMPT),
            ("human", human_text),
        ]
    )

    old_messages = messages[:-KEEP_MESSAGES]

    return {
        "conversation_summary": response.content,
        "messages": [
            RemoveMessage(id=message.id)
            for message in old_messages
            if message.id
        ],
        "trace_log": [{"node": "summary"}],
    }