# Limit saved file size and research without SEC contact — plan
intent: 2026-12-23-limit-saved-file-size-and-research-without-sec-contact@906682d
charter: 1.1

## Current State Evidence
- Forward: `obsidian-finance/references/research-notes.md` "Files" admits every cited official original of any size; the three quarterly skills save through it.
- Reverse: U.S., Taiwan and industry `SKILL.md` files link that convention; only the U.S. skill links `skills/us-equity-research/references/sec-acquisition.md`.
- Error: `sec-acquisition.md` "Configure contact on first use" asks for name and email but gives no next step when the user declines.
- Data: the note's Sources table has a Local original column, left empty for linked-only sources (`research-notes.md` "Local files").
- Boundary: acquisition scripts, contact storage, Taiwan acquisition, note layout and files already in a vault stay unchanged.

## Task DAG

**W0-01 Limit each saved file to 5 MB**  after: none  acceptance: 1, 2, 6
- Files: `obsidian-finance/references/research-notes.md` (entry), `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A1 positive: every-saved-file-limit; boundary: exactly-5-mb-saved. A2 positive: oversized-source-row; negative: link-without-reason. A6 positive: existing-files-kept; negative: existing-large-file-removed.
- Risk: Widens `test_research_notes_contract.py`. agent-decided: 5 MB means 5,000,000 bytes, the stricter reading; only the convention holds the rule; an oversized source's Local original cell gives the reason.

**W0-02 Continue U.S. research without SEC contact**  after: W0-01  acceptance: 3, 4, 5
- Files: `obsidian-finance/skills/us-equity-research/SKILL.md` (entry), `obsidian-finance/skills/us-equity-research/references/sec-acquisition.md`, `obsidian-finance/tests/test_research_notes_contract.py`
- Test: A3 positive: declined-uses-issuer-site; negative: sec-requested-anyway. A4 positive: note-names-gaps; negative: silent-gap. A5 positive: contact-still-acquires; negative: fallback-replaces-acquisition.
- Risk: Widens the same tests. agent-decided: section 3 of `SKILL.md` holds the rule because it always loads and overrides other references naming EDGAR; unanswered requests also continue. Quarterly research only.

**W1-01 Release obsidian-finance 3.1.0**  after: W0-01, W0-02  acceptance: 1, 3
- Files: `obsidian-finance/**/plugin.json`, `obsidian-finance/package.json`, `.claude-plugin/marketplace.json`, `README.md`, `docs/migration.md`, `obsidian-finance/README.md`, `obsidian-finance/tests/test_plugin_metadata.py`, `obsidian/tests/test_vault_search.py`
- Test: A1 positive: version-consistent; negative: stale-version-rejected. A3 positive: version-consistent; negative: stale-version-rejected.
- Risk: agent-decided: minor bump, because the no-contact route is a new capability; the 3.0.0 release section in `docs/migration.md` stays as written; the obsidian package ships nothing new.

## Simplicity check
- Hold the no-contact rule once in the always-loaded `SKILL.md`, not in `sec-acquisition.md` or every reference naming EDGAR — taken
- Drop the README edit from W0-02 and leave it to W1-01 — taken
- Settle the Local original cell and the copy instruction in the existing sentences — taken

## Questions asked
① — what — 你要我修正這兩點嗎？（大檔案只留連結；不提供聯絡資料時的替代做法）→ 回答：好
① — what — 確認複述的需求與驗收條件，包括 5 MB 上限、自動推送並開 PR 的授權；合併另行決定 → 回答：是，上限就用 5 MB

## Risks
1. user-decided — each saved file is at most 5 MB, matching the Obsidian Sync Standard limit; an unsaved document survives only as its official link and cited content.
2. The rules are text an agent follows; no program enforces the size or blocks SEC requests, so acceptance needs an actual run.
3. The one-off memo in the same skill still contacts SEC through `data-markets`, outside this intent; disclose it at acceptance.
