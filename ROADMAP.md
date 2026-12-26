# Roadmap

Stages as of 2026-11-14. Version 4.0.0 removes the wiki and daily-news mechanisms.
No future implementation or vault migration is authorized by this document.

## 0. Independent baseline and transition

Transfer source, history, licenses and existing tests; provide independent
metadata and transition documentation. Next: isolated Codex installation and note
creation (W3), then evidence for each additional host.
Exit: traceable source differences, passing existing tests, observed fixture use,
and a reviewed host-specific switch/rollback path. File parity is insufficient.
Open: supported hosts, release freshness and publication visibility.

## 1. Wiki and daily-news retirement

Version 4.0.0 removes eight wiki skills and daily-news-digest, leaving 14 skills.
General daily notes, topic research, web/video extraction, note writing and
ordinary wikilinks remain. Existing vault output and settings are preserved;
source changes do not refresh installed caches or active sessions.
No replacement is selected. Compare direct search, curated collections and
other organization against real retrieval needs before proposing one.
Existing vault data changes require separate design and authorization;
plugin removal does not authorize deleting user notes.

## 2. YTSS and RLSS integration

Inspect real interfaces and standalone behavior before choosing invocation or
code integration. Define setup, versions, source/output paths, credentials,
providers, duplicates, progress, interruption and retries.
Exit: isolated real-video and real-article cases, failure/resume evidence per
supported host, and preserved standalone operation.
Open: packaging, ownership, costs and host/network requirements.

## 3. Resumable multi-note research

Define a concrete investigation, overview, cited topic notes and synthesis.
Preserve progress and uncertainty across user-triggered sessions with explicit
stop conditions and budget limits. Unattended scheduling is a separate decision.
Exit: interrupted/resumed investigation, conclusion-to-source traceability,
changed/contradictory evidence handling and an honest incomplete result.
Open: persistence format, review boundaries, budgets and scheduling support.

## 4. Simpler finance research

Proposed 2026-12-21. kouko confirmed 4a that day; each later stage still needs its
own confirmed intent and merge decision.

Goal: one company-research flow that writes readable Obsidian notes and
continues from them the next quarter. The vault holds notes, original documents
and data files a reader can use, with no machine-only files or blocks.

Decisions by kouko on 2026-12-21:

- Quarterly company research and the investment memo become one flow.
- Simplify by removing code from the existing research skills. Do not start
  another small rebuild: the
  [2026-11-15 scope study](docs/loom/research/2026-11-15-finance-first-slice-scope.md)
  and the
  [2026-11-21 text-only pilot](docs/loom/2026-11-21-finance-recovery-and-text-pilot/evidence/pilot-results.md)
  already covered that ground.
- Japan is the first new market.
- No limit on the number or format of reader-usable data files.

Given up explicitly, and not to be reintroduced without a new request:

- Protection against two runs updating the same company at once.
- Automatic checks that saved originals were not altered.
- Automatic saving of old versions before each edit.

Still required: the user's manual edits, source links and data cutoff dates.

| Stage | Result | Status |
|---|---|---|
| 4a. Plain notes | U.S., Taiwan, industry and technical research save only notes, originals and reader-usable data files; the next quarter continues from them | [Intent](docs/loom/intent/2026-12-21-save-finance-research-as-plain-notes.md) merged (PR #54, 2026-12-21) |
| 4a-2. One note per quarter | Each company or industry quarter is one note, with its files in `data/<YYYYQq>/`; quarters saved earlier as several notes stay untouched and can be continued from | [Intent](docs/loom/intent/2026-12-22-save-each-research-quarter-as-one-note.md) merged (PR #55, 2026-12-22) |
| 4a-3. File size limit and no SEC contact | Saved originals over 5 MB are linked instead of kept; research continues from company sites when no SEC contact is given | [Intent](docs/loom/intent/2026-12-23-limit-saved-file-size-and-research-without-sec-contact.md) merged (PR #56, 2026-12-23) |
| 4a-4. Worth investing, by horizon | Each full U.S. or Taiwan company quarter answers whether the stock is worth investing in for the short, medium and long term, with a confidence level; missing data lowers confidence instead of withholding the conclusion | [Intent](docs/loom/intent/2026-12-23-answer-worth-investing-by-horizon.md) merged (PR #57, 2026-12-23) |
| 4a-5. Single rating only when asked | A plain question whether a U.S. or Taiwan-listed stock is worth buying goes to the quarterly research; `investing-team` gives a single rating on explicit request | [Intent](docs/loom/intent/2026-12-23-give-single-rating-only-when-asked.md) merged (PR #58, 2026-12-24) |
| 4a-6. Quarter notes by the Obsidian note rules | New U.S., Taiwan and industry quarter notes open with a summary box and table of contents, cite sources by number and end with a numbered source list; older notes keep their form | [Intent](docs/loom/intent/2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules.md) merged (PR #61, 2026-12-26) |
| 4b. One company flow | Valuation and peer comparison are part of U.S. and Taiwan company research, with a short version for a quick look | Not started |
| 4c. Remove the rest | Proposed: screener, portfolio review, KPI store, Korea and China code, shared cache | Not started; list needs confirmation |
| 4d. Japan | Japanese companies in the same flow | Not started |

4a comes first because every run adds clutter, and because later stages would
otherwise have to integrate with the saving code it removes.

Paused: `fix/2026-12-21-fix-finance-key-leak-indicators-and-memo` holds an intent
and a draft spec only. Its indicator and key-leak parts are fixed in
`obsidian-finance` 3.3.1 under a [separate intent](docs/loom/intent/2026-12-26-fix-finance-key-leak-and-indicators.md);
4b supersedes its memo part. With versions before 3.3.1, do not set an EDINET key
or rely on MACD values.
