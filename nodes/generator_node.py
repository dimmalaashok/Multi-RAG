from llms.llm_clients import generator_llm
from prompts.generator_prompt import GENERATOR_PROMPT
from states.parent_state import ParentState


def generator_node(state: ParentState):
    documents_text = "\n\n".join(
        f"Domain: {doc.get('domain')}\nContent: {doc.get('content')}"
        for doc in state["documents"]
    )

    feedback = state.get("feedback", "")
    feedback_block = ""

    if state["retries"] >= 1 and feedback and feedback.strip().upper() != "OK":
        feedback_block = (
            "\nReviewer feedback on your previous answer:\n"
            f"{feedback}\n\n"
            "Write a corrected answer that fixes these problems.\n"
        )

    response = generator_llm.invoke(
        [
            ("system", GENERATOR_PROMPT),
            (
                "human",
                f"Question: {state['question']}\n"
                f"Documents: {documents_text}\n"
                f"Conversation Summary: {state['conversation_summary']}\n"
                f"{feedback_block}",
            ),
        ]
    )

    return {
        "answer": response.content,
        "trace_log": [
            {
                "node": "generator",
                "document_count": len(state["documents"]),
            }
        ],
    }
