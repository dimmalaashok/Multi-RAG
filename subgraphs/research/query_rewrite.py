from llms.llm_clients import react_llm
from subgraphs.research.state import ResearchState
from prompts.query_rewrite_prompt import QUERY_REWRITE_PROMPT


def query_rewrite_node(state: ResearchState):
    response = react_llm.invoke(
        [
            ("system", QUERY_REWRITE_PROMPT),
            (
                "human",
                f"Original query: {state['query']}\n\n"
                f"Why retrieval failed: {state['grade_reason']}",
            ),
        ]
    )

    new_query = response.content.strip()

    return {
        "query": new_query,
        "attempt": state["attempt"] + 1,
        "node_trace": [
            {
                "node": "query_rewrite",
                "old_query": state["query"],
                "new_query": new_query,
            }
        ],
    }