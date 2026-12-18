# Finance research search scope — acceptance test evidence

Tried on 2026-12-18, in a clean copy of the project at da1daae (branch
feat/2026-12-18-finance-research-search-scope).

## Setting

- The isolated rerun vault was produced earlier in this acceptance flow and was
  NOT rerun during this inspection (station instruction). Path:
  /private/tmp/claude-501/s/495836311138/scratchpad/vault
- Contents inspected: NVDA FY2025Q4 company study (overview, seven numbered
  reports, market-claims note, 50 source records under
  investing/assets/stocks/us/nvda/cycles/2025Q4/data/sources/) and the
  semiconductor industry study for calendar 2024Q4 (overview, size-and-share,
  guidance-and-outlook, supply-chain notes plus two company sub-notes) under
  investing/industries/semiconductors/2024Q4/.
- Cutoff under test: 2025-03-12T23:59:59-04:00 (notes carry as_of
  2025-03-12T23:59:59-04:00; industry notes as_of 2025-03-12).

## 1. Acceptance line 1 — five categories of beyond-filings information, all dated on or before the cutoff

- How I tried it: read the `available_at` field of all 50 source records;
  grepped each company report for `data/sources/...` record citations and
  mapped the five required categories to the records and the reports citing
  them; scanned every date appearing in report bodies; spot-checked key
  arithmetic.
- What came back (record id — available_at — citing reports):
  - earnings-call content: nvda-call-q4fy25 — 2025-02-26 (third-party
    transcript) — reports 01, 02, 03, 04, 05, 99.
  - analyst expectations: fool-2025-02-25 — 2025-02-25 (pre-earnings median
    target $175 from 68 analysts, citing WSJ) and yahoo-2025-02-27 —
    2025-02-27T22:00:00+00:00 (post-earnings BofA $200 and a downgrade) —
    reports 05, 99; consensus-versus-outcome table in report 04 (Investing.com
    snapshot dated 2025-02-26/27, cited to yahoo-2025-02-27).
  - peer/competitor: amd-4q24 — 2025-02-04 and avgo-q1fy25 — 2025-03-06,
    plus avgo-call-q1fy25 — 2025-03-06 — reports 03, 05, 99 (peer table in 03
    with quarter-end dates 2024-12-28 / 2025-02-02).
  - supply chain: tsmc-4q24 — 2025-01-16 and tsmc-call-4q24 — 2025-01-16
    (CoWoS "very tight"), msft-dec24 — 2025-01-29, googl-4q24 — 2025-02-04,
    meta-4q24 — 2025-01-29, amzn-4q24 — 2025-02-06, batch-capex — 2025-02-26 —
    reports 02, 03, 04, 05, 99.
  - news/policy: fortune-2025-02-24 — 2025-02-24 (Microsoft lease cancellations,
    TD Cowen), fortune-2025-03-04 — 2025-03-04 (tariff/singapore events,
    unnamed analysts' ≤$5B China-ban estimate), nvda-8k-ifr — 2025-01-17
    (AI Diffusion rule statement), damodaran-2025-01 — 2025-01-17 (equity risk
    premium) — reports 02, 04, 05, 06, 99.
- Date bound: the maximum `available_at` across all 50 records is
  2025-03-12T16:00:00-04:00 (price-nvda, price-benchmarks), inside the cutoff
  23:59:59-04:00. A shell scan of every record's `available_at` produced no
  date later than 2025-03-12.
- Apparent post-cutoff dates explained: 2025-05-15 in reports 03/05/99 is the
  AI Diffusion compliance deadline (event content; the underlying 8-K record is
  available_at 2025-01-17); 2026-01-25 is the fiscal-2026 year end (forecast
  target); 2025-03-13…2030-03-12 in report 99 are the 0-3/3-12/12-60-month
  horizon windows measured from the cutoff. None is a publication date of a
  used source.
- Publication dates are carried per item in the saved source records, in the
  market-claims note (each claim row lists its sources with dates), in the
  industry notes' Date columns, and in several report tables; a few prose
  citations carry the date only through their linked record (disclosed below).
- Arithmetic spot-checks: $322.5B = 105+80+75+62.5; $72.3B = 15.8+14.3+14.4+27.8
  = +68% over 42.9; 35.6/3.9 ≈ 9× and 35.6/4.1 ≈ 9×; memory 72.8/100.8 ≈ 72%;
  170.9/1.171 ≈ 145.9; 170.9/1.030 ≈ 165.9; 165.1/1.789 ≈ 92.3; (75+62.5+105)/
  (52.5+37.3+83.0) = +40%; 10-year yield on 2025-03-12 read from the saved
  benchmark record (data/raw/price-benchmarks.json, series TNX) = 4.318,
  matching the report's 4.32%.
- Evidence: source-record files listed above (each carries `available_at` in
  its front matter and a Limits paragraph); report 03 lines 30-45 and 58-68
  (peer comparison); report 04 lines 55-65 and 106 (consensus, China stress);
  report 05 lines 40-52 and 126 (valuation inputs, analyst targets); report 99
  lines 60 and 103 (sources, counterevidence).

## 2. Acceptance line 2 — every gap names what was searched and what remains missing

- How I tried it: enumerated every row of the seven company reports' "Unresolved
  checks and impact" tables (23 rows) and the industry notes' gap sections
  (guidance note "Evidence still missing" with 4 rows; overview "Pending" with
  4 items; size-and-share "Quality of the demand evidence" statement); checked
  each row for an in-row search record and cross-referenced the overview note's
  "Evidence gaps" list.
- Rows with explicit search records (quoted):
  - 01 row 2: "The 10-K, CFO commentary and call were checked; none discloses it".
  - 02 row 1: "Cloud-company releases, NVIDIA's call and analyst reporting were
    checked".
  - 02 row 2: "The 10-K, CFO commentary and call were checked".
  - 03 row 1: "Company releases, the Broadcom call and market reports were
    checked".
  - 04 row 1: "Web searches for February–March 2025 consensus returned later
    snapshots; two data sites refused access. A dated provider archive would
    resolve it".
  - 04 row 2: "Not found in the filings and call sections reviewed".
  - industry guidance rows 1-4: "Read the buyer releases and TSMC and Broadcom
    calls; none gives it" / "Read NVIDIA 10-K, AMD and Broadcom releases; no
    common denominator" / "semiconductors.org and semi.org refused automated
    access (HTTP 403); dated republished copies used" / "[Fortune, 2025-02-24]
    relays a TD Cowen estimate of 'a couple of hundred megawatts'".
- Counterexample (the one that fails the literal rule): report 06 row 2 —
  "Options prices and short interest at the cutoff | Judging how much of the
  swing was expected or driven by short sellers | Dated options and exchange
  data" — names the missing fact and a next source but no searched sources or
  queries; nothing about options or short interest appears elsewhere in the
  note. Short-interest data for settlement 2025-02-28 was public around
  2025-03-11, so this was findable at the cutoff and needed a search record.
- Same pattern, weaker cases: 05 row 1 ("Buyers' multi-year plans and returns on
  AI services" — the published plans were searched and used elsewhere in the
  run) and 03 row 2 ("AMD or Broadcom segment disclosure" — those releases and
  calls are checked and cited in the same note's comparison tables, but the row
  omits the record).
- Rows whose missing evidence cannot exist by the cutoff (no search possible;
  treated as compliant in spirit, decision disclosed in the report): 01 rows 1
  and 3 (first-quarter FY2026 balance sheet, warranty roll-forward), 02 rows 3
  and 4 (Q3 Blackwell disclosure, spring 2025 proxy), 04 row 3 (prior saved
  forecast), 05 row 4 and 06 row 1 (price file saved in March 2025), 06 row 3
  (backtest), 99 row 5 (same as 04-3 + 05-4).
- Overview note "Evidence gaps" (7 items): each backed by a search record in the
  per-report tables (consensus → 04-1; own chips → 03-1; server use → 02-1;
  units/prices → 01-2 and 02-2) or by an inherent unsearchability disclosed in
  the source records (price record Limits disclose the 2026-12-18 download and
  the one cross-checked close; proxy and prior-forecast items are
  availability facts).
- Evidence: report 06 line 116 (counterexample row); report 04 lines 128-132;
  report 01 line 154; report 02 lines 116-121; report 03 lines 93-97; industry
  guidance note "Evidence still missing" table; price-nvda record Limits
  paragraph.

## 3. Acceptance line 3 — company-triggered industry study on a data-complete quarter at multiple-source depth

- How I tried it: read all four industry notes' front matter and bodies; listed
  the source types cited in each Sources section; compared depth against a
  standalone study's structure.
- What came back:
  - Quarter: all four notes carry quarter "2024Q4" and as_of 2025-03-12 (the
    company cutoff, not the industry skill's default). Calendar 2024Q4 data
    were complete by the cutoff (SIA full-quarter release published
    2025-02-08).
  - Industry data series: SIA/WSTS quarterly ($170.9B, +17.1% YoY), annual
    ($627.6B, +19.1%), memory split, regional splits, and the January 2025
    three-month average ($56.5B) with the explicit caveat that monthly figures
    are three-month averages and "one month cannot be read as a month of
    shipments".
  - Leading-company guidance: TSMC (2025 revenue up close to mid-20s percent,
    AI-accelerator revenue to double, capex $38-42B, Q1 guide $25.0-25.8B),
    NVIDIA (Q1 FY2026 $43.0B ±2%), Broadcom (next-quarter AI revenue $4.4B),
    Micron (next quarter $7.9B ±$0.2B), SIA 2025 outlook.
  - Upstream capacity / policy: ASML Q4 bookings €7.1B and 2025 outlook €30-35B,
    SEMI equipment forecast $113/121/139B, TSMC CoWoS "very tight" statement,
    TrendForce foundry share (67/8.1/5.5%) and the CoWoS-L 70% press item
    labeled as unconfirmed, Federal Register AI Diffusion rule, CBS tariff and
    TSMC $100B US-investment news.
  - Demand side: four buyers' December-quarter capex ($72.3B, +68%) and
    published 2025 plans (~$322.5B).
  - Depth: four standalone notes (overview with scoreboard, mermaid evidence
    map, substudies, pending; size-and-share with recomputed series; guidance
    with scenario paths and saved forecasts; supply chain with policy table)
    plus two company sub-notes — same structure a standalone study produces.
  - All four notes carry status "partial": pending items are open checks
    (server utilization, in-house chip share, 2025Q1 figure comparison), not
    missing quarter data.
- Evidence: industry note front matter (quarter/as_of/status fields);
  size-and-share Sources section (23 dated sources); guidance note outlook
  table with a Date column.

## 4. Acceptance line 4 — mechanical checks

- How I tried it: grepped the three skill entries for the search-scope link and
  resolved the relative paths; reviewed the full diff against main; ran the
  package suite; confirmed the rerun touched no user notes or settings.
- What came back:
  - Links: us-equity-research/SKILL.md line 15, industry-research/SKILL.md
    line 15, tw-equity-research/SKILL.md line 12 each link
    `../../references/search-scope.md`, which resolves to the existing file
    obsidian-finance/references/search-scope.md. The guarded test
    (test_research_skill_requires_search_scope_reference) asserts exactly this
    for all three skills and it passed.
  - Diff vs main: 19 files; every change traces to the change — the new
    reference, the three SKILL.md links, the rewired company-triggered quarter
    rule and earnings-call requirement in us-equity-research (plus
    earnings-call-sources.md and research-method.md gap wording), the
    tw-equity-research supplementary-data rewiring, the industry-research step
    additions, version 1.3.0→1.3.1 synchronized across package.json, both
    plugin.json files, marketplace.json, both READMEs, docs/migration.md, the
    test inventory bump, and two new/extended test files. No unrelated changes
    found.
  - Existing rules intact: cutoff, source-retention and continuation wording
    survives; the rewired lines extend rather than remove (e.g. "A quarter
    saved as partial research counts as saved: continue to the next quarter
    and leave dependent comparisons pending; items reachable by web search
    follow the search scope's gap rule instead").
  - Full suite: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p
    no:cacheprovider` from the repo root → 651 passed in 67.90s. (This suite
    also runs before the change is accepted and blocks it on failure.)
  - User data: the rerun wrote only the isolated vault; no user notes,
    settings or installed-plugin state were read or written during acceptance.

## Disclosures

- All produced notes carry status "partial" and an explicit hindsight
  disclosure: written 2026-12-18 for a March 2025 cutoff, a reconstruction and
  not a blind forecast (research overview line 18; forecast note line 29;
  valuation note line 148; synthesis line 136; applied-method note). Some later
  NVIDIA results were seen in search output and state they were not used.
- Price records disclose they were downloaded 2026-12-18, not saved in 2025;
  the 2025-02-27 close is cross-checked against a same-day news report; other
  bars are unchecked. Reports 05/06 list "a price series saved in March 2025"
  as a gap.
- Nits found in produced notes during inspection:
  1. Report 06 row 2 lists the options/short-interest gap without a search
     record (the A2 counterexample).
  2. Report 05 labels the 10-year Treasury yield's hyperlink "yield index" but
     the URL is the SPY history page; the value 4.32% itself is backed by the
     saved TNX series (4.318 on 2025-03-12), so the number stands and only the
     link label is off.
