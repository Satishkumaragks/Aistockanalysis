from app.orchestration.state import AnalysisState
from app.agents.specialists.sentiment_analyst import create_sentiment_agent
from app.agents.crew import run_agent_task


def sentiment_node(state: AnalysisState) -> dict:
    """Run SentimentAnalystAgent for the given ticker."""
    agent = create_sentiment_agent()
    result = run_agent_task(
        agent,
        f"Perform a sentiment analysis for the stock ticker **{state['ticker']}**.\n"
        "1. Fetch recent news headlines and their VADER sentiment scores.\n"
        "2. Calculate the overall sentiment (positive / neutral / negative).\n"
        "3. Identify the most significant positive and negative news catalysts.\n"
        "4. Assess how current market sentiment may impact short-term price movement.\n"
        "5. Provide a sentiment signal: BULLISH / NEUTRAL / BEARISH.",
        context=state.get("rag_context", ""),
    )
    return {"sentiment_result": result}
