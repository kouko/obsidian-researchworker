# Finance gap search discipline
originator: kouko
kind: engineering
needs-design: no — wording-only changes to shipped references and skill flow text; no user-visible surface changes
evidence: [obsidian-finance/references/search-scope.md, docs/loom/2026-12-18-finance-research-search-scope/evidence/acceptance-test-evidence.md]
status: confirmed 2026-12-19
intent_confirmed_sha: 52739ce
publication: automatic — authorized 2026-12-19 by kouko

## Problem

The search-scope standard now requires a search record behind every gap, and
an acceptance test proved the standard works: 23 of 27 gap rows carried one.
But one row failed the way the standard cannot catch by wording alone: the
technical-analysis note listed "options prices and short interest at the
cutoff" as a gap without naming any searched source, although both were
publicly available at the 2025-03-12 cutoff (FINRA publishes consolidated
short interest on the 7th business day after settlement, so the 2025-02-28
file was out on 2025-03-11; the option chain was live on the quote site that
day). The research agent did not know where those data types live, so it
declared a gap for data that was findable — an uninformed declaration, not a
missing record. A later investigation also showed the general search
channel is unreliable for numbers: engine AI summaries returned a wrong
short-interest figure and an embedded command, while the real data came from
fetching the primary file and an archived page. Users who read these reports
get conclusions deferred on data they could have had.

## Proposed outcome

Finance research runs that reach a data gap treat known data types by their
authoritative sources instead of declaring them missing: a table in the
search-scope standard maps common data types (short interest, options,
exchange and filings data, and similar) to their primary homes and
publication schedules, and a gap for a listed type may be declared only
after checking those homes, including computing whether the data should
already be published by the cutoff. Gap rows must name what was searched,
with a result: the next-step-only shape (a row naming only where to look
next) no longer counts as a gap row, and a source that is blocked (refuses
access or is paywalled) is recorded as blocked, not as missing. Before
stating conclusions, the run re-reads every gap row once: a row without a
search record gets one added live, by searching, not by editing the row to
look compliant. The standard also names how to search numbers: prefer
direct fetches of primary sources, use dated archive snapshots to establish
what was available by the cutoff, and never take a number from a
search-engine AI summary.

## Acceptance

1. The search-scope reference carries a data-type-to-source table that,
   per the user's chosen coverage (standard tier, 2026-12-19), lists for
   US stocks at least short interest, options data, exchange statistics,
   issuer filings, insider transactions (Form 4), institutional holdings
   (13F/13D), futures positioning (COT), buyback authorizations, core
   macro series, earnings-call transcripts, corporate-bond trade data
   (FINRA TRACE), government contract awards (USAspending.gov), and
   options-sentiment indices (CBOE VIX and put/call ratios); and for
   Taiwan stocks the TWSE public-observation-station disclosures
   (material information, monthly revenue, financial-report
   schedule), TWSE short selling, Taifex options, and foreign-investor
   net trading; and for Japan stocks timely corporate disclosures (TDnet),
   securities reports and large-shareholder reports (EDINET), and
   investor-type trading; each entry names the primary source and its
   publication schedule where one is predictable; the table and its rules
   appear exactly once per shipped plugin copy, and the section is
   reachable from all three finance skill entry points.
2. A company or industry research run, given a gap of a table-listed type,
   consults the table's source first before writing the gap row; when the
   listed source was not consulted, the row does not appear until it is.
3. The gap rules distinguish a blocked source (refused access or paywalled)
   from a missing fact, and a next-step-only row (missing fact plus a named
   next source but no searched sources) is not accepted as a gap row.
4. Before stating conclusions, the run re-reads its gap rows once and adds
   a live search record for any row missing one; a run that skips this pass
   does not state conclusions.
5. The standard's search-discipline wording names all three: prefer direct
   fetches of primary sources for a known data type, dated archive
   snapshots as the way to establish cutoff availability, and search-engine
   AI summaries never used as a number source.
6. Tests pin the new sections' wording (rules-once and twin-copy parity
   where applicable), and the full package suite passes with the version
   bump recorded in every versioned location per AGENTS.md rule 6.

## Constraints

- user-decided — the table uses the standard coverage tier (US stocks plus
  Taiwan stocks; industry-specific series stay on the grow-as-you-hit
  mechanism, not the initial table), confirmed 2026-12-19 by kouko (「B＋好」).
- user-decided — Japan coverage added to the table (2026-12-19 kouko:
  「日股也納入」).
- user-decided — all four US corroborating types added to the table
  (earnings-call transcripts, FINRA TRACE, USAspending.gov, CBOE VIX and
  put/call ratios), confirmed 2026-12-19 by kouko (「全加」).
- This change amends the shipped search-scope standard and skill flow
  wording; it adds no script, no data fetcher, and no new file beyond what
  tests require.
- Existing rules stay: cutoff, source-retention, continuation, vault-clue
  and public-sources rules keep their current wording boundaries; this
  change only extends the gap rules and adds the table and review pass.
- Publication schedule knowledge in the table must be verifiable from the
  source's own published rules (for example FINRA's stated release
  schedule), not invented.
- The five-category company search scope and the industry-study scope stay
  as they are; this change does not widen what must be searched, only how
  gaps for known types are handled and verified.
- Tests follow the repo's existing patterns: wording pins in the finance
  test package, behavioural coverage reusing the existing adversarial
  test files.

## Value case

Engineering value is obvious (acceptance evidence showed the failure
twice); omitted per intent vocabulary for engineering intents with obvious
value. No product principles conflict: nothing here deletes, rewrites or
migrates user data.

## Out of scope

- The mandatory filled "searched" column in gap tables (the #3 proposal):
  deferred to the research-storage rework that will rewrite the same note
  templates; it changes what produced notes look like, this change does not.
- Rewriting or migrating any existing note; the storage rework owns that.
- Widening the required search categories, lowering the cutoff discipline,
  or adding automated data-fetching scripts or subscriptions.
- Any change to non-finance skills, or to how topics under
  investing/research/ are stored (governed by the previous change).

## Open questions

- none
