# NVIDIA two-quarter run and related skill runs

Run on 2026-12-21 for plan task W3-01. Each skill run used a fresh agent that saw
only an exported copy of the plugin and wrote to a scratch vault. The three exports
match commits `f169fad`, `1fbd00a` and `3003e2d` file for file (555 files each). The scratch
vaults are temporary and are not stored in this repository.

Counts, hashes and note contents below were re-derived from the saved files. How the
agents were started, and the stopped process in the Taiwan run, are reported by the
orchestrator and cannot be proved from those files.

## Runs

"Data files" means everything in the quarter's `data/`, originals included.

| # | Run | Plugin | Cutoff | Result |
|---|---|---|---|---|
| 1 | NVIDIA 2025Q4, empty vault | `f169fad` | 2025-03-12 | 8 notes, 24 data files |
| 2 | Simulated user edits to 2025Q4 | none | n/a | A personal remark added in one note; one earnings-per-share forecast row made unclear in another |
| 3 | NVIDIA 2026Q1, continued from run 2 | `1fbd00a` | 2025-06-11 | 8 notes, 9 data files; all 32 files of 2025Q4 match their hashes from before the run |
| 4 | Simulated user edits to 2026Q1, then an update about H20 export licenses | `1fbd00a` | 2025-07-16 | 6 notes changed, no file added; both edits and all 10 forecast rows kept |
| 5 | NVIDIA 2026Q1, continued from a copy of the user's old-format study | `f169fad` | 2025-06-11 | 3 notes, 4 data files added; all 82 existing files match their hashes from before the run |
| 6a | Taiwan 1611, 2025Q3 | `f169fad` | 2025-11-30 | 3 notes, 12 data files |
| 6b | Global smartphones, 2024Q3 | `f169fad` | 2024-11-30 | 4 notes, 30 data files |
| 6c | Taiwan 1611, 2025Q4, continued from 6a | `3003e2d` | 2026-03-31 | 3 notes, 4 data files; all 12 prior forecast rows compared, all `reconstructed` |
| 6d | Global smartphones, 2024Q4, continued from 6b | `3003e2d` | 2025-02-28 | 4 notes, 3 data files; of 12 prior forecast rows, 6 compared (4 `reconstructed`), 5 left open, 1 replaced by its publisher |
| 7 | Technical analysis, `test_default_note_and_svg` in `test_technical_report.py` | working tree | synthetic prices | The real command saved one note and one SVG, nothing else |

No hash list was taken before runs 6c and 6d. The agents reported the earlier quarters
unchanged. File times agree: the last change to any of the 15 files of 2025Q3 is 17:25
and to any of the 34 files of 2024Q3 is 17:13 on 2026-12-21, before the plugin copy for
these runs was made at 17:54.

After all runs, the 82 files listed from the user's real vault still matched the
hashes taken before the first run.

## Forecast against actual, checked by hand

The 2026Q1 overview copied the 2025Q4 forecast rows. The actuals were compared with
the saved press release, `NVDA 8-K Q1 FY2026 press release.html`, dated 2025-05-28.

| Metric, Q1 FY2026 | Forecast | Actual in the note | Press release | Result in the note |
|---|---|---|---|---|
| Revenue, GAAP | $43.0–45.1 billion | $44.06 billion | $44,062 million | inside; `reconstructed` |
| Data Center revenue | $38.8–40.9 billion | $39.11 billion | $39.1 billion | inside; `reconstructed` |
| Gross margin, non-GAAP | 70.5–71.5% | 61.0% | 61.0% | 9.5 points below the range; `reconstructed` |
| Earnings per share (row made unclear) | "0.9-odd", "around next quarter", no unit | blank | $0.76 GAAP, $0.81 non-GAAP, $0.96 without the H20 charge | not compared; names the unclear period, unit, value and basis |

The four fiscal-year 2026 rows were left `open: not yet published`. The note did not
switch to the 71.3% margin that excludes the H20 charge, which would have turned the
miss into a hit.

## Acceptance lines

| Line | Observed | Limits |
|---|---|---|
| 1. A U.S. quarter leaves only readable files | Runs 1 and 3 left only `.md`, `.html`, `.csv` and `.svg` files with readable names. A scan of the notes found no JSON or YAML blocks and no hashes; the only fenced blocks are Mermaid. | Run 1 predates the narrower `data/` rule: 8 of its 24 data files are other companies' filings. Run 3 followed the new rule and saved only NVIDIA documents and data. |
| 2. The same for Taiwan, industry and technical analysis | Runs 6a to 6d and 7 left no JSON files, registration files or machine-data blocks. 6c and 6d followed the narrowed `data/` rule: only the company's own documents, official statistics and CSV files. | 6a and 6b predate that rule and hold files it now excludes: a text copy of two other companies' announcements in 6a; news pages and company results in 6b. Run 7 is a test with synthetic prices, not an agent run. |
| 3. The next quarter continues from the notes | Run 3 read the 2025Q4 notes, copied the forecast rows and compared the published ones. Run 5 did the same from old-format notes. | Every comparison in runs 3 and 5 is `reconstructed`, because the forecasts were written after the actuals came out. |
| 4. Edits survive; unclear forecasts are reported | The 2025Q4 edits are unchanged after runs 3 and 4, and both 2026Q1 edits are still there after run 4. The unclear row was reported, not guessed. | The edits were scripted, not made by the user in Obsidian. |
| 5. Numbers are traceable and respect the cutoff | Every note has a Sources table with links and dates, and an `as_of` cutoff. No listed source was published after its note's cutoff. | Daily prices were downloaded on 2026-12-21 and are labelled so. The source-date scan covers the Sources tables, not every sentence. |
| 6. Old-format research still works and is untouched | Run 5 used the old quarter as the previous quarter; all 82 files are unchanged. | One old study, on the plugin before the wording fixes. It covered only financial analysis, forecast and overview. |
| 7. Two adjacent NVIDIA quarters in a separate vault | Runs 1 to 4 show lines 1, 3, 4 and 5 for 2025Q4 and 2026Q1. | The first quarter used `f169fad` and the second `1fbd00a`; the pair was not repeated on one version. |

## Wording defects the runs found

Fixed in `1fbd00a`:

- "Originals the notes cite" let news pages and other companies' releases into
  `data/`. Only official documents of the company or market studied are saved now.
- The order for choosing among prior forecasts was unclear. Scenario ranges, replays
  and values seen after the cutoff had no written treatment.
- `status` did not say whether undisclosed details or unrequested roles make a note
  `partial`.
- The industry skill could not record companies without starting their research, sent
  every market to the U.S. skill, and could wait forever for unsupported markets.
- The U.S. references did not state the SEC command's limits, whether prices
  downloaded later are allowed, or one set of outlook periods.
- The Taiwan receivables rule assumed an overdue bucket that not every issuer reports.

Fixed in the commit before this file, `fix(obsidian-finance): settle how updates treat
unchanged forecasts` (`5046ed4`), after run 4 and not rerun:

- The U.S. skill asked for a new dated forecast row on every update, while the shared
  convention adds one only when a forecast changes.
- Nothing said how to set `as_of` after a partial recheck, or whether a narrow update
  must refresh prices.

Fixed in `fix(obsidian-finance): carry open forecasts forward and mark interrupted
updates`, the commit before the one that added runs 6c and 6d. No agent run has
exercised this wording:

- An open forecast could drop out after one quarter, and an update interrupted on the
  same day left no trace.
- Restated actuals, approximate measures and reuse of an earlier quarter's original had
  no rule. Run 6d compared an iOS forecast with Apple shipments; the new rule leaves
  that row open.
- Company lookup expected the listing market in the notes' text.
- A record-only industry request did not say which companies to save.
- The Taiwan skill did not separate a full-year request from a fourth-quarter one, or
  require the same classification when subtracting nine months from the full year.

## Limits

- Public data was fetched in December 2026, long after the cutoffs. The forecasts are
  replays and say nothing about forecasting skill.
- Agents saw later values in search results. The forecast notes from runs 1, 3 and 4 say
  so and say those values were not used; that cannot be proved from the files.
- In run 6a the orchestrator stopped the skill's own CPU transcription process, so that
  step was not completed. The saved transcript came from a separate GPU run.
- Nothing was opened in the Obsidian app, and no installed plugin was tested.
- Acceptance line 8, removal of the old storage code, is outside this task.
