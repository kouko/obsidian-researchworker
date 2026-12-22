# Save each research quarter as one note — spec
intent: 2026-12-22-save-each-research-quarter-as-one-note@6385ac8
confirmed-behavior: 2026-12-22 @b39244c
pre-build-review: required — changes the saved-research format that later quarters read

## Requirements

REQ-1 — One note per U.S. company quarter
  WHEN a U.S. company quarter is saved, the finance plugin shall add one research note directly in the company folder, named with the quarter, ticker and company, plus only cited original documents and data files useful to a reader in that folder's `data/<YYYYQq>/`; the note shall open with the conclusion and contain the prior-forecast comparison, financial, operating, industry and competition, forecast, valuation and risk, technical and investment synthesis content that was researched → Acceptance #1

REQ-2 — One note per Taiwan company quarter and per industry quarter
  WHEN a Taiwan company quarter or an industry quarter is saved, the finance plugin shall add one research note under the same rules as REQ-1, and the industry note shall hold its observations about individual companies as sections instead of separate notes → Acceptance #2

REQ-3 — Shared content appears once
  The saved quarter note shall contain one company or market profile, one sources table and one list of open items, with later sections referring to them instead of repeating them → Acceptance #3

REQ-4 — Chinese amounts use 億 or 兆
  WHERE a quarter note is written in Chinese, the note shall state aggregate money amounts in 億 or 兆 with the currency, converting source figures and never using 十億 or 百萬, while per-share amounts stay in the currency's basic unit → Acceptance #4

REQ-5 — The next quarter continues from one or several notes
  WHEN the next quarter is researched in a new conversation, the skill shall continue from only the previous quarter's notes and original documents, whether that quarter was saved as one note or several, and shall show each comparable prior forecast beside the published actual and the difference → Acceptance #5

REQ-6 — Manual edits elsewhere in the note survive
  WHEN one part of a saved quarter note is updated, the skill shall change only the affected passages and keep the text the user edited or added anywhere in the note → Acceptance #6

REQ-7 — Unfinished quarters are visible at the top
  IF a requested question still waits for evidence, THEN the note shall be marked partial and shall name what is missing, where it was searched and which conclusion waits for it, directly after the conclusion → Acceptance #7

REQ-8 — Existing multi-note quarters stay untouched
  WHEN a quarter already saved as several notes is continued or updated, the skill shall leave every existing file unmodified, unmerged, unmoved and undeleted, and shall put an update in one added note → Acceptance #8

REQ-9 — Two adjacent NVIDIA quarters demonstrate it
  WHEN the skill is run for two adjacent NVIDIA quarters in an isolated test folder, with the second quarter in a new conversation, the results shall satisfy REQ-1, REQ-3, REQ-4, REQ-5 and REQ-6 → Acceptance #9

## Design decision

Do: rewrite the shared convention `references/research-notes.md` around one
quarter note and delete the rules that only coordinated several notes. Do not
add a script, validator, index or migration.

- **Name and place.** `<YYYYQq> <ticker> <company>.md` or
  `<YYYYQq> <market name>.md` directly in the company or study folder, with
  originals and data files in `data/<YYYYQq>/` there. New research creates no
  `cycles/` or quarter folder. user-decided on 2026-12-22. Data stays split by
  quarter because recurring names such as `NVDA revenue by segment.csv` would
  otherwise overwrite each other. The English/Chinese role-filename rule
  disappears.
- **Finding saved quarters.** Look for `<YYYYQq> *.md` in the company or study
  folder, and for the earlier places: `cycles/<YYYYQq>/` for a company and
  `<YYYYQq>/` for an industry. A quarter saved in an earlier place stays there and
  counts as saved; its `- Update` note goes in its own folder. Company-done checks,
  gap filling and previous-quarter lookup all use both places.
- **Section order.** Conclusion, Open items, Profile, Prior forecasts against
  actuals, the researched analysis sections, Investment synthesis, Previous
  quarter, Sources. Industry: size and share, supply chain, companies, outlook
  in place of the company sections. Headings are translated to the note's
  language and are fixed so a later session finds them. agent-decided: the
  conclusion states the judgment per horizon briefly; the synthesis section
  carries the reasoning.
- **Saving in steps.** Create the note early with `status: partial` and
  `- [ ] Update in progress` under Open items, save each finished section, write
  the conclusion last, then remove the marker. A note holding the marker is
  unfinished. agent-decided: a real trial run was stopped by a usage limit before
  anything was saved; one final write would lose all work.
- **One writer.** Parallel helpers return drafts from the temporary folder; only
  the main conversation writes the note. No concurrent-run protection is added
  (given up by the user on 2026-12-21).
- **Status.** One property for the quarter. Sections the user did not request do
  not make it partial.
- **Any quarter saved as several notes** follows the existing old-format rule:
  read all, edit none, add `<prefix> - Update <YYYY-MM-DD>.md`. If such a quarter
  is unfinished, its missing work goes in that note, which then settles it.
  agent-decided: the only choice that honors REQ-8.
- **Forecast units.** When a prior row is copied into a Chinese note, convert its
  forecast to the 億 or 兆 unit of the actual. The metric, basis and period stay
  as written. Data files keep their source units; short quotations stay verbatim.
- **Report depth is kept.** Role minimum outputs and depth rows now describe
  sections. The rule to reintroduce the company in every analysis role becomes
  once per note.
- **Industry recap** updates the company sections and conclusion of the same note.
- **Unchanged**: standalone technical analysis, the one-off memo, acquisition
  scripts, search scope, forecast comparison steps, given-up guarantees.
- **Versions**: finance 2.0.0 → 3.0.0 (saved format changes); obsidian patch bump
  because its byte-identical path contract mentions the overview. Correct the
  ROADMAP status of the merged plain-notes stage. agent-decided per AGENTS.md
  rule 6.

PRINCIPLES.md non-negotiable 1 pins REQ-8; 2 pins removing current instructions
for role notes; 3 pins leaving memo, valuation-method and Japan work alone.

## Alternatives considered

- Three notes per quarter — offered to the user, who chose one.
- One note plus a separate forecast note — splits the comparison from its reasons and restores cross-note update rules.
- Hub note that embeds role notes — still several files, and edits happen elsewhere.
- Keep `cycles/<YYYYQq>/` around the single note — the filename already carries the quarter; the user chose to drop it.
- One flat `data/` for all quarters — recurring filenames collide.
- Merge existing multi-note quarters — modifies user files; out of scope.
- Write the note once at the end — loses everything on interruption.

## Current state evidence

- Forward: `obsidian-finance/references/research-notes.md` `## Files` defines eight company roles and four industry roles; `skills/us-equity-research/SKILL.md` §2, `skills/tw-equity-research/SKILL.md` `## 保存與接續` and `skills/industry-research/SKILL.md` `## Save and hand off` apply them.
- Reverse: `references/report-writing.md` (background per role), `references/research-paths.md` ("fiscal-quarter overview") and its copy in `obsidian/references/`, `research-method.md` ("each of the seven reports", overview readback), U.S. `synthesis.md`, Taiwan `analysis-framework.md`, `synthesis.md` and `valuation-and-risk-template.md`, both READMEs, and tests `test_research_notes_contract.py`, `test_us_equity_memo_merge.py`, `test_expansion_limit_pin.py`, `test_research_paths_contract.py`.
- Error: a quarter is unfinished when the overview is missing, carries `Update in progress`, or is older than another note (`research-notes.md` "Saving and updating" item 3).
- Data: the 2026-12-22 NVIDIA 2026Q1 trial saved 8 notes, 1,032 lines and 84,681 bytes, with the profile table in 7 of them and both 億 and 十億 amounts.
- Boundary: stops at note layout, amount units and continuation. No existing vault file is changed.

## UI flows

Files after one company quarter (U.S. example):

```text
investing/assets/stocks/us/nvda/
  2026Q1 NVDA NVIDIA.md
  2026Q2 NVDA NVIDIA.md
  data/
    2026Q1/ ...
    2026Q2/
      NVDA 10-Q FY2026Q2.pdf
      NVDA revenue by segment.csv
  cycles/2025Q4/        existing older research, left in place
```

Order inside the note: properties, conclusion with a short judgment per horizon,
open items, company profile, prior forecasts against actuals, financial,
operating, industry and competition, forecast, valuation and risk, technical,
investment synthesis, link to the previous quarter, sources.

| Case | What the user does | What they see |
| --- | --- | --- |
| First quarter (nothing saved) | asks to research a company quarter | one note in the company folder and its files under `data/<quarter>/`; the note says no earlier forecast exists to compare |
| In progress | opens the note while research runs | finished sections, with an "Update in progress" item near the top; the conclusion is filled in last |
| Complete | opens the finished note | the conclusion first; Obsidian's outline lists the sections |
| Next quarter, new conversation | asks for the next quarter | one new note beside the previous one, including prior forecast, actual and difference |
| Previous quarter has several notes | asks for the next quarter | one new note in the company folder that continues from them; the older notes stay in their quarter folder, unchanged |
| Update a quarter saved as several notes | asks for an update | one added note ending `- Update <date>` in that quarter's existing folder; the older notes are unchanged |
| Update after a manual edit | edits any part, then asks to update another part | the edit is still there; if new evidence conflicts with it, both are shown and the reply says so |
| Missing evidence | asks for a quarter whose source is unavailable | the note is marked partial; right after the conclusion it names what is missing, where it was searched and what waits for it |
| Interrupted run | asks again | the skill keeps the saved sections and continues with the rest |
| Cannot write to the folder | asks for a quarter | the reply names the file that failed and what was saved; the user fixes access or chooses another folder and asks again |
| Chinese note amounts | reads any table or paragraph | 億 or 兆 with the currency, such as 440.62 億美元; per-share values such as 0.76 美元 |
| Industry quarter | asks for a market quarter | one note in the industry folder with size and share, supply chain, a section per company and outlook; companies to research as a checklist near the top |
