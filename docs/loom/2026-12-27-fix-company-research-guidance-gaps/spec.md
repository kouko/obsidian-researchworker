# Fix company research saving, insider filings and trend labels — spec
intent: 2026-12-27-fix-company-research-guidance-gaps@d0910f2
confirmed-behavior: 2026-12-28 @f7f8feb
pre-build-review: required — the change sends the saved SEC contact in a new kind of request and changes a published signal

## Requirements

REQ-1 — Saving in stages or as a whole
  WHEN a user runs U.S. company, Taiwan company or industry research, the skill's instructions shall let the note be saved in stages or as a whole once ready, shall not require a separate write per section, and shall keep creating the unfinished note first with its in-progress marker → Acceptance #1

REQ-2 — Insider filings for a date range
  WHEN U.S. company research needs insider transactions and an SEC contact is saved, the finance plugin shall read every Form 4 and Form 4/A about the company that SEC published after the start and no later than the cutoff, shall request no filing published after the cutoff, and shall never show the contact in a command, output or saved file. A start or cutoff that is a time with an offset is compared with each filing's publication time, the later of its acceptance time and 00:00 U.S. Eastern on its filing date (start exclusive, cutoff inclusive); a plain date is compared with SEC's filing date, inclusive at both ends. For each filing it shall report the filing date and acceptance time, every reporting person with their role, and for each transaction its date, kind, acquired or disposed direction, shares, price, whether ownership is direct or indirect and through what, and the holding on that ownership line after it. It shall report a price the form does not give as not stated, never as zero; count a form without transactions as read with none; separate purchases and sales from tax withholding, grants, option exercises, gifts and other changes; mark each amendment with the original's submission date; and list every filing it could not read with the reason. The research note shall state the period covered, any filing not read, and any amendment whose original is outside the period → Acceptance #2

REQ-3 — Trend labels need price and averages to agree
  The technical analysis skill shall report `strong_bullish` when close > SMA20 > SMA50 > SMA200, otherwise `bullish` when close > SMA50 > SMA200, `strong_bearish` when close < SMA20 < SMA50 < SMA200, otherwise `bearish` when close < SMA50 < SMA200, `n/a` when a needed value is missing, and `neutral` in every other case including ties, and shall document each condition → Acceptance #3

REQ-4 — Other behavior is preserved
  The finance plugin shall keep every other indicator value and signal unchanged, keep the existing 10-K, 10-Q and companyfacts download behavior, pass the complete package tests, and record one new version consistently in every version location → Acceptance #4

## Design decision

- Point the three skills' order of work at the saving rule in `research-notes.md` instead of restating it. `agent-decided` — the convention already says a write per section is optional; the copies caused the contradiction.
- Ship a new command, `us-equity-research/scripts/insider.py` (`--ticker`, `--from`, `--as-of`, `--output-dir`), instead of written instructions only. `agent-decided` — SEC requires a contact in the request header and the skill forbids placing it in commands, so instructions alone leave no compliant way to request a filing.
- Reuse `sec_client.acquire` through one optional argument, so requests keep its rate spacing, retries, redirect refusal and contact-reflection check; that mode skips companyfacts and archive pages that end before the start date. `agent-decided` — a second HTTP path would duplicate the privacy checks.
- Read the raw XML by dropping the `xsl…/` folder from `primaryDocument`. Refuse a document name with any other path, and refuse XML with a DTD or entity declaration. `agent-decided` — the listed path returns rendered HTML; remote names and XML are untrusted.
- Exclude a filing whose XML issuer is another company and count it. `agent-decided` — a company's own list also holds filings it made as an owner of other companies.
- Report code P as purchase and S as sale, both described as open-market or private, F as tax withholding, A as grant, M as option exercise, G as gift, and any other code as other with the code kept. Keep derivative rows separate. `agent-decided` — the SEC definition of P and S covers both markets.
- Report the 10b5-1 plan mark when the form has it, and the footnotes attached to a transaction. `agent-decided` — both change how a sale reads.
- Give no summed totals. `agent-decided` — an amendment can repeat the original's rows, so a sum could double count.
- Use the statuses and exit codes of `acquire.py`: complete 0, partial 2, empty 3, failed 1, input or contact error 64. `empty` requires a complete list with no filing about this company in the period. An unread filing or a failed archive page is `partial`, even when no filing was read. `failed` means the main list or company identity was unavailable. `agent-decided` — one vocabulary for both commands, and an outage never looks like no filings.
- Let `--from` and `--as-of` take an ISO date or an ISO time with an offset. A time without an offset is an input error, and a future cutoff is judged by the instant or the U.S. Eastern date. When a filing's acceptance time is unusable and its filing date cannot settle which side of a timed boundary it falls on, list it as unread without requesting it. `agent-decided` — SEC dates are U.S. Eastern, so converting a Taipei date by hand could admit later filings.
- In research, start at the previous saved quarter's exact cutoff time. When that note does not state complete insider coverage, start at its earliest unread or uncovered date, or at the first day of its fiscal quarter when it states no coverage. With no previous quarter, start on the first day of the researched fiscal quarter. `agent-decided` — otherwise same-day filings and filings the previous note left unread would be lost.
- Use `close > SMA50 > SMA200` and its mirror for the plain labels. `agent-decided` — it tolerates a short pullback below SMA20, rejects a rebound under a falling long-term structure, and makes the documented `bearish` value reachable.
- Bump the indicator logic tag to `v1.18.0` and the plugin to 3.4.0. `agent-decided` — AGENTS.md rule 6 maps a new capability to minor.

## Alternatives considered

- Instructions only, listing filings from the saved `raw/submissions.json`: rejected, because the filings themselves cannot be requested without exposing the contact.
- Only stop `bullish` when close is below both SMA20 and SMA50: rejected, because a rebound with SMA50 below SMA200 would still be bullish and `bearish` would stay unreachable.
- Add Form 4 to every `acquire.py` run: rejected, because it would slow downloads that do not need it.
- Cap the number of filings read: rejected, because the note would again cover an arbitrary part.

## Current state evidence

- Forward: `obsidian-finance/skills/us-equity-research/SKILL.md` "Order of work" step 4, `obsidian-finance/skills/tw-equity-research/SKILL.md` line 23 and `obsidian-finance/skills/industry-research/SKILL.md` line 26 require a write per section; `obsidian-finance/references/search-scope.md` "Data sources" requires Form 4.
- Reverse: `obsidian-finance/skills/us-equity-research/scripts/acquire.py` `run` calls `sec_client.acquire`; `obsidian-finance/skills/technical-analysis/scripts/ta_compute.py` `compute` calls `trend_alignment`.
- Error: `obsidian-finance/skills/us-equity-research/scripts/sec_client.py` `get` records failures per source without exception text and withholds a response that reflects the contact.
- Data: one NVIDIA run listed 558 Form 4 and 4/A rows, 41 of them filed 2025-07-28 to 2025-12-03; the previous test read 6. Of the 558, 552 were accepted between 20:00 and 02:59 UTC. Documents are named like `xslF345X05/wk-form4_*.xml`.
- Boundary: `obsidian-finance/skills/technical-analysis/scripts/ta_client.py` `trend_alignment` changes; other indicators, investment conditions, other markets' insider trades and existing notes do not.

## UI flows

### Saving a research note

| case | what the user does | what they see |
|---|---|---|
| in progress | asks for company or industry research | an unfinished note marked `Update in progress`, then content added in stages or at once |
| success | waits for it to finish | the finished note without the marker |
| error or interruption | the research stops midway | the note still marked unfinished with the sections left to do; asking again continues it |
| empty | nothing new affects the questions | the note unchanged, and a statement of what was checked |

### Insider filings in U.S. company research

| case | what the user does | what they see |
|---|---|---|
| success | asks for U.S. company research | the period covered, who bought or sold, date, shares, price, the holding left on that direct or indirect ownership line, and whether a pre-arranged plan was marked; tax withholding, grants, exercises and gifts are listed as other changes |
| several people on one filing | asks for U.S. company research | each transaction once, with all their names |
| price not given | asks for U.S. company research | "not stated", with the form's own note when it has one |
| correction | asks for U.S. company research | the correction marked with the original's date, and a remark when the original is outside the period |
| previous note missed filings | asks for the next quarter | a period that starts early enough to include what the previous note left unread |
| in progress | waits for SEC | progress with the number of filings read so far |
| empty | no insider filing exists in the period | a statement that none was found for that period, given only when the list is complete |
| partly read | some filings fail or are not readable | the filings read, plus the number, dates and reasons of those not read; asking again retries |
| list incomplete | an older part of the SEC list fails | a statement that filings may be missing for the period; asking again retries |
| SEC unavailable | the list cannot be downloaded | insider transactions marked as not obtained with the reason; asking again retries |
| no contact | no SEC contact is saved | the existing request for a name and email; nothing is sent to SEC until it is given |

### Trend label

The result is immediate; there is no waiting state.

| case | what the user does | what they see |
|---|---|---|
| success | supplies at least 200 usable daily prices | one label by the conditions in REQ-3 |
| mixed | price and averages disagree, or two are equal | `neutral` |
| empty or error | supplies too few or unusable prices | `n/a` with the existing warning; they can supply a longer history |
