import yfinance as yf
import ta
from typing import Any


def _get_close(ticker: str, period: str):
    t = yf.Ticker(ticker)
    df = t.history(period=period)
    if df.empty:
        raise ValueError(f"No price data for ticker '{ticker}'")
    return df


def _get_ohlcv(ticker: str, period: str):
    """Get full OHLCV dataframe."""
    t = yf.Ticker(ticker)
    return t.history(period=period)


def calc_rsi(ticker: str, period: int = 14) -> dict[str, Any]:
    """Calculate RSI to identify overbought/oversold conditions."""
    try:
        df = _get_close(ticker, "3mo")
        close = df["Close"].squeeze()
        rsi_series = ta.momentum.RSIIndicator(close=close, window=period).rsi()
        latest_rsi = float(rsi_series.iloc[-1])
        signal = (
            "overbought" if latest_rsi > 70
            else "oversold" if latest_rsi < 30
            else "neutral"
        )
        return {
            "ticker": ticker,
            "rsi": round(latest_rsi, 2),
            "signal": signal,
            "window": period,
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}


def calc_macd(ticker: str) -> dict[str, Any]:
    """Calculate MACD indicator to identify trend direction and momentum."""
    try:
        df = _get_close(ticker, "6mo")
        close = df["Close"].squeeze()
        macd_ind = ta.trend.MACD(close=close)
        macd_val = float(macd_ind.macd().iloc[-1])
        signal_val = float(macd_ind.macd_signal().iloc[-1])
        hist_val = float(macd_ind.macd_diff().iloc[-1])
        return {
            "ticker": ticker,
            "macd": round(macd_val, 4),
            "signal_line": round(signal_val, 4),
            "histogram": round(hist_val, 4),
            "trend": "bullish" if hist_val > 0 else "bearish",
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}


def calc_bollinger_bands(ticker: str, window: int = 20) -> dict[str, Any]:
    """Calculate Bollinger Bands to assess volatility and support/resistance."""
    try:
        df = _get_close(ticker, "3mo")
        close = df["Close"].squeeze()
        bb = ta.volatility.BollingerBands(close=close, window=window, window_dev=2)
        latest_close = float(close.iloc[-1])
        middle = float(bb.bollinger_mavg().iloc[-1])
        upper = float(bb.bollinger_hband().iloc[-1])
        lower = float(bb.bollinger_lband().iloc[-1])
        bb_pct = float(bb.bollinger_pband().iloc[-1]) * 100
        
        position = (
            "near_upper" if latest_close > (upper - (upper - middle) * 0.1)
            else "near_lower" if latest_close < (lower + (middle - lower) * 0.1)
            else "mid_range"
        )
        return {
            "ticker": ticker,
            "upper_band": round(upper, 2),
            "middle_band": round(middle, 2),
            "lower_band": round(lower, 2),
            "bb_position_pct": round(bb_pct, 2),
            "position": position,
            "volatility": "high" if (upper - lower) / middle > 0.1 else "normal",
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}


def calc_moving_averages(ticker: str) -> dict[str, Any]:
    """Calculate SMA/EMA for trend confirmation (20, 50, 200 day)."""
    try:
        df = _get_close(ticker, "1y")
        close = df["Close"].squeeze()
        latest_close = float(close.iloc[-1])
        
        sma_20 = float(ta.trend.sma_indicator(close=close, window=20).iloc[-1])
        sma_50 = float(ta.trend.sma_indicator(close=close, window=50).iloc[-1])
        sma_200 = float(ta.trend.sma_indicator(close=close, window=200).iloc[-1])
        
        ema_12 = float(ta.trend.ema_indicator(close=close, window=12).iloc[-1])
        ema_26 = float(ta.trend.ema_indicator(close=close, window=26).iloc[-1])
        
        # Trend signals
        short_trend = "up" if latest_close > sma_20 else "down"
        medium_trend = "up" if sma_50 > sma_200 else "down"
        long_trend = "up" if sma_200 > sma_200 * 0.95 else "down"
        
        return {
            "ticker": ticker,
            "current_price": round(latest_close, 2),
            "sma_20": round(sma_20, 2),
            "sma_50": round(sma_50, 2),
            "sma_200": round(sma_200, 2),
            "ema_12": round(ema_12, 2),
            "ema_26": round(ema_26, 2),
            "short_trend": short_trend,
            "medium_trend": medium_trend,
            "long_trend": long_trend,
            "overall_trend": "bullish" if (short_trend == "up" and medium_trend == "up") else "bearish",
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}


def calc_stochastic(ticker: str, window: int = 14) -> dict[str, Any]:
    """Calculate Stochastic Oscillator for momentum reversal points."""
    try:
        df = _get_ohlcv(ticker, "3mo")
        high = df["High"].squeeze()
        low = df["Low"].squeeze()
        close = df["Close"].squeeze()
        
        stoch = ta.momentum.StochasticOscillator(high=high, low=low, close=close, window=window)
        k_line = float(stoch.stoch().iloc[-1])
        d_line = float(stoch.stoch_signal().iloc[-1])
        
        signal = (
            "overbought" if k_line > 80
            else "oversold" if k_line < 20
            else "neutral"
        )
        
        return {
            "ticker": ticker,
            "k_line": round(k_line, 2),
            "d_line": round(d_line, 2),
            "signal": signal,
            "crossover": "bullish" if k_line > d_line else "bearish",
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}


def calc_atr(ticker: str, window: int = 14) -> dict[str, Any]:
    """Calculate Average True Range for volatility & risk management."""
    try:
        df = _get_ohlcv(ticker, "3mo")
        high = df["High"].squeeze()
        low = df["Low"].squeeze()
        close = df["Close"].squeeze()
        
        atr_ind = ta.volatility.AverageTrueRange(high=high, low=low, close=close, window=window)
        atr_val = float(atr_ind.average_true_range().iloc[-1])
        latest_close = float(close.iloc[-1])
        atr_pct = (atr_val / latest_close) * 100
        
        return {
            "ticker": ticker,
            "atr": round(atr_val, 2),
            "atr_percent": round(atr_pct, 2),
            "volatility_level": "high" if atr_pct > 3 else "medium" if atr_pct > 1 else "low",
        }
    except Exception as exc:
        return {"ticker": ticker, "error": str(exc)}
