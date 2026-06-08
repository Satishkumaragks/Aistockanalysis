import os
from contextlib import asynccontextmanager
from pathlib import Path
from uuid import uuid4

from dotenv import load_dotenv
from fastapi import BackgroundTasks, FastAPI, HTTPException
from fastapi.responses import FileResponse, StreamingResponse
from app.utils.pdf_generator import generate_pdf_report
from fastapi.staticfiles import StaticFiles

from app.knowledge.collections import get_analysis_cache, get_cached_report
from app.models import AnalysisRequest, JobResponse, ResultResponse
from app.orchestration.graph import run_analysis_graph

_STATIC_DIR = Path(__file__).parent / "static"

load_dotenv()

job_store: dict = {}


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Warm up ChromaDB on startup so the first request is not slowed by cold init
    get_analysis_cache()
    yield


app = FastAPI(
    title="AI Stock Analysis Platform",
    version="2.0",
    description="Multi-agent AI pipeline: LangGraph + CrewAI + MCP + ChromaDB",
    lifespan=lifespan,
)

app.mount("/static", StaticFiles(directory=str(_STATIC_DIR)), name="static")


@app.get("/", include_in_schema=False)
async def root():
    return FileResponse(str(_STATIC_DIR / "index.html"))


async def _run_analysis_task(job_id: str, ticker: str) -> None:
    try:
        report = await run_analysis_graph(ticker)
        job_store[job_id] = {
            "status": "complete",
            "ticker": ticker,
            "report": report,
            "cached": False,
        }
    except Exception as exc:
        job_store[job_id] = {
            "status": "error",
            "ticker": ticker,
            "report": None,
            "error": str(exc),
            "cached": False,
        }


@app.get("/health")
async def health():
    return {"status": "ok", "version": "2.0"}


@app.post("/analyze", response_model=JobResponse, status_code=202)
async def analyze(request: AnalysisRequest, background_tasks: BackgroundTasks):
    ticker = request.ticker

    # Fast path — return a pre-complete job backed by the ChromaDB cache
    cached_report = get_cached_report(ticker)
    if cached_report:
        job_id = str(uuid4())
        job_store[job_id] = {
            "status": "complete",
            "ticker": ticker,
            "report": cached_report,
            "cached": True,
        }
        return JobResponse(
            job_id=job_id,
            status="complete",
            cached=True,
            message="Returning cached analysis (< 4 hours old).",
        )

    job_id = str(uuid4())
    job_store[job_id] = {
        "status": "running",
        "ticker": ticker,
        "report": None,
        "cached": False,
    }
    background_tasks.add_task(_run_analysis_task, job_id, ticker)
    return JobResponse(job_id=job_id)


@app.get("/analyze/{job_id}", response_model=ResultResponse)
async def get_result(job_id: str):
    job = job_store.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found.")
    return ResultResponse(**job)


@app.get("/analyze/{job_id}/export/pdf")
async def export_pdf(job_id: str):
    """Export analysis report as PDF."""
    job = job_store.get(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail=f"Job '{job_id}' not found.")
    
    if job["status"] != "complete":
        raise HTTPException(status_code=400, detail="Analysis not complete yet. Check back in a moment.")
    
    if not job.get("report"):
        raise HTTPException(status_code=400, detail="No report available for export.")
    
    ticker = job.get("ticker", "unknown")
    pdf_bytes = generate_pdf_report(job["report"], ticker)
    
    return StreamingResponse(
        iter([pdf_bytes]),
        media_type="application/pdf",
        headers={"Content-Disposition": f"attachment; filename=analysis_{ticker}_{job_id[:8]}.pdf"}
    )
