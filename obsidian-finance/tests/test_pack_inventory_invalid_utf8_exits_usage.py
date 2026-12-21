# concern: pack_inventory.py crashes with UnicodeDecodeError and exit code 1 on invalid UTF-8 input instead of returning its documented EX_USAGE (64) error.
"""Hostile-input probe for the moved us-equity-research pack_inventory script.

pack_inventory.py documents: "Exit codes: 0 success, 64 (EX_USAGE) on
missing/unreadable/unparseable input."
"""

import os
from pathlib import Path
import subprocess
import sys

REPO = Path(__file__).resolve().parents[2]
SCRIPT = REPO / "obsidian-finance/skills/us-equity-research/scripts/pack_inventory.py"


def test_pack_inventory_invalid_utf8_exits_usage(tmp_path):
    """Invalid UTF-8 bytes are unreadable/unparseable input: exit 64 with a
    clean diagnostic, never an uncaught UnicodeDecodeError traceback."""
    bad = tmp_path / "pack.bin"
    bad.write_bytes(b"\xff\xfe\x00\x01")
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run(
        [sys.executable, str(SCRIPT), "--input", str(bad)],
        cwd=tmp_path, env=env, capture_output=True, text=True,
    )
    assert result.returncode == 64, (
        f"expected EX_USAGE 64, got {result.returncode}: {result.stderr}")
    assert "Traceback" not in result.stderr, result.stderr
    assert "UnicodeDecodeError" not in result.stderr, result.stderr
    assert result.stderr.strip(), "expected a diagnostic on stderr"
