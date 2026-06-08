"""CrewAI @tool wrappers — thin adapters over tool_server.tools functions."""
import json

from crewai.tools import tool

from tool_server.tools.market_data import fetch_market_data
from tool_server.tools.technicals import calc_rsi, calc_macd, calc_bollinger_bands, calc_moving_averages, calc_stochastic, calc_atr
from tool_server.tools.sentiment import news_sentiment
from tool_server.tools.sec_filings import sec_filings


@tool("Fetch market data for a stock ticker")
def market_data_tool(ticker: str) -> str:
    """Fetches OHLCV price data, P/E ratio, EPS, revenue and market cap from Yahoo Finance."""
    return json.dumps(fetch_market_data(ticker), default=str)


@tool("Calculate RSI for a stock ticker")
def rsi_tool(ticker: str) -> str:
    """Calculates the 14-period RSI and returns an overbought/oversold/neutral signal."""
    return json.dumps(calc_rsi(ticker))


@tool("Calculate MACD for a stock ticker")
def macd_tool(ticker: str) -> str:
    """Calculates MACD, signal line and histogram to identify bullish or bearish trends."""
    return json.dumps(calc_macd(ticker))


@tool("Calculate Bollinger Bands for a stock ticker")
def bollinger_bands_tool(ticker: str) -> str:
    """Calculates Bollinger Bands to assess volatility and identify support/resistance levels."""
    return json.dumps(calc_bollinger_bands(ticker))


@tool("Calculate Moving Averages for a stock ticker")
def moving_averages_tool(ticker: str) -> str:
    """Calculates SMA/EMA (20, 50, 200 day) to confirm trend direction."""
    return json.dumps(calc_moving_averages(ticker))


@tool("Calculate Stochastic Oscillator for a stock ticker")
def stochastic_tool(ticker: str) -> str:
    """Calculates the Stochastic Oscillator to identify momentum reversal points."""
    return json.dumps(calc_stochastic(ticker))


@tool("Calculate Average True Range for a stock ticker")
def atr_tool(ticker: str) -> str:
    """Calculates ATR to assess volatility and support risk management."""
    return json.dumps(calc_atr(ticker))


@tool("Fetch news sentiment for a stock ticker")
def news_sentiment_tool(ticker: str) -> str:
    """Fetches recent news headlines and scores them with VADER sentiment analysis."""
    return json.dumps(news_sentiment(ticker))


@tool("Fetch SEC filings for a stock ticker")
def sec_filings_tool(ticker: str) -> str:
    """Retrieves latest SEC 10-K filing metadata from EDGAR for the given ticker."""
    return json.dumps(sec_filings(ticker))
