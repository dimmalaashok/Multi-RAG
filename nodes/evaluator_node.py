from langchain_core.messages import AIMessage
from llms.llm_clients import evaluator_llm
from prompts.evaluation_prompt import EVALUATION_PROMPT
from schemas.structured_schemas import EvaluationResult
from states.parent_state import ParentState

UNVERIFIED_MESSAGE = (
    "I could not verify an answer to this question against the company "
    "documents. Please try rephrasing it, or check with the relevant team "
    "(HR, Finance or IT)."
)

structured_evaluator = evaluator_llm.with_structured_output(EvaluationResult)


def evaluator_node(state: ParentState):
    documents_text = "\n\n".join(
        doc["content"] for doc in state["documents"]
    )

    human_text = (
        f"Question: {state['question']}\n"
        f"Documents: {documents_text}\n"
        f"Answer: {state['answer']}\n"
    )

    result = structured_evaluator.invoke(
        [
            ("system", EVALUATION_PROMPT),
            ("human", human_text),
        ]
    )

    passed = result.grounded and result.complete
    is_final = passed or state["retries"] >= 1

    update = {
        "confidence": result.confidence,
        "grounded": result.grounded,
        "feedback": result.feedback,
        "is_final": is_final,
        "trace_log": [
            {
                "node": "evaluator",
                "grounded": result.grounded,
                "complete": result.complete,
                "confidence": result.confidence,
            }
        ],
    }

    if is_final:
        answer = state["answer"] if result.grounded else UNVERIFIED_MESSAGE
        update["answer"] = answer
        update["messages"] = [AIMessage(content=answer)]

    return update