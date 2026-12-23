"""Router coverage for obsidian-finance (change 2026-12-20-move-investing-toolkit-into-obsidian-finance, REQ-4).

The router renamed from using-investing-toolkit to using-obsidian-finance
must route to all 18 obsidian-finance skills, and the package must ship no
using-investing-toolkit skill.
"""

# Guards against: the router is missing a skill from the package inventory, routes
# to a retired skill name or to domain-teams:investing-team, or the retired
# using-investing-toolkit skill is shipped again.

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILLS = REPO_ROOT / "obsidian-finance" / "skills"
ROUTER = SKILLS / "using-obsidian-finance" / "SKILL.md"

EXPECTED_SKILLS = 18
RETIRED_ROUTE_NAMES = ("analysis-technical", "report-equity-memo")


def _frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            return "\n".join(lines[1:i])
    return None


def test_router_covers_all_18():
    """The package ships exactly 18 skill directories; the router is
    using-obsidian-finance and names every skill; it neither delegates to
    domain-teams:investing-team nor routes to retired skill names."""
    skill_dirs = sorted(p.name for p in SKILLS.iterdir() if p.is_dir())
    assert len(skill_dirs) == EXPECTED_SKILLS, (
        f"expected {EXPECTED_SKILLS} skill directories, found {len(skill_dirs)}: {skill_dirs}")
    assert ROUTER.is_file(), "obsidian-finance/skills/using-obsidian-finance/SKILL.md is missing"
    text = ROUTER.read_text(encoding="utf-8")
    frontmatter = _frontmatter(text)
    assert frontmatter is not None and "name: using-obsidian-finance" in frontmatter, (
        "router frontmatter does not declare name: using-obsidian-finance")
    missing = [name for name in skill_dirs if name not in text]
    assert not missing, f"router SKILL.md does not name these skills: {missing}"
    assert "domain-teams:investing-team" not in text, (
        "router SKILL.md still delegates to domain-teams:investing-team")
    retired = [name for name in RETIRED_ROUTE_NAMES if name in text]
    assert not retired, f"router SKILL.md still routes to retired skill names: {retired}"


def test_buy_question_routes_to_company_research():
    # Guards against: "is it worth buying?" getting one Buy/Hold/Sell rating or a memo
    # instead of the quarterly note's conclusion for each horizon.
    text = ROUTER.read_text(encoding="utf-8")
    routes = re.findall(r'^\| (".*") \| (.*) \|$', text, re.M)
    asked = [target for intent, target in routes
             if re.search(r"worth investing in|worth buying|buy or sell|值得買嗎", intent)]
    assert len(asked) == 1
    assert "`us-equity-research`" in asked[0] and "`tw-equity-research`" in asked[0]
    assert "investing-team" not in asked[0] and "memo" not in asked[0]
    framework = [intent for intent, target in routes if "investing-team" in target]
    assert len(framework) == 1
    direct = text.split("## When NOT to Use obsidian-finance")[1]
    for wording in (framework[0].lower(), " ".join(direct.lower().split())):
        assert "explicit request for a memo, a framework or a single buy/hold/sell rating" in wording
        assert "neither company research skill covers" in wording
    memo = (SKILLS / "us-equity-research/SKILL.md").read_text(encoding="utf-8").split("## 6. One-off equity memo")[1]
    memo = " ".join(memo.split())
    assert "Use this section only when the user asks for" in memo
    assert "a bare question whether the stock is worth buying follows sections 1–5" in memo
    for skill, trigger in (("us-equity-research", "worth investing in"), ("tw-equity-research", "值得買嗎")):
        assert trigger in _frontmatter((SKILLS / skill / "SKILL.md").read_text(encoding="utf-8"))


def _limits_rating(passage):
    """True when one affirmative sentence offers the rating under both conditions."""
    sentences = re.split(r"(?<=\.)\s+", " ".join(passage.split()))
    return any(
        re.search(r"\b(?:use|give|hand off)\b.*\bbuy/hold/sell rating\b.*\bonly when explicitly requested"
                  r" or for a stock neither company research skill covers\b", sentence, re.I)
        and not re.search(r"\b(?:not|never|cannot)\b", sentence, re.I)
        for sentence in sentences)


def test_rating_limit_check_rejects_negated_wording():
    limit = "a Buy/Hold/Sell rating only when explicitly requested or for a stock neither company research skill covers."
    assert _limits_rating(f"Give {limit}")
    assert not _limits_rating(f"Do not give {limit}")


def test_single_rating_is_offered_only_on_request_or_for_uncovered_stocks():
    # Guards against: a host that reads only descriptions or the snapshot hand-off sending
    # "should I buy or sell NVDA?" to one rating, or explicit ratings and uncovered stocks losing their skill.
    team = (SKILLS / "investing-team/SKILL.md").read_text(encoding="utf-8")
    snapshot = (SKILLS / "report-stock-snapshot/SKILL.md").read_text(encoding="utf-8")
    description = " ".join(_frontmatter(team).split("description: |")[1].split())
    when_to_use = team[team.index("## When to Use"):team.index("## When NOT to Use")]
    handoff = snapshot[snapshot.index("hand off to:"):snapshot.index("This skill does NOT call any of the above")]
    for passage in (description, when_to_use, handoff):
        assert _limits_rating(passage), passage
        assert passage.count("Buy/Hold/Sell") == 1, f"a second, unlimited offer: {passage}"
    assert len(description) < 1024
    assert ("Whether a U.S. or Taiwan-listed (.TW) stock is worth buying goes to "
            "us-equity-research / tw-equity-research") in description
    assert ("`us-equity-research` (U.S.) or `tw-equity-research` (Taiwan-listed, `.TW`) — quarterly research, "
            "which answers whether the stock is worth buying") in " ".join(handoff.split())


def test_no_using_investing_toolkit_shipped():
    """No using-investing-toolkit skill directory exists and no shipped
    SKILL.md declares name: using-investing-toolkit in its frontmatter."""
    assert not (SKILLS / "using-investing-toolkit").exists(), (
        "obsidian-finance/skills/using-investing-toolkit still exists")
    offenders = []
    for skill_md in sorted(SKILLS.glob("*/SKILL.md")):
        frontmatter = _frontmatter(skill_md.read_text(encoding="utf-8")) or ""
        if "name: using-investing-toolkit" in frontmatter:
            offenders.append(skill_md.relative_to(REPO_ROOT).as_posix())
    assert not offenders, f"SKILL.md frontmatter still declares name: using-investing-toolkit: {offenders}"
