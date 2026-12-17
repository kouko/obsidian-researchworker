# Equity listing-market folders — plan
intent: 2026-12-17-equity-market-folders@48f2bf5
spec: docs/loom/2026-12-17-equity-market-folders/spec.md@25350b3
charter: 1.1

## Task DAG
### Wave 1 — Identity-aware storage
**W1-01 Resolve new and legacy company locations** after: none acceptance: 1, 2, 3, 4
- Files: obsidian-finance/scripts/research_store.py, obsidian-finance/scripts/research_markdown.py, obsidian-finance/skills/us-equity-research/templates/asset-entry.md, obsidian-finance/tests/test_research_store.py, obsidian-finance/tests/test_quarter_publication.py
- Test: A1 positive: market-save; boundary: missing-market. A2 positive: listing-metadata; negative: invalid-identity. A3 positive: legacy-resume; boundary: old-source-references. A4 positive: separate-listings; negative: duplicate-identity.
- Risk: agent-decided — REQ-1 through REQ-4 use one resolver across public storage entries; preserve existing test_research_store.py and test_quarter_publication.py coverage, widening it for market paths and conflicts.

### Wave 2 — Shared contract and consumers
**W2-01 Integrate shared research paths** after: W1-01 acceptance: 5, 6
- Files: obsidian-finance/references/research-paths.md, obsidian-finance/skills/, obsidian-finance/scripts/market_research.py, obsidian-finance/scripts/industry_notes.py, obsidian-finance/README.md, obsidian-finance/tests/test_market_research_workflow.py
- Test: A5 positive: global-industry-reference; boundary: different-listing-market. A6 positive: packaged-contract-load; negative: stale-hardcoded-path.
- Risk: agent-decided — REQ-5 through REQ-7 use shared packaged rules and actual company locations; preserve and widen test_market_research_workflow.py coverage. Additional research capabilities remain outside scope.

### Wave 3 — Release consistency
**W3-01 Update shipped metadata and delivery evidence** after: W2-01 acceptance: 6
- Files: obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, obsidian-finance/package.json, .claude-plugin/marketplace.json, README.md, docs/migration.md, obsidian-finance/CHANGELOG.md
- Test: A6 positive: synchronized-version; boundary: installed-state-unconfirmed.
- Risk: agent-decided — REQ-6 requires a minor version for new path capability while retaining legacy reads; update only existing release files and applicable current version mentions.

## Simplicity check
- none found

## Questions asked
① — what — 是否確認以上範圍？
② — behaviour — 是否確認以上使用行為？
② — behaviour — 新個股路徑改為 assets/stocks/us/nvda/，舊 assets/equities/ 仍原地接續；其餘五類只記錄命名，不在這次新增研究功能。這樣是否符合你要的使用結果？
② — behaviour — 是否要讓所有研究分析 skill 都載入同一份套件內規範，並依它保存或引用研究資料？
② — behaviour — 所有研究 skill 載入同一份隨套件安裝的資料夾規範；新個股依上市市場分類，舊路徑原地接續，產業仍按主題分類。這是否符合你的意思？

## Risks
1. Legacy paths and captured evidence must remain valid; no actual user vault migration is authorized.
2. Duplicate logical identity or conflicting destination must fail before publication changes files.
3. Source tests, installed plugin contents and fresh-session behavior require distinct evidence.
