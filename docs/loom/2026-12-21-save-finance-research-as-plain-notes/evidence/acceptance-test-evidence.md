# Save finance research as plain notes — acceptance test evidence

Tried on 2026-12-22, in a clean copy of the project at 355956f.

Full commit: `355956fb79a7f66733ce659cfb7288afea6b80a7`, a detached git worktree. The first run was
at `a96fa9b0ff3a90348a87a6cdd7243733b01760be`: sections 1 to 8 and "UI flows" record that
run, and "this commit" there means a96fa9b. What was tried again is in the last section.
Vaults, scripts and downloads were in a temporary folder and are not committed.

Two kinds of evidence are used:

- **Tried at this commit by the tester:** NVIDIA 2026Q2 from a copy of the two-quarter
  vault, an update to it, an `- Update` note in a copy of the old-format study, a
  record-only industry request, and one live AAPL technical analysis.
- **Files re-inspected by the tester:** the vaults from the earlier runs described in
  `nvidia-two-quarter-run.md`. Other agents made them on `f169fad`, `1fbd00a` and
  `3003e2d`. File contents were checked directly; how those agents ran was not.

Setup: `acquire.py` ran from the clean copy with system Python and no installation.
Not done: opening notes in Obsidian, or running from an installed plugin. The full
package suite was not run here; no verdict below rests on it.

## 1. 完成一季美股研究後，筆記庫新增的檔案只有研究筆記、原始文件和讀者可用的資料檔，檔名都看得懂；沒有登記檔、重複副本、文字副本，筆記裡也沒有給程式讀的資料區塊。

- How I tried it: followed the shipped U.S. skill for "2026Q2, cutoff 2025-09-10, only
  financial analysis, forecast and overview", acting as the user and declining an
  industry study. Then listed files by type, compared SHA-256 digests for duplicates,
  and searched notes for fenced blocks, long hashes, `finance_schema` and
  `industry-research-data`.
- What came back: `acquire.py --ticker NVDA --fiscal-quarter 2026Q2 --as-of 2025-09-10`
  exited 0, `complete`, accession 0001045810-25-000209, period end 2025-07-27. Six files
  were added: three notes, the 10-Q, the CFO commentary and the press release.
- Earlier run, 2025Q4 and 2026Q1: 49 files (16 md, 25 html, 6 csv, 2 svg), no duplicate
  digests, no machine data; the only fenced language is `mermaid`.
- Limit: 2025Q4 predates the narrower `data/` rule and holds 8 filings of other companies.

## 2. 台股研究、產業研究與技術分析存檔後，也符合第 1 項。

- Taiwan 1611, 2025Q3 and 2025Q4: 22 files (7 md, 8 pdf, 4 csv, 3 txt), no duplicates,
  no machine data.
- Global smartphones, 2024Q3 and 2024Q4: 41 files (8 md, 28 html, 3 pdf, 2 csv), no
  duplicates, no machine data, no home note.
- Technical analysis: `fetch_daily.py AAPL` exited 0. `report.py` with `--vault`,
  `--note` and `--note-markdown` exited 0 and left one `.md` and one `.chart.svg`. The
  note embeds the chart; the SVG has no `<image>` or base64 content. A macOS Quick Look
  rendering shows price, volume, support and resistance. The note was a shortened draft
  used to exercise saving, not a full analysis.
- Limits: Taiwan and industry runs were not repeated at this commit. The first quarters
  predate the narrower `data/` rule: 1611 2025Q3 holds a text file of two other
  companies' announcements, and smartphones 2024Q3 holds news pages and company results.
  The second quarters hold neither.
- Known nit, left by choice: the save command accepts an empty note or one with JSON.

## 3. 在新的對話中研究下一季時，能只憑上一季的筆記與原始文件接續，並把上一季的預測和已公布的實績比較。

- How I tried it: the tester had no part in earlier runs and used only the saved notes,
  then public sources. Forecast rows were matched field by field by script.
- What came back: 15 of 15 expected rows carried over verbatim in their first seven
  columns: 10 from the 2026Q1 forecast note and 5 still open in its overview. 4 were
  compared, 10 full-year FY2026 rows stayed `open: not yet published`, 1 stayed unclear.

| Q2 FY2026 | Forecast | Actual, CFO commentary dated 2025-08-27 | Result |
|---|---|---|---|
| Revenue | 45.0–46.1 billion USD | 46,743 million | above by 0.64 billion |
| Data Center revenue | 39.9–41.0 billion USD | 41,096 million | above by 0.10 billion |
| Non-GAAP gross margin | 71.5–72.5% | 72.7% | above by 0.2 points |
| Non-GAAP diluted EPS | 0.98–1.02 USD | 1.05 | above by 0.03 |

- All four are labelled `reconstructed`, because the forecasts were written in 2026.
- Before and after: `shasum -a 256 -c` over the 49 earlier files, 49 same, 0 changed.
- Wording finding (nit): `obsidian-finance/references/research-notes.md:134-136` closes a
  row as `superseded` "when its publisher replaced it". It does not say whether the
  researcher revising their own forecast counts. The tester read "publisher" as an
  outside forecaster and kept the rows open; the other reading would close them.

## 4. 使用者手動修改過的筆記，在之後的更新中保留修改內容；上一季的預測無法辨認時會明確說明，不自行猜測。

- Earlier edits: a diff of the original, edited and final vaults shows the 2025Q4 remark,
  the unclear 2025Q4 row, the 2026Q1 remark and the 2026Q1 to-do item all kept.
- At this commit: added a remark to the 2026Q2 forecast note, then updated it for a
  2025-09-15 antitrust finding. The remark occurs once, and all 9 forecast rows are
  identical before and after.
- The row "每股盈餘 / 下一季左右 / 0.9 多" was carried into 2026Q2 uncompared, naming the
  unclear period, unit, value and basis.
- Limits: edits were scripted. The page cited for the antitrust finding returned 403 to
  the tester; its date comes from the URL and search results.

## 5. 筆記中的重要數字可以查到來源連結、發布日期和資料截止日；指定歷史截止日時，不使用之後才公布的資訊。

- How I tried it: parsed each Sources table against the note's `as_of`, and searched the
  saved originals for figures quoted in the notes.
- What came back: every note has `as_of` and a Sources table with links. The only later
  date is 2026-12-21, for price history labelled as downloaded afterwards. One row in
  each of the two NVIDIA technical notes has no calendar date. No broken wikilinks.
- Found in the originals: 44,062; 39.1 billion; 61.0; 71.3; 27,414; 43,520; 4,310;
  39,331; 130,497; 45,079. Taiwan 2025 gross profit 339,739 thousand matches the note's
  31.9% margin on revenue of 1,066.0 million.
- Limits: the date check covers Sources tables, not every sentence. Search results showed
  the tester later FY2026 figures; the forecast note says so and does not state them.
  Non-use cannot be proved from files.

## 6. 用舊方式存下的研究仍可作為上一季的依據，既有檔案不會被修改、搬移或刪除。

- Earlier run: 2026Q1 continued from the old-format 2025Q4 adds 3 notes and 4 data files,
  links the old overview and compares its forecasts. All 82 listed old files match.
- At this commit: added `2025Q4 NVDA NVIDIA - Update 2026-12-22.md` to a copy. The 82 old
  files still match.
- The user's real vault was only read: all 82 listed files match their earlier hashes.

## 7. 以 NVIDIA 相鄰兩季在獨立測試資料夾實際執行，第 1、3、4、5 項都成立。

- 2025Q4 and 2026Q1 were checked as described under 1, 3, 4 and 5. All 32 files of
  2025Q4 match the hashes taken before 2026Q1 was written.
- Limit: the pair used two earlier plugin versions. 2026Q2 was done at this commit; the
  pair itself was not repeated.

## 8. 被取代的存檔方式已移除，現行說明不再要求或宣稱使用它。

- How I tried it: `git ls-files` and `git grep` for `research_store`, `market_research`,
  `research_markdown`, `industry_notes`, `industry_update`, `work_assessment`,
  `assess_work` and `market_evidence`.
- What came back: no such files. Names remain only in `docs/migration.md`, which describes
  the removal, and in tests that guard it. The U.S. `templates/` folder is gone.
  `finance_schema` appears once in current guidance, to recognize old notes.

## UI flows

- **First quarter:** the 2025Q4 overview, line 41, says no earlier forecast exists.
- **In progress:** Taiwan and industry notes share one timestamp per quarter, so the write
  order is not visible. In 2026Q2 the tester finished the overview last. Progress
  messages were not observed.
- **Next quarter:** see 3.
- **Prior forecast unclear:** see 4.
- **Missing evidence:** the 2024Q4 smartphone overview is `partial`; its open items name
  the missing data, where it was searched and the waiting conclusion.
- **Update after a manual edit:** see 4.
- **Interrupted run:** `- [ ] Update in progress` was present while the forecast note was
  being changed and absent afterwards. No run was actually interrupted and resumed.
- **Cannot write to the folder:** `report.py` into a read-only folder failed with
  `Permission denied: '.technical-stage-<id>'` and left nothing behind. The message names
  an internal temporary file, not the requested note
  (`obsidian-finance/skills/technical-analysis/scripts/report.py:228` and `:312`). Nit.
  The quarterly flow was not tried.
- **Historical cutoff:** see 5.
- **Earlier cutoff for a saved quarter:** not tried.
- **Old-format previous quarter, and updating an old-format quarter:** see 6.
- **Industry quarter:** see 2. For a record-only request naming Skyworks, exactly one line
  was added, `- [ ] Company quarter: Skyworks (us/swks)`; the other 40 files were
  unchanged and no company folder was created. A new industry quarter was not run.
- **Technical analysis:** see 2.

## Re-run on 2026-12-22, at 355956f

Fix range checked: `fdd2155..355956f`. It changes the forecast, unfinished-quarter and
old-format wording, the industry skill's done test, the technical save error, and
documentation. Acquisition, file rules, source rules and cutoff rules are unchanged.

- 1: carried over: the diff does not touch the Files rules or acquisition.
- 2: re-tested. The file checks were repeated over the Taiwan, industry and technical
  outputs: no duplicates, no machine data. The save command left one note and one SVG.
  No new Taiwan or industry research was run.
- 3: re-tested on a copy of the 2026Q2 vault under the new `superseded` rule. Of 15 rows
  in the overview, 4 stay compared as `reconstructed`, 10 FY2026 rows from 2025Q4 and
  2026Q1 close as `superseded`, and 1 unclear row stays open. The open FY2026 rows are the
  six in the 2026Q2 forecast note: revenue 2,087 and 1,940 to 2,126 (100 million USD),
  margin 71.1% and 69.8 to 71.5%, EPS 4.58 and 4.14 to 4.70. The next quarter would copy
  10 rows (9 plus the unclear one). The forecast note stayed byte-identical.
- 3, order of writing: a scratch example with a fictional company and an actual published
  2026-02-25. Row A (written 2025-06-11) closes as superseded by B. Row B (2025-09-10) is
  compared. Row C (written 2026-03-10) does not displace B. A pair whose later writing
  date is missing stays open on both rows. The tester applied the written rule by hand;
  no program decides this.
- 4: re-tested through the interrupted update below. Three user-written lines, one in each
  note, were kept. The unclear row was carried and still not compared.
- 5: carried over: the diff does not change source, date or cutoff rules.
- 6: re-tested. The rule now reads "Leave every old file unedited, in place and
  undeleted" (`research-notes.md:168-169`), which still forbids editing, moving and
  deleting. In the copy with the added `- Update` note, all 82 old files match.
- 7: re-tested by repeating the file, hash and source checks over 2025Q4 and 2026Q1;
  results are unchanged. The two quarters were not researched again.
- 8: re-tested. None of the eight scripts exists. Outside tests, the searched names appear
  only in `docs/migration.md` and the old-format recognition rule.

UI flows re-tested:

- **Interrupted run:** a copy was stopped mid-update: overview with `Update in progress`,
  forecast note already updated for NVIDIA's 2025-09-18 Intel investment, financial note
  not. Following the skill from the saved notes, the tester read the marker and the
  updated note, finished the financial note, then the overview, and removed the marker.
  The other 53 files match their earlier hashes. The state was staged by the same tester,
  not a separate conversation. The marker does not list what remains; that came from the
  text of the updated note.
- **Earlier cutoff for a saved quarter:** asked for 2026Q1 as of 2025-06-11. The answer
  was worked out from the notes and is recorded here, not in the vault: the Q2 revenue forecast of 45.0 to 46.1 billion USD and the
  other rows dated 2025-06-11 stand; the H20 passages sourced 2025-07-14 to 2025-07-16 are
  left out. All 55 files match before and after, and none was added.
- **Cannot write to the folder:** exit 1, `Permission denied: '<vault>/locked/AAPL.md'`,
  the requested note; the folder stayed empty. The quarterly flow was still not tried.
- **Next quarter, update after a manual edit, both old-format flows and technical
  analysis:** see 2, 3, 4 and 6.
- **Carried over:** first quarter, in progress, unclear forecast, missing evidence and
  historical cutoff, whose rules the diff leaves unchanged; and industry quarter, where
  only the test for a finished company changed. That changed test was not tried.
