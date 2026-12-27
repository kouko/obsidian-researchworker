# Installation, updates and transition

The `obsidian` 5.3.2 package provides 17 skills. The independently installable
`obsidian-finance` 3.4.0 package provides eighteen skills, including
`tw-equity-research`. The Obsidian release retires File Intel and the generated
OpenCode slash commands. All remaining skill definitions and bundled resources
are available in their respective packages.

The following routes describe installation of the candidate release. See
[Verification status](#verification-status) for actual host evidence. Select
only the packages you need.

## Obtain a local source checkout

For Claude Code, Codex and Antigravity CLI, clone the source and identify its
absolute path. For a candidate release, check out the intended commit in a
separate clone before registering the marketplace or package.

```sh
git clone https://github.com/kouko/obsidian-researchworker.git
cd obsidian-researchworker
researchworker_root="$(pwd -P)"
```

## Claude Code

Register the repository as the `obsidian-researchworker` marketplace and
install either or both plugins at the desired scope. This example uses user
scope.

```sh
claude plugin marketplace add "$researchworker_root"
claude plugin install obsidian@obsidian-researchworker --scope user
claude plugin install obsidian-finance@obsidian-researchworker --scope user
claude plugin list
```

To update, bring the checkout to the desired release revision, refresh its
marketplace metadata, and update installed plugins at their existing scope.

```sh
claude plugin marketplace update obsidian-researchworker
claude plugin update obsidian@obsidian-researchworker --scope user
claude plugin update obsidian-finance@obsidian-researchworker --scope user
```

## Codex

Use the same local checkout as the marketplace source.

```sh
codex plugin marketplace add "$researchworker_root"
codex plugin add obsidian@obsidian-researchworker
codex plugin add obsidian-finance@obsidian-researchworker
codex plugin list --marketplace obsidian-researchworker
```

To update a locally registered marketplace, bring the checkout to the desired
release revision and repeat the install commands for the selected plugins.

```sh
codex plugin add obsidian@obsidian-researchworker
codex plugin add obsidian-finance@obsidian-researchworker
codex plugin list --marketplace obsidian-researchworker
```

For a marketplace registered from a Git URL or repository instead, first run
`codex plugin marketplace upgrade obsidian-researchworker` to refresh its
snapshot. The upgrade command applies only to Git registrations.

Verify the installed versions separately. If the catalog changes but a selected
plugin still has older installed contents, refresh that plugin using the host's
plugin interface. Restart the session before checking available skills.

## Antigravity CLI

The Antigravity CLI (`agy`) uses its Claude-plugin conversion to install from
each local package directory. Check the existing plugin list first so that an
imported or already-installed copy is identified before an installation replaces
it.

```sh
agy plugin list
agy plugin install "$researchworker_root/obsidian"
agy plugin install "$researchworker_root/obsidian-finance"
agy plugin list
```

To update, bring the source checkout to the desired release revision, then
repeat the install commands for the packages you use. Start a fresh session
with your intended workspace attached by absolute path where needed. This guide
targets the CLI. Desktop and IDE behavior are outside the verification scope.

## OpenCode

Use OpenCode v2. Configure either or both package targets in the `plugins`
array of the host's `opencode.json` (for example,
`~/.config/opencode/opencode.json` on macOS). Preserve other existing config
entries.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "plugins": [
    "github:kouko/obsidian-researchworker#main::path:obsidian",
    "github:kouko/obsidian-researchworker#main::path:obsidian-finance"
  ]
}
```

For pre-release local testing, replace the selected Git targets in an
isolated OpenCode configuration with the corresponding absolute package
directory paths, for example:

```json
{
  "plugins": [
    "/absolute/path/to/obsidian-researchworker/obsidian",
    "/absolute/path/to/obsidian-researchworker/obsidian-finance"
  ]
}
```

Restart OpenCode's service and inspect the plugin and skill registries in the
intended workspace. For updates to a Git target, update to the desired release
commit by replacing `main` in the target with that commit ID, then restart.
A configured branch target may reuse cached contents, so check the actual source
revision and registered skills after refreshing.

The skills retain their package namespaces. In OpenCode:

- Select `@obsidian:obsidian-research` or `@obsidian-finance:tw-equity-research`
  using the native skill selection interface.
- For automatic selection, describe the actual task. OpenCode advertises
  permitted skills with descriptions to the model, and the model decides when
  to load them using its native skill tool. Permission settings can restrict
  discovery or loading.
- Supporting files remain in each installed package and can be read as the
  skill directs. They are not all loaded automatically.

The old generated slash command `/obsidian:using-obsidian` is retired; use
`@obsidian:using-obsidian`. Other plugins' commands and native OpenCode
commands are independent of this change. See the [official OpenCode skill
documentation](https://opencode.ai/docs/skills/) for selection and permission
details.

## Verification status

Verification of version 5.0.0 (15 skills) on November 25, 2026 used isolated host configurations. Claude Code 2.1.332 and Codex 0.172.0 installed both local marketplace packages with 15 and 4 skill files. Antigravity CLI 1.5.16 converted both Claude plugins and reported the complete inventories. Local update tests also advanced both packages from the previous release versions using the commands above. OpenCode 2.4.1 loaded both local package directories, registered 19 namespaced skills, and registered no generated package commands; its TUI offered and completed both example @ mentions without submitting a prompt.

Version 5.1.0 (17 skills, adding `obsidian-headless` and `knap`) was verified only by package tests and a fresh Claude Code session loading the plugin directory. Codex, Antigravity, and OpenCode installation of 5.1.0 were not re-verified.

Model-backed automatic selection and skill execution, remote Git installation of the candidate, live-vault writes, and global installation refresh were not verified. See the [verification record](verification.md) for earlier host evidence.

After installing or updating, check that the selected package is enabled, its
version matches the source metadata, and the complete corresponding skill
inventory is available in a fresh session. The combined OpenCode inventory
should contain the 17 `obsidian:` skills and the 18 `obsidian-finance:`
skills, without generated slash commands from these packages. Scope this check
to these packages so unrelated skills and commands are not counted.

## Migration from Monkey Skills or older releases

ResearchWorker was extracted from Monkey Skills. The historical Obsidian 4.0.0
release removed the eight wiki skills and daily-news-digest; 4.2.0 renamed local
search to `obsidian-knowledge`. Existing general daily notes, topic research,
Defuddle extraction and ordinary wikilinks remain. File Intel was subsequently
retired. Obsidian 5.0.0 unifies the release versions across its distribution
metadata.

The retained plugin name is `obsidian`. In OpenCode, update saved references
from the former `obsidian-researchworker:<skill>` or earlier
`monkey-skills-obsidian:*` prefix to the native `@obsidian:<skill>` form.
Finance uses its own `obsidian-finance:<skill>` IDs.

Finance 1.0.0 renames `obsidian-finance:equity-research-us` to
`obsidian-finance:us-equity-research`, matching the market-first form of
`tw-equity-research`. Update saved references to the new ID. Existing research
notes and settings stay in place and need no migration.

Check existing registrations before replacing an installed copy. Two copies with
the same plugin name can cause duplicate skills, ambiguous routing or cache
collisions. Preserve the current registration and settings, switch the intended
plugin source, and check one active copy in a fresh session. Rollback restores
the previous registration and disables the replacement. Installation,
replacement and rollback do not require deleting or migrating vault data.
Existing notes, prior wiki/news outputs, scripts and settings remain local.

The 5.2.1 / 1.3.1 research-path and search-scope release is verified from repository source tests only. Installed plugin copies and fresh-session loading for these versions remain unverified; prior release observations above do not establish current installation state.

The `obsidian-finance` 1.3.1 patch requires the research search scope to be covered before conclusions. It is verified from repository source tests only; installed plugin copies and fresh-session loading remain unverified.

The `obsidian-finance` 1.3.2 release adds a data-source table and gap-row grammar to the finance search scope, and binds the skill entries to a gap-row re-read. It is verified from repository source tests only; installed plugin copies and fresh-session loading remain unverified.

The `obsidian-finance` 1.4.0 release moves the investing-toolkit skills, docs and data-fetcher agent into the package, merges the indicator computation into `technical-analysis` and the equity memo workflow into `us-equity-research`, and renames the router to `using-obsidian-finance` covering all 18 skills. It is verified from repository source tests only; installed plugin copies and fresh-session loading remain unverified.

The 5.2.2 callout-guidance patch changes source instructions and examples only. Installed plugin copies and fresh-session loading of 5.2.2 have not been verified.

The `obsidian-finance` 2.0.0 release saves quarterly company and industry research as ordinary [research notes](../obsidian-finance/references/research-notes.md), the originals they cite and reader-usable data files. Technical analysis saves one note and one SVG chart. Before updating, note that:

- Studies saved by earlier versions stay readable and untouched, and the next quarter can continue from them. No migration is needed.
- Earlier plugin versions cannot continue studies saved by 2.0.0.
- Protection against two runs on the same study, detection of altered originals and automatic older copies are gone.
- The documented Python interfaces and commands in `obsidian-finance/scripts/` (`research_store`, `market_research`, `research_markdown`, `industry_notes`, `industry_update`, `work_assessment`, `assess_work` and `market_evidence`) are removed without a replacement, together with the U.S. note templates. The SEC acquisition command is unchanged.

The accompanying `obsidian` 5.2.3 patch updates its copy of the research path rules. Verification covers repository source tests and skill runs on source copies in isolated vaults; installed plugin copies and fresh-session loading remain unverified.

The `obsidian-finance` 3.0.0 release saves each quarter of company or industry research as one [research note](../obsidian-finance/references/research-notes.md) directly in the company or industry folder, such as `2026Q1 NVDA NVIDIA.md`. Originals and data files go in `data/<YYYYQq>/` in the same folder. Aggregate money amounts in Chinese notes are stated in 億 or 兆. Before updating, note that:

- Quarters saved earlier as several notes stay in place and unedited, and the next quarter can continue from them. Updating one, or finishing its missing work, adds a dated update note in its folder. No migration is needed.
- Plugin 2.0.0 cannot find quarters saved by 3.0.0, so returning to it leaves those quarters out of later research.

The accompanying `obsidian` 5.2.4 patch updates its copy of the research path rules. Verification covers repository source tests and [skill runs on source copies in isolated vaults](loom/2026-12-22-save-each-research-quarter-as-one-note/evidence/quarter-runs.md); installed plugin copies and fresh-session loading remain unverified.

The `obsidian-finance` 3.1.0 release limits each file that quarterly company and industry research saves in the vault to 5 MB. The note keeps the official link of a larger original and says that it was not saved. Files already in the vault stay as they are, and originals beside single-topic notes have no limit. U.S. quarterly research now continues when no name and email are given for SEC: it uses the company's official investor site and lists the missing data. No migration is needed. Verification covers repository source tests, [skill runs on source copies in isolated vaults and one isolated Claude Code installation of 3.1.0](loom/2026-12-23-limit-saved-file-size-and-research-without-sec-contact/evidence/acceptance-test-evidence.md); fresh-session loading from an installed copy and other hosts remain unverified.

The `obsidian-finance` 3.2.0 release makes every full U.S. or Taiwan company quarter answer the same question: at the cutoff price and evidence, is this stock worth investing in? The note states the closing price used and its date, and opens with a conclusion (worth it, conditional or not worth it) and a confidence level for the short, medium and long term, or for the periods you name. Missing data lowers the confidence instead of withholding a conclusion; conclusions are withheld only when no share price, or no usable official financial statement, can be found. The note also says for each period whether the judgment changed since the last one and why. Asking whether the stock is worth investing in, in any wording, counts as a full request. Any other request limited to one question or named topics gets a note that says it is not a full investment judgment. Whether the stock suits you personally is answered separately in the conversation, once you give your holdings, investment period and risk tolerance, and is not saved unless you ask. Industry notes and the one-off investment memo keep their current conclusions. Updating the plugin does not rewrite existing notes, and the next quarter can continue from them; a quarter's own note gets the new conclusion only when you make a full request for that quarter, and its earlier conclusion is kept unchanged. No migration is needed. Verification covers repository source tests and two real research runs from repository source at commit `806f1cd`, each in an isolated folder: NVIDIA 2026Q4, continuing a 2026Q3 note saved in older wording and run without an SEC contact, and Sinbon (3023) 2025Q3, a first study. Both gave a conclusion and confidence level for every horizon despite missing data, and the older NVIDIA note was left unchanged. [Shorter offline runs that reused saved analyses, some with simulated outages](loom/2026-12-23-answer-worth-investing-by-horizon/evidence/acceptance-test-evidence.md) tried most of the later rule fixes. Routing of this question was carried through to a saved note for one U.S. wording, and checked by planning only for a buy-or-sell wording and a Taiwan stock. The rule for quarters saved in the earlier multi-note layout was not tried, and no from-scratch study was run on the final text. Installed plugin copies and fresh-session loading remain unverified.

The `obsidian-finance` 3.2.1 patch corrects how skills are described, so that a question reaches the right one. `investing-team` gives a single Buy/Hold/Sell rating on any stock, U.S. and Taiwan included, when you explicitly ask for a rating, and still judges stocks that neither company research skill covers, such as Japan, China, Korea, Hong Kong or Taiwan OTC (`.TWO`). Without a rating request, whether a U.S. or Taiwan-listed (`.TW`) stock is worth buying, or should be bought or sold, is answered by horizon in the quarterly research skills. Both company research descriptions and the stock snapshot's list of next steps say the same. The analysis methods and the other uses of `investing-team` are unchanged, and no migration is needed. Verification covers repository source tests of the wording and real Claude Code sessions with ten other plugins loaded (133 skills, similar to but not the same as a user's own set), where Claude Code shows only the beginning of most descriptions. In these sessions Sonnet chose the intended skill for buying or selling U.S. and Taiwan-listed stocks, explicit rating requests, Taiwan OTC and Japanese stocks, and an investment memo, with one exception: in one of ten working folders, "Should I buy or sell TSMC (2330.TW)?" went to `investing-team` in 35 of 135 tries. That count comes from before a last change to the opening words of `investing-team`; after it, Sonnet sent the TSMC question to company research in all 38 tries in that same folder, but so did the previous wording when tried again, so the gap may remain. Opus chose the intended skill in 3 of 3 tries for each of ten questions. `investing-team` now also passes a plain buy-or-sell question on to company research: sessions started in it with a plain buy question moved to the right company skill in all 20 tries (Sonnet 10, Opus 10). Results also depend on the folder Claude Code is started in, because its path is part of what the model sees, and changed over time in the same folder for an unknown reason, so other sessions can still differ. Plugin copies installed from the marketplace remain unverified.

The `obsidian-finance` 3.3.0 release writes new U.S., Taiwan and industry quarter notes by the same note rules as ordinary research notes. A note opens with its conclusion in a summary box, followed by a table of contents. The text cites sources by number, such as `[3, p. 7]`, and the note ends with a numbered source list that adds each source's publication date, period covered and saved original. A new section states what was searched, what was not found and the likely bias of the sources. Updating a note keeps its source numbers. Notes saved by earlier versions keep their form, also when updated, and the next quarter can continue from them. No migration is needed. The finance plugin ships its own copy of the rules and does not need the `obsidian` plugin.

After writing or updating a quarter note, the skill asks a second AI reader to check it, which takes about twice the time and cost. The check is often skipped unless your request allows subagents (separate AI helpers): add 「你可以使用 subagent」 (you may use subagents) to enable it. The reply says when it was skipped, and so does the note's method section.

The accompanying `obsidian` 5.3.2 patch moves the form rules of `obsidian-research` into the file shared with finance; ordinary research notes keep their form. Verification covers repository source tests and [27 real Claude Code note sessions from repository source at `28b1d82`](loom/2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules/evidence/acceptance-test-evidence.md#re-run-on-2026-12-24-at-28b1d8240f7f22832a984f7def35fc7bfa26e814), run in isolated folders, mostly on made-up material and without network access. All 23 quarter notes in the new form had the form described above, and updates kept their source numbers. Clear prose was only partly met: eight AI readings of four notes each still found 2 to 5 places that stop a reader. The second reader ran in 8 of 20 sessions whose request did not mention subagents, and in 4 of 4 that allowed them. Rules changed after that commit, on setting the cutoff first and on what the check may change, are covered by the source tests only. Copies installed from the marketplace, display in Obsidian and long research runs with downloads remain unverified.

The `obsidian-finance` 3.3.1 patch fixes a key leak and wrong indicator numbers. Errors from EDINET, the Japanese filing source, no longer contain your API key and now show why the request failed. When a filing search fails for only some dates, the result keeps the filings found and says how many dates failed and why; if EDINET rejects the key, the search stops with an error instead. In a Japanese data pack, an incomplete filing lookup (some dates failed, or a document could not be downloaded) now marks its section `partial`, and the pack exits 2 instead of 0. If you used an EDINET key and saw errors, consider replacing the key, because older output may contain it. In `technical-analysis`, MACD, RSI and ATR now follow the standard definitions, so their numbers differ from earlier versions: MACD at any history length, RSI and ATR mainly on short histories. RSI is now unavailable when the price did not move; earlier versions reported 100 and `overbought`. When a recent row has a missing or invalid price, the indicators that need it are reported as unavailable with a reason, instead of showing an older value. A zero price now counts as missing. A trading day with no row at all is not detected. For complete data, the Bollinger upper, middle and lower bands and the moving averages are unchanged, but %B (the price's position between the bands) and the signals now use unrounded values, which matters mostly for very low prices. In a comparison with the previous version on generated test prices, %B moved by at most 0.0001 for prices of 10 and above, and 1 of 3,000 price series changed a signal; for prices below 0.1, %B moved by up to 0.15, and 90 of 1,500 series changed a signal. Other prices can show larger changes. Existing notes are not rewritten, so indicator numbers saved in them stay as they were, and they need no migration. Scripts that ran `ta_client.py` directly must use `ta_compute.py` instead: `ta_client.py` no longer has a command and prints nothing when run. `ta_compute.py` reads price data with `--input`, does not fetch a ticker, and groups its results under `indicators` and `signals`. Verification covers repository source tests, offline simulated EDINET responses and the comparison above. No live EDINET key and no copy installed from the marketplace was tested.

The `obsidian-finance` 3.4.0 release lets U.S. company research download and read the insider transaction reports (SEC Form 4 and its amendments) published about a company in a chosen period. The note states the period covered and lists every filing that could not be read, with the reason. This needs the saved SEC contact (your name and email), which is sent only to SEC. In `technical-analysis`, the trend label now needs the closing price and the 50-day and 200-day averages to agree. It is `bullish` when the price is above the 50-day average and that average is above the 200-day average, `bearish` in the reverse order, and `neutral` for any other order or a tie. Earlier versions reported `bullish` whenever the price was above the 200-day average, unless the stricter `strong_bullish` applied, and never reported `bearish`. A label can therefore differ from one in a saved note even for the same prices. The conditions for `strong_bullish` and `strong_bearish`, the other signals and the indicator numbers are unchanged. The three quarterly research skills (U.S. company, Taiwan company and industry) no longer require a save for each section: the note can be saved in stages or as a whole once ready. The unfinished note with its in-progress marker is still created first. Existing notes are not rewritten and need no migration. Verification covers repository source tests with simulated SEC responses. Copies installed from the marketplace remain unverified.
