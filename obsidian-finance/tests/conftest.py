"""conftest.py — root-level shared marker registration for obsidian-finance tests.

Registers the `network` marker so live-API tests can be selected/skipped at the
root `tests/` collection level (the per-subdir conftests under tests/data/ etc.
register the same marker for sub-directory collection scopes; both are required
because pytest only auto-discovers conftests on the path from rootdir to the
collected file).

    pytest -m network        # opt-in: run live API calls
    pytest -m "not network"  # offline-safe (CI default)

The cross-cutting test files at this level (test_skill_structure.py,
test_plugin_metadata.py, test_path_conventions.py, test_pipeline_integration.py)
use this marker for end-to-end pipeline tests that require real data fetches.
"""
from __future__ import annotations


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "network: requires external API calls (skip in offline CI)",
    )


def pytest_collection_modifyitems(config, items):
    """Default-off: skip every @pytest.mark.network test unless the run
    explicitly opts in with `-m network`. This keeps the offline CI suite
    running without API calls or rate-limit errors.

    An explicit marker expression that names `network` (e.g. `-m network`,
    `-m "network and slow"`) is an opt-in, so no skip marker is added. Any
    other run — including no `-m` at all — keeps the skip guard."""
    expr = (config.option.markexpr or "").strip()
    if "network" in expr and "not network" not in expr:
        return
    import pytest
    skip_network = pytest.mark.skip(reason="network test skipped in offline run (use -m network to opt in)")
    for item in items:
        if "network" in item.keywords:
            item.add_marker(skip_network)
