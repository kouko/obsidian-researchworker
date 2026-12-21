# concern: the packaged investing-team skill instructs launching worker and evaluator agents for its gates, but obsidian-finance ships no definitions for those agents, so a memo cannot complete its gate stack without domain-teams installed.
"""Packaging probe for the merged one-off equity memo gate stack.

REQ-3 / UI flow: the memo completes without domain-teams installed.
"""

from pathlib import Path
import re

REPO = Path(__file__).resolve().parents[2]
FINANCE = REPO / "obsidian-finance"
SKILL = FINANCE / "skills/investing-team/SKILL.md"
AGENTS_DIR = FINANCE / "agents"

AGENT_ROW = re.compile(
    r"^\|\s*`([a-z][a-z0-9_-]*)`\s*\|[^\n]*\|\s*(?:sonnet|opus|haiku)\s*\|$",
    re.MULTILINE,
)
FALLBACK = re.compile(
    r"(?:unavailable|not installed|missing).{0,300}general-purpose"
    r"|general-purpose.{0,300}(?:unavailable|not installed|missing)",
    re.IGNORECASE | re.DOTALL,
)
BUILTIN_AGENTS = {"general-purpose", "claude", "Explore", "Plan"}


def _shipped_agent_names() -> set[str]:
    names: set[str] = set()
    for path in sorted(AGENTS_DIR.glob("*.md")):
        names.add(path.stem)
        text = path.read_text(encoding="utf-8")
        match = re.search(
            r"^name:\s*['\"]?([A-Za-z0-9_-]+)['\"]?\s*$", text, re.MULTILINE
        )
        if match:
            names.add(match.group(1))
    return names


def test_investing_team_without_domain_teams_ships_gate_agents():
    """Every agent the skill's roster launches must be shipped in
    obsidian-finance/agents (or the skill must document an explicit built-in
    fallback for when it is unavailable)."""
    text = SKILL.read_text(encoding="utf-8")
    roster = set(AGENT_ROW.findall(text))
    assert roster, "investing-team SKILL.md no longer declares its agent roster"
    shipped = _shipped_agent_names()
    missing = sorted(roster - shipped - BUILTIN_AGENTS)
    if missing:
        assert FALLBACK.search(text), (
            f"investing-team launches unshipped agent(s) {missing}; "
            f"obsidian-finance/agents ships {sorted(shipped)} and no "
            "fallback is documented")
