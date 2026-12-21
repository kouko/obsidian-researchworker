"""Equity memo workflow merged into us-equity-research (change
2026-12-20-move-investing-toolkit-into-obsidian-finance, REQ-3, REQ-6).

us-equity-research keeps its quarterly flow and gains the moved one-off
equity memo workflow as a bundled reference delegating to the packaged
sibling investing-team skill.
"""

# Guards against: the memo workflow or its references/script is missing from
# us-equity-research, still delegates to domain-teams:investing-team, drops
# the missing-evidence rule or the docs-team skip note, or the existing
# quarterly flow and note layout are altered.

import json
import os
import subprocess
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1] / "skills/us-equity-research"
SKILL_MD = SKILL / "SKILL.md"
WORKFLOW = SKILL / "references/equity-memo-workflow.md"
INVENTORY_SCRIPT = SKILL / "scripts/pack_inventory.py"

MEMO_TRIGGER = (
    "Also runs a one-off equity investment memo (DCF, macro regime, comps, xval) "
    "delegating to the packaged investing-team protocol and gates. "
    "美股一次性投資備忘錄・投資メモ。"
)
MEMO_SECTION = "## 6. One-off equity memo"

COPIED_REFERENCES = (
    "claude-code-tools.md",
    "codex-tools.md",
    "phase4-seed-contract.md",
    "schema-phase4-input-bundle.json",
    "vault-frontmatter.md",
)

PHASE_HEADINGS = (
    "### Phase 0 — Recall Prior Verdicts",
    "### Phase 1 — Data Fetch",
    "### Phase 2 — Macro Regime",
    "### Phase 2.5 — Peer Discovery + Comps Multiples",
    "### Phase 2.6 — xval Cross-Validation (US tickers only)",
    "### Phase 3 — Analysis",
    "### Phase 3.5 — Quarterly Operational-KPI Feed (US tickers only)",
    "### Phase 4 — Delegate to `investing-team`",
    "### Phase 5a — Format (optional, `domain-teams:docs-team`)",
    "### Phase 5b — Obsidian vault delivery (optional, `obsidian:obsidian-markdown`)",
)

EXISTING_REFERENCES = (
    "earnings-call-sources.md",
    "financial-analysis.md",
    "forward-forecast.md",
    "industry-and-competition.md",
    "operating-analysis.md",
    "research-method.md",
    "sec-acquisition.md",
    "synthesis.md",
    "technical-analysis.md",
    "valuation-and-risk.md",
)

EXISTING_TEMPLATES = (
    "asset-entry.md",
    "financial-analysis.md",
    "forward-forecast.md",
    "industry-and-competition.md",
    "method-registration.md",
    "operating-analysis.md",
    "quarter-navigation.md",
    "research-overview.md",
    "review.md",
    "source-registration.md",
    "synthesis.md",
    "technical-analysis.md",
    "valuation-and-risk.md",
)


def _text(path):
    return path.read_text(encoding="utf-8")


def _memo_section_text():
    text = _text(SKILL_MD)
    assert MEMO_SECTION in text, "SKILL.md lacks the one-off equity memo section"
    return text.split(MEMO_SECTION, 1)[1]


def test_memo_completes_without_domain_teams(tmp_path):
    """The merged SKILL.md exposes the memo trigger and section, the workflow
    reference carries every phase and the packaged investing-team delegation,
    no domain-teams:investing-team reference remains under the skill, the seed
    contract points at the merged script path, and pack_inventory.py runs
    offline."""
    skill_text = _text(SKILL_MD)
    assert MEMO_TRIGGER in skill_text
    assert MEMO_SECTION in skill_text

    assert WORKFLOW.is_file(), "references/equity-memo-workflow.md is missing"
    workflow = _text(WORKFLOW)
    for heading in PHASE_HEADINGS:
        assert heading in workflow, f"equity-memo-workflow.md lacks heading: {heading}"
    assert "investing-team" in workflow
    assert "skills/investing-team/" in workflow
    assert "protocols/deep-equity-research-memo.md" in workflow
    assert "MUST — no narration-only completion" in workflow
    assert "## Limitations" in workflow

    stale = []
    for path in sorted(SKILL.rglob("*")):
        if not path.is_file() or "__pycache__" in path.parts:
            continue
        if "domain-teams:investing-team" in path.read_text(encoding="utf-8", errors="ignore"):
            stale.append(path.relative_to(SKILL).as_posix())
    assert not stale, (
        f"domain-teams:investing-team still referenced under us-equity-research: {stale}"
    )

    seed_contract = _text(SKILL / "references/phase4-seed-contract.md")
    assert "skills/us-equity-research/scripts/pack_inventory.py" in seed_contract
    assert "skills/report-equity-memo/scripts/pack_inventory.py" not in seed_contract

    for name in COPIED_REFERENCES:
        assert (SKILL / "references" / name).is_file(), f"copied reference missing: references/{name}"

    assert INVENTORY_SCRIPT.is_file(), "scripts/pack_inventory.py is missing"
    pack = {
        "ticker": "TEST",
        "income_statement": {"revenue": [100.0, 120.0]},
        "_provenance": {"source": "fixture"},
    }
    fixture = tmp_path / "fixture-fetch.json"
    fixture.write_text(json.dumps(pack), encoding="utf-8")
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    result = subprocess.run(
        [sys.executable, str(INVENTORY_SCRIPT), "--input", str(fixture)],
        cwd=tmp_path, env=env, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
    inventory = json.loads(result.stdout)
    assert inventory["sections"] == {
        "ticker": {"present": True, "kind": "scalar"},
        "income_statement": {"present": True, "kind": "dict", "keys": 1},
    }
    assert inventory["_meta"] == {
        "generated_from": "fixture-fetch.json", "tool": "pack_inventory",
    }


def test_missing_evidence_gap_reported():
    """The memo section and workflow reference carry the fail-loud
    no-fabrication rule, and the optional docs-team formatting step is skipped
    with a note when domain-teams is absent."""
    memo_section = _memo_section_text()
    assert "report the gap" in memo_section
    assert "instead of inventing" in memo_section
    assert "docs-team" in memo_section
    assert "skipped with a note" in memo_section

    workflow = _text(WORKFLOW)
    assert "Fail-loud, no fabrication" in workflow
    assert "report the gap" in workflow

    phase5a = workflow.split("### Phase 5a", 1)[1].split("### Phase 5b", 1)[0]
    assert "domain-teams:docs-team" in phase5a
    assert "skip" in phase5a.lower()
    assert "note" in phase5a.lower()


def test_quarterly_research_flow_intact():
    """The existing quarterly sections, helper anchors, 10 references and 13
    templates remain present."""
    text = _text(SKILL_MD)
    for anchor in (
        "## 1. Establish the boundary",
        "## 2. Discover before deciding",
        "## 3. Acquire and execute only the required work",
        "## 4. Save resumable work safely",
        "## 5. Recover and report honestly",
        "research_store.discover",
        "cycles/",
    ):
        assert anchor in text, f"quarterly anchor missing from SKILL.md: {anchor}"
    for name in EXISTING_REFERENCES:
        assert (SKILL / "references" / name).is_file(), f"existing reference missing: {name}"
    templates = sorted(p.name for p in (SKILL / "templates").glob("*.md"))
    assert templates == sorted(EXISTING_TEMPLATES)
    assert len(templates) == 13


def test_existing_note_layout_unchanged():
    """The fixed quarterly note layout stays as written, and the memo folder
    convention appears only in the new memo section, not in sections 1-5."""
    text = _text(SKILL_MD)
    assert "cycles/<YYYYQq>/" in text
    assert "00 Research Overview" in text
    assert "99 Investment Synthesis" in text

    before_memo = text.split(MEMO_SECTION, 1)[0]
    assert "investing/memos/" not in before_memo
    assert "Equity Memo.md" not in before_memo

    memo_section = text.split(MEMO_SECTION, 1)[1]
    assert "investing/memos/" in memo_section
    assert "YYYY-MM-DD {ticker} Equity Memo.md" in memo_section
