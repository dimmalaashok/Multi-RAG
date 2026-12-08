from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage
from typing import Annotated, TypedDict
from states.reducers import add_or_reset


class BaseState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]
    conversation_summary: str
    trace_log: Annotated[list[dict], add_or_reset]
    node_trace: Annotated[list[dict], add_or_reset]
    documents: Annotated[list, add_or_reset]