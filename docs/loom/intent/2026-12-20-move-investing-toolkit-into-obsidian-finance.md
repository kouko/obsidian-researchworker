# 把 investing-toolkit 的內容與功能轉移到 obsidian-finance
originator: kouko
kind: product
needs-design: yes — 合併後的技能名稱、入口與使用者在對話中觸發的路由行為改變，目前沒有規格涵蓋合併後技能的觸發描述與分工
status: confirmed 2026-12-20
intent_confirmed_sha: cb864dbc3221b72a058c408333c28734e13d3631
publication: automatic — authorized 2026-12-20 by kouko

## Problem

財務功能目前分散在兩個外掛：一個提供美股公司研究、台股公司研究、產業研究與技術分析；另一個提供資料取得、各類分析計算、篩選、投資組合與報告備忘錄。使用者在對話中提出財務需求時，兩個外掛的技能一起競爭路由：2026-12-20 的美股公司研究 dogfood 測試中，28 次應該觸發的請求只有 5 次選到目標技能，其中 4 次被另一個財務外掛的技能接走。兩邊也有重疊：技術分析與美股公司研究各有一組功能相近的技能，使用者要自己分辨該用哪一個。使用者現在只能記住哪個外掛負責什麼，或在路由錯誤後手動指定技能。

## Proposed outcome

財務功能集中到 obsidian-finance 一個外掛：investing-toolkit 的全部技能與內容（資料取得、分析、報告、路由）改由 obsidian-finance 提供，investing-team 的投資研究協定、檢查清單與標準也一併納入，讓需要這些協定的技能不必依賴 domain-teams。重疊的技能現在就合併：技術分析保留 technical-analysis 這個名稱並納入技術指標計算，美股公司研究保留 us-equity-research 這個名稱並納入一次性的股票投資備忘錄；兩個合併後的技能都保留原本兩邊的功能。路由技能改名 using-obsidian-finance，成為整個 obsidian-finance 的入口。monkey-skills 裡的 investing-toolkit 與 investing-team 這次先保留不動，之後另一次變更再移除。

## Acceptance

1. 只安裝 obsidian-finance（不安裝 monkey-skills）時，對話中可用的財務技能包含原 investing-toolkit 的全部功能與 investing-team，共 18 個技能：資料取得、7 個分析技能、4 個報告技能、investing-team、路由 using-obsidian-finance，以及既有的 us-equity-research、tw-equity-research、industry-research、technical-analysis。
2. 合併後的 technical-analysis 同時提供既有技術分析（近期日線的價量分析、短中長期展望、可存成 Obsidian 筆記）與原 analysis-technical 的技術指標計算（RSI-14、MACD-12-26-9、Bollinger-20、ATR-14、SMA-20-50-200）；給定 OHLCV JSON 時可產出指標 JSON，且不需要網路。
3. 合併後的 us-equity-research 同時提供既有的美股季度研究（研究資料夾、跨季接續、缺口搜尋）與原 report-equity-memo 的一次性股票投資備忘錄流程（含 investing-team 的協定與閘門）；一次備忘錄可在不安裝 domain-teams 的情況下完成。
4. 路由技能 using-obsidian-finance 能把使用者導向 obsidian-finance 的全部 18 個技能（含既有的台股、產業、技術分析與美股研究），obsidian-finance 中不再有 using-investing-toolkit。
5. 搬入的技能與文件不再要求安裝 monkey-skills 的 investing-toolkit 或 domain-teams 的 investing-team 才能執行；技能之間互相參照的路徑與名稱一致。
6. 既有 obsidian-finance 的四個技能維持原有入口與行為，使用者既有研究筆記與 vault 設定不被改寫。
7. monkey-skills 的 investing-toolkit 與 domain-teams 的 investing-team 內容這次不被修改。
8. obsidian-finance 的版本在所有記錄版本的位置一致更新，對外說明的技能清單反映新增的技能，套件測試命令（含搬入的投資技能測試）全數通過。

## Constraints

- user-decided — monkey-skills 的 investing-toolkit「先保留，之後再移除」：本次只在 obsidian-finance 新增，來源的移除是之後另一次變更（2026-12-20 kouko 確認）。
- user-decided — domain-teams 的 investing-team「一起搬進來」（2026-12-20 kouko 確認）。
- user-decided — 重疊的技能「現在就合併重疊的」（2026-12-20 kouko 確認）。
- user-decided — 技術分析合併後保留現有名稱 technical-analysis（2026-12-20 kouko 確認）。
- user-decided — 美股公司研究合併後保留現有名稱 us-equity-research（2026-12-20 kouko 確認）。
- user-decided — 合併後的技能「兩邊功能都保留」（2026-12-20 kouko 確認）。
- user-decided — 路由技能改名 using-obsidian-finance，作為整個 obsidian-finance 的入口（2026-12-20 kouko 確認）。
- user-decided — 目的為「路由競爭（dogfood 發現）」與「集中財務功能在一個外掛」（2026-12-20 kouko 確認）。
- 依專案產品原則保存既有筆記、設定與使用者編輯。
- 修改出貨內容時，依 repo 規則調升套件版本。
- 不改動使用者 vault 的既有研究筆記。

## Value case

- 受益者：kouko，以及在對話中使用這些財務技能的研究者。
- 現在處理的理由：兩個財務外掛的路由競爭已在 2026-12-20 的 dogfood 測試中測得（28 次應觸發只有 5 次選到目標技能，其中 4 次被另一個財務外掛接走），且同一類功能分散在兩邊造成重疊。
- 現有替代：記住哪個外掛負責什麼，或在路由錯誤後手動指定技能。
- 本輪取捨：先把功能集中並合併重疊技能；monkey-skills 的來源移除與 dogfood 的其他發現另案處理。
- GO — 使用者明確指定方向，且路由競爭已有測試數據。

## Out of scope

- 從 monkey-skills 移除 investing-toolkit 或 domain-teams 的 investing-team（之後另一次變更）。
- 2026-12-20 的美股公司研究 dogfood 報告中其他發現的修正。
- 財務研究資料存放方式的調整（登錄檔與原始檔結構）。
- 搬移 investing-team 以外的 domain-teams 技能（例如 docs-team）。
- 改寫或遷移使用者 vault 的既有研究筆記。
- 修改 monkey-skills 的任何內容。

## Open questions

- none
