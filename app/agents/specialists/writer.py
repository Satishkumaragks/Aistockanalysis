from crewai import Agent
from app.agents.crew import get_llm


def create_writer_agent() -> Agent:
    return Agent(
        role="Investment Report Writer",
        goal=(
            "Synthesise technical, fundamental and sentiment analyses into a clear, "
            "actionable investment report with an overall Buy / Hold / Sell recommendation."
        ),
        backstory=(
            "You are a senior equity research analyst who excels at communicating "
            "complex financial analysis in clear, structured markdown reports. "
            "Your reports always include an executive summary, key findings per domain, "
            "key risks, and a final recommendation with a price target range."
        ),
        tools=[],
        llm=get_llm(),
        verbose=False,
        allow_delegation=False,
    )
