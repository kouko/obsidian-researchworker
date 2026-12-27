# Obsidian Finance

Optional `obsidian-finance` 3.4.0 provides `us-equity-research` for quarterly
research saved as plain Obsidian notes, with bundled acquisition of SEC filing
metadata, financial observations and insider filings when required evidence is missing.
The package also provides
`tw-equity-research` for Taiwan Stock Exchange-listed companies,
`industry-research` for quarterly industry and market studies,
`technical-analysis` for standalone U.S. stock price and volume reports with
offline indicator computation, and the investing-toolkit data, analysis and
report skills (`data-markets`, the seven `analysis-*` skills, the four
`report-*` skills) together with the `investing-team` framework skill and the
`using-obsidian-finance` router — 18 skills in total.
It runs independently of the general-note
`obsidian` plugin and the original Monkey Skills project.

The package contains eighteen skills and its own distribution metadata. Follow the
[four-host installation and update guide](../docs/migration.md) for Claude Code,
Codex, Antigravity CLI and OpenCode, including current verification status.
In OpenCode, select a skill such as `@obsidian-finance:tw-equity-research` or
describe the task for automatic selection.

All quarterly research skills use the shared [report-writing standard](references/report-writing.md)
for independently readable analysis, purpose-specific context and numerical
tables, together with the [saving rules](#saved-research).

Earlier revisions were verified in isolated Codex installations and fresh sessions.
The evidence below describes those revisions, not 3.4.0.

The [actual host-session evidence](../docs/loom/2026-11-16-finance-research-continuation/evidence/host-sessions.md)
records source-invoked Codex CLI tests using public isolated fixtures. The
[contact acceptance evidence](../docs/loom/2026-11-18-sec-contact-setup/evidence/acceptance-test-evidence.md)
covers isolated installed Codex conversations and distinguishes offline tests
from live SEC access.

## Skill guides

Use [us-equity-research](skills/us-equity-research/README.md) to start or continue
quarterly research on a U.S.-listed company. It reads the previous quarter's
research and opens the bundled acquisition guide when required SEC evidence is missing.
Without a contact for SEC, it uses the company's official investor site and lists the
missing data in the note.
Use [tw-equity-research](skills/tw-equity-research/SKILL.md) to start or continue
Taiwan-listed company research, link published monthly revenue to the prior
forecast, and track financial statements, disclosures, and conference evidence.
Each quarter is one Traditional Chinese note, such as
`2025Q3 1611 中電.md`. The skill includes public acquisition
scripts and can use a user's existing local transcription tools.

A full U.S. or Taiwan company note answers one question: at the cutoff price and
evidence, is this stock worth investing in? It opens with a conclusion and
confidence level for the short, medium and long term, and says whether each changed
since the last judgment. Missing data lowers the confidence; conclusions are withheld
only when no share price or no usable official financial statement can be found.
Asking whether the stock is worth investing in, in any wording, counts as a full
request. Any other request limited to particular questions or topics gets a note that
says it is not a full investment judgment. The [company investment judgment](references/research-notes.md#company-investment-judgment)
has the rules.

Use
[industry-research](skills/industry-research/SKILL.md) to start or continue a
quarterly market study, review an earlier outlook against released data,
or cite eligible market findings in issuer research. Given an Obsidian vault,
the default study path is `investing/industries/<market>/`. Each calendar
quarter is one note that also holds the findings on individual companies, with
material changes recorded in the affected sections.

Use [technical-analysis](skills/technical-analysis/SKILL.md) to analyze one U.S.
stock from completed daily bars. It can fetch the latest data or replay a local
snapshot with evidence for a historical cutoff. Each report shows distinct
three-week, three-month, and one-year outlooks with actual evidence and outlook
dates. Saving writes one note and one SVG chart; the raw price snapshot is kept
only on request.
Offline technical analysis uses Python 3.11+ and the standard library. The
skill describes an isolated setup for live stock-price acquisition.

## Saved research

The quarterly skills save one ordinary Obsidian note per quarter directly in the
company or industry folder. The cited official documents of the company or market
studied and data files a reader can use, up to 5 MB each, go in `data/<YYYYQq>/` beside it. The next
quarter continues from them, including quarters saved earlier as several notes.
A new note opens with its conclusion in a summary box and a table of contents, cites
sources by number and ends with a numbered source list. Notes saved in the earlier form
keep it.

After writing or updating a note, the skill asks a second AI reader to check it, which
takes about twice the time and cost. The check is often skipped unless your request
allows subagents (separate AI helpers): add 「你可以使用 subagent」 (you may use subagents)
to enable it. The reply says when it was skipped, and so does the note's method section.

[Research notes](references/research-notes.md) defines the files, note form,
forecast comparison and update rules; [research paths](references/research-paths.md)
defines the folders. Research saved by earlier versions stays readable, and
updating the plugin never changes it. Saving does not keep earlier versions, detect altered originals
or coordinate two runs on the same study.

## Run directly

The SEC acquisition commands below use Python 3.11+ and the standard library.
Live SEC acquisition uses the operator or organization name
and contact email saved in the private local file
`~/.config/obsidian-finance/sec-contact.json`. The us-equity-research skill asks for these
values in the current conversation when live acquisition first requires them. `acquire.py` accepts
`--setup-contact` with a separate non-echoing stdin JSON payload containing
the `name` and `email` fields. See the [SEC acquisition guide](skills/us-equity-research/references/sec-acquisition.md)
for setup and failure handling. Requests send the contact and public issuer
request to SEC. Local analysis does not require a contact.

Direct callers of the retired CLI path need to update it to the bundled path
below. The options, saved contact and output format are unchanged.

From the repository root:

```sh
python3 obsidian-finance/skills/us-equity-research/scripts/acquire.py \
  --ticker AAPL \
  --fiscal-quarter 2024Q3 \
  --output-dir /private/tmp/sec-data-sample
```

`YYYYQq` selects the company's fiscal quarter. Without `--as-of`, the data
cutoff is the UTC acquisition date and `mode` is `retrospective`; add
`--as-of 2024-08-15` for an explicit `historical` data snapshot. Both summary
and manifest record `effective_cutoff` and the source-bound `resolution`.
These are data-acquisition dates, not investment-assessment dates. Market,
macro and other research dimensions may need different observation periods
and their own assessment cutoff; this operation does not acquire them.

The compatible observation-end range entry still requires all three dates:

```sh
python3 obsidian-finance/skills/us-equity-research/scripts/acquire.py \
  --ticker AAPL \
  --period-start 2024-01-01 \
  --period-end 2024-12-31 \
  --as-of 2024-12-31 \
  --output-dir /private/tmp/sec-data-sample
```

The explicitly requested output root may be created when its direct parent
already exists. Each invocation creates a new `sec-run-*` directory; existing
research and previous runs remain unchanged. stdout is one JSON summary;
stderr carries progress. Missing identity or invalid input returns exit 64
before any request.
Quarter and date-range selectors cannot be mixed.

### Insider filings

`insider.py` reads every insider transaction report (Form 4) and amendment (4/A)
about a company that SEC published in a chosen period. It uses the same saved
contact, set up through `acquire.py`, and sends it only to SEC.

```sh
python3 obsidian-finance/skills/us-equity-research/scripts/insider.py \
  --ticker NVDA \
  --from 2025-08-27T16:00:00-04:00 \
  --as-of 2025-12-03 \
  --output-dir /private/tmp/sec-insider-sample
```

All four options are required. `--from` and `--as-of` each take a plain date or a
time with an offset. A plain date is compared with SEC's filing date and is
included. A time is compared with the publication time; the start is excluded and
the cutoff included.

Exit codes are 0 `complete`; 2 `partial`, when some filings or part of SEC's list
could not be read; 3 `empty`, when the complete list has no filing about the
company in the period; 1 `failed`, when SEC's main list or the company's identity
was unavailable or output could not be written; and 64 for a contact, input or
destination error, before any request. The
[insider filings guide](skills/us-equity-research/references/sec-acquisition.md#insider-filings)
explains the output. The two sections below describe `acquire.py` only.

## Fiscal-period evidence

Companyfacts `fy/fp` labels only nominate original 10-Q/10-K primary documents
whose accession and observation endpoint match submissions `reportDate`.
Quarter identity requires the primary document's same-context inline-XBRL
DEI declarations for fiscal year, fiscal period, period endpoint and issuer CIK.
The resolution retains original accession/filing date, literal period end,
declarations/context references and source URL/hash/retrieval time. It does not
guess a quarter start, use calendar months or today's fiscal-year end.

Supported period-end formats are ISO `YYYY-MM-DD` and the inline transformation
`date-monthname-day-year-en` (for example, `June 29, 2024`). Unsupported
transforms, missing or contradictory declarations, ambiguous originals and
unavailable eligible primary documents return `FISCAL_PERIOD_UNRESOLVED` /
exit 1, with raw diagnostics but no eligible dataset or completion marker.
Declaration context matching checks `contextRef` agreement, not full XBRL
context semantics. Primary-document basenames accept only letters, digits,
underscores and hyphens followed by `.htm` or `.html`.

Quarter mode selects observations with exactly the resolved end date while
preserving their original start dates and versions. Q4 binds an original 10-K's
`FY` endpoint; annual/YTD values remain annual/YTD, without Q4 subtraction.

## Data and status

Each finalized usable run contains:

- `manifest.json`: request, issuer, per-source URLs, retrieval timestamps,
  raw payload hashes, errors, limitations and output paths.
- `raw/tickers.json`, `raw/submissions.json`, `raw/companyfacts.json` and
  `raw/archives/`: acquired responses saved verbatim when available. Quarter
  requests also retain candidate `raw/primary-<accession>.html` documents.
- `eligible-facts.json`: observation rows with taxonomy, concept, unit, value,
  duration/instant dates, accession, filed date and source evidence.
- `filings.json`: 10-K, 10-Q and amendments published on or before cutoff,
  without a lower publication bound.
- `coverage.json`: observed spans, exclusion counts and inventory limitations.
- `completion.json`: actual status of a fully written usable run.

Required-source failures take precedence over empty results. `complete` / exit
0 means eligible facts and all required sources; `partial` / exit 2 means a
required source or archive failed; `empty` / exit 3 means no eligible facts
with all required sources valid, even if filings exist. `failed` / exit 1 means
no trustworthy issuer or usable financial endpoint section, or an output error.
Unresolved fiscal-period identity also forces failed / exit 1 before other statuses.
Source-failed runs may retain a diagnostic manifest and raw evidence but have
no eligible dataset or
completion marker. Output errors may leave unfinished files without that marker;
do not use them as completed data. Retry into a new run.

Observation end dates are filtered inclusively by the requested period; filed
dates are filtered inclusively by cutoff. Missing or invalid publication dates
are excluded; conflicting accession or acceptance-date evidence is quarantined.
Acceptance before the official filing date is valid; preserve both and use the
official filing date for cutoff eligibility. Malformed acceptance timestamps or
acceptance dates after the official filing date remain conflicts.
Unknown inventory accessions retain their filed date and reconstructable SEC
URL with an explicit inventory-absence label. Distinct reported versions remain
distinct; duration start dates preserve annual, year-to-date and shorter facts.

Raw responses are unfiltered latest endpoint evidence, not historical
snapshots. A day cutoff does not establish intraday trading availability.
Observed spans do not establish complete quarterly statements, custom segment
metrics or twenty-year analysis. The acquisition operation provides no quarterly
arithmetic, narrative analysis, investment recommendations or automatic note
updates.

## Development and provenance

With pytest already available, run from the repository root:

```sh
python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider
```

pytest is a development-only dependency. Use an isolated project environment
if setup is needed; do not install into conda base. Offline synthetic-response
tests exercise the pipeline; they do not establish live SEC access or host
execution. See [PROVENANCE.md](PROVENANCE.md) and [LICENSE](LICENSE) for the
attributed narrow extraction and retained source license.

The [quarter replay evidence](../docs/loom/2026-11-15-finance-sec-baseline/evidence/quarter-replay.md)
separately records a real-payload offline replay and one live CLI acquisition.
Neither establishes installed-host skill execution or complete financial research.
