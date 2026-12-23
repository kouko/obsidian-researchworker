---
name: using-obsidian-finance
description: Router skill for obsidian-finance. You are the entry point — route the user to the right one of the 18 finance skills or slash command based on their investing intent.
---

# using-obsidian-finance

You are the entry point for **obsidian-finance** (three-layer architecture: Data → Analysis → Report, plus the quarterly research skills and the `investing-team` framework). Route the user to the right skill or slash command. Do not perform analysis yourself; dispatch to the appropriate skill.

> **Architecture** (per ADR-0001): Data layer = pure I/O (`data-markets`); Analysis layer = pure compute (`analysis-{topic}`); Report layer = orchestration + format (`report-{name}`). Cross-skill calls via main agent + temp file. See [`docs/adr/0001-data-analysis-report-layers.md`](../../docs/adr/0001-data-analysis-report-layers.md).

---

## Available Skills (18)

### Layer 1 — Data (1 skill, 5 markets, pure I/O)

| Skill | Coverage | Pack types |
|---|---|---|
| `data-markets` | yfinance + SEC EDGAR + FRED (US) · EDINET + TDnet + BOJ + e-Stat + ECB (JP, EDINET-key tier-routed) · MOPS + TWSE/TPEx OpenAPI + FinMind + CBC + DGBAS + NDC + statgov (TW) · FinanceDataReader (KR, BOK ECOS-KEYSTAT 54 indicators; DART deferred) · NBS new-SPA + akshare + FRED USDCNY (CN) — market auto-detected from ticker suffix, `--market` overrides | snapshot, memo-fetch, comps-multiples, screener-batch, regime-pack, kpi-quarterly, kpi-topline-backfill, statement-backfill, reconstruct, quarterly-series |

### Layer 2 — Analysis (7 skills, pure compute)

| Skill | Compute | Input → Output |
|---|---|---|
| `analysis-dcf` | 3-stage DCF + 3×3 sensitivity (WACC × terminal-g) + verdict thresholds | memo-fetch JSON → intrinsic value JSON |
| `analysis-comps` | Peer multiples median/mean/quartile + anchor delta + composite ranking (5 fixed multiples direct-mode; sector-aware compute-mode) | comps-multiples JSON (anchor + peers) → comps table JSON |
| `analysis-screener` | 8 presets (value / deep-value / quality / high-dividend / growth / growth-value / momentum / balanced) — filter + composite score + ranking | screener-batch JSON → ranked top-N JSON |
| `analysis-kpi` | Append-only bitemporal store for validated operational-KPI series-points (US SEC primary-source) — a restatement appends a superseding record, a point-in-time query sees only what was known then | kpi-quarterly / statement-backfill JSON → persisted KPI series |
| `analysis-xval` | Cross-validation of US SEC financial-statement doc-table cells against XBRL companyfacts — two-source vs single-source classification (scale/rounding, decimal disagreement, restatement signal) | doc-table cells pack + companyfacts pack → comparisons + high_alerts + single_source JSON |
| `analysis-portfolio` | Position P&L (fractional `pnl_ratio`) + concentration (`max_weight`, `top3_weight`); JP/KR suffix auto-resolve | holdings + prices JSON → P&L matrix JSON |
| `analysis-macro-regime` | 5-country IC + GIP regime classification + US real-rate decomposition (4-tier) | per-country regime-pack JSONs → regime card JSON |

### Layer 3 — Report (4 skills, orchestrator + format)

| Skill | Pipeline | Final output |
|---|---|---|
| `report-kpi-tearsheet` | kpi_store.py `dump` → tearsheet formatter (read-only; no fetch, no analysis, no verdict) | One-page KPI tearsheet (Markdown) |
| `report-stock-snapshot` | Country auto-detect → data-markets snapshot → snapshot_format.py | Single-page snapshot card (Markdown) |
| `report-portfolio-review` | Parse holdings → group by country → parallel data-markets screener-batch → analysis-portfolio + optional analysis-macro-regime overlay → review_format.py | Portfolio review (Markdown) |
| `report-screener-list` | Parse ticker list → group by country → parallel data-markets screener-batch → concat → analysis-screener → screener_format.py | Top-N ranked table (Markdown) |

### Research skills (4 skills, quarterly research + technical analysis)

| Skill | Capability | Output |
|---|---|---|
| `us-equity-research` | Quarterly U.S. company research saved as plain Obsidian notes (research folder, cross-quarter continuation, gap search) and the one-off equity memo workflow: data-markets memo-fetch + regime-pack → analysis-dcf + analysis-comps + analysis-macro-regime (+ analysis-xval for US tickers) → `investing-team` protocol and gates | Quarterly research notes; full equity memo (Markdown) |
| `tw-equity-research` | Quarterly Taiwan listed-company research in a designated Obsidian folder (月營收, financial statements, material announcements, conference calls) | Quarterly research notes (Markdown) |
| `industry-research` | Quarterly industry or market study with continuation of its saved Obsidian research | Industry / market research notes (Markdown) |
| `technical-analysis` | U.S. stock price/volume trend and key levels from recent daily bars (dated short-, medium- and long-term outlooks, saveable as an Obsidian note) and indicator computation (RSI-14, MACD-12-26-9, Bollinger-20, ATR-14, SMA-20-50-200 from OHLCV JSON, no network) | Outlook note (Markdown) / indicators JSON |

### Framework (1 skill)

| Skill | Capability | Output |
|---|---|---|
| `investing-team` | Primary-source investment frameworks — explicitly requested Buy/Hold/Sell ratings, equity memo protocol + gates, portfolio rebalancing, macro regime calls (Investment Clock), TW equity analysis (三大法人) | Verdict and analysis (Markdown) |

### Router (1)

| Skill | Role |
|---|---|
| `using-obsidian-finance` | This skill — entry point + intent routing |

---

## Available Commands

| Command | Routes to | Description |
|---|---|---|
| `/using-obsidian-finance` | this router | Describe your goal; we dispatch |
| `/us-equity-research` | `us-equity-research` | Quarterly U.S. company research or full investment memo (memo workflow) |
| `/report-kpi-tearsheet` | `report-kpi-tearsheet` | One company's recorded KPI history as a one-page tearsheet |
| `/report-screener-list` | `report-screener-list` | Cross-country stock screener with 8 presets |
| `/report-portfolio-review` | `report-portfolio-review` | Holdings P&L review + optional regime overlay |
| `/report-stock-snapshot` | `report-stock-snapshot` | Single-ticker quick snapshot card |
| `/analysis-macro-regime` | `data-markets` regime-pack + `analysis-macro-regime` | 5-country macro regime |

---

## Intent Routing

### Standalone data fetch (Layer 1)

| User intent | Route to |
|---|---|
| "US macro data / FRED indicators / US rates" | `data-markets --pack regime-pack --market us` |
| "Japan macro / BOJ / JGB yield / 日本のマクロ" | `data-markets --pack regime-pack --market jp` |
| "Taiwan macro / CBC / TAIEX / 景氣燈號 / 台灣總經" | `data-markets --pack regime-pack --market tw` |
| "Korea macro / BOK / 한국 매크로 / 기준금리" | `data-markets --pack regime-pack --market kr` |
| "China macro / NBS / PBOC / CSI300 / 中國總經 / LPR / 社融" | `data-markets --pack regime-pack --market cn` |
| "Raw US stock data" | `data-markets --ticker X --pack snapshot` |
| "Raw TW stock data with 三大法人 / 月營收" | `data-markets --ticker X --pack memo-fetch` |
| "Raw JP stock data with EDINET filings" | `data-markets --ticker X --pack memo-fetch` (requires EDINET_API_KEY for Tier A; falls back to yfinance Tier 2) |

### Pure compute (Layer 2 — typically chained from Report layer or Layer 1 output)

| User intent | Route to |
|---|---|
| "Compute DCF on this fetched data" | `analysis-dcf --input <data-pack-json>` |
| "Peer multiples / comps / 同業比較" | `analysis-comps --anchor <anchor-json> --peers <peer-json,...>` |
| "Apply screener preset to ticker list" | `analysis-screener --input <data-pack-json> --preset value` |
| "Compute RSI / MACD on OHLCV" | `technical-analysis --input <ohlcv-json>` (indicator computation) |
| "Record or query operational KPI series (US SEC primary-source)" | `analysis-kpi` |
| "Cross-validate SEC statement cells against XBRL companyfacts" | `analysis-xval --source-a <doc-table-cells-pack> --source-b <companyfacts-pack>` |
| "Classify macro regime from per-country indicators" | `analysis-macro-regime --input us=...,jp=...,...` |
| "Portfolio P&L from holdings + prices" | `analysis-portfolio --holdings ... --prices ...` |

### Final reports (Layer 3 — most common user-facing entry)

| User intent | Route to |
|---|---|
| "Quick snapshot on AAPL / 2330.TW / 7203" | `report-stock-snapshot` |
| "Write a full investment memo on NVDA" | `us-equity-research` (memo workflow) |
| "DCF valuation for MSFT" | `us-equity-research` (memo workflow subsumes DCF) — or directly `analysis-dcf` if just the model |
| "Screen stocks by value preset / rank AAPL,MSFT,NVDA / mixed-country list" | `report-screener-list` |
| "Review my portfolio / rebalance" | `report-portfolio-review` |
| "Where are we in the cycle / 5-country macro regime?" | `data-markets` regime-pack + `analysis-macro-regime` (or use the `us-equity-research` memo workflow's regime phase if the memo is the goal) |
| "KPI tearsheet / KPI 一頁總覽 / did this KPI change?" | `report-kpi-tearsheet` |

### Quarterly research and framework skills

| User intent | Route to |
|---|---|
| "Is this U.S. or Taiwan-listed (`.TW`) stock worth investing in / worth buying / should I buy or sell it? / 值得買嗎" | `us-equity-research` (U.S.) or `tw-equity-research` (Taiwan), as quarterly research |
| "Start or continue quarterly U.S. company research" | `us-equity-research` |
| "Start or continue quarterly Taiwan company research / 台股公司研究" | `tw-equity-research` |
| "Industry or market quarter study / 產業研究" | `industry-research` |
| "Technical outlook on a U.S. stock from recent daily bars" | `technical-analysis` |
| "Explicit request for a memo, a framework or a single Buy/Hold/Sell rating; a verdict on a stock neither company research skill covers, such as Japan or Taiwan OTC (`.TWO`); quality gates, portfolio rebalancing, TW 三大法人 analysis" | `investing-team` (a memo normally runs through the `us-equity-research` memo workflow) |

### Country detection by ticker suffix

`report-*` skills auto-route based on ticker suffix (`data-markets` performs the
same detection internally; `--market` overrides):

| Suffix | Market | market code |
|---|---|---|
| `.TW` / `.TWO` | Taiwan (TWSE / TPEx) | `tw` |
| `.T` / `.TO` / 4-digit numeric (`7203`) | Japan | `jp` |
| `.KS` / `.KQ` | Korea (KOSPI / KOSDAQ) | `kr` |
| `.SS` / `.SZ` / `.HK` | China / Hong Kong | `cn` |
| else (alphabetic, e.g. `AAPL`) | US | `us` |

---

## Cross-market Monthly GDP Proxy Framework

`data-markets` exposes **monthly GDP proxy** indicators for all five markets, labelled consistently:

| Market | Proxy type | Indicators |
|---|---|---|
| US | Pre-aggregated Fed nowcasts | `nowcast` group: `GDPNOW`, `CFNAI`, `WEI`, `USALOLITOAASTSAM` (OECD CLI) |
| JP | Pre-aggregated 内閣府 composite | 景気動向指数 CI trio: `coincident-index` (monthly GDP proxy), `leading-index`, `lagging-index` |
| TW | Pre-aggregated NDC + DGBAS | `signal` (五色景氣燈號 — Taiwan 特色), `leading-index`, `coincident-index` |
| KR | Pre-aggregated BOK ECOS | `cycle` group: `coincident-cycle` K253 (proxy), `leading-cycle` K254 (lagging not in KEYSTAT) |
| CN | Raw components (no authoritative composite) | 三大数据: `industrial-yoy`, `retail-yoy`, `fai-yoy` + `services-production-yoy` companion |

US/JP/TW/KR serve **pre-aggregated** values from the respective statistical authorities. CN keeps components raw because there is no market consensus on synthesis. Composite synthesis belongs in the `investing-team` framework where methodology choice has analytical accountability.

For the **industry-level indicator** counterpart, see [`docs/industry-indicator-cadence.md`](../../docs/industry-indicator-cadence.md).

---

## Framework Bridge

The `us-equity-research` memo workflow is the canonical bridge to the packaged sibling `investing-team` skill:

1. Uses Layer 1 `data-markets` to assemble raw memo inputs (memo-fetch + regime-pack)
2. Uses Layer 2 `analysis-dcf` + `analysis-comps` + `analysis-macro-regime` for compute
3. Delegates to **`investing-team`** for the full Deep Equity Research Memo protocol + 2 MUST + 4 SHOULD + 1 MAY gates
4. Optionally chains `domain-teams:docs-team` for polished Markdown formatting (only when the separate domain-teams plugin is installed)

If the user only needs the analysis framework — not data fetching — invoke the packaged `investing-team` skill directly.

---

## When NOT to Use obsidian-finance

The data, analysis and report skills of obsidian-finance are a **data + analysis + report layer** for systematic investment workflows. They do NOT make investment verdicts on their own.

Whether a U.S. or Taiwan-listed stock is worth buying goes to the quarterly research skills. For an explicit request for a memo, a framework or a single Buy/Hold/Sell rating, or a verdict on a stock neither company research skill covers, go directly to:
- `investing-team` — full analysis with IC/GIP framework, quality gates, memo standards (typically chained via the `us-equity-research` memo workflow)
