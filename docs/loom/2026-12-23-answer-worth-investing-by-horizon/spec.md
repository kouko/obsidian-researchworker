# Answer "is it worth investing in" by horizon — spec
intent: 2026-12-23-answer-worth-investing-by-horizon@311561e
confirmed-behavior: 2026-12-23 @5d6db8f
pre-build-review: not-required — wording of two research skills and their shared note form; no saved file is rewritten, no path, property or script changes, and older notes stay readable

## Requirements

REQ-1 — One fixed main question
  WHEN the user asks for a U.S. or Taiwan company quarter without limiting it to particular questions or topics, the finance plugin shall open the note's conclusion with the main question "at the cutoff price and evidence, is this stock worth investing in?", stating the closing price used and its date → Acceptance #1

REQ-2 — Three horizons
  WHEN the main question is answered, the note shall answer it separately for the short term (0–3 months: are near-term events and price behaviour favourable for buying now?), medium term (3–12 months: can the next year's earnings support the current price?) and long term (1–5 years: do competitiveness and long-term value justify the current price?), or for the periods the user names instead → Acceptance #2

REQ-3 — One conclusion per horizon
  The note shall give each horizon exactly one conclusion — worth it, conditional or not worth it — with high, medium or low confidence, its main reason and what would change it; IF evidence is missing, THEN the note shall still give the conclusion, state the assumption and range used and lower the confidence, and shall withhold conclusions only when no share price or no usable official financial statement can be found → Acceptance #3

REQ-4 — Conclusions come first
  WHEN the user opens a finished note, the note shall show at the top the main question, a one-sentence summary and one table row per horizon, and shall give no merged buy, hold or sell rating → Acceptance #4

REQ-5 — Each analysis says what it means for the conclusions
  WHERE a financial, operating, industry, forecast, valuation or technical section is present in such a note, that section shall state which horizon's conclusion it affects and how, or that it affects none → Acceptance #5

REQ-6 — Change since the last judgment
  WHEN an earlier saved quarter holds an investment judgment, the new note shall state for each horizon whether that judgment changed and why; IF none does, THEN the note shall state that this is the first judgment → Acceptance #6

REQ-7 — Personal suitability is separate
  WHILE the user has not given holdings, investment period and risk tolerance, the plugin shall not judge whether the stock suits the user; WHEN the user gives them, it shall answer that separately and leave the stock's conclusions unchanged → Acceptance #7

REQ-8 — Limited questions stay limited
  WHEN the user limits the request to a single question or named topics, the note shall answer only those and state that it is not a full investment judgment → Acceptance #8

REQ-9 — Existing notes stay as they are
  WHEN a new quarter continues from notes saved before this change, the plugin shall leave those notes unmodified and shall read their judgments as written → Acceptance #9

## Design decision

Do: put the rule once in the shared note convention
`obsidian-finance/references/research-notes.md`, scoped to company notes, and have
both company skills follow it. Do not add a script, a property, a validator or a
new reference file.

- **One owner.** The main question, horizons, the three conclusions, confidence, the
  table and the comparison live in the shared convention. The U.S. synthesis form
  drops its separate `Investment recommendation` row and its own window definition in
  favour of that rule; it keeps the evidence and trigger checks. Taiwan's framework
  gains only a pointer. agent-decided: two copies would drift.
- **Meaning of the three conclusions.** Worth it: the evidence supports buying at the
  stated price. Conditional: it does so only once a named, observable condition is
  met, such as a price level or an event. Not worth it: the evidence does not support
  buying at that price; it is not an instruction to sell. "Conditional" always names
  its condition in the cell, so it cannot become a way of not answering.
- **Missing evidence lowers confidence.** user-decided on 2026-12-23, replacing an
  earlier "insufficient evidence" conclusion. A detail such as shipment units stays an
  open item only. A material unknown, such as long-term demand, is bridged with a
  stated assumption and range, low confidence, and what happens if it is wrong. A
  missing market estimate or transcript is replaced by another source or the
  researcher's own forecast, labelled as such. Low confidence still needs a judgment
  and a reason. No estimate is presented as fact and no source value is invented.
- **When conclusions are withheld.** Only when no share price can be found, or no
  usable official financial statement exists by the cutoff. The note says which, and
  the other analyses are still completed. user-decided on 2026-12-23. An earlier
  period's official statement counts as usable: agent-decided.
- **Rules that withhold conclusions today.** The skills say in many places to defer,
  leave pending or mark undetermined. Each one that can stop a horizon conclusion
  changes to the rule above. Rules that keep a single figure, comparison or source
  check open stay, because they protect accuracy without blocking the answer.
  agent-decided.
- **Price.** The last completed close on or before the cutoff. agent-decided.
- **Status.** A full company note is `complete` once every horizon has a conclusion
  and nothing else the user asked for is unanswered; other gaps are open items.
  user-decided on 2026-12-23. Taiwan's data gate therefore stops deciding `status`;
  its gaps become open items and lower confidence. Industry notes keep today's rule.
- **Comparison.** Uses the most recent earlier quarter that holds a judgment, named
  in the note, because a limited quarter can lie between. A judgment in older wording
  is quoted as written, not mapped to the three conclusions. Different periods are
  named. agent-decided.
- **Limited request.** Covers one question and also a request naming only some
  sections, since both leave the main question unanswered. agent-decided.
- **Personal suitability.** Answered in the conversation and not saved, because
  holdings are private and the vault may sync; saved only when the user asks.
  user-decided on 2026-12-23.
- **Industry notes** keep their current conclusion form, per the intent.
- **Version.** Minor bump of `obsidian-finance` to 3.2.0, per AGENTS.md rule 6.

One-way doors: none. No existing data is rewritten and the text can be reverted.

## Alternatives considered

- A single rating with a horizon note — rejected: hides disagreement between horizons,
  which the user declined.
- Buy, hold and sell words — rejected: hold and sell depend on whether the reader owns
  the stock, which the note does not know.
- An "insufficient evidence" conclusion — rejected by the user: small gaps had left
  finished research without a usable answer.
- A `judgment` property for machine comparison — rejected: the next quarter reads the
  visible table, and the convention avoids machine-only fields.
- Writing the rule into each company skill — rejected: duplicates it and lets U.S. and
  Taiwan drift again.
- Fixing only the question and the table — rejected: leaves Acceptance 5 and 6 unmet.

## Current state evidence

- Forward: `obsidian-finance/references/research-notes.md` "Note form" — Conclusion holds `<the research question, then a short judgment for each horizon or market question>`, so the agent words the question.
- Reverse: `obsidian-finance/skills/us-equity-research/references/synthesis.md` "Conditional horizons" defines windows, outlook and recommendation for the U.S. only; `obsidian-finance/skills/tw-equity-research/SKILL.md` "整理當季變動與預測" lets the question and evidence decide the analyses; `obsidian-finance/skills/industry-research/SKILL.md` also uses the shared form.
- Error: `synthesis.md` "Conditional horizons" says to defer the decision when evidence is missing; `valuation-and-risk.md`, `research-method.md` and the Taiwan `SKILL.md` leave affected conclusions pending; the convention's "Status" then sets `partial`.
- Data: Markdown note with properties `title`, `type`, `ticker`, `quarter`, `as_of`, `status`, `updated`; the judgment is visible text only.
- Boundary: `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md` and `obsidian-finance/skills/investing-team/` keep their Buy/Hold/Sell verdict; industry conclusions and saved notes are untouched.

## UI flows

Top of a finished company note (Chinese example; figures illustrative):

```text
## 結論
主問題：以 2025-12-03 收盤價 179.59 美元和當時的資料，NVIDIA 值得投資嗎？
生意很強，但現在的價格沒有明顯便宜。

| 期間         | 結論                    | 信心 | 主要理由                           | 什麼情況會改變結論     |
| 短期（至 …） | 不值得                  | 中   | 股價震盪偏弱                       | 放量站回 50 日均線     |
| 中期（至 …） | 有條件：約 154 美元以下 | 高   | 獲利成長，但股價不便宜             | 訂單能見度上修或下修   |
| 長期（至 …） | 有條件：約 123 美元以下 | 低   | 競爭力強，但 2027 年以後需求靠假設 | 出現具約束力的長期訂單 |

與上一季（2026Q2）相比：短期由「有條件」改為「不值得」，因為 …；中期不變，因為 …；長期不變，因為 …。
```

| Case | What the user does | What they see |
| --- | --- | --- |
| Full request | asks to research a U.S. or Taiwan company quarter | the note opens as above; each analysis section says which horizon it affects, or none; the note is marked complete |
| First judgment | asks for a company with no earlier judgment | the comparison line says this is the first judgment |
| Earlier judgment in older wording | asks for the next quarter | the comparison quotes the earlier judgment as written; the older note is unchanged |
| Own periods | asks with other periods, such as 1 year and 3 years | one row per period named; when they differ from the earlier quarter, the comparison says so |
| Small detail missing | asks for a quarter where, for example, shipment units are undisclosed | every row has a conclusion; the detail is only an open item |
| Important evidence missing | asks for a quarter where, for example, long-term demand is unproven | the row still has a conclusion, with low confidence; the assumption, its range and what happens if it is wrong are stated |
| Estimate or transcript missing | asks for a quarter where market estimates or the call transcript cannot be found | another source or the researcher's own forecast is used and labelled; every row has a conclusion |
| No price or no official financial statement | asks for a quarter where either cannot be found at all | the conclusion says which is missing and where it was searched, and gives no horizon conclusions; the other analyses are there; the note is marked partial, and asking again once it is available completes it |
| In progress | opens the note during research | the main question is there with the "Update in progress" item; the summary and table are filled in last |
| Limited request | asks one question, or names only some topics | the conclusion states and answers that question, says it is not a full investment judgment, and shows no horizon table |
| Personal suitability | gives holdings, investment period and risk tolerance | a separate answer in the conversation; the note's conclusions do not change and the personal details are not saved unless asked |
| Personal details incomplete | asks "is it right for me?" without them | the reply names what is missing and gives the stock's conclusions only |
