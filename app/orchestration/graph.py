from langgraph.graph import END, StateGraph

from app.orchestration.state import AnalysisState
from app.orchestration.nodes.planner import planner_node
from app.orchestration.nodes.technical import technical_node
from app.orchestration.nodes.fundamental import fundamental_node
from app.orchestration.nodes.sentiment import sentiment_node
from app.orchestration.nodes.aggregator import aggregator_node


def _build_graph():
    graph = StateGraph(AnalysisState)

    graph.add_node("planner", planner_node)
    graph.add_node("technical", technical_node)
    graph.add_node("fundamental", fundamental_node)
    graph.add_node("sentiment", sentiment_node)
    graph.add_node("aggregator", aggregator_node)

    graph.set_entry_point("planner")

    # Fan-out: planner fires all three analysis branches in parallel
    graph.add_edge("planner", "technical")
    graph.add_edge("planner", "fundamental")
    graph.add_edge("planner", "sentiment")

    # Fan-in: aggregator waits for all three branches to complete
    graph.add_edge("technical", "aggregator")
    graph.add_edge("fundamental", "aggregator")
    graph.add_edge("sentiment", "aggregator")

    graph.add_edge("aggregator", END)

    return graph.compile()


_compiled_graph = _build_graph()


async def run_analysis_graph(ticker: str) -> str:
    """Invoke the full analysis pipeline and return the final markdown report."""
    final_state = await _compiled_graph.ainvoke(
        {
            "ticker": ticker,
            "rag_context": "",
            "technical_result": "",
            "fundamental_result": "",
            "sentiment_result": "",
            "final_report": "",
        }
    )
    return final_state.get("final_report", "Analysis did not produce a report.")
