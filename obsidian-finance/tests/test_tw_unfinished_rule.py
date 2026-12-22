# concern: the Taiwan skill treating an interrupted earlier-layout quarter as saved
"""The Taiwan saved-quarter rule must use the shared definition of unfinished."""
from pathlib import Path
import re

SKILL = Path(__file__).resolve().parents[2] / 'obsidian-finance/skills/tw-equity-research/SKILL.md'
RULE = '(../../references/research-notes.md#saving-and-updating)'


def defers(text):
    """True when the sentence counting partial quarters as saved excepts the shared rule's quarters."""
    return any('視為已存' in s and RULE in s and '除外' in s[s.index(RULE):]
               and not re.search(r'不視為|不得|不必|無須|不用|並非', s)
               for s in text.split('。'))


def test_defers_synthetic_sentences_classified():
    """An affirmative sentence passes; a negated one and a marker-only one fail."""
    assert defers(f'部分研究視為已存（[未完成的季度]{RULE}除外，先完成它）。')
    assert not defers(f'部分研究視為已存，不必把[未完成的季度]{RULE}除外。')
    assert not defers('部分研究視為已存（仍有 `Update in progress` 標記的季度除外）。')


def test_tw_skill_interrupted_earlier_layout_is_unfinished():
    """An earlier-layout quarter without an overview has no marker, yet is unfinished."""
    assert defers(SKILL.read_text())
