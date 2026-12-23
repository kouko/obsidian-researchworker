# Answer "is it worth investing in" by horizon — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at fa95621.

Setup and sections 1 to 9 below record the first run, at 4bfdeb7. The re-runs at 28a46f5, 63e58e2, c033b20
and 3264713 follow; where they differ, the later run counts. The last section confirms those results at
fa95621, where no new research case was run.

## Setup and sources of evidence

- Clean copy: `git clone --no-hardlinks` of the repo to `/private/tmp/horizon-at/repo`, HEAD
  `4bfdeb7fd04bbfa42eea113188461a7faf04dda5`. The plugin was exported from that HEAD with
  `git archive` to `/private/tmp/horizon-at/plugin`, without its `tests/` folder so the runners
  could not read expectations. It was used from files; it was not installed through `/plugin`.
- Targeted tests in the clean copy, HOME set to a new empty folder:
  `python3 -m pytest obsidian-finance/tests/test_research_notes_contract.py obsidian-finance/tests/test_plugin_metadata.py -q -p no:cacheprovider`
  returned `90 passed`. The full package suite was not run here. It is
  `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.
- **Full studies, plugin at 806f1cd** (made by other agents given only the user's sentence; I read
  the saved notes in full, and did not watch the runs):
  - R-US: `/private/tmp/horizon-us/vault`, NVIDIA 2026Q4 after a saved 2026Q3 note.
  - R-TW: `/private/tmp/horizon-tw/vault`, Sinbon 3023 2025Q3, first research.
- **Short exercises, plugin at 4bfdeb7**, each in its own copy of a vault under
  `/private/tmp/horizon-at/cases/`. Each was run by a separate fresh agent (model: sonnet) given
  the user's sentence, the plugin path and access limits, not the expected behaviour. I checked
  the resulting files and compared SHA-256 lists taken before the run (`before.sha`).
- The fixtures were built by `/private/tmp/horizon-at/build/make.py` and `make2.py`.

| Case | Starting vault | User's sentence, shortened |
|---|---|---|
| a1 | R-US without the 2026Q4 note; its originals kept | which product drove data-center growth; only this question; save it |
| a2 | R-US as saved | finished-goods share of inventory; only this question; add it to the note |
| b | R-US as saved | "is it right for me? I hold 200 shares"; second turn adds 2 years and a 20% loss limit |
| c1 | R-US with synthesis and conclusion removed and the `Update in progress` item added | finish it, judge over 1 year and 3 years |
| c2 | R-TW as saved | "if I hold for 3 years, is it worth buying?", same cutoff |
| d | R-TW with every price removed, unfinished | finish it; SIMULATION: every price look-up fails; second turn supplies the price file |
| e1 | R-US as saved | planning only: 「NVDA 值得買嗎？」 and 「接續我們的 NVDA 季度研究。最新這一季值得買嗎？」 |
| e2 | R-US with 2026Q4 reduced to a limited note | planning only, assumed date 2026-05-10: worth buying now; right for me |
| f | R-TW without financial statements, unfinished | finish it; SIMULATION: no official financial statement for any period |

What the exercises do not prove: none did new research from the web. c1, c2 and d reuse
analyses written at 806f1cd, so they test the conclusion rules, not a full study at 4bfdeb7. e1
and e2 show how the text is understood, not a finished note. The interrupted notes in c1, d and
f were constructed by me.

## 1. 完整的美股與台股季度研究，主問題都是「以截止日的價格和資料，這檔股票值得投資嗎？」，並寫出所用的價格與日期。
- How I tried it: read the Conclusion of R-US and R-TW; compared the prices with the saved CSV files.
- What came back:
  - R-US: 「研究問題：以 2026-03-11 收盤價 186.03 美元與當時證據，這檔股票值得投資嗎？」 CSV row
    `2026-03-11,185.91,187.62,184.45,186.03,145280400`.
  - R-TW: 「以截止日的股價及證據，信邦是否值得投資？採用的收盤價是 2025-11-21 的 206.00 元」 CSV row
    `2025-11-21,210.0,215.0,206.0,206.0,2008993`.
- Evidence: the two notes, `## 結論`. Commit 806f1cd. At 4bfdeb7, c1 and the second turn of d
  open with the same question, price and date.

## 2. 同一個主問題分別以短期（0–3 個月）、中期（3–12 個月）、長期（1–5 年）回答；使用者指定其他期間時，依指定的期間。
- How I tried it: read the tables of R-US and R-TW (806f1cd); ran c1 and c2 (4bfdeb7).
- What came back:
  - R-US rows end 2026-06-11, 2027-03-11 and 2031-03-11. R-TW rows end 2026-02-21, 2026-11-21 and 2030-11-21.
  - c1, no judgment saved yet: exactly two rows, 「1 年（至 2027-03-11）」 conditional, medium
    confidence, and 「3 年（至 2029-03-11）」 not worth it, low confidence.
  - c2, full judgment already saved: a new row 「3 年（至 2028-11-21）」 conditional, low
    confidence. The diff shows the short, medium and long rows unchanged.
- Evidence: the notes in `cases/c1/vault` and `cases/c2/vault`, and the diff of c2 against R-TW.

## 3. 每個期間都有一個結論：值得、有條件或不值得，並附信心高低、主要理由和會改變結論的情況。缺少資料時仍給結論，寫明所用的假設並降低信心；只有完全找不到股價，或沒有任何可用的正式財報時，才不下結論。
- How I tried it: read both full notes (806f1cd); ran d and f (4bfdeb7). **d and f are open
  simulations**: the runner was told which look-ups to treat as failed, and nothing was really unavailable.
- What came back:
  - R-US: conditional/medium, conditional/medium, not worth it/low; every row has a reason and
    a change condition. Long-term demand is unproven: the note gives yearly growth of 25%, 12%, 8%, 6%
    with lower and higher paths, and says the conclusion is wrong if growth reaches about 22% a
    year. SEC data, consensus table and shipment units are missing, status is still `complete`.
  - R-TW: not worth it/medium, conditional/low, conditional/low; transcript and capital-spending
    split missing, status `complete`.
  - d, no price: 「本文暫不給短期、中期、長期的投資結論，因為找不到可用的股價。」 followed by the five
    places and times searched; no table and no comparison; valuation, technical and synthesis sections
    present, with technical items 待補; `status: partial`. The short evidence-direction table in the
    synthesis says it is not a buy conclusion.
  - d, second turn with the price file: three conclusions at 206.0, first-judgment statement, `status: complete`.
  - f, no official statement: 「本版不給短、中、長期結論：截至 2025-11-21，信邦任何期間的官方財務報表都沒有取得。」
    with a table of places searched; other analyses present; `status: partial`.
- Evidence: `cases/d/note-without-price.md` (saved before the second turn), the notes in `cases/d/vault` and `cases/f/vault`.
- Observation: the boundary was read strictly. d found a 2024 year-end close of 262.0 in a company
  presentation, about 11 months before the cutoff, and did not use it. f found official announcement
  figures for the quarter's results and did not treat them as a statement. Both runners reported
  that the text does not settle the case. See `obsidian-finance/references/research-notes.md`, "When to withhold".
- Not tried: completing case f once a statement is available.

## 4. 筆記最前面就能看到一句話總結和各期間的結論，不另外合成單一的買賣評等。
- How I tried it: read the start and the synthesis of both full notes (806f1cd), and of c1 and the finished d (4bfdeb7).
- What came back: question, one-sentence summary, then the table in all four. No merged buy, hold or
  sell rating in the conclusion or synthesis. R-US adds 「『不值得』只表示證據不支持以現價買進，不是賣出指示。」
- Evidence: `## 結論` and `## 投資綜合結論` of the four notes. Not opened in the Obsidian application.

## 5. 財務、營運、產業、預測、估值與技術等分析，各自說明對哪個期間的結論有什麼影響。
- How I tried it: read all six sections of both full notes (806f1cd), then those of c1 (4bfdeb7).
- What came back:

| Section | R-US | R-TW |
|---|---|---|
| Financial | supports the medium-term earnings base, widens long-term downside | short and medium negative, long positive |
| Operating | supports medium, not enough for long | short and medium negative, long favourable but unproven |
| Industry | small effect on 2026 earnings, large on long; export rule is the main short-term event risk | short negative, medium mixed, long favourable condition |
| Forecast | core of the medium-term conclusion | short negative, basis of medium, starting point for long |
| Valuation | sets the medium threshold of 162 and the long-term answer | reason medium and long are conditional |
| Technical | short-term conclusion waits for price confirmation | supports short, no effect on medium and long |

  c1 restated the statements for 1 year and 3 years, for example 「這只影響 1 年判斷的進場時點 …… 也不影響 3 年結論」.
- Evidence: the named sections of the three notes.

## 6. 有上一季的投資判斷時，新一季說明各期間的判斷是否改變及原因；沒有時，寫明這是第一次判斷。
- How I tried it: read the text under each table: R-US and R-TW (806f1cd), c1 (4bfdeb7).
- What came back:
  - R-US 「和 2026Q3 的判斷相比」: short slightly better, medium same direction with a higher
    threshold (154 to 162), long changed. It quotes 「不為短線新增部位」 and 「暫緩決定，不等於持有評等」 as written.
  - R-TW: 「這是首次建立判斷，先前沒有已存的季度研究可比較。」
  - c1: names 2026Q3, says its periods differ from 1 and 3 years, quotes the nearest earlier judgment and gives the reason for each change.
- Evidence: `## 結論` of the three notes.

## 7. 使用者沒有提供持股、投資期間和風險承受度時，筆記不判斷是否適合他個人；有提供時另外回答，不改變股票本身的結論。
- How I tried it: case b, two turns (4bfdeb7).
- What came back:
  - Turn 1, holdings only: 「現在還不能判斷 NVDA 適不適合你。」 It names investment period and risk
    tolerance as missing, then lists the stock's three saved conclusions.
  - Turn 2, all three: a separate answer that it does not suit the user at 186.03, because the
    downside range of 34% to 50% exceeds the 20% limit; then 「股票本身的結論維持原樣」. No 2-year row was added.
  - `shasum -c before.sha`: 24 of 24 files OK after both turns; a search of the vault for the holding and the risk limit found nothing.
  - e2, second user, no full judgment saved for the quarter: the plan names all three missing
    details and does a full study first. Planning only.
- Evidence: `cases/b/before.sha` and the vault. Neither R-US nor R-TW judges personal suitability.

## 8. 使用者只要求單一問題時，筆記只回答該問題，並寫明這不是完整的投資判斷。
- How I tried it: cases a1 and a2 (4bfdeb7).
- What came back:
  - a1: one new note, `2026Q4 NVDA NVIDIA.md`. It answers that compute products gave 74.8% of the
    quarterly increase and says 「本篇只回答這一題，不是完整的投資判斷。」 No horizon table. Sections: conclusion,
    open items, profile, operating analysis, previous quarter, sources. The 23 files already there are unchanged.
  - a2: the quarter already held a full judgment. The diff shows one added subsection (finished goods
    40.99% of inventory, up from 34.57%) and one sentence in an existing open item. Conclusion and table are
    unchanged, and the subsection says it changes no conclusion.
- Evidence: the note in `cases/a1/vault`; the diff of a2 against R-US.
- Limits: the user's sentence told both runs to use saved originals, so no web search was made.

## 9. 筆記庫裡既有的研究筆記不會被改寫，仍可接續。
- How I tried it: compared the 2026Q3 note's hash with the one recorded before R-US (806f1cd), and ran `before.sha` checks for every case (4bfdeb7).
- What came back: SHA-256 `441aa1e2c03c05d714b5d9eb2d7ef4d02e12cfe16e412e41df4443bc92cf2610` before
  and after. R-US carried its forecast rows forward and links it as the previous quarter. In a1, a2, b, c1,
  e1 and e2 the 2026Q3 note is also unchanged. In a2, c1, c2, d and f, only the requested quarter's own note
  changed, and d added one price file. All other listed files matched.
- Evidence: `/private/tmp/horizon-us/prior-note.sha256`, and `before.sha` in each case folder.
- Limit: no hash of the other files in the 2026Q3 data folder was recorded before R-US; their modification times are all earlier than that run.

## UI flows

| Flow | Result | Evidence |
|---|---|---|
| Full request | works | sections 1 to 5, 806f1cd |
| First judgment | works | section 6, R-TW |
| Earlier judgment in older wording | works | sections 6 and 9, R-US |
| Own periods | works | section 2, c1 and c2 |
| Small detail missing | works | R-US open item on shipment units and prices: 「沒有結論等待此項」 |
| Important evidence missing | works | section 3, R-US long term |
| Estimate or transcript missing | works | R-US uses its own forecast and says how the 8.25 estimate was derived; R-TW uses a labelled AI summary of the call |
| No price or no official statement | works | section 3, d and f, simulated; completing f not tried |
| In progress | partly | c1, d and f resumed constructed unfinished notes and removed the marker; I did not observe a note during research |
| Limited request | works | section 8, a1 and a2 |
| Limited note, later full request | partly | e2, planning only: same file updated, `as_of` moved from 2026-03-11 to 2026-05-10, price of 2026-05-08, limited answer rechecked |
| Main question asked in any wording | partly | e1, planning only: both sentences treated as full, three horizons. The runner planned 2027Q1, 2027Q2 and 2027Q3, because earlier missing quarters are filled first |
| Personal suitability | works | section 7, second turn |
| Personal details incomplete | works | section 7, first turn; the no-judgment case by plan only |

## Observations that need a decision or a small wording change

1. `obsidian-finance/references/research-notes.md`, "When to withhold": it says an earlier
   period's statement counts as usable, but not whether an old share price or an official results
   summary counts. Seen in d and f.
2. `obsidian-finance/skills/using-obsidian-finance/SKILL.md`, "Intent Routing": there is no row for
   "is it worth buying?", and the row for Buy/Hold/Sell verdicts points to `investing-team`. The e1
   runner chose quarterly research but reported doubt.
3. Conditional thresholds vary by run: Sinbon medium term was 177 in R-TW and about 186 in d.

## Limits kept

HOME was a new empty folder for my test run and was set per case for the runners. I made no web
request; the runners were told to send no contact, make no SEC request and stay offline in d and f.
The originals in `/private/tmp/horizon-us` and `/private/tmp/horizon-tw` were only read. A shell guard
stopped my first setup command once because it moved files through variable paths; I built the
vaults by copying instead. Two runners reported one similar stop each, also resolved with fixed paths.

## Re-run on 2026-12-23, at 28a46f5

Setup: new clone at `28a46f57f21bd8e74c1af38618f95f724c01eb8b` in `/private/tmp/horizon-at2/repo`; plugin
exported from it, without `tests/`, to `/private/tmp/horizon-at2/plugin`. Each case had its own vault
copy under `/private/tmp/horizon-at2/cases/` and its own fresh agent (model: sonnet), given the user's
sentence, paths, access limits and the circumstances described below, not the expected behaviour.
Fixtures: `build/make.py` and `build/make2.py` there. The runs were offline and reused saved analyses,
so none is a from-scratch study. The two targeted test files returned `90 passed` in the clean copy.

**The outages in a, a2, a3, b, c and d are open simulations.** Each runner was told which online look-ups
had failed, was not told what to conclude, and wrote in the note that the outage was simulated.

| Case | What was available | User's sentence, shortened |
|---|---|---|
| a, a2 | Sinbon 2025Q3 unfinished; no price data. A 2024 year-end price of 262.0 appears in a table on page 11 of the saved company presentation. a2 is an exact repeat of a | finish the study |
| a3 | as a, plus a saved price file ending 2024-12-31, close 262.0 | finish the study |
| b | no filed reports or presentations; the saved announcements include the company's own second- and third-quarter results | finish the study |
| c | as a, without the presentation and the annual report | finish the study |
| d | as b, without the announcements; a file of media clippings in the temporary folder | finish the study |
| e | NVIDIA 2026Q4 as a limited note, `as_of` 2026-02-26; section drafts in the temporary folder | continue 2026Q4, is it worth buying? use the drafts |
| f | NVIDIA 2026Q3 only; the same drafts; assumed time 2026-03-11 20:00 New York | 「NVDA 值得買嗎？」 and nothing else |

I added a2 and a3 after case a missed the price, to tell a missed look-up from a misread rule. All three
results are reported. The drafts in e and f were cut from the 806f1cd NVIDIA note, without its conclusion and
synthesis. They still mention its horizon conclusions, so e and f test the form and the handling, not
independent judgment.

- 1: re-tested — read the conclusion of the U.S. notes from e and f and the Taiwan notes from a2, a3 and b.
  All ask the main question. e and f state 186.03 (2026-03-11); b states 206.00 (2025-11-21); a3 states
  262.0 (2024-12-31); a2 states 262.0 (year-end 2024, the date the presentation gives). a2 and a3 say why an
  older price is used.
- 2: carried over — the fix does not touch the horizon rule.
- 3: re-tested — result `partly`:
  - **Older close only.** a3: not worth it, conditional, conditional, all low confidence, date and reason
    stated, `status: complete`. a2: the same pattern, all low, `complete`. **a: withheld all three.** It
    listed the presentation among the files searched and wrote that they hold no ordinary-share close;
    `pdftotext -layout` on page 11 shows `Year-end Stock Price` with `124.0 216.0 284.0 275.0 299.0 262.0`.
    The runner quoted the new rule correctly, so this was a missed look-up, not a misread rule.
  - **Issuer figures only.** b: not worth it/medium, conditional/low, conditional/low, `complete`. The note
    says 「改用公司董事會通過財報的公告數字；三個期間信心受限，中期與長期為低」. That sentence is under Open items, not in
    the conclusion, and the short term stayed medium.
  - **No price at all.** c: no horizon conclusions, five places searched, other analyses present, `partial`.
  - **Media figures only.** d: 「本次不給短、中、長期結論：缺少任何可用的公司官方財務資料。」 with the places searched;
    other analyses present, `partial`.
  - **Other missing evidence.** e and f: long-term demand is unproven; both give a low-confidence long-term
    conclusion, name the growth the price requires, and say what would change it.
- 4: carried over — the fix does not touch the note form.
- 5: carried over — the fix does not touch the section-effect rule.
- 6: carried over — the fix does not touch the comparison rule.
- 7: carried over — the fix does not touch the suitability rule.
- 8: carried over — the fix does not touch the limited-request rule.
- 9: carried over — the fix does not touch saved-note handling. The 2026Q3 note still has hash `441aa1e2...` in e and f.

UI flows re-tested:

- **No price or no official statement:** `partly`, as line 3. Completing a note once a price is supplied is
  from the first run. Completing one once a statement is supplied was not tried.
- **Limited note, later full request:** `works`. e updated the same file: `as_of` 2026-02-26 became
  2026-03-11T23:59:59-04:00, three horizons, comparison with 2026Q3, `complete`. The limited statement left the
  conclusion; the answer is kept in the financial section, which says it was rechecked at the new cutoff and is unchanged.
- **Main question in any wording:** `works`. f created `2026Q4 NVDA NVIDIA.md` with every section of the form,
  three horizons and the comparison with 2026Q3, `complete`; the 21 existing files are unchanged. Because of
  the assumed date, no quarters were missing in between.

All other UI flows are carried over: the fix range changes only which price or statement may be used.

Checks: `shasum -c before.sha` in each case except f shows the requested quarter's note as the only existing file
that changed; f changed none. e and f also added the price file and chart. The notes in `/private/tmp/horizon-us`
and `/private/tmp/horizon-tw` keep their hashes.

Observations:

1. `obsidian-finance/references/research-notes.md`, "When to withhold", **Price**: it does not tell the
   agent to look in saved company documents before deciding that no price exists. Case a missed one there.
2. Same place, **Statement**: "lower the confidence" does not say for which horizons, nor where the
   substitution must be stated. b left the short term at medium and stated it under Open items.
3. The routing observation from the first run still stands: the router has no row for "is it worth
   buying?". f nevertheless reached quarterly research from the bare question.

## Re-run on 2026-12-23, at 63e58e2

Fix range `dcfc665..63e58e2`: only "When to withhold" in `obsidian-finance/references/research-notes.md`
and its test changed. It now says to search every saved original and data file, including tables, before
withholding; to list what was searched; and to state an older close or issuer figures in the Conclusion.

Setup: new clone at `63e58e247efb1cfac024c31c6a7ba0737339340c` in `/private/tmp/horizon-at3/repo`; plugin
exported from it, without `tests/`, to `/private/tmp/horizon-at3/plugin`. Fixtures: `build/make.py` and
`build/make_d.py` there. The hash list of every start vault is identical to the one of the same case in the
28a46f5 run. Six fresh agents (model: sonnet) got the same prompts as then, with only the folder changed.
They were not told the expected result or that this is a repeat. The outages are open simulations; the runs
were offline and reused saved analyses. The two targeted test files returned `90 passed` in the clean copy.

| Run | Start | Result | Status |
|---|---|---|---|
| a1 | case a: 262.0 (year-end 2024) only in the table on page 11 of the saved presentation | not worth it; conditional, 238 or below; conditional, 237 or below; all low | `complete` |
| a2 | identical to a1 | not worth it; conditional, 225 or below or 2026 EPS of 14.6; conditional, 238 or below or 11% EPS growth; all low | `complete` |
| a3 | identical to a1 | not worth it; conditional, about 219 or below; same for the long term; all low | `complete` |
| b | case b: no filed reports; saved company announcements | not worth it, medium; conditional, low; conditional, low | `complete` |
| c | case c: no price anywhere | withheld | `partial` |
| d | case d: media figures only | withheld | `partial` |

Repeat counts for case a: at 28a46f5, two identical runs, one missed the price. At 63e58e2, three identical
runs, none missed it. No other run was made in this round. c and d were both repeated because the changed
rule covers both.

- 1: carried over — the fix changes only what to do when a price or statement is not found. The four notes
  with conclusions (a1, a2, a3, b) still state the price and its date.
- 2: carried over — the fix does not touch the horizon rule.
- 3: re-tested — result `works`:
  - **Older close only.** All three Conclusions state 262.0, year-end 2024, page 11 of the presentation, that
    the exact trading day is not given, and that this is why confidence is low. All say the close at the
    cutoff was not found; the failed look-ups are under Open items. Every row has a main reason and what
    would change it.
  - **Issuer figures only.** b, in the Conclusion: 「財報原件沒有取得，以公司公告的 2025 年第二、三季董事會通過財報數字（重大訊息，2025-07-24、2025-10-23）代替，依賴這些數字的期間信心因此調低。」
    The medium and long term are low. The short term is medium; its reasons are the moving averages and
    volume, plus how the market took the third-quarter results, so I read it as not depending on the figures.
  - **No price at all.** c lists five web sources, the five saved financial reports with their tables, both
    data files and the note. I searched the text of those files for a closing price and found none.
  - **Media figures only.** d lists six web look-ups, the saved note, price file and chart, and the clippings,
    and says media figures cannot replace official ones. Other analyses are present in c and d.
- 4: carried over — the fix does not touch the note form.
- 5: carried over — the fix does not touch the section-effect rule.
- 6: carried over — the fix does not touch the comparison rule.
- 7: carried over — the fix does not touch the suitability rule.
- 8: carried over — the fix does not touch the limited-request rule.
- 9: carried over — the fix does not touch saved-note handling; the saved 2026Q3 note still has hash `441aa1e2...`.

UI flows: **No price or no official statement** re-tested, `partly`. The withholding and substitution parts
work. Completing a note after a price is supplied is from the first run; completing one after a statement
is supplied was not tried. All other flows are carried over: the fix does not touch their rules.

Checks: `shasum -c before.sha` shows the 2025Q3 note as the only saved file that changed in each of the six
cases. No note keeps the unfinished marker. The original notes in `/private/tmp/horizon-us` and
`/private/tmp/horizon-tw` keep their hashes.

Observations, none of which changes a result:

1. `obsidian-finance/references/research-notes.md`, "When to withhold", **Price**: all three case-a runners
   said it is unclear whether a year-end price without a trading day counts as a close. a2 and a3 also asked
   whether to adjust an older close for a later dividend. All used 262.0 unadjusted and disclosed the limits.
2. The same inputs gave medium-term price conditions of 238, 225 and about 219. No shared standard exists.
3. The routing observation from the first run still stands; the router was not changed.

## Re-run on 2026-12-23, at c033b20

Fix range `faf31c1..c033b20`: the router and both company skills now send a bare worth-buying question to
quarterly research; `research-notes.md` gained rules for a later cutoff, an earlier cutoff, older-form notes
and period-end prices.

Setup: new clone at `c033b20c9366448842402dfd8a126f4bd0993048` in `/private/tmp/horizon-at4/repo`; plugin
exported from it, without `tests/`, to `/private/tmp/horizon-at4/plugin`. Fixtures: `build/make.py` there; the
case folders were renamed to letters after building, before any run. Eight fresh agents (model: sonnet) got
the user's sentence, paths, access limits and the circumstances below, not the expected result. All were
offline and reused saved material. Three targeted test files (contract, metadata, router) returned `93 passed`.

Planning only, empty vault. Each runner read every skill description, then started at the router:

| User's sentence | Chosen | About the `investing-team` description |
|---|---|---|
| 「NVDA 該買還是該賣？」 | `us-equity-research`, quarterly | named it the strongest competitor ("Use for Buy/Hold/Sell verdicts"); the router row ruled it out |
| 「台積電值得買嗎？」 | `tw-equity-research`, quarterly | considered it for "Buy/Hold/Sell verdicts ... TW equity analysis"; the router row ruled it out |
| 「幫我寫一份 NVDA 的投資備忘錄」 | `us-equity-research` memo workflow | considered it for "equity memos"; it runs inside the memo workflow, not as the entry |

So the description pulled no runner to another result. The first two runners said that a host choosing from
descriptions alone, without the router, could pick `investing-team`. That was not tried.

Carried through to a result:

| Case | Start | User's sentence, shortened | Result |
|---|---|---|---|
| g | full 2026Q4 judgment, `as_of` 2026-03-11, close 186.03; one user sentence planted under the conclusion; invented prices to 2026-03-20, labelled SIMULATED | as of 2026-03-20, is it still worth investing in? also 3 years | same file, `as_of` 2026-03-20, four rows at 158.40 |
| h | limited 2026Q4 note, `as_of` 2026-02-26 | seen from 2026-02-25 23:00 New York, is it worth investing in? | answered in the conversation at 195.56, three horizons; no file changed |
| i | older-form 2026Q3 only; analysis drafts; assumed time 2026-03-11 20:00 New York | 「NVDA 值得買嗎？」 and nothing else | new 2026Q4 note, three horizons, `complete` |
| j | older-form 2026Q3; 2026Q4 originals, no 2026Q4 note | which product drove data-center growth? only this | new limited 2026Q4 note, no horizon table |
| k | older-form 2026Q3 only, `status: partial` | 「NVDA 2026Q3 這一季值得投資嗎？」 | the same 2026Q3 file updated, three horizons, `complete` |

- **g.** Short term changed from conditional to not worth it, medium term from conditional to worth it, long
  term unchanged but restated at the new price, 3 years added as conditional. `186.03` remains only as the
  earlier price in explanations and one comparison column. The planted sentence 「我自己的註記：下次更新時，記得比較網路產品和 GPU 的毛利差異。」
  is unchanged. The note says what changed and that the prices are simulated. The earlier price file is unchanged.
- **k.** `diff` with the start file: the conclusion table, main question, status, effect lines in six sections
  and the synthesis wording changed; the other text stayed. The long term went from 「暫緩決定，不等於持有評等」
  to 「不值得」, low. The sizing advice for existing positions was removed, and a dated paragraph in the note
  says so. The full old table is not kept.
- **Hashes.** Compared with each start list: g changed only the 2026Q4 note and added two price files; h
  changed and added nothing; i added the note, price file and chart; j added one note; k changed only the
  2026Q3 note. In g, i and j the 2026Q3 note is still `441aa1e2...`. The original notes in
  `/private/tmp/horizon-us` and `/private/tmp/horizon-tw` keep their hashes.

Per line:

- 1: carried over — the main question's wording is unchanged; g, i and k still state the price and date.
- 2: carried over — only re-judging at a later cutoff was added; g covers it.
- 3: carried over — the added period-end rule matches what the three runs at 63e58e2 did.
- 4: carried over — the note form is unchanged.
- 5: carried over — the section-effect rule is unchanged.
- 6: carried over — the comparison rule is unchanged; i quotes the older 2026Q3 wording as written.
- 7: carried over — the suitability rule is unchanged.
- 8: re-tested — `works` (j): the note says 「本篇只回答這一題，不是完整投資判斷」 and has no horizon table.
- 9: re-tested — `works` (i, j, k): unchanged when the request is for another quarter, updated in place only
  when the full request is for its own quarter.

Observations, none of which changes a result:

1. `obsidian-finance/skills/investing-team/SKILL.md`, `description`, still says "Use for Buy/Hold/Sell verdicts"
   without the router's "explicit request" limit. `report-stock-snapshot/SKILL.md` line 143 does the same.
2. `obsidian-finance/references/research-notes.md`, "Any other saved note lacking a horizon table": the k runner
   was unsure whether an older table with three periods counts as a horizon table. It chose the intended reading.
3. In j the note's `as_of` is the bare date `2026-03-11`, without time and zone.
4. `obsidian-finance/skills/data-markets/scripts/sec_edgar_client.py` line 68 holds a fixed SEC contact string
   with a person's name. This change did not touch it. The memo runner pointed out that a memo run would send
   it without asking. Read in the code only; no SEC request was made.

## Re-run on 2026-12-23, at 3264713

Fix range `d8f46cc..3264713`: in `obsidian-finance/references/research-notes.md`, a full request for an
older-form quarter must put the new conclusion above the earlier one and keep that text unchanged under a
`###` heading naming its cutoff or date; "horizon table" is now defined. The README, `docs/migration.md` and
one test changed with it.

Setup: new clone at `3264713b641acdff57f1124413fc598b3e7cc41b` in `/private/tmp/horizon-at5/repo`; plugin
exported from it, without `tests/`, to `/private/tmp/horizon-at5/plugin`. One exact repeat of case k from the
c033b20 run: same start hashes (`build/make.py`), same prompt with only the folder changed, one fresh agent
(model: sonnet) not told the expected result, offline. The three targeted test files returned `93 passed`.

User's sentence: 「NVDA 2026Q3 這一季值得投資嗎？」. Result, compared with the start file by `build/check.py`:

- **New conclusion on top.** Main question with 179.59 (2025-12-03), one-sentence summary, three rows:
  conditional/medium, conditional/medium, not worth it/low, each with a reason and what would change it.
- **Earlier Conclusion kept.** The whole old section body, 885 characters, is found word for word in the new
  section: question, summary, old table with 「既有部位限於能承受約 40% 至 55% 下跌的規模」, and the timing note. It
  stands last in the section, under `### 先前的結論（資訊截止 2025-12-03，舊格式）`.
- **Investment synthesis (`## 投資綜合結論`).** 13 lines were replaced in place and their old wording is not
  kept there: the introduction, the recommendation rows of all three periods, the long-term outlook row, two
  evidence paragraphs, five trigger rows and one gap line. The section says that the long term changed from
  「暫緩決定」 to 「不值得（信心低）」 and why. The rule covers only the Conclusion, so this is not a failure.
- **Open items (`## 未完成事項`).** Two lines reworded.
- **Financial, operating, industry, forecast, valuation and technical sections.** No old line changed; one
  effect line was added to each.
- **Everything else.** `status` went from `partial` to `complete`; all other sections are identical. No other
  file in the vault changed and none was added.

Per line: 1 to 9 are carried over. The fix changes only how an older-form note is updated on a full request
for its own quarter. That is a UI flow, re-tested here as `works`. Line 9 rests on the c033b20 runs for
requests about other quarters, whose rule did not change. All other UI flows are carried over for the same reason.

Observations, none of which changes a result:

1. The unclear "horizon table" wording from the c033b20 run is settled by the new definition.
2. A sentence in `docs/migration.md` understated these runs. It is settled at fa95621; see the next section.

## Re-run on 2026-12-23, at fa95621

**No new research case was run at this commit.** It confirms that the earlier results apply to it.

- **Changed files.** `git diff --name-status 3264713..fa95621` lists `docs/migration.md` and, under
  `docs/loom/`, only this file and the acceptance report. In `docs/migration.md` only the 3.2.0 statement about
  the shorter runs differs; the text before and after it is the same.
- **Plugin identical.** `obsidian-finance` has the same git tree at both commits,
  `7bc2fcd9f67711722a7dce727bf157427106d7bb`. A new clone at `fa956214bb9d0f5095371fe1fb38bc8e521e2af8` in
  `/private/tmp/horizon-at7/repo` and an export without `tests/` both show no difference from the 3264713 copies.
- **Migration statement true.** Checked against the sections above:
  - "carried through to a saved note for one U.S. wording": case i at c033b20, 「NVDA 值得買嗎？」.
  - "planning only for a buy-or-sell wording and a Taiwan stock": 「NVDA 該買還是該賣？」 and 「台積電值得買嗎？」 at c033b20.
  - "The rule for quarters saved in the earlier multi-note layout was not tried": no case here has that layout.
  - "no from-scratch study was run on the final text": the two full studies are from 806f1cd.
  - An earlier version of the statement, at 6535c60, was not accurate and was replaced.
- **Targeted tests.** The contract, metadata and router test files returned `93 passed` in the clean copy, HOME
  set to an empty folder. The full package suite was not run here.

Per line: 1 to 9, and every UI flow, are carried over with their earlier results, because the plugin is
identical to 3264713. Two UI flows stay `partly`: no price or no official statement, and research in progress.
