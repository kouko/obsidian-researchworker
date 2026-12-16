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
