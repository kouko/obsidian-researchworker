# SEC data acquisition

Acquire a dated, source-linked data package of public U.S. issuer filing
metadata and reported financial observations. For quarterly research, load this
reference only when eligible saved evidence is insufficient for the requested
work. Use Python 3.11 or later. The [plugin guide](../../../README.md) also
documents the direct CLI, selectors, outputs and status codes.

## Run the operation

Obtain the ticker, company fiscal quarter `YYYYQq` and an explicit output
directory. An optional `--as-of YYYY-MM-DD` limits publication eligibility;
without it the UTC acquisition date becomes the recorded retrospective data
cutoff. A requested historical snapshot uses an explicit cutoff, never a guessed
quarter-end or original-filing-date cutoff. Ask only for missing inputs.

The compatible alternative accepts an inclusive observation end-date range with
`--period-start`, `--period-end` and required `--as-of`. Do not mix quarter and
range selectors. All explicit dates are ISO dates; future cutoffs are invalid.

Resolve `scripts/acquire.py` relative to the loaded us-equity-research skill directory, then run
it with Python 3.11 or later. The runtime uses only the standard library.
Use the host-provided skill directory when available; for example,
`CLAUDE_SKILL_DIR` is a Claude-specific path aid, not a portable requirement.
Replace `<skill-directory>` below with the actual loaded directory:

```sh
python3 '<skill-directory>/scripts/acquire.py' \
  --ticker AAPL \
  --fiscal-quarter 2024Q3 \
  --output-dir /private/tmp/sec-data-sample
```

### Configure contact on first use

Run acquisition first. The script checks the private contact file before
creating output or sending a request. When it reports `SEC_CONTACT_REQUIRED`,
ask for the genuine operator or organization name and contact email in the
current conversation. Explain that the script saves both locally in
`~/.config/obsidian-finance/sec-contact.json` for later acquisitions and sends
both to SEC in the request header. The host may retain the conversation and
tool input. Requests identify the public issuer and do not include private
vault data. For quarterly research, if the user declines or leaves the request
unanswered, follow the [SEC contact](../SKILL.md#sec-contact) rule.

Use the same script in a setup-only invocation. Pass a JSON object with
`name` and `email` fields as a separate input payload:

- If the host supports non-echoing piped stdin, invoke `--setup-contact` and
  pass the object through that pipe.
- In Codex with `exec_command` and `write_stdin`, start the script with
  `--setup-contact --terminal` and `tty: true`. Wait for
  `READY_FOR_SEPARATE_INPUT` and a session ID. That marker confirms echo is
  disabled. In a distinct `write_stdin` call to the same session, send the
  JSON as one line followed by a newline within 60 seconds. Codex may retain
  the contents of that tool input.

Never put the values in shell text, arguments, environment variables,
heredocs, echoed terminal input or user-facing status. If the host cannot
provide a supported input channel or the terminal never signals readiness,
report the limitation without sending or echoing the values. Never invent,
reuse or discover contact details on the user's behalf.

After the script reports `configured`, continue the original acquisition.
Later runs use the saved file automatically. On `SEC_CONTACT_INVALID`, ask
only for the correction without repeating the prior values. On
`SEC_CONTACT_UNUSABLE` or `SEC_CONTACT_SAVE_FAILED`, report the file repair or
write-permission problem without asking the user to reenter the same contact.
On `SEC_CONTACT_INPUT_UNAVAILABLE`, report the input channel problem without
claiming the profile was saved. The dedicated
profile directory must be a real directory at its configured location.

`acquire.py` covers only 10-K and 10-Q filings and companyfacts. For insider
transactions use the command under [Insider filings](#insider-filings). Read 8-K exhibits,
such as the press release or CFO commentary, on the issuer's site, or on the SEC
filing page only when the SEC contact rule allows using SEC.

For quarterly research, use a temporary folder outside the vault. Then copy only
the cited filings and exhibits that the
[research notes](../../../references/research-notes.md#files) convention allows into
`data/<YYYYQq>/` in the company folder, under readable names. An update
to a quarter saved as several notes uses that quarter's own `data/` instead.
For a standalone download, use the user's requested destination. The destination's
direct parent must already exist;
each invocation creates a distinct run directory and preserves previous output.
Never point the script at the user's vault or install packages into conda base.

## Interpret the result

Read the single JSON summary on stdout; progress is on stderr. Report its
status, run path, eligible observation and filing counts, source errors and
relevant limits in the conversation language:

- `complete` / exit 0: eligible observations and all required sources acquired.
- `partial` / exit 2: a required source or archive failed; usable evidence may remain.
- `empty` / exit 3: all required sources acquired but no eligible financial observations.
- `failed` / exit 1: inspect the error; no usable completed eligible dataset.
- exit 64: resolve the contact, request or destination error before retrying.

For quarter requests report `resolution`, `mode` and `effective_cutoff` from
the result. `FISCAL_PERIOD_UNRESOLVED` forces failed / exit 1, retaining raw
diagnostics without an eligible dataset or completion marker. Explain the
missing/contradictory evidence instead of choosing a calendar quarter.

Quarter identity uses the original 10-Q/10-K primary filing's same-context DEI
fiscal-year, fiscal-period, period-end and issuer declarations. Companyfacts
`fy/fp` only nominate accession/reportDate-matched candidates. The source URL,
hash, retrieval time, context references, original accession and official filing
date remain in the resolution. Period dates support ISO or the English
`date-monthname-day-year-en` inline transform; unsupported transforms fail
unresolved. Context matching verifies `contextRef` agreement, not complete XBRL
context semantics. No fiscal calendar or quarter start is guessed.

Inspect `manifest.json` and `coverage.json` for evidence and exclusions. Only
`eligible-facts.json` and `filings.json` are filtered analytical inputs.
`raw/` contains unfiltered latest endpoint responses, including later data;
retain it as evidence, not as an eligible historical snapshot.
`CONTACT_REFLECTED` means a response was withheld because it matched contact
data. A matching short name alone does not establish why it appeared. For
single-character names, the check matches complete values to avoid confusing
an ordinary letter in a sentence with a name.
Quarter requests also retain candidate primary-filing HTML. Quarter facts use
exact resolved end-date matching; the filing inventory still includes eligible
10-K/10-Q versions across acquired history, without a lower publication bound.

`completion.json` records a fully written complete, partial or empty run and its
actual status. An absent marker means the directory cannot be treated as a
finished usable package. A failed manifest may remain for diagnostics. Retry
only after explaining the concrete failure, into a fresh run.

Preserve distinct reported versions and duration start dates. A day cutoff
does not prove availability before a trading session. Observed spans do not
establish complete quarterly statements, custom metrics or twenty-year
research coverage. Treat the resulting package as evidence for subsequent
analysis, with any missing dimensions reported separately.
Q4 selects an original 10-K's FY endpoint; it does not derive a standalone Q4.
Acceptance before official filing date is allowed; official filing dates govern
publication cutoffs, while malformed or impossible chronology stays excluded.
The acquisition cutoff is not a recommendation date or a universal freeze on
later market/macro research; that research and its assessment timing are outside
this operation.

## Insider filings

`scripts/insider.py` reads every Form 4 and amendment (4/A) about the company that SEC
published in a period:

```sh
python3 '<skill-directory>/scripts/insider.py' --ticker NVDA \
  --from 2025-08-27T16:00:00-04:00 --as-of 2025-12-03T23:59:59-05:00 \
  --output-dir /private/tmp/sec-insider-sample
```

All four options are required. `--ticker` and `--output-dir` work as above. `--from` and
`--as-of` each take one of two forms:

- A plain date is compared with SEC's filing date, and that day is included.
- A time with an offset is compared with the publication time: SEC's acceptance time, or
  00:00 U.S. Eastern on the filing date if later. The start is excluded and the cutoff
  included. Pass a note's cutoff time this way, without converting it to a date.

The command uses the same saved contact, and the same
[SEC contact](../SKILL.md#sec-contact) rule applies. On an `SEC_CONTACT` error, follow
[Configure contact](#configure-contact-on-first-use), which uses `acquire.py`. Never open
or download Form 4 documents by hand, including those the command could not read.

Each run creates its own `insider-run-*` directory: `insider-filings.json` holds the
filings read, `raw/form4/` their original XML, and `manifest.json` the sources. The JSON
summary on stdout gives `status`, `counts`, `unread` and `errors`:

- `complete` / exit 0: every listed filing in the period was read.
- `partial` / exit 2: `unread` lists each filing that could not be used, with its date and
  reason. Entries in `errors` mean that part of SEC's list failed, so filings may be missing.
- `empty` / exit 3: the list is complete and has no filing about this company in the period.
- `failed` / exit 1: SEC's main list or the company's identity was unavailable, or the
  output could not be written. This says nothing about whether filings exist.
- exit 64: correct the contact, input or destination error in `error`.

Retry once after `failed`, or after `partial` when a `code` in `unread` or `errors` is
`HTTP_ERROR`, `RATE_LIMITED` or `SOURCE_UNAVAILABLE`. Do not retry for other reasons, such as
no XML document or an unexpected structure, because a retry is not expected to change them.
Record what is still unread or missing in the note and continue.

When reading `insider-filings.json`:

- **Kind.** `purchase` (code P) and `sale` (S) can be open-market or private, so do not
  call them open-market trades unless the form's notes say so. `tax_withholding`, `grant`,
  `option_exercise`, `gift` and `other` are other changes, not purchases or sales.
  Derivative rows are separate.
- **People.** `owners` lists everyone on the form. Count its transactions once, however
  many names it has.
- **Holdings.** `shares_owned_after` covers only that row's direct or indirect ownership
  line, named in `ownership_through`. It is not the person's total.
- **Price.** `not stated` means the form gives none. Never write it as zero; give the
  form's footnote when it has one.
- **Amendments.** `original_submission` dates the original. `original_in_period` is `false`
  when it is outside the period and `null` when that cannot be determined. The command
  gives no totals because an amendment can repeat the original's rows; do not add the
  two together.
- **Plan.** `plan_10b5_1` is `true` when the form marks a pre-arranged Rule 10b5-1 trading
  plan, `false` when it marks none, and `null` when it lacks the mark.

Write the findings in the note as readable text or a table: who traded and their role, the
date, kind, shares, price, holding left on that ownership line and any plan mark. Keep the run directory outside
the vault, and save only the originals the note cites, as
[Files](../../../references/research-notes.md#files) allows.
