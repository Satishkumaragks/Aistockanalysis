"""MCP stdio tool server — run standalone with: python tool_server/server.py"""
import json
import os
import sys

# Ensure project root is on sys.path when invoked directly
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mcp.server.fastmcp import FastMCP

from tool_server.tools.market_data import fetch_market_data
from tool_server.tools.technicals import calc_rsi, calc_macd, calc_bollinger_bands, calc_moving_averages, calc_stochastic, calc_atr
from tool_server.tools.sentiment import news_sentiment
from tool_server.tools.sec_filings import sec_filings

mcp_server = FastMCP("stock-analysis-tools")


@mcp_server.tool()
def market_data(ticker: str, period: str = "3mo") -> str:
    """Fetch OHLCV price data, P/E ratio, EPS and market cap for a stock ticker."""
    return json.dumps(fetch_market_data(ticker, period), default=str)


@mcp_server.tool()
def rsi(ticker: str, period: int = 14) -> str:
    """Calculate RSI (Relative Strength Index) to identify overbought or oversold conditions."""
    return json.dumps(calc_rsi(ticker, period))


@mcp_server.tool()
def macd(ticker: str) -> str:
    """Calculate MACD indicator to identify trend direction and momentum."""
    return json.dumps(calc_macd(ticker))


@mcp_server.tool()
def bollinger_bands(ticker: str, window: int = 20) -> str:
    """Calculate Bollinger Bands for volatility assessment and support/resistance levels."""
    return json.dumps(calc_bollinger_bands(ticker, window))


@mcp_server.tool()
def moving_averages(ticker: str) -> str:
    """Calculate SMA/EMA (20, 50, 200 day) to identify trend direction."""
    return json.dumps(calc_moving_averages(ticker))


@mcp_server.tool()
def stochastic(ticker: str, window: int = 14) -> str:
    """Calculate Stochastic Oscillator for momentum reversal points."""
    return json.dumps(calc_stochastic(ticker, window))


@mcp_server.tool()
def atr(ticker: str, window: int = 14) -> str:
    """Calculate Average True Range for volatility assessment and risk management."""
    return json.dumps(calc_atr(ticker, window))


@mcp_server.tool()
def news_sentiment_tool(ticker: str) -> str:
    """Fetch recent news headlines and compute VADER sentiment scores for a ticker."""
    return json.dumps(news_sentiment(ticker))


@mcp_server.tool()
def sec_filing(ticker: str, filing_type: str = "10-K") -> str:
    """Fetch latest SEC filing metadata from EDGAR for a stock ticker."""
    return json.dumps(sec_filings(ticker, filing_type))


if __name__ == "__main__":
    mcp_server.run()
