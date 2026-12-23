# 只有明確要求買賣評等時，才使用舊的投資決策功能
originator: kouko
kind: product
needs-design: no — 使用者會看到的行為已由 3.2.0 的 UI flows 定義（「值得買嗎」得到分期間的季度研究，明確要求評等才得到單一評等）；這次只讓功能簡介和它一致
evidence: [docs/loom/2026-12-23-answer-worth-investing-by-horizon/spec.md, docs/loom/2026-12-23-answer-worth-investing-by-horizon/acceptance-test-report.md]
status: confirmed 2026-12-23
intent_confirmed_sha: 03c73d9a87afadc033aa621ee1e1d0a8ad48af74
publication: automatic — authorized 2026-12-23 by kouko

## Problem

3.2.0 起，kouko 直接問美股或台股「值得買嗎」「該買還是該賣」，應該得到分短、中、長期結論的季度研究。

但舊的投資決策功能，簡介仍寫著適用於買進、持有或賣出的判斷；個股快照也用同樣的說法介紹它。AI 如果只看簡介來選功能，就可能選到舊功能，kouko 只會得到單一評等，看不到各期間的結論。

目前只能在提問時自己講明要做季度研究。

## Proposed outcome

各處對舊投資決策功能的介紹說法一致：明確要求單一買賣評等時才用它給評等。直接問美股或台股值不值得買，由季度研究回答。

## Acceptance

1. 只看各功能的簡介來選擇時，「NVDA 該買還是該賣？」和「台積電值得買嗎？」都會選到季度研究。
2. 明確要求單一的買進、持有或賣出評等時，仍會選到舊的投資決策功能。
3. 季度研究不涵蓋的股票，例如日股，問值不值得買時，仍會選到舊的投資決策功能。
4. 個股快照介紹後續分析時，說明只有明確要求評等才使用舊的投資決策功能，並指出美股和台股值不值得買由季度研究回答。

## Constraints

- 不改變舊投資決策功能的分析方法、評等方式和其他用途。
- 不改寫筆記庫裡既有的筆記。

## Value case

- 受益者：直接問股票值不值得買的 kouko。
- 為什麼現在做：3.2.0 剛改成由季度研究回答，簡介不一致會讓同一個問題得到兩種答案。
- 不做的話：仍可能只得到單一評等。
- GO：kouko 已要求另開這個小修改。

## Out of scope

- 移除舊的投資決策功能，或把它併入公司研究。
- 投資備忘錄的內容與評等。
- 安全空間的共用標準。

## Open questions

- none
