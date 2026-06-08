from typing import TypedDict


class AnalysisState(TypedDict):
    ticker: str
    rag_context: str
    technical_result: str
    fundamental_result: str
    sentiment_result: str
    final_report: str
