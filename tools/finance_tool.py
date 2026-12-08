from langchain_core.tools import tool
from config import RELEVANCE_THRESHOLD
from retrievers.finance_retriever import build_finance_retriever

finance_retriever = build_finance_retriever()


@tool
def finance_tool(query: str) -> str:
    """Search the FINANCE policy documents.
    Input: a focused search query. Returns matching policy text with page numbers."""
    docs = finance_retriever.invoke(query)

    if not docs:
        return "No relevant FINANCE documents found."

    scores = [
        d.metadata["relevance_score"]
        for d in docs
        if "relevance_score" in d.metadata
    ]

    if scores and max(scores) < RELEVANCE_THRESHOLD:
        return "No relevant FINANCE documents found."

    parts = []
    for d in docs:
        page = d.metadata.get("page")
        label = f"Page {page + 1}" if isinstance(page, int) else "Page unknown"
        parts.append(f"[{label}]\n{d.page_content}")

    return "\n\n".join(parts)