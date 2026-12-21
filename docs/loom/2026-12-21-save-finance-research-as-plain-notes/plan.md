# Save finance research as plain notes — plan
intent: 2026-12-21-save-finance-research-as-plain-notes@1f59be1
spec: docs/loom/2026-12-21-save-finance-research-as-plain-notes/spec.md@3c2f798
charter: 1.1

## Task DAG

### Wave 0 — shared convention

**W0-01 Shared note convention and path contract**  after: none  acceptance: 1, 4, 5
- Files: obsidian-finance/references/research-notes.md (entry), obsidian-finance/references/research-paths.md, obsidian/references/research-paths.md, obsidian-finance/tests/test_research_paths_contract.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A1 positive: skeleton_plain; negative: skeleton_machine_block. A4 positive: edits_preserved; boundary: unclear_forecast_open. A5 positive: source_columns_present; negative: post_cutoff_excluded.
- Risk: REQ-1/4/5. Holds the one note skeleton and forecast table. `test_research_paths_contract.py` parity and topic cases preserved; company-folder lookup asserted only in the path contract; industry resolver assertion stays until W1-03.

### Wave 1 — skills use it

**W1-01 U.S. quarterly skill**  after: W0-01  acceptance: 1, 3, 6
- Files: obsidian-finance/skills/us-equity-research/SKILL.md (entry), obsidian-finance/skills/us-equity-research/README.md, obsidian-finance/skills/us-equity-research/references/*.md, obsidian-finance/tests/test_multi_quarter_order.py, obsidian-finance/tests/test_peer_source_issuer.py, obsidian-finance/tests/test_us_equity_memo_merge.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A1 positive: us_links_convention; negative: us_storage_call. A3 positive: us_forecast_vs_actual; negative: us_post_release_forecast. A6 positive: us_old_format_prior; negative: us_old_file_edit.
- Risk: REQ-1/3/6. Quarter-order and memo cases preserved; peer-issuer test and 13-template pin removed with what they check. Synthesis table columns move into its reference. Dated forecast rows replace hash scoring (agent-decided).

**W1-02 Taiwan quarterly skill**  after: W0-01  acceptance: 2
- Files: obsidian-finance/skills/tw-equity-research/SKILL.md (entry), obsidian-finance/skills/tw-equity-research/references/{analysis-framework,synthesis}.md, obsidian-finance/tests/test_tw_equity_workflow.py, obsidian-finance/tests/test_tw_skill_revision_adversarial.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A2 positive: tw_links_convention; negative: tw_storage_call.
- Risk: REQ-2. Preserves correction-in-body, quarter-order and acquisition cases; claims that saving keeps an older copy are removed because that guarantee was given up.

**W1-03 Industry skill**  after: W0-01  acceptance: 2
- Files: obsidian-finance/skills/industry-research/SKILL.md (entry), obsidian-finance/skills/industry-research/references/record.md, obsidian-finance/tests/test_expansion_limit_pin.py, obsidian-finance/tests/test_research_paths_contract.py, obsidian-finance/tests/test_research_notes_contract.py
- Test: A2 positive: industry_visible_checklist; negative: industry_json_record.
- Risk: REQ-2. `record.md` deleted; share, monthly-sum and citation rules become readable tables. Expansion-limit coverage preserved against the overview checklist; the industry entry-point case moves to the notes contract test.

**W1-04 Technical analysis saves note plus SVG by default**  after: W0-01  acceptance: 2
- Files: obsidian-finance/skills/technical-analysis/scripts/report.py (entry), obsidian-finance/skills/technical-analysis/SKILL.md, obsidian-finance/tests/test_technical_report.py
- Test: A2 positive: default_note_and_svg; negative: save_without_prepared_note_rejected.
- Risk: REQ-2. Existing collision, link and chart cases preserved; `--keep-snapshot` replaces `--omit-snapshot`. The prepared note becomes required, so the rendered-note fallback is deleted (agent-decided).

### Wave 2 — removal release

**W2-01 Delete storage code, templates and claims, then version**  after: W1-01, W1-02, W1-03, W1-04  acceptance: 8
- Files: obsidian-finance/scripts/*.py, obsidian-finance/skills/us-equity-research/templates/*.md, obsidian-finance/README.md and references/report-writing.md, replaced-code tests named in Risks 4, obsidian-finance/tests/test_plugin_metadata.py, obsidian/tests/test_vault_search.py, version records and stale descriptions in both plugins and root marketplace.json, README.md and docs/migration.md and ROADMAP.md
- Test: A8 positive: storage_scripts_absent, versions_agree; negative: shipped_storage_reference, stale_version_mention.
- Risk: REQ-8. Narrows coverage only for deleted code. Finance 2.0.0 and obsidian patch bump per AGENTS.md rule 6; reuse both existing version tests.

### Wave 3 — actual use

**W3-01 Two-quarter NVIDIA run and old-format continuation**  after: W2-01  acceptance: 3, 4, 5, 6, 7
- Files: docs/loom/2026-12-21-save-finance-research-as-plain-notes/evidence/nvidia-two-quarter-run.md
- Test: A3 positive: q1_from_q4_notes; boundary: missing_actual_open. A4 positive: manual_edit_kept; boundary: unclear_forecast_reported. A5 positive: source_trace; negative: late_source_absent. A6 positive: old_q4_continued; negative: old_hash_changed. A7 positive: isolated_two_quarters; negative: machine_files_found.
- Risk: REQ-3 to REQ-7. Fresh agents run the shipped skill in scratch vaults; a copied old quarter is hashed before and after. The real vault is never written.

## Simplicity check
- Delete all 13 U.S. templates and keep one shared note skeleton — taken
- Merge the removal and version tasks into one — taken
- Drop the rendered-note fallback in technical saving — taken

## Questions asked
① — what — 季度研究和投資備忘錄要合成一套（A）還是保留兩套（B）？→ A
① — consequence — 三項保證（同時更新保護、自動檢查原始檔、自動保存舊版）都可以放棄嗎？→ 可以，三項都放棄
① — what — 這是你要的嗎？（完整需求複述，含自動推送並開 PR 的授權）→ 這次預計會修改哪些 skill ?
① — what — 範圍沒問題的話，回答「是」，我就開始寫規格。→ 是，開始寫規格
② — behaviour — 這樣對嗎？（檔案、筆記與各種情況的複述，含三項影響）→ 一份筆記和一張圖 <-這個圖是？ 我想盡量避免使用點陣圖檔
② — behaviour — 加上這一點後，整份規格可以確認了嗎？→ 是，開始規格審查和後續修改
② — behaviour — 這 4 處可以嗎？（產業首頁不再建立、事後重建標示、較早截止日唯讀、可存自行轉錄的逐字稿）→ 是

## Risks
1. Risk: skill text can pass wording tests while an agent still writes extra files; W3-01 runs the shipped skill and lists every resulting file.
2. Live SEC or web access may fail during W3-01; retry automatically, then report the missing source instead of substituting invented data.
3. Parallel Wave 1 tasks share one test file; each appends its own cases, and commits are serialized to avoid lost edits.
4. W2-01 deletes only these tests: `test_research_{store,continuation,publication,markdown_templates}.py`, `test_market_{research,evidence,research_workflow}.py`, `test_industry_{notes,update}.py`, `test_{assess_work,work_assessment,projection_type,fiscal_provenance,future_history_validation,tw_overview_gaps_shape}.py`, `fixtures/make_skill_fixture.py`.
5. Forecast selection: prefer the last row written before the actual was published; use a reconstructed row only when none exists. `- Update` notes never make a quarter unfinished (agent-decided, closes spec review notes).
6. 2026-12-21: the obsidian patch bump became 5.2.3 instead of 5.2.2, because main released 5.2.2 first (PR #53).
