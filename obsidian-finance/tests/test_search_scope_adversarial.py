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
