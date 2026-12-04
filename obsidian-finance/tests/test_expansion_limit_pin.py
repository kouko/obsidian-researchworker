"""Regression: industry-research resumes an interrupted automatic expansion
("自動展開") without the company limit. The limit was stated only in the
conversation that started the expansion; `pending` recorded no limit, so a
resumed session had to ask the user for the limit or guess it, contradicting
REQ-10 of the 2026-12-03-industry-company-quarterly-chain-docs spec
("without asking for progress") and acceptance line 10. The skill now records
`Expansion limit: <n>` in `pending` at the first publish under automatic
expansion, and resume re-applies the recorded limit without asking.
"""

# concern: industry-research drops or negates the sentence that records
# `Expansion limit:` in `pending` at the first automatic-expansion publish
# or re-applies it on resume, so a resumed session asks the user for the
# company limit again, violating REQ-10 of the quarterly-chain spec.

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "obsidian-finance/skills/industry-research/SKILL.md"

LITERAL = "`Expansion limit:"
AFFIRMATIVE = re.compile(r"\b(read|reads|record|records|re-?appl(?:y|ies|ying)|keep|keeps|write|writes)\b", re.I)
NEGATION = re.compile(r"\b(not|never|no|cannot|without)\b|n't\b", re.I)
SUBJECT = re.compile(r"resume|continu|automatic expansion|自動展開", re.I)


def _expansion_paragraph(text):
    return next(block for block in re.split(r"\n\s*\n", text) if "自動展開" in block)


def _resume_paragraph(text):
    return next(block for block in re.split(r"\n\s*\n", text) if "To continue a quarter" in block)


def _affirms_recorded_limit(paragraph):
    """True when one sentence affirmatively ties the limit to the recorded `Expansion limit:` line."""
    for sentence in re.split(r"(?<=[.!?])\s+", " ".join(paragraph.split())):
        position = sentence.find(LITERAL)
        if position < 0 or NEGATION.search(sentence) or not SUBJECT.search(sentence):
            continue
        if AFFIRMATIVE.search(sentence[:position]):
            return True
    return False


def test_resume_reads_recorded_expansion_limit():
    """Automatic expansion records the limit in `pending`, and resume re-applies the recorded limit."""
    text = SKILL.read_text(encoding="utf-8")
    assert _affirms_recorded_limit(_expansion_paragraph(text)), (
        "industry-research SKILL.md does not say that the first publish under "
        "automatic expansion records `Expansion limit:` in `pending`; a resumed "
        "session cannot know the company limit")
    assert _affirms_recorded_limit(_resume_paragraph(text)), (
        "industry-research SKILL.md resume does not re-apply the limit recorded "
        "in `pending` (the `Expansion limit:` line); resume would ask the user "
        "for the limit, violating REQ-10")


def test_expansion_limit_pin_affirmative_accepted():
    """Synthetic affirmative sentences satisfy the pin."""
    sample = ("Only when the user asks at the start for automatic expansion with a company limit, "
              "skip the question; ask for the limit if it is missing. At the first publish under "
              "automatic expansion, record in `pending` a line `Expansion limit: <n>` and each "
              "industry-study company within the limit.")
    assert _affirms_recorded_limit(sample)


def test_expansion_limit_pin_negated_rejected():
    """Synthetic negated sentences do not satisfy the pin."""
    sample = ("Only when the user asks at the start for automatic expansion with a company limit, "
              "skip the question. Do not record `Expansion limit:` in `pending`; resume asks the "
              "user for the limit again.")
    assert not _affirms_recorded_limit(sample)