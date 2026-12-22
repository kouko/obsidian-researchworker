# Quarter runs with one note per quarter

Run on 2026-12-22 and 2026-12-23 in isolated temporary vaults. Each run
used a new agent that was given the user's request, the vault path and a source
copy of the plugin. These are source-copy runs: an installed plugin copy and a
fresh host session were not tested. The user's own vault was not written.

The main session, not the running agent, produced the checks below by comparing
file hashes, headings, links, units and sampled figures.

## Runs

| Run | Plugin source | Request | Result |
|---|---|---|---|
| NVIDIA 2026Q2, first part | `3777fa6` | Continue from eight-note 2026Q1; stopped after two analysis sections | One note, `partial`, marker listing seven sections |
| NVIDIA 2026Q2, resumed | `3777fa6` | New agent: "continue 2026Q2" | Seven sections written, marker removed, `partial` |
| NVIDIA 2026Q2, narrow update | `c66366c` | New agent: change the required return from 11.5% to 10% | Three sections changed |
| NVIDIA 2026Q3 | `c66366c` | New agent: continue to 2026Q3 | One note from the single 2026Q2 note, `partial` |
| Taiwan 1611 2025Q3 | `3777fa6` | Financials, next-quarter revenue forecast and conclusion only | One note, `complete` |
| Semiconductors 2025Q2 | `3777fa6` | Continue from five-note 2025Q1 | One note, `complete` |
| Semiconductors 2025Q2, rerun on 2026-12-23 | `0259de7` | New vault: market size, foundry share and DRAM share only | One note, `partial` |

`c66366c` clarifies four saving instructions that the earlier runs showed to be
unclear. The first Taiwan and industry runs were not repeated after it.

Acceptance testing found the first semiconductor note wrongly `complete`: a
requested market-share conclusion was waiting for figures published after the
cutoff. `0259de7` clarified the status rule. The narrow rerun met the same gap
and ended `partial`, naming both waiting conclusions under 未完成事項.

## Checks

| Acceptance | Observation |
|---|---|
| 1, 2, 9: one note | Each quarter added one note directly in the company or industry folder, with files in `data/<YYYYQq>/`. No quarter folder, home, index or topic note was added. The industry note holds its companies as sections. |
| 1: content | No JSON block, PNG, JPEG or other bitmap in any new note or data folder. Charts are SVG; one Mermaid diagram. |
| 3, 9: no repetition | One profile, one open-items list and one sources table per note; no repeated table row. |
| 4: units | No 十億 or 百萬 in any new note or SVG. 2026Q2 converted eleven forecast rows from millions to 億美元. |
| 5: several notes | 2026Q2 took its forecasts from the eight 2026Q1 notes: 16 rows, 8 compared, 8 open. |
| 5: one note | 2026Q3 took its forecasts from the 2026Q2 note: 20 rows, 8 compared, 12 open. The agent reported opening no older quarter's note. |
| 6: manual edits | Three hand-written passages were added in three sections. All three survived the resume, the narrow update or both. In the narrow update ten of thirteen sections and the properties stayed byte-identical, and no other file changed. |
| 7: unfinished work | The interrupted note named its seven missing sections under 未完成事項. The resumed run shortened the marker after each section, then removed it. |
| 8: old notes | All 101 files in the NVIDIA vault and all 9 in the industry vault kept their hashes. |

Sampled figures matched the saved originals: NVIDIA revenue, gross profit,
operating income and net income for both quarters; 1611 net profit and revenue;
WSTS first-half growth by product.

Note lengths: NVIDIA 2026Q2 898 lines before the narrow update, NVIDIA 2026Q3
965, semiconductors 297, Taiwan 236.

## Limits found

- The first Taiwan run wrote all its sections in one pass after creating the
  note, so an interruption would have lost them. `c66366c` now asks for each
  section to be saved when finished; the 2026Q3 run did so.
- SEC EDGAR was not contacted, because the runs could not send contact details.
  Filings came from NVIDIA's investor site; Form 4, 8-K and amendments are
  recorded as gaps in the notes.
- Every NVIDIA forecast row was written after the results it is compared with,
  because the quarters were replayed on one day. The notes label them
  `reconstructed`, and same-day rows for one target could not be superseded.
- A forecast whose exact actual is never disclosed stays open in every later
  quarter. This rule predates the change.
- `tw-equity-research` ships three reference templates that no instruction links
  to (`financial-analysis.md`, `synthesis.md`, `valuation-and-risk-template.md`).
  The Taiwan run did not open them. This predates the change.
