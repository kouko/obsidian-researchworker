from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = {
    'obsidian': ['obsidian-research', 'obsidian-research-project', 'obsidian-knowledge', 'obsidian-tldr', 'knap'],
    'obsidian-finance': ['us-equity-research', 'tw-equity-research', 'industry-research', 'technical-analysis'],
}


def test_packaged_contract_parity_and_runtime_links():
    canonical = ROOT / 'obsidian-finance/references/research-paths.md'
    assert canonical.read_bytes() == (ROOT / 'obsidian/references/research-paths.md').read_bytes()
    for plugin, skills in RESEARCH.items():
        for skill in skills:
            entry = ROOT / plugin / 'skills' / skill / 'SKILL.md'
            assert '[research-paths](../../references/research-paths.md)' in entry.read_text()
            assert (entry.parent / '../../references/research-paths.md').resolve().is_file()


def test_industry_company_continuation_uses_resolver():
    text = (ROOT / 'obsidian-finance/skills/industry-research/SKILL.md').read_text()
    assert 'resolve_asset_path' in text
    assert 'investing/assets/equities/<asset-id>/cycles/' not in text
