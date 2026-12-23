# Worked finance-writing examples

These teaching examples address the prose-only calculations observed in the
finance reading-depth dogfood. All companies, documents, dates and amounts
below are **fabricated training data**, not real sources or investment evidence.
Use the reasoning and presentation choices, not these facts or chapter order.
Select only examples relevant to the report's purpose. Existing source,
cutoff, acquisition and save rules still govern actual research.

## Self-contained fictional evidence packet

Assume an illustrative information cutoff of 2026-04-30. All amounts are
USD millions; quarters are calendar quarters. No other evidence is supplied.

| Fictional source | Date | Supplied observations |
|---|---|---|
| F1, Lumen workflow service quarterly statement | 2026-04-20 | Sells subscriptions to small businesses; recognizes service revenue over the subscription period. Q1 2025 revenue 100, gross profit 80, operating expenses 50; Q1 2026 revenue 120, gross profit 90, operating expenses 58. Quarter-end receivables 20 and 32 respectively. |
| F2, Lumen management commentary | 2026-04-20 | Attributes growth to customer adoption; says deployment partners shorten setup. No customer counts, prices, renewal cohorts or partner comparison are supplied. |
| F3, fictional operational record | 2026-04-21 | Customer contract precedes setup and service activation. Support is provided during service. No measured setup times or customer retention data are supplied. |

## Numbers: replace the recital with comparable evidence

Weak version: “Revenue rose from 100 to 120, profit from 80 to 90, and
expenses from 50 to 58. Growth is strong, so adoption is improving.”
This hides the comparison basis and treats a management explanation as proof.

Better version: “Revenue expanded, but operating profit barely increased;
the statements alone do not identify how much growth came from adoption.”

| Quarterly result, USD m unless stated | Q1 2025 | Q1 2026 | Recalculation | Evidence |
|---|---:|---:|---|---|
| Revenue | 100 | 120 | (120 − 100) / 100 = 20% YoY | F1 |
| Gross profit | 80 | 90 | 90 − 80 = +10 | F1 |
| Gross margin | 80 / 100 = 80% | 90 / 120 = 75% | 75% − 80% = −5 percentage points | F1, calculated |
| Operating expenses | 50 | 58 | 58 − 50 = +8 | F1 |
| Operating profit | 80 − 50 = 30 | 90 − 58 = 32 | 32 − 30 = +2 | F1, calculated |
| Closing receivables | 20 | 32 | (32 − 20) / 20 = 60% YoY | F1; balances, not quarter flows |

The raw results do not replace the derived reconciliation below. Hold the
base-quarter gross margin constant to distinguish revenue and margin effects.

| Q1 2026 versus Q1 2025 profit bridge, USD m | Formula | Effect | Basis |
|---|---|---:|---|
| Revenue effect | (120 − 100) × (80 / 100) | +16 | F1, calculated; includes price, volume and mix |
| Gross-margin effect | 90 − 120 × (80 / 100) | −6 | F1, calculated; not a product-cost attribution |
| Expense effect | −(58 − 50) | −8 | F1, calculated |
| Operating-profit change | 16 − 6 − 8 = 32 − 30 | +2 | Reconciles to F1 |

For this precise numerical comparison, retain the tables. A flowchart of the
amounts would add no information. A numerical chart could help if a longer
time series were supplied; do not invent observations to draw one.

## Standalone background and a developed argument

Research question: does Lumen's revenue growth establish stronger adoption?

| Subject introduction | Supported context | Evidence |
|---|---|---|
| Business and customers | Workflow subscriptions for small businesses | F1 |
| How revenue arises | Service revenue recognized over the subscription period | F1 |
| Delivery | Contract, setup and activation precede ongoing support | F3 |

**Revenue growth is established; stronger adoption is not yet established.**
Customers pay for a service delivered over time, so recognized revenue can
reflect earlier contracts as well as current activity. Management attributes
growth to adoption, but the supplied statement does not separate additional
customers, higher prices, expanded usage or contract timing (F1–F2).

The profit bridge shows why that distinction matters: increased sales did
not translate proportionately into operating profit. Lower gross margin
could reflect support costs, customer mix or discounts; none is measured
here. It would be incorrect to label the entire margin effect a support-cost
increase. Receivables also grew faster than revenue, which weakens confidence
that sales growth has already become cash. Billing timing is a competing
explanation; without cash receipts or receivables aging, this is a warning,
not proof of poor collection (F1).

Customer counts and renewal cohorts, separated from price changes, would
help distinguish sustained adoption from pricing or timing. Improving
collections would reduce the cash-conversion concern; rising overdue
balances would strengthen it. These are future verification conditions,
not additional facts. Keep the adoption finding partial; missing evidence does
not support it. In a full company note, still give each horizon conclusion that
depends on adoption, with low confidence and the assumption and range stated.

## Mermaid: explain a mechanism without asserting unsupported causation

Use a diagram when the distinction between delivery steps, a company claim
and a possible consequence is easier to follow visually. This diagram uses
only the fictional packet above; edge labels carry the evidence status.

```mermaid
flowchart TD
    A["Customer contract"] -->|"Observed sequence F3"| B["Setup"]
    B -->|"Observed sequence F3"| C["Service activation"]
    C -->|"Recognition policy F1"| D["Revenue over service period"]
    P["Deployment partners"] -.->|"Company claim F2: shorten setup"| B
    B -.->|"Hypothesis: shorter setup may improve retention"| R["Renewals"]
```

F3 establishes the sequence, not the size of its financial effects. F2 is
management's explanation, not a measured partner effect. The renewal path
is an analyst hypothesis without retention evidence. Do not replace those
labels with an unlabeled arrow from partners to revenue growth. The diagram
does not demonstrate that this quarter's growth came from faster setup.

For industry work, introduce the market boundary and participants rather
than copy the company profile. For technical analysis, use eligible market
observations and explain the relevant indicator; this fictional business
example supplies no price evidence or permission for additional searches.
For synthesis, retain enough key evidence and uncertainty to explain the
combined judgment. None of these examples mandates identical chapters.
