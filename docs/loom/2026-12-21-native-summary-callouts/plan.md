# Native summary callouts — plan
intent: 2026-12-21-native-summary-callouts@366285f
spec: docs/loom/2026-12-21-native-summary-callouts/spec.md@347ad34
charter: 1.1

## Task DAG
### Wave 1
**W1-01 Align summary and callout guidance** after: none acceptance: 1, 2, 3
- Files: obsidian/skills/obsidian-research/SKILL.md, obsidian/skills/obsidian-research/references/research-note-example.md, obsidian/skills/obsidian-markdown/SKILL.md, obsidian/skills/obsidian-markdown/references/CALLOUTS.md
- Test: A1 positive: native-summary; boundary: paragraph-outside. A2 positive: built-in-default; boundary: plain-quote-allowed. A3 positive: all-27-names; boundary: alias-equivalence.
- Risk: REQ-1–3; agent-decided: extend the existing reference and replace the obsolete pin requirement; preserve existing syntax examples and custom CSS documentation as optional capability.

### Wave 2
**W2-01 Patch release metadata and documentation** after: W1-01 acceptance: 4
- Files: obsidian/.*-plugin/plugin.json, obsidian/package.json, .claude-plugin/marketplace.json, obsidian/CHANGELOG.md, README.md, obsidian/README*.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A4 positive: consistent-patch-version; boundary: finance-version-unchanged. Run python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider.
- Risk: REQ-4; agent-decided: update the stale version literal in obsidian/tests/test_vault_search.py while preserving every inventory, account-independent metadata and finance assertion; only Obsidian receives a patch bump.

## Simplicity check
- none found

## Questions asked
① — what — 這個修改範圍符合你的意思嗎？
② — behaviour — 以上呈現方式對嗎？

## Risks
1. Guidance improves explicitness, but no claim is made that agent type-selection quality is measured.
2. Existing vault notes and installed plugin caches remain unchanged; source, release and fresh-session behavior are separate evidence claims.
3. agent-decided — No new validator or permanent prose-mirroring tests; focused checks inspect the actual shipped instruction and example, then existing package suites run.
