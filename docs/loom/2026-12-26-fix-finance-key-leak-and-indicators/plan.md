# Fix the finance key leak and technical indicators — plan
intent: 2026-12-26-fix-finance-key-leak-and-indicators@d968950
spec: docs/loom/2026-12-26-fix-finance-key-leak-and-indicators/spec.md@cf99794
charter: 1.1

## Task DAG

### Wave 0 — independent fixes

**W0-01 Remove the API key from Japanese filing errors**  after: none  acceptance: 1
- Files: obsidian-finance/skills/data-markets/scripts/edinet_client.py, obsidian-finance/tests/data/test_edinet_key_redaction.py, obsidian-finance/tests/data/moved_content_manifest.json
- Test: A1 positive: test_http_error_names_status_without_key; negative: test_failed_scan_error_body_rate_limit_and_download_report_cause_without_key.
- Risk: Trust boundary; REQ-1. Entry is the edinet_client.py actions. agent-decided: stub `requests`, which CI lacks; record `shipped_sha256` because `test_moved_skills_verbatim.py` pins this file. Coverage is preserved.

**W0-02 Correct indicator formulas and unusable-data handling**  after: none  acceptance: 2, 3, 4
- Files: obsidian-finance/skills/technical-analysis/scripts/ta_client.py, obsidian-finance/skills/technical-analysis/scripts/ta_compute.py, obsidian-finance/skills/technical-analysis/SKILL.md, obsidian-finance/tests/test_technical_analysis_indicators.py
- Test: A2 positive: test_reference_values; boundary: test_minimum_history_values. A3 positive: test_older_gap_keeps_supported_indicators; negative: test_unusable_input_is_unavailable_valid_json. A4 positive: test_reference_values; negative: test_indicator_subset.
- Risk: REQ-2, REQ-3. Entry is the ta_compute.py command. agent-decided: formulas and gap rule stay one task because both rewrite the same functions. `test_technical_analysis_indicators.py` and `test_analysis_technical.py` coverage is widened.

### Wave 1 — release

**W1-01 Release finance 3.3.1**  after: W0-01, W0-02  acceptance: 4
- Files: obsidian-finance/package.json, obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, .claude-plugin/marketplace.json, README.md, obsidian-finance/README.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A4 positive: test_inventory_includes_obsidian_knowledge; negative: test_ta_compute_writes_no_files.
- Risk: REQ-4. agent-decided: reuse the version-sync test with 3.3.1 and previous 3.3.0; W0-02's reference test also pins unchanged Bollinger and moving-average values.

## Simplicity check
- Put the indicator tests in the existing test file instead of a new one — taken

## Questions asked
① — what — 這是你要的嗎？
② — behaviour — 以上是你要看到的結果嗎？
② — behaviour — 以上流程和前一則列出的結果，是你要的嗎？
② — behaviour — 這些新增的結果也是你要的嗎？

## Risks
1. MACD, RSI and ATR numbers change for users; saved notes keep old values. The migration entry says so.
2. A trading day with no row at all stays undetected, as the spec's Boundary states.
3. agent-decided: a zero price counts as an invalid number (REQ-3), because it produced sell signals without a warning.
4. agent-decided: row order is documented, not checked; reversed input still reports the oldest day, visible in `as_of`.
