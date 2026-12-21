# concern: ta_compute reports numeric MACD and ATR values and no unavailability warning when the input has fewer rows than those indicators need, so the spec's insufficient-rows contract is broken.
"""Boundary probe for merged technical-analysis indicator computation.

Spec UI flow: "when the input has fewer rows than an indicator needs, the
output names that indicator unavailable."
"""

from datetime import date, timedelta
import json
import os
from pathlib import Path
import subprocess
import sys

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "obsidian-finance/skills/technical-analysis/scripts/ta_compute.py"


def _ohlcv_rows(count: int) -> list[dict]:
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


def test_ta_compute_short_history_names_macd_atr_unavailable(tmp_path):
    """With 10 rows (< MACD's 26 and ATR-14's 14), MACD and ATR must be null,
    signaled n/a, and named in provenance warnings."""
    source = tmp_path / "ohlcv.json"
    source.write_text(
        json.dumps({"ticker": "SHORT", "history": _ohlcv_rows(10)}),
        encoding="utf-8",
    )
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--input", str(source)],
        cwd=tmp_path, env=env, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    payload = json.loads(result.stdout)
    indicators = payload["indicators"]
    signals = payload["signals"]
    warnings = " ".join(payload["_provenance"]["warnings"])

    assert indicators["macd"]["line"] is None, (
        f"MACD computed from 10 rows: {indicators['macd']}")
    assert "macd" in warnings, f"no MACD unavailability warning: {warnings!r}"
    assert signals["macd_crossover"] == "n/a", signals["macd_crossover"]

    assert indicators["atr_14"] is None, (
        f"ATR-14 computed from 10 rows: {indicators['atr_14']}")
    assert indicators["atr_pct"] is None, (
        f"ATR percentage computed from 10 rows: {indicators['atr_pct']}")
    assert "atr_14" in warnings, f"no ATR unavailability warning: {warnings!r}"
