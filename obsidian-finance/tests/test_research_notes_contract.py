"""Contract for research saved as plain Obsidian notes."""
from pathlib import Path
import re

from test_research_paths_contract import affirmative_instruction

# Guards against: the shared convention letting machine data into notes, losing
# user edits, guessing unclear forecasts, or dropping source dates and cutoffs.

FINANCE = Path(__file__).resolve().parents[1]
CONVENTION = FINANCE / 'references/research-notes.md'


def instructs(path, literal, *verbs):
    """True when the file affirmatively gives this instruction, ignoring line wraps."""
    return affirmative_instruction(' '.join(path.read_text().split()), literal, verbs)


def skeletons():
    notes = re.findall(r'^````markdown\n(.*?)^````$', CONVENTION.read_text(), re.M | re.S)
    assert len(notes) == 2, 'expected one note skeleton and one overview skeleton'
    return notes


def machine_blocks(note):
    """Languages of fenced blocks other than Mermaid, which Obsidian draws."""
    return [lang for lang in re.findall(r'^```(.*)\n(?:.*\n)*?```$', note, re.M)
            if lang.strip() != 'mermaid']


# --- W0-01: shared convention

def test_skeleton_plain():
    note, _ = skeletons()
    properties = note.split('---\n')[1].splitlines()
    assert all(re.fullmatch(r'[a-z_]+: [^\[{|>]+', line) for line in properties)
    assert [line.split(':')[0] for line in properties] == [
        'title', 'type', 'ticker', 'quarter', 'as_of', 'status', 'updated']
    assert instructs(CONVENTION, 'the same properties and Sources table', 'overview', 'uses')


def test_skeleton_machine_block():
    assert machine_blocks('text\n```json\n{}\n```\n```mermaid\nA-->B\n```\n') == ['json']
    assert not any(machine_blocks(note) for note in skeletons())
    assert instructs(CONVENTION, 'JSON and other machine data out of every note', 'keep')


def test_edits_preserved():
    assert instructs(CONVENTION, 'text the user edited or added', 'keep')


def test_unclear_forecast_open():
    assert instructs(CONVENTION, 'leave that comparison open', 'name')
    assert instructs(CONVENTION, 'label it `reconstructed`', 'compare')


def test_source_columns_present():
    note, overview = skeletons()
    assert '| Source | Published | Period | Local original |' in note
    assert '| Actual | Difference | Actual source and publication date | Result |' in overview


def test_post_cutoff_excluded():
    assert instructs(CONVENTION, 'information published after the cutoff', 'exclude')
