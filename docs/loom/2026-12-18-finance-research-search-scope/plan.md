# Finance research search scope — plan
intent: 2026-12-18-finance-research-search-scope@6ae243f
spec: docs/loom/2026-12-18-finance-research-search-scope/spec.md@986e209
charter: 1.1

Current state evidence and the confirmed behavior are in the spec. No storage, acquisition script or checker change belongs to this change.

## Task DAG

### Wave 1 — Shared search-scope contract

**W1-01 Shared search-scope reference and entry integration** after: none acceptance: 1, 2, 3, 4
- Files: `obsidian-finance/references/search-scope.md`, `obsidian-finance/skills/us-equity-research/SKILL.md`, `obsidian-finance/skills/tw-equity-research/SKILL.md`, `obsidian-finance/skills/industry-research/SKILL.md`, `obsidian-finance/skills/us-equity-research/references/research-method.md`, `obsidian-finance/tests/test_research_markdown_templates.py`
- Test: Extend `test_research_markdown_templates.py`; A1 positive: five-categories-dated; negative: post-cutoff-excluded. A2 positive: gap-with-search-record; negative: optional-call-wording-removed. A3 positive: complete-data-quarter-rule; boundary: user-named-quarter-precedence. A4 positive: three-entry-links-resolve; boundary: cutoff-rules-kept.
- Risk: REQ-1–4; agent-decided: one packaged reference, replace conflicting optional/narrow wording rather than adding parallel rules. Preserve existing link and template test coverage (widens it).

### Wave 2 — Release consistency

**W2-01 Finance patch release metadata** after: W1-01 acceptance: 4
- Files: `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `obsidian-finance/README.md`, `README.md`, `docs/migration.md`, `obsidian/tests/test_vault_search.py`
- Test: A4 positive: version-parity-1.3.1; boundary: historical-1.3.0-mentions-preserved. Update the existing inventory assertion without weakening it.
- Risk: REQ-4; agent-decided: patch bump to 1.3.1 per AGENTS.md rule 6; historical migration lines keep their versions.

## Simplicity check

- Merge W2-01 into W1-01 — declined: same files and work, separate task keeps release metadata reviewable

## Questions asked

① — what — 台股公司研究（tw-equity-research）也要套用同樣的搜尋規定嗎？
① — consequence — 你回答「好」代表同意：這份內容定案。之後的規格、實作和審查都完成後，我會推送分支並開一個等你合併的 PR；要不要合併由你另外決定。
② — behaviour — 研究筆記的四點行為（公司研究引用五類財報外資訊並標日期；缺口列出搜尋紀錄；產業季度選資料齊全季且多來源；截止日後資訊不出現）對嗎？ — user added: 「如果因為要研究個股而先去研究產業的話 產業分析也要用一樣的研究深度去研究」; re-read answered 「對」

## Risks

1. Acceptance 1–3 are behavioural: structural tests cannot prove an agent searches; closing acceptance requires an isolated-vault NVDA FY2025Q4 rerun, judged by an independent tester.
2. Web results for 2025 events may include post-cutoff pages; the reference must require checking each item's publication date before use.
