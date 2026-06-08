import yfinance as yf
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from typing import Any

_analyzer = SentimentIntensityAnalyzer()


def news_sentiment(ticker: str) -> dict[str, Any]:
    """Fetch recent news headlines and compute VADER sentiment scores."""
    t = yf.Ticker(ticker)
    news_items = t.news or []

    scored = []
    for item in news_items[:15]:
        # yfinance news structure varies by version
        content = item.get("content") or {}
        title = (
            content.get("title")
            or item.get("title")
            or item.get("headline", "")
        )
        if not title:
            continue
        scores = _analyzer.polarity_scores(title)
        scored.append({
            "title": title[:200],
            "compound": scores["compound"],
            "positive": scores["pos"],
            "negative": scores["neg"],
            "neutral": scores["neu"],
        })

    if not scored:
        return {
            "ticker": ticker,
            "avg_compound": 0.0,
            "sentiment": "neutral",
            "headline_count": 0,
            "headlines": [],
        }

    avg_compound = sum(s["compound"] for s in scored) / len(scored)
    sentiment = (
        "positive" if avg_compound > 0.05
        else "negative" if avg_compound < -0.05
        else "neutral"
    )
    return {
        "ticker": ticker,
        "avg_compound": round(avg_compound, 4),
        "sentiment": sentiment,
        "headline_count": len(scored),
        "headlines": scored,
    }
