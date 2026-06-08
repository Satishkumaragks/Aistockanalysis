from pydantic import BaseModel, field_validator
from typing import Optional


class AnalysisRequest(BaseModel):
    ticker: str

    @field_validator("ticker")
    @classmethod
    def validate_ticker(cls, v: str) -> str:
        v = v.strip().upper()
        # Strip .NS suffix for validation, then re-append
        base = v.removesuffix(".NS")
        if not base.isalpha() or not (1 <= len(base) <= 20):
            raise ValueError(
                "Ticker must be alphabetic NSE symbols (e.g. RELIANCE, TCS, INFY). "
                "The .NS suffix is added automatically."
            )
        # Always return with .NS suffix for yfinance NSE market
        return f"{base}.NS"


class JobResponse(BaseModel):
    job_id: str
    status: str = "running"
    cached: bool = False
    message: str = "Analysis started. Poll GET /analyze/{job_id} for results."


class ResultResponse(BaseModel):
    status: str
    ticker: str
    report: Optional[str] = None
    error: Optional[str] = None
    cached: bool = False
