# Write quarterly notes by the Obsidian note rules — spec
intent: 2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules@5184f86
pre-build-review: required — changes the user-visible saving and completion behavior of the shared finance research contract
confirmed-behavior: 2026-12-26 @96bcef0

## Requirements

REQ-1 — Conclusion box and table of contents
  WHEN the user opens a new U.S., Taiwan or industry quarter note, the note shall show its conclusion in a highlighted summary box at the top, and after the conclusion a table of contents with one entry per section, each opening that section → Acceptance #1

REQ-2 — Numbered citations
  The note shall mark each sourced statement with the source's number in square brackets, adding the page or recording time where one is needed to find the passage, and shall use one number per source throughout the note → Acceptance #2

REQ-3 — Numbered source list
  The note shall end with a numbered source list in which every number used in the text has one entry stating title, publisher, URL, language, publication date and access date, with a link to the local original where one is saved → Acceptance #3

REQ-4 — Method and limitations
  The note shall have one section stating what was searched and checked, what was not found, and the likely bias of its sources → Acceptance #4

REQ-5 — Clear written prose
  The note shall use the written register of a report, with clear sentences, no skipped reasoning steps, and an explanation of each specialist term where it first appears → Acceptance #5

REQ-6 — Finance content stays
  The note shall keep the conclusion table by horizon where the note has one today, the fixed section order, forecasts against actuals, open items, each source's publication date and period covered, and money amounts in 億 or 兆 in Chinese notes → Acceptance #6

REQ-7 — Numbers stay put on update
  WHEN a note with numbered citations is updated, the note shall keep every existing source number and add new sources after the last one → Acceptance #7

REQ-8 — Finance plugin alone
  WHERE only the finance plugin is installed, a new quarter note shall meet REQ-1 to REQ-7 → Acceptance #8

REQ-9 — Same rules in both plugins
  The shared note rules shall be identical in both plugins; IF only one copy is changed, THEN the test suite shall fail → Acceptance #9

REQ-10 — Existing notes stay as they are
  WHEN research continues from a quarter note saved before this change, the plugin shall leave its existing format unchanged and shall still use its forecasts, judgments and sources for the next quarter → Acceptance #10

REQ-11 — Check the finished research
  WHEN a quarter note is completed, the research workflow shall check its claims against their sources, check the stated money units, and check consistency among its sections → Acceptance #11

REQ-12 — Flexible research stages
  The research workflow shall allow stages without requiring one save per section or a separate draft for each section → Acceptance #12

## Design decision

Do: move the format rules that `obsidian-research` states inside its Step 5 into one
shared reference, ship a byte-identical copy in both plugins, and have
`obsidian-research` and the finance `research-notes.md` both follow it. Finance states
only its additions and exceptions. Do not add a script, a property or a dependency
between the plugins.

- **Shared rules.** `references/research-note-rules.md` in each plugin: summary box,
  table of contents, citations, source list, method and limitations, register.
  `obsidian-research` replaces its own copy of these with a pointer, so ordinary
  research notes keep their form and one text owns each rule. The sentence rules
  already live in `obsidian-markdown/references/sentence-clarity.md`; finance ships an
  identical copy. agent-decided: same pattern as `research-paths.md`.
- **Precedence.** Finance rules win on conflict. user-decided.
- **Summary box.** It sits under the existing `Conclusion` heading, which earlier-quarter
  reading relies on. Its title is the main question with price and date, its body the
  one-sentence conclusion; the table and comparison follow. A limited or industry note
  puts its own question in the title. agent-decided: avoids stating the question twice.
- **Order.** Conclusion, contents, open items, the present sections, method and
  limitations, previous quarter, sources. agent-decided: fixed order aids comparison.
- **Limitations and open items.** The method section names overall searches, gaps and
  bias, and refers to open items instead of repeating them. agent-decided.
- **Citation form.** `[3]`, `[3, p. 7]`, `[5, 61:35]`, several as `[1][3]`, with the
  locator in the note's language. A list item never starts with a citation, because
  Obsidian shows `- [1]` as a checkbox, and none is directly followed by `(`.
  agent-decided. A source is one document or page; its local original is not a second
  source. The researcher's own data file names the sources it was compiled from.
- **Source entry.** The research form plus finance fields:
  `1. Title — publisher — URL — language — published YYYY-MM-DD — covers <period> — accessed YYYY-MM-DD — [[local original]]`.
  An unknown publication date is stated as unknown. The "over 5 MB, not saved" text
  takes the local-original position. user-decided: publication date and original stay.
- **Numbering.** A source gets the next number when first cited while writing. A source
  no longer cited keeps its entry, marked so, because removing it would shift the rest.
  Numbers belong to one note; text carried to the next quarter is renumbered there.
  agent-decided.
- **Research parts not added.** Finance keeps its own properties. Disagreements stay in
  the synthesis, what to do next in the "what would change it" column, and confidence
  on the horizon conclusions. agent-decided: these already hold the content.
- **Older notes.** An update to a note in the earlier form keeps that form, new
  passages included, so one note never mixes two citation styles. An `- Update` note
  for an earlier-layout quarter is a new file and uses the new form. agent-decided.
- **Versions.** `obsidian-finance` 3.3.0; `obsidian` 5.3.1 (main released 5.3.0
  meanwhile), per AGENTS.md rule 6.
- **Research stages and checking.** user-decided: per-section writes and separate draft
  files are not mandatory; staged work remains available. Before delivery, check sources,
  monetary units and consistency among sections. In `obsidian-finance/references/report-writing.md`,
  the pre-delivery reader check also verifies source version/timing distinctions (event
  date vs publication/version date, quote date vs earnings-release date), high-frequency
  primary-filing disclosures (direct/indirect customer concentration without summing,
  inventory provisions, cancellable/adjustable purchase obligations, and company-defined
  vs simplified FCF), and the 7-column `Forecast` table format. agent-decided: retain
  disclosure of missing evidence and the protection of user edits; a file save does not
  prove a shorter model context. The interrupted-run evidence from prior versions remains
  historical and must not be reused to claim the revised saving behavior was tested.

One-way doors: none. No existing data is rewritten and the text can be reverted.

## Alternatives considered

- Obsidian footnotes `[^1]` — rejected: citing different pages of one source needs a
  separate footnote each, and it differs from the research skill.
- Finance pointing at the other plugin's files — rejected: breaks a finance-only install.
- Copying the rules into finance only — rejected: the two formats would drift again.
- Clickable numbers linking to the source section — rejected: long markup in every
  sentence and table cell, the problem being fixed.
- A formatting pass by another skill after writing — rejected: rewrites checked text and
  is unavailable when that plugin is absent.
- Converting older notes on update — rejected: the intent leaves saved notes as they are.
- Mandatory separate drafts or one write per section — declined: the matched exploratory
  comparison did not establish a quality advantage; optional staging preserves the choice.

## Current state evidence

- Forward: `obsidian-finance/references/research-notes.md` "Note form" defines the skeleton with inline source links and an unnumbered Sources table; no reference to the general note rules.
- Reverse: `obsidian-finance/skills/{us-equity-research,tw-equity-research,industry-research}/SKILL.md` follow that form; `us-equity-research/references/research-method.md` and `tw-equity-research/references/analysis-framework.md` also ask for source links beside claims.
- Error: the 2025Q3 信邦 trial note has 73 inline links to 36 distinct URLs and no table of contents.
- Data: `obsidian/skills/obsidian-research/SKILL.md` Step 5 checkpoints 2, 3, 5, 7 and 9, and `references/research-note-example.md`; `obsidian/skills/obsidian-markdown/references/sentence-clarity.md`; `test_research_paths_contract.py` already compares the two copies of `research-paths.md`.
- Boundary: stock snapshot, portfolio, technical-analysis reports and the investment memo keep their forms; ordinary research notes keep theirs.

## UI flows

A finished company note (Chinese example; figures illustrative):

```text
# 2025Q3 3023 信邦

## 結論
> [!summary] 以 2025-11-21 收盤價 206.00 元和當時的資料，信邦值得投資嗎？
> 公司財務穩健，但 206 元沒有留下預估出錯的空間，現在買進的理由不足。

| 期間 | 結論 | 信心 | 主要理由 | 什麼會改變判斷 |
| 短期（至 …） | 不值得 | 中 | 太陽能需求還在下降 [7, 第 12 頁] | … |

## 目錄
- 未完成事項
- 公司概況
- 財務分析
- …
- 資料來源

## 財務分析
毛利率由 24.71% 降到 23.02% [1, 第 7 頁][2, 第 7 頁]。財務長說明原因是產品組合 [9, 59:01]。

## 研究方法與限制
查閱範圍、沒有找到的資料、來源可能的偏差。

## 資料來源
1. 信邦 2025Q3 合併財報 — 信邦電子 — https://… — zh-TW — 發布 2025-11-07 — 涵蓋 2025Q3 — 查閱 2026-12-23 — 本機原件
2. …
```

| Case | What the user does | What they see |
| --- | --- | --- |
| New company quarter | asks for a U.S. or Taiwan quarter | the note above; clicking a contents entry opens that section |
| New industry quarter | asks for a market quarter | the same form, with the market question in the box and the industry sections |
| Limited request | asks one question or named topics | the box holds that question and its answer, says it is not a full investment judgment; contents list only the sections written |
| Following a citation | reads `[1, 第 7 頁]` | the number is plain text; entry 1 at the end gives the URL and the saved original |
| In progress | opens an existing unfinished note during research | the note identifies unfinished work; unsaved work may be lost if the research stops |
| Conclusions withheld | asks for a quarter with no price or official statement | the box says which is missing; the rest keeps the form |
| Source without a publication date | reads its entry | the entry says the date is unknown |
| Update of a new-form note | asks to update it | old numbers are unchanged; new sources follow the last number; a source no longer used keeps its entry, marked as no longer cited |
| Update of a note saved before this change | asks to update it | the note keeps its earlier form, new passages included |
| Next quarter after an older note | asks for the next quarter | the new quarter has the new form; the older note is unchanged |
| Research method | asks for a quarter | research may be done in stages or continuously; it need not save each section separately or make a draft per section |
| Before delivery | receives the completed note | sources, money units and consistency between sections have been checked; unresolved gaps are disclosed |
