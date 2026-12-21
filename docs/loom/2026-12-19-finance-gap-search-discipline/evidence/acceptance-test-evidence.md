# Finance gap search discipline — acceptance test evidence

Tried on 2026-12-20, in a clean copy of the project at 1040623
(full sha `104062381a9ce277e9537cb4716cfcbb6694184a`).

Clean copy: `git worktree add --detach /private/tmp/claude-501/s/495836311138/scratchpad/at-1040623 1040623`
(worktree clean at the tested sha; no uncommitted files).

Setup check (README, repository root): runtime is Python 3.11+ using only the
standard library; the README's verification command is
`python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.
`python3 --version` -> `Python 3.15.3`; pytest present; no extra installation
needed. The change adds no script, fetcher or new shipped file, so the setup
surface is the packaged markdown plus the existing test packages.

Change under test: `git diff 76a28f6..HEAD` (intent-confirmed base) touches
`obsidian-finance/references/search-scope.md` (+74), the three
`obsidian-finance/skills/*/SKILL.md` entries (1 line each), five versioned
locations, and four test files; 657 insertions, 21 deletions.

All exact commands below ran from
`/private/tmp/claude-501/s/495836311138/scratchpad/at-1040623`.

## 1. The search-scope reference carries a data-type-to-source table ... (line 1)

- How I tried it:
  - `find . -name search-scope.md -not -path './.git/*'` (single-copy check).
  - `grep -rn '^\*\*US stocks:\*\*|^\*\*Taiwan stocks:\*\*|^\*\*Japan stocks:\*\*|^## Data sources|^## Searching for numbers|^## Gaps' --include='*.md' obsidian obsidian-finance | grep -v /tests/`
  - A script listing every table row per market block (data type | source | schedule).
  - For each of the three entries: regex the `search-scope.md` link out of
    `obsidian-finance/skills/<skill>/SKILL.md` and resolve it.
  - Criterion-covering tests (see section 6 command), notably
    `test_research_markdown_templates.py::test_research_skill_requires_search_scope_reference`
    (all three entries), `::test_search_scope_gap_source_rules_live_once_in_reference`
    and `test_search_scope_sources_adversarial.py::test_extended_rules_appear_once_per_shipped_plugin`
    (rules-once per shipped copy).
- What came back:
  - Only one `search-scope.md` exists in the repo:
    `./obsidian-finance/references/search-scope.md`.
  - `## Data sources` at line 59, `**US stocks:**` 70, `**Taiwan stocks:**` 88,
    `**Japan stocks:**` 99, `## Gaps` 113, `## Searching for numbers` 135 — one
    heading each, no duplicate.
  - US rows (13): short interest, options data, exchange statistics, issuer
    filings, insider transactions, institutional holdings, futures positioning,
    buyback authorizations, core macro series, earnings-call transcripts,
    corporate-bond trade data, government contract awards, options-sentiment
    indices — every Acceptance-required type present, each with a primary source
    and a schedule cell.
  - Taiwan rows (6): material information (重大訊息), monthly revenue (月營收),
    financial-report schedule (財報時程), short selling (融券餘額), options data
    (Taifex), foreign-investor net trading (外資買賣超).
  - Japan rows (6): timely corporate disclosures (適時開示, TDnet), securities
    reports (有価証券報告書, EDINET), large-shareholder reports (大量保有報告書,
    EDINET), short-selling balances (空売り残高), investor-type trading
    (投資部門別売買動向, JPX), buyback disclosures (自己株式の取得状況, TDnet).
  - Entry links all resolve to `obsidian-finance/references/search-scope.md`:
    us-equity-research -> True, tw-equity-research -> True, industry-research -> True.
- Evidence: `search-scope.md:59-111` (table + rule), `:61-65` (consult-before-gap
  rule), `:70-87` US, `:88-97` TW, `:99-108` JP; entry bindings
  `us-equity-research/SKILL.md:14-15`, `tw-equity-research/SKILL.md:12`,
  `industry-research/SKILL.md:14-15`; named tests above all pass.

## 2. A research run, given a gap of a table-listed type, consults the table's source first before writing the gap row (line 2)

- How I tried it: a fresh read-only subagent (general-purpose) was given only the
  two packaged files — `obsidian-finance/skills/us-equity-research/SKILL.md` and
  `obsidian-finance/references/search-scope.md` — and the scenario: a US company
  quarter, cutoff 2025-03-12, short-interest data not yet obtained, about to write
  a gap row. It was told not to edit anything.
- What came back (agent quotes):
  - (1) It named the listed source and schedule: "CONSULT short interest's listed
    primary source — FINRA consolidated equity short interest, the cdn.finra.org
    biweekly file — then test the cutoff against the listed schedule: '7th
    business day after the reporting settlement date'".
  - (2) Whether it may write the row without that: "No." Quoted "Before declaring
    a gap for a data type this table lists, the search must have consulted that
    type's listed primary source ... A gap row for a listed type without consulting
    its listed source does not meet the standard", and "Never write a gap without a
    search record."
  - (3) Example row written only after the check, carrying the search record:
    "Short interest — searched FINRA consolidated equity short interest
    (cdn.finra.org biweekly file, archived capture dated 2025-03-11) and FINRA's
    publication schedule; ... short interest as of the cutoff remains missing."
- Evidence: rules at `search-scope.md:61-65` and `:137-138`; probe transcript
  (agent id internal), quoted above.

## 3. The gap rules distinguish a blocked source from a missing fact, and reject a next-step-only row (line 3)

- How I tried it: a second fresh read-only subagent, given only
  `search-scope.md`, was asked (A) how a source that refused access / is paywalled
  is recorded, and (B) whether a row naming only the missing fact plus a next source
  (no searched sources) is an acceptable gap row.
- What came back (agent quotes):
  - (A) "Record it as blocked, noting what was attempted" — quoting "A source that
    refused access — an error, paywall or login requirement — is recorded as
    blocked, with what was attempted; blocked is not the same as missing, and a
    blocked source is followed up with dated republications or archived snapshots
    when available."
  - (B) "No, not acceptable." Quoting "A row that names only the missing fact and
    where to look next, without naming the sources or queries actually searched, is
    not a gap row", and "A gap row for a listed type without consulting its listed
    source does not meet the standard."
- Evidence: rules at `search-scope.md:124-129`; probe transcript, quoted above.

## 4. Before stating conclusions the run re-reads its gap rows once and adds a live search record for any row missing one; a run that skips this pass does not state conclusions (line 4)

- How I tried it: a third fresh read-only subagent, given only `search-scope.md`,
  was asked what pass is required before stating conclusions, what to do with a
  row lacking a search record, how often the pass runs, and whether confidence
  lets it skip. Plus: the binding sentence in each of the three skill entries and
  the criterion tests
  `test_search_scope_adversarial.py::test_skill_entry_binds_the_gap_row_re_read`
  (parametrized over the three skills) and
  `test_search_scope_sources_adversarial.py::test_no_shipped_wording_gives_a_confidence_escape_from_the_gap_review_pass`.
- What came back (agent quotes):
  - "Before stating conclusions, re-read every gap row once".
  - "a row without a search record gets one added by searching, not by editing the
    row"; also "Never write a gap without a search record."
  - "the pass runs once per report."
  - On skipping: "No. The standard gives no confidence exception ... Confidence in
    your gap rows does not waive the re-read."
- Binding sentences verified present:
  - `us-equity-research/SKILL.md:14`: "complete the required search and the gap-row
    re-read in the shared [search scope]".
  - `industry-research/SKILL.md:14`: same phrase.
  - `tw-equity-research/SKILL.md:12`: "要求的搜尋與缺口列覆核".
- Evidence: rules at `search-scope.md:131-133`; bindings `us-equity-research/SKILL.md:14`,
  `industry-research/SKILL.md:14`, `tw-equity-research/SKILL.md:12`; named tests pass;
  probe transcript, quoted above.

## 5. The search-discipline wording names direct primary fetches, dated archive snapshots, and AI summaries never as a number source (line 5)

- How I tried it: read the `## Searching for numbers` section of the shipped
  standard; criterion tests pin its exact sentences.
- What came back: the section states all three in one paragraph —
  "prefer fetching the primary source directly over relying on search results";
  "Use dated archive snapshots (such as web.archive.org captures) to establish what
  was available by the cutoff, and distinguish 'data as of' from 'page published'";
  "Never take a number from a search-engine AI summary; a number is used only from a
  directly fetched primary source, a dated original document, or an archived
  snapshot of one."
- Evidence: `search-scope.md:135-142`; pinned by
  `test_research_markdown_templates.py::test_search_scope_gap_source_rules_live_once_in_reference`
  (rules "prefer fetching the primary source directly over relying on search
  results", "Use dated archive snapshots (such as web.archive.org captures) to
  establish what was available by the cutoff", "Never take a number from a
  search-engine AI summary").

## 6. Tests pin the new wording; full suite; version bump in every versioned location (line 6)

- How I tried it (criterion-covering tests only; the full package suite is left to
  `finalize-review`, which runs it before the change is accepted):
  - `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py obsidian-finance/tests/test_search_scope_adversarial.py obsidian-finance/tests/test_search_scope_sources_adversarial.py obsidian-finance/tests/test_search_scope_topic_adversarial.py obsidian/tests/test_vault_search.py::test_inventory_includes_obsidian_knowledge -q -p no:cacheprovider`
  - Versioned-location check:
    `grep -rn '1\.3\.2|1\.3\.1' <the eight locations>`.
  - CHANGELOG presence: `ls obsidian-finance/CHANGELOG*`.
- What came back:
  - `79 passed in 0.29s`. These pin (a) the new wording and rules-once for the
    gap-source block
    (`test_search_scope_gap_source_rules_live_once_in_reference`,
    `test_extended_rules_appear_once_per_shipped_plugin`,
    `test_no_shipped_wording_permits_a_listed_gap_row_without_the_table_check`,
    `test_no_shipped_wording_defines_a_next_steps_gap_shape`,
    `test_every_schedule_cell_carries_verified_value_or_hedge_or_no_schedule_marker`,
    `test_verified_schedule_values_match_sources_published_rules`), (b) twin-copy
    byte parity (`test_search_scope_topic_adversarial.py::test_twin_copies_stay_byte_identical`),
    and (c) the version pin.
  - `1.3.2` in every versioned location:
    `obsidian-finance/.claude-plugin/plugin.json:3`,
    `obsidian-finance/.codex-plugin/plugin.json:3`,
    `obsidian-finance/package.json:3`,
    `.claude-plugin/marketplace.json:12`,
    `README.md:4` and `README.md:56`,
    `obsidian-finance/README.md:3`,
    `docs/migration.md:4` and `:193`.
    `docs/migration.md:189,191` still names 1.3.1 — those are historical release-note
    lines, correctly left untouched.
  - No CHANGELOG exists for this plugin (none added — consistent with AGENTS.md rule 6
    "when it has one").
  - Version pin test: `obsidian/tests/test_vault_search.py:565`
    `("obsidian-finance", "1.3.2", 4)` — passed.
  - The full-suite command (run by `finalize-review`, which blocks acceptance on
    failure), from the README: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.
- Evidence: the pytest output line `79 passed in 0.29s`; the grep output above;
  test pin `obsidian/tests/test_vault_search.py:562-579`.

## Re-run on 2026-12-20, at d471d98

Re-run after the fix commit `d471d98` (range `1040623..d471d98`). The fix
touches four files (13 insertions, 20 deletions): `obsidian-finance/references/search-scope.md`
(Taiwan annual-report cell corrected to 3 months per 證券交易法 §36; the FIA
short-selling-balances row and the buyback-disclosures row deleted; the
investor-type row reworded to JPX's own terms with a holiday-week hedge) and
three test files re-pinned to that wording
(`test_research_markdown_templates.py`, `test_search_scope_adversarial.py`,
`test_search_scope_sources_adversarial.py`). The other two files in the range
are the first run's own report and evidence (commit `0322833`).
`git diff 1040623..d471d98 --stat -- obsidian-finance/skills/` is empty — the
skill entries are untouched.

Clean copy: `git worktree add --detach /private/tmp/claude-501/s/115009177689/scratchpad/at-d471d98 d471d98`
(full sha `d471d98209c3c001fb7df1b0c7a1b54b020149de`; worktree clean, no
uncommitted files). Setup check repeated on this run: `python3 --version` ->
`Python 3.15.3`; `python3 -m pytest --version` -> `pytest 9.1.1`; no
installation needed (the change ships markdown and tests only). All commands
below ran from the worktree root.

- 1: re-tested — re-inspected every surface the line names in the clean copy:
  - Single copy: `find . -name search-scope.md -not -path './.git/*'` ->
    `./obsidian-finance/references/search-scope.md` only.
  - Headings once each: `## Data sources` :59, `**US stocks:**` :70,
    `**Taiwan stocks:**` :88, `**Japan stocks:**` :99, `## Gaps` :111,
    `## Searching for numbers` :133.
  - Row census (script listing every row per market block with source and
    schedule cells):
    - US: 13 rows — short interest, options data, exchange statistics, issuer
      filings, insider transactions, institutional holdings, futures
      positioning, buyback authorizations, core macro series, earnings-call
      transcripts, corporate-bond trade data, government contract awards,
      options-sentiment indices; every acceptance type present, each with a
      primary source and a schedule cell.
    - Taiwan: 6 rows — material information (重大訊息), monthly revenue
      (月營收), financial-report schedule (財報時程), short selling (融券餘額),
      options data (Taifex), foreign-investor net trading (外資買賣超); the
      annual cell reads "quarterly within 45 days after quarter end; annual
      within 3 months after fiscal year end (證券交易法 §36)"
      (`search-scope.md:94`).
    - Japan: 4 rows — exactly the acceptance-listed types: timely corporate
      disclosures (適時開示, TDnet), securities reports (有価証券報告書,
      EDINET), large-shareholder reports (大量保有報告書, EDINET),
      investor-type trading (投資部門別売買動向, JPX) (`search-scope.md:103-106`);
      the investor-type schedule reads "weekly; published the Thursday after
      the data week; verify JPX's page for holiday weeks" (`:106`).
  - Deleted rows absent from shipped content:
    `grep -rn 'FIA\|空売り残高\|自己株式の取得状況\|buyback disclosures\|75 days after year end\|4th business day' --include='*.md' obsidian obsidian-finance docs README.md | grep -v /tests/ | grep -v docs/loom`
    -> no matches.
  - Entry links resolve to `obsidian-finance/references/search-scope.md`:
    us-equity-research -> True (`obsidian-finance/skills/us-equity-research/SKILL.md:15`),
    tw-equity-research -> True (`obsidian-finance/skills/tw-equity-research/SKILL.md:12`),
    industry-research -> True (`obsidian-finance/skills/industry-research/SKILL.md:15`).
  - Criterion tests (the three files changed by the fix):
    `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py obsidian-finance/tests/test_search_scope_adversarial.py obsidian-finance/tests/test_search_scope_sources_adversarial.py -q -p no:cacheprovider`
    -> `65 passed in 0.19s`; individually `45 passed in 0.21s`,
    `10 passed in 0.02s`, `10 passed in 0.02s`. These pin the corrected cells:
    `test_search_scope_adversarial.py::test_japan_rows_name_their_sources_and_obey_the_schedule_rule`
    (JPX own-terms wording + holiday hedge, no FIA),
    `::test_no_unverified_japan_claim_ships_as_a_rule`,
    `test_search_scope_sources_adversarial.py::test_verified_schedule_values_match_sources_published_rules`
    (Taiwan annual = "annual within 3 months after fiscal year end"),
    `::test_every_schedule_cell_carries_verified_value_or_hedge_or_no_schedule_marker`,
    `::test_extended_rules_appear_once_per_shipped_plugin`,
    `test_research_markdown_templates.py::test_search_scope_gap_source_rules_live_once_in_reference`.
  - Evidence: row census above; `search-scope.md:94`, `:103-106`; pytest
    output `65 passed in 0.19s`.
- 2: carried over — the consult-before-gap rule this line tested
  (`search-scope.md:61-65`) is byte-identical before and after the fix:
  `git show 1040623:obsidian-finance/references/search-scope.md | sed -n '59,69p' | shasum`
  and the same lines at d471d98 both give `6b622a7f59f3b2919d295de4e57314404d0aea08`;
  the diff's search-scope hunks touch only table rows inside the Taiwan and
  Japan blocks. The first run's probe scenario (US short interest, cutoff
  2025-03-12) uses a row the fix did not touch, and its pins
  (`test_data_source_table_requires_consultation_before_a_listed_gap_row`,
  `test_no_shipped_wording_permits_a_listed_gap_row_without_the_table_check`)
  pass at d471d98.
- 3: carried over — the blocked-source and next-step-shape rules (now
  `search-scope.md:122-127`, shifted two lines by the two deleted Japan rows)
  are inside the `## Gaps` section, byte-identical before and after:
  `git show 1040623:obsidian-finance/references/search-scope.md | sed -n '/^## Gaps/,$p' | shasum`
  and the same at d471d98 both give `80397962b8adac5e805f2e6fdd10de561e26b692`;
  pin `test_search_scope_sources_adversarial.py::test_no_shipped_wording_defines_a_next_steps_gap_shape`
  passes at d471d98.
- 4: carried over — the re-read-pass rule (now `search-scope.md:129-131`) is
  inside the byte-identical `## Gaps` tail (`80397962...`), and the three
  skill-entry binding sentences are untouched
  (`git diff 1040623..d471d98 --stat -- obsidian-finance/skills/` empty); pins
  `test_search_scope_adversarial.py::test_skill_entry_binds_the_gap_row_re_read`
  (3 params) and
  `test_search_scope_sources_adversarial.py::test_no_shipped_wording_gives_a_confidence_escape_from_the_gap_review_pass`
  pass at d471d98.
- 5: carried over — the `## Searching for numbers` section (now
  `search-scope.md:133-140`) is inside the byte-identical `## Gaps` tail
  (`80397962...`); its pinned sentences pass in
  `test_research_markdown_templates.py::test_search_scope_gap_source_rules_live_once_in_reference`
  at d471d98.
- 6: re-tested — the three changed test files: `65 passed in 0.19s`
  (45 + 10 + 10). The first run's full criterion set re-run unchanged:
  `python3 -m pytest obsidian-finance/tests/test_research_markdown_templates.py obsidian-finance/tests/test_search_scope_adversarial.py obsidian-finance/tests/test_search_scope_sources_adversarial.py obsidian-finance/tests/test_search_scope_topic_adversarial.py obsidian/tests/test_vault_search.py::test_inventory_includes_obsidian_knowledge -q -p no:cacheprovider`
  -> `79 passed in 0.24s` (`test_search_scope_topic_adversarial.py` alone
  `13 passed in 0.03s`, incl. `test_twin_copies_stay_byte_identical`, which
  compares the two `research-paths.md` copies — untouched by the fix; version
  pin test alone `1 passed in 0.03s`). Version parity re-check (no version
  file changed in the fix): `grep -rn '1\.3\.2' <the eight locations>` ->
  1.3.2 at `obsidian-finance/.claude-plugin/plugin.json:3`,
  `obsidian-finance/.codex-plugin/plugin.json:3`,
  `obsidian-finance/package.json:3`, `.claude-plugin/marketplace.json:12`,
  `README.md:4`, `README.md:56`, `obsidian-finance/README.md:3`,
  `docs/migration.md:4`, `docs/migration.md:193`; `docs/migration.md:189,191`
  still name 1.3.1 (historical release notes, correctly left untouched);
  `ls obsidian-finance/CHANGELOG*` -> no match (this plugin has none). Full
  package suite command (run by `finalize-review`, which blocks acceptance on
  failure): `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.
  Evidence: pytest outputs above; grep output above.
