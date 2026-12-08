from subgraphs.research.state import ResearchState


def research_entry_node(state: ResearchState):
    return {
        "node_trace": [
            {
                "node": "research_entry",
                "domain": state["domain"],
                "query": state["query"],
            }
        ]
    }