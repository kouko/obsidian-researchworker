# Installed 3.2.1 `us-equity-research` baseline trial (NVIDIA FY2025 Q2)

Recorded 2026-12-26. This isolated fixture trial was initiated after the previous Codex session paused on its 5-hour usage limit and was taken over in the same repository (`feat/2026-12-24-write-quarterly-notes-by-the-obsidian-note-rules`). It exercises the locally installed `obsidian-finance` **3.2.1** `us-equity-research` note rules on the frozen NVIDIA FY2025 Q2 source set without modifying the user's vault, installed plugin files, or pre-existing uncommitted branch edits.

## Environment and scope

- **Installed baseline inspected**: `/Users/kouko/.codex/plugins/cache/obsidian-researchworker/obsidian-finance/3.2.1/skills/us-equity-research/SKILL.md` and `references/research-notes.md` (version **3.2.1**).
- **Fixture output**: [`2025Q2 NVDA NVIDIA.md`](installed-workflow-fixture/investing/industries/us/2025Q2%20NVDA%20NVIDIA.md).
- **Source set and cutoff**: [`nvidia-full-source-set.md`](nvidia-full-source-set.md), cutoff `2024-08-29 23:59 EDT`.
- **Wall-clock timing**: `2026-12-26T08:40:57Z` → `2026-12-26T08:41:22Z` (~25 seconds) to write the single fixture note from the already-inspected frozen source set and `nvidia-full-independent-review.md` checklist. Token count, cost, and backend model identity were not measured.
- **Boundary**: No SEC EDGAR access, no live vault writes, no plugin edits, and no local copies of official documents saved under `data/2025Q2/`.

## Execution observations

- The installed 3.2.1 rules cleanly handled the missing cutoff-day closing price via **When to withhold**: the note omitted the 3-horizon table, explained what was searched (`The National 2024-08-29` missing timezone), set `status: partial`, and completed the remaining financial, operating, industry, forecast, risk, and synthesis sections.
- Chinese money-amount rules (`億` / `兆`, never `十億` / `百萬`, per-share in USD) were satisfied throughout.
- Because the note was written using verified facts from the frozen source set plus the previously recorded `nvidia-full-independent-review.md`, it does **not** test independent live source discovery from scratch, SEC acquisition, or multi-quarter continuation.

## Independent review findings

A fresh-context read-only `research` subagent reviewed the fixture note against `nvidia-full-source-set.md`, `nvidia-full-independent-review.md`, and installed `3.2.1/references/research-notes.md`:

| Check | Result |
|---|---|
| Cutoff compliance (`2024-08-29 23:59 EDT`) & version hygiene | **PASS** — unverified `9:47 PM` timezone excluded; Reuters archive gap disclosed; no post-cutoff clues leaked in. |
| Numerical accuracy & Chinese money units | **PASS** — no `十億`/`百萬`; ratios/deltas match `nvidia-full-independent-review.md`; pre-split `$5.98` warned. |
| Customer concentration (direct + indirect, no summing) | **PASS** — 4 direct (14%, 11%, 11%, 10%) + 2 indirect (≥10% each), explicit no-sum caveat. |
| Blackwell inventory provisions/reversals & purchase obligations | **PASS** — `$9.08億` provision / `$0.85億` reversal / ~2.7pp drag; `$397.81億` obligations with cancellable/adjustable caveat. |
| Cash-flow definition | **PASS** — company-defined FCF (`134.83 億美元`), buyback cash-paid vs transaction distinction, `$500 億美元` authorization ≠ executed. |
| Valuation/price gap & `When to withhold` | **PASS** — 3-horizon table withheld, `status: partial`, rest of analysis completed. |
| Frontmatter / status / section order (3.2.1) | **PASS** — English keys, Chinese section order matches 3.2.1, horizon-effect notes present. |
| `預測` (Forecast) table format (3.2.1) | **MINOR GAP** — Q3 guidance and consensus written as bullets rather than the 7-column forecast table required by 3.2.1. |
| `資料來源` local originals column | **INFO** — `本地原檔` cells empty because the fixture did not copy originals into `data/2025Q2/`. |

## Comparison against prior NVIDIA experimental runs

| Aspect | Prior continuous (`nvidia-full-continuous.md`) | Prior question-led (`nvidia-full-question-led.md`) | Installed 3.2.1 fixture (`2025Q2 NVDA NVIDIA.md`) |
|---|---|---|---|
| Customer concentration | Omitted | Omitted | Included (from shared review/10-Q) |
| Blackwell provisions & obligations | Included (no cancellable caveat) | Omitted | Included with cancellable caveat |
| FCF definition | Company FCF | Simplified (missing principal) | Company FCF |
| Missing cutoff price handling | Left valuation open | Left valuation open | Explicit 3.2.1 `When to withhold` (`status: partial`) |
| Independent live discovery | Self-reported from frozen set | Self-reported from frozen set | Not tested (seeded from frozen set + prior review) |

**Boundary**: Because the fixture author already saw `nvidia-full-independent-review.md`, this trial validates **3.2.1 note structure, unit rules, and withholding behavior**, not whether a cold run of 3.2.1 would independently discover customer concentration or avoid omissions without a prior review. It cannot be used to rank 3.2.1 above or below either experimental prompt on discovery quality.

## Remaining unverified items

- Live/primary-source re-fetch of the 6 external URLs and pre-cutoff webpage archives.
- 10-Q accounts-receivable concentration table and ending inventory balance details.
- Cold-run execution of installed 3.2.1 across all three companies (and worktree 3.3.0) with equal blind review and measured token/cost usage.
