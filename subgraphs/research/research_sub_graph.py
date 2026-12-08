from langgraph.graph import StateGraph, START, END
from subgraphs.research.state import ResearchState
from subgraphs.research.research_entry import research_entry_node
from subgraphs.research.research_agent import research_agent_node
from subgraphs.research.routes import route_after_grading
from subgraphs.research.query_rewrite import query_rewrite_node
from subgraphs.research.retrieval_grader import retrieval_grader_node


research_builder = StateGraph(ResearchState)

research_builder.add_node("research_entry", research_entry_node)
research_builder.add_node("query_rewrite", query_rewrite_node)
research_builder.add_node("retrieval_grader", retrieval_grader_node)
research_builder.add_node("research_agent", research_agent_node)

research_builder.add_edge(START, "research_entry")
research_builder.add_edge("research_entry", "research_agent")
research_builder.add_edge("research_agent", "retrieval_grader")

research_builder.add_conditional_edges(
    "retrieval_grader",
    route_after_grading,
    {
        "END": END,
        "REWRITE": "query_rewrite",
    },
)

research_builder.add_edge("query_rewrite", "research_agent")

research_subgraph = research_builder.compile()