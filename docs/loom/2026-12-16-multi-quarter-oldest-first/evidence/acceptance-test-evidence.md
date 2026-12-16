# Multi-quarter requests fill gaps and write oldest first — acceptance test evidence

Tried on 2026-12-16, in a clean copy of the project at 836e9a9.

Setup: `git archive 836e9a9 | tar -x -C <scratchpad>/at-mq` (clean copy, no working-tree state).
What ships is skill instruction text, so each Acceptance line was tried by giving a
fresh-context cold reader (sonnet, read access limited to the clean copy's
`obsidian-finance/skills/`) realistic requests and recording the quarters, order and
cutoffs it said it would use. No vault writes, no network data fetches, no live agent
run against a real vault.

Scenarios given to each reader (company names adapted per market):
S1 nothing saved, ask 2025Q3, Q1, Q2 · S2 nothing saved, ask 2024Q4 and 2025Q2 ·
S3 saved 2024Q4 and 2025Q1, ask 2025Q4 · S4 saved complete 2025Q1-Q2, ask Q1-Q4 ·
S5 nothing saved, single historical 2025Q2, no cutoff · S6 release date unverifiable
(equity only) · S7 user-given cutoff · S8 relation of Q2 to Q1's saved forecast.

Package suite: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`
-> `632 passed in 58.31s`. Change tests:
`obsidian-finance/tests/test_multi_quarter_order.py` + `..._adversarial.py` -> `27 passed`.
Version records: `obsidian-finance/.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`,
`package.json`, root `.claude-plugin/marketplace.json` all read `"version": "1.2.0"`.

## 1. 美股公司：亂序多季依季度先後保存，較新季度使用較舊季度保存的推測
- How I tried it: us-equity-research reader, S1, S8.
- What came back: S1 "I write 2025Q1, then Q2, then Q3 ... list those three quarters and then start, with no question". S8 "2025Q2 is compared against the forecast that 2025Q1 saved".
- Evidence: quoted `us-equity-research/SKILL.md` sentence "research and save them from oldest to newest, starting each quarter only after the previous one is saved".

## 2. 台股公司符合第 1 條
- How I tried it: tw-equity-research reader, S1, S8.
- What came back: S1 lists and writes 2025Q1, Q2, Q3 in order, saving each first; S8 Q2 compared against Q1's saved forecast.
- Evidence: quoted "逐季研究並儲存，順序為從最舊到最新，前一季存檔後才開始下一季".

## 3. 產業符合第 1 條
- How I tried it: industry-research reader, S1, S7.
- What came back: writes 2025Q1, Q2, Q3; Q2 uses Q1's saved `record` via resume.
- Evidence: quoted "research and save them from oldest to newest ...".

## 4. 範圍內未研究季度補上；已存不重做
- How I tried it: all three readers, S2 (gap inside span, nothing saved) and S4 (skip saved).
- What came back: S4 correct on all three (only Q3, Q4 written). S2: US and industry fill 2025Q1. **Taiwan reader did NOT fill 2025Q1**: "I write only 2024Q4, then 2025Q2 ... The gap sentence would include 2025Q1, but the zero-saved sentence is explicit." Deciding sentence it quoted: "已存季度為零時，只寫要求的季度。"
- Evidence: tw-equity-research/SKILL.md line added at diff hunk @@ -13,6 +13,8 @@; the zero-saved sentence reads as overriding the gap-fill sentence.

## 5. 從最近已存季度之後補到請求季度；無已存只寫請求季度；開始前列出不詢問
- How I tried it: all three readers, S3, S1.
- What came back: all three write 2025Q2, Q3, Q4 after latest saved 2025Q1, list first, do not ask.
- Evidence: quoted "also research every quarter after the latest such saved quarter up to the requested quarters" / "若該公司已有比要求季度更舊的已存季度...".

## 6. 截止時間預設、使用者指定優先、發布日無法證實時詢問
- How I tried it: S1-S4 (filled quarters), S5 (single historical quarter, no cutoff), S6, S7.
- What came back: filled quarters: equity = release + 2 weeks; industry = last day of second month after quarter end (2025Q1 -> 2025-05-31, Q2 -> 2025-08-31, Q3 -> 2025-11-30). User cutoff wins in all three. Unverifiable release -> ask user (US, TW). S5 single historical quarter with no cutoff: US reader applied release + 2 weeks but called it "a judgment call ... I would flag it"; industry reader: "The skill gives no explicit default cutoff for this case ... that is my inference ... I might ask"; TW reader: "original flow applies". The default for a single historical quarter is not read consistently.
- Evidence: reader transcripts S5 as quoted.

## 7. 單季且無需補季時行為不變
- How I tried it: all three readers, S5.
- What came back: all three: "A single-quarter request that has nothing to fill follows the existing steps" / "單季請求在補季範圍為空時，照原流程處理".
- Evidence: quoted sentences; no list-first step added for industry, existing flow otherwise.

## Re-run on 2026-12-16, at 9ad5cc4
Fix range 47bf50d..9ad5cc4 touches only the no-saved-history sentence and the single-quarter cutoff sentence in the three SKILL.md files. Clean copy: `git archive 9ad5cc4 | tar -x -C <scratchpad>/at-mq2`; three new fresh sonnet cold readers (one per skill), same read restriction. Change tests on the copy: 27 passed. Package suite at 9ad5cc4: 632 passed (coordinator-reported; finalize-review re-runs it).
- 1: carried over — the ordering/compare sentence is unchanged in the fix diff.
- 2: carried over — same; Taiwan ordering sentence unchanged.
- 3: carried over — same; industry ordering sentence unchanged.
- 4: re-tested — S2 (nothing saved, ask 2024Q4+2025Q2) on all three: US, TW and industry each write 2024Q4, 2025Q1, 2025Q2. TW quoted "也要研究最舊與最新要求季度之間尚缺研究的季度". S4 on all three: only 2025Q3, 2025Q4 written, Q1/Q2 skipped.
- 5: re-tested — S3 (saved to 2025Q1, ask 2025Q4) on all three: 2025Q2, Q3, Q4, listed first, no ask. S2 shows no quarter earlier than the oldest requested is added. Industry reader noted the fill rule sits in the multi-quarter paragraph while S3 names one quarter, but still filled via the closing "single-quarter request that has nothing to fill" sentence.
- 6: re-tested — S5 single historical quarter, no cutoff: US release + 2 weeks, TW 財報發布日後 2 週, industry 2025-08-31; each quoted the new sentence ("this default cutoff also applies there when the requested quarter is historical..." / "要求的是歷史季度且使用者未給截至時間時，也套用上述預設截至時間"). Filled-quarter defaults as before (industry 2025-02-28/05-31/08-31/11-30/2026-02-28). User cutoff wins (US/TW S7, industry S6). Unverifiable release -> ask (US/TW S6).
- 7: re-tested — S5 on all three: only 2025Q2, existing flow, no list-first step; only difference is the cutoff default from line 6.
## Re-run on 2026-12-16, at 219c1de
Fix range 7859ee1..219c1de: README.md:4 version, tw SKILL.md zero-saved sentence reworded (adds 請), industry SKILL.md adds "A filled quarter is one with no saved research, written as a new quarter; saved quarters are not rewritten.", test pins, probe re-anchor. Clean copy `git archive 219c1de | tar -x -C <scratchpad>/at-mq3`. README.md:4 reads "`obsidian-finance` 1.2.0"; plugin.json (claude, codex) and package.json read 1.2.0. Change tests on copy: 28 passed. Package suite at 219c1de: 633 passed (coordinator-reported). Two new fresh sonnet cold readers (tw, industry), scenarios S2/S3/S4.
- 1, 2, 3: carried over — ordering/compare sentences unchanged in this diff.
- 4: re-tested — tw and industry S2: write 2024Q4, 2025Q1, 2025Q2; S4: only 2025Q3, 2025Q4, saved Q1/Q2 not rewritten (industry quoted new "saved quarters are not rewritten"). US carried over — us-equity-research SKILL.md not in this diff.
- 5: re-tested — tw and industry S3: 2025Q2, Q3, Q4, saved 2024Q4/2025Q1 not rewritten, listed first, no ask; tw S2 confirms nothing before 2024Q4 added via "最舊要求季度以前…已存季度為零時，請只寫要求的季度". US carried over (unchanged).
- 6: carried over — cutoff sentences unchanged in this diff.
- 7: carried over — single-quarter sentence unchanged in this diff.

## Earlier-run note
- Noted, not a failure: readers flagged unstated time of day for a date-only cutoff, and that one shared user cutoff lets an older quarter use later information (surfaced as an open question).
