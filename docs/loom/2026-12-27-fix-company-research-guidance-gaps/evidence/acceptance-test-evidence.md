# Fix company research saving, insider filings and trend labels — acceptance test evidence

Tried on 2026-12-28, in a clean copy of the project at 7dab940.

Setup: `git clone` to a temporary folder, checkout of 7dab9404cb42d75442706fa705cb3704065bd390, Python 3.15.3.
The shipped commands ran directly, with no install step. The clone stayed clean. No plugin was installed from
the marketplace and no full research session was run.

## 1. 美股、台股與產業研究的說明都不再強制每節分開存檔，可以分階段存，也可以完成後一次存。
- How I tried it: read each skill's order of work and the shared saving rule as a reader following them; searched
  all shipped finance Markdown for per-section wording in English, Chinese and Japanese.
- What came back:
  - `us-equity-research/SKILL.md` step 4: "Write the sections and save them in stages or as a whole once ready".
  - `tw-equity-research/SKILL.md` step 4: "分階段存進筆記，或全部備妥後一次寫入".
  - `industry-research/SKILL.md` order of work: "save the sections in stages or as a whole once ready".
  - `references/research-notes.md`, Saving and updating, item 1: "a separate write per section is optional, not mandatory".
  - No remaining instruction requires a write per section. All three still create the unfinished note first.
- Evidence: the lines above; `test_research_notes_flexible_staging_without_mandatory_per_section_save` passed.

## 2. 美股研究能依指定的起訖日期，取得期間內全部內部人交易申報與更正申報，不讀取截至日期以後的申報；結果能分辨公開市場買賣與其他變動，例如扣稅、授予和行使選擇權；沒有取得的申報會列出，筆記也會寫明。
- How I tried it: three live runs of `insider.py --ticker NVDA`, with the windows and expected counts chosen
  beforehand from an SEC list saved by an earlier run.

| Run | --from | --as-of | Expected | Came back |
|---|---|---|---|---|
| A | 2026-10-09T17:04:09-04:00 | 2026-10-14T05:09:29+08:00 | only the 4/A accepted exactly at the cutoff; not the filing accepted exactly at the start | complete, exit 0, read 1, amendments 1; 1 form requested |
| B | 2026-06-18 | 2026-06-23T06:02:20-04:00 | 4 forms; three later ones the same day excluded | complete, exit 0, read 4; 4 forms requested |
| C | 2026-10-14 | 2026-11-05 | none | empty, exit 3; 0 forms requested |

- Real amendment (A): form 4/A, `original_submission` 2026-09-11, `original_in_period` false, a grant of 160418
  shares, with the form's remark that it corrects the number of acquired shares.
- Kinds: A gave `grant`. B gave one `gift` (indirect, "By Trust") and three `tax_withholding`. The earlier
  41-filing result (2025-07-28 to 2025-12-03) gave 351 `sale`, 6 `gift`, 6 `tax_withholding`. `purchase` and
  `option_exercise` did not occur in live data; `test_reads_every_filing_in_range_with_form_details` covers them.
- Accuracy: my own reader compared date, code, shares, price, holding after and direct/indirect with the raw XML:
  0 filings mismatched, over 5 rows (A, B) and 363 rows (the earlier result).
- Unread filings: offline replay of run B's real SEC data with a fictional contact and injected failures:
  - one form fails: partial, exit 2, read 3, unread 1 with filing date, accession and "HTTP 404"
  - same window, SEC healthy again: complete, exit 0, read 4
  - older list page fails (2020-12-09 to 2020-12-10): partial, exit 2, list error reported, not "empty"
  - main list fails: failed, exit 1
- Contact: a script loaded the saved values in memory and searched 64 files under the live run folders, ignoring
  case and whitespace differences. Matches: 0. It printed only the count.
- Note text: read as a researcher. For a continuing quarter whose previous note read only 6 filings, the text
  says to start at the earliest unread date, or at the start of that note's period when an unread filing has no
  date. The note must state the period covered, each unread filing with date and reason, a possibly incomplete
  list, and each amendment with its original's date. No note was produced.
- Evidence: the outputs above; all of `test_insider.py` passed.

## 3. 股價低於 50 日均線，或 50 日均線低於 200 日均線時，趨勢標籤不再是「偏多」；「偏空」使用相反方向的對應條件；每一種趨勢標籤的條件都有說明。
- How I tried it: the shipped `ta_compute.py --input -` on made-up prices, compared with an independent
  statement of the conditions and with the script at base 319f3a8.

| Prices | Before | Now |
|---|---|---|
| steady rise | strong_bullish | strong_bullish |
| rise, pullback under SMA20 | bullish | bullish |
| drop under SMA20 and SMA50, still above SMA200 (reported case) | bullish | neutral |
| rebound above all averages, SMA50 below SMA200 | bullish | neutral |
| steady fall | strong_bearish | strong_bearish |
| fall, bounce over SMA20 | neutral | bearish |
| rebound over SMA50, below SMA200 | neutral | neutral |
| flat, all equal | neutral | neutral |
| 199 days | n/a | n/a |

- 150 random price series: 0 label mismatches; all six labels occurred.
- Documentation: the signal table in `technical-analysis/SKILL.md` has a condition for each of the six labels.

## 4. 其他技術指標的數值與標籤維持不變，套件測試全數通過，版本在所有記錄位置一致更新。
- Indicators: on the same 150 series, the whole output apart from `trend_alignment` and the version tag was
  identical to base. The tag went from v1.17.0 to v1.18.0.
- Suite: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` is the package command.
  I did not run it. The orchestrator ran it at 7dab940; its output, which I read, says "package-tests: passed" and exit 0.
- My own targeted run: `test_insider.py`, `test_technical_analysis_indicators.py`, `test_research_notes_contract.py`
  and `test_inventory_includes_obsidian_knowledge`: 203 passed.
- Version 3.4.0 found in: root `.claude-plugin/marketplace.json`; the plugin's `.claude-plugin/plugin.json`,
  `.codex-plugin/plugin.json` and `package.json`; root `README.md` (2 places); `obsidian-finance/README.md`
  (2 places); `docs/migration.md` (opening and release entry). The plugin has no CHANGELOG. Remaining 3.3.1
  mentions describe that older release.

## 5. UI flow: saving a research note
- Not exercised: no research session was run, so creation, staged or single saving, interruption and the
  no-change case were not observed. Only the instructions were read (section 1).

## 6. UI flow: insider filings in U.S. company research
- Tried at the command: success, correction, empty, partly read, list incomplete, SEC unavailable, retry and
  progress on stderr (section 2).
- No contact: with an empty HOME, exit 64 `SEC_CONTACT_REQUIRED`, no output folder created.
- Input errors: a time without offset, a future cutoff and a start after the cutoff each gave exit 64.
- Several people on one filing and a price not given: `test_reads_every_filing_in_range_with_form_details` only.
- Not exercised: the question to the user for a contact, and the note the research would write.

## 7. UI flow: trend label
- Success, mixed, tie and too few prices: section 3. Unusable prices: `test_unusable_input_is_unavailable_valid_json` passed.

## Re-run on 2026-12-28, at cf505d3
Same clean clone, checked out at cf505d3578635e8ac45339f162801a862994bc8f; it stayed clean. The fix diff is
6ccdb37..cf505d3. No new live SEC run: `insider.py` ran on the SEC responses saved by live runs A, B and C, with
a fictional contact. Sections 1 to 7 above describe the first run at 7dab940.

- 1: carried over — the only skill text changed is the insider part of `us-equity-research`; the Taiwan and
  industry skills and `research-notes.md` are unchanged.
- 2: re-tested.
  - Window A: complete, exit 0, read 1, the real 4/A (original 2026-09-11, outside the period).
  - Window B: complete, exit 0, read 4 (1 gift, 3 tax withholding); 4 forms requested, later same-day ones not.
  - Window C: empty, exit 3, no form requested. Date, code, shares and price matched the raw XML in A and B.
  - One form fails: partial, exit 2, unread 1 with `HTTP_ERROR`. Retry with SEC healthy: complete, read 4.
  - One form with an unexpected structure: partial, exit 2, `UNEXPECTED_STRUCTURE`, which the guide says not to retry.
  - Older list page fails: partial, `HTTP_ERROR` in `errors`. Main list fails: failed, exit 1.
  - Purchases and option exercises: `test_reads_every_filing_in_range_with_form_details` passed.
  - Start after the cutoff, and start equal to a timed cutoff: exit 64, no request. The new start rule avoids
    this: it falls back to the first day of the researched fiscal quarter and keeps the cutoff. An example start
    of 2026-04-27 with window B's cutoff was accepted: 8 forms selected, 4 read, 4 listed unread because
    those forms were not among the saved files.
  - New limitation text appears in the output. With an older page ending 2020-12-10, a timed start on 2020-12-17
    requested that page and one on 2020-12-18 did not, as the text implies.
  - Note text, read as a researcher: it must state the period covered, or the period attempted when nothing was
    obtained; unread filings with date and reason; a possibly incomplete list; and each amendment with its
    original's date. No note was produced.
- 3: carried over — no technical-analysis file is in the fix diff.
- 4: re-tested.
  - The 150 random series again gave 0 differences from base 319f3a8 outside the trend label and version tag.
  - 3.4.0 is still in every location listed in section 4.
  - Targeted run of `test_insider.py`, `test_technical_analysis_indicators.py`, `test_research_notes_contract.py`,
    `test_acquire.py` and `test_inventory_includes_obsidian_knowledge`: 267 passed.
  - Package suite at cf505d3: run by the orchestrator, not by me; its output, which I read, says "package-tests: passed" and exit 0.
- 5: carried over — the saving instructions are unchanged; still not exercised.
- 6: re-tested — the command cases under 2, plus no saved contact (exit 64 `SEC_CONTACT_REQUIRED`). Several people
  on one filing and a price not given: named test only. The question to the user and the finished note: not exercised.
- 7: carried over — no technical-analysis file is in the fix diff.
