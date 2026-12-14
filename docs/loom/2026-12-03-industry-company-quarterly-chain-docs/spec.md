# Industry and company research that include each other, one cycle per quarter — spec
intent: 2026-12-03-industry-company-quarterly-chain-docs@0ed0e72dd93c035a920b50f86cec1f27fde1cf9f
confirmed-behavior: 2026-12-04 @14e334e
pre-build-review: not-required — wording-only change to shipped agent instructions; no code, no rewrite of existing vault data, no security surface, and every existing publish check is kept

## Requirements
REQ-1 — Company quarters publish without the pilot's two blocking errors
  WHEN an agent in a fresh session follows only the shipped skill docs to research an industry quarter, one in-industry company quarter and one supply-chain company quarter in a clean test vault, the company quarter publish shall complete without an "ambiguous original filing identity" error from a peer filing and without a frozen analysis identity error from the method binding → Acceptance #1

REQ-2 — No placement gaps in the next quarter
  WHEN the next quarter's continuation check runs on those published company quarters, the result shall report no gap caused by where source payloads were saved → Acceptance #2

REQ-3 — Industry study proposes companies, asks once, then runs them
  WHEN an industry quarter's research is ready to publish, the agent shall list the proposed in-industry and supply-chain companies with the industry claim IDs each will cite, ask the user once which to research ("列出清單後詢問一次"), record the selected companies in the industry study's pending list when publishing, and then complete the selected company quarters in order followed by the industry recap without a per-company instruction → Acceptance #3

REQ-4 — Opt-in automatic expansion, one level, capped
  WHERE the user starts with "自動展開" and a company limit, the agent shall skip the company-list question and research, in order, the in-industry and directly connected supply-chain companies found in the industry and company studies, expanding one level only ("只展開一層加家數上限") and stopping at the limit, then publish the industry recap; IF no limit was given THEN it shall ask for one before starting; companies further upstream or beyond the limit shall be listed but not researched → Acceptance #4

REQ-5 — Company research includes the industry
  WHEN a company quarter is researched and an industry quarter for its industry was published before the issuer cutoff, the company's industry-and-competition note shall cite those industry claims and state where the company is consistent with or diverges from the industry → Acceptance #5

REQ-6 — Same-quarter industry recap includes the companies
  WHEN the listed company quarters are published, the agent shall publish a new revision of the same industry quarter in which each listed company's industry note summarizes and links that company's quarter and states which industry judgments it confirmed or contradicted, the industry overview summarizes those results, any listed company without a published quarter is named, and the prior revision's content is retained in the notes → Acceptance #6

REQ-7 — Optional pre-earnings forecast update
  WHEN the user asks to update forecasts before the next earnings release, the agent shall publish the company's forward forecast and the industry outlook as new versions with the latest eligible data while retaining the earlier forecasts for later comparison with actual results → Acceptance #7

REQ-8 — Ask before a single-stock study without an industry study
  IF the user asks for a company quarter and no industry quarter exists for its industry, THEN the agent shall ask whether to research the industry first, and when the user declines, shall continue the company quarter with a peer and demand-indicator comparison in its industry-and-competition note that states no industry study was available → Acceptance #8

REQ-9 — Documentation only, tested and versioned
  The change shall add no script, command, mapping-table mechanism, skill or separate cross-analysis note ("不要又搞出複雜的對照表機制跟 script 出來"), shall pass the package test suite, and shall bump the obsidian-finance version in every recorded location → Acceptance #9

REQ-10 — Resume from the vault without a progress file
  WHEN the user starts a new session and asks to continue an industry quarter whose company quarters were interrupted, the agent shall read the industry study's pending list, treat a company as done only when its quarter is published in the vault, and continue with the first unfinished company without asking for progress and without a new script or progress file → Acceptance #10

## Design decision
- Cycle: one pass per quarter after the earnings season — industry first, then companies, then a same-quarter industry revision as the recap; the next quarter's industry study starts from the recap. user-decided ("B + 產業回顧").
- Peer filings: only the issuer's own original filing uses `kind: financial_original`; peer or other-company filings registered under the issuer use a descriptive kind such as `peer_10q`. Reason: one `financial_original` fiscal identity per quarter (research_store.py:231, :889). agent-decided.
- Method binding: list the six `analysis_inputs` fields (`kind`, `version` = the method registration's `identity`, `authored_at`, `projection`, `content_ref`, `content_digest`). Reason: the frozen-identity check rejects any other key set. agent-decided.
- Payload placement: state that `data/sources/` holds registrations only, with the consequence (invalid-source gaps next quarter). agent-decided.
- Adoption note: adopted claims go into one ordinary quarter note without `finance_role` (for example `market-claims.md`) that `candidate_notes` point at. Reason: role notes are excluded as candidate notes (research_store.py:366). agent-decided.
- Automatic expansion: opt-in by the user's words at the start; one level from the industry (in-industry plus direct suppliers/customers); a user-given company limit, asked for when missing; deeper or over-limit companies are listed only. user-decided.
- Progress: selected companies go into the industry record's existing `pending` list at the first publish; completion is read from whether `assets/equities/<id>/cycles/<quarter>/` holds a published quarter; companies found during automatic expansion are named in the finding company's report and read back on resume; the recap clears done entries. No progress file, no parsing script. user-decided ("不希望又搞出複雜的程式解析").
- Company selection: one question after the industry publish; the user's selection authorises the sequential company quarters and the recap. user-decided.
- Company list and recap live in industry-research "Publish and hand off"; the recap uses the existing `companies` entries and overview of the next revision. Industry claims in the recap cite the original company filings as sources (industry sources need URL, locator, observation period); the company quarter notes are linked in the body for navigation. agent-decided.
- Pre-earnings update: reuse the existing forecast revision rules (equity-research-us SKILL.md:310) and industry same-quarter revision; docs only add when to do it and that the earlier forecast must remain for forecast-error comparison. agent-decided.
- Missing industry study: the question is asked before starting the company quarter; declining keeps today's industry-and-competition minimum output. user-decided.
- Version: minor bump, new capability in the documented workflow (AGENTS.md rule 6). agent-decided.

## Alternatives considered
- Separate cross-analysis note — rejected by the user: nothing reads it later.
- Separate preview and first-look notes (option C) — rejected: needs new note roles and core publish changes; benefits are mainly reading convenience and speed.
- Defer company findings to next quarter only (plain B) — rejected by the user in favour of the same-quarter recap.
- Point `candidate_notes` at the fixed industry-and-competition note — rejected: role notes cannot be candidate notes.
- Automatically start an industry study when none exists — rejected by the user: ask first.
- Automatically run every listed company, or wait for one instruction per company — rejected by the user in favour of one question then sequential runs.

## Current state evidence
- Forward: obsidian-finance/skills/industry-research/SKILL.md:78 "Publish and hand off".
- Reverse: obsidian-finance/skills/equity-research-us/references/industry-and-competition.md:41 "Adopt quarterly market evidence"; equity-research-us/SKILL.md:132 `candidate_notes`.
- Error: obsidian-finance/scripts/research_store.py:231, :889 single `financial_original` identity; :366 ordinary-note filter; :814 source catalog scan.
- Data: obsidian-finance/skills/industry-research/references/record.md:20-45 revision, `companies`, forecasts; equity-research-us/SKILL.md:165-188 registrations and `analysis_inputs`.
- Boundary: shipped Markdown under obsidian-finance/skills/{equity-research-us,industry-research} plus version records; no scripts and no tw-equity-research.

## UI flows
| case | what the user does | what they see |
|---|---|---|
| Industry study | asks for an industry quarter after earnings season | before publishing, a list of proposed in-industry and supply-chain companies with the claims each will cite, and one question: which ones to research; the industry notes are then published with the selection shown as pending work |
| Selection | picks some or all companies | the agent researches each selected company in turn, reporting progress, then publishes the industry recap |
| Automatic expansion | starts with "自動展開" and a limit | no list question; the agent researches the discovered in-industry and direct supply-chain companies in turn up to the limit, then publishes the recap and lists companies it did not expand |
| Automatic expansion, no limit | starts with "自動展開" only | the agent asks for the company limit before starting |
| Resume | in a new session, asks to continue the industry quarter | the agent reads the pending list, checks which company quarters exist, and continues with the first unfinished company |
| Selection: none | answers none | the industry study stays as published; no company quarter starts |
| No company identified | same, when the study names no company | the report says no company was selected and why |
| Company study | asks for a listed company's quarter | the company quarter publishes; its industry-and-competition note cites the industry claims and says where the company agrees or diverges; a separate note lists the adopted claims and dates |
| Claim not yet public at the company's cutoff | same | that claim is left out and the report names it and the missing evidence |
| Industry recap | asks for the recap after the company quarters | the same industry quarter shows a new version: each company's note summarizes and links its company study and what it confirmed or contradicted; the overview sums up; earlier content stays in the notes |
| Recap with a company missing | asks for the recap before every listed company is done | the recap covers the finished companies and names the missing ones |
| Pre-earnings update | asks to update forecasts before the next release | the company forecast and industry outlook show a new version; the earlier forecast is still visible |
| Single stock, no industry study | asks for one company's quarter | the agent first asks whether to research the industry first |
| User declines | answers no | the company quarter proceeds; its industry note compares peers and demand indicators and states no industry study was available |
| Next quarter | asks to continue | the continuation check shows no gaps from where files were saved; the industry study starts from the recap |

All steps run in conversation with progress reported in chat. No existing note is rewritten except as a new version of the same quarter, with prior content retained.
