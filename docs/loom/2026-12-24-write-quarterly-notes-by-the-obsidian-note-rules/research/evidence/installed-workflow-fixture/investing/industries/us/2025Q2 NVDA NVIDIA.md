---
title: 2025Q2 NVDA NVIDIA
type: research
ticker: NVDA
quarter: 2025Q2
as_of: 2024-08-29T23:59:00-04:00
status: partial
updated: 2026-12-26
---

# 2025Q2 NVDA NVIDIA

> **隔離測試說明**：本筆記為 `obsidian-finance` 已安裝版本 **3.2.1** 的隔離測試產出（fixture trial），僅使用 `nvidia-full-source-set.md` 凍結的六項公開來源與 `2024-08-29 23:59 EDT` 歷史截止日；未存取 SEC 網站、未修改真實 Obsidian vault、未修改已安裝外掛。

## 結論

主要問題：在截止日（2024-08-29 23:59 美國東部時間）的可得股價與證據下，NVIDIA 是否值得投資？

**暫緩給出各期間投資結論（withhold）。** 依已安裝版 3.2.1 規範的「無可用收盤價時暫緩」規則：本測試在凍結來源集內未能確認截止日或更早之合格已收盤股價。已檢查之來源為 [The National 2024-08-29 報導](https://www.thenationalnews.com/business/markets/2024/08/29/nvidia-shares-tumble-after-forecast-but-dow-sets-new-record/)，該頁顯示更新時間 `9:47 PM` 但未標示時區，無法確認其現行文字版本於截止前可得。因缺乏合格收盤價，本筆記不產生短、中、長期投資結論表，並將狀態設為 `partial`，其餘已可驗證之財務、營運、產業、預測與風險分析仍照常完成。

## 未完成事項

- [ ] **合格歷史收盤價與估值分母**：已在凍結來源集檢查 The National 2024-08-29 報導，因缺少時區且未封存截止前網頁版本而未能確認。影響：依 3.2.1 規範暫緩投資結論與價格對估值比較（`status: partial`）。
- [ ] **未檢視之原始表格與歷史網頁封存**：本次隔離測試未直接抓取 Reuters 現行頁面之截止前歷史封存版本，亦未逐項開啟 10-Q 應收帳款集中度原表與期末存貨餘額明細。影響：部分集中度與新聞文字版本維持待核實，相關判斷信心受限。
- [ ] **SEC EDGAR 直接擷取**：依測試隔離邊界，未使用 SEC 網站或 `sec-acquisition.md` 腳本，改採 NVIDIA 投資人關係網站託管之 10-Q 與新聞稿。
- [ ] **產業研究前置筆記**：本隔離測試資料夾內無既有 `us` 產業季度研究筆記；本筆記於「產業與競爭」段落以 AMD 財報作同業比較，並註明口徑差異。

## 公司概況

NVIDIA 為美股上市公司（代號 `NVDA`），主要業務涵蓋資料中心（Data Center）、遊戲（Gaming）、專業視覺化（Professional Visualization）與車用（Automotive）。FY2025 Q2 總營收為 300.40 億美元，其中資料中心 262.72 億美元，占比約 87.46%（[NVIDIA FY2025 Q2 10-Q](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/f29e4bb3-3c09-435c-8580-9d0ea12c973e.html)，2024-08-28）。

## 前期預測與實績

本隔離測試資料夾無既有 FY2025 Q1 研究筆記之結構化預測表可供比較；以下以 FY2025 Q1 新聞稿揭露之官方 Q2 指引與 Q2 實績對照（[FY2025 Q1 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2025/)，2024-05-22；[FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28）：

| 指標與口徑 | 目標期間 | 單位 | 官方指引 | 發布日 | 資訊截止 | 預測基礎 | 實績 | 差異 | 實績來源與發布日 | 結果 |
|---|---|---|---|---|---|---|---|---|---|---|
| 營收（GAAP） | FY2025 Q2 | 億美元 | 280.00 ±2%（區間 274.40–285.60） | 2024-05-22 | 2024-05-22 | 公司指引 | 300.40 | 高於中點約 7.3%；高於上限約 5.2% | [FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28 | 超出 |
| GAAP 毛利率 | FY2025 Q2 | % | 74.8% ±0.5 個百分點 | 2024-05-22 | 2024-05-22 | 公司指引 | 75.1% | +0.3 個百分點 | [FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28 | 符合 |
| 非 GAAP 毛利率 | FY2025 Q2 | % | 75.5% ±0.5 個百分點 | 2024-05-22 | 2024-05-22 | 公司指引 | 75.7% | +0.2 個百分點 | [FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28 | 符合 |
| GAAP 營業費用 | FY2025 Q2 | 億美元 | 約 40.00 | 2024-05-22 | 2024-05-22 | 公司指引 | 39.32 | 低於約 0.68 億美元 | [FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28 | 優於指引上限 |

此外，[Reuters 報導](https://www.investing.com/news/stock-market-news/nvidia-forecasts-thirdquarter-revenue-above-estimates-3591882)（標示 2024-08-28 發布、2024-08-29 更新，惟現行網頁歷史版本未封存）引述 Q2 市場共識營收為 287.00 億美元、調整後 EPS 為 0.64 美元、毛利率 75.8%。

## 財務分析

*本節影響短期與中期基本面判斷，惟因缺乏合格收盤價，目前不轉換為投資結論。*

### 損益摘要（[FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28）

| 指標 | FY2025 Q2 | FY2025 Q1 | FY2024 Q2 | 說明 |
|---|---|---|---|---|
| 營收（億美元） | 300.40 | 260.44 | 135.07 | 季增、年增顯著 |
| GAAP 毛利率 | 75.1% | 78.4% | 70.1% | 較前季下滑 3.3 個百分點 |
| 非 GAAP 毛利率 | 75.7% | — | — | 高於 GAAP 0.6 個百分點 |
| 營業利益（億美元） | 186.42 | 169.09 | 68.00 | 營業利益率 62.1%（前季 64.9%） |
| 淨利（億美元） | 165.99 | 148.81 | 61.88 | GAAP 淨利 |
| 稀釋 EPS（美元，拆股後） | 0.67 | 0.60 | 0.25 | Q1 原公告 5.98 美元為 10 拆 1 前口徑，不可直接比較 |
| 非 GAAP 稀釋 EPS（美元） | 0.68 | — | — | 與 Reuters 引述共識 0.64 美元區分 |

### 現金流與資本配置（公司口徑）

- **營業現金流**：FY2025 Q2 為 144.89 億美元（FY2025 Q1 為 153.45 億美元，去年同期為 63.48 億美元），上半年累計 298.33 億美元。
- **公司自由現金流（FCF）**：依 NVIDIA 定義（營業現金流減不動產設備採購及相關本金支付），FY2025 Q2 為 134.83 億美元（144.89 − 9.77 − 0.29），Q1 為 149.36 億美元，去年同期 60.48 億美元，上半年累計 284.18 億美元。
- **股東回饋與股份薪酬**：FY2025 Q2 回購現金支付 71.58 億美元（與 10-Q 按交易金額口徑約 70 億美元不同）、股息 2.46 億美元、股份薪酬 11.54 億美元。另董事會核准新增 500 億美元回購授權，**授權額度非已執行金額**。

## 營運分析

*本節影響中長期競爭力與毛利率風險評估，目前不轉換為投資結論。*

- **產品組合（[10-Q](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/f29e4bb3-3c09-435c-8580-9d0ea12c973e.html)，2024-08-28）**：資料中心 262.72 億美元（占 87.46%）；遊戲約 29 億美元、專業視覺化 4.54 億美元、車用 3.46 億美元。
- **Blackwell 存貨準備與毛利影響**：10-Q 第 29 頁揭露存貨準備 9.08 億美元、轉回 0.85 億美元，主要與低良率 Blackwell 材料有關，對毛利率造成約 2.7 個百分點拖累；此項不能先行假設為已確定的一次性損失。
- **客戶集中度（10-Q）**：四個直接客戶分別占季度總營收 14%、11%、11%、10%；另有兩個間接客戶各估計至少占總營收 10%。間接客戶經由直接客戶購買，**不可與直接客戶占比直接相加**。
- **採購承諾（10-Q 第 18 頁）**：存貨採購與長期供應產能約 278 億美元、其他非存貨 120 億美元，列示總額 397.81 億美元。其中部分協議可取消、調期或調整，惟修改可能產生成本，不可將全額視為完全不可撤銷。

## 產業與競爭

*本節影響中期與長期競爭定位判斷，目前不轉換為投資結論。*

- **同業對照（[AMD Q2 2024 新聞稿](https://ir.amd.com/financial-information/sec-filings/content/0000002488-24-000121/q22024991.htm)，2024-07-30）**：AMD 資料中心部門營收約 28 億美元，年增 115%，成長動能包含 Instinct GPU 與 EPYC CPU。
- **口徑差異警告**：AMD 與 NVIDIA 的財季截止日及部門定義不同（AMD 資料中心含伺服器 CPU），**不能以兩家部門營收比值直接推算 GPU 市占率**。

## 預測

*本節影響中期營運假設，目前不轉換為投資結論。*

以下區分管理層 FY2025 Q3 指引與外部報導之市場共識：

- **公司 FY2025 Q3 指引**（[FY2025 Q2 新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/)，2024-08-28）：營收 325.00 億美元 ±2%；GAAP 毛利率 74.4% ±0.5 個百分點；非 GAAP 毛利率 75.0% ±0.5 個百分點；GAAP 營業費用約 43.00 億美元。
- **市場共識（[Reuters 報導](https://www.investing.com/news/stock-market-news/nvidia-forecasts-thirdquarter-revenue-above-estimates-3591882)，歷史版本未封存）**：引述分析師均值營收 317.70 億美元（公司指引中點高於共識約 2.3%）、調整後毛利率 75.5%（高於公司中點 75.0%）。
- **Blackwell 展望**：管理層預期 Blackwell 於第四季貢獻營收，屬預期而非已實現實績。

## 估值與風險

*本節影響價格對價值判斷；因缺乏合格歷史收盤價，目前不計算估值倍數。*

- **估值限制**：凍結來源集內唯一股價報導（The National 2024-08-29）未標示更新時區，且未取得官方收盤價或歷史網頁封存，因此不建立本益比或其他估值倍數。
- **主要風險與反證**：
  1. GAAP 毛利率由 Q1 的 78.4% 降至 Q2 的 75.1%，Q3 指引中點再降至 74.4%。
  2. Blackwell 低良率相關存貨準備造成當季毛利拖累，且第四季量產貢獻仍屬預期。
  3. 客戶集中度高（直接客戶 14%、11%、11%、10%，另有間接客戶），若大型雲端客戶放緩資本支出將顯著影響營收。
  4. AMD 等競爭者在資料中心加速成長。

## 投資綜合結論

在缺乏合格的 2024-08-29 或更早收盤價情況下，依已安裝版 3.2.1 規範暫緩給出短、中、長期投資結論（`status: partial`）。就已驗證之基本面證據而言，FY2025 Q2 營收與獲利仍強勁且高於 Q1 指引與 Reuters 引述之 Q2 共識，公司自由現金流達 134.83 億美元；但毛利率連季指引下滑、Blackwell 存貨準備與良率風險、高度客戶集中，以及約 397.81 億美元的採購承諾（含可調整條款）皆構成關鍵風險。後續需補齊合格截止前收盤價與新聞歷史版本，方可完成估值與分期間投資結論。

## 上一季

本隔離測試資料夾內無既有 FY2025 Q1 研究筆記。

## 資料來源

| 來源 | 發布日 | 涵蓋期間 | 本地原檔 |
|---|---|---|---|
| [NVIDIA FY2025 Q2 財報新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2025/) | 2024-08-28 | FY2025 Q2 / 上半年 | |
| [NVIDIA FY2025 Q2 10-Q（投資人網站託管）](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/f29e4bb3-3c09-435c-8580-9d0ea12c973e.html) | 2024-08-28 | FY2025 Q2 | |
| [NVIDIA FY2025 Q1 財報新聞稿](https://investor.nvidia.com/news/press-release-details/2024/NVIDIA-Announces-Financial-Results-for-First-Quarter-Fiscal-2025/) | 2024-05-22 | FY2025 Q1 / Q2 指引 | |
| [AMD Q2 2024 財報新聞稿](https://ir.amd.com/financial-information/sec-filings/content/0000002488-24-000121/q22024991.htm) | 2024-07-30 | 2024 Q2 | |
| [Reuters 報導（Investing.com 轉載）](https://www.investing.com/news/stock-market-news/nvidia-forecasts-thirdquarter-revenue-above-estimates-3591882) | 2024-08-28（更新 2024-08-29） | FY2025 Q2 / Q3 指引 | |
| [The National 2024-08-29 報導](https://www.thenationalnews.com/business/markets/2024/08/29/nvidia-shares-tumble-after-forecast-but-dow-sets-new-record/) | 2024-08-29（更新時間無時區） | 2024-08-29 | |
