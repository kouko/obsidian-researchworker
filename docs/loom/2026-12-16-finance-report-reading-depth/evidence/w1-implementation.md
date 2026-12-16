# W1 implementation evidence

Scope: shared reading reference and four skill entries. No executable product
logic, templates, acquisition behavior or private vault content changed.

## Test-first observations

- RED: `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py -q -p no:cacheprovider` — 4 failed, 35 passed. Each new entry-resolution case failed because no common-reference link existed.
- GREEN: same command — 39 passed in 0.16s after integration.
- New coverage: four packaged entry links must each resolve to an existing reference; the test does not score prose quality or pin policy sentences.
- Net test lines: 10 added. Existing role-heading and metadata cases retained.

The following samples are authored demonstrations from synthetic supplied
fixtures, not independent acceptance evidence or installed-host runs. All
entities and amounts are fictional; no investment recommendation is implied.

## Financial sample — synthetic

### 公司簡介

| 項目 | 合成資料 F1 |
|---|---|
| 公司 | 晨光零件，供應工業替換零件 |
| 客戶與收入 | 工廠按交貨量採購，認列產品收入 |

### 獲利改善是否轉成現金？

合成資料 F1 為同口徑季度報表，於研究截止日前提供；金額單位均為百萬元。

| 指標 | 前季 | 本季 | 差額 | 來源 |
|---|---:|---:|---:|---|
| 營收 | 100 | 120 | +20 | F1 |
| 淨利 | 10 | 14 | +4 | F1 |
| 營業現金流 | 12 | 8 | −4 | F1 |
| 期末應收 | 20 | 32 | +12 | F1 |

應收是已認列但尚未收回的款項。獲利與現金方向不同，因此不能只憑淨利改善判定成長品質提高。期末應收增加提供出貨或收款時點的線索，但沒有完整現金調節，不能將現金流差額全部歸於應收。不同解釋包括季末集中交貨與收款變慢；後續帳齡及實際收款才能區分。結論保留部分完成，並等待 F1 缺少的現金調節與帳齡資料。

## Standalone industry sample — synthetic

### 市場簡介

| 項目 | 合成資料 I1 |
|---|---|
| 範圍 | 北區商用電池替換市場；排除新車裝機 |
| 參與者與交易 | 製造商、維修通路及車隊；統計通路交付量 |

### 交付增加是否代表終端使用增加？

I1 為截止日前提供、同一定義且完整覆蓋的季度通路調查；單位為千組。

| 指標 | 前季 | 本季 | 差額 | 來源 |
|---|---:|---:|---:|---|
| 通路交付 | 40 | 50 | +10 | I1 |
| 終端安裝 | 38 | 39 | +1 | I1 |

通路交付與終端安裝觀察不同環節。兩者分歧使備貨成為合理的待驗證解釋，仍不能直接視為囤貨，因為調查沒有期初庫存及退貨資料。以下虛線只表示分析假設。

```mermaid
flowchart TB
    A["通路交付增加"] -.->|"若未同步完成安裝"| B["備貨增加假設"]
    B -.->|"需要庫存資料確認"| C["需求持續性待查"]
```

應取得同口徑庫存、退貨與後續安裝資料；目前只能確認通路與使用的成長不同步。

## Forecast sample — synthetic

### 公司簡介

| 項目 | 合成資料 P1 |
|---|---|
| 公司 | 海川訂閱軟體 |
| 客戶與收入 | 企業訂戶按付費帳戶數支付月費 |

### 哪個假設決定下季收入？

P1 是截止日前提供的研究者假設表，並非管理層指引或已發生實績。模型假設帳戶與月費在整季維持不變；金額為合成貨幣單位。

| 情境 | 帳戶數 | 月費 | 月數 | 收入算式與結果 | 來源 |
|---|---:|---:|---:|---|---|
| 基準 | 100 | 10 | 3 | 100 × 10 × 3＝3,000 | P1 |
| 帳戶流失 | 90 | 10 | 3 | 90 × 10 × 3＝2,700 | P1 |

付費帳戶是收入驅動因素；流失會降低可收費數量，但也可能被新增帳戶或價格變動抵銷。此表只改變帳戶數，是敏感度檢查，不是完整悲觀情境，也沒有支持機率。新訂戶、期中流失與價格折扣未納入，因此不能把表內結果當精確預測。下一步應查續約與新增帳戶資料，再評估這些因素能否共同形成完整情境；未保存事前預測，亦不計預測誤差。

## Self-review and limitations

- Checked all changed paragraphs for dropped sentences, altered quantities/names, changed obligation polarity and broken relative references.
- Existing role headings and metadata remain unchanged; new context belongs in the existing opening or subsections.
- Technical context is read only after data prerequisites, and does not expand permitted input or lookup scope.
- These examples demonstrate the reading shape on supplied fictional material; they establish neither real-company analytical sufficiency nor fresh installed-session behavior.
