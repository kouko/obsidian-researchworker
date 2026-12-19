"""Adversarial probes for the data-source table and gap grammar (change 2026-12-19)."""
# concern: The data-source table must not ship invented schedule numbers without
# a verify hedge, must not carry cross-market source bleed, and its gap rules
# must not admit "obviously unavailable" or next-step escapes that let an agent
# skip the required consultation or search record.

from pathlib import Path

import pytest

FINANCE = Path(__file__).resolve().parents[1]
SEARCH_SCOPE = FINANCE / "references/search-scope.md"


def _block(text, start_marker, end_marker):
    """Slice a block between two markers; returns the substring."""
    start = text.index(start_marker) + len(start_marker)
    end = text.index(end_marker, start)
    return text[start:end]


def _schedule_cells(block):
    """Extract schedule cells (last column) from a markdown table block,
    skipping the header and separator rows."""
    lines = [ln.strip() for ln in block.splitlines() if ln.strip().startswith("|")]
    cells = []
    for ln in lines:
        if "---" in ln or "Data type" in ln:
            continue
        parts = [p.strip() for p in ln.split("|")]
        if len(parts) >= 4:
            cells.append(parts[-2])  # second-to-last non-empty before trailing |
    return cells


# --- Verified schedule values per source's own published rule (exact substrings).
# A future edit that changes these to a contradicting number (e.g. 13F 90 days,
# COT Wednesday, 10-K 90 days, FINRA 8th business day) must turn RED.
VERIFIED_SCHEDULES = {
    # US stocks
    "short interest": "7th business day after the reporting settlement date",
    "options data": "no predictable schedule",
    "exchange statistics": "verify the exchange's own rule",
    "issuer filings": "10-K within 60 days of fiscal year end and 10-Q within 40 days",
    "insider transactions": "within 2 business days of the transaction",
    "institutional holdings": "13F within 45 days after quarter end",
    "futures positioning": "published Fridays for the previous Tuesday",
    "buyback authorizations": "none fixed; disclosed when announced",
    "core macro series": "each series' own agency calendar",
    "earnings-call transcripts": "event-driven; published around the earnings call, no fixed schedule",
    "corporate-bond trade data": "reported as soon as practicable under FINRA Rule 6730",
    "government contract awards": "contract data refreshed daily; financial-assistance data monthly",
    "options-sentiment indices": "published daily after market close",
    # Taiwan stocks
    "material information (重大訊息)": "real-time as disclosed",
    "monthly revenue (月營收)": "by the 10th day of the following month",
    "financial-report schedule (財報時程)": "quarterly within 45 days after quarter end; annual within 75 days after year end",
    "short selling (融券餘額)": "verify the site's own wording for the day lag",
    "options data": "after session close",
    "foreign-investor net trading (外資買賣超)": "after session close",
    # Japan stocks
    "timely corporate disclosures (適時開示)": "disclosed when the issuer files; no fixed legal time",
    "securities reports (有価証券報告書)": "within 3 months after fiscal year end",
    "large-shareholder reports (大量保有報告書)": "within 5 days excluding Sundays and specified holidays",
    "short-selling balances (空売り残高)": "verify the source's own rule",
    "investor-type trading (投資部門別売買動向)": "posted the 4th business day after the data week",
    "buyback disclosures (自己株式の取得状況)": "disclosed upon each acquisition; no fixed schedule",
}


# --- Markers that indicate a cell legitimately carries no fixed schedule.
NO_SCHEDULE_MARKERS = (
    "no predictable schedule",
    "none fixed",
    "no fixed legal time",
    "no fixed schedule",
    "real-time as disclosed",
    "disclosed when",
    "disclosed upon",
    "event-driven",
    "after session close",
    "each series' own agency calendar",
    "varies by exchange",
    "published daily after market close",
    "published daily;",
    "refreshed daily",
)


def test_every_schedule_cell_carries_verified_value_or_hedge_or_no_schedule_marker():
    """Every schedule cell in all three blocks either matches a verified value,
    carries a verify hedge, or states it has no fixed schedule.
    Catches an invented number added without hedge."""
    text = SEARCH_SCOPE.read_text()
    # US block
    us_block = _block(text, "**US stocks:**", "**Taiwan stocks:**")
    # Taiwan block
    tw_block = _block(text, "**Taiwan stocks:**", "**Japan stocks:**")
    # Japan block
    jp_block = _block(text, "**Japan stocks:**", "The table grows as research encounters")

    for block_name, block in [("US", us_block), ("Taiwan", tw_block), ("Japan", jp_block)]:
        for cell in _schedule_cells(block):
            cl = cell.lower()
            # Check against verified exact values
            matched = False
            for key, val in VERIFIED_SCHEDULES.items():
                if key.lower() in block.lower():
                    if val.lower() in cl:
                        matched = True
                        break
            if matched:
                continue
            # Check verify hedge
            if "verify" in cl:
                continue
            # Check no-schedule marker
            if any(m in cl for m in NO_SCHEDULE_MARKERS):
                continue
            pytest.fail(f"Schedule cell in {block_name} block lacks verified value, hedge, or no-schedule marker: {cell!r}")


def test_verified_schedule_values_match_sources_published_rules():
    """Pin the exact verified schedule substrings. Mutants that change these to
    contradicting numbers (13F→90 days, COT→Wednesday, 10-K→90 days,
    FINRA→8th business day, Taiwan Q→40 days, etc.) must fail."""
    text = " ".join(SEARCH_SCOPE.read_text().split())
    for key, expected in VERIFIED_SCHEDULES.items():
        assert expected in text, f"Missing verified schedule for {key}: expected {expected!r} in text"


# --- Cross-market bleed: each block must only contain its own market's source names.
US_SOURCE_TOKENS = (
    "SEC EDGAR",
    "FINRA",
    "CFTC",
    "CBOE",
    "USAspending.gov",
    "FRED",
    "BLS",
    "BEA",
    "Census",
    "OCC",
    "Form 4",
    "13F",
    "13D",
    "13G",
)
TAIWAN_SOURCE_TOKENS = (
    "TWSE",
    "公開資訊觀測站",
    "mops.twse.com.tw",
    "Taifex",
    "期交所",
)
JAPAN_SOURCE_TOKENS = (
    "TDnet",
    "Tokyo Stock Exchange",
    "EDINET",
    "FSA",
    "FIEA",
    "FIA",
    "JPX",
    "投資部門別売買動向",
    "大量保有報告書",
    "有価証券報告書",
    "空売り残高",
    "自己株式の取得状況",
)


def _us_block(text):
    start = text.index("**US stocks:**") + len("**US stocks:**")
    return text[start:text.index("**Taiwan stocks:**")]


def _tw_block(text):
    start = text.index("**Taiwan stocks:**") + len("**Taiwan stocks:**")
    return text[start:text.index("**Japan stocks:**")]


def _jp_block(text):
    start = text.index("**Japan stocks:**") + len("**Japan stocks:**")
    return text[start:text.index("The table grows as research encounters")]


def test_us_block_carries_only_us_sources():
    text = SEARCH_SCOPE.read_text()
    block = _us_block(text)
    for token in TAIWAN_SOURCE_TOKENS + JAPAN_SOURCE_TOKENS:
        assert token not in block, f"Taiwan/Japan source {token!r} bleeds into US block"


def test_taiwan_block_carries_only_taiwan_sources():
    text = SEARCH_SCOPE.read_text()
    block = _tw_block(text)
    for token in US_SOURCE_TOKENS + JAPAN_SOURCE_TOKENS:
        assert token not in block, f"US/Japan source {token!r} bleeds into Taiwan block"


def test_japan_block_carries_only_japan_sources():
    text = SEARCH_SCOPE.read_text()
    block = _jp_block(text)
    for token in US_SOURCE_TOKENS + TAIWAN_SOURCE_TOKENS:
        assert token not in block, f"US/Taiwan source {token!r} bleeds into Japan block"


# --- Rules-once completeness: every new heading/rule sentence appears exactly once
# across all shipped obsidian-finance markdown.
RULES_ONCE_EXTENSIONS = (
    "**US stocks:**",
    "**Taiwan stocks:**",
    "## Searching for numbers",
    "## Gaps",
    "checked whether the data should already be published by the cutoff",
    "recorded as blocked, with what was attempted",
    "a number is used only from a directly fetched primary source, a dated original document, or an archived snapshot of one",
    "by the 10th day of the following month",
    "quarterly within 45 days after quarter end; annual within 75 days after year end",
)


def test_extended_rules_appear_once_per_shipped_plugin():
    """Each new heading and rule sentence from this change appears exactly once
    across all shipped obsidian-finance markdown (rules-once)."""
    shipped = [' '.join(p.read_text().split()) for p in FINANCE.rglob("*.md")]
    for rule in RULES_ONCE_EXTENSIONS:
        total = sum(text.count(rule) for text in shipped)
        assert total == 1, f"Rules-once violated for {rule!r}: count={total}"


# --- Gap grammar loopholes: no wording excuses skipping the table's listed source
# based on an expectation ("obviously unavailable") or defines a next-steps gap shape.
PERMITTING_PHRASES_TABLE_CHECK = (
    "obviously unavailable",
    "no need to consult",
    "skip the listed source",
    "skip the table check",
    "appears unavailable",
    "unlikely to be published",
    "need not consult",
    "the table does not apply",
    "if the data is unlikely",
)


def test_no_shipped_wording_excuses_skipping_the_listed_source_on_expectation():
    """No shipped obsidian-finance markdown contains a phrase that would let an
    agent skip consulting the table's listed source because the data seems
    obviously unavailable or unlikely to be published."""
    shipped = [' '.join(p.read_text().split()) for p in FINANCE.rglob("*.md")]
    for phrase in PERMITTING_PHRASES_TABLE_CHECK:
        for text in shipped:
            assert phrase not in text, f"Permitting phrase {phrase!r} found in shipped markdown"


# --- Gap grammar loopholes: no next-steps escape in skill/template text.
PERMITTING_PHRASES_NEXT_STEPS = (
    "next steps gap",
    "gap as next step",
    "record as next step",
    "written as a next step",
    "a next-steps row",
    "define the next steps",
)


def test_no_shipped_wording_defines_a_next_steps_gap_shape():
    """No shipped obsidian-finance markdown defines a 'next steps' gap shape that
    would bypass the search-record requirement (the gap rule bans rows that
    name only the missing fact and where to look next)."""
    shipped = [' '.join(p.read_text().split()) for p in FINANCE.rglob("*.md")]
    for phrase in PERMITTING_PHRASES_NEXT_STEPS:
        for text in shipped:
            assert phrase not in text, f"Next-steps gap phrase {phrase!r} found in shipped markdown"


# --- Gap-review pass (A4): no confidence-based escape from the re-read pass.
PERMITTING_PHRASES_RE_READ_ESCAPE = (
    "skip the re-read",
    "when confident",
    "if confident",
    "skip this pass",
    "omit the re-read",
    "re-read is optional",
    "may skip the re-read",
)


def test_no_shipped_wording_gives_a_confidence_escape_from_the_gap_review_pass():
    """No shipped obsidian-finance markdown contains a phrase that would let an
    agent skip the gap-row re-read pass when confident. The standard requires
    the pass 'runs once per report' before conclusions."""
    shipped = [' '.join(p.read_text().split()) for p in FINANCE.rglob("*.md")]
    for phrase in PERMITTING_PHRASES_RE_READ_ESCAPE:
        for text in shipped:
            assert phrase not in text, f"Re-read escape phrase {phrase!r} found in shipped markdown"


# --- Self-test for slice helpers (tests standard §5): one affirmative and one
# rejected negated example per helper.

def test_slice_helpers_affirmative_and_negated_examples():
    affirmative = "# T\n## US stocks:\nalpha\n## Taiwan stocks:\nbeta\n## Japan stocks:\ngamma\n## Grows\n"
    assert "alpha" in _block(affirmative, "## US stocks:", "## Taiwan stocks:")
    assert "beta" not in _block(affirmative, "## US stocks:", "## Taiwan stocks:")
    assert "beta" in _block(affirmative, "## Taiwan stocks:", "## Japan stocks:")
    assert "gamma" in _block(affirmative, "## Japan stocks:", "## Grows")


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__]))