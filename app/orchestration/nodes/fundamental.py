from app.orchestration.state import AnalysisState
from app.agents.specialists.fundamental_analyst import create_fundamental_agent
from app.agents.crew import run_agent_task


def fundamental_node(state: AnalysisState) -> dict:
    """Run FundamentalAnalystAgent for the given ticker."""
    agent = create_fundamental_agent()
    result = run_agent_task(
        agent,
        f"Perform a comprehensive fundamental analysis for the stock ticker **{state['ticker']}**.\n"
        "1. Fetch key financial metrics: P/E ratio, EPS, revenue, profit margin, market cap.\n"
        "2. Retrieve the latest SEC 10-K filing and summarise key financial highlights.\n"
        "3. Assess the company's valuation relative to its fundamentals.\n"
        "4. Identify key financial risks and growth drivers.\n"
        "5. Provide a valuation verdict: UNDERVALUED / FAIRLY VALUED / OVERVALUED.",
        context=state.get("rag_context", ""),
    )
    return {"fundamental_result": result}
