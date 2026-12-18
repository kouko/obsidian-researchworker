"""Adversarial probes for the required search scope (change 2026-12-18)."""
# concern: The earnings-call lookup must never regress to a conditional search
# that lets an agent skip the call material and keep it as a gap without a
# search record.

from pathlib import Path

FINANCE = Path(__file__).resolve().parents[1]
CALL_SOURCES = FINANCE / "skills/us-equity-research/references/earnings-call-sources.md"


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
