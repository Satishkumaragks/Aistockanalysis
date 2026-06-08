import httpx
from typing import Any

_HEADERS = {
    "User-Agent": "AI-Stock-Analysis-Platform research@example.com",
    "Accept": "application/json",
}
_EDGAR_SEARCH = "https://efts.sec.gov/LATEST/search-index"


def sec_filings(ticker: str, filing_type: str = "10-K") -> dict[str, Any]:
    """Fetch latest SEC filing metadata from the EDGAR free API."""
    try:
        resp = httpx.get(
            _EDGAR_SEARCH,
            params={
                "q": f'"{ticker}"',
                "forms": filing_type,
                "dateRange": "custom",
                "startdt": "2020-01-01",
            },
            headers=_HEADERS,
            timeout=15.0,
        )
        resp.raise_for_status()
        data = resp.json()
        hits = data.get("hits", {}).get("hits", [])

        if not hits:
            return {
                "ticker": ticker,
                "filing_type": filing_type,
                "summary": f"No {filing_type} filings found for {ticker} via EDGAR search.",
            }

        hit = hits[0].get("_source", {})
        entity_id = hit.get("entity_id", "")
        return {
            "ticker": ticker,
            "filing_type": filing_type,
            "company_name": hit.get("entity_name", ticker),
            "filed_at": hit.get("file_date", ""),
            "period": hit.get("period_of_report", ""),
            "accession_number": hit.get("accession_no", ""),
            "edgar_url": (
                f"https://www.sec.gov/cgi-bin/browse-edgar"
                f"?action=getcompany&CIK={entity_id}"
                f"&type={filing_type}&dateb=&owner=include&count=5"
            ),
        }
    except httpx.HTTPStatusError as exc:
        return {"ticker": ticker, "filing_type": filing_type, "error": f"HTTP {exc.response.status_code}"}
    except Exception as exc:
        return {"ticker": ticker, "filing_type": filing_type, "error": str(exc)}
