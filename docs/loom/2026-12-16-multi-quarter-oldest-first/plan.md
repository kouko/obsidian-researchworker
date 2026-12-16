# Multi-quarter requests fill consecutive quarters and run oldest first — plan
intent: 2026-12-16-multi-quarter-oldest-first@8eb4c3b
spec: docs/loom/2026-12-16-multi-quarter-oldest-first/spec.md@c6cfc18
charter: 1.1

## Task DAG

Wave 1 — skill wording, its pin tests, and the version bump (W1-02).

**W1-01 Multi-quarter ordering, gap filling and default cutoff in the three quarterly skills**  after: none  acceptance: 1, 2, 3, 4, 5, 6, 7
- Files: obsidian-finance/skills/us-equity-research/SKILL.md, obsidian-finance/skills/tw-equity-research/SKILL.md, obsidian-finance/skills/industry-research/SKILL.md, `obsidian-finance/tests/test_multi_quarter_order.py`
- Test: A1 positive: us_oldest_first; negative: us_order_negated. A2 positive: tw_oldest_first; negative: tw_order_negated. A3 positive: industry_oldest_first; negative: industry_order_negated. A4 positive: gap_in_span_filled; negative: gap_fill_negated. A5 positive: gap_to_saved_filled; boundary: no_saved_history_only_requested. A6 positive: default_cutoff_stated; boundary: unverified_release_asks. A7 positive: single_quarter_scoped; negative: rule_unscoped_rejected.
- Risk: Cases are parametrized over the three SKILL.md paths (A4–A7 pin all three). New pin test file, same paragraph-pin style as `test_expansion_limit_pin.py`; existing skill-text tests must stay green (preserve). Wording placement per spec Design decision REQ-1..REQ-7. agent-decided.

**W1-02 Bump obsidian-finance to 1.2.0**  after: W1-01  acceptance: 7
- Files: obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, obsidian-finance/package.json, .claude-plugin/marketplace.json, README.md, obsidian-finance/README.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A7 positive: full_package_suite_passes; negative: version_records_consistent.
- Risk: minor bump because agent now writes unnamed quarters and applies a default cutoff (AGENTS.md rule 6); a missed record leaves installs stale. agent-decided.

**W1-03 Graduate the tw only-requested probe test into the package suite**  after: W1-01  acceptance: 5
- Files: docs/loom/2026-12-16-multi-quarter-oldest-first/evidence/probes/test_tw_only_requested_pin.py, `obsidian-finance/tests/test_multi_quarter_order_adversarial.py`
- Test: A5 positive: test_tw_no_saved_history_backfill_rewrite_rejected; boundary: package_suite_collects_graduated_probe.
- Risk: probe caught a weak zh pin (fixed c1019e3); move it unchanged so later changes keep the regression check (closing-review probe graduation). agent-decided.

## Simplicity check
- Parametrize each rule's pin over the three SKILL.md paths instead of separate per-skill tests — taken
- Drop the separate version wave; bump becomes W1-02 in wave 1 — taken

## Questions asked
① — consequence — 「強制」要做到什麼程度？A 寫進技能說明 / B 程式擋下 → A
① — what — 做這件事會讓你延後哪件事？→ 沒有
① — what — 其餘需求與自動開 PR 授權照上一則訊息確認嗎？→ 好
② — behaviour — 五種情況（亂序、部分已存、舊季資料不齊、不連續、單季）的行為對嗎？→ 修正：應以補齊連續季度為前提
① — consequence — 補季範圍 A 只補請求範圍內空缺 / B 另補到既有研究 → B
① — consequence — 舊季度預設截止時間（財報當天 / 發布後約 2 週 / 下一季財報前）→ 財報發布後 2 週
② — behaviour — 更新後九種情況的行為與產業季度預設截止（季度結束後第二個月月底）對嗎？→ 對

## Risks
1. Instruction text cannot force compliance; acceptance relies on fresh-context cold readers of the shipped skill folder (spec Design decision, verification line).
2. Gap filling may produce many reports for one request; mitigated by the up-front quarter list (REQ-5).
