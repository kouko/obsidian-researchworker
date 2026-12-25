# Tables and presentation shape (obsidian-research)

Defaults for the Step 5 shape pass. These are starting values, not quotas:
deviate when the topic's shape demands it, and be able to say why. The
density figures come from a two-round rewrite trial on one comparison-type
note (prose-only → 24 tables at 49% of lines, overcorrected → 14 tables at
35%, readable); other question types may settle elsewhere.

## Shape → presentation

| Information shape | Presentation | Notes |
|---|---|---|
| Claim checks (3+ claims with verdicts) | Table | Claim \| verdict \| confidence \| basis `[n]`; covers every Step 4 claim, refuted/outdated included; row count = method section's checked count |
| Options or subjects × shared criteria | Table | One row per option; conditions in headers |
| Numbers to compare | Table | Unit in the header, basis and source per row |
| Disagreements / open questions | Table | Issue \| positions \| evidence that would settle it \| basis |
| Next actions (3+) | Table | Action \| priority \| trigger \| how to verify; assumptions as a list below |
| Timeline | Table or list | Date \| event \| significance; a list when dates are few |
| Key–value material (method, limitations, parameters, conventions) | Bulleted list | Not a two-column table, not a semicolon prose wall |
| Causal reasoning, narrative, nuance | Prose | Qualifiers and reasons live here |
| Process, branching, reasoning chain | Mermaid diagram | Pick diagram or table as primary, never both saying the same thing |

## Table quality rules

- At most 5 columns; the first column identifies the row. On narrow
  screens a wide table scrolls sideways, so the first column must still
  name the row on its own.
- Cells hold short phrases, not sentences. The rule targets
  sentence-length cells; a qualifier (basis, exception, condition) may
  stay in the cell or move to a note directly under the table — never
  drop it to hit a length target.
- The conclusion sentence goes before the table, not inside a cell.
- Units go in column headers, not repeated in every cell. Numbers compare
  down a column; text compares across a row.
- Split a table past roughly 12 rows, or group rows under subheadings.
- Never leave a cell blank and never keep placeholder text. Fixed
  vocabulary: "not verified" (checked, not found), "not applicable"
  (attribute does not apply), "—" (no corresponding value).
- Graded symbols (◎○△×) are defined once for the whole note, at first
  use; the same symbol keeps the same meaning in every table.
- Every table declares its basis. Evidence tables: one source backing
  the whole table is stated once above it; multiple sources are cited
  per row. Synthesis tables (the author's grouping or judgment) are
  labelled "author's synthesis" (in the note's language) with the
  chapters or source range they rest on, and legitimately carry no
  per-row citations — never pad them with unrelated citations to look
  sourced. A table with neither declaration is a Step 6 readability
  failure. Citations inside cells are checked in Step 6 like any other.
- Escape `|` inside wikilinks in cells (`[[note\|label]]`).
- Order rows by importance or verdict, not by discovery order.

## Density defaults

- At most 2 tables per chapter by default. Merge adjacent same-shape
  tables in one chapter; a third table needs a reason.
- Table lines around 35–40% of the note is the reference density from
  the trial. Far above suggests key–value material forced into tables;
  far below suggests structured material left in prose. Either way it is
  a prompt to re-check shapes, not a target to hit.
- Every chapter keeps at least one paragraph of interpretation prose:
  the table gives structure, the prose gives the judgment's reasons.
- An opening verdict summary covers every chapter's verdict or is
  omitted; a partial summary duplicates the conclusion and misleads.
  It does not substitute for the claim-check table: verdicts on the
  conclusion's load-bearing claims still get their own table covering
  every Step 4 claim (refuted and outdated included), with a row count
  matching the method section.
- Limitations stay unfolded. Method details and the source list may use
  foldable callouts (`> [!note]-`).

## When not to use a table

- Fewer than 3 items, or items sharing fewer than 2 attributes: list or
  sentence.
- The shape itself is the information (flow, branch, chain): diagram.
- A comparison where an attribute is unknown for some items and cannot
  be filled: drop that attribute rather than filling placeholders.
- Inside numbered steps.
