"""
ta_client.py — Technical indicator formulas (obsidian-finance)

Latest-bar values of RSI, MACD, Bollinger Bands, ATR and SMA, plus their
signals. Imported by ta_compute.py, which reads the input and prints the
result.

Every function takes consecutive finite prices, oldest first, and at least as
many as the indicator needs. A numeric overflow raises an ArithmeticError or
gives a non-finite result.
"""

import math


# ---------------------------------------------------------------------------
# Core TA computations
# ---------------------------------------------------------------------------

def _mean(values: list[float]) -> float:
    """Arithmetic mean; exact when all values are equal, so flat prices stay flat.

    An overflowing sum stays non-finite.
    """
    mean = sum(values) / len(values)
    if math.isfinite(mean) and min(values) == max(values):
        return values[0]
    return mean


def _smooth(values: list[float], period: int, alpha: float) -> list[float]:
    """Exponential smoothing seeded with the mean of the first `period` values.

    The first result belongs to values[period - 1].
    """
    result = [_mean(values[:period])]
    for value in values[period:]:
        result.append(result[-1] + alpha * (value - result[-1]))
    return result


def ema(values: list[float], period: int) -> list[float]:
    """Conventional exponential moving average (alpha = 2 / (period + 1))."""
    return _smooth(values, period, 2.0 / (period + 1))


def wilder(values: list[float], period: int) -> list[float]:
    """Wilder smoothing (alpha = 1 / period), used by RSI and ATR."""
    return _smooth(values, period, 1.0 / period)


def sma(values: list[float], period: int) -> float:
    """Simple moving average of the last `period` values."""
    return _mean(values[-period:])


def compute_rsi(closes: list[float], period: int = 14) -> float:
    """RSI. Undefined (ZeroDivisionError) when no close differs."""
    deltas = [b - a for a, b in zip(closes, closes[1:])]
    gain = wilder([max(delta, 0.0) for delta in deltas], period)[-1]
    loss = wilder([max(-delta, 0.0) for delta in deltas], period)[-1]
    total = gain + loss
    if not math.isfinite(total):
        # An infinite loss would otherwise divide to a plausible RSI of 0.
        raise OverflowError("RSI price changes overflow")
    return 100.0 * (gain / total)


def compute_macd(
    closes: list[float],
    fast: int = 12,
    slow: int = 26,
    signal: int = 9,
) -> tuple[float, float, float]:
    """MACD line, signal line, histogram."""
    fast_ema = ema(closes, fast)[slow - fast:]  # start where the slow EMA does
    macd_line = [f - s for f, s in zip(fast_ema, ema(closes, slow))]
    signal_val = ema(macd_line, signal)[-1]
    return macd_line[-1], signal_val, macd_line[-1] - signal_val


def compute_bollinger(
    closes: list[float],
    period: int = 20,
    std_dev: float = 2.0,
) -> tuple[float, float, float]:
    """Bollinger Bands: upper, mid (SMA), lower."""
    mean = sma(closes, period)
    variance = sum((v - mean) ** 2 for v in closes[-period:]) / period
    sd = math.sqrt(variance)
    return mean + std_dev * sd, mean, mean - std_dev * sd


def compute_atr(
    bars: list[tuple[float, float, float]],
    period: int = 14,
) -> float:
    """Average True Range of (high, low, close) bars.

    A true range needs the previous close, so the first one belongs to the
    second bar.
    """
    true_ranges = [
        max(high - low, abs(high - prev_close), abs(low - prev_close))
        for (_, _, prev_close), (high, low, _) in zip(bars, bars[1:])
    ]
    return wilder(true_ranges, period)[-1]


# ---------------------------------------------------------------------------
# Signals — these take unrounded values
# ---------------------------------------------------------------------------

def _exceeds(a: float, b: float) -> bool:
    """a > b, counting a difference within floating-point noise as a tie."""
    return a > b and not math.isclose(a, b, rel_tol=1e-9)


def rsi_signal(val: float | None) -> str:
    if val is None:
        return "N/A"
    if not _exceeds(70, val):
        return "Overbought"
    if not _exceeds(val, 30):
        return "Oversold"
    return "Neutral"


def macd_crossover(macd_val: float | None, signal_val: float | None) -> str:
    if macd_val is None or signal_val is None:
        return "N/A"
    return "Bullish" if _exceeds(macd_val, signal_val) else "Bearish"


def bb_signal(close: float | None, upper: float | None, lower: float | None) -> str:
    if any(v is None for v in [close, upper, lower]):
        return "N/A"
    if not _exceeds(upper, close):
        return "Above Upper"
    if not _exceeds(close, lower):
        return "Below Lower"
    mid = (upper + lower) / 2
    if not _exceeds(mid, close):
        return "Upper Half"
    return "Lower Half"


def trend_alignment(
    close: float | None,
    sma20: float | None,
    sma50: float | None,
    sma200: float | None,
) -> str:
    if any(v is None for v in [close, sma20, sma50, sma200]):
        return "N/A"
    if _exceeds(close, sma50) and _exceeds(sma50, sma200):
        full_stack = _exceeds(close, sma20) and _exceeds(sma20, sma50)
        return "Strong Bullish" if full_stack else "Bullish"
    if _exceeds(sma50, close) and _exceeds(sma200, sma50):
        full_stack = _exceeds(sma20, close) and _exceeds(sma50, sma20)
        return "Strong Bearish" if full_stack else "Bearish"
    return "Mixed"


def price_vs_average(close: float | None, average: float | None) -> str:
    if close is None or average is None:
        return "n/a"
    return "above" if _exceeds(close, average) else "below"
