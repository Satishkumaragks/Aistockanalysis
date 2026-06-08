# AI Stock Analysis Platform - Workflow Diagram

## System Architecture & Data Flow

```mermaid
graph TB
    %% Styling
    classDef api fill:#3498db,stroke:#2980b9,stroke-width:2px,color:#fff
    classDef ui fill:#9b59b6,stroke:#8e44ad,stroke-width:2px,color:#fff
    classDef cache fill:#e74c3c,stroke:#c0392b,stroke-width:2px,color:#fff
    classDef orchestration fill:#2ecc71,stroke:#27ae60,stroke-width:2px,color:#fff
    classDef agent fill:#f39c12,stroke:#d68910,stroke-width:2px,color:#fff
    classDef tool fill:#16a085,stroke:#138d75,stroke-width:2px,color:#fff
    classDef external fill:#34495e,stroke:#2c3e50,stroke-width:2px,color:#fff
    classDef output fill:#c0392b,stroke:#a93226,stroke-width:2px,color:#fff

    %% Input Layer
    Browser["🌐 Web Browser"]:::ui
    Input["📝 User Input<br/>NSE Ticker"]:::ui

    %% API Layer
    API["FastAPI Server<br/>POST /analyze"]:::api
    Health["GET /health"]:::api
    PDFExport["GET /analyze/{id}/export/pdf"]:::api

    %% Cache Layer
    ChromaDB["ChromaDB<br/>Knowledge Base"]:::cache
    CacheCheck{"🔍 Cache Hit?<br/>< 4 hours"}:::cache
    CachedResult["✓ Return Cached<br/>Report"]:::cache

    %% Orchestration Layer
    LangGraph["LangGraph<br/>StateGraph"]:::orchestration
    Planner["📋 Planner Node<br/>Validate + Context"]:::orchestration

    %% Agent Execution - Parallel
    TechAgent["🔧 Technical Agent<br/>RSI, MACD, Bollinger<br/>MA, Stochastic, ATR"]:::agent
    FundAgent["📊 Fundamental Agent<br/>P/E, Earnings,<br/>Analyst Targets"]:::agent
    SentAgent["💬 Sentiment Agent<br/>News Analysis<br/>VADER Scoring"]:::agent

    %% Aggregation
    Aggregator["📝 Report Aggregator<br/>Synthesize Results"]:::agent

    %% Tool Layer (MCP)
    MarketData["📈 Market Data Tool<br/>Yahoo Finance"]:::tool
    RSITool["📊 RSI Calculator"]:::tool
    MACDTool["📈 MACD Calculator"]:::tool
    BBTool["🎯 Bollinger Bands"]:::tool
    MATool["➡️ Moving Averages"]:::tool
    StochTool["📉 Stochastic Osc."]:::tool
    ATRTool["⚡ ATR Calculator"]:::tool
    SentimentTool["💭 News Sentiment"]:::tool
    SECTool["📄 SEC Filings"]:::tool

    %% External Data Sources
    YFinance["Yahoo Finance<br/>OHLCV Data"]:::external
    NewsAPI["News Sources<br/>Headlines"]:::external
    EDGAR["SEC EDGAR<br/>10-K Filings"]:::external

    %% Output Layer
    Report["📄 Analysis Report<br/>Markdown Format"]:::output
    PDFFile["📕 PDF Export<br/>Professional Format"]:::output
    Cache_Store["💾 Store in Cache<br/>ChromaDB"]:::cache

    %% Connections
    Browser --> Input
    Input --> API
    API --> CacheCheck

    %% Cache Path
    CacheCheck -->|Yes| CachedResult
    CachedResult --> Report
    Report --> Browser

    %% Analysis Path
    CacheCheck -->|No| ChromaDB
    ChromaDB --> LangGraph
    LangGraph --> Planner

    %% Parallel Agent Execution
    Planner --> TechAgent
    Planner --> FundAgent
    Planner --> SentAgent

    %% Technical Agent Tools
    TechAgent --> MarketData
    TechAgent --> RSITool
    TechAgent --> MACDTool
    TechAgent --> BBTool
    TechAgent --> MATool
    TechAgent --> StochTool
    TechAgent --> ATRTool

    %% Fundamental Agent Tools
    FundAgent --> MarketData
    FundAgent --> SECTool

    %% Sentiment Agent Tools
    SentAgent --> SentimentTool

    %% External Data
    MarketData --> YFinance
    SentimentTool --> NewsAPI
    SECTool --> EDGAR

    %% Aggregation
    TechAgent --> Aggregator
    FundAgent --> Aggregator
    SentAgent --> Aggregator

    %% Output Generation
    Aggregator --> Report
    Report --> Cache_Store
    Cache_Store --> Browser

    %% PDF Export
    API --> PDFExport
    PDFExport --> Report
    Report --> PDFFile
    PDFFile --> Browser

    Health --> API
```

---

## Component Colors & Meanings

| Color | Component | Purpose |
|-------|-----------|---------|
| 🔵 Blue | **API Layer** | REST endpoints (FastAPI) |
| 🟣 Purple | **UI Layer** | Web browser interface |
| 🔴 Red | **Cache Layer** | ChromaDB persistence |
| 🟢 Green | **Orchestration** | LangGraph workflow |
| 🟠 Orange | **Agents** | CrewAI specialists |
| 🟦 Teal | **Tools** | MCP tool implementations |
| 🟩 Dark Gray | **External** | Third-party data sources |
| 🔴 Dark Red | **Output** | Final deliverables |

---

## Data Flow Summary

```
1️⃣  INPUT PHASE
   Browser → API (/analyze) → Ticker Input (NSE format)

2️⃣  CACHE PHASE
   API checks ChromaDB for cached report (< 4 hours)
   ├─ HIT → Return immediately (marked as "cached")
   └─ MISS → Proceed to analysis

3️⃣  ORCHESTRATION PHASE
   LangGraph.StateGraph orchestrates 5 nodes:
   ├─ Planner: Validates ticker, queries context
   └─ Parallel execution:
      ├─ Technical Analysis (TechnicalAgent)
      ├─ Fundamental Analysis (FundamentalAgent)
      └─ Sentiment Analysis (SentimentAgent)

4️⃣  AGENT EXECUTION
   Each agent runs 3-7 tools in parallel:
   
   TechnicalAgent (7 tools):
   ├─ market_data (price, volume, fundamentals)
   ├─ calc_rsi (momentum indicator)
   ├─ calc_macd (trend identifier)
   ├─ calc_bollinger_bands (volatility bands)
   ├─ calc_moving_averages (trend confirmation)
   ├─ calc_stochastic (momentum reversals)
   └─ calc_atr (volatility assessment)

   FundamentalAgent (2 tools):
   ├─ market_data (P/E, EPS, revenue)
   └─ sec_filings (10-K metadata from EDGAR)

   SentimentAgent (1 tool):
   └─ news_sentiment (VADER scoring on headlines)

5️⃣  AGGREGATION PHASE
   ReportWriterAgent synthesizes results:
   └─ Combines technical + fundamental + sentiment
   └─ Generates structured markdown report

6️⃣  CACHING PHASE
   Store report in ChromaDB:
   └─ 4-hour TTL for next identical ticker

7️⃣  OUTPUT PHASE
   Two options:
   ├─ Option A: Browser displays markdown report
   └─ Option B: /export/pdf endpoint → PDF download
```

---

## Parallel Execution Timeline

```
          Planner
            │
    ┌───────┼───────┐
    ▼       ▼       ▼
 Tech(7)  Fund(2) Sent(1)  ← All run simultaneously
    │       │       │
    └───────┼───────┘
            ▼
       Aggregator
            │
            ▼
          Report
            │
    ┌───────┴───────┐
    ▼               ▼
 Display         Export PDF
  (HTML)          (ReportLab)
```

**Speed benefit:** All 3 agents execute in parallel via LangGraph's `ainvoke()`.
- Total analysis time: ~60-90 seconds
- Without parallelization: ~120-150 seconds

---

## Tool Integration Architecture

```
┌─────────────────────────────────────────┐
│         FastAPI Application             │
├─────────────────────────────────────────┤
│                                         │
│  ┌───────────────────────────────────┐  │
│  │   CrewAI Agents (5 specialists)   │  │
│  │                                   │  │
│  │  ┌──────────────────────────────┐ │  │
│  │  │ CrewAI @tool() Wrappers (11) │ │  │
│  │  │ - market_data_tool           │ │  │
│  │  │ - rsi_tool (RSI)             │ │  │
│  │  │ - macd_tool (MACD)           │ │  │
│  │  │ - bollinger_bands_tool       │ │  │
│  │  │ - moving_averages_tool       │ │  │
│  │  │ - stochastic_tool            │ │  │
│  │  │ - atr_tool (ATR)             │ │  │
│  │  │ - news_sentiment_tool        │ │  │
│  │  │ - sec_filings_tool           │ │  │
│  │  │                              │ │  │
│  │  │ ▼ Direct imports (no IPC)    │ │  │
│  │  │                              │ │  │
│  │  │ ┌──────────────────────────┐ │ │  │
│  │  │ │ Tool Server Modules      │ │ │  │
│  │  │ │ (tool_server/tools/)     │ │ │  │
│  │  │ │                          │ │ │  │
│  │  │ │ - technicals.py (7 fn)   │ │ │  │
│  │  │ │ - market_data.py         │ │ │  │
│  │  │ │ - sentiment.py           │ │ │  │
│  │  │ │ - sec_filings.py         │ │ │  │
│  │  │ │                          │ │ │  │
│  │  │ │ ▼ Third-party libs       │ │ │  │
│  │  │ │                          │ │ │  │
│  │  │ │ - yfinance (OHLCV)       │ │ │  │
│  │  │ │ - ta (RSI, MACD, etc)    │ │ │  │
│  │  │ │ - vaderSentiment         │ │ │  │
│  │  │ │ - httpx (SEC EDGAR API)  │ │ │  │
│  │  │ └──────────────────────────┘ │ │  │
│  │  │                              │ │  │
│  │  │ ▼ Public Data Sources        │ │  │
│  │  │                              │ │  │
│  │  │ - Yahoo Finance (FREE)       │ │  │
│  │  │ - SEC EDGAR (FREE)           │ │  │
│  │  │ - News feeds (FREE)          │ │  │
│  │  └──────────────────────────────┘ │  │
│  │                                   │  │
│  └───────────────────────────────────┘  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ PDF Generator (reportlab)         │  │
│  └───────────────────────────────────┘  │
│                                         │
│  ┌───────────────────────────────────┐  │
│  │ ChromaDB Cache (persistent)       │  │
│  └───────────────────────────────────┘  │
│                                         │
└─────────────────────────────────────────┘
```

---

## Request/Response Flow

```
REQUEST:
POST /analyze
{
  "ticker": "RELIANCE"
}
           │
           ▼
    Validate & normalize
    "RELIANCE" → "RELIANCE.NS"
           │
           ▼
    Check cache (< 4 hours?)
           │
    ┌──────┴──────┐
    ▼             ▼
  MISS          HIT
    │             │
    ▼             ▼
 Analyze      Return
    │         instantly
    ▼
 Generate report
    │
    ▼
RESPONSE:
{
  "job_id": "uuid",
  "status": "running|complete",
  "ticker": "RELIANCE.NS",
  "cached": false,
  "report": "Executive Summary\n...",
  "error": null
}
```

---

## Key Metrics

| Metric | Value |
|--------|-------|
| **Total Tools** | 11 (MCP + CrewAI wrappers) |
| **Parallel Agents** | 3 (Tech, Fund, Sentiment) |
| **Technical Indicators** | 7 (RSI, MACD, BB, MA, Stoch, ATR) |
| **Analysis Time** | 60-90 seconds |
| **Cache TTL** | 4 hours |
| **NSE Market Scope** | ✓ Auto .NS suffix |
| **Dependencies** | 15 packages (all free tier) |
| **Code Size** | ~1,400 LOC Python |
| **API Endpoints** | 5 (analyze, result, export/pdf, health, root) |
| **Data Sources** | 3 (Yahoo Finance, SEC EDGAR, News) |

