# Finance report reading depth — spec
intent: 2026-12-16-finance-report-reading-depth@d9c5a30
confirmed-behavior: 2026-12-16 @e829653
pre-build-review: not-required — bounded report-authoring guidance inside one existing package; no schema, acquisition, security, irreversible-data or cross-system architecture change

## Requirements

REQ-1 — Independently readable analysis
  WHEN a reader opens a company, industry or standalone technical analysis produced under the affected skills, the report shall introduce its subject in a concise verified profile table, explain the background and terms needed for its question, and provide the evidence-to-conclusion reasoning without requiring another report to understand it → Acceptance #1

REQ-2 — Depth follows the report's purpose
  WHEN a report is authored, the guidance shall distinguish the subject introduction, necessary background and analysis obligations for financial, operating, company industry/competition, forward forecast, valuation/risk, technical, synthesis and standalone industry research, while allowing navigation overviews and evidence attachments to retain their own purposes → Acceptance #2

REQ-3 — Tables for numbers, diagrams for supported relationships
  WHEN material numbers, comparisons, calculations, relationships or scenarios are presented, the report shall prefer tables with periods, units, comparison basis and sources for numerical evidence, retain explanatory reasoning and counterevidence in prose, and use Mermaid where it clarifies relationships while distinguishing supported facts, attributed explanations and hypotheses without fixed word or diagram quotas → Acceptance #3

REQ-4 — Reachable guidance with existing safeguards
  WHEN any affected skill is used to author or assess an analysis, its shipped entry shall require the common reading standard and applicable report-type row while preserving the existing acquisition, cutoff, source-retention, continuation, package-sharing and user-data protections → Acceptance #4

## Design decision

- agent-decided — Keep one package-local reference, `obsidian-finance/references/report-writing.md`, containing the common standard, the eight-row depth matrix and the reader-facing acceptance checklist; these responsibilities form one coherent authoring reference and need no runtime or configurable policy layer.
- agent-decided — Require the reference from the US, Taiwan, industry and standalone technical skill entries before their applicable authoring/review work; callers use paths relative to their loaded skill so the reference ships with the existing finance package rather than depending on another plugin.
- user-decided — Preserve the existing package-sharing model; the user answered “那就維持現狀吧” to the choice between separate invocation and separately installable skill folders. No per-folder standalone guarantee is added.
- agent-decided — Keep existing role templates, headings and role-specific methods; put the compact subject profile and topic background into their existing readable opening or suitable subsections. Add only the method cross-reference or wording correction needed to avoid conflicting authoring instructions; a broad template redesign is excluded by the confirmed intent.
- agent-decided — A self-contained report repeats sufficient verified background even when other reports exist; links can carry deeper history, full calculations and source details, but cannot substitute for reasoning needed to assess its own conclusion.
- agent-decided — Technical reports require a concise verified subject and business introduction, plus technical background relevant to their conclusions; they do not become a second fundamental analysis. The shared guidance does not authorize company-context lookups outside an existing skill's input/search boundaries or before its existing acquisition prerequisites.
- agent-decided — When subject/context evidence is missing, say which introduction or inference is unsupported and retain the limitation; do not manufacture profile facts or relax historical eligibility just to fill the table. Missing required context prevents claiming the affected analysis is independently complete.
- agent-decided — Use numerical tables to reduce repeated numerical prose, but retain quantities in prose when essential to a definition, qualification or argument. Show why comparisons matter rather than narrating every cell. Respect units, denominators, stock/flow distinctions, report/estimate differences and percentages versus percentage points.
- agent-decided — Make relationship attribution explicit in diagram labels/captions; neither an arrow nor successful Mermaid rendering establishes causation. Choose a suitable numerical chart rather than force a process diagram to encode amounts.
- agent-decided — Do not add a time/cost cap, a new search-stopping rule, numerical quality scores or fixed chapter/diagram counts; these were not agreed. Use the existing substantive research and insufficiency rules.
- agent-decided — Check representative outputs using public or synthetic material in isolation. The user's accepted NVDA sample informs the desired reading quality locally; do not copy private vault notes, local paths or source packets into published evidence.
- agent-decided — Bump the finance plugin patch release and synchronize its recorded versions because shipped instructions change; retain separate evidence for source checks, installed-package state and fresh-session behavior, as required by repository principles.
- agent-decided — Complexity verdict: PROCEED-WITH-CAVEAT. The smallest equivalent change is one shared reference plus short entry links, rather than eight new templates or four copies of the matrix. Estimated authoring surface is one new reference of roughly 90–140 lines and approximately 2–5 linking lines per entry; exact counts belong to the implementation evidence. No runtime functions or configuration are added. No safe code deletion is identified; only directly superseded guidance may be replaced to avoid duplication.

## Alternatives considered

- Introduce background only in synthesis — rejected because financial, operating and other reports would still require another note to be understood.
- Repeat the full company study in every report — rejected because standalone readability requires relevant context, not repeated unrelated history or methods.
- Duplicate the guide in every skill folder — rejected because the user chose to retain current package sharing; duplicate rules add maintenance without an agreed separately installable capability.
- Write a different template for every company or replace every role template now — rejected because the agreed improvement is shared quality with purpose-specific depth, and a broad template redesign is outside this change.
- Enforce word counts, a diagram quota or a numerical quality score — rejected because surface volume does not prove that a conclusion is explained or supported.
- Link to an external website or another plugin for the standard — rejected because this finance package must carry the authoring reference it requires.

## Current state evidence

- Forward: `obsidian-finance/skills/us-equity-research/SKILL.md`, “Fixed quarterly notes” — selects role templates and says each analysis is a standalone study; `obsidian-finance/skills/industry-research/SKILL.md`, “Research and review” — starts industry analysis.
- Reverse: `obsidian-finance/skills/tw-equity-research/SKILL.md`, “保存與接續” — reuses US role templates and the package helper; `obsidian-finance/skills/technical-analysis/SKILL.md`, “Present and save” — owns the standalone technical note's reading order.
- Error: `obsidian-finance/skills/us-equity-research/references/research-method.md`, “Output acceptance” — already requires evidence and independent inquiry; `obsidian-finance/tests/test_research_markdown_templates.py`, `test_analysis_template_exposes_material_checks_as_separate_sections` — checks section structure, which alone cannot establish reader context or substantive depth.
- Data: `obsidian-finance/skills/us-equity-research/templates/operating-analysis.md`, frontmatter and “Research question”/“Conclusion”/driver sections — existing flat role metadata and report headings remain the format; `obsidian-finance/skills/industry-research/references/record.md`, quarterly note properties — industry metadata and record structure are unchanged.
- Boundary: `PRINCIPLES.md`, “Non-negotiables” items 1 and 3; confirmed intent, “Out of scope” — preserve user notes and existing contracts, do not broaden this into acquisition/model/storage work or bulk report rewrites.

## UI flows

The changed surface is authored research prose and its tables/diagrams, not a new command, screen or background service. Report requests and save authorization remain those of the existing skill.

| Case | What the reader does | What they see |
|---|---|---|
| Company report, unfamiliar reader | Open a financial, operating, competition, forecast or valuation report directly | A concise company/business profile, terms and relevant background, followed by the report's own evidence and reasoning; other notes are optional reading. |
| Industry or technical report | Open the report directly without prior company research | The market or stock/business identity and context needed for that particular analysis, without unrelated full company research. |
| Synthesis | Read the investment synthesis directly | Enough company context, key numerical evidence and explanation of conflicts/trade-offs to follow the combined judgment, even if calculation details are linked elsewhere. |
| Numerical comparison | Read growth, financial changes, scenarios or model outputs | Values and calculations primarily in sourced comparison tables; prose explains the implication rather than repeating each cell. |
| Relationship or scenario | Read a material operating mechanism or conditional path | A Mermaid diagram when it clarifies the relationships, with company explanations and unverified hypotheses identified; prose retains material qualifications. |
| Missing evidence / partial analysis | Open a supported but unfinished report | Verified findings and useful context where available, plus the missing evidence and the conclusion it prevents; no invented numbers, profile facts or unsupported arrows. |
| Navigation / evidence attachment | Open a quarter overview or evidence attachment | Its concise navigation or evidence description; it is not expanded into another full research report. |
| Existing user notes | Finish this plugin-guidance update | Existing vault notes and settings remain as they were; the update does not regenerate their contents. |

- Empty: an unsupported research request retains the existing skill's no-eligible-data or pending-work response; this authoring change does not invent an empty full report.
- In progress: existing research progress and acquisition reporting remain unchanged; no new progress surface or fixed wait is introduced.
- Error: existing source, cutoff and save failures retain their current messages and recovery paths; the common guide cannot override them to complete a section.
- Success: applicable analysis reports meet the relevant row and common reading checks. A partial report may contain supported conclusions but cannot claim unverified scope complete.
- Paths: direct entry and resumed authoring use the same reading standard; reusable reports are not automatically rewritten. Optional links lead to deeper material, while the current report retains the context and reasoning necessary to understand its conclusion.

## Dogfood repair continuity

User-authorized integration, 2026-12-16 — “開第四輪重新驗證吧” permits a fourth verification round in this same episode after main advanced to 4127dd2 (#47). Combine oldest-first/default-cutoff guidance with the shared reading standard and examples; publish current records as finance 1.2.1. No requirements reset or existing-note migration. Earlier native runs establish only their tested 1.1.1 state; installed 1.2.1 loading needs new evidence, while actual example adoption remains unconfirmed.

User-approved teaching aid — On 2026-12-16 the user approved a shared worked-example reference demonstrating numeric presentation, standalone reasoning and attributed Mermaid. Link it from the common guide; use explicitly fictional evidence and adaptable principles, not fixed chapters or research inputs. This implements existing REQ-1–4 and preserves the same bounded review episode. Earlier native acceptance remains valid for its tested version; transfer to a different company/question and example rendering require new evidence.

Agent-decided — The first installed-session NVDA operating report failed the existing numerical-presentation requirement despite reading the guide. Strengthen the common pre-save content review under REQ-3, with the observed failure and pending experiment recorded in `evidence/dogfood-numeric-repair.md`. Requirements, acquisition, storage and template scope remain unchanged; this continues the same change and bounded review episode.
