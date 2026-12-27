# Fix company research saving, insider filings and trend labels — plan
intent: 2026-12-27-fix-company-research-guidance-gaps@d0910f2
spec: docs/loom/2026-12-27-fix-company-research-guidance-gaps/spec.md@f69d123
charter: 1.1

## Task DAG

### Wave 0 — independent fixes

**W0-01 Download and read insider filings**  after: none  acceptance: 2, 4
- Files: obsidian-finance/skills/us-equity-research/scripts/insider.py, obsidian-finance/skills/us-equity-research/scripts/sec_client.py, obsidian-finance/tests/test_insider.py
- Test: A2 positive: test_reads_every_filing_in_range_with_form_details; negative: test_unread_filings_listed_without_contact, test_timed_boundaries_across_timezones. A4 positive: existing test_acquire.py; negative: existing test_sec_client.py.
- Risk: REQ-2; trust boundary. Entry is the insider.py command with an injected transport. agent-decided: `test_sec_client.py`, `test_acquire.py` and the contact-reflection tests stay unchanged; their coverage is preserved.

**W0-02 Require price and averages to agree in trend labels**  after: none  acceptance: 3, 4
- Files: obsidian-finance/skills/technical-analysis/scripts/ta_client.py, obsidian-finance/skills/technical-analysis/scripts/ta_compute.py, obsidian-finance/skills/technical-analysis/SKILL.md, obsidian-finance/tests/test_technical_analysis_indicators.py
- Test: A3 positive: test_trend_label_conditions; boundary: test_trend_label_conditions tie rows. A4 positive: test_reference_values; negative: test_analysis_technical.py::test_indicator_subset.
- Risk: REQ-3. Entry is the ta_compute.py command. agent-decided: widens `test_technical_analysis_indicators.py`; every other signal assertion stays.

### Wave 1 — guidance

**W1-01 Align saving rules and document insider filings**  after: W0-01  acceptance: 1, 2
- Files: obsidian-finance/skills/us-equity-research/SKILL.md, obsidian-finance/skills/us-equity-research/references/sec-acquisition.md, obsidian-finance/skills/tw-equity-research/SKILL.md, obsidian-finance/skills/industry-research/SKILL.md, obsidian-finance/tests/test_research_notes_contract.py
- Test: A1 positive: test_research_notes_flexible_staging_without_mandatory_per_section_save, extended to three skills; negative: the same test rejects per-section wording. A2 positive: test_us_guidance_covers_insider_filings; negative: the same test requires unread-filing disclosure.
- Risk: REQ-1, REQ-2. agent-decided: the in-progress marker rules stay, so `test_research_notes_contract.py` coverage is preserved and widened.

### Wave 2 — release

**W2-01 Release finance 3.4.0**  after: W0-01, W0-02, W1-01  acceptance: 4
- Files: obsidian-finance/package.json, obsidian-finance/.claude-plugin/plugin.json, obsidian-finance/.codex-plugin/plugin.json, .claude-plugin/marketplace.json, README.md, obsidian-finance/README.md, docs/migration.md, obsidian/tests/test_vault_search.py
- Test: A4 positive: test_inventory_includes_obsidian_knowledge; negative: the same test rejects the previous version.
- Risk: REQ-4. agent-decided: reuse the version-sync test with 3.4.0 and previous 3.3.1; the migration entry says trend labels can differ from saved notes.

## Simplicity check
- Extend the existing saving-rule test instead of adding two — taken
- Merge the two insider guidance tests into one — taken
- Leave search-scope.md unchanged, since it already names Form 4 — taken
- Make ties rows of the label-condition test — taken
- Drop the unrelated file-writing test from the release task — taken

## Questions asked
① — what — 這是你要的嗎？
② — behaviour — 以上是你要看到的結果嗎？
② — behaviour — 以上調整是你要的嗎？

## Risks
1. Trend labels change for users; saved notes keep old labels.
2. Form 4 filed before mid-2003 has no XML and is listed as not read.
3. Acceptance testing sends the saved SEC contact to SEC only; the contact never enters packets, reports or commits.
