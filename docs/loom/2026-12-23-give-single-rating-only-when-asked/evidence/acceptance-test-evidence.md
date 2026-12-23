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
- Likely cause, not tested: the visible opening of the cut `investing-team` description offers a Buy/Hold/Sell rating on any stock, while the sentence sending buy questions elsewhere is cut off. The blind `mixed` view did not reproduce the drop, so other parts of a crowded session also matter.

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
