"""Cross-skill references in the moved content resolve inside obsidian-finance
(change 2026-12-20-move-investing-toolkit-into-obsidian-finance, REQ-5, task W2-03).

Positive: packaged delegation names resolve — no moved file routes to
domain-teams:investing-team or names the retired using-investing-toolkit,
report-equity-memo or analysis-technical skills, and the rewritten files name
the packaged obsidian-finance equivalents.
Boundary: schema-ids-and-citations-verbatim — JSON schema $id strings,
historical monkey-skills citations and cache/store directory strings stay
verbatim.
"""

# Guards against: a moved file still routes to the retired source-plugin names
# (domain-teams:investing-team, using-investing-toolkit, report-equity-memo,
# analysis-technical), so the packaged content dangles when only
# obsidian-finance is installed; or a rewrite erased a pinned verbatim
# identity ($id, historical citation, cache/store directory).

import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FINANCE = REPO_ROOT / "obsidian-finance"
SKILLS = FINANCE / "skills"
DOCS = FINANCE / "docs"
AGENTS = FINANCE / "agents"
SCHEMAS = SKILLS / "data-markets" / "schemas"
PHASE4_BUNDLE = SKILLS / "us-equity-research" / "references" / "schema-phase4-input-bundle.json"

# Pre-edit counts across obsidian-finance/{skills,docs,agents}/**/*.{md,py,json,yaml,yml}
# at HEAD 75783ec, before the W2-03 rewrites. A rewrite that edits a citation
# line changes these totals.
EXPECTED_LOOM_PLANS_COUNT = 106
EXPECTED_SUPERPOWERS_SPECS_COUNT = 11

# Verbatim cache/store directory strings (spec Design decision: renaming would
# orphan existing user caches and KPI stores). data-fetcher.md keeps its two
# cache-path strings; its three plugin-identity mentions are rewritten.
# cache_util.py was 12 pre-edit; the finding-6 rewrite retargeted its two
# cache-policy.md doc citations (lines 101/129) to the packaged docs/, leaving
# the 10 cache-dir/provenance strings intact.
EXPECTED_CACHE_STORE_COUNTS = {
    "skills/data-markets/scripts/cache_util.py": 10,
    "skills/analysis-kpi/scripts/_store_fs.py": 4,
    "agents/data-fetcher.md": 2,
}

# The exact $id values at the pinned monkey-skills source commit. Schema
# identity strings are never fetched at runtime and never change.
EXPECTED_SCHEMA_IDS = (
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-comps-multiples.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-error-envelope.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-kpi-quarterly.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-memo-fetch.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-regime-pack.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-screener-batch.json",
    "https://github.com/kouko/monkey-skills/blob/main/investing-toolkit/skills/data-markets/schemas/us-schema-snapshot.json",
    "https://monkey-skills/investing-toolkit/data-cn/comps-multiples.json",
    "https://monkey-skills/investing-toolkit/data-cn/error-envelope.json",
    "https://monkey-skills/investing-toolkit/data-cn/memo-fetch.json",
    "https://monkey-skills/investing-toolkit/data-cn/regime-pack.json",
    "https://monkey-skills/investing-toolkit/data-cn/screener-batch.json",
    "https://monkey-skills/investing-toolkit/data-cn/snapshot.json",
    "https://monkey-skills/investing-toolkit/data-jp/comps-multiples.json",
    "https://monkey-skills/investing-toolkit/data-jp/error-envelope.json",
    "https://monkey-skills/investing-toolkit/data-jp/memo-fetch.json",
    "https://monkey-skills/investing-toolkit/data-jp/regime-pack.json",
    "https://monkey-skills/investing-toolkit/data-jp/screener-batch.json",
    "https://monkey-skills/investing-toolkit/data-jp/snapshot.json",
    "https://monkey-skills/investing-toolkit/data-kr/comps-multiples.json",
    "https://monkey-skills/investing-toolkit/data-kr/error-envelope.json",
    "https://monkey-skills/investing-toolkit/data-kr/memo-fetch.json",
    "https://monkey-skills/investing-toolkit/data-kr/regime-pack.json",
    "https://monkey-skills/investing-toolkit/data-kr/screener-batch.json",
    "https://monkey-skills/investing-toolkit/data-kr/snapshot.json",
    "https://monkey-skills/investing-toolkit/data-tw/comps-multiples.json",
    "https://monkey-skills/investing-toolkit/data-tw/error-envelope.json",
    "https://monkey-skills/investing-toolkit/data-tw/memo-fetch.json",
    "https://monkey-skills/investing-toolkit/data-tw/regime-pack.json",
    "https://monkey-skills/investing-toolkit/data-tw/screener-batch.json",
    "https://monkey-skills/investing-toolkit/data-tw/snapshot.json",
    "investing-toolkit/skills/report-equity-memo/references/schema-phase4-input-bundle.json",
)

HISTORICAL_USING_ROW = "docs/adr/0001-data-analysis-report-layers.md"


def _md_files():
    for base in (SKILLS, DOCS, AGENTS):
        yield from sorted(p for p in base.rglob("*.md") if p.is_file())


def _text(path):
    return path.read_text(encoding="utf-8")


def test_packaged_delegation_names_resolve():
    """No moved .md file delegates to domain-teams:investing-team; the only
    using-investing-toolkit reference left is adr/0001's historical row; and the
    rewritten files name the packaged investing-team, us-equity-research and
    technical-analysis counterparts."""
    offenders = [
        p.relative_to(REPO_ROOT).as_posix()
        for p in _md_files()
        if "domain-teams:investing-team" in _text(p)
    ]
    assert not offenders, (
        f"moved .md files still delegate to domain-teams:investing-team: {offenders}")

    using_rows = [
        p.relative_to(REPO_ROOT).as_posix()
        for p in _md_files()
        if "using-investing-toolkit" in _text(p)
    ]
    assert using_rows == [f"obsidian-finance/{HISTORICAL_USING_ROW}"], (
        "using-investing-toolkit appears outside adr/0001's historical row: "
        f"{using_rows}")

    # Class 4: the cadence doc links to the packaged router, including the
    # fragment that resolves to its Cross-market Monthly GDP Proxy heading.
    cadence = _text(DOCS / "industry-indicator-cadence.md")
    assert ("../skills/using-obsidian-finance/SKILL.md"
            "#cross-market-monthly-gdp-proxy-framework") in cadence
    assert ("skills/using-obsidian-finance/SKILL.md"
            "` § Cross-market Monthly GDP Proxy Framework") in cadence

    # Class 1 spot-checks: three files whose delegation sentences now name the
    # packaged sibling skill.
    assert "delegate to `investing-team` Portfolio Review workflow" in _text(
        SKILLS / "report-portfolio-review/SKILL.md")
    assert "`investing-team` directly — single Buy/Hold/Sell rating" in _text(
        SKILLS / "report-stock-snapshot/SKILL.md")
    assert "delegation to `investing-team` lives in" in _text(
        SKILLS / "analysis-portfolio/SKILL.md")

    # Class 5: investing-team's four source-plugin mentions name the packaged
    # equivalents, and no investing-toolkit string remains in its bundle (it
    # carries no cache/store exception).
    team_skill = _text(SKILLS / "investing-team/SKILL.md")
    assert "from obsidian-finance skills or the data-fetcher agent" in team_skill
    protocol = _text(SKILLS / "investing-team/protocols/deep-equity-research-memo.md")
    assert "obsidian-finance `analysis-kpi` `kpi_memo_feed.py build-quarterly`" in protocol
    standards = _text(SKILLS / "investing-team/standards/data-sources-and-fixtures.md")
    assert "Available via obsidian-finance data-markets" in standards
    assert "If obsidian-finance `data-markets/scripts/*_client.py` scripts are available" in standards
    team_stale = [
        p.relative_to(REPO_ROOT).as_posix()
        for p in (SKILLS / "investing-team").rglob("*.md")
        if "investing-toolkit" in _text(p)
    ]
    assert not team_stale, f"investing-team still references investing-toolkit: {team_stale}"

    # Class 6: the agent names obsidian-finance and keeps the verbatim cache
    # paths and the INVESTING_TOOLKIT_CACHE override name.
    agent = _text(AGENTS / "data-fetcher.md")
    assert "Dedicated data I/O agent for obsidian-finance" in agent
    assert "obsidian-finance skill → data-fetcher" in agent
    assert "Launch data-fetcher when any obsidian-finance skill needs market or macro" in agent
    assert "domain-teams:{team}" not in agent
    assert "`INVESTING_TOOLKIT_CACHE`" in agent
    assert "$XDG_CACHE_HOME/investing-toolkit" in agent
    assert "~/.cache/investing-toolkit" in agent

    # Class 2 spot-checks: report routing names us-equity-research.
    comps = _text(SKILLS / "analysis-comps/SKILL.md")
    assert "Callers (e.g. `us-equity-research`)" in comps
    assert "report-equity-memo" not in comps
    snapshot_script = _text(SKILLS / "report-stock-snapshot/scripts/snapshot_format.py")
    assert "report-equity-memo" not in snapshot_script
    assert "run us-equity-research " in snapshot_script
    assert "or data-us --pack memo-fetch." in snapshot_script
    screener_script = _text(SKILLS / "report-screener-list/scripts/screener_format.py")
    assert "report-equity-memo" not in screener_script
    assert "`report-stock-snapshot` or `us-equity-research`" in screener_script

    # Class 3: the snapshot/memo-fetch schema descriptions name the merged
    # technical-analysis consumer, and the JSON still parses.
    for name in (
        "cn-schema-snapshot.json",
        "jp-schema-snapshot.json",
        "kr-schema-snapshot.json",
        "kr-schema-memo-fetch.json",
        "us-schema-memo-fetch.json",
        "us-schema-snapshot.json",
    ):
        schema = json.loads(_text(SCHEMAS / name))
        assert "analysis-technical" not in json.dumps(schema), name
    us_snapshot = _text(SCHEMAS / "us-schema-snapshot.json")
    assert "Top-level for technical-analysis" in us_snapshot
    screener = _text(SKILLS / "analysis-screener/SKILL.md")
    assert "analysis-technical" not in screener
    assert "technical-analysis" in screener

    # The packaged data-markets scripts that the rewritten references point at
    # (investing-team's standards, snapshot/screener footers) exist in-package.
    assert (SKILLS / "data-markets/scripts/pack.py").is_file()
    assert (SKILLS / "data-markets/scripts/yfinance_client.py").is_file()


def test_schema_ids_and_citations_verbatim():
    """Schema $id strings, historical monkey-skills citations and cache/store
    directory strings keep their pinned verbatim values."""
    schema_ids = []
    for path in sorted(SCHEMAS.glob("*.json")):
        data = json.loads(_text(path))
        if "$id" in data:
            schema_ids.append(data["$id"])
    schema_ids.append(json.loads(_text(PHASE4_BUNDLE))["$id"])
    assert sorted(schema_ids) == sorted(EXPECTED_SCHEMA_IDS)

    counts = {"docs/loom/plans/": 0, "docs/superpowers/specs/": 0}
    for base in (SKILLS, DOCS, AGENTS):
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix not in (".md", ".py", ".json", ".yaml", ".yml"):
                continue
            text = _text(path)
            for needle in counts:
                counts[needle] += text.count(needle)
    assert counts["docs/loom/plans/"] == EXPECTED_LOOM_PLANS_COUNT, (
        f"historical docs/loom/plans/ citations changed: {counts['docs/loom/plans/']}")
    assert counts["docs/superpowers/specs/"] == EXPECTED_SUPERPOWERS_SPECS_COUNT, (
        f"historical docs/superpowers/specs/ citations changed: "
        f"{counts['docs/superpowers/specs/']}")

    for rel, expected in EXPECTED_CACHE_STORE_COUNTS.items():
        found = _text(FINANCE / rel).count("investing-toolkit")
        assert found == expected, (
            f"{rel}: expected {expected} verbatim cache/store string(s), found {found}")
