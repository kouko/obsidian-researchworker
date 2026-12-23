# concern: a note falsely says "not saved" about an oversized original already in the vault
"""Probe: the size-limit source row must not misreport files saved earlier."""
from pathlib import Path

from test_research_paths_contract import affirmative_instruction

CONVENTION = Path(__file__).resolve().parents[1] / 'references/research-notes.md'


def links_saved_original(text):
    return affirmative_instruction(' '.join(text.split()), 'already in the vault', ('link', 'original'))


def test_original_oversized_and_already_saved_stays_linked():
    """A later quarter or update links a saved original over 5 MB, not marks it unsaved."""
    assert links_saved_original('Link an original already in the vault whatever its size.')
    assert not links_saved_original('Do not link an original already in the vault.')
    assert links_saved_original(CONVENTION.read_text())
