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


def test_affirmative_instruction_examples():
    link = '[research-paths](../../references/research-paths.md)'
    assert affirmative_instruction(f'Load and follow {link}.', link, ('load', 'follow'))
    assert not affirmative_instruction(f'Do not load and follow {link}.', link, ('load', 'follow'))
    assert not affirmative_instruction(f'{link} exists.', link, ('load', 'follow'))
    resolver = 'research_store.resolve_asset_path'
    assert affirmative_instruction(f'Use `{resolver}(root, asset)` for company locations.', resolver, ('use',))
    assert not affirmative_instruction(f'Never use `{resolver}(root, asset)`.', resolver, ('use',))
    assert not affirmative_instruction(f'Use `{resolver}(root, asset)` only if not forbidden.', resolver, ('use',))
