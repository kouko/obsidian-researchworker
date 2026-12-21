# Native summary callouts — spec
intent: 2026-12-21-native-summary-callouts@366285f
confirmed-behavior: 2026-12-21 @f469684
pre-build-review: not-required — bounded authoring guidance and example change; no executable interface, data migration or security behavior changes

## Requirements
REQ-1 — Native research summary
  WHEN writing a research note, the research skill shall require a summary callout with a localized conclusion title and a one-line conclusion body, followed outside the callout by the existing two-to-three-sentence paragraph; the bundled example shall match → Acceptance #1
REQ-2 — Callouts and quotations
  The authoring guidance shall default callout names to built-in names without requiring callouts in every note or section, and shall preserve ordinary blockquotes for quotations → Acceptance #2
REQ-3 — Name selection reference
  The existing callout reference shall list all 27 supported names separately with one suggested use each and their shared-style alias relationship, label the suggestions as project conventions, and avoid making near-synonym distinctions mandatory → Acceptance #3
REQ-4 — Shipped consistency
  The Obsidian plugin shall carry consistent patch version metadata and current release documentation, and both repository package test suites shall pass → Acceptance #4

## Design decision
- user-decided — Use summary for the research conclusion and expand the existing reference rather than add another reference file; preserve alias relationships.
- agent-decided — Keep the summary paragraph outside the callout to preserve the existing summary length and avoid turning a one-line conclusion into a large panel.
- agent-decided — Keep near synonyms equivalent where a distinction is artificial (failure/fail); usage suggestions express authoring conventions, not Obsidian functionality or measured agent improvements.
- agent-decided — Keep the research-specific summary obligation in the research skill; the general skill links to the reference without duplicating its 27 rows.
- agent-decided — Do not add a validator, CSS dependency or vault migration; use existing package tests and focused source/example checks.

## Alternatives considered
- Keep the pin blockquote: rejected because it does not meet the native summary request.
- Force every blockquote into a callout: rejected because quotations and highlighted advice serve different purposes.
- Make every synonym a strict category: rejected because aliases share rendering and no evidence establishes improved agent selection from hard distinctions.
- Create another reference: rejected because CALLOUTS.md already owns the syntax and name inventory.

## Current state evidence
- Forward: obsidian/skills/obsidian-research/SKILL.md, Step 5 checkpoint 2 requires a pin blockquote.
- Reverse: obsidian/skills/obsidian-research/SKILL.md links to obsidian-markdown for syntax; obsidian/skills/obsidian-markdown/SKILL.md, Callouts links to CALLOUTS.md.
- Error: obsidian/skills/obsidian-research/references/research-note-example.md, opening pin line renders as an ordinary blockquote rather than a native summary callout.
- Data: obsidian/skills/obsidian-markdown/references/CALLOUTS.md, Supported Callout Types groups 27 names into 13 style families.
- Boundary: PRINCIPLES.md, Non-negotiables preserves existing vault notes and excludes unrelated changes.

## UI flows
- Request a new research note → its conclusion is presented as a native summary callout with a localized conclusion title, one-line body, and the short explanatory paragraph below it.
- Consult the callout reference → each supported name has a suggested use and an explicit shared-style relationship; these are selection suggestions, not hard classification errors.
- Include an ordinary quotation → it may remain a plain blockquote; choosing a callout is not required for every quotation or section.
- Empty/in-progress/error states: N/A — this change edits authoring instructions and static examples, not an interactive command or stateful UI; research failure handling remains outside this change.
- Navigation/retry/irreversible operations: N/A — no new navigation, service operations or edits to existing vault notes are introduced.
