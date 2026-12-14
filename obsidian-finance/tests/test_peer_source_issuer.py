"""Regression: equity-research-us tells the agent to keep the researched
issuer in the `issuer` field of a peer's or other company's filing
registration (descriptive kind such as `peer_10q`). `research_store.discover`
rejects a quarter source whose `issuer` differs from the researched asset's
issuer as "Invalid quarter source: source issuer mismatch"
(obsidian-finance/scripts/research_store.py `_source_registration`).
"""

# concern: A peer filing registered as the researched issuer's
# `financial_original`, or registered with the peer as `issuer`, is rejected
# by discover/publish with "source issuer mismatch" / "ambiguous original
# filing identity" and the quarter silently loses its source.

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "obsidian-finance/skills/us-equity-research/SKILL.md"

LITERAL = "`issuer`"
AFFIRMATIVE = re.compile(r"\b(keep|keeps|set|sets|use|uses|record|records|retain|retains|leave|leaves|write|writes)\b", re.I)
NEGATION = re.compile(r"\b(not|never|no|cannot|without)\b|n't\b", re.I)
SUBJECT = re.compile(r"researched|selected|subject|this asset|asset's", re.I)


def _peer_paragraph(text):
    return next(block for block in re.split(r"\n\s*\n", text) if "peer_10q" in block)


def _affirms_subject_issuer(paragraph):
    """True when one sentence affirmatively ties `issuer` to the researched issuer."""
    for sentence in re.split(r"(?<=[.!?])\s+", " ".join(paragraph.split())):
        position = sentence.find(LITERAL)
        if position < 0 or NEGATION.search(sentence) or not SUBJECT.search(sentence):
            continue
        if AFFIRMATIVE.search(sentence[:position]):
            return True
    return False


def test_peerregistration_issuer_stayssubject():
    """The peer-filing instruction states that `issuer` stays the researched issuer."""
    paragraph = _peer_paragraph(SKILL.read_text(encoding="utf-8"))
    assert _affirms_subject_issuer(paragraph), (
        "equity-research-us SKILL.md registers peer filings (peer_10q) in the company "
        "quarter without saying to keep the researched issuer in `issuer`; discover "
        "reports 'source issuer mismatch' for a peer-issuer registration")


def test_issuerpin_affirmative_accepted():
    """Synthetic affirmative sentence satisfies the pin."""
    sample = ("Register a peer's filing under a descriptive kind such as `peer_10q`. "
              "Keep its `issuer` as the researched issuer's, because discovery checks it.")
    assert _affirms_subject_issuer(sample)


def test_issuerpin_negated_rejected():
    """Synthetic negated sentence does not satisfy the pin."""
    sample = ("Register a peer's filing under a descriptive kind such as `peer_10q`. "
              "Do not keep its `issuer` as the researched issuer's.")
    assert not _affirms_subject_issuer(sample)
