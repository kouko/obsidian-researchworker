# 研究結論使用 Obsidian 原生摘要區塊
originator: kouko
kind: product
needs-design: yes — 研究筆記的可見摘要格式改變，需明確區分提示區塊與一般引文
status: confirmed 2026-12-21
intent_confirmed_sha: 1d80e427394e85344b8603961b12f5c98e945d1b
publication: automatic — authorized 2026-12-21 by kouko

## Problem
研究筆記目前要求以圖示開頭的普通引用呈現結論，未使用 Obsidian 內建摘要類型；使用者希望改用原生格式，並釐清是否應強制使用內建提示類型。

## Proposed outcome
研究結論使用原生摘要提示區塊；對提示類型建立範圍清楚的規範，保留普通引用的用途。

## Acceptance
1. 研究技能與其範例使用原生 summary 摘要格式，不再要求圖釘引用格式。
2. 一般撰寫規範明確區分提示區塊與引文，且不要求所有筆記或章節新增提示區塊。
3. 既有參考表逐列涵蓋 27 個內建名稱與別名、各一句用途及別名關係；用途為選用建議，不強制區分近義名稱。
4. 對應套件版本與公開說明一致，相關套件測試通過。

## Constraints
- 使用使用者指定的 [!summary] 類型。
- 保留既有 vault 筆記與設定，不追溯改寫。

## Value case
受益者是使用研究技能撰寫 Obsidian 筆記的 kouko。目前以普通引用呈現摘要；改用已內建的摘要類型能符合本次明確要求。GO — 修改範圍可限定在現有技能規範與範例，無需額外呈現機制。

## Out of scope
- 既有筆記的批次轉換。
- 新增自訂 CSS、主題或外掛。
- 改動研究內容與來源查核方法。

## Open questions
- none
