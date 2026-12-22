# Save each research quarter as one note — plan
intent: 2026-12-22-save-each-research-quarter-as-one-note@6385ac8
spec: docs/loom/2026-12-22-save-each-research-quarter-as-one-note/spec.md@44412e0
charter: 1.1

## Task DAG

### Wave 0 — shared convention

**W0-01 One quarter note in the shared convention**  after: none  acceptance: 1, 3, 4, 5, 6, 7, 8
- Files: obsidian-finance/references/research-notes.md (entry), obsidian-finance/references/report-writing.md, obsidian-finance/references/research-paths.md, obsidian/references/research-paths.md, obsidian-finance/tests/test_research_notes_contract.py, obsidian-finance/tests/test_research_paths_contract.py
- Test: A1 positive: quarter_note_skeleton; negative: retired_note_wording_absent. A3 positive: profile_once; negative: retired_note_wording_absent. A4 positive: chinese_units; boundary: per_share_unit. A5 positive: both_locations; negative: unrelated_note. A6 positive: edits_preserved; boundary: marker_remaining. A7 positive: open_items_second; boundary: unrequested_not_partial. A8 positive: update_settles; negative: multi_note_edit.
- Risk: REQ-1, 3 to 8; Risks 1, 2, 3, 5, 6, 7. Source-column, machine-block, vault-content, forecast-selection and copy-parity cases preserved; the two-skeleton and English-filename pins are replaced (agent-decided).

### Wave 1 — skills use it

**W1-01 U.S. quarterly skill**  after: W0-01  acceptance: 1, 3
- Files: obsidian-finance/skills/us-equity-research/SKILL.md (entry), obsidian-finance/skills/us-equity-research/README.md, obsidian-finance/skills/us-equity-research/references/*.md including sec-acquisition.md, obsidian-finance/tests/test_us_equity_memo_merge.py, obsidian-finance/tests/test_multi_quarter_order.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A1 positive: us_single_note; negative: retired_note_wording_absent. A3 positive: us_shared_sources; negative: retired_note_wording_absent. Adds U.S. paths.
- Risk: REQ-1/3; Risk 7. Memo files untouched. The role-filename pins in the memo-merge test are replaced; quarter-order cases preserved.

**W1-02 Taiwan quarterly skill**  after: W0-01  acceptance: 2
- Files: obsidian-finance/skills/tw-equity-research/SKILL.md (entry), obsidian-finance/skills/tw-equity-research/references/*.md including financial-analysis.md, obsidian-finance/tests/test_tw_equity_workflow.py, obsidian-finance/tests/test_tw_skill_revision_adversarial.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A2 positive: tw_single_note; negative: retired_note_wording_absent (Taiwan paths).
- Risk: REQ-2; Risk 7. Acquisition, correction-in-body and completion-gate cases preserved; role numbers leave headings and cross-references.

**W1-03 Industry skill**  after: W0-01  acceptance: 2
- Files: obsidian-finance/skills/industry-research/SKILL.md (entry), obsidian-finance/tests/test_expansion_limit_pin.py, obsidian-finance/tests/test_research_paths_contract.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A2 positive: industry_company_sections, company_done_either_location; boundary: company_question_before_marker_removed.
- Risk: REQ-2; Risks 4, 5. Expansion-limit coverage preserved with the quarter note's Open items; the "contains an overview note" pin becomes the new company-done rule.

### Wave 2 — release records

**W2-01 Versions, guides and roadmap**  after: W1-01, W1-02, W1-03  acceptance: 1
- Files: both plugins' version records, .claude-plugin/marketplace.json, obsidian/CHANGELOG.md, README.md, obsidian-finance/README.md, docs/migration.md, ROADMAP.md, version pins in both plugins' tests
- Test: A1 positive: versions_agree; negative: stale_version_mention.
- Risk: Finance 3.0.0 and obsidian patch bump per AGENTS.md rule 6. Migration guide says 2.0.0 cannot find 3.0.0 quarters. ROADMAP marks 4a merged. Existing version tests are reused.

### Wave 3 — actual use

**W3-01 Run the shipped skills in isolated vaults**  after: W2-01  acceptance: 2, 4, 5, 6, 8, 9
- Files: docs/loom/2026-12-22-save-each-research-quarter-as-one-note/evidence/quarter-runs.md
- Test: A2 positive: tw_and_industry_runs; negative: extra_note_found. A4 positive: converted_amounts; negative: banned_unit_found. A5 positive: q3_from_q2_note; boundary: missing_actual_open. A9 positive: nvidia_two_quarters; negative: repeated_profile_found. A6 positive: manual_edit_kept; boundary: interrupted_resume. A8 positive: multi_note_prior; negative: old_hash_changed.
- Risk: One NVIDIA chain in a trial-vault copy: 2026Q2 from multi-note 2026Q1, interrupted, resumed and edited; then 2026Q3 in a new conversation. Taiwan and industry use narrow questions. Real vault never written.

### Wave 4 — keep the regression

**W4-01 Move the Taiwan unfinished-quarter probe into the package suite**  after: W3-01  acceptance: 5, 7
- Files: docs/loom/2026-12-22-save-each-research-quarter-as-one-note/evidence/probes/test_tw_unfinished_rule.py, obsidian-finance/tests/test_tw_unfinished_rule.py
- Test: A5 positive: test_tw_skill_interrupted_earlier_layout_is_unfinished; negative: test_defers_synthetic_sentences_classified. A7 positive: test_tw_skill_interrupted_earlier_layout_is_unfinished; negative: marker_only_exception_fails.
- Risk: The adversary's probe failed on the shipped text and passes since 3a52e91. Only its repository-root path changes with the move.

## Simplicity check
- Merge the two convention tasks — taken
- One NVIDIA chain instead of a separate multi-note run — taken
- One parametrized retired-wording test instead of five — taken
- Merge the two unit rules and drop the file-list risk — taken

## Questions asked
① — what — 你想採用哪一種：1 份、3 份，還是維持 8 份？→ 幫我改成一份吧
① — what — 這是你要的嗎？（完整需求複述，含產業研究的個別公司觀察寫進同一份、金額用億或兆、自動推送並開 PR 的授權）→ 是
② — behaviour — 這樣對嗎？（檔案、筆記順序與各種情況的複述）→ 如果改成每季每個公司一個檔案的話 還有需要 YYYYQq 這層資料夾嗎
② — behaviour — 要照這個位置改嗎？（筆記直接放公司或產業資料夾，資料檔放 data/季度/，並一起確認筆記順序和各種情況）→ 是，照這個位置改

## Risks
<!-- Items 1-7 close the spec review findings; all agent-decided. -->
1. Link and embed local files as `[[data/<YYYYQq>/<file>]]`: Obsidian resolves a shared bare filename to one copy. Files in an earlier-layout quarter use their vault path; an update note's files go in that quarter's own `data/`.
2. Creating a note, or updating more than one section, first sets `partial` and adds `- [ ] Update in progress: <sections still to do>`; shorten it as sections are saved, remove it last.
3. A file counts as a saved quarter only when its properties show `type: research` and matching `quarter` and `ticker` or `market`; old-format notes are identified by folder and visible text instead.
4. Industry: record `Expansion limit:` at creation; keep the company question in the marker until answered; record `Company quarter:` items before removing the marker; start company studies afterwards.
5. An update note without a marker settles its multi-note quarter for every check; with one, resume it whatever its date. It overrides only the rows, items and conclusions it restates.
6. Convert exactly, compute differences from unrounded values, round only for display. Paraphrase and convert Chinese quotations containing 十億 or 百萬; keep other-language quotations verbatim.
7. `##` is reserved for the fixed sections; synthesis, valuation and other template headings move down one level.
8. Wave 1 tasks share one test file; commits are serialized to avoid lost edits.
9. Live SEC or web access may fail during W3-01; retry automatically, then report the missing source instead of inventing data.
