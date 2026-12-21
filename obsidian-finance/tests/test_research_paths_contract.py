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
    canonical = ROOT / 'obsidian-finance/references/research-paths.md'
    assert canonical.read_bytes() == (ROOT / 'obsidian/references/research-paths.md').read_bytes()
    for plugin, skills in RESEARCH.items():
        for skill in skills:
            entry = ROOT / plugin / 'skills' / skill / 'SKILL.md'
            assert affirmative_instruction(entry.read_text(),
                '[research-paths](../../references/research-paths.md)', ('load', 'follow'))
            assert (entry.parent / '../../references/research-paths.md').resolve().is_file()


def test_industry_company_continuation_uses_resolver():
    text = (ROOT / 'obsidian-finance/skills/industry-research/SKILL.md').read_text()
    assert affirmative_instruction(text, 'research_store.resolve_asset_path', ('use',))
    assert 'investing/assets/equities/<asset-id>/cycles/' not in text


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
    resolver = 'research_store.resolve_asset_path'
    assert affirmative_instruction(f'Use `{resolver}(root, asset)` for company locations.', resolver, ('use',))
    assert not affirmative_instruction(f'Never use `{resolver}(root, asset)`.', resolver, ('use',))
    assert not affirmative_instruction(f'Use `{resolver}(root, asset)` only if not forbidden.', resolver, ('use',))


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
