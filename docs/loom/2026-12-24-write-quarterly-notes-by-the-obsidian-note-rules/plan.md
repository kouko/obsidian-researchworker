# Write quarterly notes by the Obsidian note rules — plan
intent: 2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules@2d6705b
spec: docs/loom/2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules/spec.md@6aa51b2
charter: 1.1

## Task DAG

**W0-01 Share the note rules between both plugins**  after: none  acceptance: 9
- Files: `obsidian/references/research-note-rules.md`, `obsidian-finance/references/research-note-rules.md`, `obsidian-finance/references/sentence-clarity.md`, `obsidian/skills/obsidian-research/SKILL.md` (entry), `obsidian-finance/tests/test_research_paths_contract.py`
- Test: A9 positive: copies-identical; negative: one-copy-changed.
- Risk: agent-decided: REQ-9; move the Step 5 format wording without changing ordinary research notes. Extends the existing copy comparison. The rules file must read correctly from either plugin.

**W1-01 Give the quarter note the shared form**  after: W0-01  acceptance: 1, 2, 3, 4, 6
- Files: `obsidian-finance/references/research-notes.md` (entry), `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A1 positive: box-then-contents; negative: contents-missing. A2 positive: number-with-locator; negative: inline-link. A3 positive: entry-fields; negative: date-missing. A4 positive: method-section; negative: method-missing. A6 positive: finance-sections-kept; negative: section-dropped.
- Risk: agent-decided: REQ-1 to REQ-4, REQ-6; widens the skeleton tests, preserves every other rule. Sources rows named under size limit, saving and evidence details change with the list.

**W1-02 Continue notes and align the three skills**  after: W1-01  acceptance: 5, 7, 8, 10
- Files: `obsidian-finance/references/{research-notes,report-writing,search-scope}.md`, `obsidian-finance/skills/us-equity-research/**`, `obsidian-finance/skills/tw-equity-research/**`, `obsidian-finance/skills/industry-research/SKILL.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A5 positive: prose-rules-followed; negative: prose-rules-unlinked. A7 positive: append-number; negative: renumber. A8 positive: finance-links-resolve; negative: outside-plugin-link. A10 positive: old-form-kept; negative: old-note-converted.
- Risk: agent-decided: REQ-5, REQ-7, REQ-8, REQ-10; every "source link beside the claim" instruction for quarter notes becomes a citation. The memo workflow and standalone technical report keep theirs.

**W2-01 Release obsidian-finance 3.3.0 and obsidian 5.3.1 (main has 5.3.0)**  after: W1-02  acceptance: 8
- Files: `**/plugin.json`, `{obsidian,obsidian-finance}/package.json`, `.claude-plugin/marketplace.json`, `{README,ROADMAP}.md`, `docs/migration.md`, `obsidian/{README*,CHANGELOG}.md`, `obsidian-finance/README.md`, `obsidian/tests/test_vault_search.py`
- Test: A8 positive: version-consistent; negative: stale-version.
- Risk: agent-decided: minor for finance, patch for obsidian because its notes do not change. Updates existing version assertions. Earlier migration paragraphs stay as history.

**W2-02 Enforce pre-delivery quality checks and flexible staging**  after: W2-01  acceptance: 11, 12
- Files: `obsidian-finance/references/report-writing.md`, `obsidian-finance/references/research-notes.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A11 positive: version-timing-filing-forecast-checks; negative: check-missing. A12 positive: staged-without-mandatory-drafts; negative: mandatory-per-section-save.
- Risk: agent-decided: REQ-11, REQ-12; adds targeted reader checks from multi-company research without mandating per-section saves or extra agents.

## Simplicity check
- Leave `test_obsidian_markdown_sentence_clarity.py` untouched and compare both copies in `test_research_paths_contract.py` — taken
- Merge W1-02 into W1-01 — declined: nine Acceptance pairs exceed the Test field cap; one implementer does both in turn

## Questions asked
① — what — 照這個範圍做嗎（季度筆記預設遵守原本的 Obsidian 筆記規則）？→ 回答：好
① — what — 以上需求正確嗎（10 項完成標準，含自動推送並開 PR 的授權；合併另行決定）？→ 回答：是
② — behaviour — 新筆記照這個樣子寫，對嗎？→ 回答：對，照這個樣子寫
② — behaviour — 更新後的 REQ-11（版本／時序、高頻財報必查項、7 欄預測表）與 REQ-12（彈性分段）行為符合嗎？→ 回答：ＯＫ

## Risks
1. Text tests cannot show that an agent follows the form; acceptance needs real notes written by fresh sessions, including a finance-only install and an update.
2. Shortening `obsidian-research` could change ordinary research notes; acceptance compares a new research note's form with the unchanged example.

user-decided — second-vendor selection-confirmed: codex

user-decided — keep the fresh reader check at about twice the writing cost and accept Acceptance 5 as partly met; the measured limits are disclosed in the PR (2026-12-24)
