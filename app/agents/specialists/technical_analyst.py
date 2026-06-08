from crewai import Agent
from app.agents.crew import get_llm
from app.agents.tools import (
    rsi_tool, macd_tool, market_data_tool,
    bollinger_bands_tool, moving_averages_tool, stochastic_tool, atr_tool
)


def create_technical_agent() -> Agent:
    return Agent(
        role="Technical Analysis Expert",
        goal=(
            "Analyze comprehensive technical indicators (RSI, MACD, Bollinger Bands, Moving Averages, "
            "Stochastic Oscillator, ATR) to provide a clear technical BUY / HOLD / SELL recommendation."
        ),
        backstory=(
            "You are a chartered market technician with deep expertise in quantitative "
            "technical analysis. You interpret RSI, MACD, Bollinger Bands, moving averages, stochastic "
            "oscillator and ATR volatility metrics to forecast price movements with precision."
        ),
        tools=[
            rsi_tool, macd_tool, market_data_tool,
            bollinger_bands_tool, moving_averages_tool, stochastic_tool, atr_tool
        ],
        llm=get_llm(),
        verbose=False,
        allow_delegation=False,
    )
