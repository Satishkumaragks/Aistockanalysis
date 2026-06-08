from crewai import Agent
from app.agents.crew import get_llm
from app.agents.tools import market_data_tool, sec_filings_tool


def create_fundamental_agent() -> Agent:
    return Agent(
        role="Fundamental Analysis Specialist",
        goal=(
            "Evaluate a company's financial health by analysing P/E ratio, EPS, "
            "revenue trends and SEC filings to provide a valuation outlook."
        ),
        backstory=(
            "You are a CFA-certified equity analyst with expertise in fundamental "
            "valuation using P/E multiples and earnings quality assessment. "
            "You rely on SEC filings and financial statements for evidence-based conclusions."
        ),
        tools=[market_data_tool, sec_filings_tool],
        llm=get_llm(),
        verbose=False,
        allow_delegation=False,
    )
