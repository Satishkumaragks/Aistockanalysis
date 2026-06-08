from crewai import Agent
from app.agents.crew import get_llm
from app.agents.tools import news_sentiment_tool


def create_sentiment_agent() -> Agent:
    return Agent(
        role="Market Sentiment Analyst",
        goal=(
            "Assess the current market sentiment for a stock by analysing recent news "
            "headlines and VADER sentiment scores to identify bullish or bearish catalysts."
        ),
        backstory=(
            "You specialise in natural language processing applied to financial news. "
            "You use VADER sentiment scoring and qualitative judgment to gauge how the "
            "market narrative around a stock is shifting."
        ),
        tools=[news_sentiment_tool],
        llm=get_llm(),
        verbose=False,
        allow_delegation=False,
    )
