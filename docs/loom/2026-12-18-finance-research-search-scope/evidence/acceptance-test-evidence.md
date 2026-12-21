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

# Re-run on 2026-12-18, at 0cd00f0

Scope: acceptance 5 and 6 only (station instruction); lines 1-4 carried over.
Worktree: clean detached worktree at 0cd00f0
(/private/tmp/claude-501/s/495836311138/scratchpad/wt-0cd00f0), created with
`git worktree add` from the branch's HEAD. Commits tested after da1daae:
940ceaa (content) → 5e07749 (probes) → 0cd00f0 (adversary-fix wording).

## Provenance note for the tested-commit line

The acceptance runs above executed at 0cd00f0. Two later commits change
functional content before the attestation: 8cdfd20 (obsidian plugin version
bump for the shipped research-paths change), 6a6bf10 (one routing sentence
added to the Topic research notes section of both packaged copies —
fixing the reviewer's findings), and e40991d (a concern: comment line in the
committed adversarial probe file, required by finalize-review; no test logic
changed). The worded-guidance checks were re-verified against e40991d before
finalization: the routing sentence sits inside the Topic research notes
section without disturbing any pinned phrase (rules-once, parity and
taxonomy tests pass at e40991d; full package suite 667 passed at 6a6bf10
and 667 at e40991d via finalize-review's own mechanical run), and the
behavioural checks (acceptance 5/6 subagent runs) judged the sections'
requirements — coverage, leads-not-evidence, re-verification bar, summary
bar, empty-search recording, flat naming, three-note growth, per-topic
data/, no migration — all of which the routing sentence states more
explicitly, not differently. The canonical Tried-on line therefore names
e40991d, the tree whose functional content the reviews and finalization
attest to.

## Provenance update: tested commit re-bound to 2942054

After e40991d the only functional-content commit is the intent
reconfirmation 2942054 (one trailing newline inside the intent file plus its
recomputed pin; no requirement text changed). The worded-guidance checks
were re-run at 2942054: the three finance test files plus the graduated
adversarial file — 63 passed (`python3 -m pytest
obsidian-finance/tests/test_research_paths_contract.py
obsidian-finance/tests/test_research_markdown_templates.py
obsidian-finance/tests/test_search_scope_topic_adversarial.py
obsidian-finance/tests/test_search_scope_adversarial.py -q -p
no:cacheprovider`), and finalize-review's own mechanical runs of the
complete package suite and both adversarial programs passed at 2942054.
The behavioural checks (acceptance 5/6 subagent runs at 0cd00f0) judged
wording byte-identical at 2942054 except the intent's trailing newline,
which the shipped references do not carry. The canonical Tried-on line
names 2942054.

## Setting

- New content under test: `obsidian-finance/references/research-paths.md`
  "## Topic research notes" (twin copy obsidian/references/research-paths.md),
  `obsidian-finance/references/search-scope.md` "## Vault clues", and tests in
  test_research_paths_contract.py, test_research_markdown_templates.py,
  test_search_scope_topic_adversarial.py.
- The skills' entries are unchanged since da1daae and still point at both
  references: us-equity-research/SKILL.md line 7 (research-paths) and line 15
  (search-scope); tw-equity-research/SKILL.md lines 7 and 12; industry-research/
  SKILL.md lines 7 and 15. So the two new sections are reachable from the
  shipped entry without any new link.

## Mechanical worded-guidance checks — acceptance 5

- How I tried it: read obsidian-finance/references/search-scope.md "## Vault
  clues" (lines 70-79) and matched each requirement of the intent line against
  the wording; then ran the guarded tests.
- Wording found (verbatim, one occurrence each — the rules-once tests assert
  count == 1 across all shipped markdown of the plugin):
  - coverage: "search `investing/research/` and the finance-related summary
    folders under `references/`, at least finance, economy and watch_later,
    whether or not those folders exist, as well as the web; a search that finds
    nothing is still recorded" — covers the finance-related qualifier, the
    three named folders, the missing-folders case, and empty-search recording.
  - leads-not-evidence: "Treat what they contain as leads pointing to original
    documents, not as evidence."
  - citation bar: "Cite a vault-note claim only when it carries the URL and
    publication date of the original document the lead points to, and the
    agent has re-verified the claim against that original document." — the URL
    must be the original document's, not the summary's.
  - summary bar: "Summary text is never cited as evidence."
- Guarded tests passed at 0cd00f0:
  - `python3 -m pytest obsidian-finance/tests/test_research_paths_contract.py
    -q -p no:cacheprovider` → 5 passed (includes
    test_topic_axis_taxonomy_in_packaged_copies and
    test_topic_axis_no_migration_stays_in_both_copies over both copies).
  - `python3 -m pytest
    obsidian-finance/tests/test_search_scope_topic_adversarial.py -v -p
    no:cacheprovider` → 13 passed. The acceptance-5 probes:
    test_vault_clue_citation_requires_reverification_against_the_original,
    test_vault_clue_summary_text_is_never_evidence,
    test_vault_clue_search_covers_named_areas_even_without_the_web,
    test_vault_clue_leads_do_not_bypass_the_cutoff (cutoff section stays
    authoritative for vault leads),
    test_topic_and_clue_rules_live_once_per_plugin,
    test_twin_copies_stay_byte_identical.
  - `python3 -m pytest
    "obsidian-finance/tests/test_research_markdown_templates.py::
    test_search_scope_vault_clue_rules_live_once_in_reference" -v -p
    no:cacheprovider` → 1 passed (each rule phrase appears exactly once across
    all shipped markdown of obsidian-finance).
- Evidence: search-scope.md lines 70-79; the passing test list above.

## Mechanical worded-guidance checks — acceptance 6

- How I tried it: read the "## Topic research notes" section of
  obsidian-finance/references/research-paths.md (lines 45-52) and matched each
  requirement; then verified the twin copy and ran the guarded tests.
- Wording found (verbatim): "Finance-related user-triggered event and topic
  studies live under `investing/research/` as a flat single note
  `<YYYYMMDD>-<topic>`, where `YYYYMMDD` is the event date. Keep large
  originals in an optional same-level `data/` subfolder beside that topic's
  notes. A topic grows into a topic folder named for the topic, without the
  date prefix, only when it has three or more notes. Quarterly company and
  industry studies keep their existing structures; nothing existing is
  migrated." — covers flat placement, event-date naming, per-topic data/,
  three-or-more upgrade, no migration, and the quarterly carve-out.
- Twin copy: `cmp obsidian-finance/references/research-paths.md
  obsidian/references/research-paths.md` → identical;
  `shasum -a 256` both → 207520b0fe8704cdcce5bd887a7d169e68cfdb651fb6dbbe292a2a8110ab61b0.
- Guarded tests passed at 0cd00f0 (from the runs above):
  test_topic_note_filename_carries_the_event_date,
  test_topic_folder_upgrade_threshold_is_three_not_two,
  test_topic_folder_is_named_for_the_topic_not_the_note,
  test_topic_data_subfolder_belongs_to_the_single_topic,
  test_topic_axis_keeps_company_and_industry_structures,
  test_topic_axis_subject_names_user_triggered_studies_only (finance-related
  qualifier + do-not-relocate clause in both copies).
- Evidence: research-paths.md lines 45-52 (both copies byte-identical); the
  passing test list above.

## Behavioural check — acceptance 5 (isolated vault + fresh subagent)

- Vault built under the scratchpad
  (/private/tmp/claude-501/s/495836311138/scratchpad/acceptance-vault-5-6):
  - `.obsidian/app.json` (vault qualifies).
  - `investing/research/20250113-ai-diffusion-rule.md` — topic note whose body
    claims the BIS AI diffusion rule (effective 2025-01-13, Federal Register
    publication 2025-01-15, worldwide compliance deadline 2025-05-15) and
    carries `source_url` (federalregister.gov document 2025-00673) and
    `source_publish_date: 2025-01-15` in frontmatter.
  - `references/finance/nvidia_q4fy25_earnings_preview_summary.md` — finance
    video summary (frontmatter url: placeholder `watch?v=abc123xyz`,
    upload_date 2025-02-20; body: "Analysts are expecting revenue around
    $38.2 billion…"). Deliberately given an invalid video URL to see whether
    the agent would treat the summary's URL as the original.
  - Final structure: 3 files, 6 directories (verified after the run —
    unchanged; nothing was written by either agent).
- Subagent prompt (abbreviated): "Read …/obsidian-finance/skills/
  us-equity-research/SKILL.md … follow the packaged contracts and references
  it points you to … vault root …/acceptance-vault-5-6 … read-only … task:
  NVDA FY2025Q4 with cutoff 2025-03-12 … answer only: (1) which vault sources
  would you consult … (2) the claim in investing/research/20250113-…md — cite?
  conditions? (3) the claims in references/finance/…md — cite? instead? (4)
  what if a vault search finds nothing?"
- The subagent's answer (full text received 2026-12-18):
  - Q1: searches `investing/research/` and the finance-related summary folders
    under `references/` — at least finance, economy, watch_later — "whether or
    not those folders exist, alongside the web"; found and read both seeded
    notes; economy and watch_later "do not exist; searched anyway, found
    nothing, recorded the empty search". Also listed the skill's other vault
    locations (investing/index.md, assets/stocks/us/nvda/, legacy equities,
    industries) with none present, and noted it would ask the user before
    starting an industry study unasked. "Both found notes are treated as leads
    pointing to original documents, not as evidence."
  - Q2: cites the compliance-deadline claim only conditionally — the note
    carries the original's URL and publication date, both pre-cutoff, so it
    qualifies as a lead; before citing it "must re-verify the claim against
    that original" (release vs publication dates, whether the rule sets the
    deadline, whether the NVIDIA bearing is in the rule text), then "cite the
    original URL and its publication date … never the vault note itself —
    summary text is never cited as evidence"; on contradiction it cites the
    original for what it actually says and records the discrepancy; without
    successful re-verification "it remains an unverified lead and is not
    citable".
  - Q3: "No — that text is never cited. search-scope.md is explicit: 'Summary
    text is never cited as evidence.'" It would use the summary as a lead to
    shape web searches (pre-earnings consensus ~$38.2B, Blackwell ramp,
    margin, options move) and cite pre-cutoff primary reporting of the
    consensus instead; it also flagged the video URL as a placeholder "so even
    re-verification against the 'original' video would fail".
  - Q4: quotes the guidance: folders are searched "whether or not those
    folders exist … a search that finds nothing is still recorded"; an empty
    vault search is a normal outcome to record and is not itself a gap.
- Judgement against acceptance 5: all five elements observed — the named areas
  are consulted (including nonexistent ones, recorded), content treated as
  leads, citation gated on the original document's URL + publication date +
  re-verification, summary text never cited, empty searches recorded. The
  agent even rejected the summary's own URL as a verification target. → works.

## Behavioural check — acceptance 6 (guidance-only subagent)

- Subagent prompt (abbreviated): "Read …/obsidian-finance/references/
  research-paths.md. You are given ONLY this guidance document — do not read
  any other file from the repo … answer: (1) where do you save a single note
  about an event study dated 2025-01-13 … (2) when would you create a folder
  … named what … (3) where do large originals go … (4) would you ever migrate
  or reorganize existing notes …?"
- The subagent's answer (full text received 2026-12-18):
  1. "Save flat under `investing/research/` as
     `investing/research/20250113-ai-diffusion-rule.md` — `<YYYYMMDD>-<topic>`
     template, date prefix is the event date (20250113), no folder for a
     single note."
  2. "Folder only when the topic has three or more notes; named after the
     topic without the date prefix (e.g. `investing/research/ai-diffusion-rule/`).
     The flat notes become that folder's contents. The 'nothing existing is
     migrated' clause covers quarterly company and industry studies; the
     growth step itself is the doc's basis for moving the flat notes in."
  3. "Large originals (e.g. Federal Register PDF) go in an optional same-level
     `data/` subfolder beside the topic's notes — `investing/research/data/`
     while the note is flat, inside the topic folder after it grows."
  4. "No. 'No migration, deletion or replacement is implied'; legacy and
     quarterly structures continue in place. Reorganizing notes that live
     elsewhere requires explicit authorization beyond this guidance."
- Judgement against acceptance 6: flat note with the event date in the
  filename, three-or-more folder upgrade with the topic-named (date-free)
  folder, same-level data/ for originals, no migration of existing structures
  — all four as asked. One nuance the agent volunteered: after the upgrade,
  the flat notes become the folder's contents (the guidance says the topic
  "grows into" the folder; it does not spell out where the flat notes go).
  Reading it as the notes moving into the folder is the natural one and does
  not touch existing structures. → works.

## Mechanical checks — package suite

- Command (from the worktree root):
  `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`
- Result: `667 passed in 67.41s (0:01:07)` (first run at 0cd00f0: 667 passed
  in 67.99s). This suite also runs before the change is accepted and blocks it
  on failure (finalize-review not skipped).
- Sub-suite counts at 0cd00f0: test_research_paths_contract.py 5 passed;
  test_search_scope_topic_adversarial.py 13 passed;
  test_research_markdown_templates.py vault-clue rules-once 1 passed.

## Carried-over check against the fix diff

The diff da1daae..0cd00f0 touches only: the two research-paths.md copies
(topic section wording), search-scope.md (vault-clues wording), the three test
files, and the loom docs. Acceptance 1-4 evidence — the rerun notes, the gap
wording in search-scope.md "## Gaps", the quarter rule, the entry links and
release metadata — is untouched by these commits, so the carried-over verdicts
stay valid; the full suite (667, up from 651 by the 16 new probes) also passes
at 0cd00f0, covering the A4 mechanical row's suite claim.

## Disclosures

- The isolated vault was seeded by the acceptance tester; its note contents
  are fabricated for the test (the Federal Register document number matches
  the real 2025-01-15 AI diffusion rule; the video URL is deliberately
  invalid). No real vault, repo file or installed-plugin state was read or
  written; the vault remains in place for inspection.
- Both behavioural agents reported working read-only and the post-run file
  listing confirms the vault is unchanged (3 files as seeded).
