# Multi-quarter requests fill consecutive quarters and run oldest first — spec
intent: 2026-12-16-multi-quarter-oldest-first@8eb4c3b
confirmed-behavior: 2026-12-16 @94772b0
pre-build-review: not-required — wording added to three shipped skill instructions; no saved-data change, no script or public interface change, requirements settled with the user

## Requirements
REQ-1 — U.S. company quarters in chronological order
  WHEN a user asks us-equity-research for more than one fiscal quarter of the same issuer in one request, in any order, the skill instructions shall direct the agent to research and save the quarters from the oldest to the newest, starting each quarter only after the previous one is saved, so that each newer quarter's report compares against the forecast saved by the older quarter ("從舊寫到新 才能延續上一季的推測"), stated as an explicit rule in the skill text rather than a save-time block (user-decided A) → Acceptance #1
REQ-2 — Taiwan company quarters in chronological order
  WHEN a user asks tw-equity-research for more than one quarter of the same company in one request, in any order, the skill instructions shall direct the agent to research and save the quarters from the oldest to the newest, starting each quarter only after the previous one is saved, so that each newer quarter's report compares against the forecast saved by the older quarter, stated as an explicit rule in the skill text → Acceptance #2
REQ-3 — Industry quarters in chronological order
  WHEN a user asks industry-research for more than one quarter of the same industry study in one request, in any order, the skill instructions shall direct the agent to research and save the quarters from the oldest to the newest, starting each quarter only after the previous one is saved, so that each newer quarter's report compares against the forecast saved by the older quarter, stated as an explicit rule in the skill text → Acceptance #3
REQ-4 — Gaps inside the request filled
  WHEN the span from the oldest to the newest requested quarter contains quarters without saved research, the skill instructions shall direct the agent to research those quarters too, in chronological order, and to skip quarters already saved that need no further work ("以補齊連續季度的分析報告為前提") → Acceptance #4
REQ-5 — Gap back to the study's latest saved quarter filled
  WHEN the same study already has a saved quarter older than the oldest requested quarter, the skill instructions shall direct the agent to also research every quarter after the latest such saved quarter up to the requested quarters, and to list the quarters it will write before starting without asking; WHEN the study has no saved quarter, only the requested quarters are written (user-decided B) → Acceptance #5
REQ-6 — Default cutoff for historical quarters
  WHEN the agent writes a quarter it added under REQ-4 or REQ-5, or a historical quarter for which the user gave no cutoff, the skill instructions shall set its cutoff to two weeks after the company's earnings release for that quarter, or for an industry quarter to the last day of the second month after the quarter ends; a user-given cutoff takes precedence; IF the earnings release date cannot be verified THEN the agent shall ask the user for that quarter's cutoff; information published after the cutoff shall not be used in that quarter's analysis or forecast → Acceptance #6
REQ-7 — Single-quarter requests without gaps unchanged
  WHEN a user asks for one quarter and no quarter needs filling under REQ-5, the skills shall behave as before this change → Acceptance #7

## Design decision
- Add a short "multiple quarters" rule to each of the three SKILL.md files, at the place where each already handles multi-period or previous-quarter work (us: the "If the request covers multiple periods" paragraph in §1; tw: the 確定公司、期間與截至時間 section; industry: the `resume` paragraph for requested and previous quarter). user-decided — option A at decision point ①: instruction text, not a save-time block.
- Gap filling covers the requested span plus the gap back to the study's latest saved quarter. user-decided — option B.
- Default cutoff: earnings release + 2 weeks for company quarters (user-decided 2026-12-16); end of the second month after quarter end for industry quarters (agent-decided, shown at ②). Reason for the interval: release + 2 weeks keeps the call, the formal quarterly filing and early market discussion while leaving the next-quarter forecast a near-full-quarter horizon; a pre-next-release cutoff would expose most of the next quarter's Taiwan monthly revenue. The industry default matches the existing tw-equity example cutoff for 2025Q3 (2025-11-30), by which U.S. 10-Q (40/45-day) and Taiwan Q1–Q3 report (45-day) deadlines have passed. The exact interval is a judgment call, disclosed to the user.
- An unverifiable release date leads to a question for that quarter, not an inferred date. agent-decided — inferring a date would risk using post-cutoff information.
- A quarter saved as partial research (some data still pending) counts as saved; the next quarter starts and uses what that quarter saved, leaving dependent comparisons pending as the skills already require. agent-decided — existing rules "Published partial research is resumable" and "Leave dependent comparisons pending".
- Later market views remain available through the existing pre-next-release forecast revision (us-equity-research SKILL.md "When the user asks before the next earnings release", industry-research same); no new revision mechanism. agent-decided — reuse.
- No change to `research_store.py`, `market_research.py` or any saved data. agent-decided — the save helpers cannot tell a multi-quarter request from a single latest-quarter request.
- Bump obsidian-finance 1.1.0 → 1.2.0 (minor: the agent now writes quarters the user did not name and applies a default cutoff) in every place AGENTS.md rule 6 lists. agent-decided — AGENTS.md rule 6.
- Verification: fresh-context cold readers given only the shipped skill folder and multi-quarter requests (scrambled, gap, saved-history, no cutoff) must state the order, the filled quarters and the cutoffs for each skill; plus the package test suite. agent-decided — the change is instruction text.

## Alternatives considered
- Save-time block refusing a quarter whose previous quarter is unsaved — rejected by the user at ① (option B there).
- Fill only gaps inside the requested span (option A) — rejected by the user; a single later-quarter request would miss the previous forecast.
- Cutoff on the earnings release day — rejected: excludes the call discussion and market response the user named.
- Cutoff just before the next earnings release — rejected: Taiwan monthly revenue for most of the next quarter would already be public, making the revenue forecast near-trivial.
- One shared rule in obsidian-finance/README.md referenced by all three skills — rejected: industry-research does not route through that section; an inline rule where the work happens is harder to skip.

## Current state evidence
- Forward: obsidian-finance/skills/us-equity-research/SKILL.md:69 "If the request covers multiple periods, identify affected issuer/quarter scopes first" — no order, no gap filling.
- Reverse: obsidian-finance/skills/tw-equity-research/SKILL.md:48 "沿公司入口查上一季的 04 預測" and obsidian-finance/skills/industry-research/SKILL.md:23-24 "Call `resume VAULT MARKET QUARTER` through the helper for the requested and previous quarter" — each quarter reads the previous quarter's saved forecast.
- Error: obsidian-finance/skills/industry-research/SKILL.md:29-31 "If `record` is null ... Leave dependent comparisons pending" — what a newer quarter does today without a saved older quarter; us-equity-research SKILL.md:28-31 asks for a missing cutoff today.
- Data: obsidian-finance/scripts/research_store.py:1926 `publish(...)` and :2164 `discover(...)` — per-quarter save and discovery; unchanged. tw-equity-research SKILL.md:14 historical research requires an explicit timezone-aware cutoff.
- Boundary: the three SKILL.md files plus version records (plugin.json ×2, package.json, marketplace.json, READMEs, docs/migration.md); no scripts, no technical-analysis.

## UI flows
Surface: the user's chat request to a quarterly research skill, and the quarterly reports saved in the vault.

| case | what the user does | what they see |
|---|---|---|
| Scrambled multi-quarter | asks for 2025Q3, 2025Q1, 2025Q2 of one company or industry | reports are saved 2025Q1 → 2025Q2 → 2025Q3; each compares against the forecast saved by the previous one |
| Gap inside the request | asks for 2025Q1 and 2025Q3 | agent lists 2025Q1, 2025Q2, 2025Q3, then saves them in that order |
| Gap back to saved history | asks for 2025Q4 when the study's latest saved quarter is 2025Q1 | agent lists 2025Q2, 2025Q3, 2025Q4, then saves them in that order; 2025Q2 compares against the saved 2025Q1 forecast |
| No saved history | asks for 2025Q3 of a new study | only 2025Q3 is written |
| No cutoff given | any added or historical quarter without a user cutoff | the report states its cutoff: company — earnings release date + 2 weeks; industry — last day of the second month after quarter end |
| Release date unverifiable | a company quarter whose earnings release date cannot be confirmed | agent asks for that quarter's cutoff before writing it |
| User-given cutoff | user names a cutoff for a quarter | that cutoff is used |
| Older quarter incomplete | part of an older quarter's data is not yet published at its cutoff | that quarter is saved with missing items listed as pending, then the next quarter is written with dependent comparisons pending |
| Single quarter, no gap | asks for 2025Q3 when 2025Q2 is saved or the study is new | same as today |

Empty: the "No saved history" row. In progress: the up-front list of quarters to write; otherwise the skills' existing progress reports. Error: the "Release date unverifiable" and "Older quarter incomplete" rows.
