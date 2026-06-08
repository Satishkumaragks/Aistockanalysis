from crewai import Agent
from app.agents.crew import get_llm
from app.agents.tools import market_data_tool, sec_filings_tool


def create_researcher_agent() -> Agent:
    return Agent(
        role="Market Research Analyst",
        goal=(
            "Gather comprehensive raw market data and SEC regulatory filings "
            "for the given stock ticker to support downstream analysis."
        ),
        backstory=(
            "You are a seasoned financial researcher with 15 years of experience "
            "collecting and interpreting equity market data and SEC regulatory filings. "
            "You are meticulous, data-driven, and always cite your sources."
        ),
        tools=[market_data_tool, sec_filings_tool],
        llm=get_llm(),
        verbose=False,
        allow_delegation=False,
    )
