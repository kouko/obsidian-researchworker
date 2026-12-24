# Offer the single rating only when it is asked for — plan
intent: 2026-12-23-give-single-rating-only-when-asked@953864e
charter: 1.1

## Current State Evidence
- Forward: `obsidian-finance/skills/investing-team/SKILL.md` lines 4 and 54 offer Buy/Hold/Sell verdicts without limits; a host reads that description when choosing a skill.
- Reverse: `obsidian-finance/skills/report-stock-snapshot/SKILL.md` line 143 hands off to `investing-team` with the same unlimited wording.
- Error: the router's line 129 already limits it to explicit requests or uncovered stocks, but a host choosing from descriptions never opens the router.
- Data: `obsidian-finance/tests/data/moved_content_manifest.json` pins `shipped_sha256` for both files, so an edit needs a new hash.
- Boundary: frameworks, protocols, gates and the memo workflow under `obsidian-finance/skills/investing-team/` stay unchanged.

## Task DAG

**W0-01 Limit where the single rating is offered**  after: none  acceptance: 1, 2, 3, 4
- Files: `obsidian-finance/skills/investing-team/SKILL.md` (entry), `obsidian-finance/skills/report-stock-snapshot/SKILL.md` (entry), `obsidian-finance/skills/us-equity-research/SKILL.md`, `obsidian-finance/skills/tw-equity-research/SKILL.md`, `obsidian-finance/tests/data/moved_content_manifest.json`, `obsidian-finance/tests/test_router.py`, `obsidian-finance/tests/test_cross_skill_references.py`
- Test: A1 positive: buy-question-sent-to-company-research; negative: unlimited-rating-offer. A2 positive: explicit-rating-offered; negative: rating-dropped. A3 positive: uncovered-stock-offered; negative: uncovered-dropped. A4 positive: snapshot-names-both; negative: unlimited-handoff.
- Risk: agent-decided: state the whole boundary in the `investing-team` description, reusing the router's wording; a blind choice failed, so company descriptions may change too. Widens `test_router.py`, updates one hand-off assertion in `test_cross_skill_references.py`. Other listed uses stay.

**W1-01 Release obsidian-finance 3.2.1**  after: W0-01  acceptance: 1
- Files: `obsidian-finance/**/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `{README,ROADMAP}.md`, `docs/migration.md`, `obsidian-finance/README.md`, `obsidian-finance/tests/test_plugin_metadata.py`, `obsidian/tests/test_vault_search.py`
- Test: A1 positive: version-consistent; negative: stale-version-rejected.
- Risk: agent-decided: patch bump, wording fix only. Updates existing version assertions. ROADMAP marks 4a-4 merged in PR #57. The 3.2.0 migration paragraph stays as history.

## Simplicity check
- State the boundary once in the `investing-team` description and leave both company descriptions unchanged — declined: tried first, and explicit Chinese rating requests then went to company research on Sonnet
- Merge the release into W0-01 — declined: the combined file list exceeds the task's file cap, and one implementer can do both in turn
- Leave the ROADMAP row for later — declined: it says "in progress" for merged work, and this repo updates that row in the next change

## Questions asked
① — what — 確認複述的需求與 4 項完成標準，包括自動推送並開 PR 的授權；合併另行決定？→ 回答：是

## Risks
1. Skill choice depends on an agent reading descriptions; text tests cannot prove it, so acceptance needs blind choices from descriptions alone.
2. Too narrow a limit could stop explicit ratings or uncovered markets from reaching `investing-team`; acceptance tries both.
