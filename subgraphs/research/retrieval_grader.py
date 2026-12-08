from schemas.structured_schemas import RetrievalVerdict
from llms.llm_clients import evaluator_llm
from prompts.retrieval_grader_prompt import RETRIEVAL_GRADER_PROMPT
from subgraphs.research.state import ResearchState

structured_grader = evaluator_llm.with_structured_output(RetrievalVerdict)


def retrieval_grader_node(state: ResearchState):
    latest_document = state["documents"][-1]["content"]

    result = structured_grader.invoke(
        [
            ("system", RETRIEVAL_GRADER_PROMPT),
            (
                "human",
                f"Query: {state['query']}\n\n"
                f"Documents: {latest_document}",
            ),
        ]
    )

    return {
        "retrieval_verdict": result.verdict,
        "retrieval_confidence": result.confidence,
        "grade_reason": result.reason,
        "node_trace": [
            {
                "node": "retrieval_grader",
                "verdict": result.verdict,
            }
        ],
    }