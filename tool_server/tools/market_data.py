import yfinance as yf
from typing import Any


def fetch_market_data(ticker: str, period: str = "3mo") -> dict[str, Any]:
    """Fetch OHLCV price data and key fundamentals from Yahoo Finance."""
    t = yf.Ticker(ticker)
    df = t.history(period=period)

    if df.empty:
        return {"error": f"No market data found for ticker '{ticker}'"}

    info = t.info or {}

    ohlcv_tail = (
        df[["Open", "High", "Low", "Close", "Volume"]]
        .tail(10)
        .reset_index()
        .to_dict(orient="records")
    )
    # Serialize Timestamps and numpy scalars to JSON-safe types
    for row in ohlcv_tail:
        for k, v in row.items():
            if hasattr(v, "isoformat"):
                row[k] = v.isoformat()
            elif hasattr(v, "item"):
                row[k] = v.item()

    return {
        "ticker": ticker,
        "current_price": info.get("currentPrice") or info.get("regularMarketPrice"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "forward_pe": info.get("forwardPE"),
        "eps": info.get("trailingEps"),
        "revenue": info.get("totalRevenue"),
        "profit_margin": info.get("profitMargins"),
        "52_week_high": info.get("fiftyTwoWeekHigh"),
        "52_week_low": info.get("fiftyTwoWeekLow"),
        "analyst_target": info.get("targetMeanPrice"),
        "ohlcv_tail": ohlcv_tail,
    }
