# Record the automatic-expansion limit in the pending list; restore the peer-issuer test's concern line — plan
intent: 2026-12-04-expansion-limit-persistence@baecdaa

## Current State Evidence
- Forward: obsidian-finance/skills/industry-research/SKILL.md:101-111 — automatic expansion reads the limit from chat only; `pending` writes cover user-selected companies (:94-95) and `Not expanded:` entries at the recap (:109-110).
- Reverse: obsidian-finance/skills/industry-research/SKILL.md:129-132 — resume must re-apply a limit recorded nowhere.
- Error: `finalize-review` BLOCK `adversarial.proportionate` — obsidian-finance/tests/test_peer_source_issuer.py carries no `concern:` line in its first 20 lines; acceptance line 10 `partly` (resume would ask for the limit).
- Data: `pending` is a list of strings saved only through a published revision (obsidian-finance/scripts/market_research.py:78-81, :572-573).
- Boundary: the two files above plus the version records; no scripts, no new notes.

## Task DAG

**W1-01 Record the expansion limit and its in-limit companies in `pending`**  after: none  acceptance: 1
- Files: obsidian-finance/skills/industry-research/SKILL.md, obsidian-finance/tests/test_expansion_limit_pin.py
- Test: A1 positive: acc_resume_reads_recorded_limit; negative: acc_auto_expand_without_record_asks
- Risk: agent-decided — both Round-3 reviewers and the re-run acceptance named the same fix: at the first publish under automatic expansion write `Expansion limit: <n>` and each industry-study company within the limit as `Company quarter:` entries in `pending`; resume re-applies the recorded limit. Reuses the existing free-text `pending` list; no new file or script. Prose-pin test written RED first.

**W1-02 Restore the `concern:` line in the graduated peer-issuer test**  after: none  acceptance: 2
- Files: obsidian-finance/tests/test_peer_source_issuer.py
- Test: A2 positive: acc_concern_line_present; negative: acc_concern_absent_blocked
- Risk: agent-decided — restore a `# concern:` line among the first 20 lines naming the defect kind (a peer filing registered as the issuer's `financial_original`); test logic unchanged; `finalize-review`'s `adversarial.proportionate` requires it.

**W2-01 Bump obsidian-finance to 0.3.1**  after: W1-01, W1-02  acceptance: 3
- Files: obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, obsidian-finance/package.json, .claude-plugin/marketplace.json, obsidian-finance/README.md, README.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A3 positive: acc_version_bump_consistent; negative: full_package_suite_no_new_scripts
- Risk: agent-decided — patch bump for fixes per AGENTS.md rule 6; same recorded locations as the 0.3.0 bump.

## Simplicity check
- none found

## Questions asked
① — consequence — 「先不發,修好再一起發」

## Risks
- user-decided — 「先不發,修好再一起發」: 另開本變更修兩點，重新完整審查後只開一個 PR。
- Acceptance lines 1-3 are agent behavior or checker behavior; proven by a fresh acceptance run and `finalize-review`, not by unit tests alone.
- No second-vendor review selected (repo default: suggest).