# Finance gap search discipline — plan
intent: 2026-12-19-finance-gap-search-discipline@76a28f6
charter: 1.1

## Current State Evidence
<!-- each bullet ≤30 words (checker rule plan.field-caps) -->
- Forward: obsidian-finance/references/search-scope.md "## Gaps" (lines 59-68) — gap rule requires a search record; no data-type source table exists.
- Reverse: three skill entries link the standard (us-equity-research/SKILL.md:15, tw-equity-research/SKILL.md:12, industry-research/SKILL.md:15); conclusion sentences bind to it already.
- Error: acceptance evidence §2 counterexample (2026-12-18 change): report 06 row 2 named next sources without searched ones; FINRA 2025-02-28 file was published 2025-03-11, findable at the cutoff.
- Data: search-scope.md carries seven sections; pins live in test_research_markdown_templates.py (rules-once) and test_search_scope_adversarial.py; obsidian/tests/test_vault_search.py:565 pins ("obsidian-finance", "1.3.1", 4).
- Boundary: shipped reference + skill entry sentences + tests + version bump; no scripts, no new shipped files; note templates stay untouched (storage rework owns them).

## Task DAG

**W1-01 Add data-source table, gap grammar and search-discipline wording** after: (none) acceptance: 1,2,3,4,5
- Files: obsidian-finance/references/search-scope.md
- Test: A1 positive: table rows name source and schedule per type; negative: invented schedule fails the pin. A3 positive: blocked-vs-missing wording present; negative: next-step-only row fails the grammar. A5 positive: three discipline sentences present once.
- Risk: agent-decided — all wording in the existing search-scope.md, zero new files (critique verdict); schedules verified against each source's own published rule, unverifiable ones omitted; gap-review pass written once here, not per skill.

**W4-01 Add Japan stocks block to the data-source table** after: W1-01 acceptance: 1
- Files: obsidian-finance/references/search-scope.md, obsidian-finance/tests/test_research_markdown_templates.py, obsidian-finance/tests/test_search_scope_adversarial.py
- Test: A1 positive: Japan rows present (TDnet, EDINET securities report, investor-type trading) with verified schedules; negative: invented schedule fails the pin; boundary: rules-once counts stay == 1.
- Risk: agent-decided — user decision 「日股也納入」(2026-12-19); only legally scheduled rows ship (TDnet immediate disclosure; EDINET 3-month rule, FIEA art. 24; investor-type weekly pending fetch); unverifiable schedules carry "verify" cells; the survey's unconfirmed claims are omitted.

**W5-01 Add the four US corroborating rows to the data-source table** after: W4-01 acceptance: 1
- Files: obsidian-finance/references/search-scope.md, obsidian-finance/tests/test_research_markdown_templates.py, obsidian-finance/tests/test_search_scope_adversarial.py
- Test: A1 positive: four US rows present (earnings-call transcripts, FINRA TRACE, USAspending.gov, CBOE VIX and put/call ratios) with sourced schedules; negative: invented schedule fails the pin; boundary: rules-once counts stay == 1.
- Risk: agent-decided — user decision 「全加」(2026-12-19); schedules from each source's own published rule (TRACE Rule 6730, USAspending daily/monthly refresh, CBOE daily after close, transcripts event-driven), unverified cells carry "verify".

**W2-01 Extend skill entry sentences and pin wording with tests** after: W1-01, W4-01, W5-01 acceptance: 2,4
- Files: obsidian-finance/skills/us-equity-research/SKILL.md, obsidian-finance/skills/tw-equity-research/SKILL.md, obsidian-finance/skills/industry-research/SKILL.md, obsidian-finance/tests/test_research_markdown_templates.py, obsidian-finance/tests/test_search_scope_adversarial.py, obsidian-finance/tests/test_search_scope_topic_adversarial.py
- Test: A2 positive: probe asserts the table's source is consulted before a listed gap row; negative: row without the check fails. A4 positive: entry sentences resolve to the standard; negative: missing link fails. A1 boundary: rules-once counts == 1.
- Risk: agent-decided — entries carry at most one added binding phrase, rules live once in the standard; rules-once lists extended in place; probes reuse the two existing adversarial files' concern-header convention.

**W3-01 Version bump and release metadata** after: W2-01 acceptance: 6
- Files: obsidian-finance/package.json, obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, .claude-plugin/marketplace.json, obsidian-finance/README.md, README.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A6 positive: version parity across all recorded locations passes; negative: a location left at 1.3.1 fails the parity pin.
- Risk: agent-decided — patch bump 1.3.1→1.3.2 per AGENTS.md rule 6 (wording-only shipped change); parity pin updated to ("obsidian-finance", "1.3.2", 4); no CHANGELOG exists in this plugin, none added.

## Simplicity check
- one task per touched file group — declined: merging wording with release metadata exceeds field caps
- four-file gap-review wording — declined: the pass lives once in the standard (reviewer finding adopted)
- report-writing.md in task files — declined: no acceptance line reaches it (reviewer finding adopted)
- new probe file for gap-grammar near-misses — declined: existing test_search_scope_adversarial.py owns the concern (reviewer finding adopted)
- four-task wave shape — declined: reviewer's merge adopted, four tasks became three

## Questions asked
① — what — 資料來源對照表收錄等級：A 最小（美股四類）、B 標準（美股＋台股高頻型別全納）、C 全景（含產業資料序列）？ (answer: B)
① — consequence — 回「好」定案並授權之後自動推送與開等待合併的 PR（合併另作決定）；對照表為活的文件，每次研究撞到新來源需回補一行 (answer: 好，B＋好)

## Risks
1. Table schedules could drift from sources' actual publication rules; each entry verified against the source's own published rule during implementation.
2. The gap-review pass must stay one bounded re-read before stating conclusions, not an unbounded re-search loop; wording pins "once" in the standard.
3. Version parity spans seven locations plus one test pin; a missed location fails the package suite at build end — the designed catch, no extra mechanism.
