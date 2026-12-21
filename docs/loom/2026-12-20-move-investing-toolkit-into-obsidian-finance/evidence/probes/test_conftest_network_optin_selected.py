# concern: the moved root conftest unconditionally skips network-marked tests, so selecting them with -m network still skips instead of running the opted-in live tests.
"""Boundary probe for the moved offline-network marker contract.

Spec design decision: the moved conftest registers the marker and skips
network-marked tests unless they are selected with -m network.
"""

import os
from pathlib import Path
import subprocess
import sys

REPO = Path(__file__).resolve().parents[5]
CONFTEST = REPO / "obsidian-finance/tests/conftest.py"

NETWORK_TEST = """\
import pytest


@pytest.mark.network
def test_network_probe_case():
    assert True
"""


def _run_pytest(root: Path, *args: str) -> subprocess.CompletedProcess:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    return subprocess.run(
        [sys.executable, "-m", "pytest", str(root), "-q",
         "-p", "no:cacheprovider", *args],
        cwd=root, env=env, capture_output=True, text=True,
    )


def test_conftest_network_optin_selected_runs(tmp_path):
    """Default collection skips the network test; `-m network` must select
    and run it instead of skipping it."""
    (tmp_path / "conftest.py").write_text(
        CONFTEST.read_text(encoding="utf-8"), encoding="utf-8"
    )
    (tmp_path / "test_network_optin.py").write_text(
        NETWORK_TEST, encoding="utf-8"
    )

    default = _run_pytest(tmp_path)
    assert "skipped" in default.stdout.lower(), default.stdout + default.stderr

    opt_in = _run_pytest(tmp_path, "-m", "network")
    assert opt_in.returncode == 0, opt_in.stdout + opt_in.stderr
    assert "1 passed" in opt_in.stdout, opt_in.stdout + opt_in.stderr
    assert "skipped" not in opt_in.stdout.lower(), opt_in.stdout + opt_in.stderr
