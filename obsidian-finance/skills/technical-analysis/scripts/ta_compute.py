#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""
ta_compute.py — Pure-compute technical indicator wrapper.

Reads an OHLCV JSON file (ticker plus row list under `history`, `data` or
`bars`) and emits a structured indicator JSON to stdout. Imports compute
functions from ta_client.py co-located in this skill.

NO HTTP. NO subprocess fetches. Pure compute. Standard library only — run
with plain `python3`, no dependency setup needed.

Usage:
    python3 ta_compute.py --input ohlcv.json
    python3 ta_compute.py --input ohlcv.json --indicators rsi,macd
    cat ohlcv.json | python3 ta_compute.py --input -
"""

import argparse
import json
import math
import sys
from pathlib import Path

# ta_client.py is co-located in this scripts/ directory.
sys.path.insert(0, str(Path(__file__).parent))
from ta_client import (  # noqa: E402
    bb_signal,
    compute_atr,
    compute_bollinger,
    compute_macd,
    compute_rsi,
    macd_crossover,
    price_vs_average,
    rsi_signal,
    sma,
    trend_alignment,
)


SUPPORTED_INDICATORS = {"rsi", "macd", "bb", "atr", "sma"}

# Consecutive usable bars each indicator needs. The warnings name the same
# thresholds.
_RSI_MIN_ROWS = 15   # period 14 + 1 close for the first delta
_MACD_MIN_ROWS = 35  # slow EMA 26 + signal EMA 9
_BB_MIN_ROWS = 20
_ATR_MIN_ROWS = 15   # 14 true ranges; TR starts at the second row

# ---------------------------------------------------------------------------
# Signal normalization
#
# ta_client.py emits human-readable Title-Case strings. This skill's contract
# emits a closed lowercase snake_case enum so downstream consumers can rely on
# a stable vocabulary. We translate ta_client's output here without modifying
# its source.
# ---------------------------------------------------------------------------

_RSI_SIGNAL_MAP = {
    "Overbought": "overbought",
    "Oversold": "oversold",
    "Neutral": "neutral",
    "N/A": "n/a",
}

_MACD_CROSSOVER_MAP = {
    "Bullish": "bullish",
    "Bearish": "bearish",
    "N/A": "n/a",
}

_BB_SIGNAL_MAP = {
    "Above Upper": "above_upper",
    "Below Lower": "below_lower",
    "Upper Half": "upper_half",
    "Lower Half": "lower_half",
    "N/A": "n/a",
}

_TREND_ALIGNMENT_MAP = {
    "Strong Bullish": "strong_bullish",
    "Bullish": "bullish",
    "Mixed": "neutral",
    "Strong Bearish": "strong_bearish",
    # Note: ta_client does not currently emit a plain "Bearish" tier, but
    # we map it defensively in case ta_client evolves.
    "Bearish": "bearish",
    "N/A": "n/a",
}


def _normalize(value: str, mapping: dict, fallback: str = "n/a") -> str:
    if value is None:
        return fallback
    return mapping.get(value, fallback)


def _row_field(row, *keys: str):
    """Return the first present key (handles capitalised + lower-case aliases)."""
    if not isinstance(row, dict):
        return None
    for k in keys:
        if k in row and row[k] is not None:
            return row[k]
    return None


def _price(value) -> float | None:
    """The value as a float, or None when it is not a finite, non-zero number."""
    if isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return number if math.isfinite(number) and number != 0 else None


def _printable(value) -> bool:
    """Whether the value can be printed as strict UTF-8 JSON."""
    try:
        json.dumps(value, ensure_ascii=False, allow_nan=False).encode("utf-8")
    except ValueError:  # NaN, Infinity or an unpaired surrogate
        return False
    return True


def _latest_run(series: list) -> list:
    """The unbroken run of usable (non-None) entries that ends at the last bar."""
    start = len(series)
    while start > 0 and series[start - 1] is not None:
        start -= 1
    return series[start:]


def _as_of(last_row, latest_date):
    """Latest row's date, else the supplied latest_date.

    None when dates were supplied but none can be printed; "N/A" when no date
    was supplied.
    """
    supplied = [d for d in (_row_field(last_row, "date", "Date"), latest_date) if d]
    if not supplied:
        return "N/A"
    return next((d for d in supplied if _printable(d)), None)


def _calculate(name: str, warnings: list[str], function, *args):
    """The function's unrounded number or tuple of numbers.

    None plus a warning when it overflows or any number is not finite.
    """
    try:
        result = function(*args)
    except ArithmeticError:
        result = math.nan
    values = result if isinstance(result, tuple) else (result,)
    if not all(math.isfinite(v) for v in values):
        warnings.append(f"{name} unavailable: the result is not a finite number")
        return None
    return result


def _rounded(value: float | None, digits: int = 4) -> float | None:
    """For output only: signals and derived figures use the unrounded value."""
    return None if value is None else round(value, digits)


def _has_enough(
    name: str, run: list, needed: int, total: int, fields: str, warnings: list[str]
) -> bool:
    """Whether the run is long enough; adds a warning when it is not."""
    if len(run) >= needed:
        return True
    reason = f"{name} unavailable: rows_consumed={len(run)} < {needed}"
    if len(run) < total:
        reason += f" (only bars after the latest missing or invalid {fields} count)"
    warnings.append(reason)
    return False


def _read_rows(ohlcv_json) -> list:
    """The row list of the input; ValueError names the expected shape."""
    if not isinstance(ohlcv_json, dict):
        raise ValueError(
            "expected a JSON object with a row list under "
            "'history', 'data' or 'bars'"
        )
    for key in ("history", "data", "bars"):
        rows = ohlcv_json.get(key)
        if rows:
            if not isinstance(rows, list):
                raise ValueError(f"'{key}' must be a list of rows")
            return rows
    return []


def compute(ohlcv_json: dict, indicators: set[str]) -> dict:
    rows = _read_rows(ohlcv_json)
    ticker = ohlcv_json.get("ticker", "UNKNOWN")
    if not _printable(ticker):
        ticker = None

    if not rows:
        return {
            "ticker": ticker,
            "error": (
                "No OHLCV rows in input "
                "(expected 'history', 'data' or 'bars' key)"
            ),
        }

    # Build aligned series. Accept both capitalised and lower-case keys.
    closes = [_price(_row_field(r, "Close", "close")) for r in rows]
    highs = [_price(_row_field(r, "High", "high")) for r in rows]
    lows = [_price(_row_field(r, "Low", "low")) for r in rows]

    out_indicators: dict = {}
    out_signals: dict = {}
    warnings: list[str] = []

    close = closes[-1]
    supplied_close = ohlcv_json.get("latest_close")
    if close is None:
        # A supplied latest_close may belong to an earlier day.
        warnings.append(
            "close unavailable: the latest bar has a missing or invalid close"
        )
    elif supplied_close is not None:
        number = _price(supplied_close)
        if number is None:
            warnings.append(
                "latest_close ignored: not a finite, non-zero number; "
                "using the latest bar's close"
            )
        else:
            close = number

    # Every indicator uses only the latest unbroken run of usable bars, so a
    # gap is never bridged and an old value is never reported as current.
    close_run = _latest_run(closes)
    bar_run = _latest_run([
        None if None in bar else bar for bar in zip(highs, lows, closes)
    ])

    def enough_closes(name: str, needed: int) -> bool:
        return _has_enough(name, close_run, needed, len(rows), "close", warnings)

    if "rsi" in indicators:
        rsi_val = None
        if enough_closes("rsi_14", _RSI_MIN_ROWS):
            if min(close_run) == max(close_run):
                warnings.append("rsi_14 unavailable: the price did not move")
            else:
                rsi_val = _calculate("rsi_14", warnings, compute_rsi, close_run)
        out_indicators["rsi_14"] = _rounded(rsi_val)
        out_signals["rsi_signal"] = _normalize(rsi_signal(rsi_val), _RSI_SIGNAL_MAP)

    if "macd" in indicators:
        result = None
        if enough_closes("macd", _MACD_MIN_ROWS):
            result = _calculate("macd", warnings, compute_macd, close_run)
        macd_val, sig_val, hist_val = result or (None, None, None)
        out_indicators["macd"] = {
            "line": _rounded(macd_val),
            "signal": _rounded(sig_val),
            "histogram": _rounded(hist_val),
        }
        out_signals["macd_crossover"] = _normalize(
            macd_crossover(macd_val, sig_val), _MACD_CROSSOVER_MAP
        )

    if "bb" in indicators:
        result = None
        if enough_closes("bollinger", _BB_MIN_ROWS):
            result = _calculate("bollinger", warnings, compute_bollinger, close_run)
        bb_u, bb_m, bb_l = result or (None, None, None)
        pct_b = None
        if result and bb_u != bb_l:
            pct_b = _calculate(
                "bb_pct_b", warnings, lambda: (close - bb_l) / (bb_u - bb_l)
            )
        out_indicators["bollinger"] = {
            "upper": _rounded(bb_u),
            "mid": _rounded(bb_m),
            "lower": _rounded(bb_l),
            "pct_b": _rounded(pct_b),
        }
        out_signals["bb_signal"] = _normalize(
            bb_signal(close, bb_u, bb_l), _BB_SIGNAL_MAP
        )

    if "atr" in indicators:
        atr_val = atr_pct = None
        if _has_enough(
            "atr_14", bar_run, _ATR_MIN_ROWS, len(rows), "high, low or close", warnings
        ):
            atr_val = _calculate("atr_14", warnings, compute_atr, bar_run)
        if atr_val is not None and close > 0:
            atr_pct = _calculate(
                "atr_pct", warnings, lambda: atr_val / close * 100
            )
        out_indicators["atr_14"] = _rounded(atr_val)
        out_indicators["atr_pct"] = _rounded(atr_pct, 2)

    if "sma" in indicators:
        averages = {}
        for period in (20, 50, 200):
            name = f"sma_{period}"
            averages[period] = None
            if enough_closes(name, period):
                averages[period] = _calculate(name, warnings, sma, close_run, period)
        out_indicators["sma"] = {str(n): _rounded(value) for n, value in averages.items()}
        out_signals["price_vs_sma200"] = price_vs_average(close, averages[200])
        out_signals["trend_alignment"] = _normalize(
            trend_alignment(close, averages[20], averages[50], averages[200]),
            _TREND_ALIGNMENT_MAP,
        )

    return {
        "ticker": ticker,
        "as_of": _as_of(rows[-1], ohlcv_json.get("latest_date")),
        "close": close,
        "indicators": out_indicators,
        "signals": out_signals,
        "_provenance": {
            "skill": "technical-analysis",
            # Version tag for the indicator logic this skill ships — bump when
            # a calculation or its data rule changes so consumers can tell.
            # v1.17.0: standard EMA for MACD, seeded Wilder smoothing for RSI
            # and ATR, and only the latest unbroken run of usable bars counts.
            "ta_client_version": "v1.17.0",
            # Role of this skill's local ta_client.py copy. This is the single
            # packaged copy in obsidian-finance; no other skill in the package
            # embeds or imports ta_client.
            "ta_client_role": "canonical-master",
            "rows_consumed": len(rows),
            "indicators_requested": sorted(indicators),
            "warnings": warnings,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Pure-compute technical indicators from OHLCV JSON. "
            "No network I/O."
        )
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to OHLCV JSON file, or '-' for stdin",
    )
    parser.add_argument(
        "--indicators",
        default="rsi,macd,bb,atr,sma",
        help="Comma-separated subset of: rsi,macd,bb,atr,sma",
    )
    args = parser.parse_args()

    requested = {s.strip().lower() for s in args.indicators.split(",") if s.strip()}
    unknown = requested - SUPPORTED_INDICATORS
    if unknown:
        print(
            json.dumps(
                {"error": f"Unknown indicators: {sorted(unknown)}. "
                          f"Supported: {sorted(SUPPORTED_INDICATORS)}"}
            )
        )
        sys.exit(2)

    # Readable input always gets JSON. ValueError covers bad text or JSON,
    # integers over Python's digit limit and a wrong input shape;
    # RecursionError covers nesting too deep to parse or to print.
    try:
        if args.input == "-":
            raw = sys.stdin.read()
        else:
            raw = Path(args.input).read_text()
        output = json.dumps(
            compute(json.loads(raw), requested),
            ensure_ascii=False, indent=2, allow_nan=False,
        )
    except (ValueError, RecursionError) as e:
        print(json.dumps({"error": f"Invalid input: {e}"}))
        sys.exit(1)
    print(output)


if __name__ == "__main__":
    main()
