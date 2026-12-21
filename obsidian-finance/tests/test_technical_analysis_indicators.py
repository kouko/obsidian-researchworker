"""Indicator computation merged into the technical-analysis skill."""

from datetime import date, timedelta
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

SKILL = Path(__file__).resolve().parents[1] / "skills/technical-analysis"
SCRIPT = SKILL / "scripts/ta_compute.py"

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
