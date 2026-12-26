# Independently readable finance reports

Read this standard before authoring or assessing an analysis, together with
the skill's methods and the applicable row below. It repairs the observed
failure recorded in the confirmed finance-report-reading-depth intent:
reports omitted company context and compressed several arguments into short
paragraphs. It is an authoring standard; [research notes](research-notes.md) governs saving.

## Common reading standard

Before authoring, read the applicable [worked examples](report-writing-examples.md).
Adapt their evidence-to-reasoning approach to the question; their fictional
facts and section sequence are not report inputs or a fixed template.

Every analysis, including a quarterly update or partial report, must be
understandable by a reader unfamiliar with the company or market. Introduce
the subject in a compact verified profile table: identity, what it sells or
measures, customers or participants, and how revenue or market activity arises.
Use only fields relevant to the question and supported by eligible evidence.
A name and ticker alone do not explain a business. Industry reports introduce
the market boundary and participants instead of inventing a company profile.

Explain the business mechanisms, terminology and comparison basis needed to
follow this report. Introduce the subject and shared background once per note, in
a quarter note's profile section or a standalone report's opening. Later sections
refer to it and add only what their own argument needs. Reintroduce the background
each quarter; links offer deeper reading rather than prerequisites. Do not
copy a complete company history into every report. Preserve existing fixed
headings and metadata, using suitable subsections for context.

State the research question and supported conclusion. Develop each material
argument through evidence, comparison, interpretation and consequence. Explain
why the evidence favors the conclusion, its strongest competing explanation,
and what would change the answer. Naming sources alone does not explain reasoning.
Synthesis must carry enough key evidence to explain its own combined judgment,
even when detailed calculations remain in other sections or linked reports.

## Depth by section

| Section or report | Subject introduction | Necessary background | Analysis to develop |
|---|---|---|---|
| Financial | Business and major revenue sources | Business-to-accounting relationship, definitions, seasonality | Earnings quality, cash reconciliation, balance-sheet changes and alternative explanations |
| Operating | Products, customers, delivery and revenue model in more depth | Product transitions, supply chain, customer adoption and cost mechanisms | How operating changes affect results and whether they can persist |
| Company industry and competition | Company's role in its industry | Market boundary, value chain, competition and comparable peers | Relative position, changes, supporting and contrary evidence |
| Forward forecast | Business and principal growth sources | Observable drivers, baseline, assumptions and constraints | How assumptions produce outcomes, coherent scenarios and verification conditions |
| Valuation and risk | How the business generates revenue and cash | Business economics, model choice and material risks | Assumptions-to-value calculations, sensitivity and invalidation |
| Technical | Company/business and traded instrument | Price/volume basis, relevant events and indicator meanings | Evidence-to-outlook reasoning, applicability and invalidation, not another fundamental study |
| Synthesis | Company context sufficient for the overall investment question | Material opportunities, constraints and current changes | Integration of findings, conflicts, trade-offs and conditional judgments |
| Standalone industry | Market definition, participants and economics | Value chain, supply, demand and cycle in more depth | Causes of industry changes, evidence disagreements and alternative paths |

In a company quarter note each row covers one section; the industry row covers a
whole industry note. The profile section supplies the subject introductions, in
the depth the researched rows ask for together. A standalone technical analysis
meets its whole row itself. These rows set scope, not identical chapter sequences.
Data files retain their evidence purpose; they need a useful description, not
another full study.

## Numbers, tables and diagrams

Present material numerical comparisons and calculation sequences in tables.
This includes revenue mix and growth contributions, profit reconciliations,
working-capital changes and capital allocation when material to the question.
Give the
period, units, denominator, comparison basis and sources in or beside each
table. Separate reported values, recalculations, management guidance and
analyst assumptions. Show material inputs and formulas so results can be
recomputed. Distinguish period flows from closing balances, percentages from
percentage points, and subcomponents from totals to prevent double counting.
Distinguish the event date from the document publication or version date, and
the quote date from the earnings-release date; when a pre-cutoff version or
timezone cannot be verified, disclose the gap and withhold any price-dependent
valuation or conclusion.

Use prose to explain implications, mechanisms and uncertainty rather than
recite each cell. Numbers may remain in a sentence when needed for a definition,
qualification or argument; this is not a ban on numeric prose.

Use Mermaid when relationships, causal explanations or conditional scenarios
become easier to understand in a diagram. Identify company explanations and
unverified hypotheses in labels or captions, not color alone. Cite supporting
evidence; an arrow cannot establish causation. Retain qualifications in prose.
For measured quantities or trends, use a suitable numerical chart rather than
force a flowchart to encode amounts. Validate diagram syntax and links using
the applicable authoring tools; rendering success is not evidence verification.
There is no fixed word count, table count, diagram quota or numerical quality score.

## Evidence boundaries and partial work

Apply the originating skill's source, historical cutoff, acquisition, privacy,
local-input and save boundaries. This reference does not authorize additional
searches or change acquisition order. In standalone technical analysis, finish
eligible data acquisition and the computed report before existing permitted
external lookups; context requirements do not permit searching other local
folders or inventing company facts. Without eligible observations, retain the
skill's existing insufficient-data response rather than manufacture a report.

If required context or analysis cannot be supported, state the missing evidence
and the finding it prevents. [Research notes](research-notes.md#company-investment-judgment)
governs a full company note's horizon conclusions and `status`: evidence gaps
lower confidence but do not withhold a conclusion, apart from the cases listed
there. Preserve verified useful findings as partial;
partial status does not excuse shallow explanation of supported work. Do not
claim independent completeness while necessary context remains unsupported.
Keep future observations as proposed tests, not historical facts. Preserve
existing research-completion rules; no new research budget or stopping rule is
introduced here. Do not automatically rewrite reusable reports or user notes.

## Reader-facing acceptance

Before saving or declaring the affected analysis complete, check the actual
report, not just its headings:

- Can a first-time reader identify the subject and understand how it operates?
- Are necessary concepts and comparison conditions explained in this report?
- Can the reader follow each important conclusion from evidence through reasoning?
- Inspect every numerical paragraph before saving: can the reader find each
  material comparison or calculation in a table, with its inputs, result,
  period, units, basis and source? Move prose-only comparison sets and chained
  arithmetic into an existing suitable table or a focused new one. Keep the
  interpretation and uncertainty in prose; a nearby raw-data table alone
  does not present a derived contribution or reconciliation. Retain a number
  in prose when it is needed for a definition, qualification or argument,
  rather than repeating the table cells.
- Are counterevidence, rival explanations and uncertainty consequential rather than decorative?
- Do diagrams preserve evidence attribution and distinguish hypotheses?
- Does a quarterly revision explain how new evidence changes earlier findings,
  or explicitly identify a missing prior comparison?
- Are missing inputs and their impact visible without overstating completion?
- Are source version and timing clear: event date vs publication/version date
  and quote date vs earnings-release date are not conflated; unverified
  pre-cutoff versions or missing timezones are disclosed and excluded from
  valuation?
- Are high-frequency primary-filing disclosures checked against original
  passages: material customer concentration (keeping direct and indirect shares
  separate without summing), inventory provisions, purchase or supply
  obligations (including cancellable or adjustable terms), and company-defined
  vs simplified cash-flow definitions?
- Is each forecast in `Forecast` recorded in the 7-column table required by
  [research notes](research-notes.md) rather than prose or bullets alone?

Correct failures or retain the affected scope as pending, except a full company
note's horizon conclusions, which are still given under the rule above. A
successful save does not establish analytical depth.
