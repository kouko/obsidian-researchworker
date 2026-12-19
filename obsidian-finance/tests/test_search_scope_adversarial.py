"""Adversarial probes for the required search scope (change 2026-12-18)."""
# concern: The earnings-call lookup must never regress to a conditional search
# that lets an agent skip the call material and keep it as a gap without a
# search record. The gap discipline added by change 2026-12-19 must likewise
# never regress: a table-listed gap row written without consulting the listed
# source, shipped wording that permits skipping the table check, or a skill
# entry that stops binding the gap-row re-read before conclusions.

from pathlib import Path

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
    Verified rows carry their rule; unverified rows carry the verify cell."""
    block = _japan_block()
    # every row from the task ships
    for phrase in ("TDnet", "EDINET", "FIA", "投資部門別売買動向",
                   "大量保有報告書", "有価証券報告書"):
        assert phrase in block, phrase
    # the two fetched-and-confirmed statute schedules may be stated
    assert "within 3 months after fiscal year end" in block
    assert "within 5 days excluding Sundays and specified holidays" in block
    # the weekly JPX schedule fetched from the JPX page itself
    assert "posted the 4th business day after the data week" in block
    # unverified rows obey the schedule rule
    assert "verify the source's own rule" in block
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
