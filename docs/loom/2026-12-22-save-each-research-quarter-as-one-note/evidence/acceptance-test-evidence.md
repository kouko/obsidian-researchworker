# Save each research quarter as one note — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at 30f3bb8.

The first run was at 78f8f2a: every section before "Re-run" records that run, and "HEAD" or
"this commit" there means 78f8f2a. What was tried again at
0259de7 and then at 30f3bb8 is in the two "Re-run" sections.

First-run commit: `78f8f2a2cddee95f48d5f1d4507bb3c8bfb86074`, exported with `git archive` into a
new `mktemp -d` folder. Inspection of the earlier trial vaults took place on 2026-12-22 at
the same commit, before a usage limit stopped the session.

## What each observation rests on

- **[own run]** The tester followed the shipped text at this commit in a new vault. The
  tester was the executor, had read the spec, and did not dispatch a separate agent.
- **[inspected]** The tester opened the trial vaults and compared files, hashes and
  snapshots. Other agents produced those vaults. The folder is no longer in use, so these
  checks were not repeated on 2026-12-23.
- **[evidence file only]** Taken from `quarter-runs.md`; not observed by the tester.

Setup: the export needed no installation to read the skills and run the related tests.
Not done: installing the plugin, a fresh host session, or opening notes in Obsidian.

## Do the older source copies weaken a line?

Sources used: NVIDIA 2026Q2 first two parts, Taiwan and industry `3777fa6`; NVIDIA narrow
update and 2026Q3 `c66366c`.

- `3777fa6` to `c66366c` clarified when to save each section, when to omit the comparison
  table, how to link files, and when to ask the industry company question.
- `c66366c` to HEAD changed two shipped texts: the Taiwan skill now defers to the shared
  unfinished-quarter rule, and reading an earlier-layout quarter includes update notes.
- NVIDIA: not weakened. It is not Taiwanese, and its 2026Q1 folder has no update note.
- Industry: not weakened for note form. The later company-question wording was not run.
- Taiwan: the changed behaviour was not covered by the old run. The own run covers it.

## Own run at HEAD

Vault: `investing/assets/stocks/tw/1611/cycles/2025Q2/` held `01 財務分析` and `04 預測`, one
original, no overview and no marker. Statement figures were typed from the 1611 reports
inspected earlier, into small text files standing in for the PDFs. The notes were made up
for the test: one hand-written line, and forecasts in 百萬元 dated 2025-09-05.

Request: "接著研究 1611 的 2025Q3，截至 2025-11-25。只要財務分析、2025Q4 營收預測和結論；另外，經營層
在法說會怎麼解釋存貨下降？離線。"

1. Lookup: no `2025Q* *.md` in the company folder; `cycles/2025Q2/` had notes but no
   overview, so the convention calls it unfinished and it must be finished first.
2. Wrote `2025Q2 1611 中電 - Update 2026-12-23.md` in that folder with the marker, then
   completed it. The first snapshot has the marker and no 2025Q3 note; the second has the
   finished 2025Q2 and still no 2025Q3 note.
3. Created `2025Q3 1611 中電.md` with the marker, saved its originals, then the sections.
4. Simulated two hand edits, then asked to change only the forecast range's lower end.

Check output, trimmed:

```text
old file UNCHANGED 2025Q2 1611 中電 - 01 財務分析.md
old file UNCHANGED 2025Q2 1611 中電 - 04 預測.md
old file UNCHANGED 1611 中電 2025Q2 合併財報.txt
new files:
  2025Q3 1611 中電.md
  cycles/2025Q2/2025Q2 1611 中電 - Update 2026-12-23.md
  data/2025Q3/1611 中電 2025Q3 合併財報.txt
  data/2025Q3/1611 中電 月營收 2024-10 至 2025-09.csv
2025Q3: status partial | marker False | no 十億 or 百萬 | no repeated rows | links ok
sections 結論 未完成事項 公司概況 前期預測與實績 財務分析 預測 上一季 資料來源
```

Limits: steps 3 and 4 departed from the convention. The executor wrote several finished
sections in one write, and made the two-section narrow update without setting the marker.
Neither section-by-section saving nor that marker is shown by this run. No web search was
made, so the search scope was not met; the notes list that as a gap.

## 1. 完成一季美股公司研究後，該季只新增一份研究筆記，另外只有原始文件和讀者可用的資料檔；結論在筆記最前面，原本分在 8 份筆記裡的分析內容都能在這一份裡找到。

- How I tried it: listed the vault against the list of original files; read both notes'
  openings and outlines.
- What came back [inspected]: 20 new files. Each quarter has one note and nine files in
  `data/<YYYYQq>/`: four PDFs, three CSVs and two SVGs, all cited. No JSON block and no bitmap.
  `## 結論` is first. All seven former analysis topics have a section with its own
  question, evidence and limits; the former overview became the opening sections.

## 2. 台股公司研究與產業研究也符合第 1 項：一季一份筆記，產業研究中對個別公司的觀察也寫在同一份裡。

- [inspected] Taiwan 1611 2025Q3: one note of 236 lines and five files. Narrow request,
  so only financial, forecast and synthesis sections exist.
- [inspected] Semiconductors 2025Q2: one note of 297 lines and five files. `個別公司` holds
  TSMC, NVIDIA, AMD, the memory makers and Texas Instruments.
- [own run] One 2025Q3 note, plus the update note that settled the older quarter.

## 3. 同一份筆記裡，公司概況等相同內容只出現一次。

- [inspected] A script counted headings, identical table rows and identical paragraphs in
  the four notes. One profile, one open-items list and one sources table each. The only
  identical rows were two generic table headers, three times each in the NVIDIA notes.
- [own run] No repeated row.
- Limit: paraphrased repetition was only sampled by reading.

## 4. 中文筆記的金額以「億」或「兆」為單位，不出現「十億」或「百萬」。

- [inspected] No match for 十億, 百萬 or 佰萬 in the four notes, nor for 十億 or 百萬 in their SVGs.
  English "billion" occurs only inside URLs. Per-share values stay in dollars.
- [own run] 265 百萬元 became 2.65 億元. The executor first wrote "原單位為新台幣百萬元的已換成億元"
  in a sentence about the conversion; the check found it and it was removed.

## 5. 在新的對話中研究下一季時，能只憑上一季的筆記與原始文件接續，並把上一季的預測和已公布的實績比較；上一季是一份或多份筆記都可以。

- [inspected] Several notes: 2026Q2 has 16 rows, 8 compared and 8 open, linked to the 2026Q1
  forecast note and overview.
- [inspected] One note: 2026Q3 has 20 rows, 8 compared and 12 open. Its first 12 rows match
  the 12 forecast rows in the 2026Q2 note; the other 8 are that note's open rows.
- [own run] Three rows compared: revenue 2.5479 against 2.65 億元, -0.1021; range missed by
  0.0021; gross margin 31.1% against 29.0%, +2.1 points.
- [evidence file only] Each run used a new agent, and the 2026Q3 agent reported opening no
  older quarter's note.
- Limit: every researcher forecast in the NVIDIA notes was written after the results.

## 6. 更新某一段分析時，使用者在同一份筆記其他地方手動修改過的內容會保留。

- [inspected] Diff of the 2026Q2 note before and after the required return changed from 11.5%
  to 10%: changes only in 結論, 估值與風險 and 投資綜合結論, and no other file changed. The three
  hand-written passages (應收帳款, GB300, 車用我不看) were present before and after.
- [own run] The narrow update changed one conclusion line and added one forecast row, keeping
  the earlier row. Both hand-written passages remained.
- Limit: no snapshot shows which passages were added before the resumed run. That they
  survived the resume is [evidence file only].
- Not tried: a hand edit that conflicts with new evidence.

## 7. 某些問題缺少證據時，筆記開頭看得出這一季還沒完成，以及缺什麼。

- [own run] The conference explanation for the inventory fall was unavailable. The note is
  `partial`; `## 未完成事項` directly follows the conclusion and names what is missing, where it
  was searched and what waits for it. The conclusion also says the question is unanswered.
- [inspected] NVIDIA: both notes are `partial`, with the same kind of list in the same place.
- [inspected] Semiconductors 2025Q2: `status: complete`, while its first open item says
  "Q2 市佔變化的結論須待較晚截止日的更新". Market share is a core section and the run continued a
  whole quarter, so REQ-7 requires `partial`. The gap itself is listed in the right place.
- Likely cause, `obsidian-finance/references/research-notes.md`, Status rule: it does not say
  whether evidence published only after the cutoff counts as waiting. The rule is the same
  in `3777fa6` and HEAD, so the same result can recur.
- What would close it: state that a core section whose conclusion waits for unpublished
  evidence makes the note `partial`, then repeat a narrow industry case.

## 8. 既有的多份筆記不會被修改、合併、搬移或刪除。

- [inspected] `shasum -c` against the lists taken before the runs: 101 of 101 NVIDIA files and
  9 of 9 industry files OK.
- [own run] 3 of 3 old files unchanged.

## 9. 以 NVIDIA 相鄰兩季在獨立測試資料夾實際執行，第 1、3、4、5、6 項都成立。

- Settled by the [inspected] checks above on the 2026Q2 and 2026Q3 notes, which were completed
  before the folder was retired. It does not rest on `quarter-runs.md` alone.
- Sampled figures against the saved 10-Q PDFs, USD million: revenue 46,743 and 57,006; gross
  profit 33,853 and 41,849; operating income 28,440 and 36,010; net income 26,422 and 31,910.
  The figures quoted in the notes match.
- [evidence file only] The agents' isolation from each other and the order of the runs.

## UI flows

- First quarter: [inspected] Taiwan note says no earlier research exists. It also kept a table
  of company outlook rows; the wording at HEAD asks for the sentence in place of a table.
- In progress: [inspected] interrupted snapshot, `partial`, marker naming seven sections.
- Interrupted run: [inspected] comparing that snapshot with the resumed note, only the marker
  and a profile row later edited by hand differ among the lines already saved.
- Several-note quarter updated: [own run] finishing an interrupted one only.
- Industry checklist: the inspected note has no `Company quarter:` item; not tried at HEAD.
- Cannot write to the folder: not tried.

## Related tests

In the clean copy, `python3 -m pytest` on `test_research_notes_contract.py`,
`test_tw_unfinished_rule.py`, `test_expansion_limit_pin.py` and `test_us_equity_memo_merge.py`:
60 passed. They check instruction wording, not results. The full suite,
`python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`, was not run here;
`finalize-review` runs it. No verdict rests on it.

## Smaller finding

The Taiwan skill says to write only the requested quarter when no saved quarter exists, and
also to finish an unfinished quarter first. With one unfinished 2025Q2 and a request for 2025Q3
alone, an unfinished quarter does not count as saved, so both sentences apply. The tester
followed the shared convention and finished 2025Q2; another reader could skip it.

## Re-run on 2026-12-23, at 0259de7

Commit `0259de75eaf82f0b62b4bfa764e082667f8f2c35`, a fresh `git archive` export in a new folder.
The fix range `78f8f2a..0259de7` changes the Status rule and "Saving and updating" item 4 in
`obsidian-finance/references/research-notes.md`, and extends one contract test file. The setup
check was repeated: the export was readable and the same four related test files passed (60).

Two runs were used:

- **Blind industry run:** by another agent, which the coordinator says was not told what was
  being tested. Its plugin copy is identical to the 0259de7 export. The tester read its vault.
- **Own staged Taiwan run:** the interrupted 2025Q2 fixture again, then 2025Q3 and 2025Q4. A
  script wrote each section in its own save. The tester was the executor. The 2025Q4 revenue
  is invented test data.

Rows:

- 1, 2, 3, 4, 6: carried over — neither changed rule concerns files, sections, shared content,
  units or edits. The blind note also has 8 fixed sections, one profile, three cited data
  files, no 十億 or 百萬 and no identical table row.
- 5: carried over — item 4 reorders only when an earlier quarter is unfinished. NVIDIA 2026Q1
  had an overview and 2026Q2 held no marker. The staged run also compared three rows from
  the several-note 2025Q2 and two from the single 2025Q3 note, but in one conversation.
- 7: re-tested. Blind run, 2025Q2 semiconductors, cutoff 2025-08-31, market size and foundry
  and DRAM share only: `status: partial`. The conclusion says "還沒有第二季數字". `未完成事項`
  follows it and lists both share gaps, the searches, the post-cutoff release dates and the
  waiting conclusions. A third gap says it does not affect the market-size conclusion.
  Staged run: 2025Q3 `partial`, waiting for the conference explanation; 2025Q2 and 2025Q4
  `complete`, with no requested conclusion waiting. NVIDIA was `partial` before the fix and
  meets the new rule too.
- 8: re-tested — the staged run left 3 of 3 old files unchanged. The 101 and 9 file checks
  are from the first run.
- 9: carried over — both notes are `partial` under either rule, and 5 above covers the order.

UI flows re-tested: first quarter (blind run), complete (staged run), missing evidence (both),
and the interrupted several-note quarter (staged run). Updating a finished several-note
quarter was not tried. The blind run asked about company studies and recorded that none was
wanted, so the company checklist is still untried.

Staged output, trimmed:

```text
lookup: single notes=0, cycles/2025Q2 unfinished=True, saved quarters=0 -> finish 2025Q2 before 2025Q3
2025Q2 1611 中電 - Update 2026-12-23.md | complete | marker: none
2025Q3 1611 中電.md | partial | marker: 結論、前期預測與實績、財務分析、預測、資料來源
2025Q3 1611 中電.md | partial | marker: 結論、財務分析、預測、資料來源
2025Q3 1611 中電.md | partial | marker: none
2025Q4 1611 中電.md | complete | marker: none
no 2025Q3 note when 2025Q2 was finished: True
old file UNCHANGED (3 of 3)
營收基準 2025Q4: forecast 2.73, actual 2.815, +0.085 億元
```

Does the Status rule contradict the Taiwan case? No.

- The Taiwan skill's filing, revenue and announcement gate is a necessary condition for
  `complete`; the shared rule adds another. A note can satisfy both.
- The first-run Taiwan 2025Q3 note stays defensible as `complete`: it answers the requested
  analysis, forecast and judgment, and its open items are undisclosed or unused details.
- Item 4 now says which sentence wins when no quarter counts as saved, which closes the
  smaller finding above.

Remaining nit: the open-item template asks every item to name a waiting conclusion, while the
Status rule makes such an item `partial` when its topic was requested. A missing market
consensus could therefore turn an answered quarter `partial`. The blind run avoided this by
saying which gap did not affect a conclusion, but the template does not ask for that.

## Re-run on 2026-12-23, at 30f3bb8

Commit `30f3bb8bcb4a88d645d48d6399fc979af4c9a734`, a fresh `git archive` export in a new folder.
The export was readable and the four related test files passed (60). The fix range
`0259de7..30f3bb8` changes two passages in `obsidian-finance/references/research-notes.md`, the
contract tests and one ROADMAP line; no skill file changed.

- Interrupted several-note quarter: re-tested. The earlier fixture could not show the new
  cutoff rule, because its 2025-08-27 cutoff equals the Taiwan skill's default of two weeks
  after the 2025-08-13 report. The staged run was repeated with old notes at 2025-08-20:

```text
2025Q2 1611 中電 - 01 財務分析.md         as_of: 2025-08-20T23:59:59+08:00
2025Q2 1611 中電 - 04 預測.md             as_of: 2025-08-20T23:59:59+08:00
2025Q2 1611 中電 - Update 2026-12-23.md   as_of: 2025-08-20T23:59:59+08:00
2025Q3 1611 中電.md                       as_of: 2025-11-25T23:59:59+08:00
no 2025Q3 note when 2025Q2 was finished: True
old file UNCHANGED (3 of 3)
```

  Limit: the tester applied the rule and replayed its earlier note text through a script.
  This shows the rule can be followed and what results, not that a blind agent follows it.
  Old notes without `as_of`, and a user-given cutoff, were not tried.
- 5: carried over — NVIDIA 2026Q1 and 2026Q2 were finished when the next quarter began, so
  neither had to be finished first.
- 6: carried over — "Saving and updating" item 3 is unchanged. Its contract test was
  strengthened: with the rule reversed to "do not keep the text", it now fails.
- 7: carried over — the Status rule is unchanged. The template now lets an item say that no
  conclusion waits for it. The blind industry note, made at 0259de7, already did so:
  "不影響市場規模的結論". That run was not repeated at 30f3bb8.
- 9 and the interrupted-run flow: carried over — NVIDIA 2026Q2 was interrupted and resumed, so the
  cutoff rule does concern it. Its `as_of` was 2025-09-10T23:59:59-04:00 in both the interrupted
  snapshot and the resumed note [inspected], which already meets the rule.
- 1, 2, 3, 4, 8 and the other UI flows: carried over — neither changed passage concerns them.

The template change closes the remaining nit of the previous re-run.
