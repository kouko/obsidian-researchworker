# concern: an invalid price or a rounded value yields a wrong trading signal, or readable input yields no JSON.
"""Indicator computation merged into the technical-analysis skill."""

from datetime import date, timedelta
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

SKILL = Path(__file__).resolve().parents[1] / "skills/technical-analysis"
SCRIPT = SKILL / "scripts/ta_compute.py"
PRICES = json.loads(
    (Path(__file__).parent / "analysis/fixtures/ohlcv_full.json").read_text()
)["history"]
ALL_INDICATORS = {
    "rsi_14", "macd", "bollinger", "atr_14", "sma_20", "sma_50", "sma_200",
}
CLOSE_INDICATORS = ALL_INDICATORS - {"atr_14"}

RSI_SIGNALS = {"oversold", "neutral", "overbought", "n/a"}
MACD_SIGNALS = {"bullish", "bearish", "n/a"}
BB_SIGNALS = {"above_upper", "upper_half", "lower_half", "below_lower", "n/a"}
PRICE_VS_SMA200 = {"above", "below", "n/a"}
TREND_ALIGNMENT = {
    "strong_bullish", "bullish", "neutral", "bearish", "strong_bearish", "n/a",
}


def _ohlcv_rows(count):
    start = date(2024, 1, 1)
    rows = []
    for i in range(count):
        close = round(100.0 + i * 0.5 + (i % 7 - 3) * 0.2, 4)
        rows.append({
            "date": (start + timedelta(days=i)).isoformat(),
            "open": round(close - 0.1, 4),
            "high": round(close + 0.5, 4),
            "low": round(close - 0.5, 4),
            "close": close,
            "volume": 1000 + i,
        })
    return rows


def _snapshot_bars(count):
    return [
        {
            "date": row["date"],
            "session_close": f"{row['date']}T16:00:00-05:00",
            "open": row["open"],
            "high": row["high"],
            "low": row["low"],
            "close": row["close"],
            "volume": row["volume"],
        }
        for row in _ohlcv_rows(count)
    ]


def _run_ta_compute(tmp_path, payload, *args, cwd=None):
    source = tmp_path / "input.json"
    source.write_text(json.dumps(payload), encoding="utf-8")
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--input", str(source), *args],
        cwd=cwd or tmp_path, env=env, capture_output=True, text=True,
    )


def _tree_state(root):
    state = {}
    for path in sorted(root.rglob("*")):
        if path.is_file():
            state[str(path.relative_to(root))] = hashlib.sha256(
                path.read_bytes()
            ).hexdigest()
        elif path.is_dir():
            state[str(path.relative_to(root)) + "/"] = None
    return state


def test_ta_compute_indicators_offline(tmp_path):
    rows = _ohlcv_rows(220)
    result = _run_ta_compute(tmp_path, {"ticker": "TEST", "history": rows})
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)

    assert payload["ticker"] == "TEST"
    assert payload["as_of"] == rows[-1]["date"]
    assert payload["close"] == rows[-1]["close"]
    indicators = payload["indicators"]
    assert indicators["rsi_14"] is not None
    assert set(indicators["macd"]) == {"line", "signal", "histogram"}
    assert all(value is not None for value in indicators["macd"].values())
    assert set(indicators["bollinger"]) == {"upper", "mid", "lower", "pct_b"}
    assert all(value is not None for value in indicators["bollinger"].values())
    assert indicators["atr_14"] is not None
    assert indicators["atr_pct"] is not None
    assert set(indicators["sma"]) == {"20", "50", "200"}
    assert all(value is not None for value in indicators["sma"].values())

    signals = payload["signals"]
    assert signals["rsi_signal"] in RSI_SIGNALS
    assert signals["macd_crossover"] in MACD_SIGNALS
    assert signals["bb_signal"] in BB_SIGNALS
    assert signals["price_vs_sma200"] in PRICE_VS_SMA200
    assert signals["trend_alignment"] in TREND_ALIGNMENT

    provenance = payload["_provenance"]
    assert provenance["skill"] == "technical-analysis"
    assert provenance["ta_client_version"]
    assert provenance["ta_client_role"]
    assert provenance["rows_consumed"] == len(rows)
    assert provenance["warnings"] == []

    snapshot = _run_ta_compute(
        tmp_path, {"ticker": "TEST", "bars": _snapshot_bars(220)}
    )
    assert snapshot.returncode == 0, snapshot.stderr
    snapshot_payload = json.loads(snapshot.stdout)
    assert snapshot_payload["as_of"] == rows[-1]["date"]
    assert snapshot_payload["indicators"]["sma"]["200"] is not None
    assert snapshot_payload["_provenance"]["rows_consumed"] == 220
    assert snapshot_payload["_provenance"]["warnings"] == []

    subset = _run_ta_compute(
        tmp_path, {"ticker": "TEST", "history": rows}, "--indicators", "rsi,macd"
    )
    assert subset.returncode == 0, subset.stderr
    subset_payload = json.loads(subset.stdout)
    assert set(subset_payload["indicators"]) == {"rsi_14", "macd"}
    assert set(subset_payload["signals"]) == {"rsi_signal", "macd_crossover"}
    assert subset_payload["_provenance"]["indicators_requested"] == ["macd", "rsi"]


def test_insufficient_rows_named_unavailable(tmp_path):
    fifty = _run_ta_compute(tmp_path, {"ticker": "TEST", "history": _ohlcv_rows(50)})
    assert fifty.returncode == 0, fifty.stderr
    fifty_payload = json.loads(fifty.stdout)
    assert fifty_payload["indicators"]["sma"]["200"] is None
    assert fifty_payload["indicators"]["sma"]["50"] is not None
    warnings_50 = " ".join(fifty_payload["_provenance"]["warnings"])
    assert "sma_200" in warnings_50

    ten = _run_ta_compute(tmp_path, {"ticker": "TEST", "history": _ohlcv_rows(10)})
    assert ten.returncode == 0, ten.stderr
    ten_payload = json.loads(ten.stdout)
    indicators = ten_payload["indicators"]
    warnings_10 = " ".join(ten_payload["_provenance"]["warnings"])
    assert all("rows_consumed=10 " in w for w in ten_payload["_provenance"]["warnings"])
    assert indicators["rsi_14"] is None
    assert "rsi_14" in warnings_10
    assert indicators["bollinger"]["upper"] is None
    assert "bollinger" in warnings_10
    assert all(value is None for value in indicators["sma"].values())
    for period in ("20", "50", "200"):
        assert f"sma_{period}" in warnings_10
    assert ten_payload["signals"]["rsi_signal"] == "n/a"
    assert ten_payload["signals"]["bb_signal"] == "n/a"
    assert ten_payload["signals"]["price_vs_sma200"] == "n/a"
    assert ten_payload["signals"]["trend_alignment"] == "n/a"

    empty = _run_ta_compute(tmp_path, {"ticker": "TEST", "history": []})
    assert empty.returncode == 0, empty.stderr
    empty_payload = json.loads(empty.stdout)
    assert "error" in empty_payload
    assert empty_payload["ticker"] == "TEST"


def _compute(tmp_path, payload, returncode=0):
    """Run the command and parse its stdout, rejecting NaN and Infinity."""
    result = _run_ta_compute(tmp_path, payload)
    assert result.returncode == returncode, result.stderr

    def reject(token):
        raise AssertionError(f"non-strict JSON token {token}")

    return json.loads(result.stdout, parse_constant=reject)


def _unavailable(output):
    """Names of the null indicators, checked against signals and warnings."""
    indicators, signals = output["indicators"], output["signals"]
    values = {
        "rsi_14": [indicators["rsi_14"]],
        "macd": list(indicators["macd"].values()),
        "bollinger": [indicators["bollinger"][k] for k in ("upper", "mid", "lower")],
        "atr_14": [indicators["atr_14"]],
        **{f"sma_{n}": [value] for n, value in indicators["sma"].items()},
    }
    missing = {name for name, group in values.items() if group[0] is None}
    for name, group in values.items():
        assert {value is None for value in group} == {name in missing}
    named = {
        warning.split()[0] for warning in output["_provenance"]["warnings"]
        if " unavailable: " in warning
    }
    assert named - {"close"} == missing
    for name, signal in (
        ("rsi_14", "rsi_signal"), ("macd", "macd_crossover"),
        ("bollinger", "bb_signal"), ("sma_200", "price_vs_sma200"),
        ("sma_200", "trend_alignment"),
    ):
        assert (signals[signal] == "n/a") == (name in missing), signal
    if "atr_14" in missing:
        assert indicators["atr_pct"] is None
    return missing


# RSI, ATR and MACD literals come from TA-Lib 0.8.4 (Python wheel) on the same
# rows, rounded to 4 decimals: RSI(14), ATR(14), and EMA(12) - EMA(26) with
# EMA(9) of that line. talib.MACD() is not used because it seeds its fast EMA
# on a later bar. Bollinger, SMA and close are what this command printed
# before the formulas were corrected; TA-Lib gives the same values.
def test_reference_values(tmp_path):
    output = _compute(tmp_path, {"ticker": "TEST", "history": PRICES})
    assert output["close"] == 95.7063
    assert output["indicators"] == {
        "rsi_14": 41.0848,
        "macd": {"line": -2.5799, "signal": -2.6176, "histogram": 0.0377},
        "bollinger": {
            "upper": 104.2236, "mid": 97.1976, "lower": 90.1716, "pct_b": 0.3939,
        },
        "atr_14": 1.7088,
        "atr_pct": 1.79,
        "sma": {"20": 97.1976, "50": 101.7491, "200": 112.0152},
    }
    assert output["signals"] == {
        "rsi_signal": "neutral",
        "macd_crossover": "bullish",
        "bb_signal": "lower_half",
        "price_vs_sma200": "below",
        "trend_alignment": "strong_bearish",
    }
    assert output["_provenance"]["warnings"] == []


MACD_35 = {"line": -3.2409, "signal": -3.6102, "histogram": 0.3693}


@pytest.mark.parametrize("count, expected", [
    (15, {"rsi_14": 36.3792, "atr_14": 1.7633, "atr_pct": 1.84}),
    (35, {"rsi_14": 42.1808, "atr_14": 1.738, "atr_pct": 1.82, "macd": MACD_35}),
])
def test_minimum_history_values(tmp_path, count, expected):
    indicators = _compute(tmp_path, {"history": PRICES[-count:]})["indicators"]
    assert {name: indicators[name] for name in expected} == expected


@pytest.mark.parametrize("bad_row", [{**PRICES[-36], "Close": None}, "not a row"])
def test_older_gap_keeps_supported_indicators(tmp_path, bad_row):
    output = _compute(
        tmp_path, {"history": [*PRICES[:-36], bad_row, *PRICES[-35:]]}
    )
    assert _unavailable(output) == {"sma_50", "sma_200"}
    assert all(
        "rows_consumed=35 " in warning and "missing or invalid" in warning
        for warning in output["_provenance"]["warnings"]
    )
    indicators = output["indicators"]
    assert indicators["rsi_14"] == 42.1808
    assert indicators["macd"] == MACD_35
    assert indicators["atr_14"] == 1.738
    assert indicators["bollinger"]["upper"] == 104.2236
    assert indicators["sma"]["20"] == 97.1976


def _latest(**changes):
    return [*PRICES[:-1], {**PRICES[-1], **changes}]


def _bars(closes):
    return [{"High": c, "Low": c, "Close": c} for c in closes]


@pytest.mark.parametrize("history, missing, close, reason", [
    (_latest(Close=None), ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(Close=float("nan")), ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(Close=float("inf")), ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(Close="n/a"), ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(Close=True), ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(Close=0), ALL_INDICATORS, None, "missing or invalid close"),
    ([*PRICES, None], ALL_INDICATORS, None, "missing or invalid close"),
    (_latest(High=None), {"atr_14"}, 95.7063, "missing or invalid high, low or close"),
    (_latest(Low=float("nan")), {"atr_14"}, 95.7063,
     "missing or invalid high, low or close"),
    (PRICES[-14:], ALL_INDICATORS, 95.7063, "rows_consumed=14 < 15"),
    (PRICES[-34:], {"macd", "sma_50", "sma_200"}, 95.7063, "rows_consumed=34 < 35"),
    (_bars([100.1] * 220), {"rsi_14"}, 100.1, "did not move"),
    # A crash whose size overflows: a naive RSI would report 0 / oversold.
    (_bars([1.5e308] * 100 + [-1.5e308] * 120), ALL_INDICATORS, -1.5e308,
     "not a finite number"),
], ids=[
    "no-close", "nan-close", "infinite-close", "text-close", "boolean-close",
    "zero-close", "non-object-row", "no-high", "nan-low", "14-bars", "34-bars", "flat",
    "overflow",
])
def test_unusable_input_is_unavailable_valid_json(
    tmp_path, history, missing, close, reason
):
    # A supplied latest_close must not stand in for a missing latest bar.
    supplied = {"latest_close": 95.0} if close is None else {}
    output = _compute(tmp_path, {"history": history, **supplied})
    assert _unavailable(output) == missing
    assert output["close"] == close
    warnings = output["_provenance"]["warnings"]
    assert any(reason in warning for warning in warnings), warnings
    assert any(w.startswith("close unavailable") for w in warnings) == (close is None)


def test_one_directional_and_flat_prices(tmp_path):
    rising = _compute(tmp_path, {"history": _bars(range(100, 320))})
    assert rising["indicators"]["rsi_14"] == 100.0
    assert rising["signals"]["rsi_signal"] == "overbought"
    # Steady growth keeps the MACD line above its average at any price level.
    cheap = _compute(tmp_path, {"history": _bars([0.02 * 1.002**i for i in range(60)])})
    assert cheap["signals"]["macd_crossover"] == "bullish"
    # Flat Bollinger output is pinned to what the command printed before.
    flat = _compute(tmp_path, {"history": _bars([100] * 220)})
    assert flat["indicators"]["bollinger"] == {
        "upper": 100.0, "mid": 100.0, "lower": 100.0, "pct_b": None,
    }
    assert flat["signals"]["bb_signal"] == "above_upper"


def _steps(oldest, middle, recent):
    """200 bars: 150 at one price, then 30, then 20 at the latest."""
    return _bars([oldest] * 150 + [middle] * 30 + [recent] * 20)


RISING, RISING_SMA = _steps(100, 120, 140), [140, 128, 107]
FALLING, FALLING_SMA = _steps(200, 180, 160), [160, 172, 193]


@pytest.mark.parametrize("history, averages, close, label", [
    (RISING, RISING_SMA, 150, "strong_bullish"),
    (RISING, RISING_SMA, 130, "bullish"),
    (RISING, RISING_SMA, 110, "neutral"),
    (RISING, RISING_SMA, 100, "neutral"),
    (FALLING, FALLING_SMA, 150, "strong_bearish"),
    (FALLING, FALLING_SMA, 165, "bearish"),
    (FALLING, FALLING_SMA, 180, "neutral"),
    (FALLING, FALLING_SMA, 200, "neutral"),
    (RISING[1:], [140, 128, None], 150, "n/a"),
    (RISING, RISING_SMA, 140, "bullish"),
    (RISING, RISING_SMA, 128, "neutral"),
    (RISING, RISING_SMA, 128 * (1 + 1e-10), "neutral"),
    (FALLING, FALLING_SMA, 160, "bearish"),
    (FALLING, FALLING_SMA, 172, "neutral"),
    (_steps(100, 80, 130), [130, 100, 100], 140, "neutral"),
    (_steps(100, 120, 70), [70, 100, 100], 60, "neutral"),
], ids=[
    "full-rise", "pullback-below-sma20", "below-sma20-and-sma50",
    "below-all-in-rising-stack", "full-fall", "bounce-above-sma20",
    "above-sma20-and-sma50", "rebound-above-all-in-falling-stack", "199-bars",
    "tie-sma20-rising", "tie-sma50-rising", "tie-within-float-noise",
    "tie-sma20-falling", "tie-sma50-falling", "tie-averages-close-above",
    "tie-averages-close-below",
])
def test_trend_label_conditions(tmp_path, history, averages, close, label):
    output = _compute(tmp_path, {"history": history, "latest_close": close})
    assert list(output["indicators"]["sma"].values()) == averages
    assert output["signals"]["trend_alignment"] == label


def test_signals_do_not_depend_on_price_scale(tmp_path):
    """Quoting the same history in a larger unit keeps every signal and ratio."""
    scaled = [
        {key: row[key] * 1e-5 for key in ("High", "Low", "Close")} for row in PRICES
    ]
    original = _compute(tmp_path, {"history": PRICES})
    output = _compute(tmp_path, {"history": scaled})
    assert output["signals"] == original["signals"]
    assert output["indicators"]["bollinger"]["pct_b"] == 0.3939
    assert output["indicators"]["atr_pct"] == 1.79


NAN = float("nan")


@pytest.mark.parametrize("top, last_row, expected, warning", [
    ({"latest_close": NAN}, {}, {"close": 95.7063}, "latest_close ignored"),
    ({"latest_close": "n/a"}, {}, {"close": 95.7063}, "latest_close ignored"),
    ({"latest_close": 0}, {}, {"close": 95.7063}, "latest_close ignored"),
    ({"latest_close": "96.5"}, {}, {"close": 96.5}, None),
    ({"latest_date": "2025-09-08"}, {}, {"as_of": "2025-09-11"}, None),
    ({"latest_date": "2025-09-08"}, {"date": NAN}, {"as_of": "2025-09-08"}, None),
    ({"latest_date": NAN}, {"date": None}, {"as_of": None}, None),
    ({"ticker": NAN}, {}, {"ticker": None}, None),
    ({"ticker": "\ud800"}, {}, {"ticker": None}, None),
    # A percentage that overflows although the ATR itself is finite.
    ({"latest_close": 1e-320}, {}, {"close": 1e-320}, "atr_pct unavailable"),
])
def test_summary_fields(tmp_path, top, last_row, expected, warning):
    output = _compute(tmp_path, {"history": _latest(**last_row), **top})
    assert {name: output[name] for name in expected} == expected
    assert output["indicators"]["rsi_14"] == 41.0848
    warnings = output["_provenance"]["warnings"]
    assert len(warnings) == (warning is not None), warnings
    assert warning is None or warning in warnings[0]


@pytest.mark.parametrize("payload, shape", [
    ([1, 2], "JSON object"),
    (NAN, "JSON object"),
    ({"ticker": NAN, "history": {"0": {"Close": 1}}}, "'history' must be a list"),
    ({"bars": "rows"}, "'bars' must be a list"),
])
def test_malformed_shape_is_json_error(tmp_path, payload, shape):
    assert shape in _compute(tmp_path, payload, returncode=1)["error"]


def test_command_oversizedinteger_returnsjsonerror(tmp_path):
    """An integer beyond Python's digit limit gives a JSON error, not a traceback."""
    raw = tmp_path / "raw.json"
    raw.write_text('{"history": [{"close": ' + "9" * 5000 + "}]}")
    result = _run_ta_compute(tmp_path, {}, "--input", str(raw))
    assert result.stdout, result.stderr
    assert "error" in json.loads(result.stdout)


def test_deep_nesting_still_prints_json(tmp_path):
    """The depth that fails, and whether parsing or printing fails there, depends
    on the Python version: 2,000 fails to print on 3.12 and 120,000 on 3.15."""
    raw = tmp_path / "raw.json"
    for depth in (2_000, 120_000, 200_000):
        ticker = "[" * depth + "]" * depth
        raw.write_text('{"history": [{"close": 1}], "ticker": ' + ticker + "}")
        result = _run_ta_compute(tmp_path, {}, "--input", str(raw))
        assert result.stdout, result.stderr[-300:]
        assert ("error" in json.loads(result.stdout)) == (result.returncode == 1)
    assert result.returncode == 1


def test_ta_compute_writes_no_files(tmp_path):
    work = tmp_path / "work"
    vault = tmp_path / "vault"
    work.mkdir()
    vault.mkdir()
    (vault / "existing note.md").write_text("keep me", encoding="utf-8")
    before = {"work": _tree_state(work), "vault": _tree_state(vault)}

    result = _run_ta_compute(
        tmp_path, {"ticker": "TEST", "history": _ohlcv_rows(220)}, cwd=work
    )
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["indicators"]["rsi_14"] is not None
    assert _tree_state(work) == before["work"]
    assert _tree_state(vault) == before["vault"]


def test_existing_outlook_flow_intact():
    skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    for anchor in ("## Choose the data", "## Present and save",
                   "scripts/report.py", "scripts/fetch_daily.py"):
        assert anchor in skill_text
    for script in ("analyze.py", "fetch_daily.py", "report.py", "snapshot.py"):
        assert (SKILL / "scripts" / script).is_file()
