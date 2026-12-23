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


RATING = r"single buy/hold/sell rating.* on any stock, u\.s\. and taiwan included, (?:only )?when .*explicitly request"
UNCOVERED = (r"whether a stock neither company research skill covers is worth buying, "
             r"such as japan, korea, hong kong or taiwan otc \(\.two\)")
BUY_QUESTION = (r'whether a u\.s\. or taiwan-listed \(\.tw\) stock is worth buying, including "should i buy or '
                r'sell it\?" and 值得買嗎, goes to us-equity-research / tw-equity-research')
ANY_OFFER = r"\bbuy\W+(?:or\W+)?(?:hold\W+(?:or\W+)?)?sell\b"


def _affirms(passage, verb, literal):
    """True when one sentence has the verb before the literal and no negation."""
    text = " ".join(passage.replace("`", "").split()).lower()
    return any(re.search(rf"(?:{verb}).*{literal}", sentence)
               and not re.search(r"\b(?:not|never|cannot|no longer)\b|n['’]t\b|不", sentence)
               for sentence in re.split(r"(?<=\.)(?<!u\.s\.)\s+|。", text))


def test_rating_limit_check_rejects_negated_wording():
    offer = "a single Buy/Hold/Sell rating on any stock, U.S. and Taiwan included, only when explicitly requested."
    assert _affirms(f"Give {offer}", "give", RATING)
    for negation in ("Do not", "Don't", "No longer"):
        assert not _affirms(f"{negation} give {offer}", "give", RATING)


def test_single_rating_is_offered_only_on_request_or_for_uncovered_stocks():
    # Guards against: a host that reads only descriptions or the snapshot hand-off sending
    # "should I buy or sell NVDA?" to one rating, or explicit ratings and uncovered stocks losing their skill.
    def skill(name):
        return (SKILLS / name / "SKILL.md").read_text(encoding="utf-8")

    team, snapshot = skill("investing-team"), skill("report-stock-snapshot")
    description = _frontmatter(team).split("description: |")[1]
    when_to_use = team[team.index("## When to Use"):team.index("## When NOT to Use")]
    handoff = snapshot[snapshot.index("hand off to:"):snapshot.index("This skill does NOT call any of the above")]
    for passage, verb, offers in ((description, "give|judge", 2), (when_to_use, "use", 1), (handoff, "hand off", 1)):
        assert _affirms(passage, verb, RATING) and _affirms(passage, verb, UNCOVERED), passage
        assert len(re.findall(ANY_OFFER, passage, re.I)) == offers, f"a second, unlimited offer: {passage}"
    assert len(description) < 1024
    assert _affirms(description, "without a rating request", BUY_QUESTION)
    assert _affirms(handoff, "hand off", r"us-equity-research \(u\.s\.\) or tw-equity-research \(taiwan-listed, \.tw\)"
                    " — quarterly research, which answers whether the stock is worth buying")
    # An explicit rating request leaves company research, whatever the market.
    assert _affirms(_frontmatter(skill("us-equity-research")), "answers",
                    r"（美股值得買嗎、該買還是該賣）, by horizon; an explicit request for a single buy/hold/sell rating.* goes to investing-team")
    assert _affirms(_frontmatter(skill("tw-equity-research")), "回答", "（值得買嗎、該買還是該賣），分期間給結論；上櫃股票（.two）或明確要求單一買賣評等時，改用 investing-team")
    # Claude Code can list only about 105 characters of a description, so the question and any limit
    # on what is offered must come before that.
    for name in ("us-equity-research", "tw-equity-research"):
        assert "值得買嗎、該買還是該賣" in _frontmatter(skill(name)).split("description: ")[1][:105]
    assert "上櫃股票（.TWO）" in _frontmatter(skill("tw-equity-research")).split("description: ")[1][:105]
    opening = description.strip()[:105]
    assert opening.startswith("Rates stocks only on explicit request") and "Buy/Hold/Sell" not in opening
    assert "or if listed in e.g. " in opening, "the uncovered markets must stay an open list"
    # A plain buy question that still reaches investing-team is sent on.
    first_exclusion = team.split("## When NOT to Use")[1].split("\n- ")[1]
    assert _affirms(first_exclusion, "without an explicit rating request → load",
                    "us-equity-research or tw-equity-research instead and give no single rating")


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
