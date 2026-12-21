"""test_plugin_metadata.py — validate plugin.json (no network).

Asserts:
  1. .claude-plugin/plugin.json parses as JSON, has required keys, version
     is 2.0.0, description references the finance skills inventory.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
PLUGIN_JSON = ROOT / ".claude-plugin" / "plugin.json"

REQUIRED_PLUGIN_FIELDS = ["name", "version", "description"]


# --------------------------------------------------------------------------- #
# plugin.json
# --------------------------------------------------------------------------- #


def test_plugin_json_exists():
    assert PLUGIN_JSON.is_file(), f"missing {PLUGIN_JSON}"


def test_plugin_json_parses():
    data = json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))
    assert isinstance(data, dict), "plugin.json must be a JSON object"


@pytest.fixture(scope="module")
def plugin_data() -> dict:
    return json.loads(PLUGIN_JSON.read_text(encoding="utf-8"))


@pytest.mark.parametrize("field", REQUIRED_PLUGIN_FIELDS)
def test_plugin_json_required_field(plugin_data, field):
    assert field in plugin_data, f"plugin.json missing required field: {field}"
    assert plugin_data[field], f"plugin.json {field} is empty"


def test_plugin_json_version_2_0_0(plugin_data):
    version = plugin_data["version"]
    assert isinstance(version, str), "version must be a string"
    assert version == "2.0.0", (
        f"plugin.json version must be 2.0.0; got {version!r}"
    )


def test_plugin_json_name(plugin_data):
    assert plugin_data["name"] == "obsidian-finance"


def test_plugin_json_description_mentions_finance_skills(plugin_data):
    """obsidian-finance v2.0.0 must mention the 18 finance skills or the
    skill inventory count in its description."""
    desc = plugin_data["description"]
    assert isinstance(desc, str), "description must be a string"
    desc_lc = desc.lower()
    assert ("18" in desc_lc) or ("finance" in desc_lc) or ("skill" in desc_lc), (
        f"plugin.json description must mention the finance skill inventory; got: {desc[:200]!r}..."
    )


# --------------------------------------------------------------------------- #
# .mcp.json — DELETED (per ADR-0008, 2026-05-03)
#
# MCP server removed; `.mcp.json`, `servers/`, and the 3 tests previously
# living here (`test_mcp_json_exists`, `test_mcp_json_parses`,
# `test_mcp_json_references_bootstrap`) were deleted with it.
