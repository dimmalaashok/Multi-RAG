from langchain_core.messages import AIMessage
from llms.llm_clients import generator_llm
from prompts.direct_prompt import DIRECT_PROMPT
from states.parent_state import ParentState


def direct_node(state: ParentState):
    response = generator_llm.invoke(
        [
            ("system", DIRECT_PROMPT),
            ("human", state["question"]),
        ]
    )

    return {
        "answer": response.content,
        "messages": [AIMessage(content=response.content)],
        "trace_log": [
            {"node": "direct", "question": state["question"]}
        ],
    }