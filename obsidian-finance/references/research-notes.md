# Research notes

How finance research is saved and continued: one ordinary Markdown note per
company or industry quarter, written with the host's file tools. Read
[research-paths](research-paths.md) first to locate the study, and
[report-writing](report-writing.md) for analysis depth. Each skill adds its own
analysis content to the form below.

## Files

| Study | Note, directly in the study's folder | Quarter |
|---|---|---|
| Company | `<YYYYQq> <ticker> <company>.md` | issuer fiscal quarter |
| Industry | `<YYYYQq> <market name>.md` | calendar quarter |

Put originals and data files directly in `data/<YYYYQq>/` in the same folder. Create
no other folder for the quarter and no home, index or registration note; leave
existing ones unedited. Reuse the company or market name in the previous quarter's
filenames.

**In the vault:** research notes; cited originals that are official documents of the
company or market being studied (filings, results announcements, presentations,
official statistics published as a document); and data files useful to a reader, in
any number or format. Name each so a reader knows what it is, such as
`NVDA 10-K FY2025.html` or `NVDA revenue by segment.csv`.

News articles, ordinary web pages and other companies' documents get only a link
with the publication date in the note. In an industry study that includes every
company's results announcement.

**Size limit.** Save a file in the vault only when it is at most 5 MB (5,000,000
bytes). The limit covers originals, data files and charts alike. Check each file's
size before it goes into the vault. When data would exceed the limit, save only the
rows the note uses. Keep an original over the limit in the temporary folder and read
it there as needed. The limit is never a reason to delete, move or change a file
already in the vault, larger ones included.

**In a temporary folder outside the vault:** downloads, API responses, manifests,
receipts, extracted text, drafts and calculation inputs. Copy each allowed original
in once; a later quarter may link one saved for an earlier quarter instead. When a
series worth keeping exists only on web pages or as machine data, save the rows used
as one CSV with their source links. Keep JSON and other machine data out of every
note.

A standalone technical analysis follows its own skill for names, location and
properties; the vault contents and chart rules here still apply.

### Finding saved quarters

Look for `<YYYYQq> *.md` directly in the company or study folder. A file there
counts as a saved quarter only when its properties show `type: research` and
matching `quarter` and `ticker` or `market`. Leave any other file alone; if one
already has the filename you need, ask the user before writing.

Also look in the earlier places, `cycles/<YYYYQq>/` for a company or `<YYYYQq>/` for
an industry. A quarter found there is an **earlier-layout quarter**: it was saved as
several notes, one per topic plus an overview, and counts as saved unless
[unfinished](#saving-and-updating). Identify its notes by folder and visible text, since older ones lack these properties. It stays
where it is. Use both places whenever a skill checks, skips, fills or continues
quarters.

## Note form

For every new quarter note, load and follow the shared
[research-note-rules](research-note-rules.md). For the sentences in its paragraphs,
load and follow [sentence-clarity](sentence-clarity.md). This page adds the finance
form, and wins where they differ. To update a note saved before this form, follow
[Notes in the earlier form](#notes-in-the-earlier-form).

Replace every `<...>` and example value. `title` is the filename without `.md`;
`as_of` is the data cutoff, with time and timezone when they matter. Keep the
property names in English. An industry note uses `market`, the market name in its
filename, instead of `ticker`. Quote numeric tickers (`"2330"`), and quote a title
containing a colon.

````markdown
---
title: 2026Q1 NVDA NVIDIA
type: research
ticker: NVDA
quarter: 2026Q1
as_of: 2025-06-11
status: partial
updated: 2025-06-12
---

# <title>

## Conclusion
> [!summary] <the main question, with the closing price and its date>
> <one-sentence conclusion>

| Horizon | Conclusion | Confidence | Main reason | What would change it |
|---|---|---|---|---|
| Short term (to <YYYY-MM-DD>) | <conclusion, with its condition if conditional> | <high, medium or low> | <reason> | <event or evidence> |
| Medium term (to <YYYY-MM-DD>) | <conclusion, with its condition if conditional> | <high, medium or low> | <reason> | <event or evidence> |
| Long term (to <YYYY-MM-DD>) | <conclusion, with its condition if conditional> | <high, medium or low> | <reason> | <event or evidence> |

<for each horizon, whether the judgment changed since <YYYYQq> and why; or that this is the first judgment>

## Contents
- [[#<heading>|<heading>]]

## Open items
- [ ] <what is missing, where it was searched, and which conclusion waits for it or has lower confidence because of it, or that none does>

## Company profile
## Prior forecasts against actuals
| Metric and measurement basis | Target period | Unit | Forecast | Written on | Information cutoff | Forecast basis | Actual | Difference | Actual source and publication date | Result |
|---|---|---|---|---|---|---|---|---|---|---|

## Financial analysis
<in this and each later analysis section: evidence, comparisons and reasoning, with a citation for each key number>

## Operating analysis
## Industry and competition
## Forecast
## Valuation and risk
## Technical analysis
## Investment synthesis
<the reasoning behind the conclusion>

## Method and limitations
<what was searched and checked, what was not found, and the likely bias of the sources>

## Previous quarter
<[[the previous quarter's note]], or that no earlier quarter is saved>

## Sources
1. <title> — <publisher> — <URL> — <language> — published <YYYY-MM-DD> — covers <period> — accessed <YYYY-MM-DD> — [[data/<YYYYQq>/<file, with extension>|local original]]
````

- **Sections.** Keep this order. An industry note uses `Market profile` for the
  profile. Between the prior forecasts and `Method and limitations` an industry note uses
  `Size and market share`, `Supply chain`, `Companies`, `Outlook` in place of the
  company sections, with one `###` section per company under `Companies`. Leave out
  only analysis sections that were not researched. Use `##` for these sections alone;
  headings inside them, including those from a skill's template, start at `###`.
- **Empty sections.** Keep Open items and Previous quarter even when empty, and state
  there that nothing is open or that no earlier quarter is saved. An update adds a
  missing one to a note in the form above.
- **Conclusion.** The form above is for a full company note, defined under
  [Company investment judgment](#company-investment-judgment). A limited company note
  follows the limited-request rule there. An industry note puts its research question
  and a one-sentence answer in the box, then a short judgment for each horizon or
  market question below it instead of the table and comparison.
- **Contents.** In the contents, list every section below it that the note already has,
  in order, one line each. Conclusion stands above it and is left out.
- **Citations.** Use one number for each source throughout the note, given in the
  order sources are first cited while writing. Add the page, table or
  recording time when the reader needs it to find the passage: `[3]`, `[3, p. 7]`,
  `[5, 61:35]`, in the note's language (`[3, 第 7 頁]`), and `[1][3]` for several
  sources. Never start a list item with a citation, because Obsidian shows `- [1]` as a
  checkbox, and never put `(` directly after one, because that makes it a link.
- **Numbers on update.** Save a source's entry before any text that cites it. When
  updating or resuming a note, first restore the entry of any cited number that lacks
  one. If the source it stood for is unclear, find the claim's source again instead of
  guessing. Then keep every existing source number, and number new sources after the
  highest number in the text or the source list. Keep the entry of a source no longer
  cited, marked `no longer cited` in the note's language.
- **Citations in carried text.** Numbers belong to one note. In text carried or quoted
  from another note, forecast rows and older judgments included, replace each number or
  source link with this note's own citation and add its source entry.
- **What counts as a source.** Each separately published document, web page or release
  version the note cites gets its own number, even at the same URL. Its local original
  is not a second source. A data file the researcher compiled names the sources it came
  from; cite those. A source the note names only as rejected or unused also gets a
  numbered entry, cited where it is named.
- **Source entries.** Use the entry in the form above, with its words translated. Put
  the document type, version and status such as preliminary or revised in the title. When
  the publisher, URL or publication date is unknown, say so in its place in the note's
  language, such as `published unknown` (發布日期不明). Leave out `covers` only
  when the source concerns no particular period.
- **Method and limitations.** Cover the searches and checks as a whole, the main gaps
  and the likely source bias. Refer to Open items for individual gaps instead of
  repeating them.
- **Reasons for key figures.** Where the text first derives a condition price,
  threshold or key assumption, or each end of a range, give the reason for choosing it
  and its calculation. A table may state it briefly. When one price serves two purposes,
  explain how the two fit together.
- **Effect on the conclusions.** In a full company note, each financial, operating,
  industry, forecast, valuation or technical section says which horizon's conclusion
  it affects and how, or that it affects none.
- **Headings.** Translate them and the table labels to the note's language, reusing the
  previous quarter's translation. In Chinese: 結論, 目錄, 未完成事項, 公司概況 (市場概況),
  前期預測與實績, 財務分析, 營運分析, 產業與競爭, 預測, 估值與風險, 技術分析,
  投資綜合結論, 研究方法與限制, 上一季, 資料來源; industry: 規模與市佔率, 供應鏈,
  個別公司, 指引與展望. Source entries: 發布, 涵蓋, 查閱, 本機原件.
  Translate the set phrases for source entries and comparison results too. In Chinese:
  超過 5 MB，未保存; 不再引用; 尚未公布，待比較 (`open: not yet published`);
  已被後續預測取代 (`superseded`); 事後重建 (`reconstructed`).
- **Shared content.** Keep one profile, one source list and one list of open items
  per note; other sections refer to them.
- **Local files.** Link a file as `[[data/<YYYYQq>/<file>]]` and embed it with `!` in
  front; a bare filename can open another quarter's copy. Link a data or
  original file belonging to an earlier-layout quarter by its full vault path; for any
  note, the filename is enough. Link an original already in the vault whatever its
  size. For one left out by the size limit, keep its source entry with the official
  URL and publication date. Write `over 5 MB, not saved` in place of the local original
  link, in the note's language. End the entry after the access date for every other
  source that is only linked.
- **Key numbers.** Cite the original source and state the period even when the number
  came from an earlier note.
- **Status.** A full company note is `complete` once every horizon has a conclusion
  and nothing else the user asked for is unanswered; other gaps are open items.
  Otherwise it is `partial`. In any other note, set `partial` whenever an open item
  names a conclusion on a requested topic that waits for evidence, including evidence
  published only after the cutoff. There, set `complete` only when the remaining open
  items, such as undisclosed details, leave every requested conclusion answered. Save
  supported work and list what is missing under Open items either way. Unresearched
  sections outside the user's request, and forecasts whose actual is still
  unpublished, leave the status unaffected.
- **Forecast comparison.** Say that no earlier forecast exists to compare, in place of
  the table, in a first quarter or when the previous quarter has no forecast or
  still-open row.

### Notes in the earlier form

A saved note that cites with source links in its text instead of numbers is in the
**earlier form**, whatever other sections it has. So is one that has no citations yet
and no Contents section. Keep that form in every update, new passages and the remaining
sections of an unfinished note included:

- Write the question and the one-sentence conclusion as plain lines under Conclusion.
- Use a source link in the text wherever this page or a skill asks for a citation.
- Wherever they ask for a source entry, add a row to its Sources table: source link,
  publication date, period, local original.
- Add no summary box, contents or method section to it, and leave any the user added.

### Money amounts in Chinese notes

In a Chinese note, state aggregate money amounts in 億 or 兆 with the currency, such
as 440.62 億美元, in text, tables and chart labels. Convert figures given in 十億,
百萬 or 千元. Never write those units in new or changed text. An update leaves existing
text in those units as it is unless it changes that passage. For per-share amounts and
unit prices, keep the value in the currency's basic unit, such as 0.76 美元.

Convert exactly, compute differences from the unrounded values, and round only for
display. When copying a prior forecast row, convert its forecast to the 億 or 兆 unit
of the actual, and leave its metric, basis and period as written, citations apart.
Paraphrase and convert a Chinese quotation that contains 十億, 百萬 or 千元; quote other
languages verbatim. Data files keep their source units.

## Company investment judgment

A **full company note** is one for a company quarter that the user did not limit to
particular questions or topics. A request that asks the main question, in any wording
or for any period, alone or with named topics, is a full request: it gets a full
company note with one row per period it names, or the three horizons when it names
none. Examples are 「NVDA 值得買嗎？」, "should I buy or sell it?" and "is it worth
holding for the long term?". This section applies to full company notes, except
**Limited requests**, which covers the others.

**Main question.** The research question of a full company note is always "At the
cutoff price and evidence, is this stock worth investing in?" State the closing price
used and its date, taking the last completed close on or before the cutoff, or the
older close **When to withhold** allows.

**Horizons.** Answer it separately for each horizon, counted from the cutoff, or for
the periods the user names instead, one table row each. The horizons may differ, but
never merge them into one buy, hold or sell rating. When the quarter already holds a
full judgment, keep every row and add any period it lacks. If a full request moves the
cutoff later, judge every row again at the new price, so one table uses one price date.

| Horizon | Question |
|---|---|
| Short term, 0–3 months | Are near-term events and price behaviour favourable for buying now? |
| Medium term, 3–12 months | Can the next year's earnings support the current price? |
| Long term, 1–5 years | Do competitiveness and long-term value justify the current price? |

**Conclusions.** Give each horizon exactly one, with high, medium or low confidence,
the main reason and what would change it:

- **Worth it**: the evidence supports buying at the stated price.
- **Conditional**: the evidence supports buying only once a named, observable
  condition is met, such as a price level or an event. Always write the condition in
  the same cell.
- **Not worth it**: the evidence does not support buying at the stated price. This is
  not an instruction to sell.

In Chinese: 值得, 有條件, 不值得; confidence 高, 中, 低. Reduce an in-between confidence
such as 中低 to one of the three.

**Missing evidence.** Give every horizon a conclusion even when evidence is missing.
Low confidence still needs a judgment and a reason.

- A small detail, such as undisclosed shipment units, is only an open item.
- For a material unknown, such as long-term demand, state the assumption and range
  used, set low confidence for each horizon that depends on it, and say what changes
  if the assumption is wrong.
- For a missing market estimate or transcript, use another source or the researcher's
  own forecast, labelled as such.

Never present an estimate as fact or invent a source value. "Pending", "unresolved",
"undetermined" or 待補 in any framework reference applies only to that figure,
comparison or section finding, never to a horizon conclusion.

**When to withhold.** Withhold horizon conclusions only when no share price can be
found at all, or no usable official financial statement exists, by the cutoff.
Before withholding, search every saved original and data file, including the tables
inside them, as well as the web sources. In place of the one-sentence conclusion and the
table, say in the summary box which is missing, and list what was searched below it.
When there is no price, the box title is the main question alone. Then complete the
other analyses and set `partial`.

- **Price.** When the last completed close cannot be found, use the most recent older
  close that can be found, however old, state its date in the Conclusion, and set low
  confidence for every horizon. A period-end price, such as a year-end one, counts when
  its period ended by the cutoff; give the period and say that the exact trading day is
  not stated. Never use a price dated after the cutoff.
- **Statement.** An earlier period's statement counts as usable. When the filed report
  cannot be found, figures the company itself officially published count too if they
  are enough to judge earnings, such as a results announcement, an investor
  presentation, or filed monthly or quarterly figures. Say in the Conclusion that
  they are used in its place, and lower the confidence of every horizon that depends
  on them. Media or third-party figures alone do not count.

**Comparison.** Directly under the table, state for each horizon whether the judgment
changed since the most recent earlier saved quarter that holds an investment
judgment, and why, naming that quarter. One saved in the earlier layout counts as an
earlier quarter; skip any quarter that holds no investment judgment, such as one saved
for a limited request. Quote a judgment in older wording as written, citations apart,
instead of mapping it to the three conclusions. If the periods differ, say so. If no
earlier quarter holds an investment judgment, say that this is the first judgment. Omit the comparison when
conclusions are withheld. Leave every earlier note unedited when making this comparison.

**Limited requests.** Any other request for one question, or only named topics, gets a
limited company note. Its summary box states that question or those topics, answers in
one sentence and says that the note is not a full investment judgment. Its Conclusion
has no horizon table; put any detail of the answer below the box. When a
later full request covers that quarter, update the same note under
[Saving and updating](#saving-and-updating), and replace the limited conclusion and its
statement with the full conclusion. Unless the user gives a cutoff, use the later of
the limited note's `as_of` and the skill's default cutoff, which for the latest quarter
is the current time. When that moves the cutoff later, set `as_of` to it in the first
save and recheck what the limited answer said against evidence up to the new cutoff.
A request with a user's cutoff earlier than that `as_of` is
[read-only](#reading-earlier-research): answer in the conversation and leave the note
unedited. Any other saved note lacking a horizon table (one that gives each period one
of the three conclusions above with its confidence), such as one in an older form,
gets the full conclusion the same way, but only when a full request is for its quarter.
Put it above the earlier conclusion, and keep that conclusion's text unchanged below it,
under a `###` heading in the Conclusion section naming its cutoff or date.
An earlier-layout quarter gets it in an `- Update` note. When a limited request reaches
a quarter whose note already holds a full judgment, keep that judgment and its table,
and update only what the answer affects.

**Personal suitability.** Judge whether the stock suits the user only when the user has
given all three of holdings, investment period and risk tolerance. If the user asks and
any of the three is missing, name what is missing and give the stock's conclusions
only. Take the stock's conclusions from the quarter's saved full judgment; when there is
none, treat the question as a full request. When all three are given, answer in the
conversation, separately, and leave the stock's conclusions unchanged. Do not save those
details or that answer unless the user asks. An investment period given as a personal
detail leaves the note's horizons as they are; only periods named for the research
replace them.

## Forecasts

The Forecast section (industry: Outlook) holds one row per forecast, a value or
range, using the first seven columns of the comparison table. When a forecast
changes, add a dated row and keep the earlier one.

A scenario forecast takes two rows: the base value, and the low-to-high range. Read
an older table with low, central and high columns the same way. `Written on` is
today's date for the researcher's own forecast and the release date for one
published by someone else. When saving a forecast for an already-reported period,
say beside it that it is a replay; the next quarter will label it `reconstructed`.

If a search or source revealed a value published after the cutoff that bears on a
forecast, say so beside that forecast without stating or using the value.

The next quarter copies into its comparison table, once each, the prior quarter's
forecast rows and every row still open in the previous quarter's comparison table,
then fills in the rest. A row stays open until it is compared or closed with a stated
reason.

Close a row as `superseded` when the same author (the researcher or an outside
publisher) has a later row for the same metric, basis, target period and kind (base
or range), and step 3 would choose that later row. Never close a row written before
the actual's publication in favour of one written after it; when that order is
unknown, keep both open. Mark the closed row once in the comparison table, then stop
carrying it to later quarters; it stays in the note that first made it.

1. Match metric, measurement basis, target period and unit with an actual published
   by the new cutoff. Until one exists, mark the row `open: not yet published`.
   Put `—` in the empty cells of such a row. A measure that only approximates the forecast's
   basis leaves the row open. If the actual was restated by the cutoff, compare with
   the latest version and name both; steps 2 and 3 use the first version's publication
   date.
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

[Find](#finding-saved-quarters) the previous quarter and read its note, or every note
in an earlier-layout quarter's folder including `- Update <date>` notes, plus the
originals needed. Read the source links and Sources table of a note in the earlier form
as well as numbered sources. Notes and originals are enough to continue; earlier
conversations are not needed. For an earlier-layout quarter, take forecasts from its
forecast or outlook note and any update note, take still-open rows from its overview and any
update note, and link that overview and any update note under Previous quarter.

An old-format quarter has notes with a `finance_schema` property or machine-data
blocks. Use its readable text, including dated subfolders and the readable part of
its source notes, which hold links and dates.

**Updating an earlier-layout quarter.** Leave every old file unedited, in place and
undeleted. To update an earlier-layout quarter or finish its missing work, add one
note, `<prefix> - Update <YYYY-MM-DD>.md`, in that quarter's folder, where `<prefix>`
is what its filenames share before the topic. When the quarter is unfinished, that note
also covers the missing work. If today's already exists, update that
one; if an update note still holds the `Update in progress` marker, resume it
whatever its date. Write a new update note in the note form above with the conclusion,
contents, open items, profile, method and limitations, sources and only the other
sections that change; new files go in that quarter's own
`data/`. Its `status` describes the whole quarter. It replaces only the rows, items
and conclusions it restates, later update notes over earlier ones; a new dated
forecast row adds to the earlier rows.

**Cutoffs.** Exclude information published after the cutoff. Notes are updated in
place, so an earlier note may contain later text: carry forward only statements
whose own source, or forecasts whose own row, is dated by the cutoff, and leave the
rest open. A request to view a saved quarter at an earlier cutoff is read-only;
answer in the conversation.

## Saving and updating

1. **Save in steps.** When creating a note, or updating more than one section of one,
   first set `status` to `partial` and add
   `- [ ] Update in progress: <sections still to do>` under Open items, keeping the
   words `Update in progress` in English in every note language. List each section still
   to do by name in the marker, and the reader check last.
   For a new note, read only what identifies the quarter and cutoff, and create the
   note with the summary box holding the research question and saying that the research
   is not finished, the contents, the marker and the previous-quarter section. When a
   skill's default cutoff depends on a release date that is unknown, look up that date
   alone first, and ask the user when it cannot be verified; the note waits for the
   cutoff. Then read the rest. Add any other section's heading, and its line in the
   contents, only when its content is ready.
   You may write and save the note in stages or as a whole once ready — a separate write
   per section is optional, not mandatory. Whenever you save a stage, save its originals
   and data files first, then its source entries, then the section, and update the
   contents and marker to match. Write the conclusion last,
   replacing the box's unfinished text, and run the [reader check](#reader-check).
   Then remove the marker and set the `status` the findings call for. Read back what was
   written, and check its links and that every citation has its source entry.
2. **One writer.** Parallel helpers return drafts in the temporary folder, naming their
   sources; only the main conversation writes the note and numbers the sources.
3. **Keep the user's edits.** Read the note immediately before each write, edit only
   the affected passages, set `updated`, and keep the text the user edited or added.
   Keep existing quotations unless the user asks to change them.
   If a user edit conflicts with evidence, leave it, place the dated finding beside it
   and report the difference. When a conclusion changes, say in the note what changed,
   when and why. When an update rechecks only part of a note to a later cutoff, set
   `as_of` to the later date and say in the text which parts were rechecked and which
   keep the earlier cutoff.
4. **Unfinished quarters.** A quarter is unfinished while it holds the marker: keep
   its saved sections and continue with the rest. An earlier-layout quarter is also
   unfinished when it has notes but no overview, or a note whose `updated` date is
   later than the overview's. Once its marker is removed, an update note settles its
   quarter for every check; while it has the marker, the quarter is unfinished.
   Wherever a skill skips or counts saved quarters, an unfinished quarter does not
   count as saved; finish it first. Finish an earlier unfinished quarter before the
   requested quarters, even when zero quarters count as saved and a skill says to
   write only the requested ones. Unless the user gives another cutoff, finish an
   unfinished quarter at the one in its `as_of`, or for an earlier-layout quarter
   lacking `as_of` at the one its notes state, in place of a skill's default cutoff.
   When a full request covers an unfinished limited note, use instead the cutoff that
   **Limited requests** gives.
   `partial` alone does not make a quarter unfinished.
5. **Industry quarters with company studies.** The industry skill says what to record
   for them under Open items and in the marker, and when to start those studies.
6. **Failed writes.** Name the file that failed and the files already saved. Let the
   user fix access or choose another folder.

Saving does not keep earlier versions, detect altered originals or coordinate two
runs on the same study, so do not claim that it does.

## Reader check

A writer does not notice the gaps in its own text, so another reader looks for them. This
step is required for every new or updated note. Once the conclusion is written, and before
removing the marker or closing an update that has none, start one fresh subagent with the
host's agent tool, without asking the user. Give it only the note's path, the path of
[sentence-clarity](sentence-clarity.md) and the task below. For an update, also give it
the names of the changed sections.

> Read the note as someone who sees it, the company and its market for the first time.
> Change nothing. Return a table of every place where such a reader would stop, in text,
> lists and tables: line, quoted words, what is missing. Go through the whole note once
> for each point:
> 1. **Figures.** Every condition, threshold, target price, growth rate, margin,
>    multiple, required return, formula factor and end of a range: does the text say why
>    this value was chosen and how it was calculated? Recompute it from the numbers shown.
> 2. **Terms.** Every technical term, abbreviation, short name, customer code, event and
>    named estimate, such as "base value": is it explained where it first appears? The
>    Conclusion comes first and must be understandable alone.
> 3. **Steps.** Every "so", "because", comparison, competing explanation and effect on a
>    conclusion: is the inference written out? Look for facts listed without what follows
>    from them, contrary evidence without the claim it contradicts, one-year figures
>    compared with five-year ones or revenue with earnings, and an effect that the
>    calculation does not contain.
> 4. **Sentences.** The four rules of sentence-clarity, and phrases a native writer of
>    such a report would not use, including names for the writer's own procedure.

Fix every place it lists from evidence already in the note's sources and published by the
cutoff: add the missing words or step, or delete a sentence that adds nothing. Where the
sources leave a figure open, say that it is an assumption, why this value was chosen and
what another value would change. Never invent a reason. Make every fix within these limits:

- Never change or delete text the user wrote or edited, a quotation, an earlier conclusion
  or forecast row the note keeps, the metric, basis or period of a carried forecast row,
  the search record of a gap, or the entry of a source no longer cited. Put a needed
  explanation beside it.
- In an update, act only on places in the changed passages and what they affect. The
  update rules still apply: when a fix changes a saved conclusion, figure or forecast, say
  so as they require. A note in the earlier form keeps that form.

Then have the same subagent, or a fresh one, check the changed passages once with the same
list, and fix what it finds.

When the host has no agent tool, or its rules bar starting an agent the user did not
request, work through the same list yourself. Say in the reply and in any method section
that no second reader checked the text. In the second case, also tell the user in the reply
that adding 「你可以使用 subagent」 (you may use subagents) to a request enables the check.

## Evidence details

- **Industry finding in a company note:** read the industry note, open its original
  source, and cite that source with its own publication date, which must be on or
  before the company cutoff. Link the industry note for navigation only.
- **Quarter from monthly figures:** show the months in a table. Use all three
  months once each, with one definition, scope and unit; rolling averages cannot be
  summed. A share is the summed numerators divided by the summed denominators. If a
  month is missing, label the result incomplete and leave the quarter's total open.
- **Charts:** use an SVG file saved with the quarter's data files and embedded in the
  note, or Mermaid in the note. Do not generate PNG, JPEG or other bitmaps; images
  inside a cited original stay as published.
- **Recording without a published transcript:** a readable transcript made locally
  may be saved with the quarter's data files. Label it locally transcribed, with the
  date, and link the recording.
