# 產業季研究 → 公司季研究 → 交叉分析的流程寫進說明文件
originator: kouko
kind: product
needs-design: yes — agent 會在 vault 產出新的「產業 × 公司交叉分析」筆記,目前沒有任何說明或規格定義它放哪、寫什麼
evidence: [obsidian-finance/skills/equity-research-us/SKILL.md, obsidian-finance/skills/equity-research-us/references/industry-and-competition.md, obsidian-finance/skills/industry-research/SKILL.md]
status: confirmed 2026-12-03
intent_confirmed_sha: d46f0cc894f12e9a433cbc38bd24591bfc1507a5
publication: automatic — authorized 2026-12-03 by kouko

## Problem
使用者想用「先做產業季研究,再做產業內公司與上下游公司的季研究,最後把產業和每家公司交叉比對」的方式做最深度的季度研究。美國貨運鐵路 2026Q3 試運行證明這條路走得通,但 agent 只照現有說明做時會卡住:

- 把同業公司的季報登記成「本公司財報」,發布時被判定同一季有兩份不同的本公司財報而擋下。
- 方法版本綁定時給的欄位和系統要求的不一致,發布被擋下。
- 原始檔沒放在說明指定的位置,下一季接續時跳出一堆假的缺口。
- 產業研究做完後,要研究哪幾家公司、每家要引用哪些產業結論,說明裡沒有;是靠使用者在對話中一步步指揮。
- 最後的產業 × 公司交叉分析沒有任何寫法可依循,每次只能臨時手寫,格式和放置位置都不固定。

結果是每做一次都要使用者在旁邊糾正,無法穩定重複到下一季或其他產業。

## Proposed outcome
agent 只照外掛附帶的說明,就能把「產業季研究 → 選定公司季研究 → 交叉分析筆記」完整走一遍,不再撞到上述錯誤,交叉分析筆記有固定的位置和內容要求。

## Acceptance
1. 在新的 session 中,agent 只依說明文件,於乾淨測試 vault 完成一個產業季研究、一家產業內公司與一家上下游公司的季研究,發布時沒有出現「同業財報被當成本公司財報」或「方法綁定欄位不符」的錯誤。
2. 上述公司季研究發布後,下一季的接續檢查沒有因原始檔放置位置產生的缺口。
3. 產業季研究發布後,agent 依說明列出本季要研究的產業內公司與上下游公司,以及每家要引用的產業結論。
4. 公司季研究完成後,vault 中出現一篇產業 × 各公司交叉分析筆記,位置符合說明,其中每個數字都能追到已發布的產業或公司筆記。
5. 沒有新增程式、指令或新的 skill;套件測試全部通過;外掛版本依 repo 規則升版。

## Constraints
- user-decided — 「不要又搞出複雜的對照表機制跟 script 出來」:只改說明文件,不新增程式或對照表機制。
- 既有 vault 筆記不改寫、不搬移。
- 歷史截止日規則不變:公司只能引用在該公司評估截止日前已公開的產業結論。
- 不放寬任何既有發布檢查。

## Value case
- 受益者:使用者本人,做跨季、跨產業的深度研究。
- 急迫性:試運行剛完成,下一季與其他產業要沿用同一流程。
- 現有替代方案:每次在對話中逐步指揮 agent,並手動修正錯誤。
- 被擠掉的工作:無明顯排擠。
- GO — 試運行已證明流程有效,缺的只是說明。

## Out of scope
- 產業研究自動觸發公司研究(由 agent 依說明依序執行即可)。
- 新的總控 skill(方案 C,另行評估)。
- 台股研究 skill。
- 修改試運行 vault 的既有筆記。

## Open questions
- none
