# Answer "is it worth investing in" by horizon — plan
intent: 2026-12-23-answer-worth-investing-by-horizon@311561e
spec: docs/loom/2026-12-23-answer-worth-investing-by-horizon/spec.md@c79df75
charter: 1.1

## Task DAG

**W0-01 State the investment judgment once in the shared note rules**  after: none  acceptance: 1, 2, 3, 4, 5
- Files: `obsidian-finance/references/research-notes.md` (entry), `obsidian-finance/references/report-writing.md`, `obsidian-finance/references/report-writing-examples.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A1 positive: fixed; negative: agent-worded. A2 positive: horizons; boundary: own. A3 positive: gap-concludes; boundary: no-price. A4 positive: table; negative: merged. A5 positive: section-horizon; boundary: none.
- Risk: REQ-1 to REQ-5. Widens the contract tests; the partial-status case narrows to industry and limited notes. One sentence defines pending wording elsewhere as covering a figure or finding, never a company horizon conclusion.

**W0-02 State comparison, suitability and limited-request rules**  after: W0-01  acceptance: 6, 7, 8, 9
- Files: `obsidian-finance/references/research-notes.md` (entry), `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A6 positive: compared-by-horizon; boundary: first-judgment. A7 positive: answered-separately; negative: saved-in-note. A8 positive: limited-answer; negative: unlabelled-partial-view. A9 positive: older-judgment-as-written; negative: older-note-rewritten.
- Risk: REQ-6 to REQ-9. Widens the contract tests; existing untouched-note cases stay. Sequential because it extends the same section.

**W1-01 Remove instructions that withhold a horizon conclusion**  after: W0-02  acceptance: 3
- Files: `obsidian-finance/skills/us-equity-research/SKILL.md` (entry), `obsidian-finance/skills/us-equity-research/references/{synthesis,research-method,forward-forecast,valuation-and-risk}.md`, `obsidian-finance/skills/tw-equity-research/SKILL.md` (entry), `obsidian-finance/skills/tw-equity-research/references/{synthesis,analysis-framework}.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A3 positive: gap-still-concludes; negative: defers-decision.
- Risk: Spec "Rules that withhold conclusions today" and "Status". Edit only direct contradictions; keep single-figure and source checks. Memo files stay untouched. Preserves existing synthesis template and Taiwan unfinished-quarter cases.

**W1-02 Clear the leftovers found while doing W1-01**  after: W1-01  acceptance: 3
- Files: `obsidian-finance/skills/us-equity-research/README.md`, `obsidian-finance/skills/us-equity-research/references/industry-and-competition.md`, `obsidian-finance/skills/tw-equity-research/references/valuation-and-risk-template.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A3 positive: gap-still-concludes; negative: defers-decision.
- Risk: Extends the W1-01 cases to three files. Added during Build: the README still says a full note stays partial when a conclusion waits for evidence. Comparison and source checks stay.

**W2-01 Release obsidian-finance 3.2.0**  after: W1-02  acceptance: 1, 3
- Files: `obsidian-finance/**/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `README.md`, `docs/migration.md`, `obsidian-finance/README.md`, `obsidian-finance/tests/test_plugin_metadata.py`, `obsidian/tests/test_vault_search.py`
- Test: A1 positive: version-consistent; negative: stale-version-rejected. A3 positive: version-consistent; negative: stale-version-rejected.
- Risk: Spec "Version". Updates existing version assertions only. The root README sentence saying judgments stay insufficient becomes false and changes. Earlier release paragraphs in `docs/migration.md` stay as written.

## Simplicity check
- State the section-to-horizon rule once in the shared note form instead of per skill — taken
- Define pending wording once and merge the U.S. and Taiwan contradiction removal into one task — taken
- Drop separate README test cases and reuse the existing version assertions — taken

## Questions asked
① — what — 固定主問題、分短中長期回答的方向符合你的想法嗎？→ 回答：ＯＫ
① — what — 確認複述的需求與 9 項完成標準，包括自動推送並開 PR 的授權；合併另行決定？→ 回答：是
② — behaviour — 筆記開頭、四種結論與各種情況的樣子對嗎？→ 回答：我想盡量避免 證據不足 導致給不出結論的情況
② — behaviour — 改成每個期間都給結論並標信心，只有完全找不到股價或沒有任何可用正式財報時才不下結論，對嗎？→ 回答：是

## Risks
1. A leftover sentence elsewhere may still tell the agent to defer; acceptance needs actual U.S. and Taiwan runs, not only text tests.
2. user-decided — conclusions rest more on assumptions, so more will be wrong; each states its assumption, range and confidence.
3. The rules are text an agent follows; no program enforces them.
4. The one-off memo keeps its own Buy/Hold/Sell verdict until it is merged; disclose at acceptance.
