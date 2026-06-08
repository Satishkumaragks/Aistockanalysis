from app.orchestration.state import AnalysisState
from app.agents.specialists.technical_analyst import create_technical_agent
from app.agents.crew import run_agent_task


def technical_node(state: AnalysisState) -> dict:
    """Run TechnicalAnalystAgent for the given ticker."""
    agent = create_technical_agent()
    result = run_agent_task(
        agent,
        f"Perform a complete technical analysis for the stock ticker **{state['ticker']}**.\n"
        "1. Fetch and interpret the RSI — identify overbought, oversold, or neutral.\n"
        "2. Fetch and interpret the MACD — identify the trend direction.\n"
        "3. Review recent OHLCV data for notable price patterns.\n"
        "4. Provide a clear technical recommendation: BUY / HOLD / SELL with justification.",
        context=state.get("rag_context", ""),
    )
    return {"technical_result": result}
