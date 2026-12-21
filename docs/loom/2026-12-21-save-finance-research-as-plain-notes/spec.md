# Save finance research as plain notes — spec
intent: 2026-12-21-save-finance-research-as-plain-notes@1f59be1
confirmed-behavior: 2026-12-21 @548a39f
pre-build-review: required — replaces the saved-research format that later quarters read, and removes documented Python interfaces

## Requirements

REQ-1 — A U.S. quarter leaves only readable files
  WHEN a U.S. company quarter is saved, the finance plugin shall add to the vault only research notes, original documents the notes cite, and data files useful to a reader, each with a name that identifies its content, and shall write no registration file, duplicate, extracted-text copy of a saved original, or JSON or other machine-data block inside a note; no limit applies to the number or format of data files such as CSV or Excel → Acceptance #1

REQ-2 — The same for Taiwan, industry and technical analysis
  WHEN a Taiwan company quarter, an industry quarter or a technical analysis is saved, the finance plugin shall leave only the kinds of files REQ-1 allows, and any chart it creates shall be an SVG vector file or a diagram written in the note, never a bitmap image → Acceptance #2

REQ-3 — The next quarter continues from the notes
  WHEN the next quarter is researched in a new conversation, the skill shall continue from only the previous quarter's notes and original documents, and shall show each comparable prior forecast beside the published actual and the difference, labelling a forecast written after that actual was published as reconstructed → Acceptance #3

REQ-4 — Manual edits survive and unclear forecasts are reported
  WHEN a saved note is updated, the skill shall keep the text the user edited or added, and IF a prior forecast's metric, period, unit or value cannot be identified, THEN the skill shall name what is unclear and leave that comparison open instead of guessing → Acceptance #4

REQ-5 — Key numbers are traceable and respect the cutoff
  The saved notes shall give each key number a source link, the source's publication date and the note's data cutoff, and WHERE a historical cutoff is requested, the notes shall use no information published after it, including later text already present in a prior note → Acceptance #5

REQ-6 — Old-format research still works and stays untouched
  WHEN the previous quarter was saved in the old format, the skill shall use its readable notes and original documents as the prior quarter without modifying, moving or deleting any existing file → Acceptance #6

REQ-7 — Two adjacent NVIDIA quarters demonstrate it
  WHEN the skill is run for two adjacent NVIDIA quarters in an isolated test folder, with the second quarter in a new conversation, the results shall satisfy REQ-1, REQ-3, REQ-4 and REQ-5 → Acceptance #7

REQ-8 — The replaced saving method is gone
  The shipped finance plugin shall contain neither the replaced saving code nor current instructions that require or claim it → Acceptance #8

## Design decision

Do: delete the storage layer and let the agent write ordinary Markdown with
host file tools, following one short shared convention. Do not add a
replacement helper, validator, index or sidecar.

- **Remove all eight storage scripts** (`research_store`, `market_research`,
  `research_markdown`, `industry_notes`, `industry_update`, `work_assessment`,
  `assess_work`, `market_evidence`) and the tests that only exercise them.
  agent-decided: the text-only pilot continued Apple, JPM and XOM without them;
  Python was kept then only for competing writes, which the user has given up.
- **One shared convention**, `obsidian-finance/references/research-notes.md`:
  file layout, properties, sources table, forecast table, update and
  continuation rules. The three quarterly skills link to it and drop their own
  save sections. agent-decided: one source of truth, and the skills shrink.
- **Layout.** Company: `<company folder>/cycles/<YYYYQq>/` with the existing
  `00`–`06`, `99` note names. Industry: the existing market/quarter folders and
  note names. Originals and data files go directly in the quarter's `data/`.
  New research creates no home, index or registration note, including the
  industry study home note, and does not edit an existing one; the market name
  and language come from the previous quarter's filenames; each overview links the previous quarter. agent-decided:
  retained names keep old and new quarters together, and updating an old index
  would modify an existing file.
- **Properties are flat and readable**: `title`, `type: research`, `ticker` or
  `market`, `quarter`, `as_of`, `status` (`partial` or `complete`), `updated`.
  Schema numbers, review ids and asset ids are dropped. Company identity comes
  from the listing market and ticker in the path plus the visible name.
- **Forecast table** in the forecast note: metric and basis, target period,
  unit, forecast value or range, forecast date and cutoff, basis. The next
  quarter copies those rows and adds actual, difference and the actual's source.
  A revised forecast adds a dated row and keeps the earlier one, because the
  comparison must use the last row whose information cutoff precedes the
  actual's publication. The row also states when it was written; one written
  after the actual was published is still compared but labelled reconstructed.
  This replaces the U.S. and Taiwan rules that reject such rows. Dates are taken
  from the note; no proof of non-alteration is claimed.
- **Reading prior notes.** Continuation lists the quarter folder and reads every
  note in it, including `- Update` notes. For an old-format quarter it may also
  read the readable part of old source notes, which hold the links and dates;
  all reads leave the files unchanged.
- **Earlier cutoffs.** Notes are updated in place, so carry forward only prior
  statements whose own source or forecast row is dated by the requested cutoff
  and leave the rest open. An earlier cutoff for a quarter already saved stays
  read-only, as today.
- **Company lookup.** Look in the listing-market path, then the legacy
  `investing/assets/equities/<asset-id>/` path, before creating a folder;
  continue a legacy study in place.
- **Industry citation in a company note.** Read the industry note, cite its
  original source, and check that source's publication date against the company
  cutoff. This replaces the helper's `cite` output and `market-claims.md`.
- **No U.S. templates folder.** One note skeleton in the shared convention
  replaces the 13 templates; synthesis table columns move to its reference.
- **Locally made transcripts.** When only a recording exists, a readable
  transcript cited by the notes is a data file, labelled as locally transcribed
  and linked to the recording. It is not a copy of a saved original.
- **Industry pending work** (company follow-ups and expansion limit) becomes a
  visible checklist in the overview, replacing the JSON `pending` list.
- **Acquisition is unchanged** and writes to a temporary folder outside the
  vault. Only originals actually cited are copied in, under readable names such
  as `NVDA 10-K FY2025.html`. Companyfacts responses, manifests and receipts
  stay out. When only machine data exists for a cited series, save the used rows
  as CSV.
- **Monthly aggregation and forecast comparison** become written rules with a
  visible calculation table: complete non-overlapping months, one definition,
  summed numerators over summed denominators for shares.
- **Manual edits.** Read the note immediately before writing and edit only the
  affected passages. If a user edit conflicts with evidence, keep it, place the
  dated finding beside it and report the difference.
- **Save order.** Write the overview last. A quarter folder with notes but no
  overview is unfinished work, and so is a note whose `updated` date is later than
  the overview's: read those notes and continue.
- **Updating an old-format quarter** adds one new note named
  `<existing prefix> - Update <YYYY-MM-DD>.md`; old files stay as they are.
  agent-decided: the only choice that honors both the update request and REQ-6.
- **Charts are vector or text.** Generated charts use SVG files or Mermaid in the
  note; no PNG or JPEG is generated. Bitmaps inside a cited original document are
  left as published. user-decided on 2026-12-21 (avoid bitmap files).
- **Technical analysis** keeps its note plus SVG chart. Omitting the raw snapshot
  becomes the script default, saving requires the prepared note, and the note no
  longer cites the snapshot hash. An explicit user request can still retain it.
- **Shared path contract** loses its helper calls; its byte-identical copy in
  the `obsidian` plugin changes with it. Versions: finance 1.4.0 → 2.0.0
  (documented interfaces removed), obsidian patch bump. agent-decided per
  AGENTS.md rule 6.
- **Given up**: concurrent-run protection, altered-original detection and
  automatic old versions. user-decided on 2026-12-21; not reintroduced here.
- **Verification**: NVIDIA FY2025Q4 then FY2026Q1 from empty in an isolated
  vault; separately, FY2026Q1 from a copy of the real old-format FY2025Q4, with
  a file listing and hashes before and after held outside the vault as test
  evidence only.

PRINCIPLES.md non-negotiable 1 pins the no-migration rule; 2 pins REQ-8;
3 pins leaving valuation, comps, screening and Japan alone.

## Alternatives considered

- Keep the helper and only hide its JSON — leaves the small files and 4,701 lines of code in place.
- Move machine records to a hidden folder or outside the vault — a moved or synced vault would lose continuation, and the records still duplicate the notes.
- A small new helper that validates notes — restarts the rebuild the user rejected; reviewable text rules and an actual two-quarter run cover the need.
- Convert existing NVIDIA and semiconductor research — out of scope and modifies existing files.
- Keep company and vault index notes — duplicates the folder view and needs edits to existing files.
- Do U.S. only first — the shared storage code would have to remain and be described twice.

## Current state evidence

- Forward: `obsidian-finance/skills/us-equity-research/SKILL.md` §2 and §4 call `research_store.discover` and `publish`; the Taiwan skill's `## 保存與接續` and industry `## Publish and hand off` do the same through shared scripts.
- Reverse: callers and dependents are those three skills, the U.S. skill `README.md` and 13 `templates/`, `industry-and-competition.md` (`cite`, `market-claims.md`), `earnings-call-sources.md`, `report-writing.md`, root `README.md`, `obsidian-finance/references/research-paths.md` ("Company studies"), its copy in `obsidian/references/`, `skills/industry-research/references/record.md`, forecast and method references, `obsidian-finance/README.md` from "Folder-grounded agent research" onward, and 15 test files that execute the storage code (3,809 lines). Mixed tests that also guard kept behaviour (memo merge, path parity, expansion limit, plugin metadata) are rewritten, not deleted.
- Error: `publish` raises `ValueError` or `OSError` on a contract mismatch or changed file, and an interrupted save leaves `.equity-update.json` or `.industry-stage-*` that blocks resumption.
- Data: the vault's NVIDIA 2025Q4 study has 72 files including its home notes, 10 of them readable; its overview has 565 machine lines out of 607. Industry notes embed `industry-research-data` JSON written by `market_research.py`.
- Boundary: stops at saving and continuation. The U.S. `scripts/acquire.py`, the Taiwan acquisition scripts, the one-off memo flow (§6), the other 13 moved-in skills and the vault's existing files are not changed.

## UI flows

Files the user sees after one company quarter (U.S. example):

```text
investing/assets/stocks/us/nvda/cycles/2026Q1/
  2026Q1 NVDA NVIDIA - 00 Research Overview.md
  2026Q1 NVDA NVIDIA - 01 Financial Analysis.md
  ... 02 to 06, only the ones researched
  2026Q1 NVDA NVIDIA - 99 Investment Synthesis.md
  data/
    NVDA 10-Q FY2026Q1.html
    NVDA revenue by segment.csv
```

What the user sees in a note: a short property list, the question and
conclusion, analysis with tables, then a sources table with name and link,
publication date, period and local original. The overview shows the conclusion,
links to the notes, prior forecasts against actuals, open items and a link to
the previous quarter.

| Case | What the user does | What they see |
| --- | --- | --- |
| First quarter (nothing saved) | asks to research a company quarter in a chosen vault | the folder above appears; the overview says no earlier forecast exists to compare |
| In progress | waits | messages naming the source being checked; finished notes appear one by one, the overview last |
| Next quarter, new conversation | asks for the next quarter | a new quarter folder; the overview has a table of prior forecast, actual, difference and source; a forecast written after the result was public is marked reconstructed |
| Prior forecast unclear | asks for the next quarter | the comparison is marked open with the missing metric, period, unit or value; the user can correct the earlier note and ask again |
| Missing evidence | asks for a quarter whose source is unavailable | the finished notes are saved as partial; the overview names what is missing, where it was searched and which conclusion waits for it |
| Update after a manual edit | edits a note, then asks for an update | the edit is still there; new findings are added; if they conflict, both are shown and the reply says so |
| Interrupted run | asks again | the skill lists the notes already saved and continues with the rest |
| Cannot write to the folder | asks for a quarter | the reply names the file that failed and what was saved; the user fixes access or chooses another folder and asks again |
| Historical cutoff | gives a past date | the notes show that cutoff; later information is absent |
| Earlier cutoff for a saved quarter | asks to view a saved quarter as of an earlier date | the answer appears in the conversation; the saved notes are unchanged |
| Old-format previous quarter | asks for the next quarter | the new quarter uses the new form and links the old overview; old files are unchanged |
| Update an old-format quarter | asks for an update to it | one new note ending `- Update <date>` in that quarter's folder; old files are unchanged |
| Industry quarter | asks for a market quarter | the same quarter note names as today without data blocks and no market home note; originals and data files under `data/`; pending companies as a checklist |
| Technical analysis | asks to save it | one note and one SVG price chart shown inside it; raw price data is saved only when asked for |
