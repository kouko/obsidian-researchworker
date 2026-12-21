# Moving investing-toolkit content into obsidian-finance — acceptance test evidence

Tried on 2026-12-21, in a clean copy of the project at a66830ca6505a32a1d1c4979e042e65a16fc59a0.

## Clean copy and setup check

- Clean copy: `git worktree add --detach /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt a66830ca6505a32a1d1c4979e042e65a16fc59a0`. `git worktree list` shows `/private/tmp/claude-501/s/115009177689/scratchpad/acc-wt  a66830c (detached HEAD)`. `git rev-parse HEAD` in that worktree = `a66830ca6505a32a1d1c4979e042e65a16fc59a0`; `git status --porcelain` was empty at start. All commands below ran from `/private/tmp/claude-501/s/115009177689/scratchpad/acc-wt` unless another directory is named.
- README setup (repository root `README.md`, "Existing checks"): "With Python, pytest and Node.js already available, run from the repository root: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`" (`README.md:84-89`). No package installation or build step is needed; the shipped skills are plain files and Python standard-library scripts.
- Tool versions in the clean copy: `python3 --version` -> `Python 3.15.3`; `python3 -m pytest --version` -> `pytest 9.1.1`.
- Package suite command (recorded, NOT run here — left to `finalize-review`): `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`. Only focused test groups covering individual criteria were run; each group's command and result is recorded below and in its section.
- Change under test: `git diff --shortstat 314e571..HEAD` -> `503 files changed, 267757 insertions(+), 26 deletions(-)`. Top-level path counts: `.claude-plugin` 1, `.gitattributes` 1, `.github` 1, `docs` 3, `obsidian` 1, `obsidian-finance` 495, `README.md` 1. `git diff --name-only 314e571..HEAD | grep -c -E "monkey-skills|domain-teams"` -> `0`.
- Moved-content manifest check (`obsidian-finance/tests/data/moved_content_manifest.json`, `source_commit` `02b7581440f89d0ea91d0b6d83ec45d5811918a2`): 208 entries; for each entry `sha256` matches the source file under `/Users/kouko/.claude/plugins/marketplaces/monkey-skills` (0 source mismatches) and the shipped file matches `shipped_sha256` when present else `sha256` (0 shipped mismatches); 36 entries carry `shipped_sha256` (adapted copies: router-delegation renames, path rewrites, schema `$id`/description updates), 172 are byte-identical to source.

Focused test groups run (all from the clean worktree, `-q -p no:cacheprovider`):

| Group | Command | Result |
|---|---|---|
| G1 | `python3 -m pytest obsidian-finance/tests/test_router.py obsidian-finance/tests/test_skill_structure.py obsidian-finance/tests/test_plugin_metadata.py obsidian-finance/tests/test_path_conventions.py obsidian/tests/test_vault_search.py -q -p no:cacheprovider` | `155 passed, 1 skipped in 4.68s` |
| G2 | `python3 -m pytest obsidian-finance/tests/test_technical_analysis_indicators.py obsidian-finance/tests/test_ta_compute_short_history_unavailable.py obsidian-finance/tests/test_technical_analysis.py obsidian-finance/tests/test_technical_report.py obsidian-finance/tests/test_technical_snapshot.py obsidian-finance/tests/analysis/test_analysis_technical.py -q -p no:cacheprovider` | `57 passed in 1.17s` |
| G3 | `python3 -m pytest obsidian-finance/tests/test_us_equity_memo_merge.py obsidian-finance/tests/test_investing_team_without_domain_teams_ships_gate_agents.py obsidian-finance/tests/test_pack_inventory_invalid_utf8_exits_usage.py -q -p no:cacheprovider` | `6 passed in 0.09s` |
| G4 | `python3 -m pytest obsidian-finance/tests/test_cross_skill_references.py obsidian-finance/tests/test_moved_docs.py obsidian-finance/tests/test_moved_skills_verbatim.py obsidian-finance/tests/test_pack_cn_methodology_path_resolves.py obsidian-finance/tests/test_research_paths_contract.py -q -p no:cacheprovider` | `17 passed in 0.10s` |
| G5 | `python3 -m pytest obsidian-finance/tests/test_research_continuation.py obsidian-finance/tests/test_multi_quarter_order.py obsidian-finance/tests/test_quarter_publication.py obsidian-finance/tests/test_tw_equity_workflow.py obsidian-finance/tests/test_industry_notes.py obsidian-finance/tests/test_industry_update.py -q -p no:cacheprovider` | `135 passed in 10.97s` |
| G6 | `python3 -m pytest obsidian-finance/tests/test_conftest_network_optin_selected.py obsidian-finance/tests/integration/test_cross_layer_chains.py obsidian-finance/tests/report/test_pack_inventory.py obsidian-finance/tests/report/test_phase4_input_bundle.py -q -p no:cacheprovider` | `77 passed in 4.27s` |
| Network-skip spot check | `python3 -m pytest obsidian-finance/tests/analysis/test_etf_aggregator_live.py -q -p no:cacheprovider` | `2 skipped in 0.01s` |

Isolated environments used for install / fresh-session checks (none touched the user's real `~/.claude` or `~/.codex`):

- Claude Code single-plugin config: `CLAUDE_CONFIG_DIR=/private/tmp/claude-501/s/115009177689/scratchpad/claude-config` (only obsidian-finance installed from the clean worktree marketplace).
- Claude Code both-plugins config: `CLAUDE_CONFIG_DIR=/private/tmp/claude-501/s/115009177689/scratchpad/claude-config-both` (obsidian-finance + investing-toolkit + domain-teams).
- Codex single-plugin home: `CODEX_HOME=/private/tmp/claude-501/s/115009177689/scratchpad/codex-home` (auth linked to the existing Codex login; no credential copied; only obsidian-finance installed).
- Codex both-plugins home: `CODEX_HOME=/private/tmp/claude-501/s/115009177689/scratchpad/codex-home-both`.

## 1. 只安裝 obsidian-finance（不安裝 monkey-skills）時，對話中可用的財務技能包含原 investing-toolkit 的全部功能與 investing-team，共 18 個技能：資料取得、7 個分析技能、4 個報告技能、investing-team、路由 using-obsidian-finance，以及既有的 us-equity-research、tw-equity-research、industry-research、technical-analysis。

- How I tried it:
  - Added the clean-worktree marketplace and installed only obsidian-finance into the isolated Claude config, then listed plugins and read the plugin's component inventory:
    - `CLAUDE_CONFIG_DIR=.../claude-config claude plugin marketplace add /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt`
    - `CLAUDE_CONFIG_DIR=.../claude-config claude plugin install obsidian-finance@obsidian-researchworker --scope user`
    - `CLAUDE_CONFIG_DIR=.../claude-config claude plugin list`
    - `CLAUDE_CONFIG_DIR=.../claude-config claude plugin details obsidian-finance@obsidian-researchworker`
  - Added the same marketplace and installed only obsidian-finance into the isolated Codex home (`CODEX_HOME=.../codex-home /Users/kouko/.local/bin/codex plugin marketplace add ...`; `codex plugin add obsidian-finance@obsidian-researchworker`; `codex plugin list --marketplace obsidian-researchworker`), then opened a fresh non-interactive session that could only answer from the skills loaded in that session: `CODEX_HOME=.../codex-home /Users/kouko/.local/bin/codex exec --cd /private/tmp/claude-501/s/115009177689/scratchpad/walk --sandbox read-only --skip-git-repo-check --color never --output-last-message .../codex_last.txt - < .../codex_prompt.txt`. The prompt asked: (1) list every finance-related skill available in this session; (2) name the single skill for (a) computing RSI-14/MACD/Bollinger/ATR/SMA from a provided OHLCV JSON offline, (b) writing a one-off equity memo for AAPL, (c) translating a sentence; (3) whether using-investing-toolkit is available.
  - Ran focused test group G1 (includes `obsidian-finance/tests/test_skill_structure.py::test_no_unexpected_skills`, `::test_skill_count_pr1_floor`, `test_plugin_metadata.py`, `test_router.py`).
- What came back:
  - `claude plugin list` in the isolated config: `obsidian-finance@obsidian-researchworker`, `Version: 1.4.0`, `Scope: user`, `Status: ✔ enabled`; no monkey-skills marketplace or investing-toolkit/domain-teams plugin present.
  - `claude plugin details obsidian-finance@obsidian-researchworker`:
    - `obsidian-finance 1.4.0`
    - `Description: 18 finance skills for quarterly U.S. equity research with SEC data, Taiwan-listed company research with tw-equity-research, quarterly market research, standalone U.S. stock technical analysis in Obsidian, and the investing data, analysis and report pipeline skills with investing-team.`
    - `Skills (18)  analysis-comps, analysis-dcf, analysis-kpi, analysis-macro-regime, analysis-portfolio, analysis-screener, analysis-xval, data-markets, industry-research, investing-team, report-kpi-tearsheet, report-portfolio-review, report-screener-list, report-stock-snapshot, technical-analysis, tw-equity-research, us-equity-research, using-obsidian-finance`
    - `Agents (1)  data-fetcher`; `Hooks (0)`; `MCP servers (0)`; `LSP servers (0)`.
  - `codex plugin list --marketplace obsidian-researchworker` in the isolated home: `obsidian@obsidian-researchworker  not installed`; `obsidian-finance@obsidian-researchworker  installed, enabled  1.4.0`.
  - Fresh Codex session (Codex v0.179.0, model `gpt-6.3-astra`, provider `openai`, session `01a2967e-878e-7433-828e-f26bbd0d7faa`, exit 0) answer:
    - `1. obsidian-finance:analysis-comps, obsidian-finance:analysis-dcf, obsidian-finance:analysis-kpi, obsidian-finance:analysis-macro-regime, obsidian-finance:analysis-portfolio, obsidian-finance:analysis-screener, obsidian-finance:analysis-xval, obsidian-finance:data-markets, obsidian-finance:industry-research, obsidian-finance:investing-team, obsidian-finance:report-kpi-tearsheet, obsidian-finance:report-portfolio-review, obsidian-finance:report-screener-list, obsidian-finance:report-stock-snapshot, obsidian-finance:technical-analysis, obsidian-finance:tw-equity-research, obsidian-finance:us-equity-research, obsidian-finance:using-obsidian-finance`
    - `2. a. obsidian-finance:technical-analysis  b. obsidian-finance:us-equity-research  c. NONE`
    - `3. NO`
  - No `investing-toolkit:*` or `domain-teams:*` skill was listed in the single-plugin session.
  - G1: `155 passed, 1 skipped in 4.68s`.
- Evidence: command outputs above; `obsidian-finance/skills/` contains exactly 18 skill directories at HEAD (base 314e571 had 4); `obsidian-finance/tests/test_router.py::test_router_covers_all_18`; `obsidian-finance/tests/test_skill_structure.py::test_no_unexpected_skills`; `obsidian-finance/tests/test_plugin_metadata.py::test_plugin_json_description_mentions_finance_skills`.

## 2. 合併後的 technical-analysis 同時提供既有技術分析（近期日線的價量分析、短中長期展望、可存成 Obsidian 筆記）與原 analysis-technical 的技術指標計算（RSI-14、MACD-12-26-9、Bollinger-20、ATR-14、SMA-20-50-200）；給定 OHLCV JSON 時可產出指標 JSON，且不需要網路。

- How I tried it:
  - Generated local OHLCV fixtures with `.../scratchpad/walk/make_ohlcv.py`: `ohlcv_220.json`, `ohlcv_50.json`, `ohlcv_10.json` (synthetic weekday bars; no network).
  - Ran `python3 obsidian-finance/skills/technical-analysis/scripts/ta_compute.py --input .../ohlcv_220.json` (and the 50- and 10-row files), capturing stdout.
  - Offline check: `.../scratchpad/walk/offline_run.py` monkeypatched `socket.socket`, `socket.create_connection` and `socket.getaddrinfo` to raise, then executed `ta_compute.py` via `runpy` with `--input ohlcv_220.json`; compared with the normal-run output using `cmp ind_220.json ind_220_offline.json`.
  - Checked imports of the technical-analysis scripts (`grep -nE "^(import|from) " obsidian-finance/skills/technical-analysis/scripts/*.py`): only `argparse`, `json`, `sys`, `pathlib`, `math`, `subprocess`, `datetime` and the bundled `ta_client`; no `urllib`, `requests`, `socket` or `http`.
  - Outlook flow: generated a 522-bar local snapshot `.../scratchpad/walk/snapshot.json` (2023-01-02..2024-12-31, ticker `TEST`, timezone `America/New_York`, cutoff 2025-01-01) with `make_snapshot.py`; ran `python3 obsidian-finance/skills/technical-analysis/scripts/report.py .../snapshot.json` and captured 74 lines of markdown.
  - Save flow: created a temp vault `.../scratchpad/walk/vault` containing pre-existing `investing/existing note.md` and `.obsidian/app.json` (`{"theme":"obsidian"}`); hashed both before; ran `python3 obsidian-finance/skills/technical-analysis/scripts/report.py .../snapshot.json --vault .../vault --note 'investing/TEST technical analysis.md' --note-markdown .../note_draft.md --omit-snapshot`; hashed both again and listed the vault.
  - Cold-read probe: a fresh read-only subagent given only `obsidian-finance/skills/technical-analysis/SKILL.md` and asked how to run indicator computation offline, how many horizons the outlook reports, and how to save an Obsidian note.
  - Ran focused test group G2.
- What came back:
  - 220-row `ta_compute.py`: exit 0; JSON contains `ticker`, `as_of`, `close`; `indicators.rsi_14` = `84.7831`; `indicators.macd` = `{"line": 6.9778, "signal": 6.9959, "histogram": -0.0182}`; `indicators.bollinger` = `{"upper": 210.4282, "mid": 204.75, "lower": 199.0718, "pct_b": 0.9007}`; `indicators.atr_14` = `1.2`; `indicators.atr_pct` = `0.57`; `indicators.sma` = `{"20": 204.75, "50": 197.246, "200": 159.747}`; `signals` = `rsi_signal: overbought`, `macd_crossover: bearish`, `bb_signal: upper_half`, `price_vs_sma200: above`, `trend_alignment: strong_bullish`; `_provenance` = `{"skill": "technical-analysis", "ta_client_version": "v1.16.4", "ta_client_role": "canonical-master", "rows_consumed": 220, "indicators_requested": [...], "warnings": []}`.
  - 50-row run: `rsi_14` 82.8193, MACD line 5.3347 / signal 4.6729 / histogram 0.6618, Bollinger upper 125.5914 / mid 119.77 / lower 113.9486 / pct_b 0.8547, `atr_14` 1.2, `atr_pct` 0.97, `sma` 20 119.77 / 50 112.238 / 200 `null`; `signals.price_vs_sma200` and `signals.trend_alignment` = `n/a`; `warnings` = `["sma_200 unavailable: rows_consumed=50 < 200"]`.
  - 10-row run: every indicator value `null` (`rsi_14`, MACD line/signal/histogram, Bollinger upper/mid/lower/pct_b, `atr_14`, `atr_pct`, `sma` 20/50/200), all signals `n/a`; `warnings` = `["rsi_14 unavailable: rows_consumed=10 < 15", "macd unavailable: rows_consumed=10 < 35", "bollinger unavailable: rows_consumed=10 < 20", "atr_14 unavailable: rows_consumed=10 < 15", "sma_20 unavailable: rows_consumed=10 < 20", "sma_50 unavailable: rows_consumed=10 < 50", "sma_200 unavailable: rows_consumed=10 < 200"]`.
  - Offline run (sockets blocked): exit 0; `cmp ind_220.json ind_220_offline.json` printed nothing (byte-identical: "offline output identical to normal run").
  - `report.py snapshot.json`: exit 0; header `Cutoff: 2025-01-01T00:00:00+00:00 (America/New_York)`; horizon table:
    - `| Short term | 3 calendar weeks | 2024-12-10 to 2024-12-31 | 2025-01-01 to 2025-01-21 | Up |`
    - `| Medium term | 3 calendar months | 2024-09-30 to 2024-12-31 | 2025-01-01 to 2025-03-31 | Up |`
    - `| Long term | 1 calendar year | 2024-01-01 to 2024-12-31 | 2025-01-01 to 2025-12-31 | Up |`
    - followed by per-horizon conclusions, observed returns, moving averages, support/resistance, "What would strengthen the view", "What would change the view", alternative scenario and chart patterns; snapshot identity `e6f36e8e5aa0c77cf71613996929f43dbd8eb0dee9e38d8c62ee5a8f56f9777b`.
  - Save run: exit 0; stdout `Saved .../vault/investing/TEST technical analysis.md`; vault listing after: `.obsidian/app.json`, `investing/existing note.md`, `investing/TEST technical analysis.md` (129 bytes), `investing/TEST technical analysis.chart.svg` (46252 bytes); the `{{chart}}` placeholder in the note was replaced with a link to `TEST%20technical%20analysis.chart.svg`; no snapshot JSON was written (`--omit-snapshot`). SHA-256 before/after unchanged: existing note `a8c1413f607eb9931341f3698976838f7d3160ad14ebda6aa1246a44ee219bda`; app.json `0fcd3c67dc832afe78eef18d46bbdbe71a207d617caf4402fcd260fcdd11f356`.
  - Cold-read probe answers: "It is pure compute: no network, no fetch, no HTTP." (`SKILL.md:276-277`); "Use plain `python3` — the script needs only the standard library" (`SKILL.md:277-279`); indicators unavailable when rows are short are named in `_provenance.warnings` and "Present an indicator named here as unavailable, not as a computed value." (`SKILL.md:372`); outlook horizons "Short: 3 calendar weeks. Medium: 3 calendar months. Long: 1 calendar year." (`SKILL.md:142-147`); save command uses `report.py ... --vault ... --note ... --note-markdown ... --omit-snapshot` (`SKILL.md:251-255`).
  - G2: `57 passed in 1.17s`.
- Evidence: outputs above; `obsidian-finance/skills/technical-analysis/SKILL.md:142-147`, `:251-255`, `:274-279`, `:372`; `obsidian-finance/skills/technical-analysis/scripts/ta_compute.py`; `obsidian-finance/skills/technical-analysis/scripts/report.py`; tests `obsidian-finance/tests/test_technical_analysis_indicators.py::test_ta_compute_indicators_offline`, `::test_insufficient_rows_named_unavailable`, `::test_ta_compute_writes_no_files`, `::test_existing_outlook_flow_intact`; `test_ta_compute_short_history_unavailable.py::test_ta_compute_short_history_names_macd_atr_unavailable`; `analysis/test_analysis_technical.py`.

## 3. 合併後的 us-equity-research 同時提供既有的美股季度研究（研究資料夾、跨季接續、缺口搜尋）與原 report-equity-memo 的一次性股票投資備忘錄流程（含 investing-team 的協定與閘門）；一次備忘錄可在不安裝 domain-teams 的情況下完成。

- How I tried it:
  - Read `obsidian-finance/skills/us-equity-research/SKILL.md` (sections 1-5 existing quarterly flow, section 6 one-off memo), `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md`, and `obsidian-finance/skills/investing-team/SKILL.md`; listed phase headings in the workflow; checked that every gate/checklist/rubric/protocol file the workflow references exists under `obsidian-finance/skills/investing-team/`.
  - Checked `git diff 314e571..HEAD -- obsidian-finance/skills/us-equity-research/SKILL.md`: only the frontmatter description line changed and `## 6. One-off equity memo` was appended; sections 1-5 untouched.
  - Ran the packaged offline inventory script: `python3 obsidian-finance/skills/us-equity-research/scripts/pack_inventory.py --input obsidian-finance/tests/analysis/fixtures/aapl_memo_fetch.json`; exit 0; parsed output keys.
  - Grepped shipped non-test files for `domain-teams:investing-team` and `investing-toolkit:` references (see section 5).
  - Cold-read probe: a fresh read-only subagent given only those three files and told domain-teams is not installed, asked: (A) does the memo workflow run without domain-teams; (B) how the investing-team delegation works and what replaces the worker/evaluator agents; (C) what happens when required evidence is missing; (D) what happens to the docs-team formatting step; (E) any remaining instruction that cannot be followed without domain-teams.
  - Ran focused test groups G3 and G5.
- What came back:
  - `us-equity-research/SKILL.md:485` `## 6. One-off equity memo`; `:490-492` "Load and follow the memo pipeline in [equity-memo-workflow](references/equity-memo-workflow.md)"; `:498-500` "Delegation goes to the packaged sibling [investing-team](../investing-team/SKILL.md) skill, which ships in this package at `skills/investing-team/` with the protocol `protocols/deep-equity-research-memo.md`"; `:506-509` "When required evidence is missing, report the gap explicitly in the memo's Limitations section instead of inventing a value. The optional docs-team formatting step is skipped with a note when domain-teams is absent; the Phase 4 memo is the deliverable either way." Default memo folder `investing/memos/` and note name `YYYY-MM-DD {ticker} Equity Memo.md` (`SKILL.md:492-496`).
  - `equity-memo-workflow.md` has all ten phase headings (0, 1, 2, 2.5, 2.6, 3, 3.5, 4, 5a, 5b); `:424-428` "investing-team ships inside this package at skills/investing-team/ ... a memo completes without domain-teams installed"; `:430-439` drive the delegation from the main conversation; `:505-510` Phase 4 artifact gate; `:514-522` Phase 5a docs-team optional, "When domain-teams is absent: skip this phase with a note to the user ... The memo completes without this step; the optional formatting pass is never a blocker"; `:570-572` "Missing evidence is reported, not invented ... report the gap explicitly in the memo's Limitations section instead of inventing a value".
  - `investing-team/SKILL.md:253-258`: "When the `worker` / `evaluator` agents are unavailable (the separate domain-teams plugin is not installed): launch the built-in `general-purpose` agent with the same launch templates below ... Keep the writer≠evaluator split: use two separate `general-purpose` dispatches". Files present under `obsidian-finance/skills/investing-team/`: `protocols/deep-equity-research-memo.md`, `checklists/primary-source-citation-compliance.md`, `checklists/investment-thesis-soundness-checklist.md`, `rubrics/scenario-stress-test-gate.md`, `rubrics/position-sizing-rationale-gate.md`, `rubrics/market-regime-consistency-gate.md`, `rubrics/signal-quality-assessment-gate.md`, `rubrics/taiwan-local-rigor-gate.md`, plus `standards/`, `research/`, `SKILL.md`.
  - `pack_inventory.py --input tests/analysis/fixtures/aapl_memo_fetch.json`: exit 0; JSON keys include `_meta` (`{"generated_from": "aapl_memo_fetch.json", "tool": "pack_inventory"}`), `_status`, `sections` (ticker, income_statement, cash_flow, balance_sheet, shares_outstanding, current_price present).
  - Cold-read probe answers: (A) yes — "a memo completes without domain-teams installed" (`WF:426-428`), packaged sibling investing-team (`SK:498-500`); (B) launch built-in `general-purpose` for worker and evaluator when domain-teams agents are absent (`IT:253-258`), keep writer≠evaluator; (C) report the gap explicitly in Limitations instead of inventing a value (`WF:570-572`, `SK:506-507`); (D) skip the optional docs-team formatting phase with a note, memo still completes (`WF:519-522`, `SK:507-509`); (E) one dangling mention found: `WF:468` "include the skill-team TaskUpdate cadence clause (phase transitions / milestones / heartbeat ≤60s)" — `skill-team` is not shipped in obsidian-finance and the same line exists verbatim in the source `report-equity-memo/SKILL.md:478` (recorded as a nit finding; the cadence itself is spelled out in parentheses and does not block the memo).
  - G3: `6 passed in 0.09s`; G5: `135 passed in 10.97s`.
  - Not run: a full live memo (network data fetch + model orchestration) end to end; the criterion was verified from packaged files, the offline inventory script, the cold-read probe and the criterion tests.
- Evidence: quotes above; `obsidian-finance/skills/us-equity-research/SKILL.md:485-509`; `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md:424-439`, `:468`, `:505-522`, `:570-572`; `obsidian-finance/skills/investing-team/SKILL.md:253-258`; tests `obsidian-finance/tests/test_us_equity_memo_merge.py::test_memo_completes_without_domain_teams`, `::test_missing_evidence_gap_reported`, `::test_quarterly_research_flow_intact`, `::test_existing_note_layout_unchanged`; `test_investing_team_without_domain_teams_ships_gate_agents.py::test_investing_team_without_domain_teams_ships_gate_agents`; `test_pack_inventory_invalid_utf8_exits_usage.py::test_pack_inventory_invalid_utf8_exits_usage`.

## 4. 路由技能 using-obsidian-finance 能把使用者導向 obsidian-finance 的全部 18 個技能（含既有的台股、產業、技術分析與美股研究），obsidian-finance 中不再有 using-investing-toolkit。

- How I tried it:
  - Listed skill directories at HEAD and base: `git ls-tree -d --name-only 314e571 obsidian-finance/skills/ | wc -l` -> 4; `git ls-tree -d --name-only HEAD obsidian-finance/skills/ | wc -l` -> 18.
  - Checked every skill directory name appears in `obsidian-finance/skills/using-obsidian-finance/SKILL.md` (Python script over the 18 names) and that no `using-investing-toolkit` directory exists under `obsidian-finance/skills/`.
  - Grepped shipped non-test files for `using-investing-toolkit`: only the historical decision-record row in `obsidian-finance/docs/adr/0001-data-analysis-report-layers.md:99` and tests.
  - Fresh Codex session in the single-plugin home (same session as section 1): asked for the skill list and `using-investing-toolkit` availability.
  - Routing cold-read probe: a fresh read-only subagent given only `using-obsidian-finance/SKILL.md` and asked to name the skill it would route for 8 requests: (1) raw US stock data for a ticker, (2) compute RSI/MACD on OHLCV, (3) technical outlook on a TSMC daily-bar chart, (4) write a full investment memo on NVDA, (5) start or continue quarterly TSMC research, (6) industry or market quarter study, (7) translate a sentence, (8) write a Python script.
  - Ran focused test group G1 (`test_router.py::test_router_covers_all_18`, `::test_no_using_investing_toolkit_shipped`).
- What came back:
  - 18 skill directories at HEAD; router text mentions all 18; frontmatter `name:` of each skill matches its directory.
  - Fresh Codex session: `obsidian-finance:using-obsidian-finance` listed; answer to question 3 "Is using-investing-toolkit available to you?" = `NO`.
  - Routing probe answers: (1) `data-markets` (`SKILL.md:91`); (2) `technical-analysis` with `--input` indicator computation (`SKILL.md:102`); (3) `technical-analysis`, with the caveat that the technical outlook row is "Technical outlook on a U.S. stock from recent daily bars" (`SKILL.md:127`) and the skill is U.S.-stock-only as before; (4) `us-equity-research` memo workflow (`SKILL.md:113`); (5) `tw-equity-research` (`SKILL.md:125`); (6) `industry-research` (`SKILL.md:126`); (7) none; (8) none.
  - `obsidian-finance/skills/using-obsidian-finance/SKILL.md` is 181 lines; has `## When NOT to Use obsidian-finance` at `:176`.
  - G1: `155 passed, 1 skipped in 4.68s`.
- Evidence: outputs above; `obsidian-finance/skills/using-obsidian-finance/SKILL.md:91`, `:102`, `:113`, `:125`, `:126`, `:127`, `:176`; `obsidian-finance/docs/adr/0001-data-analysis-report-layers.md:99`; `obsidian-finance/tests/test_router.py:32`, `:52`; fresh-session transcript `.../scratchpad/walk/codex_transcript.txt` / `codex_last.txt`.

## 5. 搬入的技能與文件不再要求安裝 monkey-skills 的 investing-toolkit 或 domain-teams 的 investing-team 才能執行；技能之間互相參照的路徑與名稱一致。

- How I tried it:
  - Grepped shipped non-test files under `obsidian-finance/` for `domain-teams:investing-team`, `investing-toolkit:`, `domain-teams`, `monkey-skills`, and for `../` relative markdown links; resolved every relative markdown link in shipped markdown files against the package tree.
  - Checked the cold-read memo probe for any instruction that requires domain-teams (section 3).
  - Ran the offline TA indicator run with sockets blocked (section 2) and the single-plugin fresh Codex session (section 1) to show moved skills run without the source plugins.
  - Ran focused test group G4 (`test_cross_skill_references.py`, `test_moved_docs.py`, `test_moved_skills_verbatim.py`, `test_pack_cn_methodology_path_resolves.py`, `test_research_paths_contract.py`).
- What came back:
  - `domain-teams:investing-team` in shipped non-test files: none. `investing-toolkit:` in shipped non-test files: none.
  - `domain-teams` in shipped non-test files: `PROVENANCE.md:36` (provenance record), `skills/investing-team/SKILL.md:254` (the no-domain-teams fallback), `skills/analysis-macro-regime/references/recalibration-protocol.md:9-10`, `:215-218` (historical citations to domain-teams skill-team docs as analogous precedent), `skills/investing-team/research/grounding-v5.0.0.md` (historical research record), `skills/us-equity-research/SKILL.md:508`, `references/equity-memo-workflow.md:428`, `:519`, `:520` (optional docs-team skip). `skills/us-equity-research/references/equity-memo-workflow.md:3` carries a source-adaptation note naming the original report-equity-memo workflow.
  - `monkey-skills` in shipped non-test files: `PROVENANCE.md` (source record), schema `$id` URI strings (identifier strings, not fetched), `scripts/edinet_client.py` attribution, `references/equity-memo-workflow.md:3`.
  - Relative markdown link scan: 8 broken relative links in shipped files, all in moved historical docs/skills pointing to source-repo files that were deliberately not moved (spec: "Historical citations ... stay verbatim", "Already-dead links are not repaired"): `docs/migration-v2.0.0.md:84,147` -> `../CHANGELOG.md`; `docs/migration-v2.0.0.md:145-146` -> `../../docs/superpowers/specs|plans/...`; `skills/analysis-comps/SKILL.md:198` -> `../../../docs/superpowers/specs/...`; `skills/analysis-comps/references/divergence-thresholds.md:43` -> `../../../../docs/superpowers/specs/...`; `:44` -> `../../../ROADMAP.md`; `skills/tw-equity-research/references/valuation-and-risk-template.md:3` -> `valuation-and-risk.md` (pre-existing at base 314e571, untouched). None points to a file that exists elsewhere in obsidian-finance, and none is a runtime path.
  - Cold-read memo probe found one remaining domain-teams-only name: `equity-memo-workflow.md:468` "include the skill-team TaskUpdate cadence clause (phase transitions / milestones / heartbeat ≤60s)" — a progress-visibility convention; the cadence is stated inline; no other in-package fallback sentence for the skill name. Reported as a nit finding.
  - Offline TA run exit 0 with sockets blocked; single-plugin fresh Codex session lists 18 skills and answers both indicator and memo requests with obsidian-finance skills (section 1).
  - G4: `17 passed in 0.10s`.
- Evidence: grep outputs above; `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md:468`; `obsidian-finance/skills/investing-team/SKILL.md:253-258`; tests `obsidian-finance/tests/test_cross_skill_references.py::test_packaged_delegation_names_resolve`, `::test_schema_ids_and_citations_verbatim`; `test_moved_docs.py::test_docs_tree_complete_and_verbatim`, `::test_docs_relative_links_resolve`, `::test_historical_citations_verbatim`, `::test_provenance_records_move`; `test_moved_skills_verbatim.py::test_standalone_skills_land_verbatim`, `::test_internal_paths_intact`, `::test_agent_reference_resolves`, `::test_source_pin_hash_matches`, `::test_source_content_complete`; `test_pack_cn_methodology_path_resolves.py::test_pack_cn_regime_pack_methodology_path_resolves`; `test_research_paths_contract.py::test_packaged_contract_parity_and_runtime_links`, `::test_industry_company_continuation_uses_resolver`, `::test_affirmative_instruction_examples`, `::test_topic_axis_taxonomy_in_packaged_copies`, `::test_topic_axis_no_migration_stays_in_both_copies`.

## 6. 既有 obsidian-finance 的四個技能維持原有入口與行為，使用者既有研究筆記與 vault 設定不被改寫。

- How I tried it:
  - `git diff --stat 314e571..HEAD -- obsidian-finance/skills/tw-equity-research obsidian-finance/skills/industry-research obsidian-finance/skills/technical-analysis obsidian-finance/skills/us-equity-research` and `git diff 314e571..HEAD --` on shared reference/script/template directories.
  - Read the existing-skill diffs (`us-equity-research/SKILL.md`, `technical-analysis/SKILL.md`) to confirm sections 1-5 / existing sections were preserved and only new content was added (plus expanded description/intro wording).
  - Manual save into a temp vault with pre-existing note and settings, hashed before/after (section 2).
  - Ran focused test groups G5 and G1 (includes `obsidian/tests/test_vault_search.py` and `test_us_equity_memo_merge.py::test_existing_note_layout_unchanged`, `::test_quarterly_research_flow_intact`).
- What came back:
  - `tw-equity-research` and `industry-research`: zero diff lines (untouched). `technical-analysis`: `SKILL.md` +188 lines (description/intro expanded; indicator section added), new `scripts/ta_client.py` (364 lines), new `scripts/ta_compute.py` (339 lines). `us-equity-research`: `SKILL.md` 28 lines changed (frontmatter description line; appended `## 6. One-off equity memo`), new `references/equity-memo-workflow.md` (583), `references/phase4-seed-contract.md` (186), `references/schema-phase4-input-bundle.json` (311), `references/vault-frontmatter.md` (85), `references/claude-code-tools.md` (27), `references/codex-tools.md` (26), `scripts/pack_inventory.py` (195); total 11 files, 2326 insertions, 6 deletions (all 6 deletions are replaced description/intro lines in the two SKILL.md files).
  - Shared reference/script/template directories of the existing four skills: no diff.
  - Vault save: existing `investing/existing note.md` and `.obsidian/app.json` SHA-256 unchanged before/after (values in section 2).
  - G5: `135 passed in 10.97s`; G1: `155 passed, 1 skipped in 4.68s`.
- Evidence: `git diff --stat` output above; hash values in section 2; `obsidian-finance/tests/test_us_equity_memo_merge.py::test_quarterly_research_flow_intact`, `::test_existing_note_layout_unchanged`; `obsidian-finance/tests/test_technical_analysis_indicators.py::test_existing_outlook_flow_intact`.

## 7. monkey-skills 的 investing-toolkit 與 domain-teams 的 investing-team 內容這次不被修改。

- How I tried it:
  - Inspected the source repository `/Users/kouko/.claude/plugins/marketplaces/monkey-skills`: `git rev-parse HEAD`, `git status --porcelain | wc -l`, `git diff --stat 02b7581..HEAD -- investing-toolkit/skills investing-toolkit/docs investing-toolkit/agents domain-teams/skills/investing-team`, `ls investing-toolkit/skills | wc -l`.
  - Checked this change's diff touches no monkey-skills/domain-teams path: `git diff --name-only 314e571..HEAD | grep -c -E "monkey-skills|domain-teams"` -> `0`.
  - Checked all 208 manifest source files against `sha256` in the source repository (0 mismatches, see top section).
- What came back:
  - Source repo HEAD = `02b7581440f89d0ea91d0b6d83ec45d5811918a2`; `git status --porcelain` line count = 0 (clean); diff stat over `investing-toolkit/skills investing-toolkit/docs investing-toolkit/agents domain-teams/skills/investing-team` between `02b7581` and HEAD = empty (0 lines); `investing-toolkit/skills` still has 15 directories: `analysis-comps analysis-dcf analysis-kpi analysis-macro-regime analysis-portfolio analysis-screener analysis-technical analysis-xval data-markets report-equity-memo report-kpi-tearsheet report-portfolio-review report-screener-list report-stock-snapshot using-investing-toolkit`; `domain-teams/skills/investing-team` still has `checklists`, `protocols`, `research`, `rubrics`, `SKILL.md`.
  - Change diff paths matching monkey-skills/domain-teams: 0.
  - Manifest source hashes: 208 checked, 0 mismatches.
- Evidence: outputs above; `obsidian-finance/tests/data/moved_content_manifest.json` (`source_commit` `02b7581440f89d0ea91d0b6d83ec45d5811918a2`).

## 8. obsidian-finance 的版本在所有記錄版本的位置一致更新，對外說明的技能清單反映新增的技能，套件測試命令（含搬入的投資技能測試）全數通過。

- How I tried it:
  - Grepped version strings and skill-count wording across all recorded locations: `obsidian-finance/package.json`, `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `.claude-plugin/marketplace.json`, `README.md`, `obsidian-finance/README.md`, `docs/migration.md`; parsed the JSON manifests with Python to read `version`, `description`, `interface.shortDescription`, `interface.longDescription` and the marketplace entry.
  - Ran `claude plugin list`, `claude plugin details obsidian-finance@obsidian-researchworker`, and `claude plugin update obsidian-finance@obsidian-researchworker --scope user` in the isolated Claude config; `codex plugin list --marketplace obsidian-researchworker` in the isolated Codex home.
  - Ran focused test groups G1, G2, G3, G4, G5, G6 and the network-skip spot check (top section). Did NOT run the full package suite command `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` — left to `finalize-review`.
- What came back:
  - Version `1.4.0` at: `obsidian-finance/package.json:3`, `obsidian-finance/.codex-plugin/plugin.json:3`, `obsidian-finance/.claude-plugin/plugin.json:3`, `.claude-plugin/marketplace.json:12` (entry `obsidian-finance`), `README.md:4` ("optional 18-skill finance package `obsidian-finance` 1.4.0"), `README.md:56` ("obsidian-finance plugin 1.4.0"), `obsidian-finance/README.md:3` ("Optional `obsidian-finance` 1.4.0"), `docs/migration.md:4`, `docs/migration.md:195`. Remaining `1.3.x` strings appear only as historical versions in `docs/migration.md:189,191,193`. No `CHANGELOG.md` exists in the package (none added; the plugin has none).
  - 18-skill wording: `obsidian-finance/.claude-plugin/plugin.json` description starts "18 finance skills ..."; `.codex-plugin/plugin.json` description "18 finance skills ...", `interface.shortDescription` "18 finance skills for U.S. and Taiwan equities, markets, technical analysis and the investing data, analysis and report pipeline", `interface.longDescription` "Use eighteen finance skills..."; `.claude-plugin/marketplace.json` entry description "18 finance skills ..."; `obsidian-finance/README.md:3-17` "18 skills in total" / "eighteen skills"; `docs/migration.md:4` "eighteen skills"; `README.md:56-70`; `obsidian/tests/test_vault_search.py:565` pins `("obsidian-finance", "1.4.0", 18)`.
  - `claude plugin list` in isolated config: `obsidian-finance@obsidian-researchworker  Version: 1.4.0  Scope: user  Status: ✔ enabled`. `claude plugin details`: `obsidian-finance 1.4.0`, `Skills (18) ...` (list in section 1). `claude plugin update ... --scope user`: "obsidian-finance is read from its folder, /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt/obsidian-finance: nothing to update." / "✔ obsidian-finance is already at the latest version (1.4.0)." Codex isolated `plugin list`: `obsidian-finance@obsidian-researchworker  installed, enabled  1.4.0`.
  - Focused tests: G1 `155 passed, 1 skipped`; G2 `57 passed`; G3 `6 passed`; G4 `17 passed`; G5 `135 passed`; G6 `77 passed`; network-skip spot check `2 skipped` (includes moved investing-skill tests: `test_analysis_technical.py`, `test_pack_inventory.py`, `test_pack_inventory_invalid_utf8_exits_usage.py`, `test_phase4_input_bundle.py`, `test_cross_layer_chains.py`, `test_pack_cn_methodology_path_resolves.py`, etc.).
  - Full package suite command recorded but not run here: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` (README.md:89).
- Evidence: outputs above; `obsidian-finance/tests/test_plugin_metadata.py::test_plugin_json_version_1_4_0`, `::test_plugin_json_description_mentions_finance_skills`; `obsidian/tests/test_vault_search.py:565`; `obsidian-finance/tests/test_router.py::test_router_covers_all_18`; `obsidian-finance/tests/test_skill_structure.py::test_no_unexpected_skills`.

## U1. Ask in conversation for a finance data, analysis or report task → matching obsidian-finance skill runs; with only obsidian-finance installed all 18 finance skills are available.

- How I tried it: fresh Codex session in the isolated single-plugin home (prompt in section 1); routing cold-read probe with 8 requests (section 4); focused test group G1.
- What came back: the session listed all 18 `obsidian-finance:*` skills; for request (a) compute RSI-14/MACD/Bollinger/ATR/SMA from OHLCV offline it chose `obsidian-finance:technical-analysis`; for (b) write a one-off equity memo for AAPL it chose `obsidian-finance:us-equity-research`; for (c) translate a sentence it answered `NONE`. The routing probe mapped the 8 requests to the skills listed in section 4.
- Evidence: `.../scratchpad/walk/codex_last.txt`, `codex_transcript.txt`; `obsidian-finance/skills/using-obsidian-finance/SKILL.md`; G1 `155 passed, 1 skipped`.

## U2. Ask for technical analysis of a stock from recent daily bars → technical-analysis returns the dated short-, medium- and long-term outlook as before, and can still save the result as an Obsidian note.

- How I tried it: `report.py snapshot.json` for the 522-bar local snapshot; `report.py snapshot.json --vault ... --note 'investing/TEST technical analysis.md' --note-markdown .../note_draft.md --omit-snapshot`; hash check of existing vault files; cold-read probe on `technical-analysis/SKILL.md`; focused test group G2.
- What came back: the 74-line output has a dated horizon table (Short 3 calendar weeks, observed 2024-12-10..2024-12-31, outlook 2025-01-01..2025-01-21, Up; Medium 3 calendar months, observed 2024-09-30..2024-12-31, outlook 2025-01-01..2025-03-31, Up; Long 1 calendar year, observed 2024-01-01..2024-12-31, outlook 2025-01-01..2025-12-31, Up) and cutoff `2025-01-01T00:00:00+00:00 (America/New_York)`; the save run printed `Saved .../vault/investing/TEST technical analysis.md`, wrote `TEST technical analysis.md` and `TEST technical analysis.chart.svg`, resolved `{{chart}}` to `TEST%20technical%20analysis.chart.svg`, and left the pre-existing note and `.obsidian/app.json` hashes unchanged.
- Evidence: `.../scratchpad/walk/report.md`; vault listing and SHA-256 values in section 2; `obsidian-finance/skills/technical-analysis/SKILL.md:142-147`, `:251-255`; G2 `57 passed`.

## U3. Give technical-analysis an OHLCV JSON file and ask for indicators → it prints the indicator JSON (RSI-14, MACD-12-26-9, Bollinger-20, ATR-14, SMA-20-50-200) without network access; when the input has fewer rows than an indicator needs, the output names that indicator unavailable.

- How I tried it: `ta_compute.py --input ohlcv_220.json`, `--input ohlcv_50.json`, `--input ohlcv_10.json`; offline wrapper with `socket.socket`/`create_connection`/`getaddrinfo` raising; `cmp` of the 220-row normal vs offline output; focused test group G2.
- What came back: 220 rows -> all six indicators present with values and empty `warnings`; 50 rows -> `sma.200` null and warning `sma_200 unavailable: rows_consumed=50 < 200`; 10 rows -> every indicator null and seven warnings naming each indicator unavailable with the row threshold (`rsi_14 ... < 15`, `macd ... < 35`, `bollinger ... < 20`, `atr_14 ... < 15`, `sma_20 ... < 20`, `sma_50 ... < 50`, `sma_200 ... < 200`); offline run exit 0 and byte-identical output (`cmp` no output); script imports contain no network modules.
- Evidence: outputs in section 2; `.../scratchpad/walk/ind_220.json`, `ind_220_offline.json`, `ind_50.json`, `ind_10.json`; `offline_run.py`; `obsidian-finance/skills/technical-analysis/SKILL.md:274-279`, `:372`; tests `test_technical_analysis_indicators.py::test_ta_compute_indicators_offline`, `::test_insufficient_rows_named_unavailable`, `::test_ta_compute_writes_no_files`; `test_ta_compute_short_history_unavailable.py::test_ta_compute_short_history_names_macd_atr_unavailable`.

## U4. Ask to continue quarterly U.S. company research → us-equity-research runs the existing research folder, cross-quarter continuation and gap search as before.

- How I tried it: diff of `us-equity-research/SKILL.md` against base 314e571; checked existing sections 1-5 and their reference/template links remain; cold-read memo probe saw sections 1-5 unchanged; focused test groups G5 (`test_research_continuation.py`, `test_multi_quarter_order.py`, `test_quarter_publication.py`) and G3 (`test_us_equity_memo_merge.py::test_quarterly_research_flow_intact`).
- What came back: only the frontmatter description line changed and section 6 was appended (`git diff` shows `+## 6. One-off equity memo` starting at line 485, no removals in sections 1-5); existing references/templates count unchanged; G5 `135 passed`, G3 `6 passed` including `test_quarterly_research_flow_intact`.
- Evidence: `git diff 314e571..HEAD -- obsidian-finance/skills/us-equity-research/SKILL.md`; `obsidian-finance/skills/us-equity-research/SKILL.md:1-483`; tests above.

## U5. Ask for a one-off equity investment memo → us-equity-research runs the memo workflow with the packaged investing-team protocol and gates; the memo completes without domain-teams installed.

- How I tried it: read `us-equity-research/SKILL.md` section 6, `references/equity-memo-workflow.md` and `investing-team/SKILL.md`; verified packaged protocol/checklists/rubrics files exist; ran `pack_inventory.py --input aapl_memo_fetch.json`; cold-read memo probe (domain-teams absent) questions A, B; focused test groups G3 and G6 (`integration/test_cross_layer_chains.py`, `report/test_pack_inventory.py`, `report/test_phase4_input_bundle.py`).
- What came back: workflow has all ten phases; packaged `investing-team` contains `protocols/deep-equity-research-memo.md`, 2 checklists and 5 rubric gates; workflow `:426-428` "a memo completes without domain-teams installed"; `investing-team/SKILL.md:253-258` substitutes built-in `general-purpose` dispatches for worker/evaluator while keeping writer≠evaluator; cold-read probe confirmed the workflow can complete without domain-teams; `pack_inventory.py` exit 0 with sections present; G3 `6 passed`, G6 `77 passed` (includes `test_memo_completes_without_domain_teams`, `test_investing_team_without_domain_teams_ships_gate_agents`).
- Evidence: quotes in section 3; `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md:424-439`, `:505-522`; `obsidian-finance/skills/investing-team/SKILL.md:253-258`; tests `test_us_equity_memo_merge.py::test_memo_completes_without_domain_teams`, `test_investing_team_without_domain_teams_ships_gate_agents.py::test_investing_team_without_domain_teams_ships_gate_agents`, `test_pack_inventory.py`, `test_phase4_input_bundle.py`.

## U6. Ask for a one-off equity memo whose required evidence is missing → the workflow reports the gap explicitly instead of inventing a value; the optional docs-team formatting step is skipped with a note when domain-teams is absent.

- How I tried it: read `equity-memo-workflow.md:570-572`, `:514-522` and `us-equity-research/SKILL.md:506-509`; cold-read memo probe questions C and D; focused test groups G3 (`test_missing_evidence_gap_reported`) and G6.
- What came back: workflow `:570-572` "Missing evidence is reported, not invented. When required evidence ... report the gap explicitly in the memo's Limitations section instead of inventing a value"; workflow `:519-522` "When domain-teams is absent: skip this phase with a note to the user ... The memo completes without this step; the optional formatting pass is never a blocker"; SKILL `:506-509` states both rules; cold-read probe answered both correctly (C: report gap in Limitations, do not invent; D: skip docs-team formatting with a note, memo still completes); G3 `6 passed` including `test_missing_evidence_gap_reported`; G6 `77 passed`.
- Evidence: quotes above; `obsidian-finance/skills/us-equity-research/references/equity-memo-workflow.md:514-522`, `:570-572`; `obsidian-finance/skills/us-equity-research/SKILL.md:506-509`; tests named above.

## U7. Ask for Taiwan company research or an industry study → tw-equity-research and industry-research answer as before; existing research notes and vault settings are not rewritten.

- How I tried it: `git diff --stat 314e571..HEAD -- obsidian-finance/skills/tw-equity-research obsidian-finance/skills/industry-research` (empty); focused test groups G5 (`test_tw_equity_workflow.py`, `test_industry_notes.py`, `test_industry_update.py`) and G1 (`obsidian/tests/test_vault_search.py`); vault save hash check (section 2).
- What came back: both skill directories have zero diff from base 314e571; G5 `135 passed in 10.97s`; G1 `155 passed, 1 skipped in 4.68s`; pre-existing vault note and `.obsidian/app.json` hashes unchanged after the technical-analysis save run.
- Evidence: `git diff --stat` output in section 6; hashes in section 2; tests `test_tw_equity_workflow.py`, `test_industry_notes.py`, `test_industry_update.py`, `obsidian/tests/test_vault_search.py`.

## U8. Ask for investing help without naming a skill → using-obsidian-finance routes to the matching one of the 18 skills; obsidian-finance has no using-investing-toolkit.

- How I tried it: routing cold-read probe with 8 unnamed requests (section 4); fresh Codex session in single-plugin home (section 1); grep for `using-investing-toolkit` in shipped non-test files; focused test group G1 (`test_router.py::test_router_covers_all_18`, `::test_no_using_investing_toolkit_shipped`).
- What came back: probe answers: (1) data-markets, (2) technical-analysis, (3) technical-analysis (with U.S.-only caveat), (4) us-equity-research, (5) tw-equity-research, (6) industry-research, (7) none, (8) none; fresh Codex session listed `obsidian-finance:using-obsidian-finance` and answered `NO` to using-investing-toolkit; no `using-investing-toolkit` skill directory exists; G1 `155 passed, 1 skipped`.
- Evidence: `obsidian-finance/skills/using-obsidian-finance/SKILL.md:91`, `:102`, `:113`, `:125`, `:126`, `:127`; `obsidian-finance/docs/adr/0001-data-analysis-report-layers.md:99`; `obsidian-finance/tests/test_router.py:32`, `:52`; `.../scratchpad/walk/codex_last.txt`.

## U9. Ask something outside finance → no finance skill is dispatched; routing outside the package is unchanged.

- How I tried it: fresh Codex session question 2c (translate "The quick brown fox" into Chinese) in the single-plugin home; routing cold-read probe requests 7 (translate) and 8 (write Python); read router `## When NOT to Use obsidian-finance`; checked this change's diff does not touch other plugins' routing (top-level path counts: no `obsidian/` skill files changed; only `obsidian/tests/test_vault_search.py`).
- What came back: fresh Codex session answered `c. NONE`; routing probe answered none for both translation and Python; router has `## When NOT to Use obsidian-finance` at `:176`; change diff under `obsidian/` is 1 file (`obsidian/tests/test_vault_search.py`), no `obsidian` skill or plugin files changed.
- Evidence: `.../scratchpad/walk/codex_last.txt`; `obsidian-finance/skills/using-obsidian-finance/SKILL.md:176-181`; `git diff --name-only 314e571..HEAD -- obsidian/`.

## U10. Have both obsidian-finance and monkey-skills installed → both plugins' finance skills remain available during the coexistence window; obsidian-finance alone covers all 18.

- How I tried it: installed obsidian-finance, investing-toolkit and domain-teams into the isolated Claude both-config and listed plugins/details; installed the same three into the isolated Codex both-home and ran a fresh `codex exec` session (model `gpt-6.3-astra`, session `01a29681-1fa8-7313-8739-0501b48d3e02`, exit 0) with the same prompt as section 1.
- What came back: Claude both-config `claude plugin list`: obsidian-finance 1.4.0 enabled, investing-toolkit 2.41.0 enabled, domain-teams 5.11.2 enabled; `claude plugin details` for investing-toolkit shows 15 skills (including `analysis-technical`, `report-equity-memo`, `using-investing-toolkit`), for domain-teams shows 11 skills (including `investing-team`), for obsidian-finance shows the 18 skills of section 1. Fresh Codex both-session answer: `1.` lists `domain-teams:investing-team`, all 15 `investing-toolkit:*` skills and all 18 `obsidian-finance:*` skills; `2. a. investing-toolkit:analysis-technical  b. investing-toolkit:report-equity-memo  c. NONE`; `3. YES` (using-investing-toolkit available). This shows both plugins' finance skills remain available during coexistence; the model preferred the older skills for the two finance requests because their descriptions overlap. Single-plugin session (section 1) shows obsidian-finance alone covers all 18.
- Evidence: `.../scratchpad/walk/codex_both_last.txt`, `codex_both_transcript.txt`; isolated Claude both-config `claude plugin list` / `claude plugin details` output.

## U11. Update or install obsidian-finance → the version reads 1.4.0 everywhere it is recorded and the skill list names 18 finance skills.

- How I tried it: isolated Claude config install + `claude plugin list` + `claude plugin details` + `claude plugin update obsidian-finance@obsidian-researchworker --scope user`; isolated Codex home `codex plugin list --marketplace obsidian-researchworker`; version grep and JSON manifest parse across all recorded locations (section 8); focused test group G1 (`test_plugin_metadata.py::test_plugin_json_version_1_4_0`, `::test_plugin_json_description_mentions_finance_skills`, `test_router.py::test_router_covers_all_18`, `obsidian/tests/test_vault_search.py:565`).
- What came back: install/update reports `1.4.0` and `already at the latest version (1.4.0)`; `claude plugin details` shows `obsidian-finance 1.4.0` and `Skills (18) ...`; Codex `plugin list` shows `installed, enabled  1.4.0`; version `1.4.0` in `package.json:3`, `.claude-plugin/plugin.json:3`, `.codex-plugin/plugin.json:3`, `.claude-plugin/marketplace.json:12`, `README.md:4,56`, `obsidian-finance/README.md:3`, `docs/migration.md:4,195`; descriptions and READMEs say 18 skills; G1 `155 passed, 1 skipped`.
- Evidence: command outputs in section 8; `obsidian/tests/test_vault_search.py:565`; `obsidian-finance/tests/test_plugin_metadata.py:45`, `:57`.

## U12. Run the repository package test command offline → it passes including the moved investing-skill tests; live-API tests are excluded from the default run.

- How I tried it: recorded the package suite command from README (`python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`, `README.md:89`) but did NOT run it here (left to `finalize-review`). Ran focused test groups G1-G6 covering each criterion and the moved investing-skill tests, plus a network-skip spot check: `python3 -m pytest obsidian-finance/tests/analysis/test_etf_aggregator_live.py -q -p no:cacheprovider`; read `obsidian-finance/tests/conftest.py:27-41` and counted `pytest.mark.network` occurrences.
- What came back: G1 `155 passed, 1 skipped`; G2 `57 passed`; G3 `6 passed`; G4 `17 passed`; G5 `135 passed`; G6 `77 passed`. Network-skip spot check: `2 skipped in 0.01s` (the live-API test file's two tests are skipped by default). `obsidian-finance/tests/conftest.py:27-41` adds a skip marker to every `@pytest.mark.network` test unless the marker expression names `network` (e.g. `-m network`); 68 `pytest.mark.network` occurrences in `obsidian-finance/tests`. `test_conftest_network_optin_selected.py::test_conftest_network_optin_selected_runs` passed in G6. The full package suite run remains for `finalize-review`, which runs before the change is accepted and blocks it on failure.
- Evidence: focused test outputs in the top table; `obsidian-finance/tests/conftest.py:27-41`; `obsidian-finance/tests/test_conftest_network_optin_selected.py:35`; `obsidian-finance/tests/analysis/test_etf_aggregator_live.py`; `README.md:89`.

## Re-run on 2026-12-21, at 8d376c5506671b87eb7ba9bde96ce894731ee576

Earlier sections above are kept as recorded at `a66830ca6505a32a1d1c4979e042e65a16fc59a0`. This section records the re-run after fix commit `8d376c5506671b87eb7ba9bde96ce894731ee576`; the report's "Tried on" line names `8d376c5506671b87eb7ba9bde96ce894731ee576`.

### Fix-commit provenance and what it changed

- Fix range: `git diff --stat 9a42384f64ce553c9a6515c8de3580102193b598..8d376c5506671b87eb7ba9bde96ce894731ee576` -> `6 files changed, 15 insertions(+), 17 deletions(-)`; the range is the single commit `8d376c5` "fix(finance): resolve capture fixtures through the obsidian-finance package layout".
- Changed paths (all six under `obsidian-finance/tests/data/fixtures/`): `capture_ko_fy2017_income_as_filed.py`, `capture_kpi_id_identity_probe.py`, `capture_us_oldest_filing.py`, `capture_us_quarterly_stitched.py`, `capture_us_statement_reconstruction.py`, `capture_us_statement_shapes_probe.py`.
- Diff content (`git show 8d376c5`): each module replaced `_REPO_ROOT = _HERE.parents[4]` + `_REPO_ROOT / "investing-toolkit" / "skills" / ...` with `_SKILLS = _HERE.parents[3] / "skills"` and `_SKILLS / <skill> / "scripts"`. No skill, documentation, manifest, router, or behaviour file changed; no other path in the range.

### Clean copy and setup check (step 2, re-run)

- Clean copy: `git worktree add --detach /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt-rerun 8d376c5506671b87eb7ba9bde96ce894731ee576`. `git rev-parse HEAD` in that worktree = `8d376c5506671b87eb7ba9bde96ce894731ee576`; `git status --porcelain` empty at start. All commands below ran from `/private/tmp/claude-501/s/115009177689/scratchpad/acc-wt-rerun` unless another directory is named.
- README setup (`README.md:84-89`): "With Python, pytest and Node.js already available, run from the repository root: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`". No package installation or build step is needed.
- Tool versions in the clean copy: `python3 --version` -> `Python 3.15.3`; `python3 -m pytest --version` -> `pytest 9.1.1`; `node --version` -> `v22.23.1`.
- Install/load check in a fresh isolated Claude config (none touched the user's real `~/.claude` or `~/.codex`): `CLAUDE_CONFIG_DIR=/private/tmp/claude-501/s/115009177689/scratchpad/claude-config-rerun claude plugin marketplace add /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt-rerun` -> "Successfully added marketplace: obsidian-researchworker"; `claude plugin install obsidian-finance@obsidian-researchworker --scope user` -> "Successfully installed plugin: obsidian-finance@obsidian-researchworker (scope: user)"; `claude plugin list` -> `obsidian-finance@obsidian-researchworker`, `Version: 1.4.0`, `Read from: .../acc-wt-rerun/obsidian-finance`, `Scope: user`, `Status: ✔ enabled`; `claude plugin details obsidian-finance@obsidian-researchworker` -> `obsidian-finance 1.4.0`, `Description: 18 finance skills ...`, `Skills (18) analysis-comps, analysis-dcf, analysis-kpi, analysis-macro-regime, analysis-portfolio, analysis-screener, analysis-xval, data-markets, industry-research, investing-team, report-kpi-tearsheet, report-portfolio-review, report-screener-list, report-stock-snapshot, technical-analysis, tw-equity-research, us-equity-research, using-obsidian-finance`, `Agents (1) data-fetcher`.
- Package suite command recorded, NOT run here (left to `finalize-review`): `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`.

### Which rows the fix could affect

- Importers of the six fixed fixtures: `grep -rn -E "(import|importlib\.import_module\(|from)\s*['\"]?capture_" --include='*.py' obsidian-finance/tests` matched only `obsidian-finance/tests/data/test_capture_us_statement_shapes_legacy_selector.py:63` (`importlib.import_module("capture_us_statement_shapes_probe")`), which imports `capture_kpi_id_identity_probe`. Other mentions of the fixture names in tests are docstrings/comments (`obsidian-finance/tests/data/test_us_oldest_filing_parse.py`, `test_sec_edgar_statements.py`, `test_us_statement_probe_fixture.py`, `obsidian-finance/tests/analysis/test_kpi_us_*.py`).
- The fix touched only test fixture modules; the surfaces of rows 1-7 and U1-U11 (skill files, docs, manifests, router, install sessions, vault save, routing probes) are unchanged, and none of their earlier evidence tests imports these fixtures.
- Affected rows: Acceptance #8 and UI flow U12 (the moved investing-skill tests / package test command surface). Both were re-tested in full; every other row is carried over with its reason below, checked against `git show 8d376c5`.

### Re-test of row 8 and U12 (in full)

- Standalone fixture test (the fix's trigger case): `python3 -m pytest obsidian-finance/tests/data/test_capture_us_statement_shapes_legacy_selector.py -q -p no:cacheprovider` -> `4 passed in 0.04s` (exit 0).
- Moved data tests: `python3 -m pytest obsidian-finance/tests/data -q -p no:cacheprovider` -> `512 passed, 70 skipped in 2.19s` (exit 0).
- Six fixed fixtures imported standalone with `edgar`, `requests`, `edgartools` stubbed (fresh `python3 -B` process, fixture dir on `sys.path`): all six imported OK; `_SKILLS` = `/private/tmp/claude-501/s/115009177689/scratchpad/acc-wt-rerun/obsidian-finance/skills`; target scripts exist: `obsidian-finance/skills/data-markets/scripts/sec_edgar_client.py`, `obsidian-finance/skills/analysis-kpi/scripts/kpi_xbrl_ingest.py`.
- Focused test groups G1-G6 re-run with the same commands as the top table:
  - G1: `155 passed, 1 skipped in 5.26s`
  - G2: `57 passed in 0.97s`
  - G3: `6 passed in 0.11s`
  - G4: `17 passed in 0.12s`
  - G5: `135 passed in 11.04s`
  - G6: `77 passed in 5.60s`
- Network-skip spot check: `python3 -m pytest obsidian-finance/tests/analysis/test_etf_aggregator_live.py -q -p no:cacheprovider` -> `2 skipped in 0.01s`.
- Version and skill-list surfaces re-checked at HEAD (`8d376c5`): JSON manifests parse to `version=1.4.0` in `obsidian-finance/package.json`, `obsidian-finance/.claude-plugin/plugin.json`, `obsidian-finance/.codex-plugin/plugin.json`, `.claude-plugin/marketplace.json` (entry `obsidian-finance`); descriptions say "18 finance skills" / "Use eighteen finance skills"; `README.md` and `obsidian-finance/README.md` contain `1.4.0` and 18-skill wording; `docs/migration.md` records `1.4.0` (older `1.3.x` strings only as historical release notes at `:189,191,193`); no `obsidian-finance/CHANGELOG.md` exists. `git ls-tree -d --name-only HEAD obsidian-finance/skills/ | wc -l` -> `18`. Isolated Claude install (above) reports `obsidian-finance 1.4.0` and `Skills (18)`.
- `git diff --shortstat 314e571..HEAD` -> `505 files changed, 268067 insertions(+), 26 deletions(-)`; `git diff --name-only 314e571..HEAD | grep -c -E "monkey-skills|domain-teams"` -> `0`.
- Full package suite command recorded but not run here: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider` (left to `finalize-review`, which runs before the change is accepted and blocks it on failure).

### Carried-over rows (reasons checked against `git show 8d376c5`)

- 1: carried over — fix touched only six test fixture modules under `obsidian-finance/tests/data/fixtures/`; this row's surfaces (plugin skill inventory, install sessions) are unchanged and its evidence tests (G1, install lists) do not import those fixtures.
- 2: carried over — fix touched only the six test fixture modules; technical-analysis skill files and the indicator/outlook/save checks are unchanged and their tests (G2, manual runs) do not import those fixtures.
- 3: carried over — fix touched only the six test fixture modules; us-equity-research skill files, memo workflow and investing-team files are unchanged and their evidence tests (G3, G5, G6, `pack_inventory.py` run) do not import those fixtures.
- 4: carried over — fix touched only the six test fixture modules; using-obsidian-finance router files are unchanged and its evidence (G1, fresh Codex session, routing probe) does not import those fixtures.
- 5: carried over — fix touched only the six test fixture modules; moved skill/document reference paths are unchanged and its evidence tests (G4, offline TA run, fresh session) do not import those fixtures.
- 6: carried over — fix touched only the six test fixture modules; the four existing skills, vault save check and shared files are unchanged and their evidence tests (G1, G5, manual save hashes) do not import those fixtures.
- 7: carried over — fix touched only files inside `obsidian-finance/tests/data/fixtures/`; no monkey-skills or domain-teams path is in the fix range.
- U1: carried over — fix touched only the six test fixture modules; install/routing evidence (fresh Codex session, routing probe, G1) is unchanged and does not import those fixtures.
- U2: carried over — fix touched only the six test fixture modules; the outlook/save runs and G2 do not import those fixtures.
- U3: carried over — fix touched only the six test fixture modules; the offline indicator runs and G2 do not import those fixtures.
- U4: carried over — fix touched only the six test fixture modules; quarterly research files and its evidence tests (G5, G3) do not import those fixtures.
- U5: carried over — fix touched only the six test fixture modules; memo workflow files and its evidence (G3, G6, `pack_inventory.py`) do not import those fixtures.
- U6: carried over — fix touched only the six test fixture modules; workflow text and its evidence (G3, G6, cold-read probe) do not import those fixtures.
- U7: carried over — fix touched only the six test fixture modules; tw-equity-research and industry-research files are unchanged and their evidence tests (G5, G1) do not import those fixtures.
- U8: carried over — fix touched only the six test fixture modules; router files and routing evidence (G1, fresh session, routing probe) do not import those fixtures.
- U9: carried over — fix touched only the six test fixture modules; non-finance routing evidence (fresh session, routing probe, `obsidian/` diff) does not import those fixtures.
- U10: carried over — fix touched only the six test fixture modules; coexistence install/session evidence does not import those fixtures.
- U11: carried over — fix touched only the six test fixture modules; version/install/update files and G1 evidence do not import those fixtures.
- 8: re-tested (above).
- U12: re-tested (above).

## Re-run on 2026-12-21, at fdb09f66e380859015ab42577a7e84fbec6fcf5d

Earlier sections above are kept as recorded at `a66830ca6505a32a1d1c4979e042e65a16fc59a0` and `8d376c5506671b87eb7ba9bde96ce894731ee576`. This section records the re-run after commit `fdb09f66e380859015ab42577a7e84fbec6fcf5d`; the report's "Tried on" line names that commit.

### Fix-commit provenance and what it changed

- Fix range: `git diff --shortstat 235590a..fdb09f6` -> `5 files changed, 5 insertions(+), 5 deletions(-)`; the range is the single commit `fdb09f6` "test(finance): stop labelling ordinary tests as adversarial probes".
- Changed paths (all under `obsidian-finance/tests/`): `test_cross_skill_references.py`, `test_moved_docs.py`, `test_moved_skills_verbatim.py`, `test_router.py`, `test_us_equity_memo_merge.py`.
- Diff content: one comment line per file, `# concern: ...` -> `# Guards against: ...`. Changed lines that are not comments (`git diff 235590a..HEAD | grep -E '^[+-]' | grep -vE '^(\+\+\+|---)|^[+-]#' | wc -l`) -> `0`.
- Since the previously tested commit, `git diff --name-only 8d376c5..HEAD` lists only those five test files plus the acceptance report and this evidence file. No shipped content changed.

### Clean copy and setup check (step 2, re-run)

- Clean copy: `git worktree add --detach /private/tmp/claude-501/s/115009177689/scratchpad/acc-wt-fdb09f6 fdb09f66e380859015ab42577a7e84fbec6fcf5d`. `git rev-parse HEAD` in that worktree = `fdb09f66e380859015ab42577a7e84fbec6fcf5d`; `git status --porcelain` empty at start. Commands below ran from that worktree unless another directory is named.
- Tool versions: `Python 3.15.3`; `pytest 9.1.1`; node `v22.23.1`.
- Fresh isolated Claude config (`CLAUDE_CONFIG_DIR=/private/tmp/claude-501/s/115009177689/scratchpad/claude-config-fdb09f6`): `claude plugin marketplace add <clean copy>` and `claude plugin install obsidian-finance@obsidian-researchworker --scope user` succeeded; `claude plugin list` -> `Version: 1.4.0`, `Status: ✔ enabled`; `claude plugin details` -> `obsidian-finance 1.4.0`, `Skills (18)` (same 18 names as the earlier sections), `Agents (1) data-fetcher`; `claude plugin update ... --scope user` -> "already at the latest version (1.4.0)".
- Fresh isolated Codex home (`CODEX_HOME=/private/tmp/claude-501/s/115009177689/scratchpad/codex-home-fdb09f6`): `codex plugin marketplace add <clean copy>`, `codex plugin add obsidian-finance@obsidian-researchworker`, `codex plugin list --marketplace obsidian-researchworker` -> `obsidian-finance@obsidian-researchworker  installed, enabled  1.4.0`.
- No new conversation session was opened in this re-run; the fresh-session evidence is carried over.

### Which rows the fix could affect

- The change is to test files only, so the affected surface is the test command: Acceptance #8 and UI flow U12. Both were re-tested in full; every other row is carried over.

### Re-test of row 8 and U12 (in full)

- Focused test groups G1-G6, same commands as the top table (the five edited files are in G1, G3 and G4):
  - G1: `155 passed, 1 skipped in 4.49s`
  - G2: `57 passed in 1.06s`
  - G3: `6 passed in 0.08s`
  - G4: `17 passed in 0.10s`
  - G5: `135 passed in 10.85s`
  - G6: `77 passed in 5.47s`
- Moved data tests: `python3 -m pytest obsidian-finance/tests/data -q -p no:cacheprovider` -> `512 passed, 70 skipped in 2.21s`.
- Standalone selector test: `python3 -m pytest obsidian-finance/tests/data/test_capture_us_statement_shapes_legacy_selector.py -q -p no:cacheprovider` -> `4 passed in 0.02s`.
- Network-skip spot check: `python3 -m pytest obsidian-finance/tests/analysis/test_etf_aggregator_live.py -q -p no:cacheprovider` -> `2 skipped in 0.01s`.
- Version `1.4.0`: `obsidian-finance/package.json:3`, `obsidian-finance/.claude-plugin/plugin.json:3`, `obsidian-finance/.codex-plugin/plugin.json:3`, `.claude-plugin/marketplace.json:12`, `README.md:4,56`, `obsidian-finance/README.md:3`, `docs/migration.md:4,195`. Older `1.3.x` strings appear only as release history at `docs/migration.md:189,191,193`. No `obsidian-finance/CHANGELOG.md` is tracked.
- 18-skill wording: both plugin manifests (`:4`), `.claude-plugin/marketplace.json:13`, `README.md:4,70`, `obsidian-finance/README.md:12,16`, `docs/migration.md:4`. `git ls-tree -d --name-only HEAD obsidian-finance/skills/ | wc -l` -> `18`.
- `git diff --name-only 314e571..HEAD | grep -cE "monkey-skills|domain-teams"` -> `0`.
- Full package suite, NOT run by this tester: `python3 -m pytest obsidian/tests obsidian-finance/tests -q -p no:cacheprovider`. The station's `package-tests` record `.git/loom/suite-runs/bf7cedf1307091fb6fcac50761e571af54abf8c2.json` names that command, `head_sha` `fdb09f66e380859015ab42577a7e84fbec6fcf5d` and `result: pass`. The report rows cite the `finalize-review` check, which blocks acceptance on failure.

### Carried-over rows (reasons checked against `git diff 235590a..fdb09f6`)

- 1, 3, 4, 5, U1, U5, U6, U8, U10, U11: carried over — some of their evidence tests are in the edited files, but only a comment line changed in each, so what they check is unchanged; G1, G3 and G4 still pass with the same counts. The shipped skills, documents, manifests and install/session surfaces are not in the range.
- 2, 6, 7, U2, U3, U4, U7, U9: carried over — only test comment lines changed; the shipped skills, saved-note and vault checks, routing evidence and the source repository are not in the range.
- 8: re-tested (above).
- U12: re-tested (above).
