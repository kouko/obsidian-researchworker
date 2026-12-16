# Finance reading-depth acceptance evidence

## Follow-up on 2026-12-16, at 4f6d64352647fb5d370568895c8f19398cd78c17
Created another clean worktree at /private/tmp/finance-acceptance-final (detached HEAD 4f6d643).
Executed JSON assertions on both finance manifests, package.json and the marketplace finance entry: PASS, all four 1.1.1. Asserted docs/migration.md retains “Finance 1.0.0 renames”: PASS.
Created /private/tmp/finance-acceptance-diagram.md with flowchart LR: company explanation (公司說法：席位增加，尚未驗證) points to reported 20% revenue growth; hypothesis (假設：價格上升，缺少價格資料) has a dashed alternative-explanation edge. Caption denies verified causation.
Ran XDG_CACHE_HOME=/private/tmp/finance-report-check-cache bash obsidian/skills/obsidian-mermaid-visualizer/scripts/validate.sh /private/tmp/finance-acceptance-diagram.md from the clean copy.
Captured output: PASS block 1 (line 2); engine: pele 1.13.0 (Obsidian 1.15.1 bundle). Exit 0. This proves engine acceptance, not causal validity or installed-host behavior.
Scope correction: Acceptance 2 asks for purpose-specific requirements, not eight full production reports. Acceptance 4 asks for reachable shipped instructions, not an installed-host run. The previously recorded limitations remain historical observations; metadata and rendering limitations are resolved above. All four acceptance rows now works for the stated guidance and bounded exercise scope; host/new-session and all-role production-output limitations remain explicit in the report.

Tried on 2026-12-16, in a clean copy of the project at 4f6d64352647fb5d370568895c8f19398cd78c17.

Setup: git worktree add /private/tmp/finance-acceptance-1216 HEAD succeeded after sandbox escalation. Read root README and finance README. Followed the documented local package structure; loaded all four SKILL.md entries and their package-relative report-writing reference. No host installation or new host session was exercised. No credentials, private vault or live acquisition used.

Focused command: python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py -q -p no:cacheprovider
Result: 39 passed in 0.19s. Includes four independently resolved entry links. This is not the full package suite. Finalize-review will run the unchanged package command python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider and block acceptance on failure. Parent reported a prior successful full run; that is not independent evidence from this witness.

## Independent bounded authoring exercise
Fictional supplied source F1, published 2026-10-20: Quill sells annual workflow subscriptions to small businesses. Q3 2025 revenue USD100m, Q3 2026 USD120m. Management attributes growth to seats; no seat count, prices, cash or balance sheet supplied.
Applied the shipped common standard to this input, producing:

| Verified subject | Evidence |
|---|---|
| Quill; annual workflow subscriptions for small businesses | F1 |
| Revenue arises from subscriptions | F1 |

Question: does growth demonstrate stronger customer adoption?
| Metric | Q3 2025 | Q3 2026 | Comparison/calculation | Source |
|---|---:|---:|---|---|
| Revenue, USD m, quarterly flow | 100 | 120 | (120/100-1)=20% YoY | F1, published 2026-10-20 |

Revenue rose, but annual billing and revenue recognition need not track current seat additions. Management's seat explanation is attributed, not verified. Price changes or timing could also explain growth; seat and pricing evidence would distinguish them. No cash-quality, valuation or investment conclusion is supported.

Diagram candidate: management-reported seat growth --> revenue. Challenge: the source supplies no measured seats, so an unlabeled causal arrow fails. Accepted wording: “Management explanation, unverified: seat additions may contribute to revenue growth (F1).” A future seat disclosure is a proposed test, not a historical fact. No rendering claimed.

Missing-context variant: remove F1's business description. Output must retain measured revenue findings as partial and explicitly withhold independent completeness; cannot invent customers or search other folders. Technical variant: missing eligible bars means insufficient data before external perspective lookup; the profile requirement cannot waive acquisition order. Navigation variant: an index listing the revenue note needs a useful description, not an eight-role study.

## Role walkthrough
Financial: the exercise withholds cash reconciliation and earnings-quality conclusions because inputs are missing.
Operating: subscription model and seat/pricing alternatives explain the mechanism.
Competition: no peers or market boundary supplied; relative-position conclusion withheld.
Forecast: 20% historical growth is not automatically a forecast; scenario drivers remain missing.
Valuation/risk: no cash or discount assumptions; value withheld.
Technical: business identity alone supplies no price/volume outlook; data-first retained.
Synthesis: carries revenue evidence and the unresolved adoption question itself; cannot turn missing role evidence into conviction.
Industry: no market definition or participants; standalone industry completion withheld.
These are bounded witness exercises, not independent production reports for every role.

## 1. 美股公司、台股公司、產業與獨立技術研究的已交付指引一致涵蓋獨立閱讀要求；讀者無須先讀其他報告，亦能理解研究對象、本篇必要背景及結論依據。
Evidence: loaded shared guide and four entries; purpose matrix and boundary rules actively applied in the bounded walkthrough above.

## 2. 財務、營運、公司產業與競爭、預測、估值與風險、技術、綜合判斷及獨立產業研究各有符合用途的介紹、背景及分析深度要求；導覽總覽與證據附件可維持其用途，不被要求重作完整分析。
Evidence: loaded shared guide and four entries; purpose matrix and boundary rules actively applied in the bounded walkthrough above.

## 3. 實際閱讀樣本中，數值比較與計算優先以標明期間、單位、比較基準及來源的表格呈現；正文交代背景、推論、不同解釋與限制。關係或情境圖能區分有依據的關係、公司說法及待驗證假設。
Evidence: bounded numerical output and rival-causality challenge above. Arithmetic independently recomputed: 120/100 - 1 = 0.20.

## 4. 從交付的技能入口可找到並採用共同要求及分類對照；既有資料取得、歷史截止日、來源保存與研究接續規則仍適用，使用者既有筆記與設定不被改寫。
Evidence: loaded shared guide and four entries; purpose matrix and boundary rules actively applied in the bounded walkthrough above.

## 5. UI flow: Company report, unfamiliar reader
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 6. UI flow: Industry or technical report
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 7. UI flow: Synthesis
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 8. UI flow: Numerical comparison
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 9. UI flow: Relationship or scenario
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 10. UI flow: Missing evidence / partial analysis
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 11. UI flow: Navigation / evidence attachment
Evidence: bounded walkthrough above. Only synthetic authoring/assessment exercised; no host-generated saved production report claimed.

## 12. UI flow: Existing user notes
Evidence: bounded walkthrough above. No vault or settings were opened or mutated.

Limitations: source guidance, package-relative loading and focused tests verified. Host installation, autonomous fresh-session adherence, actual saved reports for all eight roles, and live acquisition remain unverified. Existing demonstration samples were not counted as independent results. Version parity not independently executed in this run.

## Publication-format recovery

Finalization rejected eight UI-flow table rows numbered 5–12 as nonexistent intent Acceptance IDs. A scoped search of changed Markdown, evidence and the guide found those eight numbered table instances in the acceptance report. They now reside in a separate table labeled A–H; Acceptance rows 1–4, witness results, verdicts and tested commit remain unchanged. This is a report-format correction, not a new acceptance execution or functional change.

