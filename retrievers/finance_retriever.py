from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever, ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import FlashrankRerank
from knowledge_base.finance_db import build_finance_vectorstore

def build_finance_retriever():
    vector_store = build_finance_vectorstore()
    vector_retriever = vector_store.as_retriever(search_kwargs={"k": 5})

    stored = vector_store.get()
    docs = [
        Document(page_content=text, metadata=meta or {})
        for text, meta in zip(stored["documents"], stored["metadatas"])
    ]

    bm25_retriever = BM25Retriever.from_documents(docs)
    bm25_retriever.k = 5

    hybrid_retriever = EnsembleRetriever(
        retrievers=[vector_retriever, bm25_retriever],
        weights=[0.6, 0.4]
    )

    compressor = FlashrankRerank(top_n=6)

    return ContextualCompressionRetriever(
        base_compressor=compressor,
        base_retriever=hybrid_retriever
    )