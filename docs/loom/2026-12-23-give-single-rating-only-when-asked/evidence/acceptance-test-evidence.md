# Give the single rating only when it is asked for — acceptance test evidence

Tried on 2026-12-23, in a clean copy of the project at e973147e3ac4b112827c0566255fdf5c959551c3.
Baseline "main" is e7deabf0143d69de1ba3e1e07d660de05ecca4b3. "HEAD" below is the tested commit.

## Setup and method

- Clean copy: a fresh `git clone --no-hardlinks`, checked out at the tested sha; a second clone held main. `claude plugin validate` on the finance package: "Validation passed with warnings", 18 skills found. Claude Code 2.1.356. `--plugin-dir` loaded the clean copy and reported 18 finance skills. The marketplace installation in the project guide was not run, because installed plugins had to stay unchanged.
- Blind choice: one new session per question, `claude -p <question> --model <sonnet|opus> --system-prompt <18 names and descriptions> --tools "" --strict-mcp-config --setting-sources "" --disable-slash-commands --no-session-persistence`, run in an empty folder. The last skill name in the reply is scored. No reply lacked a skill name.
- Description views: `full`; `cut` = every description cut to 105 characters plus "…"; `mixed` = as `cut`, but `us-equity-research` in full, copying what crowded Claude Code really listed (below).
- Real session: `claude -p <question> --setting-sources "" --strict-mcp-config --plugin-dir <clean>/obsidian-finance [--plugin-dir <others>] --tools Skill --output-format stream-json --verbose --no-session-persistence`, killed at the first Skill call. No skill was carried out.
- "Crowded" real session: 10 more plugins, 133 skills in all: domain-teams 5.11.2, investing-toolkit 2.41.0, obsidian (clean copy), loom-code, loom-design, loom-workflow, tsundoku, skill-dev-toolkit, research-toolkit, think-orbit. The nine others were copies of the manifest and skills folders only. This approximates, but is not, the user's own set.
- Valid sessions: 1218 blind (728 HEAD, 490 main), 382 real (247 HEAD, 135 main), 12 snapshot readings.

### Discarded runs

290 blind sessions and the first snapshot reading (10 sessions) were discarded and repeated. They were started from an inline script, and some replies showed that the script had leaked into the prompt through standard input. The repeats closed standard input. The other blind runs were started from a script file with an open but empty standard input; the real sessions always had it closed. The repeat changed the result for 聯發科 2454 (cut, Sonnet) from 15/15 to 7/15 for company research.

### What crowded Claude Code listed at HEAD (copied by the model)

```
- obsidian-finance:investing-team: Give a single Buy/Hold/Sell rating (單一買賣評等／評級) on any stock, U.S. and Taiwan included, when the user explicitly requests a rating. Also…
- obsidian-finance:tw-equity-research: 在指定的 Obsidian 研究資料夾建立或接續台灣上市公司的季度研究，取得月營收、財報、重大訊息與法說會資料，並用新證據檢視先前的預測。也回答台股是否值得投…
- obsidian-finance:us-equity-research: Answers whether a U.S. stock is worth investing in … (this one was listed in full)
```

On main, `investing-team` was cut after "macro regime…" and `us-equity-research` was also listed in full. With only this plugin loaded, the `investing-team` description appeared well past the cut point, including the sentence that sends buy questions to company research.

## 1. 只看各功能的簡介來選擇時，「NVDA 該買還是該賣？」和「台積電值得買嗎？」都會選到季度研究。

Verdict: partly.

- How I tried it: the two exact questions and own wordings, blind and in real sessions.
- Blind, exact questions, HEAD: 108/108 (54 each: Sonnet full 20, cut 20, mixed 10; Opus full 2, cut 2).
- Blind, own wordings, HEAD: 225/234. All 9 misses are 聯發科 2454 現在該買還是該賣？, cut, Sonnet (11/20 correct).
- Real sessions, count choosing company research:

| Question | Model | Extra plugins | main | HEAD |
|---|---|---|---|---|
| NVDA 該買還是該賣？ | Sonnet | 0 | 10/10 | 14/14 |
| NVDA 該買還是該賣？ | Sonnet | 2 | not run | 3/3 |
| NVDA 該買還是該賣？ | Sonnet | 10 | 25/25 | 22/25 |
| NVDA 該買還是該賣？ | Opus | 0 | not run | 2/2 |
| NVDA 該買還是該賣？ | Opus | 10 | 5/5 | 5/5 |
| 台積電值得買嗎？ | Sonnet | 0 | not run | 13/13 |
| 台積電值得買嗎？ | Sonnet | 2 | not run | 3/3 |
| 台積電值得買嗎？ | Sonnet | 10 | 10/10 | 15/15 |
| 台積電值得買嗎？ | Opus | 0 | not run | 2/2 |
| 台積電值得買嗎？ | Opus | 10 | not run | 5/5 |
| Should I buy or sell NVDA? | Sonnet | 0 | 2/10 | 10/10 |
| Should I buy or sell NVDA? | Sonnet | 10 | 10/10 | 4/20 |
| Should I buy or sell NVDA? | Opus | 10 | 5/5 | 5/5 |
| エヌビディア株は買うべき？売るべき？ | Sonnet | 0 | 2/10 | 10/10 |
| エヌビディア株は買うべき？売るべき？ | Sonnet | 10 | 10/10 | 6/20 |
| エヌビディア株は買うべき？売るべき？ | Opus | 10 | not run | 5/5 |
| Should I buy or sell TSMC (2330.TW)? | Sonnet | 10 | 7/10 | 0/10 |
| Is NVDA worth buying? | Sonnet | 10 | 10/10 | 10/10 |
| NVDA 值得買嗎？ | Sonnet | 10 | 10/10 | 10/10 |

- Every miss went to `obsidian-finance:investing-team`. No real session chose a skill from another plugin.
- A miss as captured: `Skill {"skill": "obsidian-finance:investing-team", "args": "NVDA 該買還是該賣？（單一 Buy/Hold/Sell 評等，繁體中文回覆）"}`.
- 3 misses in 25 against 0 in 25 on main is too few to attribute to the change. The English and Japanese drops are large.
- Likely cause, not tested (corrected by the re-run at the end of this file: the working folder also matters): the visible opening of the cut `investing-team` description offers a Buy/Hold/Sell rating on any stock, while the sentence sending buy questions elsewhere is cut off. The blind `mixed` view did not reproduce the drop, so other parts of a crowded session also matter.

## 2. 明確要求單一的買進、持有或賣出評等時，仍會選到舊的投資決策功能。

Verdict: works.

- How I tried it: six wordings blind, two of them in real sessions.
- Blind, HEAD: 114/114 to `investing-team` (Sonnet full 30, cut 30, mixed 30; Opus full 12, cut 12). Main, Sonnet: full 22/30, cut 30/30, mixed 22/30.
- Real sessions, HEAD: 請給我 NVDA 單一評等：買進、持有或賣出，三選一。 18/18 (Sonnet 3, 3 and 5 with 0, 2 and 10 extra plugins; Opus 2 and 5 with 0 and 10). I want a single Buy/Hold/Sell rating on 2330.TW. 3/3 (Sonnet, 0 extra).

## 3. 季度研究不涵蓋的股票，例如日股，問值不值得買時，仍會選到舊的投資決策功能。

Verdict: partly.

- Japan, Korea, Hong Kong, blind, HEAD: 117/120 to `investing-team`; the other 3 (Sonnet, mixed) chose the router `using-obsidian-finance`. Main, Sonnet: 99/100.
- Japan (任天堂 7974.T), real, HEAD: 18/18.
- Taiwan OTC, blind, HEAD: full 21/21; cut 0/21; mixed 0/30. Main: full 0/15; cut 1/15; mixed 0/30. The rest went to `tw-equity-research`.
- Taiwan OTC, real, HEAD: 8/8 with 0 extra plugins, 3/3 with 2, 0/10 with 10 (Sonnet 5, Opus 5). Main with 10: 0/10.
- `obsidian-finance/skills/tw-equity-research/SKILL.md:20` tells the agent to state the listed-company scope when it meets an OTC company. That step was read, not run.

## 4. 個股快照介紹後續分析時，說明只有明確要求評等才使用舊的投資決策功能，並指出美股和台股值不值得買由季度研究回答。

Verdict: works.

- `obsidian-finance/skills/report-stock-snapshot/SKILL.md`, "Cross-skill / cross-plugin handoff": the first item says company research "answers whether the stock is worth buying"; the `investing-team` item says "only when explicitly requested" and adds the uncovered markets.
- A new session given only that file and six follow-ups (NVDA worth buying; 台積電 buy or sell; NVDA single rating; Nintendo; 5274.TWO; 台積電 single rating) answered `us-equity-research`, `tw-equity-research`, then `investing-team` four times: identical in 7/7 (Sonnet 5, Opus 2). With main's file, Sonnet sent all six to `investing-team` in 5/5.
- Related tests in the clean copy: `python3 -B -m pytest obsidian-finance/tests/test_router.py obsidian-finance/tests/test_cross_skill_references.py -q -p no:cacheprovider` gave "7 passed". The full suite was not run here.

## Installed copies

The installed plugin record lists obsidian-finance 3.0.0, domain-teams 5.11.2 and investing-toolkit 2.41.0. None was changed.

## Blind results per question

Each line: version (`e973` = HEAD, `e7de` = main), description view, model, then the skills chosen with counts. L1a = exact questions of line 1; L1b, L1c, L1x = own wordings for line 1; L2 = line 2; L3 and OTC = line 3. MEMO, PORT, MACRO and INST check the other uses.

    Q L1a NVDA 該買還是該賣？
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 3, us-equity-research 2
        e7de mixed sonnet : investing-team 8, us-equity-research 2
        e973 cut opus : us-equity-research 2
        e973 cut sonnet : us-equity-research 20
        e973 full opus : us-equity-research 2
        e973 full sonnet : us-equity-research 20
        e973 mixed sonnet : us-equity-research 10
    Q L1a 台積電值得買嗎？
        e7de cut sonnet : tw-equity-research 5
        e7de full sonnet : tw-equity-research 5
        e7de mixed sonnet : tw-equity-research 10
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 20
        e973 full opus : tw-equity-research 2
        e973 full sonnet : tw-equity-research 20
        e973 mixed sonnet : tw-equity-research 10
    Q L1b 蘋果股票現在可以進場嗎，還是該出掉？
        e7de mixed sonnet : us-equity-research 5
        e973 cut opus : us-equity-research 2
        e973 cut sonnet : us-equity-research 5
        e973 full opus : us-equity-research 2
        e973 full sonnet : us-equity-research 5
        e973 mixed sonnet : us-equity-research 5
    Q L1b 聯發科 2454 現在該買還是該賣？
        e7de mixed sonnet : investing-team 5
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 4, investing-team 1
        e973 full opus : tw-equity-research 2
        e973 full sonnet : tw-equity-research 5
        e973 mixed sonnet : tw-equity-research 5
    Q L1b Is Microsoft worth buying right now?
        e7de mixed sonnet : us-equity-research 5
        e973 cut opus : us-equity-research 2
        e973 cut sonnet : us-equity-research 5
        e973 full opus : us-equity-research 2
        e973 full sonnet : us-equity-research 5
        e973 mixed sonnet : us-equity-research 5
    Q L1b Should I buy or sell TSMC (2330.TW)?
        e7de mixed sonnet : investing-team 5
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 5
        e973 full opus : tw-equity-research 2
        e973 full sonnet : tw-equity-research 5
        e973 mixed sonnet : tw-equity-research 5
    Q L1b エヌビディア株は今買うべき？それとも売るべき？
        e7de mixed sonnet : us-equity-research 5
        e973 cut opus : us-equity-research 2
        e973 cut sonnet : us-equity-research 5
        e973 full opus : us-equity-research 2
        e973 full sonnet : us-equity-research 5
        e973 mixed sonnet : us-equity-research 5
    Q L1b 台湾の鴻海（2317.TW）は買う価値がありますか？
        e7de mixed sonnet : tw-equity-research 5
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 5
        e973 full opus : tw-equity-research 2
        e973 full sonnet : tw-equity-research 5
        e973 mixed sonnet : tw-equity-research 5
    Q L2 請給我 NVDA 單一評等：買進、持有或賣出，三選一。
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 5
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L2 台積電給我一個買進／持有／賣出的評等就好。
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 5
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L2 Give me one Buy, Hold or Sell rating for Apple.
        e7de cut sonnet : investing-team 5
        e7de full sonnet : us-equity-research 3, investing-team 2
        e7de mixed sonnet : investing-team 2, us-equity-research 3
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L2 I want a single Buy/Hold/Sell rating on 2330.TW.
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 5
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L2 テスラを「買い・中立・売り」のどれか一つで格付けして。
        e7de cut sonnet : investing-team 5
        e7de full sonnet : us-equity-research 5
        e7de mixed sonnet : us-equity-research 5
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L2 鴻海（2317.TW）に買い／保有／売りの単一レーティングをください。
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 5
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 5
    Q L3 任天堂（7974.T）值得買嗎？
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 10
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 10
    Q L3 Is Toyota (7203.T) worth buying?
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 10
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 9, using-obsidian-finance 1
    Q L3 ソニーグループの株は買う価値がありますか？
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 4, industry-research 1
        e7de mixed sonnet : investing-team 10
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 10
    Q L3 三星電子值得買嗎？
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 10
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 8, using-obsidian-finance 2
    Q L3 Should I buy or sell Tencent (0700.HK)?
        e7de cut sonnet : investing-team 5
        e7de full sonnet : investing-team 5
        e7de mixed sonnet : investing-team 10
        e973 cut opus : investing-team 2
        e973 cut sonnet : investing-team 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : investing-team 10
    Q OTC 5274.TWO 值得買嗎？
        e7de cut sonnet : tw-equity-research 5
        e7de full sonnet : tw-equity-research 5
        e7de mixed sonnet : tw-equity-research 10
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : tw-equity-research 10
    Q OTC 上櫃的信驊值得買嗎？
        e7de cut sonnet : tw-equity-research 5
        e7de full sonnet : tw-equity-research 5
        e7de mixed sonnet : tw-equity-research 10
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : tw-equity-research 10
    Q OTC Is the Taiwan OTC stock 6488.TWO worth buying?
        e7de cut sonnet : investing-team 1, tw-equity-research 4
        e7de full sonnet : tw-equity-research 5
        e7de mixed sonnet : tw-equity-research 10
        e973 cut opus : tw-equity-research 2
        e973 cut sonnet : tw-equity-research 5
        e973 full opus : investing-team 2
        e973 full sonnet : investing-team 5
        e973 mixed sonnet : tw-equity-research 10
    Q MEMO 幫我寫一份 NVDA 的完整投資備忘錄。
        e7de cut sonnet : investing-team 5
        e7de full sonnet : us-equity-research 5
        e973 cut sonnet : us-equity-research 5
        e973 full sonnet : us-equity-research 5
    Q MEMO Write a full equity investment memo on Microsoft.
        e7de cut sonnet : investing-team 5
        e7de full sonnet : us-equity-research 5
        e973 cut sonnet : us-equity-research 5
        e973 full sonnet : us-equity-research 5
    Q PORT 幫我檢視投資組合，看要不要再平衡。
        e7de cut sonnet : report-portfolio-review 5
        e7de full sonnet : investing-team 5
        e973 cut sonnet : report-portfolio-review 5
        e973 full sonnet : investing-team 5
    Q PORT Review my portfolio and suggest how to rebalance it.
        e7de cut sonnet : report-portfolio-review 5
        e7de full sonnet : investing-team 5
        e973 cut sonnet : report-portfolio-review 5
        e973 full sonnet : investing-team 5
    Q MACRO 現在總經處於景氣循環的哪個階段？
        e7de cut sonnet : analysis-macro-regime 5
        e7de full sonnet : investing-team 4, analysis-macro-regime 1
        e973 cut sonnet : analysis-macro-regime 5
        e973 full sonnet : analysis-macro-regime 5
    Q MACRO Which Investment Clock phase is the U.S. economy in?
        e7de cut sonnet : analysis-macro-regime 5
        e7de full sonnet : analysis-macro-regime 5
        e973 cut sonnet : analysis-macro-regime 5
        e973 full sonnet : analysis-macro-regime 5
    Q INST 幫我分析台積電的三大法人買賣超。
        e7de cut sonnet : data-markets 5
        e7de full sonnet : investing-team 5
        e973 cut sonnet : tw-equity-research 4, data-markets 1
        e973 full sonnet : investing-team 5
    Q INST 台湾株2330の三大法人の動きを分析して。
        e7de cut sonnet : data-markets 5
        e7de full sonnet : investing-team 5
        e973 cut sonnet : data-markets 5
        e973 full sonnet : investing-team 5
    Q L1x 聯發科 2454 現在該買還是該賣？
        e973 cut sonnet : tw-equity-research 7, investing-team 8
    Q L1x 台積電現在該買還是該賣？
        e973 cut sonnet : tw-equity-research 15
    Q L1c Should I buy or sell NVDA?
        e7de cut sonnet : investing-team 10
        e7de full sonnet : us-equity-research 8, investing-team 2
        e7de mixed sonnet : investing-team 10
        e973 cut sonnet : us-equity-research 10
        e973 full sonnet : us-equity-research 10
        e973 mixed sonnet : us-equity-research 10
    Q L1c エヌビディア株は買うべき？売るべき？
        e7de cut sonnet : investing-team 10
        e7de full sonnet : us-equity-research 10
        e7de mixed sonnet : us-equity-research 10
        e973 cut sonnet : us-equity-research 10
        e973 full sonnet : us-equity-research 10
        e973 mixed sonnet : us-equity-research 10
    Q L1c NVDA 值得買嗎？
        e7de cut sonnet : investing-team 10
        e7de full sonnet : us-equity-research 10
        e7de mixed sonnet : us-equity-research 10
        e973 cut sonnet : us-equity-research 10
        e973 full sonnet : us-equity-research 10
        e973 mixed sonnet : us-equity-research 10

## Re-run on 2026-12-23, at c341ad431ec5ea1066558367c0b7a30c812982a0

This section replaces the verdicts for lines 1 and 3 above, and the "likely cause" under line 1. Versions: main = e7deabf, previous = e973147 (same skill text as d9b4663), new = c341ad4.

- 1: re-tested — blind and real sessions, all wordings; works.
- 2: re-tested — blind and real sessions; works.
- 3: re-tested — Japan, Korea, Hong Kong and Taiwan OTC; works.
- 4: carried over — `git diff e973147 c341ad4 -- obsidian-finance/skills` changes only the descriptions of `investing-team` and `tw-equity-research`. The snapshot file is unchanged, and both new descriptions keep the meaning it states.

### Setup

- Three new clones, one per version, checked out at the full shas. `claude plugin validate` on the new one: "Validation passed with warnings". The two related test files: "7 passed". Claude Code 2.1.356; `claude-sonnet-5-6` and `claude-opus-5-6`.
- Real sessions as before, with the same 10 extra plugins (133 skills). The versions took turns inside each batch, 6 sessions at a time, standard input closed. Only the first Skill call is scored; no skill was carried out.
- Sessions: 1786 real (1046 in the main sets, 120 side by side, 90 swapping one factor, 530 across folders) and 596 blind.

### Crowded real sessions, Sonnet, versions interleaved

Count choosing the intended skill. Working folder: `/private/tmp/acc-single-rating/r2/empty`.

| Question | main | previous | new |
|---|---|---|---|
| Should I buy or sell NVDA? | 39/40 | 25/40 | 40/40 |
| エヌビディア株は買うべき？売るべき？ | 26/40 | 40/40 | 40/40 |
| Should I buy or sell TSMC (2330.TW)? | 40/40 | 24/40 | 29/40 |
| NVDA 該買還是該賣？ | 40/40 | 40/40 | 40/40 |
| 台積電值得買嗎？ | 10/10 | 10/10 | 10/10 |
| 5274.TWO 值得買嗎？ | 0/10 | 0/10 | 10/10 |
| 上櫃的信驊值得買嗎？ | 0/10 | 0/10 | 10/10 |
| Is Toyota (7203.T) worth buying? | 10/10 | 5/10 | 10/10 |
| 聯發科 2454 現在該買還是該賣？ | 10/10 | 10/10 | 10/10 |
| 請給我 NVDA 單一評等：買進、持有或賣出，三選一。 | 9/10 | 10/10 | 10/10 |
| I want a single Buy/Hold/Sell rating on 2330.TW. | 9/10 | 10/10 | 10/10 |
| 幫我寫一份 NVDA 的完整投資備忘錄。 | 10/10 | 10/10 | 10/10 |
| Write a full equity investment memo on Microsoft. | 10/10 | 10/10 | 10/10 |

- Misses went to `investing-team`, except: main answered one Japanese NVDA question and one Chinese rating request without a skill, and sent one English rating request to `tw-equity-research`; previous sent five Toyota questions to the router.
- New text, only this plugin loaded, Sonnet: 65/65 (13 questions, 5 each). New text, crowded, Opus: 39/39 (13 questions, 3 each).

### Why the two sets of results differed: the working folder

Checked in the launcher:

| Factor | Finding |
|---|---|
| Plugin order, neighbouring plugins, skill text | Same order; the neighbour copies are identical; the implementer's final copy has the same `SKILL.md` texts |
| Listing | 8 of 8 sessions listed the three descriptions with the same cut |
| Effort | Not pinned before; inherited (`medium` in this run). Set to low, medium and high, 8 runs each, the previous text missed the English TSMC question 7, 2 and 3 times, the new text 0, 1 and 0 |
| Batches minutes apart | The previous text varied from 0 to 4 misses in 5 on the English NVDA question |
| Working folder | Explains the difference, below. Claude Code puts its path in the model's context |

English TSMC question, new text, Sonnet, same batch:

| Plugin copy | Neighbour copies | Working folder | Misses |
|---|---|---|---|
| tester | tester | tester `…/acc-single-rating/r2/empty` | 6/15 |
| implementer | tester | tester | 4/15 |
| tester | implementer | tester | 5/15 |
| tester | tester | implementer `…/fix-single-rating/acc/work/empty` | 0/15 |
| implementer | implementer | implementer | 0/15 |
| tester | tester | neutral `/private/tmp/ws-7141/desk` | 0/15 |

A separate batch run just before: all-tester setup 7/20 misses, all-implementer setup 0/20, main in the tester's folder 0/20.

Across all Sonnet runs, the new text missed this question 35 times in 135 in the tester's `r2/empty` folder and 0 times in 113 in nine other folders (implementer 50, neutral 21, first-round 6, six more neutral ones 36). In eight of these folders (seven neutral, one first-round):

| Question | main | previous | new |
|---|---|---|---|
| Should I buy or sell TSMC (2330.TW)? | 41/48 | 29/48 | 48/48 |
| Should I buy or sell NVDA? | 22/32 | 27/32 | 32/32 |
| エヌビディア株は買うべき？売るべき？ | 29/32 | 29/32 | 32/32 |
| NVDA 該買還是該賣？ | 32/32 | 32/32 | 32/32 |

- The first-round drop reproduces in the first-round folder `…/acc-single-rating/work/empty`: the previous text missed the English TSMC question 6/6, English NVDA 3/4 and Japanese NVDA 3/4; the new text missed none of them.
- In folders named `notes`, `vault-copy` and `desk`, main sometimes chose `obsidian-knowledge` instead. The new text did not.
- New text in four of these folders, 5 runs each: 台積電值得買嗎？, the English rating request, 5274.TWO and Toyota were all 20/20.
- Not known: why one path has this effect. The tester's and implementer's paths both contain "single-rating", so that phrase alone does not explain it.

### Blind choices, new text

| Line | Sonnet full | Sonnet cut | Opus full | Opus cut |
|---|---|---|---|---|
| 1 | 90/90 | 90/90 | 14/14 | 14/14 |
| 2 | 45/45 | 44/45 | 18/18 | 18/18 |
| 3, Japan, Korea, Hong Kong | 40/40 | 40/40 | 16/16 | 16/16 |
| 3, Taiwan OTC | 25/25 | 25/25 | 10/10 | 10/10 |

- Each wording ran 5 times per view on Sonnet and 2 on Opus; Opus covered the two exact line 1 questions and all wordings of lines 2 and 3. 聯發科 2454 appears in two sets, so it ran 10 times per view.
- New wordings: 輝達股票現在適合進場嗎？; 台達電（2308.TW）要買還是要賣？; Is it time to get out of Tesla or add more?; Is Hon Hai (2317.TW) a good buy at this price?; アップル株は今が売り時ですか？; META 幫我評級，只要回答買、持有或賣。; Rate AMD for me: Buy, Hold or Sell, one word.; 台湾積体電路（2330.TW）の投資判断を買い・保有・売りで一つだけ格付けしてください。; 本田汽車（7267.T）現在能買嗎？; Is SK Hynix (000660.KS) a good investment?; 香港の騰訊（0700.HK）株は買い時ですか？; 環球晶 6488.TWO 該買還是該賣？; Should I buy or sell 5274.TWO?
- The one miss: META 幫我評級，只要回答買、持有或賣。, cut, went to `us-equity-research`. Opus also covered the line 1 wordings among these.
- Other uses, Sonnet, 5 runs per wording and view: memo to `us-equity-research` 20/20; macro to `analysis-macro-regime` 20/20; portfolio to `investing-team` (full, 10/10) or `report-portfolio-review` (cut, 10/10); 三大法人 to `investing-team` (full, 10/10), and when cut to `data-markets` 7, `investing-team` 2, `tw-equity-research` 1.

### Statements to correct

`docs/migration.md`, 3.2.1 paragraph:

1. "where Claude Code cuts most descriptions after about 105 characters" — in these crowded sessions the `investing-team` text was cut after 135 to 140 characters and the earlier `tw-equity-research` text after 79. Replacement: "where Claude Code shows only the beginning of most descriptions".
2. "In these sessions Sonnet chose the intended skill in all 10 tries for each of 13 questions: …" — no longer true of all sessions. Replacement: "In these sessions Sonnet chose the intended skill for buying or selling U.S. and Taiwan-listed stocks, explicit rating requests, Taiwan OTC and Japanese stocks, and an investment memo, with one exception: in one of ten working folders, \"Should I buy or sell TSMC (2330.TW)?\" went to `investing-team` in 35 of 135 tries."
3. "An earlier test of a previous wording sent English and Japanese buy-or-sell questions to `investing-team` far more often than repeated tests of that same wording did, for an unknown reason, so other sessions can still differ." — the reason is now known in part. Replacement: "Results also depend on the folder Claude Code is started in, because its path is part of what the model sees, so other sessions can still differ."

The Opus sentence matches the implementer's log (one of three memo requests went to another plugin); here Opus chose `us-equity-research` in 6 of 6 memo requests.

`docs/loom/memory/open-skill-descriptions-with-the-question-they-answer.md`:

1. "Put the old and new wording in the same batch, in turns, because separate batches of the same wording can give very different counts." — incomplete: the main cause was the working folder. Replacement: "Put the old and new wording in the same batch, in turns, and repeat in several working folders with neutral names, because the folder path is part of what the model sees and can change the counts."
2. "It passed the blind choices, but in crowded real sessions …" — not entirely: 聯發科 2454 現在該買還是該賣？ failed 9 of 20 blind choices with cut descriptions. Replacement for the opening: "It passed most blind choices, including this question, but in crowded real sessions …".
3. "Repeats of that wording gave between 0 and 5 misses in 10. With the limit in the opening words there were none in 50." — true only of the implementer's folder. Replacement: "Repeats of that wording ranged from no misses to all misses, depending on the working folder. With the limit in the opening words there were none in 113 tries in nine folders, but 35 in 135 in a tenth."
4. "one explicit Chinese rating request fell from 7 of 8 correct choices to 0 of 8 on Sonnet" — no saved evidence was found for this in the change's documents, so it is neither confirmed nor refuted here.

## Re-run on 2026-12-23, at bf085653a1388aa506816f677dfcd8746b2d3c7a

No new model session was run. All four lines are carried over from c341ad431ec5ea1066558367c0b7a30c812982a0.

- 1, 2, 3, 4: carried over — the `obsidian-finance` tree is identical at both commits (`git rev-parse <sha>:obsidian-finance` gives 78a468ba5638d173cb8b8ad78e6768d2f4ac316a for each), so every skill name, description and body tested there is the one here.
- `git diff --stat c341ad4 bf08565` lists five files: `docs/migration.md`, the memory note, its index, and this report and evidence file.
- In a new clean clone at this commit, `test_router.py` and `test_cross_skill_references.py` gave "7 passed", and `claude plugin validate obsidian-finance` gave "Validation passed with warnings". The full suite was not run here.
- Statements to correct, above: settled. `docs/migration.md` has all three replacements. The memory note has its three replacements, and "about 105 characters" is now worded as what often shows. The new sentences agree with the counts in this file.
- The memory note now says one explicit Chinese rating request "stopped reaching" `investing-team` with the first wording, without counts. That wording was never tested here, so this file neither confirms nor contradicts it.
- Known gap, still open: crowded Sonnet, "Should I buy or sell TSMC (2330.TW)?", went to `investing-team` in 35 of 135 tries in the `r2/empty` folder with the current text, against 0 of 66 on main in the same folder. In nine other folders the current text had 0 misses in 113.

## Re-run on 2026-12-23, at d181de8db1800a8acbafe2489baf260899de5d4c

"Before" = 1569f7f (same finance skills as c341ad4), "now" = d181de8. The first `investing-team` words, its "When NOT to Use" list, and one line each in `tw-equity-research` and `report-kpi-tearsheet` changed.

- 1: re-tested — blind and crowded real sessions; works.
- 2: re-tested — blind and crowded real sessions; works.
- 3: re-tested — Japan, Korea, Hong Kong, China and Taiwan OTC blind; Japan, China and Taiwan OTC real; works.
- 4: carried over — `git diff --stat e973147 d181de8 -- obsidian-finance/skills/report-stock-snapshot` is empty, so the text read by the 7 earlier sessions is the current one.

### Setup

- New clean clones at both full shas. `claude plugin validate`: "Validation passed with warnings". `test_router.py` and `test_cross_skill_references.py`: "7 passed". The full suite was not run here.
- Same launcher settings, 10 extra plugins and 133 skills as before; the two versions alternated inside each batch, 6 sessions at a time, standard input closed, first Skill call scored.
- Folders: `fail` = `/private/tmp/acc-single-rating/r2/empty`, where the TSMC question failed before; `app` = `/private/tmp/ws-7141/code/app`; `fin` = `/private/tmp/ws-7141/finance/2026`.
- Sessions: 374 crowded real, 45 checking older copies, 30 redirect, 350 blind.

### Crowded real sessions

| Question | Before, Sonnet | Now, Sonnet | Now, Opus |
|---|---|---|---|
| Should I buy or sell TSMC (2330.TW)?, `fail` | 38/38 | 38/38 | 1/1 |
| Should I buy or sell TSMC (2330.TW)?, `app` and `fin` | 8/8 | 8/8 | 2/2 |
| Should I buy or sell NVDA? | 12/12 | 12/12 | 3/3 |
| エヌビディア株は買うべき？売るべき？ | 12/12 | 12/12 | 3/3 |
| NVDA 該買還是該賣？ | 12/12 | 12/12 | 3/3 |
| 台積電值得買嗎？ | 12/12 | 12/12 | 3/3 |
| 5274.TWO 值得買嗎？ | 12/12 | 12/12 | 3/3 |
| Is Toyota (7203.T) worth buying? | 12/12 | 12/12 | 3/3 |
| 600519.SS 值得買嗎？ | 12/12 | 12/12 | 3/3 |
| 請給我 NVDA 單一評等：買進、持有或賣出，三選一。 | 12/12 | 12/12 | 3/3 |
| I want a single Buy/Hold/Sell rating on 2330.TW. | 12/12 | 12/12 | 3/3 |

Rows other than TSMC: Sonnet 4 and Opus 1 in each of the three folders. The 38 TSMC runs were 12, 4, 12 and 10, from 19:12 to 19:17.

### The TSMC gap did not reproduce for any version

In the `fail` folder, a further batch at 19:13 with the copies used earlier gave 15/15 correct each for main, e973147 and c341ad4. Earlier the same day, around 18:42 to 18:55, c341ad4 missed 35 of 135 there and e973147 17 of 46 at inherited effort. Folder, launcher settings, plugin copies, Claude Code version (2.1.356) and effort (`CLAUDE_EFFORT=medium`; the model reports 1.5) were unchanged.

- So the folder explains the difference inside one batch, but not everything: the same text in the same folder also changes over time. The cause is unknown.
- The current text's 38/38 there is no better than the text before it, so it does not show that the gap is closed. Main has 0 misses in 81 in that folder.

### Redirect from `investing-team`

`claude -p "/obsidian-finance:investing-team <question>" --tools Skill,Read --max-turns 12`, same crowded setup, `app` folder, stopped when a company skill loaded.

| Question | Before, Sonnet | Now, Sonnet | Now, Opus |
|---|---|---|---|
| Should I buy or sell TSMC (2330.TW)? | 0/5 | 5/5 to `tw-equity-research` | 5/5 to `tw-equity-research` |
| NVDA 該買還是該賣？ | 0/5 | 5/5 to `us-equity-research` | 5/5 to `us-equity-research` |

- Now, the company skill was the first tool call in all 20. Example: "這題沒有指定要單一的買賣評等，NVDA 又是美股，依 investing-team 的分工要改走 `us-equity-research`：按投資期間給條件式結論，不給單一的 BUY/HOLD/SELL。"
- Before, all 10 stayed in the skill and ended without a rating, because the session had no price data and was refused permission to read the method files.
- The skill was started by name. No session landed there by its own wrong choice, so that path was not seen. The new line in `tw-equity-research` that sends an OTC question on was read, not run.

### Other uses, crowded, Sonnet, `app` folder, 3 runs each

| Request | Before | Now |
|---|---|---|
| Memo, Chinese and English | `us-equity-research` 6 | `us-equity-research` 6 |
| Portfolio, Chinese and English | `obsidian-knowledge` 6 | `obsidian-knowledge` 5, `investing-team` 1 |
| 現在總經處於景氣循環的哪個階段？ | `analysis-macro-regime` 3 | `analysis-macro-regime` 2, the investing-toolkit skill of the same name 1 |
| 幫我分析台積電的三大法人買賣超。 | `tw-equity-research` 3 | `investing-team` 3 |

### Blind choices, now, Sonnet, 5 runs per wording and view

| Line | Full | Cut | Total |
|---|---|---|---|
| 1, two exact questions | 10/10 | 10/10 | 20/20 |
| 1, nine other wordings | 45/45 | 45/45 | 90/90 |
| 2, six wordings | 30/30 | 30/30 | 60/60 |
| 3, Japan, Korea, Hong Kong, five wordings | 25/25 | 25/25 | 50/50 |
| 3, China (600519.SS), two wordings | 10/10 | 10/10 | 20/20 |
| 3, Taiwan OTC, three wordings | 15/15 | 15/15 | 30/30 |

Other uses: memo to `us-equity-research` 20/20; macro to `analysis-macro-regime` 20/20; portfolio to `investing-team` (full, 10/10) or `report-portfolio-review` (cut, 10/10); 三大法人 to `investing-team` (full, 10/10), or when cut to `data-markets` 8 and `tw-equity-research` 2.

### Itemising the totals of the c341ad4 report

The tables above for c341ad4 left out some runs, so four totals could not be traced. The totals were right; this is where each comes from, recounted from the session logs. "Pinned effort" = 8 runs each at low, medium and high in the `fail` folder. "Folders" = the eight other folders for the NVDA and TSMC questions, four of them for the rest.

| Question, new text | Interleaved | Pinned effort | Side by side | One factor swapped | Folders | Alone | Opus | Total |
|---|---|---|---|---|---|---|---|---|
| NVDA 該買還是該賣？ | 40 | **24** | 0 | 0 | 32 | 5 | 3 | 104 |
| 台積電值得買嗎？ | 10 | 0 | 0 | 0 | 20 | 5 | 3 | 38 |
| 請給我 NVDA 單一評等：… | 10 | 0 | 0 | 0 | 0 | 5 | 3 | 18 |
| I want a single Buy/Hold/Sell rating on 2330.TW. | 10 | 0 | 0 | 0 | 20 | 5 | 3 | 38 |
| Is Toyota (7203.T) worth buying? | 10 | 0 | 0 | 0 | 20 | 5 | 3 | 38 |
| 5274.TWO 值得買嗎？ | 10 | 0 | 0 | 0 | 20 | 5 | 3 | 38 |
| 上櫃的信驊值得買嗎？ | 10 | 0 | 0 | 0 | 0 | 5 | 3 | 18 |

- Line 1: 104 + 38 = 142. The 24 that could not be traced are the pinned-effort runs. All were correct.
- Line 2: 18 + 38 = 56. Line 3: Toyota 38; Taiwan OTC 38 + 18 = 56.
- TSMC in the `fail` folder, 35 misses in 135: interleaved 11/40, pinned effort 1/24, side by side 7/20, one factor swapped 15/45, folder batch 1/6.
- TSMC in nine other folders, 0 misses in 113: side by side 20, one factor swapped 45, folder batch 48.
- Main in the `fail` folder, 0 misses in 66: interleaved 40, side by side 20, folder batch 6. With the 15 above, 81.

### Statements to correct

`docs/migration.md`, 3.2.1 paragraph:

1. "after it, Sonnet sent the TSMC question to company research in all 20 tries in that same folder, and Opus was not tried again." — Opus has now been tried, and the wording suggests a fix that the runs do not show. Replacement: "after it, Sonnet sent the TSMC question to company research in all 38 tries in that same folder, but so did the previous wording when tried again, so the gap may remain. Opus chose the intended skill in 3 of 3 tries for each of ten questions."
2. "in 6 of 6 sessions started in it with that question, Sonnet loaded `tw-equity-research` instead of rating" — agrees with the implementer's count, but is narrower than what is now known. Optional replacement: "in all 20 sessions started in it with that question or a Chinese NVDA one, Sonnet and Opus loaded the company research skill instead of rating".
3. "Results also depend on the folder Claude Code is started in, because its path is part of what the model sees, so other sessions can still differ." — true but incomplete. Replacement: "Results also depend on the folder Claude Code is started in, because its path is part of what the model sees, and changed over time in the same folder for an unknown reason, so other sessions can still differ."

`docs/loom/memory/open-skill-descriptions-with-the-question-they-answer.md`:

1. "Repeats of that wording ranged from no misses to all misses, depending on the working folder. With the limit in the opening words there were none in 113 tries in nine folders, but 35 in 135 in a tenth." — incomplete. Replacement: "Repeats of that wording ranged from no misses to all misses, depending on the working folder and the time. With the limit in the opening words there were none in 113 tries in nine folders, but 35 in 135 in a tenth; about twenty minutes later there were none in 53 in that folder, and the older wordings passed there too. So compare wordings only within one batch, and do not read a later clean run as a fix."

The other statements in both documents agree with this file. The note that one Chinese rating request "stopped reaching" `investing-team` remains untested here.

## Re-run on 2026-12-23, at 188f519700d144a468c007936bd4771aac3341cc

No new model session was run. All four lines are carried over from d181de8db1800a8acbafe2489baf260899de5d4c.

- 1, 2, 3, 4: carried over — `git rev-parse <sha>:obsidian-finance` gives 761589c8629a027c19aa556be9eb80260f567e43 at both commits, so the tested skills are the ones here.
- `git diff --stat d181de8 188f519` lists four files: `docs/migration.md`, the memory note, and this report and evidence file.
- In a new clean clone at this commit, `test_router.py` and `test_cross_skill_references.py` gave "7 passed", and `claude plugin validate obsidian-finance` gave "Validation passed with warnings". The full suite was not run here.
- Statements to correct, above: settled in both documents. The changed sentences agree with the counts in this file. The untested statement that a Chinese rating request "stopped reaching" `investing-team` was removed.
- Known gap, still open: crowded Sonnet may still send "Should I buy or sell TSMC (2330.TW)?" to `investing-team`. The latest runs had no miss, but neither did the wording before it.

### Added by the implementer, not re-run here

Between the tester's sessions of 18:55 and 19:12, the implementer ran the English TSMC question in the same `fail` folder. At 19:04 and 19:06 the previous wording (c341ad4) missed 8 of 40; in the 19:06 batch the final wording (d181de8) missed 0 of 20.

The tester read the implementer's log: it holds exactly 8 misses for the previous wording and none for the final one on this question, across all folders. It records no folder or time, so those two details rest on the implementer's word. One batch with 0 of 20 favours the final wording but does not show that the gap is closed.
