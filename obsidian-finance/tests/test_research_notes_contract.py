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
    # Guards against: a missing eligible row being compared, or a later row
    # winning over one written before the actual came out.
    text = ' '.join(CONVENTION.read_text().split())
    steps = ['information cutoff precedes', 'there are none, leave the comparison open',
             'use the last one written before', 'all were written afterwards']
    positions = [text.find(step) for step in steps]
    assert -1 not in positions and positions == sorted(positions)
    assert instructs(CONVENTION, 'the last one written before', 'use')
    # Guards against: an open forecast disappearing after one quarter, or a
    # replaced one staying open forever or displacing the row to compare.
    assert instructs(CONVENTION, 'every row still open in the previous overview', 'next quarter', 'copies')
    assert instructs(CONVENTION, 'step 3 would choose that later row', 'close', 'superseded', 'same author')


def test_source_columns_present():
    note, overview = skeletons()
    assert '| Source | Published | Period | Local original |' in note
    assert '| Actual | Difference | Actual source and publication date | Result |' in overview
    # Guards against: news, web pages and other companies' releases filling data/.
    assert instructs(CONVENTION, 'official documents of the company or market being studied', 'originals')
    assert instructs(CONVENTION, 'only a link with the publication date', 'news', "other companies' documents")


def test_post_cutoff_excluded():
    assert instructs(CONVENTION, 'information published after the cutoff', 'exclude')


# --- W1-01: U.S. quarterly skill

US = FINANCE / 'skills/us-equity-research'
US_MEMO_FILES = {'equity-memo-workflow.md', 'phase4-seed-contract.md', 'vault-frontmatter.md',
                 'claude-code-tools.md', 'codex-tools.md'}


def us_quarterly_text():
    """Everything the quarterly flow loads, without the separate memo workflow."""
    paths = [US / 'SKILL.md', US / 'README.md',
             *(p for p in (US / 'references').glob('*.md') if p.name not in US_MEMO_FILES)]
    return '\n'.join(p.read_text() for p in paths)


def test_us_links_convention():
    assert instructs(US / 'SKILL.md', '[research notes](../../references/research-notes.md)', 'save')
    assert instructs(US / 'SKILL.md', 'English role filenames', 'use')
    assert instructs(CONVENTION, 'English role filenames', 'companies', 'use')


def test_us_storage_call():
    # Guards against: any quarterly instruction still requiring the removed storage method.
    found = re.findall(r'research_store|discover\(|publish\(|analysis_inputs|candidate_notes|'
                       r'registration|manifest identity|digest|SHA-256|version-1|'
                       r'market-claims|PyYAML|templates/', us_quarterly_text())
    assert not found


def test_us_forecast_vs_actual():
    assert instructs(US / 'references/forward-forecast.md',
                     'against the published actual', 'compare', 'prior')
    assert instructs(US / 'references/forward-forecast.md', 'including a restated one', 'choose')


def test_us_post_release_forecast():
    assert instructs(US / 'references/forward-forecast.md', 'as `reconstructed`', 'label')
    assert 'ineligible for realized' not in ' '.join(us_quarterly_text().split())


def test_us_old_format_prior():
    link = '[earlier research](../../references/research-notes.md#reading-earlier-research)'
    assert instructs(US / 'SKILL.md', link, 'read')
    assert instructs(CONVENTION, 'readable text, including dated subfolders', 'use')


def test_us_old_file_edit():
    assert instructs(US / 'SKILL.md', "the convention's `- Update` note", 'old format', 'add')
    assert instructs(CONVENTION, 'every old file unedited, in place and undeleted', 'leave')


# --- W2-01: the replaced saving method is gone

REPO = FINANCE.parent
REMOVED_MODULES = ('research_store', 'market_research', 'research_markdown', 'industry_notes',
                   'industry_update', 'work_assessment', 'assess_work', 'market_evidence')


def test_storage_scripts_absent():
    # Guards against: the replaced saving code or its note templates shipping again.
    assert not [name for name in REMOVED_MODULES if list(FINANCE.rglob(f'{name}.py'))]
    assert not list((US / 'templates').glob('*'))


def test_shipped_storage_reference():
    # Guards against: a shipped file still requiring or advertising the replaced saving method.
    removed = re.compile('|'.join(REMOVED_MODULES) + r'|finance_schema|finance_role|version-1|'
                         r'industry-research-data|candidate_notes|protected checkpoint|'
                         r'managed (?:equities|research|Obsidian) folder|[(/]templates/')
    shipped = [p for plugin in (FINANCE, REPO / 'obsidian') for p in plugin.rglob('*')
               if p.is_file() and not {'tests', '__pycache__', '.pytest_cache'} & set(p.relative_to(plugin).parts)]
    found = {(p.relative_to(REPO).as_posix(), term)
             for p in [*shipped, REPO / 'README.md', REPO / '.claude-plugin/marketplace.json']
             for term in removed.findall(' '.join(p.read_text(errors='ignore').split()))}
    # Reading old notes needs their marker; nothing else may mention it.
    assert found == {('obsidian-finance/references/research-notes.md', 'finance_schema')}
