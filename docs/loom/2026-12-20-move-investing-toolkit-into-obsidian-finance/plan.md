# Move investing-toolkit into obsidian-finance — plan
intent: 2026-12-20-move-investing-toolkit-into-obsidian-finance@314e571
spec: docs/loom/2026-12-20-move-investing-toolkit-into-obsidian-finance/spec.md@c2c5a53
charter: 1.1

## Task DAG
### Wave 1 — Land the moved content verbatim
**W1-01 Move standalone skills, report skills, investing-team and data-fetcher agent verbatim** after: none acceptance: 5, 7
- Files: `obsidian-finance/skills/` (13 moved directories: data-markets; analysis-comps; analysis-dcf; analysis-kpi; analysis-macro-regime; analysis-portfolio; analysis-screener; analysis-xval; report-kpi-tearsheet; report-portfolio-review; report-screener-list; report-stock-snapshot; investing-team), `obsidian-finance/agents/data-fetcher.md`
- Test: A5 positive: standalone-skills-land-verbatim; boundary: internal-paths-intact. A5 positive: report-skills-land-verbatim; boundary: agent-reference-resolves. A7 positive: source-pin-hash-matches; boundary: source-content-unmodified.
- Risk: agent-decided — REQ-5, REQ-7: verbatim copy from pinned sources monkey-skills 02b7581 (investing-toolkit) and domain-teams investing-team; ${CLAUDE_PLUGIN_ROOT}/${CLAUDE_SKILL_DIR} paths keep resolving; source trees untouched, hash-verified.

**W1-02 Move investing docs and record provenance** after: none acceptance: 5
- Files: `obsidian-finance/docs/`, `obsidian-finance/PROVENANCE.md`
- Test: A5 positive: docs-relative-links-resolve; boundary: historical-citations-verbatim.
- Risk: agent-decided — REQ-5: the docs move makes ../../docs/ links resolve inside obsidian-finance; PROVENANCE.md records monkey-skills 02b7581, investing-toolkit v2.41.0 and domain-teams investing-team under MIT.

**W1-03 Rewrite the router as using-obsidian-finance** after: none acceptance: 4
- Files: `obsidian-finance/skills/using-obsidian-finance/SKILL.md`
- Test: A4 positive: router-covers-all-18; boundary: no-using-investing-toolkit-shipped.
- Risk: agent-decided — REQ-4: rewritten from the using-investing-toolkit body; routes all 18 skills including the four existing ones; keeps the layer table, updates v2.0.0 mentions and ADR links to moved docs.

**W1-04 Bump version and outward descriptions** after: W1-01, W1-03 acceptance: 8
- Files: `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `README.md`, `obsidian-finance/README.md`, `docs/migration.md`, `obsidian/tests/test_vault_search.py`
- Test: A8 positive: version-consistent-all-locations; boundary: pinned-description-phrases-kept.
- Risk: agent-decided — REQ-8: 1.3.2→1.4.0 everywhere versions are recorded; descriptions keep test-pinned phrases and add "18 "; updates the obsidian/tests/test_vault_search.py:565 pin.

### Wave 2 — Merge overlapping skills and rewrite references
**W2-01 Merge indicator computation into technical-analysis** after: none acceptance: 2, 6
- Files: `obsidian-finance/skills/technical-analysis/`, `obsidian-finance/tests/test_technical_analysis_indicators.py`
- Test: A2 positive: ta-compute-indicators-offline; boundary: insufficient-rows-named-unavailable. A6 positive: existing-outlook-flow-intact; boundary: vault-notes-and-settings-untouched.
- Risk: agent-decided — REQ-2: single packaged copy replaces canonical-home/MD5 notes; ta_compute.py reads fetch_daily.py bars rows; _provenance.skill renamed technical-analysis — moved tests/analysis/test_analysis_technical.py pin widens at W3-01.

**W2-02 Merge the equity memo workflow into us-equity-research** after: none acceptance: 3, 6
- Files: `obsidian-finance/skills/us-equity-research/`, `obsidian-finance/tests/test_us_equity_memo_merge.py`
- Test: A3 positive: memo-completes-without-domain-teams; boundary: missing-evidence-gap-reported. A6 positive: quarterly-research-flow-intact; boundary: existing-note-layout-unchanged.
- Risk: agent-decided — REQ-3, REQ-6: memo workflow bundled as a loaded reference; delegation rewritten to packaged investing-team; missing evidence reported, not invented; optional docs-team step skipped with a note; existing quarterly flow preserved.

**W2-03 Rewrite cross-skill references in moved content** after: W1-01, W1-02, W2-01, W2-02 acceptance: 5
- Files: `obsidian-finance/skills/`, `obsidian-finance/docs/`, `obsidian-finance/agents/data-fetcher.md`
- Test: A5 positive: packaged-delegation-names-resolve; boundary: schema-ids-and-citations-verbatim.
- Risk: agent-decided — REQ-5: rewrites only moved skills, investing-team and docs — 41 delegation references across 19 files; $id strings, historical citations, cache/store dirs and dead links stay verbatim; comps_compute.py provenance consumer follows W2-01's rename.

### Wave 3 — Move and adapt the test suite
**W3-01 Move the investing-toolkit test suite and adapt pins** after: W1-04, W2-01, W2-02, W2-03 acceptance: 1, 8
- Files: `obsidian-finance/tests/`, `obsidian-finance/tests/conftest.py`, `obsidian-finance/tests/test_plugin_metadata.py`, `obsidian-finance/tests/test_skill_structure.py`, `obsidian-finance/tests/test_path_conventions.py`, `obsidian-finance/tests/analysis/conftest.py`, `obsidian-finance/tests/analysis/test_analysis_technical.py`, `obsidian-finance/tests/integration/`
- Test: A1 positive: identity-tests-pin-18-inventory; boundary: retired-skill-dirs-absent. A8 positive: package-tests-pass-offline; boundary: network-marked-tests-skipped.
- Risk: agent-decided — REQ-8: same relative layout keeps ROOT parents[1]/parents[2] resolution; adaptation limited to identity, path, provenance and footer pins; network marker keeps live-API tests offline by default.

### Wave 4 — Graduate adversarial probes
**W4-01 Graduate the five adversarial probes into the package suite** after: W3-01 acceptance: 2, 3, 5, 8
- Files: `obsidian-finance/tests/test_ta_compute_short_history_unavailable.py`, `obsidian-finance/tests/test_conftest_network_optin_selected.py`, `obsidian-finance/tests/test_pack_inventory_invalid_utf8_exits_usage.py`, `obsidian-finance/tests/test_pack_cn_methodology_path_resolves.py`, `obsidian-finance/tests/test_investing_team_without_domain_teams_ships_gate_agents.py`, `docs/loom/2026-12-20-move-investing-toolkit-into-obsidian-finance/evidence/probes/`
- Test: A2 positive: test_ta_compute_short_history_names_macd_atr_unavailable; boundary: short-history-named-unavailable. A3 positive: test_pack_inventory_invalid_utf8_exits_usage; boundary: test_investing_team_without_domain_teams_ships_gate_agents. A5 positive: test_pack_cn_regime_pack_methodology_path_resolves; boundary: methodology-path-resolves-inside-finance. A8 positive: test_conftest_network_optin_selected_runs; boundary: network-optin-default-skips.
- Risk: probes caught defects (fixed 7da484f); move unchanged into package suite per review.probe-graduation, changing only the repo-root path depth. agent-decided.

## Simplicity check
- Merge the two verbatim-move tasks into one — taken
- Flatten the router task's dependency on the move tasks and drop its duplicate A1 pair — taken
- Fold the docs move into the merged move task — declined: PROVENANCE.md authoring is non-copy work; a separate task keeps the provenance record reviewable

## Questions asked
① — what — monkey-skills 的 investing-toolkit 來源要怎麼處理？→ 回答：先保留，之後再移除
① — what — domain-teams 依賴（investing-team）要怎麼處理？→ 回答：investing-team 一起搬進來
① — what — 重疊的 skill 要怎麼處理？→ 回答：現在就合併重疊的
① — what — 這次搬移的目的（可多選）？→ 回答：路由競爭（dogfood 發現）、集中財務功能在一個外掛
① — what — 技術分析合併後用哪個名稱？→ 回答：technical-analysis（現有）
① — what — 美股研究合併後用哪個名稱？→ 回答：us-equity-research（現有）
① — what — 合併後功能保留範圍？→ 回答：兩邊功能都保留
① — what — 路由 skill 要怎麼處理？→ 回答：改名 using-obsidian-finance
① — what — 確認複述的需求與驗收條件（含自動推送並開 Ready PR 的授權；合併另行決定）？→ 回答：是
② — what — 「只輸出 Obsidian 研究筆記、不產生其他檔案」要放進這次變更還是另開 change？→ 回答：另開 change（AskUserQuestion）
② — what — 暫存檔案路徑是否重新考慮／快取機制是否拆掉／是否與現有 skill 現抓慣例整合？→ 回答：搬入時全部維持原樣，整合或拆除之後另開 change（2026-12-20）
② — what — 一次全部搬進來 vs 一個一個搬並同時改寫整合？→ 回答：一次全部搬進來，整合改寫之後一個一個做（agent 建議、使用者同意）
② — behaviour — ② 行為面複述（18-skill 表＋後果一句話版）→ 回答：go

## Risks
1. Coexistence window: identical finance skills live in both plugins until a later change removes the source; the routing competition persists by user decision.
2. obsidian/tests pins the inventory count and version; every task touching skill inventory or descriptions keeps that pin green before committing.
3. Moved-suite adaptation touches only identity, path, provenance and footer pins; wider edits risk dropping behavioral coverage of the 1230 moved tests.
4. The four existing skills' tests must stay green; merges only add content and triggers to the two merged skills.
5. No task writes to user vaults; memo notes land beside existing investing/ subtrees only when the user asks for a memo.
