from langchain_core.tools import tool
from config import RELEVANCE_THRESHOLD
from retrievers.it_retriever import build_it_retriever

it_retriever = build_it_retriever()


@tool
def it_tool(query: str) -> str:
    """Search the IT policy documents.
    Input: a focused search query. Returns matching policy text with page numbers."""
    docs = it_retriever.invoke(query)

    if not docs:
        return "No relevant IT documents found."

    scores = [
        d.metadata["relevance_score"]
        for d in docs
        if "relevance_score" in d.metadata
    ]

    if scores and max(scores) < RELEVANCE_THRESHOLD:
        return "No relevant IT documents found."

    parts = []
    for d in docs:
        page = d.metadata.get("page")
        label = f"Page {page + 1}" if isinstance(page, int) else "Page unknown"
        parts.append(f"[{label}]\n{d.page_content}")

    return "\n\n".join(parts)