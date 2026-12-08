from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from states.parent_state import ParentState
from graph.routes import route_question, route_after_evaluation
from nodes.planner_node import planner_node
from nodes.direct_node import direct_node
from nodes.off_topic_node import off_topic_node
from nodes.rag_entry_node import rag_entry_node
from nodes.generator_node import generator_node
from nodes.evaluator_node import evaluator_node
from nodes.retry_node import retry_node
from nodes.summary_node import summary_node
from workers.assign_work import assign_work
from subgraphs.research.research_sub_graph import research_subgraph

main_builder = StateGraph(ParentState)

main_builder.add_node("planner", planner_node)
main_builder.add_node("direct", direct_node)
main_builder.add_node("off_topic", off_topic_node)
main_builder.add_node("rag_entry", rag_entry_node)
main_builder.add_node("research_subgraph", research_subgraph)
main_builder.add_node("generator", generator_node)
main_builder.add_node("evaluator", evaluator_node)
main_builder.add_node("retry", retry_node)
main_builder.add_node("summary", summary_node)

main_builder.add_edge(START, "summary")
main_builder.add_edge("summary", "planner")

main_builder.add_conditional_edges(
    "planner",
    route_question,
    {
        "DIRECT": "direct",
        "RAG": "rag_entry",
        "OFF_TOPIC": "off_topic",
    },
)
main_builder.add_edge("direct", END)
main_builder.add_edge("off_topic", END)

main_builder.add_conditional_edges(
    "rag_entry",
    assign_work,
    ["research_subgraph"],
)
main_builder.add_edge("research_subgraph", "generator")
main_builder.add_edge("generator", "evaluator")

main_builder.add_conditional_edges(
    "evaluator",
    route_after_evaluation,
    {
        "PASS": END,
        "RETRY": "retry",
    },
)
main_builder.add_edge("retry", "generator")

app = main_builder.compile(checkpointer=InMemorySaver())