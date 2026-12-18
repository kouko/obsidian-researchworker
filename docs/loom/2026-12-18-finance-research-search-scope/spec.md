# Finance research search scope — spec
intent: 2026-12-18-finance-research-search-scope@6ae243f
confirmed-behavior: 2026-12-18 @339482f
pre-build-review: not-required — bounded authoring guidance inside one existing package; no schema, acquisition script, security, irreversible-data or cross-system architecture change

## Requirements

REQ-1 — Search beyond filings before concluding
  WHEN a company quarter is researched under the US or Taiwan equity skill, the shipped guidance shall require the agent, before stating conclusions, to search for and use information published on or before the cutoff beyond the issuer's filings, covering at least earnings-call content, analyst expectations, peer or competitor news, upstream or downstream supply-chain news, and relevant news or policy events, each cited with its publication date and excluded when published after the cutoff → Acceptance #1

REQ-2 — Gaps record the searches tried
  IF a required information category or a needed fact cannot be found, THEN the report shall list it as a gap only together with the sources or queries actually searched and what remains missing, and a gap without a search record shall not be written → Acceptance #2

REQ-3 — Company-triggered industry quarter with complete data
  WHEN an industry study is started from a company quarter, the guidance shall select the calendar quarter that overlaps the issuer's fiscal quarter most and whose data are complete by the cutoff (for NVDA FY2025Q4 with cutoff 2025-03-12, calendar 2024Q4), and the industry study shall draw on multiple source types — an industry data series, leading-company guidance, and upstream capacity or policy evidence — rather than a single month of data, and shall meet the same search scope and depth as a standalone industry study rather than a lighter prerequisite pass (user: 「如果因為要研究個股而先去研究產業的話 產業分析也要用一樣的研究深度去研究」) → Acceptance #3

REQ-4 — One shared requirement, existing safeguards kept
  WHEN the US equity, Taiwan equity or industry research skill is used, its shipped entry shall require the same search-scope reference, while the existing cutoff, source-retention and continuation rules continue to apply and existing user notes and settings are not rewritten → Acceptance #4

## Design decision

- agent-decided — Add one package-local reference, `obsidian-finance/references/search-scope.md`, beside `report-writing.md`; the three skill entries link to it with a short line. Critique (complexity mode) verdict PROCEED with this smallest shape: prose only, no new script, field or checker.
- user-decided — Taiwan equity research adopts the same requirement (kouko, decision point ①, 2026-12-18).
- agent-decided — Industry research uses an industry-oriented subset of the categories (industry data series, leading-company guidance and outlooks, upstream capacity, demand-side capex, policy and news); company research uses the five categories in REQ-1. Both live in the same reference so the rules cannot drift.
- agent-decided — Replace, not add to, the wording that currently makes earnings-call material optional in `us-equity-research/SKILL.md` and the "narrow the conclusion and leave required work pending" exit in `research-method.md`: a gap remains allowed, but only after a recorded search. This keeps one rule instead of two conflicting ones.
- agent-decided — News, reports and management statements stay distinguished from original documents and are not treated as independent verification (intent Constraint); the reference says so explicitly.
- agent-decided — Search is bounded by eligibility, not by count: no fixed number of searches or sources, since a quota can be met without depth. The search record in a gap is the observable proof.
- agent-decided — The quarter selection rule changes only the company-triggered default in `us-equity-research/SKILL.md`; a user-named industry quarter still takes precedence, and standalone industry research keeps its existing quarter rules.
- user-decided — A company-triggered industry study is held to the same search scope and depth as a standalone industry study (decision point ②, 2026-12-18).
- agent-decided — Paid or login-only sources are out of scope; the reference names only publicly reachable kinds of sources.
- agent-decided — Patch release bump of obsidian-finance with all recorded version locations synchronized (AGENTS.md rule 6), because shipped instructions change but no capability is added or removed. Minor would also be defensible; patch matches the 2026-12-16 reading-depth precedent.

## Alternatives considered

- Per-skill copies of the search list — rejected: three copies drift; the 2026-12-16 change already set the shared-reference pattern.
- A mechanical checker that counts searches or non-filing sources — rejected: counts can be satisfied without depth and add code the user did not ask for.
- A minimum source count per report — rejected for the same reason; the gap search record is the provable obligation.
- Keeping the industry quarter rule and only adding search — rejected: the incomplete quarter alone forced the semiconductor study to be partial regardless of search effort.

## Current state evidence

- Forward: `obsidian-finance/skills/us-equity-research/SKILL.md` lines 306–309 — earnings-call material is optional ("Continue independently supported work when call material is unavailable"); no instruction to search news, expectations, peers or supply chain.
- Reverse: `obsidian-finance/skills/tw-equity-research/SKILL.md` line 41 — searches only MOPS and the company IR page for call material; `obsidian-finance/skills/industry-research/SKILL.md` "Research and review" step 2 — "Acquire and read eligible originals" with no source-type coverage.
- Error: `obsidian-finance/skills/us-equity-research/references/research-method.md` lines 52–54 — "acquire them when authorized or narrow the conclusion and leave required work pending", the exit taken in the 2026-12-18 NVDA run (4 web searches, all in the first 3 minutes).
- Data: `obsidian-finance/references/report-writing.md` — existing shared reference linked from all research skills; the source-list format in reports is unchanged.
- Boundary: `obsidian-finance/skills/us-equity-research/SKILL.md` lines 42–50 — company-triggered industry quarter "covering the issuer's period end"; storage, registrations and hashes are untouched (intent Out of scope).

## UI flows

The changed surface is authored research notes; request commands and save prompts stay those of the existing skills.

| Case | What the researcher does | What they see |
|---|---|---|
| Company quarter, information available | Asks for a quarterly study with a cutoff | Reports that cite earnings-call content, analyst expectations, peer, supply-chain and news or policy items, each with a publication date on or before the cutoff |
| Company quarter, something not found | Same request | The gap list names each missing item, where it was searched, and what is still missing |
| Industry study started from a company quarter | Agrees to research the industry first | The industry study uses the calendar quarter with complete data at the cutoff (NVDA FY2025Q4 → 2024Q4) and cites several kinds of industry sources, at the same depth as an industry study requested on its own |
| Information published after the cutoff | Same request | It does not appear in that quarter's analysis or forecast |
