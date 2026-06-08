from app.orchestration.state import AnalysisState
from app.agents.specialists.writer import create_writer_agent
from app.agents.crew import run_agent_task
from app.knowledge.collections import store_report


def aggregator_node(state: AnalysisState) -> dict:
    """Synthesise all three analyses into a final report and cache it in ChromaDB."""
    agent = create_writer_agent()

    combined_context = (
        f"## Technical Analysis\n{state.get('technical_result', 'Not available')}\n\n"
        f"---\n\n## Fundamental Analysis\n{state.get('fundamental_result', 'Not available')}\n\n"
        f"---\n\n## Sentiment Analysis\n{state.get('sentiment_result', 'Not available')}"
    ).strip()

    report = run_agent_task(
        agent,
        f"Synthesise the following three independent analyses for **{state['ticker']}** "
        "into a single, comprehensive investment research report.\n\n"
        "The report must include:\n"
        "1. Executive Summary (2-3 sentences)\n"
        "2. Technical Outlook\n"
        "3. Fundamental Outlook\n"
        "4. Market Sentiment\n"
        "5. Key Risks\n"
        "6. Final Recommendation (BUY / HOLD / SELL) with price target range\n\n"
        "Format the entire report in clean markdown.",
        context=combined_context,
    )

    store_report(state["ticker"], report)
    return {"final_report": report}
