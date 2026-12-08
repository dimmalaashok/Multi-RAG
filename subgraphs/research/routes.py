from subgraphs.research.state import ResearchState


def route_after_grading(state: ResearchState):
    if state["retrieval_verdict"] == "RELEVANT":
        return "END"

    if state["attempt"] < 1:
        return "REWRITE"

    return "END"