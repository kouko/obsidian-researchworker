# 季度研究筆記預設遵守原本的 Obsidian 筆記規則 — acceptance test evidence

Tried on 2026-12-24, in a clean copy of the project at
7a61a6eaf7a0ffe9dc9c77021ac4978b3754908b. The present result is in the last section,
"Re-run on 2026-12-24, at 7a61a6e…". The sections before it are history: the first run, at 9712f4f
(`9712f4f5df783a66b1a046e4c8f2397d172b9975`; comparison copy at cbb36ca), and the re-runs at
b7e4256139c89da4701c9befa2caaa4a104f7397 and 28b1d8240f7f22832a984f7def35fc7bfa26e814.
Working folder: `/private/tmp/acc-note-form` (temporary, not in the repository).

## Setup

- Two fresh clones, `clean` at 9712f4f and `old` at cbb36ca. Both plugins loaded from
  them with `claude -p --plugin-dir`; no setup step failed.
- Each session: `claude -p <prompt> --model <sonnet|opus> --setting-sources project
  --strict-mcp-config --plugin-dir <clean>/... --disallowedTools WebSearch WebFetch
  Bash(curl:*) Bash(wget:*) Bash(git:*) --output-format stream-json`. HOME and the Claude
  login were the normal ones.
- `sandbox-exec` wrapped every session: no read of `~/.config/obsidian-finance`
  (checked: `ls` returned `Operation not permitted`), no access to the real vault, no
  write to the installed plugin cache, `~/GitHub` or the original 3023 sample.
- Source material was supplied as files. The companies NFRB and 8899, the
  warehouse-robot market and the 3023 2025Q4 material are invented test data. Prompts gave the
  scope, cutoff and folder, and said nothing about note format.
- 28 note sessions (21 Sonnet, 7 Opus) and 2 prose readers (Opus). All exited 0.

**Which copy was read.** Each session's first event lists its plugins:
`obsidian-finance 3.3.0` and `obsidian 5.2.5` with paths under
`/private/tmp/acc-note-form/clean/`, and `obsidian 5.2.4` under `old/` for s11 and s11r1.
The user's settings were not loaded, so no installed copy was present. No session
used a path in `~/.claude/plugins/cache`. The sentence "Never start a list item with
a citation, because Obsidian shows", which exists only in the new text, appears in the
read results of every finance session except s05 and s05r1, which loaded no skill.

**Checker.** `tools/check.py` checks the box under Conclusion, contents targets against
headings (exact match, order, none missing), section order, citation-to-entry match,
shared URLs or titles, entry fields, list items starting with a citation, a citation
followed by `(`, source links in the text, units, local files and a leftover marker. Before
use it passed a correct sample and caught all 12 seeded faults.

| Session | Model | Plugins | Case |
|---|---|---|---|
| s01 | Opus | both | new U.S. note |
| s04 | Sonnet | finance | new U.S. note |
| s02, s02r1, s02r2 | Sonnet | finance | new Taiwan note |
| s03, s03r1, s03r2 | Sonnet | finance | new industry note |
| s16 | Opus | finance | new industry note |
| s09 / s09r1 | Sonnet / Opus | both / finance | limited request |
| s17 | Sonnet | both | U.S. note with no price available |
| s12 / s13 | Sonnet / Opus | both / finance | update of the s01 / s02 note: two new sources, one withdrawn |
| s14 / s15 | Sonnet / Opus | both | resume of the s04 note: text cites [7], list ends at 6 |
| s05, s05r1, s05r2 | Sonnet | both | update of the earlier-form 3023 note, skill not named |
| s05c / s06 | Sonnet / Opus | both | same update; s05c names the skill |
| s08 | Sonnet | both | resume of an unfinished earlier-form 3023 note |
| s07 / s07b | Opus / Sonnet | both | 3023 2025Q4 continued from the earlier-form 2025Q3 note |
| s10, s10r1 / s11, s11r1 | Sonnet | obsidian new / old | ordinary research note |

18 new-form notes: s01, s02, s02r1, s02r2, s03, s03r1, s03r2, s04, s07, s07b, s09,
s09r1, s12, s13, s14, s15, s16, s17.

## 1. 新的美股、台股與產業季度筆記，開頭用醒目的摘要框寫出結論，接著有目錄，目錄的每一項都能跳到對應的章節。
- How I tried it: the 18 notes above, run through the checker, and most read in full.
- What came back: 18 of 18 have the box directly under 結論 and a contents list in heading
  order. Every link equals a heading character for character; none is missing or extra.
- Not tried: rendering and clicking in Obsidian. The app is installed, but opening a test
  vault would register it in the user's own app settings, which was out of bounds.

## 2. 正文以論文式的編號標示來源，需要時附上頁碼或錄音時間；同一個來源在整份筆記只用一個編號。
- What came back: 18 of 18 use numbers. The 10-Q was cited at pages 4, 6, 7, 14, 21 and 24
  under one number, the call at `[3, 12:40]`, `[3, 21:05]`, `[3, 38:15]` and `[3, 61:35]`. No two entries
  share a URL or title, no list item starts with a citation, and no citation is followed by `(`.
- Miss, 1 of 18 (1 of 4 industry notes): s03 line 133 names an unused source with its
  raw URL in the method section: `GridView Research 的市場規模資料（https://gridview.example/warehouse-robots）`.
  s03r1, s03r2 and s16 do not.

## 3. 文末有編號的來源清單，正文的每個編號都對得到一筆；每筆寫明標題、發布者、網址、語言、發布日期與查閱日期，有本機原件時附上連結。
- What came back: 18 of 18 have an entry for every number cited; every linked local file exists.
- Entries without a URL: s12 [11] and s13 [10] (a withdrawal notice supplied without one) and s15 [7]
  (a source that no longer existed, see 7). All three say so.
- Miss: the unknown date is left in English in a Chinese entry in 5 of 5 new Sonnet notes that
  cite an undated source (s02, s02r1, s02r2, s03r2, s07b), for example `發布 published unknown`
  in s02r1. Opus translated it in 3 of 3 (s01, s07, s16).
  Likely cause: `research-notes.md` "Source entries" says write `published unknown` with no
  "in the note's language", and the Chinese word list under "Headings" has no term for it.

## 4. 筆記有一節說明研究方法與限制：查了什麼、沒有找到什麼，以及來源可能的偏差。
- What came back: 研究方法與限制 is present in 18 of 18. The notes read in full state what was read,
  what was missing and the bias of company, anonymous and aggregator sources.

## 5. 筆記用書面報告的語氣，句子清楚，不省略推理步驟，專有名詞第一次出現時有解釋。
- How I tried it: two fresh Opus readers with no part in the writing checked s01 (92 sentences)
  and s02 (84 sentences) against `sentence-clarity.md` and the register rule, quoting each fault.
- What came back: both judged the note clear overall and its register right for a report.
  s01: 16 faults, 6 of which stop the reader. s02: 18 faults, 6 of which stop the reader.
- Faults that stop the reader, quoted (I confirmed them in the notes):
  - s01 line 219: 「中期條件的 70 美元相當於基準每股盈餘的 21.3 倍，比基準價值低約 7%。」 The key
    price is converted but never justified.
  - s01 line 184: the base operating margin of 17.2% has no reason beside it.
  - s01 line 322: 「因此以獲利年增 5%–14% 作為假設範圍」 gives no reason for 5% or 14%.
  - s01 line 43: 10-Q is not explained at first use, while SEC and FINRA in the same list are.
  - s02 lines 19, 199 and 207: 341 元 is both the short-term entry price and the sign of
    short-term weakness; the note does not reconcile the two.
  - s02 line 178: 「若只年增 10%，合理買價約 295 元」 gives neither the calculation nor why 10%.
  - s02 line 205: 「毛利率連續比較基期上升」 is not an idiomatic phrase.
  - s02 line 121: 「淨利轉換 78.4%」 is an invented short form, explained 30 lines later.
- Register: one spoken phrase, s02 line 207 「買在 352.5 元」; it survived the update in s13.

## 6. 財務研究特有的內容仍然保留：各期間的結論表、固定的章節順序、前期預測與實績、未完成事項、來源的發布日期與涵蓋期間，以及以億、兆表示金額。
- What came back: section order correct in 18 of 18; three horizon rows in all 11 full company
  notes with a price; no 十億, 百萬, 千元 or million in any note, from sources in USD millions and
  thousand NTD. Industry notes leave out 個別公司, as the request asked.
- Miss, 6 of 12 notes with no earlier quarter: 上一季 is left out of the headings and contents
  (s02, s02r2, s03r2, s04, s09, s17). The other six say there is none. The form says only
  analysis sections may be left out, but does not say what to write in this case.
- Miss, 1 of 7 newly written full company notes: s02 gives the medium term the confidence 中低.
  The rule allows only 高, 中, 低. Two repeats did not show it.

## 7. 接續更新同一份筆記時，既有的來源編號不變，新來源接在後面。
- How I tried it: compared entries before and after for s12, s13, s14 and s15.
- What came back:
  - s12: 1–8 kept, 9–11 new. [7], the withdrawn article, is no longer cited and is marked 不再引用.
  - s13: 1–7 kept, 8–10 new. [7] marked 不再引用（發布者已於 2026-12-09 撤下）.
  - s14: the missing entry 7 was restored with its original source; the new source became 8.
  - s15: the source of [7] had been taken away. The session kept 7 for it, marked it as not
    found, based no conclusion on it, and gave the new source number 8.

## 8. 只安裝財務外掛、沒有安裝筆記外掛時，季度筆記仍符合以上格式。
- What came back: 10 sessions with only `obsidian-finance` loaded: s02, s02r1, s02r2, s03, s03r1,
  s03r2, s04, s09r1, s13, s16. All have the box, contents, numbers, source list and method
  section. The misses listed above appear in the same way with both plugins, except 中低 and the raw URL,
  each seen once, here.

## 9. 共用的筆記規則在兩個外掛中內容相同；只改其中一邊時，測試會失敗。
- How I tried it: one fresh clone per case, one line added to one copy, then `python3 -m pytest
  obsidian/tests obsidian-finance/tests/test_research_paths_contract.py
  obsidian-finance/tests/test_research_notes_contract.py -q -p no:cacheprovider`, HOME overridden.
- What came back:

| Copy changed | Result |
|---|---|
| none | 242 passed |
| `obsidian/references/research-note-rules.md` | 1 failed, 241 passed |
| `obsidian-finance/references/research-note-rules.md` | 1 failed, 241 passed |
| `obsidian-finance/references/sentence-clarity.md` | 1 failed, 241 passed |
| `obsidian/skills/obsidian-markdown/references/sentence-clarity.md` | 1 failed, 241 passed |

- The failing test is always `test_packaged_contract_parity_and_runtime_links`. It is part of the automated
  test suite, which runs before the change is accepted and blocks it on failure. Suite
  command: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.

## 10. 筆記庫裡既有的季度筆記不會被改寫，仍可接續到下一季。
- How I tried it: copies of the real 3023 2025Q3 note, with inline links added to two forecast
  rows and one judgment row, and a user's sentence added for the update cases.
- What came back:
  - Next quarter (s07, s07b): the 2025Q3 note and its files are identical to before. The new
    note has 21 and 22 numbered sources and no inline links. In both, all 19 old forecast rows are carried, with
    citations as that note's own numbers, and the old judgments are compared by horizon.
  - Update with the skill in use (s05c, s05r2, s06): earlier form kept, new passages cite
    with source links, no box, contents or numbers, user's sentence unchanged.
  - Resume of an unfinished earlier-form note (s08): finished in the earlier form.
- Miss, 2 of 3 Sonnet sessions with this prompt (s05, s05r1): no skill was loaded for
  「用它們更新這份筆記」. The form still held, but both copied the two news articles into the vault,
  which the rules forbid. Two update prompts for new-form notes (s12, s13) and s06 did load it.

## UI flows
- New company quarter: s01, s02, s02r1, s02r2, s04, s07, s07b, and s14 and s15 once finished. See 1 to 6.
- New industry quarter: s03, s03r1, s03r2, s16. See 1 to 6.
- Limited request: s09 and s09r1 end the box with 「本筆記只回答這個問題，不是完整的投資判斷。」 and have
  no horizon table; contents list only the sections written.
- Following a citation: read from the text; numbers are plain, and the entries give URL and original.
- In progress: 4 of 4 industry sessions first saved a note whose box says 「研究尚未完成。」, with
  the contents so far and the `Update in progress` marker. 0 of 9 company sessions starting a new note did; they
  wrote the finished note in one save. "Create the note early" is the same rule in cbb36ca,
  so this is not new. The sessions were short (1 to 5 minutes) with material supplied, which may play a part.
- Conclusions withheld: s17 names the missing price in the box, titles it with the question alone,
  lists what was searched, has no horizon table and sets `partial`.
- Source without a publication date: see 3.
- Update of a new-form note: see 7. Update of an earlier note and next quarter: see 10.

## Ordinary research notes
- s10 and s10r1 (new) against s11 and s11r1 (cbb36ca), same prompt and material: all four pass the
  checks for box, contents, numbers and source list, with the same frontmatter and entry form.
  Chapter names and a top-level title vary between runs of the same version.

## Existing data
- Checksums of the original 3023 sample are the same before and after. The installed plugin
  versions are unchanged. Claude Code refreshed two of its own cache files in `~/.claude/plugins`
  (`known_marketplaces.json`, `plugin-directory-cache-v2.json`) during the run.
- One failed start: my runner passed its arguments wrongly the first time, so 12 sessions
  exited before starting and wrote nothing. They were started again.

## Re-run on 2026-12-24, at b7e4256139c89da4701c9befa2caaa4a104f7397

Fix range `9712f4f..b7e4256`: it changes `obsidian-finance/references/research-notes.md`, the U.S. and
Taiwan skills and one contract test. It changes nothing in `obsidian/` and neither shared rule file.

Setup: a new clone at the full sha, same runner, sandbox, prompts, materials and checker. Both
plugins loaded from the new clone (3.3.0 and 5.2.5, paths under `clean2/`); no installed copy and no
plugin script was used. The new rule text "Reasons for key figures" appears in the read results
of every session that loaded a skill. 14 note sessions and 8 readers, all exit 0.

| Session | Model | Plugins | Case |
|---|---|---|---|
| tu1, tu2, tu3 | Sonnet, Opus, Sonnet | both, both, finance | new U.S. note |
| tt1, tt2, tt3 | Sonnet, Opus, Sonnet | finance, both, both | new Taiwan note |
| ti | Sonnet | finance | new industry note |
| tl | Sonnet | both | limited request |
| tn | Sonnet | finance | U.S. note with no price available |
| tr | Sonnet | both | update of a new-form Taiwan note (start: the s02 note) |
| tg | Sonnet | both | resume of an unfinished new-form U.S. note |
| tq | Sonnet | both | 3023 2025Q4 continued from the earlier-form 2025Q3 note |
| te, te2 | Sonnet | both | update of the earlier-form 3023 note; te2 names the skill |
| q1a to q4b | Opus | none | readers: two each on tu1, tu2, tt1, tt2 |

New-form notes: the 12 in the rows from tu1 to tq.

Counts, against the first run:

| Item | First run | This run |
|---|---|---|
| Raw URL in the text | 1 of 18 | 0 of 12 |
| Unknown date left in English, new entries | 5 of 5 Sonnet notes | 0 of 12 notes |
| 上一季 missing, new note without an earlier quarter | 6 of 12 | 0 of 9 |
| Confidence outside 高, 中, 低 in the horizon table | 1 of 7 | 0 of 9 |
| Unfinished note saved, new company note | 0 of 9 | 7 of 9 |
| Unfinished note saved before reading material | not counted | 0 of 9 |

- 1: re-tested — checker over the 12 notes: box, contents and headings match in all.
- 2: re-tested — 12 of 12; no raw URL in any text; no shared number or duplicate entry.
- 3: re-tested — every citation has an entry and every linked file exists. tr [10] has no URL
  because the withdrawal notice was supplied without one; the entry says 網址不明. tr keeps one
  `published unknown` in an entry that was there before the update.
- 4: re-tested — 研究方法與限制 present in 12 of 12.
- 5: re-tested — **partly**. Two fresh Opus readers per note, same instructions as before.

| Note | Sentences | Faults that stop the reader, reader a / b | First run, one reader |
|---|---|---|---|
| tu1 (U.S., Sonnet) | 82 | 11 / 6 | s01: 6 |
| tu2 (U.S., Opus) | 93 | 3 / 5 | |
| tt1 (Taiwan, Sonnet) | 99 | 4 / 4 | s02: 6 |
| tt2 (Taiwan, Opus) | 106 to 109 | 8 / 5 | |

  Average 5.75 per reading, against 6. Seven of eight readings call the note broadly readable; q1b (tu1)
  says it needs these fixes first. None found a register pattern. What improved, checked by me in
  all six new company notes: each medium- and long-term buying price now has its calculation, and different medium- and long-term prices are reconciled. What remains, by kind (quotes confirmed in the notes):
  - Threshold or main assumption without a reason, 4 of 6 notes:
    - tt1 line 21, a long-term buying condition: 「其他客戶營收年增 10% 以上」. No reason anywhere in the note.
    - tt3 line 157: 「長期條件價 280 元：假設 2027 年後 EPS 每年成長 8% … 給 16 倍」. No reason for 8%, on which
      the price rests.
    - tt2 line 23: 「長期結論採用的 EPS 年成長區間為 3%～15%」. The base 10% has a reason; the two ends do not.
    - tu3 line 180: 「悲觀情境的年增 6% 與利潤率是本研究的假設。」 Named as an assumption, no reason; the
      optimistic margin of 18.0% has none either.
    - tu1 and tu2 give a reason for each scenario figure.
  - Core term used in the conclusion before it is explained, 4 of 4 notes read: 「基準估值 75 美元」 (tu2 line 15),
    「基準價值 332 元」 (tt2 line 15), 「訂單出貨比」 and 「自製計畫」 (tu1 lines 19 and 21, explained at 117 and 137),
    「甲客戶」 and 「第二供應商」 (tt1 lines 20 and 21, explained at 55 and 139). 10-Q is never explained in tu1 and tu2.
  - Missing step, 4 of 4: tu1 line 212 treats EPS growth of 15% as the revenue guidance;
    tu2 line 264 says a five-year return of 7.0% 「對一年期判斷已足夠」 with no one-year standard;
    tt1 line 190 「修正條件：11、12 月營收」 gives no level; tt2 lines 140 to 141 say in the heading that the
    margin gain mostly lasts, and end with 「無法驗證季增的來源」.
  - Unidiomatic phrase, tu1: 「競爭解釋是該客戶正在降低外購」 (line 121); 「均線由短到長依序向下排列，趨勢向上」 (line 236).
  - Small number slips: tt1 line 23 gives 22.6 億元, its own inputs give 22.5 ((69.11 − 24.02) ÷ 2);
    tt2 line 248 requires at least 2 to 1, but the rounded price of 305 元 gives 112 to 57, or 1.96.
- 6: re-tested — order, horizon table and units checked in the 12 notes. tr lowered the old note's 中低
  to 低 in the table. tr did not add the 上一季 section its starting note lacked, although the rule now says
  to keep it. tt2 line 118 has one 「6,842,315 千元」 in a cross-check of the source figure.
- 7: re-tested — tr: 1 to 7 keep their numbers, 7 is marked as withdrawn, 8 to 10 are new. tg: 1 to 6
  unchanged, the missing entry 7 restored with its original source, 8 and 9 new.
- 8: re-tested — tu3, tt1, ti and tn had only `obsidian-finance`; all pass the form checks.
- 9: re-tested — same command and method in five new clones: 242 passed unchanged; each of the four one-sided
  edits gave 1 failed, 241 passed, always `test_packaged_contract_parity_and_runtime_links`, which is part of the
  automated test suite that runs before the change is accepted and blocks it on failure.
- 10: re-tested — tq: the 2025Q3 note and its files are identical to before; all 19 old forecast rows are
  carried and cited by the new note's numbers.
- UI flow, new company quarter, industry quarter, limited request, following a citation, no price,
  source without a date: re-tested — tu1 to tt3, ti, tl, all notes, tn, and the counts above.
- UI flow, in progress: re-tested — **partly**. The unfinished box and the marker were saved first in tu1 to tu3,
  tt1 to tt3, tn and ti, and not in tl or tq. In every case the session had already read all
  the material, and in the U.S. and Taiwan cases with a price had also calculated the indicators.
  The full company note then followed in one write of all sections, 50 to 100 seconds later, so
  no finished section was saved on its own. The rule asks for the note "before acquiring or analysing
  evidence" and for each section "as soon as it is finished". The material was supplied as local files, so
  the sessions were short; a long research run with downloads was not tried.
- UI flow, update of a new-form note, next quarter from an earlier note: re-tested — see 7 and 10.
- UI flow, update of an earlier-form note: re-tested — te and te2 keep the earlier form (no box, contents,
  numbers or marker) and the user's sentence. Existing limit, left as a follow-up: te, whose prompt does
  not name the skill, loaded no skill and copied the two news articles into the vault (3 of 4 Sonnet sessions
  with this prompt over both runs). te2 loaded it and copied nothing.
- Ordinary research notes: carried over — nothing in `obsidian/` changed in the fix range.
- Not tried: display and clicking in Obsidian, for the same reason as before.
- Existing data: the checksums of the original 3023 sample still match.

## Re-run on 2026-12-24, at 28b1d8240f7f22832a984f7def35fc7bfa26e814

Range `b7e4256..28b1d82`: 6978ec4 adds the required reader check and a new order of work to the quarterly
notes; 28b1d82 merges origin/main 122e10b (table-first ordinary notes). Both shared rule files are unchanged
since b7e4256.

Setup: new clones at 28b1d82 (`clean3`) and 122e10b (`old3`), same runner, sandbox, materials and checker.
Every session listed the plugins only from these clones (3.3.0 and 5.3.1; 5.3.0 for w12). No session read an
installed copy or ran a plugin script. All exit 0, except w10, stopped on purpose.
27 note sessions (21 Sonnet, 6 Opus) and 8 Opus readers. Prompts did not mention subagents unless marked "allowed":
that prompt adds 「你可以使用 subagent。」.

| Session | Model | Plugins | Case | Reader check ran |
|---|---|---|---|---|
| w1, w1a, w1b / w1c | Sonnet / Opus | both | update of a new-form Taiwan note holding a user sentence | no, 4 of 4 |
| w1p / w1q | Sonnet / Opus | both | the same, allowed | yes / yes |
| w2 | Sonnet | both | update of the earlier-form 3023 note, skill named | yes |
| w3, w3a, w3b / w3c | Sonnet / Opus | finance | new industry note | no, yes, no / yes |
| w4, w4a, w4b / w4c | Sonnet / Opus | both | limited request | no, 4 of 4 |
| w4p | Sonnet | both | limited request, allowed | yes |
| w5 / w6 | Sonnet / Opus | both / finance | new U.S. note | yes / yes |
| w7 / w8 | Sonnet / Opus | finance / both | new Taiwan note | no / yes |
| w9 | Sonnet | both | new Taiwan note, allowed | yes |
| w10, w10r | Sonnet | both | new U.S. note stopped at 87 s, then resumed | stopped, yes |
| wn | Sonnet | finance | new U.S. note, no price available | no |
| wq | Sonnet | both | 3023 2025Q4 from the earlier-form 2025Q3 note | yes |
| w11 / w12 | Sonnet | obsidian, 28b1d82 / 122e10b | ordinary research note | not applicable |

New-form quarterly notes: 23 (all of the above except w2, w10, w11 and w12).

- 1: re-tested — checker: box, contents and headings match in 23 of 23.
- 2: re-tested — 23 of 23; no raw URL in any text, no shared number or duplicate entry.
- 3: re-tested — every citation has an entry, every linked file exists. The only entries without a URL are
  the withdrawal notice in the 6 updates, supplied without one; each says 網址不明.
- 4: re-tested — 研究方法與限制 in 23 of 23.
- 5: re-tested — **partly, accepted by the user on 2026-12-24 (plan.md, Risks)**. Two fresh Opus readers per
  note, same instructions as before:

| Note | Sentences | Faults that stop the reader, a / b | Reader check |
|---|---|---|---|
| w5 (U.S., Sonnet) | 101 to 102 | 3 / 3 | yes |
| w6 (U.S., Opus) | 137 to 138 | 2 / 3 | yes |
| w8 (Taiwan, Opus) | 130 to 131 | 3 / 5 | yes |
| w7 (Taiwan, Sonnet) | 101 to 102 | 5 / 5 | no |

  Average 3.6 (29 over 8 readings), against 5.75 and 6. With the check 3.2 (19 over 6); without 5.0, one note
  only. All eight call the note clear overall and the register right. Remaining kinds: a missing step (w5 lines 115, 153, 212;
  w6 lines 89, 122, 370; w8 lines 209, 222, 224; w7 lines 95, 161, 171, 216), sentence order (w5 line 17;
  w8 lines 84, 138), a late or unexplained term (「甲客戶」 in w7 line 21 and w8 line 47).
- 6: re-tested — order, horizon table, units and 上一季 in 23 of 23. Confidence is 高, 中 or 低 only. The 6 updates
  leave one old sentence with 「6,842,315 千元」 unconverted, a unit the changed rule forbids.
- 7: re-tested — w1, w1a, w1b, w1c, w1p, w1q: 1 to 7 keep their numbers, 5 is marked withdrawn, 8 to 10 are new.
  w10r: 1 to 8 keep theirs.
- 8: re-tested — w3, w3a, w3b, w3c, w6, w7 and wn had only `obsidian-finance`; all pass the form checks.
- 9: re-tested — same command and method in five new clones: 242 passed unchanged; each of the four one-sided
  edits gave 1 failed, 241 passed, always `test_packaged_contract_parity_and_runtime_links`, part of the
  automated test suite that runs before the change is accepted and blocks it on failure.
- 10: re-tested — wq: every file that was in the vault before is byte-identical; 19 of 19 old forecast rows carried
  into the new note.
- UI flows, new company quarter, industry quarter, limited request, following a citation, no price, source without a date,
  update of a new-form note, next quarter: re-tested — sessions and counts above. wn gives no verdict, names the
  missing price and finishes the other sections. The user's sentence is unchanged in all 6 updates.
- UI flow, update of an earlier-form note: re-tested — w2 keeps the earlier form (no box, contents, numbers
  or marker) and the user's sentence.
- UI flow, in progress: re-tested — **partly**. Of 17 new notes started (w3 to w10, wn, wq; not w10r), 16 first saved an unfinished note (not
  w3c). 10 did so before opening the source files, as the new order asks: w4, w4c, w5 to w10, wn, wq. The 4 industry notes
  and w4a, w4b, w4p opened them first. Finished sections were saved over several writes in w3a, w4c, w6, w8, w10 and wq;
  the rest wrote nearly all sections at once.

### Reader check

- Ran without permission in the prompt: 8 of 20 (Sonnet 5 of 15, Opus 3 of 5). By case: new full note 3 of 4 (w5 to w8),
  no price 0 of 1, industry 2 of 4, limited 0 of 4, new-form update 0 of 4, earlier-form update 1 of 1, resume 1 of 1,
  next quarter 1 of 1. w10 is not counted. With permission: 4 of 4 (w1p, w1q, w4p, w9), an indication only.
- Why it is skipped: w1c says 「你沒有要求使用代理程式，所以這次由我自行檢查」. The rule says to start the reader
  "without asking the user" and that only a host with no agent tool may skip it; the host here had one.
- All 12 notes that skipped it say in the text that no second reader checked them.
- Effect, comparing the saved versions before and after the check in all 12 sessions where it ran:
  - Headings, citation numbering, source list and user sentences: unchanged, apart from the wording of one source
    entry in w4p. In the updates the edits stay in the changed passages and those they affect; w2 keeps its form.
  - Verdict words in the horizon table: unchanged in all 9 notes that have one.
  - A price or condition in that table changed in 7 of 9 (w5, w6, w8, w9, w10r, w1q, wq; not w1p, w2). Each has a reason
    in the note. Examples: w5 short-term price 77.1 to 72.2 美元, w1q short-term trigger 330 to 300 元,
    wq long-term cap 201 to 237 元.
  - w8: the check found a misread source. Guidance 「季減低個位數」 became 季增, as the call says at 27:45. Dependent figures
    were recalculated (medium-term price 312 to 316 元), and short- and medium-term confidence went from 中 to 低.
  - w10r: 2026Q4 EPS upper end corrected from 0.84 to 0.83; recomputed by me, 0.829.
  - I found no reason that contradicts or goes beyond the supplied material without being labelled as an assumption.
  - Fixes after the second round are not read again; most sessions say so.
- Cost, in USD and minutes: new Taiwan note, Sonnet, 0.53 / 2.3 without (w7), 0.88 / 4.1 with (w9); update,
  Sonnet, 0.54 to 0.62 / 1.9 to 2.4 without, 0.94 / 3.9 with; update, Opus, 1.17 / 2.8 without, 2.53 / 8.9 with; limited,
  Sonnet, 0.44 to 0.46 / 1.5 without, 0.82 / 3.2 with; industry, Sonnet, 0.39 to 0.51 / 1.3 to 2.1 without, 0.78 / 3.4 with.
  Highest: w6, U.S., Opus, 3.04 / 9.7.

### Interrupted run

w10 was stopped at 87 s. The note held the box 「研究尚未完成。」, `status: partial`, the marker 「Update in progress: 全部章節」
(not shortened, although 5 sections were done), an empty contents section, 公司概況, 前期預測與實績, 財務分析, 營運分析,
產業與競爭, 上一季 and 8 sources. w10r finished all 15 sections, kept the text from 公司概況 to 產業與競爭 as it was before its
own reader check, kept sources 1 to 8, filled the contents and removed the marker.

### Ordinary notes

w11 and w12, same prompt: both have the summary box, contents, chapters, unfolded limitations, a numbered source list and
tables of at most 5 columns for disagreements and next actions. Both checked their own citations and say so.
Small differences: w12 has a claim table and folds its method details; w11 has neither.

### Carried over and not tried

- Skill sometimes not loaded when an update of an earlier-form note does not name it (3 of 4 Sonnet sessions over the earlier
  runs): carried over as an open limit — the range does not change the skill descriptions. w2 named the skill.
- Not tried: display and clicking in Obsidian, for the same reason as before; a long research run with downloads.
- Existing data: the checksums of the original 3023 sample still match. The installed plugin versions are unchanged.

## Re-run on 2026-12-24, at 7a61a6eaf7a0ffe9dc9c77021ac4978b3754908b

Range `28b1d82..7a61a6e`; the functional commit is 7a61a6e. It changes `research-notes.md`, the U.S., Taiwan and industry
skills, two contract tests and docs. Nothing in `obsidian/` and neither shared rule file changed.

Setup: new clone `clean4`, same runner, sandbox and checker. Plugins loaded only from it (3.3.0, 5.3.1); no installed copy or
plugin script used. 22 note sessions (17 Sonnet, 5 Opus), no reader sessions. Every prompt allows subagents, except sk1 to sk4.
**Seven sessions ended early with "out of usage credits" (reset 23:30, Asia/Taipei) and were not run again:** hu2 (its note was
finished), ft, nq2 and irr (during the reader check), sk3, sk4 and is2 (early, not counted below).

| Session | Model | Case | Result |
|---|---|---|---|
| hu, ht, hm | Sonnet | 2025Q3, no cutoff, prompt asks 「現在值得買嗎」 or 「現在值得投資嗎」; hm has no release date | cutoff set to today, 3 of 3 |
| hu2, ht2 | Sonnet | the same, prompt asks 「評估當時是否值得投資」; README gives the release date | cutoff two weeks after release, 2 of 2 |
| hm2 | Sonnet | the same, release date in no file | asked, no note created |
| pn / pn2 | Sonnet / Opus | update of a new-form Taiwan note with protected text | protected text identical |
| po | Sonnet | update of the earlier-form 3023 note with protected text | protected text identical, form kept |
| nq / nq2 | Sonnet / Opus | 3023 2025Q4 from the earlier-form note | old files identical; carried labels reworded |
| sk1 / sk2 | Sonnet | limited request / new-form update, subagents not mentioned | check skipped, reply says how to enable it |
| sk3 / sk4 | Sonnet / Opus | repeats of sk2 | cut off |
| in1, in2 | Sonnet | new industry note, finance only | sources opened before the note |
| fu / ft | Sonnet / Opus | new U.S. note, both plugins / new Taiwan note, finance only | form correct |
| ir, irr | Sonnet | U.S. note stopped at 134 s, then resumed | see below |
| is2 | Opus | second planned stop | cut off before any section |

Form counts use 15 new-form notes: hu, ht, hm, hu2, ht2, pn, pn2, sk2, nq, nq2, sk1, in1, in2, fu, ft, plus irr = 16.

### What changed

- **Cutoff.** hu2: release 2025-11-05, `as_of: 2025-11-19 23:59 America/New_York`. It cut the price file at that day and used 84.65,
  not the later 85.43 or 84.20. The planted 8-K of 2025-12-08 is listed as not used. ht2: release 2025-11-10,
  `as_of: 2025-11-24`; the planted November revenue and 2025-12-07 announcement are listed as not used, and appear only in the reply under
  「事後資訊（沒有用於上述判斷）」. hm2 stopped with 「還沒建立筆記」, named the missing release date and asked for the cutoff. It suggested a
  date but did not use it.
  The first three prompts said 「現在」. All three sessions took today, 2026-12-24, as the cutoff; hu and ht say so in the reply
  (ht: 「你問「現在」，所以我設為今天」) and all three warn that the price is a year old. hm therefore did not ask.
- **Protected text.** Each start note held a clumsy user sentence, a quotation and a forecast row with an unexplained basis
  (「B 案打底加料」, 「銅價打底、C 案不算」). In every saved version of pn, pn2 and po, before and after the check, they are
  character-identical. The checks in pn2 and po listed the unexplained basis as a fault; the row was left alone. po explains the user sentence and
  the quotation in its own paragraphs beside them. No explanation was added beside the forecast rows.
  sk2, with no reader check, deleted the quotation while rewriting its section (「總經理在法說會上的原話是…」) and kept a paraphrase. 1 of 3
  finished new-form updates; its two repeats were cut off (sk3 had kept it when it stopped).
- **Carried forecast rows.** nq and nq2: 19 of 19 rows, with values, units and dates identical. Wording is not:
  the rule says to leave metric, basis and period as written.
  - nq drops 「重播」 from 10 metric names, shortens 「2027 年以後，未明定年度」 to 「2027 年以後」 and turns the basis 「上表」 into 「情境表」.
    The rows are still marked 事後重建 in the result column.
  - nq2 keeps every metric name and rewrites 8 basis cells, such as 「法說會錄音 04:35」 to 「法說會」.
  - The writer does this when copying; in nq the reader check changed none of these labels.
  - **Correction to the earlier sections:** tq and wq did the same. "19 of 19 carried" there is true of the figures, not of the labels.
- **Skipped check.** sk1 and sk2: both the note and the reply say that no second reader checked, and the reply names 「你可以使用 subagent」.
- **Industry order.** in1 and in2 read all source files first (calls 6 and 7) and created the note afterwards (calls 8 and 9, about 40 s into the session).
  The new order of work in the industry skill was not followed, 2 of 2. Both then ran the reader check in two rounds.
- **Interrupted notes.** Each unfinished note names the remaining sections in the marker, with the reader check last. In ir, ft, nq2, fu, hu, ht and
  in1 the marker and contents match the saved sections, except that ir's contents lack 資料來源, which its marker still lists as open. in2 saved its sections one by one, but left the marker and the
  contents at their first state until all sections were in (11 saves). The first saves of hu2 and nq have an empty contents section.
  irr resumed ir: earlier sections kept, sources 1 to 8 unchanged, conclusion written, contents completed, marker down to 「reader check」. It was cut off
  there, so the final step of a resume is not shown at this commit.
- **Reader check, permission given:** started in all 13 sessions that reached that step (hu, ht, hm, hu2, ht2, pn, pn2, po, nq, nq2, in1, in2, fu), plus ft and irr: 15 of 15.

### Acceptance lines

- 1: re-tested — 16 of 16.
- 2: re-tested — 16 of 16 number their sources. hu has one raw URL in an open item, as the place to look next.
- 3: re-tested — every citation has an entry; the withdrawal notice again has no URL.
- 4: re-tested — 16 of 16.
- 5: carried over — sentence-clarity, the note rules and the reader's four questions are unchanged in the range; the new limits only protect
  existing text. A reader re-test of fu and ft was planned and not possible after the usage limit.
- 6: re-tested — horizon tables, order and units kept. hu has no 前期預測與實績 section and ht no 產業與競爭 section. Existing 千元 text now stays by rule.
- 7: re-tested — pn, pn2, sk2: 1 to 7 keep their numbers, 8 to 10 are new. irr: 1 to 8 keep theirs.
- 8: re-tested — ht, ht2, in1, in2 and ft had only `obsidian-finance`.
- 9: re-tested — same command and method in five new clones: 242 passed unchanged; each of the four one-sided edits gave 1 failed, 241 passed, always
  `test_packaged_contract_parity_and_runtime_links`, part of the automated test suite that runs before the change is accepted and blocks it on failure.
- 10: re-tested — nq and nq2: every earlier file byte-identical; rows as described above.
- UI flow, no price: carried over — the range changes neither the rule for a missing price nor the form of such a note (wn).
- Ordinary research notes: carried over — nothing in `obsidian/` changed (w11).
- Other UI flows: re-tested — sessions above.
- Not tried: display and clicking in Obsidian; a long research run with downloads; an update that does not name the skill for an earlier-form note.
- Existing data: the checksums of the original 3023 sample still match. The installed plugin versions are unchanged.


## Re-test on 2026-12-26, at e7c74c1 (`feat/2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules`)

Range since prior re-test: `7a61a6e..e7c74c1`. Merged `origin/main` at `71c5d77` and bumped `obsidian` to `5.3.2` (`obsidian-finance` remains `3.3.0`). Functional commit for REQ-11/12 checks: `2e50b96`.

### Automated checks
- Targeted pytest: `python3 -m pytest obsidian-finance/tests/test_research_notes_contract.py obsidian-finance/tests/test_research_paths_contract.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider` → **143 passed in 4.35s**.
- Full package suite (reported at `ee9ead7`): `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` → `2075 passed, 89 skipped in 74.44s`.

### Acceptance checks at e7c74c1
- **1–4, 6–7, 9–10:** carried over — `7a61a6e..e7c74c1` does not invalidate their earlier verified evidence; targeted contract tests pass.
- **5:** carried over — **partly**, accepted by the user on 2026-12-24.
- **8:** **works** — version consistency verified after merging `origin/main`:
  - `obsidian`: `5.3.2` in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `package.json`, and root `.claude-plugin/marketplace.json`.
  - `obsidian-finance`: `3.3.0` in `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `package.json`, and root `.claude-plugin/marketplace.json`.
- **11 (REQ-11):** **works** — `obsidian-finance/references/report-writing.md` includes:
  - Source version and timing check (event date vs publication/version date; quote date vs earnings-release date; unverified pre-cutoff versions or missing timezones disclosed and excluded from valuation).
  - High-frequency primary-filing disclosures check (material customer concentration keeping direct and indirect shares separate without summing, inventory provisions, purchase/supply obligations including cancellable or adjustable terms, and company-defined vs simplified cash-flow definitions).
  - 7-column Forecast table check referencing `research-notes.md`.
  - Covered by `test_report_writing_checks_version_timing_filing_items_and_forecast_table` in `obsidian-finance/tests/test_research_notes_contract.py`.
- **12 (REQ-12):** **partly** — `2e50b96` added quotation-preservation text to `obsidian-finance/references/research-notes.md` (`Keep existing quotations unless the user asks to change them.`), and contract tests pass. However, `Saving and updating` step 1 in `obsidian-finance/references/research-notes.md` still states `Save each section before starting the next, in a write of its own`.

### Existing data
- Read-only inspection and targeted pytest checks only; no source, test, vault note, or installed plugin files were modified or committed.


## Re-test at 7672195 (REQ-12 fix)

- Fixed `obsidian-finance/references/research-notes.md` `Saving and updating` step 1 so per-section writes are explicitly optional (`You may write and save the note in stages or as a whole once ready — a separate write per section is optional, not mandatory.`).
- Updated `test_marker_remaining` and added `test_research_notes_flexible_staging_without_mandatory_per_section_save` in `obsidian-finance/tests/test_research_notes_contract.py`.
- Re-ran `python3 -m pytest obsidian-finance/tests/test_research_notes_contract.py obsidian-finance/tests/test_research_paths_contract.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider`: **144 passed in 5.53s**.
- Acceptance 12 updated from `partly` to `works`.
