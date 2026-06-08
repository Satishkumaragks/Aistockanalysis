import os

from crewai import Agent, Crew, LLM, Process, Task


def get_llm() -> LLM:
    return LLM(
        model=os.environ.get("OPENAI_MODEL", "VIO:GPT-4o"),
        api_key=os.environ.get("OPENAI_API_KEY", ""),
        base_url=os.environ.get("OPENAI_BASE_URL"),
    )


def run_agent_task(agent: Agent, task_description: str, context: str = "") -> str:
    """Run a single agent with one task and return the result as a string."""
    full_description = (
        f"{task_description}\n\n### Background Context\n{context}"
        if context.strip()
        else task_description
    )
    task = Task(
        description=full_description,
        expected_output="A detailed, structured analysis in markdown format.",
        agent=agent,
    )
    crew = Crew(agents=[agent], tasks=[task], process=Process.sequential, verbose=False)
    result = crew.kickoff()
    return result.raw if hasattr(result, "raw") else str(result)
