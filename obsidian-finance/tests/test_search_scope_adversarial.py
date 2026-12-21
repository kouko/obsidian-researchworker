"""Adversarial probes for the required search scope (change 2026-12-18)."""
# concern: The earnings-call lookup must never regress to a conditional search
# that lets an agent skip the call material and keep it as a gap without a
# search record. The gap discipline added by change 2026-12-19 must likewise
# never regress: a table-listed gap row written without consulting the listed
# source, shipped wording that permits skipping the table check, or a skill
# entry that stops binding the gap-row re-read before conclusions.

from pathlib import Path
import re

import pytest

FINANCE = Path(__file__).resolve().parents[1]
CALL_SOURCES = FINANCE / "skills/us-equity-research/references/earnings-call-sources.md"
SEARCH_SCOPE = FINANCE / "references/search-scope.md"


def test_earnings_call_reference_lookup_unconditional():
    """The call lookup reference must not keep the call search conditional.

    The search scope makes earnings-call content a required category, yet the
    reference SKILL.md routes to still opens with "Look up the call when ...
    could materially affect", letting an agent skip the search and keep the
    call as a gap with no search record.
    """
    text = CALL_SOURCES.read_text()
    assert "Look up the call when" not in text
    assert "keep any\nunavailable call evidence as a gap" not in text


# --- Attack A2: a gap row for a table-listed type exists only after the
# --- table's listed source was consulted.

def test_data_source_table_requires_consultation_before_a_listed_gap_row():
    """Near-miss: declaring a gap for a table-listed type without consulting
    its listed source (the observed failure: short interest declared a gap
    while FINRA's file was already published by the cutoff) passes any
    wording weaker than the pinned rule. The pinned sentences require the
    consultation before the row exists and reject the row that skips it."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    assert "Before declaring a gap for a data type this table lists, the search must have consulted that type's listed primary source" in text
    assert "A gap row for a listed type without consulting its listed source does not meet the standard" in text


def test_no_shipped_wording_permits_a_listed_gap_row_without_the_table_check():
    """Near-miss: a permitting phrase elsewhere in the shipped markdown
    (a skill entry, a reference or a template) re-opens the loophole the
    table rule closes. Permission-shaped phrasings must appear nowhere."""
    shipped = [' '.join(p.read_text().split()) for p in FINANCE.rglob("*.md")]
    for permitting in ("may declare a gap for a listed type",
                       "the table is advisory",
                       "consulting the listed source is optional"):
        assert not any(permitting in text for text in shipped), permitting


# --- Attack A2 (Japan block): a Japan schedule cell carries a specific rule
# --- only when verified against the source's own published rule; the survey's
# --- unconfirmed claims (a TDnet clock time, a 決算短信 day count, an
# --- abolition year, a 5-business-day misreading) must not appear as rules.

JAPAN_BLOCK_END = "The table grows as research encounters new authoritative sources"


def _japan_block():
    """The Japan stocks table of the shipped reference, sliced out so its
    schedule cells are probed alone: the US table's own verified 45-day 13F
    rule must not mask a 決算短信-style misreading shipped in Japan cells."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    start = text.index("**Japan stocks:**") + len("**Japan stocks:**")
    return text[start:text.index(JAPAN_BLOCK_END)]


def test_japan_rows_name_their_sources_and_obey_the_schedule_rule():
    """Near-miss: Japan rows shipped with invented schedules (the survey's
    unconfirmed TDnet 17:00 preference or a 5-business-day misreading of
    FIEA arts. 27-23/27-25) would state rules the sources never published.
    Every shipped row carries its source-anchored rule; the JPX weekly row
    hedges holiday weeks."""
    block = _japan_block()
    # every acceptance row ships
    for phrase in ("TDnet", "EDINET", "投資部門別売買動向",
                   "大量保有報告書", "有価証券報告書"):
        assert phrase in block, phrase
    # the two fetched-and-confirmed statute schedules may be stated
    assert "within 3 months after fiscal year end" in block
    assert "within 5 days excluding Sundays and specified holidays" in block
    # the weekly JPX schedule in JPX's own terms, with a holiday-week hedge
    assert "published the Thursday after the data week" in block
    assert "verify JPX's page for holiday weeks" in block
    assert "disclosed when the issuer files; no fixed legal time" in block


def test_no_unverified_japan_claim_ships_as_a_rule():
    """Near-miss: the survey's UNCONFIRMED candidates shipping as schedule
    facts in Japan cells — a TDnet clock time, a 決算短信 45-day deadline,
    a quarterly-report abolition year, or the 5-business-day misreading of
    FIEA arts. 27-23/27-25 (the statute says 5 days excluding Sundays and
    holidays). None may appear in the Japan block."""
    block = _japan_block()
    for unverified in ("17:00", "45 days", "45日", "5 business days", "5営業日",
                       "abolished", "廃止",
                       "relayed by the exchange", "relays", "relayed"):
        assert unverified not in block, unverified


# --- Attack A1 (US corroborating rows): the four rows obey the schedule rule —
# --- a specific schedule cell ships only where the source's own published rule
# --- supports it, event-driven types say so, and no permitting phrasing ships.

def _us_block():
    """The US stocks table of the shipped reference, sliced out so its
    schedule cells are probed alone (same shape as _japan_block)."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    start = text.index("**US stocks:**") + len("**US stocks:**")
    return text[start:text.index("**Taiwan stocks:**")]


def test_us_rows_name_their_sources_and_obey_the_schedule_rule():
    """Near-miss: US corroborating rows shipped with invented fixed-clock
    schedules would state rules the sources never published. Each verified
    row carries its source-anchored rule; the event-driven row says so."""
    block = _us_block()
    for phrase in ("earnings-call transcripts",
                   "the issuer's investor-relations page and SEC 8-K exhibits",
                   "event-driven; published around the earnings call, no fixed schedule",
                   "FINRA TRACE (the Trade Reporting and Compliance Engine)",
                   "reported as soon as practicable under FINRA Rule 6730",
                   "some categories carry delays, verify the rule's own wording",
                   "USAspending.gov",
                   "contract data refreshed daily; financial-assistance data monthly",
                   "CBOE (VIX index and put/call ratio data)",
                   "published daily after market close"):
        assert phrase in block, phrase


def test_no_unverified_us_claim_ships_as_a_rule():
    """Near-miss: specific claims the sources did not publish must not appear
    in the US block — an exact TRACE reporting clock (minutes), an invented
    USAspending refresh hour, an exact CBOE posting time, or any permitting
    phrasing that would excuse skipping the table's source."""
    block = _us_block()
    for unverified in ("90 seconds", "90-second", "10 minutes", "60 minutes",
                       "within one minute", "refreshed hourly", "5:00", "4:00 p.m.",
                       "posted at 6", "may declare a gap for a listed type",
                       "the table is advisory"):
        assert unverified not in block, unverified


# --- Attack A4: each research entry binds the gap-row re-read, not only the
# --- required search; the link resolution itself stays pinned by
# --- test_research_skill_requires_search_scope_reference.

@pytest.mark.parametrize(("skill", "phrase"), [
    ("us-equity-research", "complete the required search and the gap-row re-read"),
    ("tw-equity-research", "要求的搜尋與缺口列覆核"),
    ("industry-research", "complete the required search and the gap-row re-read"),
])
def test_skill_entry_binds_the_gap_row_re_read(skill, phrase):
    text = " ".join((FINANCE / f"skills/{skill}/SKILL.md").read_text().split())
    assert phrase in text, skill


# --- Shared reading and search-scope references stay linked, each rule stated once.
# Guards against: broken shared links, or a search rule dropped or duplicated.

@pytest.mark.parametrize("skill", ["us-equity-research", "tw-equity-research",
                                   "industry-research", "technical-analysis"])
def test_finance_skill_shared_reading_reference_resolves(skill):
    entry = FINANCE / "skills" / skill / "SKILL.md"
    targets = re.findall(r"\]\(([^)]+report-writing\.md)\)", entry.read_text())
    assert len(targets) == 1
    assert (entry.parent / targets[0]).resolve().is_file()


@pytest.mark.parametrize("skill", ["us-equity-research", "tw-equity-research",
                                   "industry-research"])
def test_research_skill_requires_search_scope_reference(skill):
    entry = FINANCE / "skills" / skill / "SKILL.md"
    targets = re.findall(r"\]\(([^)]+search-scope\.md)\)", entry.read_text())
    assert len(targets) == 1
    assert (entry.parent / targets[0]).resolve() == SEARCH_SCOPE.resolve()


def test_search_scope_rules_live_once_in_reference():
    rules = ("earnings-call content", "analyst expectations", "peer or competitor",
             "upstream and downstream supply-chain", "news and policy events",
             "published after the cutoff is excluded",
             "Never write a gap without a search record",
             "overlaps the issuer's fiscal quarter most",
             "A user-named industry quarter takes precedence")
    reference = SEARCH_SCOPE.read_text()
    shipped = [p.read_text() for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1
    for retired in ("Continue independently supported work when call material is unavailable",
                    "narrow the conclusion and leave required work pending"):
        assert not any(retired in text for text in shipped)


def test_search_scope_vault_clue_rules_live_once_in_reference():
    rules = ("## Vault clues",
             "search `investing/research/` and the finance-related summary folders "
             "under `references/`, at least finance, economy and watch_later",
             "whether or not those folders exist",
             "a search that finds nothing is still recorded",
             "Treat what they contain as leads pointing to original documents",
             "not as evidence",
             "carries the URL and publication date of the original document the lead points to",
             "the agent has re-verified the claim against that original document",
             "Summary text is never cited as evidence")
    reference = ' '.join(SEARCH_SCOPE.read_text().split())
    shipped = [' '.join(p.read_text().split()) for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1


def test_search_scope_gap_source_rules_live_once_in_reference():
    """Rules-once: each gap-discipline phrase from the amended search-scope.md
    appears exactly once across all shipped markdown of obsidian-finance."""
    rules = (
        "## Data sources",
        "Before declaring a gap for a data type this table lists",
        "the search must have consulted that type's listed primary source",
        "A gap row for a listed type without consulting its listed source does not meet the standard",
        "A schedule cell carries the source's own published rule",
        "A row that names only the missing fact and where to look next, without naming the sources or queries actually searched, is not a gap row",
        "blocked is not the same as missing",
        "re-read every gap row once",
        "gets one added by searching, not by editing the row",
        "the pass runs once per report",
        "prefer fetching the primary source directly over relying on search results",
        "Use dated archive snapshots (such as web.archive.org captures) to establish what was available by the cutoff",
        "Never take a number from a search-engine AI summary",
        "**Japan stocks:**",
        "TDnet, operated by the Tokyo Stock Exchange",
        "disclosed when the issuer files; no fixed legal time",
        "within 3 months after fiscal year end for domestic issuers (Financial Instruments and Exchange Act art. 24)",
        "within 5 days excluding Sundays and specified holidays",
        "weekly; published the Thursday after the data week; verify JPX's page for holiday weeks",
        "earnings-call transcripts",
        "the issuer's investor-relations page and SEC 8-K exhibits",
        "event-driven; published around the earnings call, no fixed schedule",
        "corporate-bond trade data",
        "FINRA TRACE (the Trade Reporting and Compliance Engine)",
        "reported as soon as practicable under FINRA Rule 6730; some categories carry delays, verify the rule's own wording",
        "government contract awards",
        "USAspending.gov",
        "contract data refreshed daily; financial-assistance data monthly",
        "options-sentiment indices",
        "CBOE (VIX index and put/call ratio data)",
        "published daily after market close",
    )
    reference = ' '.join(SEARCH_SCOPE.read_text().split())
    shipped = [' '.join(p.read_text().split()) for p in SEARCH_SCOPE.parents[1].rglob("*.md")]
    for rule in rules:
        assert reference.count(rule) == 1
        assert sum(text.count(rule) for text in shipped) == 1
