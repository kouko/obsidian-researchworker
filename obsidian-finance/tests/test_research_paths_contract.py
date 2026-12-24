import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = {
    'obsidian': ['obsidian-research', 'obsidian-research-project', 'obsidian-knowledge', 'obsidian-tldr', 'knap'],
    'obsidian-finance': ['us-equity-research', 'tw-equity-research', 'industry-research', 'technical-analysis'],
}



def affirmative_instruction(text, literal, verbs):
    # Mask the literal before splitting so dots in packaged paths stay intact.
    for sentence in re.split(r'[.!?](?:\s|$)', text.replace(literal, 'PINNED_LITERAL')):
        if 'PINNED_LITERAL' not in sentence:
            continue
        words = re.findall(r"[a-z]+(?:'[a-z]+)?", sentence.lower())
        if any(word in {'not', 'no', 'never', 'without', 'forbid', 'forbidden',
                        'avoid', "don't", "mustn't", "cannot", "can't"} for word in words):
            continue
        before = sentence.split('PINNED_LITERAL', 1)[0].lower()
        if all(re.search(r'\b' + verb + r'\b', before) for verb in verbs):
            return True
    return False


def test_packaged_contract_parity_and_runtime_links():
    for shipped, original in (
            ('research-paths.md', 'obsidian/references/research-paths.md'),
            ('research-note-rules.md', 'obsidian/references/research-note-rules.md'),
            ('sentence-clarity.md', 'obsidian/skills/obsidian-markdown/references/sentence-clarity.md')):
        assert (ROOT / 'obsidian-finance/references' / shipped).read_bytes() == (ROOT / original).read_bytes(), shipped
    for plugin, skills in RESEARCH.items():
        for skill in skills:
            entry = ROOT / plugin / 'skills' / skill / 'SKILL.md'
            assert affirmative_instruction(entry.read_text(),
                '[research-paths](../../references/research-paths.md)', ('load', 'follow'))
            assert (entry.parent / '../../references/research-paths.md').resolve().is_file()


def test_note_rules_stated_once():
    # Guards against: ordinary research notes losing a moved rule, a second copy
    # drifting from the shared one, or a link that opens from only one plugin.
    rules = (ROOT / 'obsidian/references/research-note-rules.md').read_text()
    research = (ROOT / 'obsidian/skills/obsidian-research/SKILL.md').read_text()
    assert affirmative_instruction(
        research, '[research-note-rules](../../references/research-note-rules.md)', ('load', 'follow'))
    for rule in ('written register of an analytical report', 'native `> [!summary]` callout',
                 '`[[#<exact heading text>|<label>]]`', 'Every non-obvious claim cites a numbered source `[n]`',
                 '`1. Title — publisher — URL — language — accessed YYYY-MM-DD`', 'time sensitivity',
                 'define terms on first use', 'every link target matches a heading character for character'):
        assert ' '.join(rules.split()).count(rule) == 1, rule
        assert rule.lower() not in research.lower(), rule
    # The research skill repeats these words to say what they cover there.
    assert 'what was not found' in rules
    assert '](' not in rules


# Guards against: the industry skill hiding pending companies in machine data,
# finding companies through storage code, or losing its package entry points.
INDUSTRY = ROOT / 'obsidian-finance/skills/industry-research/SKILL.md'
FOLLOW_UP = '`Company quarter: <name> (<market>/<ticker>)`'


def test_industry_visible_checklist():
    text = ' '.join(INDUSTRY.read_text().split())
    assert affirmative_instruction(
        text, '[research-notes](../../references/research-notes.md)', ('load', 'follow'))
    assert affirmative_instruction(text, FOLLOW_UP, ('record', 'open items'))
    assert affirmative_instruction(
        text, '`Not expanded: <name> (<market>/<ticker>)`', ('add', 'open items'))
    assert affirmative_instruction(text, '`Company quarter:` items', ('continue', 'read', 'open items'))
    # Guards against: a record-only request starting research, a Taiwan company
    # going to the U.S. skill, or an unsupported market blocking the recap.
    assert affirmative_instruction(text, 'and start nothing', ('only to record companies', 'save'))
    assert affirmative_instruction(text, '[tw-equity-research](../tw-equity-research/SKILL.md) for `tw`', ('run',))
    assert affirmative_instruction(text, 'write the recap without waiting for it', ('another market', 'keep'))


def test_industry_json_record():
    shipped = ' '.join(path.read_text() for path in INDUSTRY.parent.rglob('*.md')).lower()
    for retired in ('market_research', 'research_store', 'json', 'record.md', 'claim id',
                    '`pending`', '`record`', 'next revision', 'recover vault'):
        assert retired not in shipped, retired


def test_industry_company_lookup_is_written():
    text = ' '.join(INDUSTRY.read_text().split())
    assert affirmative_instruction(text, 'company lookup in research-paths', ('locate',))
    assert 'investing/assets/equities/<asset-id>/cycles/' not in text


def test_company_done_either_location():
    # Guards against: a company saved in either layout, or settled by an update
    # note, being researched again.
    text = ' '.join(INDUSTRY.read_text().split())
    rule = "counts as saved under the convention's [finding rules](../../references/research-notes.md#finding-saved-quarters)"
    assert affirmative_instruction(text, rule, ('company is done only when', 'quarter'))
    assert affirmative_instruction(text, "earlier-layout quarter in the company's `cycles/<YYYYQq>/`", ('includes',))
    assert affirmative_instruction(text, 'settled by an `- Update` note', ('includes',))


def test_industry_entry_points():
    assert '\nname: industry-research\n' in INDUSTRY.read_text()
    package = ROOT / 'obsidian-finance'
    for host in ('codex', 'claude'):
        metadata = json.loads((package / f'.{host}-plugin/plugin.json').read_text())
        assert 'quarterly market research' in metadata['description'].lower()
    issuer = package / 'skills/us-equity-research/references/industry-and-competition.md'
    assert 'industry-research' in issuer.read_text()


def test_company_lookup_is_written_and_ordered():
    # Guards against: the lookup depending on storage code, skipping legacy
    # studies, or writing when two folders claim one company.
    text = ' '.join((ROOT / 'obsidian-finance/references/research-paths.md').read_text().split())
    assert 'research_store' not in text and 'resolver' not in text
    listing = 'the listing-market path first'
    legacy = 'then the legacy `investing/assets/equities/<asset-id>/` folders'
    assert affirmative_instruction(text, listing, ('check',))
    assert affirmative_instruction(text, legacy, ('check',))
    assert text.index(listing) < text.index(legacy)
    assert affirmative_instruction(text, 'legacy study in place', ('continue',))
    assert affirmative_instruction(text, 'report the conflicting paths', ('stop',))


def test_affirmative_instruction_examples():
    link = '[research-paths](../../references/research-paths.md)'
    assert affirmative_instruction(f'Load and follow {link}.', link, ('load', 'follow'))
    assert not affirmative_instruction(f'Do not load and follow {link}.', link, ('load', 'follow'))
    assert not affirmative_instruction(f'{link} exists.', link, ('load', 'follow'))
    assert affirmative_instruction(f'Record each company as {FOLLOW_UP}.', FOLLOW_UP, ('record',))
    assert not affirmative_instruction(f'Never record {FOLLOW_UP}.', FOLLOW_UP, ('record',))
    assert not affirmative_instruction(f'Record {FOLLOW_UP} only if not forbidden.', FOLLOW_UP, ('record',))


def test_topic_axis_taxonomy_in_packaged_copies():
    for copy in ('obsidian-finance/references/research-paths.md',
                 'obsidian/references/research-paths.md'):
        text = ' '.join((ROOT / copy).read_text().split())
        assert '## Topic research notes' in text
        assert 'Finance-related user-triggered event and topic studies live under `investing/research/`' in text
        assert 'flat single note `<YYYYMMDD>-<topic>`, where `YYYYMMDD` is the event date' in text
        assert 'same-level `data/` subfolder beside that topic\'s notes' in text
        assert 'only when it has three or more notes' in text
        assert 'grows into a topic folder named for the topic, without the date prefix' in text
        assert 'keep their existing structures' in text
        assert 'nothing existing is migrated' in text


def test_topic_axis_no_migration_stays_in_both_copies():
    for copy in ('obsidian-finance/references/research-paths.md',
                 'obsidian/references/research-paths.md'):
        text = (ROOT / copy).read_text()
        assert 'nothing existing is migrated' in text
        assert 'migrate existing notes' not in text
