"""Industry research records the automatic-expansion ("自動展開") company limit in
the quarter note's Open items when creating the note, and a resumed session
re-applies it without asking.
"""

# Guards against: the limit living only in the conversation that started the
# expansion, being recorded too late to survive an interruption, or sitting
# outside the visible checklist, so a resumed session asks again.

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL = REPO_ROOT / "obsidian-finance/skills/industry-research/SKILL.md"

LITERAL = "`Expansion limit:"
CHECKLIST = "Open items"
AFFIRMATIVE = re.compile(r"\b(read|reads|record|records|re-?appl(?:y|ies|ying)|keep|keeps|write|writes)\b", re.I)
NEGATION = re.compile(r"\b(not|never|no|cannot|without)\b|n't\b", re.I)
SUBJECT = re.compile(r"resume|continu|automatic expansion|自動展開", re.I)


def _expansion_paragraph(text):
    return next(block for block in re.split(r"\n\s*\n", text) if "自動展開" in block)


def _resume_paragraph(text):
    return next(block for block in re.split(r"\n\s*\n", text) if "To continue a quarter" in block)


def _affirms_recorded_limit(paragraph, timing=""):
    """True when one sentence affirmatively ties `Expansion limit:` to Open items, naming `timing` first."""
    for sentence in re.split(r"(?<=[.!?])\s+", " ".join(paragraph.split())):
        position = sentence.find(LITERAL)
        if position < 0 or NEGATION.search(sentence) or not SUBJECT.search(sentence):
            continue
        if (CHECKLIST in sentence and timing in sentence[:position]
                and AFFIRMATIVE.search(sentence[:position])):
            return True
    return False


def test_resume_reads_recorded_expansion_limit():
    """Automatic expansion records the limit in Open items, and resume re-applies the recorded limit."""
    text = SKILL.read_text(encoding="utf-8")
    assert _affirms_recorded_limit(_expansion_paragraph(text), timing="creating the note"), (
        "automatic expansion does not record `Expansion limit:` in Open items when creating the note")
    assert _affirms_recorded_limit(_resume_paragraph(text)), (
        "resume does not re-apply `Expansion limit:` from the quarter note's Open items")


def test_expansion_limit_pin_affirmative_accepted():
    """Synthetic affirmative sentences satisfy the pin."""
    sample = ("Only when the user asks at the start for automatic expansion with a company limit, "
              "skip the question; ask for the limit if it is missing. When creating the note under "
              "automatic expansion, record in Open items `Expansion limit: <n>`.")
    assert _affirms_recorded_limit(sample, timing="creating the note")


def test_expansion_limit_pin_negated_rejected():
    """Synthetic negated sentences do not satisfy the pin."""
    sample = ("Only when the user asks at the start for automatic expansion with a company limit, "
              "skip the question. Do not record in Open items `Expansion limit:`; "
              "resume asks the user for the limit again.")
    assert not _affirms_recorded_limit(sample)
