from app.orchestration.state import AnalysisState
from app.knowledge.collections import query_news_context


def planner_node(state: AnalysisState) -> dict:
    """Validate and normalise the ticker, then inject ChromaDB RAG context."""
    ticker = state["ticker"].upper().strip()
    context_docs = query_news_context(ticker)
    rag_context = "\n\n".join(context_docs) if context_docs else ""
    return {"ticker": ticker, "rag_context": rag_context}
