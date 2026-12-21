# Research notes

How finance research is saved and continued: ordinary Markdown notes, written
with the host's file tools. Read [research-paths](research-paths.md) first to
locate the study, and [report-writing](report-writing.md) for analysis depth.
Each skill adds its own analysis content to the forms below.

## Files

| Study | Quarter folder | Notes |
|---|---|---|
| Company | `<company folder>/cycles/<YYYYQq>/`, issuer fiscal quarter | `<YYYYQq> <ticker> <company> - <NN role>.md` |
| Industry | `<study folder>/<YYYYQq>/`, calendar quarter | `<YYYYQq> <market name>-<role>.md`; one company's observations go in `companies/<YYYYQq> <market name>-<supply chain role>-<company>.md` |

- Company roles: `00 Research Overview`, `01 Financial Analysis`,
  `02 Operating Analysis`, `03 Industry and Competition`, `04 Forward Forecast`,
  `05 Valuation and Risk`, `06 Technical Analysis`, `99 Investment Synthesis`.
  In Chinese: `00 季度研究總覽`, `01 財務分析`, `02 營運分析`, `03 產業與競爭`,
  `04 預測`, `05 估值與風險`, `06 技術分析`, `99 投資綜合結論`.
- Industry roles: Overview, Size and Market Share, Supply Chain, Guidance and
  Outlook; `總覽`, `規模與市佔率`, `供應鏈`, `指引與展望`; or `概要`,
  `規模と市場シェア`, `サプライチェーン`, `ガイダンスと見通し`.
- Write only the roles researched, plus the overview. Reuse the company or market
  name in the previous quarter's filenames.
- U.S. companies always use the English role filenames and Taiwan companies the
  Chinese ones, whatever the note's language. An industry study keeps the language
  of its previous quarter's filenames; its first quarter uses the user's.
- Put originals and data files directly in the quarter's `data/`. The quarter
  folder is the index: create no home, index or registration note, and leave
  existing ones unedited.

**In the vault:** research notes; cited originals that are official documents of the
company or market being studied (filings, results announcements, presentations,
official statistics published as a document); and data files useful to a reader, in
any number or format. Name each so a reader knows what it is, such as
`NVDA 10-K FY2025.html` or `NVDA revenue by segment.csv`.

News articles, ordinary web pages and other companies' documents get only a link
with the publication date in the note. In an industry study that includes every
company's results announcement.

**In a temporary folder outside the vault:** downloads, API responses, manifests,
receipts, extracted text, drafts and calculation inputs. Copy each allowed original
in once; a later quarter may link one already in an earlier quarter's `data/`
instead. When a series worth keeping exists only on web pages or as machine data,
save the rows used as one CSV with their source links. Keep JSON and other machine
data out of every note.

A standalone technical analysis follows its own skill for names, location and
properties; the vault contents and chart rules here still apply.

## Note form

Replace every `<...>` and example value. `title` is the filename without `.md`;
`as_of` is the data cutoff, with time and timezone when they matter. Translate
headings and table labels to the note's language, keeping the property names. An industry note uses `market` instead of `ticker`.
Quote numeric tickers (`"2330"`), and quote a title containing a colon.
`status` is set per note: `partial` when a conclusion the note is meant to give
still waits for evidence, otherwise `complete`, with undisclosed details listed
under Open questions. Roles the user did not request do not make a note `partial`.

````markdown
---
title: 2026Q1 NVDA NVIDIA - 04 Forward Forecast
type: research
ticker: NVDA
quarter: 2026Q1
as_of: 2025-06-11
status: partial
updated: 2025-06-12
---

# <title>

## Research question
## Conclusion
## Analysis
<evidence, comparisons and reasoning, with a source link beside each key number>

## Open questions
<what is missing, where it was searched, which conclusion waits for it>

## Sources
| Source | Published | Period | Local original |
|---|---|---|---|
| [<document name>](<URL>) | <YYYY-MM-DD> | <period covered> | [[<file in data/, with extension>]] |
````

Leave Local original empty for a source that is only linked. Give a key number's source
link, publication date and period even when it came from an earlier note.

The overview uses the same properties and Sources table. Its sections are:

````markdown
# <title>

## Conclusion
## Notes in this quarter
- [[<note>]]: <what it answers>

## Prior forecasts against actuals
| Metric and measurement basis | Target period | Unit | Forecast | Written on | Information cutoff | Forecast basis | Actual | Difference | Actual source and publication date | Result |
|---|---|---|---|---|---|---|---|---|---|---|

## Open items
- [ ] <missing evidence, where it was searched, which conclusion waits for it>

## Previous quarter
[[<previous overview>]]

## Sources
````

For a first quarter, say that no earlier forecast exists to compare. An industry
overview also lists company follow-ups and any expansion limit under Open items.

## Forecasts

The forecast note (industry: outlook note) holds one row per forecast, a value or
range, using the first seven columns of the overview's forecast table. When a
forecast changes, add a dated row and keep the earlier one.

A scenario forecast takes two rows: the base value, and the low-to-high range. Read
an older table with low, central and high columns the same way. `Written on` is
today's date for the researcher's own forecast and the release date for one
published by someone else. When saving a forecast for an already-reported period,
say beside it that it is a replay; the next quarter will label it `reconstructed`.

If a search or source revealed a value published after the cutoff that bears on a
forecast, say so beside that forecast without stating or using the value.

The next quarter copies into its overview, once each, the prior quarter's forecast
rows and every row still open in the previous overview, then fills in the rest. A row
stays open until it is compared or closed with a stated reason.

Close a row as `superseded` when the same author (the researcher or an outside
publisher) has a later row for the same metric, basis, target period and kind (base
or range), and step 3 would choose that later row. Never close a row written before
the actual's publication in favour of one written after it; when that order is
unknown, keep both open. Mark the closed row once in the overview, then stop
carrying it to later quarters; it stays in its original forecast note.

1. Match metric, measurement basis, target period and unit with an actual published
   by the new cutoff. Until one exists, mark the row `open: not yet published`. A
   measure that only approximates the forecast's basis leaves the row open. If the
   actual was restated by the cutoff, compare with the latest version and name both;
   steps 2 and 3 use the first version's publication date.
2. Consider only rows whose information cutoff precedes the actual's publication.
   If there are none, leave the comparison open and say so.
3. Among them use the last one written before that publication. If all were written
   afterwards, compare the last one and label it `reconstructed`. Choose separately
   for base values, ranges and each forecaster.
4. Difference is actual minus forecast; for a range, say inside or give the distance
   from the nearer end. Use percentage points for percentages.

When the metric, period, unit or value is unclear, name the unclear part in Result
and leave that comparison open. Do the same when dates cannot settle which came
first. Take dates from the note as written; they do not prove when it was written.

## Reading earlier research

List the previous quarter's folder and read every note in it, including
`- Update <date>` notes, plus the originals needed. Notes and originals are enough
to continue; earlier conversations are not needed.

An old-format quarter has notes with a `finance_schema` property or machine-data
blocks. Use its readable text, including dated subfolders and the readable part of
its source notes, which hold links and dates. Leave every old
file unedited, in place and undeleted. To update such a quarter, add one note,
`<existing prefix> - Update <YYYY-MM-DD>.md`, in the note form above; if today's
already exists, update that one.

**Cutoffs.** Exclude information published after the cutoff. Notes are updated in
place, so an earlier note may contain later text: carry forward only statements
whose own source, or forecasts whose own row, is dated by the cutoff, and leave the
rest open. A request to view a saved quarter at an earlier cutoff is read-only;
answer in the conversation.

## Saving and updating

1. Save the originals and data files that [Files](#files) allows, then the analysis
   notes, then the synthesis, and the overview last. Read back what was written and check its links.
2. To update a note, read it immediately before writing, edit only the affected
   passages, set `updated`, and keep the text the user edited or added. If a user
   edit conflicts with evidence, leave it, place the dated finding beside it and
   report the difference. When a conclusion changes, say in the note what changed,
   when and why. When an update rechecks only part of a note to a later cutoff, set
   `as_of` to the later date and say in the text which parts were rechecked and which
   keep the earlier cutoff.

   Before an update that touches other notes besides the overview, set the overview's
   `status` to `partial` and add `- [ ] Update in progress` to its Open items, in
   English in every note language. Update the overview last: remove that item and
   restore `status`, or set the one the new findings call for.
3. A quarter is unfinished when it has notes but no overview, an overview with
   `Update in progress`, or a note whose `updated` date is later than the overview's.
   Read those notes and continue with the rest. Wherever a skill skips or counts
   saved quarters, an unfinished quarter does not count as saved; finish it first.
   Neither `partial` alone nor an
   `- Update` note makes a quarter unfinished.
4. Save supported work as `partial` when a conclusion waits for evidence; the
   overview names what is missing, where it was searched and which conclusion waits
   for it.
5. If a write fails, name the file that failed and the files already saved. Let the
   user fix access or choose another folder.

Saving does not keep earlier versions, detect altered originals or coordinate two
runs on the same study, so do not claim that it does.

## Evidence details

- **Industry finding in a company note:** read the industry note, open its original
  source, and cite that source with its own publication date, which must be on or
  before the company cutoff. Link the industry note for navigation only.
- **Quarter from monthly figures:** show the months in a table. Use all three
  months once each, with one definition, scope and unit; rolling averages cannot be
  summed. A share is the summed numerators divided by the summed denominators. If a
  month is missing, label the result incomplete and leave the quarter's total open.
- **Charts:** use an SVG file in `data/` embedded in the note, or Mermaid in the
  note. Do not generate PNG, JPEG or other bitmaps; images inside a cited original
  stay as published.
- **Recording without a published transcript:** a readable transcript made locally
  may be saved in `data/`. Label it locally transcribed, with the date, and link
  the recording.
