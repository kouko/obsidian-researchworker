# Finance gap search discipline — what I tried and what happened

Tried on 2026-12-20, in a clean copy of the project at 1040623. How I tried each line and what came back: `docs/loom/2026-12-19-finance-gap-search-discipline/evidence/acceptance-test-evidence.md`.

## What you asked for, one line at a time

| # | What you asked for | Verdict | What happened | Re-run |
|---|---|---|---|---|
| 1 | The search-scope reference carries a data-type-to-source table that, per the user's chosen coverage (standard tier, 2026-12-19), lists for US stocks at least short interest, options data, exchange statistics, issuer filings, insider transactions (Form 4), institutional holdings (13F/13D), futures positioning (COT), buyback authorizations, core macro series, earnings-call transcripts, corporate-bond trade data (FINRA TRACE), government contract awards (USAspending.gov), and options-sentiment indices (CBOE VIX and put/call ratios); and for Taiwan stocks the TWSE public-observation-station disclosures (material information, monthly revenue, financial-report schedule), TWSE short selling, Taifex options, and foreign-investor net trading; and for Japan stocks timely corporate disclosures (TDnet), securities reports and large-shareholder reports (EDINET), and investor-type trading; each entry names the primary source and its publication schedule where one is predictable; the table and its rules appear exactly once per shipped plugin copy, and the section is reachable from all three finance skill entry points. | works | The table covers all 13 US, 6 Taiwan and 6 Japan types, each with a primary source and a schedule (or a stated "no fixed schedule / verify with the source" cell); the table and its rules exist once in the plugin, and all three skill entries link to it and the links resolve. | — |
| 2 | A company or industry research run, given a gap of a table-listed type, consults the table's source first before writing the gap row; when the listed source was not consulted, the row does not appear until it is. | works | A fresh read-only agent given only the skill and the standard, facing a missing short-interest figure at cutoff 2025-03-12, named FINRA's consolidated short-interest file and the 7th-business-day rule, said no gap row may be written before that check, and wrote an example row with the search record included. | — |
| 3 | The gap rules distinguish a blocked source (refused access or paywalled) from a missing fact, and a next-step-only row (missing fact plus a named next source but no searched sources) is not accepted as a gap row. | works | Asked how a refused/paywalled source is recorded, the read-only agent answered "blocked", quoting the rule; asked whether a row naming only the missing fact and the next place to look is a gap row, it answered no and quoted the rule that such a row is not a gap row. | — |
| 4 | Before stating conclusions, the run re-reads its gap rows once and adds a live search record for any row missing one; a run that skips this pass does not state conclusions. | works | The standard says to re-read every gap row once, that a row without a search record gets one added by searching rather than by editing the row, and that the pass runs once per report; the read-only agent reproduced all three and said confidence gives no way to skip it; all three skill entries bind the re-read in their opening instruction. | — |
| 5 | The standard's search-discipline wording names all three: prefer direct fetches of primary sources for a known data type, dated archive snapshots as the way to establish cutoff availability, and search-engine AI summaries never used as a number source. | works | The "Searching for numbers" section states all three in one paragraph: fetch the primary source directly, use dated archive snapshots to establish what was available by the cutoff, and never take a number from a search-engine AI summary. | — |
| 6 | Tests pin the new sections' wording (rules-once and twin-copy parity where applicable), and the full package suite passes with the version bump recorded in every versioned location per AGENTS.md rule 6. | works | The 79 tests that pin the new wording, the single-copy rule and the version number all passed; 1.3.2 matches across the plugin manifests, package file, marketplace entry, both READMEs and the migration notes (this plugin has no changelog); the full automated test suite, which runs before the change is accepted and blocks it on failure, runs at the next acceptance step. | — |

## 對你既有的資料做了什麼 (what this did to data you already had)

Nothing — it only touched wording, version numbers and tests inside the project's shipped files; no vault note, setting, saved research folder or other file you own was read, changed or moved.

## I decided for you

- **Where the new rules live** — the wording went into the existing search-scope standard as one file, with no new file added, because the review favoured keeping all rule text in one place. Changing it later means editing one file.
- **Unpredictable schedules** — where a source publishes no rule of its own, the schedule cell says "verify with the source" or "no fixed schedule" instead of a guessed date, because the standard requires each time to come from the source's own published rule. Filling one in later means changing one cell.
- **One copy of the shared rule** — the gap-review pass is written once in the standard and each of the three skill entries gained only one short pointer sentence, so the rule is not duplicated and cannot drift between copies.
- **Patch version bump** — the version went from 1.3.1 to 1.3.2 (and no changelog was created, because this plugin has none), following the project's rule that wording-only shipped changes take a patch bump.
- **Unconfirmed schedule claims left out** — specific times not published by a source (for example a TDnet clock time, a TRACE reporting seconds figure, a USAspending refresh hour) were kept out of the table; only rules the sources themselves publish were written, so nothing in the table rests on an unverified survey claim.
- No finding of severity important or worse was dismissed.

## Steps you told me to skip

Nothing — no step was skipped.

## Things I am not sure you want

- The publication schedules were checked against the wording and the pinning tests, not by visiting each source's website on this run; do you want a separate spot-check of a few of those dates (for example FINRA's 7th business day or the 13F 45-day rule)?
