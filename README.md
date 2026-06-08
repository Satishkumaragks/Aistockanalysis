# AI Stock Analysis Platform

A fully local, multi-agent AI pipeline for stock analysis.

**Stack:** FastAPI → LangGraph → CrewAI → MCP Tools → ChromaDB

```
POST /analyze {"ticker":"AAPL"}
        │ BackgroundTask
   LangGraph graph.ainvoke()
        │
   planner_node  ──────────────────────────────────┐
        │                                           │  (parallel)
   ┌────┴──────────────┬──────────────────┐         │
   │                   │                  │         │
technical_node  fundamental_node  sentiment_node    │
   │                   │                  │         │
   └────────────────────────────────────┬─┘         │
                                 aggregator_node ───┘
                                        │
                              ChromaDB cache write
                                        │
                              GET /analyze/{job_id}  → markdown report
```

---

## Quick Start

### 1. Install dependencies

```bash
cd stock-analysis-platform
pip install -r requirements.txt
```

### 2. Configure your OpenAI key

```bash
cp .env.example .env
# Edit .env — set OPENAI_API_KEY=sk-...
```

### 3. Start the server

```bash
uvicorn app.main:app --reload
```

Server is now live at `http://localhost:8000`.

---

## API

### Health check
```bash
curl http://localhost:8000/health
# {"status":"ok","version":"2.0"}
```

### Submit a ticker for analysis
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
# {"job_id":"abc-123","status":"running","cached":false,"message":"Analysis started..."}
```

### Poll for the result
```bash
curl http://localhost:8000/analyze/abc-123
# {"status":"complete","ticker":"AAPL","report":"# AAPL Investment Report\n...","cached":false}
```

A second `POST /analyze` for the same ticker within 4 hours returns instantly from ChromaDB.

---

## MCP Tool Server (standalone)

The tools also run as a standalone MCP stdio server for use with any MCP client:

```bash
python tool_server/server.py
```

---

## Project Structure

```
stock-analysis-platform/
├── app/
│   ├── main.py                        # FastAPI app + job_store
│   ├── models.py                      # Pydantic request/response models
│   ├── orchestration/
│   │   ├── graph.py                   # LangGraph state graph
│   │   ├── state.py                   # AnalysisState TypedDict
│   │   └── nodes/
│   │       ├── planner.py
│   │       ├── technical.py
│   │       ├── fundamental.py
│   │       ├── sentiment.py
│   │       └── aggregator.py
│   ├── agents/
│   │   ├── crew.py                    # run_agent_task() helper
│   │   ├── tools.py                   # CrewAI @tool wrappers
│   │   └── specialists/
│   │       ├── researcher.py
│   │       ├── technical_analyst.py
│   │       ├── fundamental_analyst.py
│   │       ├── sentiment_analyst.py
│   │       └── writer.py
│   └── knowledge/
│       ├── chromadb_client.py         # Singleton PersistentClient
│       └── collections.py             # Collections + cache helpers
├── tool_server/
│   ├── server.py                      # MCP stdio server entrypoint
│   └── tools/
│       ├── market_data.py             # yfinance OHLCV + fundamentals
│       ├── technicals.py              # RSI + MACD via ta library
│       ├── sentiment.py               # VADER news sentiment (free)
│       └── sec_filings.py             # SEC EDGAR API (free)
├── chroma_db/                         # ChromaDB local persistence
├── .env.example
├── requirements.txt
└── README.md
```

---

## External APIs

| API | Free? | Used for |
|-----|-------|---------|
| Yahoo Finance (`yfinance`) | ✅ | Market data, news headlines |
| VADER Sentiment | ✅ | News scoring (runs locally) |
| SEC EDGAR | ✅ | 10-K filings |
| OpenAI `gpt-4o-mini` | Paid (~$0.05/analysis) | Powers all 5 agents |
