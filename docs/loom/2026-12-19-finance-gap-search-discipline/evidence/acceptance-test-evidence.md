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
