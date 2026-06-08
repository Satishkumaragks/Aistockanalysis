import time
from typing import Optional

from app.knowledge.chromadb_client import get_client

_CACHE_TTL_HOURS = 4.0


def get_news_corpus():
    return get_client().get_or_create_collection("news_corpus")


def get_earnings_reports():
    return get_client().get_or_create_collection("earnings_reports")


def get_analysis_cache():
    return get_client().get_or_create_collection("analysis_cache")


def store_report(ticker: str, report: str) -> None:
    """Upsert a completed analysis report into the cache collection."""
    col = get_analysis_cache()
    col.upsert(
        ids=[f"report_{ticker}"],
        documents=[report],
        metadatas=[{"ticker": ticker, "timestamp": time.time()}],
    )


def get_cached_report(ticker: str) -> Optional[str]:
    """Return a cached report if it exists and is under 4 hours old."""
    col = get_analysis_cache()
    try:
        result = col.get(ids=[f"report_{ticker}"], include=["documents", "metadatas"])
    except Exception:
        return None

    if not result["ids"]:
        return None

    metadata = result["metadatas"][0]
    age_hours = (time.time() - float(metadata.get("timestamp", 0))) / 3600
    if age_hours > _CACHE_TTL_HOURS:
        return None

    return result["documents"][0]


def query_news_context(ticker: str, n_results: int = 5) -> list[str]:
    """Query the news corpus for RAG context relevant to a ticker."""
    col = get_news_corpus()
    try:
        results = col.query(
            query_texts=[f"{ticker} financial news analysis sentiment"],
            n_results=n_results,
        )
        docs = results.get("documents", [[]])
        return docs[0] if docs else []
    except Exception:
        return []
