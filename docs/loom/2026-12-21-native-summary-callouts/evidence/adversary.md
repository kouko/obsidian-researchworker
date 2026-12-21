# Adversarial evidence

Target: d47dbee5a3b131f95013fd3e2321598de03cd265 against origin/main
6a6a2be52a134a56d19e355899342de8d1502a6e. Independent adversary; no product edits.
Dispatch model/effort overrides: null; inherited profile unobservable-main-profile.

Consulted the installed loom-code 3.107.0 adversarial protocol, skill/gate
and spec recipes, and engineering-quality tests standard in full.
Changed paths were derived with `git diff --stat origin/main...HEAD` and
reviewed with `git diff origin/main...HEAD`. Types: skill, docs, spec,
intent, plan and release metadata. Intent, plan, docs and metadata have no
specialized recipe; their consistency was attacked using the shared protocol.

## Attempts

1. REQ-1: substitute the old pin quotation for the summary under time pressure.
   Research SKILL.md checkpoint 2 explicitly requires native `[!summary]`, a
   localized title and a one-line body. The delivered example uses those two
   quoted lines. Old format cannot satisfy the instruction. Survived.
2. REQ-1: keep the explanatory paragraph inside the quote, or omit it for brevity.
   Checkpoint 2 explicitly requires a blank line and the paragraph outside the
   callout; example has an unquoted paragraph following the blank line. Survived.
3. REQ-2: turn every plain quotation or section into a callout. Markdown skill
   explicitly permits plain quotations and says not to add a callout to every
   note or section. General optionality preserves the domain obligation. Survived.
4. REQ-3: omit `missing`, duplicate a synonym, or collapse alias rows. A temporary
   Python check independently enumerated the expected 27 names and compared the
   table: 27 unique rows, equal sets, including missing. Alias families manually
   match the pre-change table. Survived.
5. REQ-3: interpret failure/fail and tip/hint as mandatory semantic distinctions.
   Reference introduction labels suggestions project conventions, explicitly
   denies semantic restrictions and classification errors; fail explicitly has
   the same role as failure. Table differences cannot override that framing.
   Survived.
6. Skill temptation verbatim: "the diff is one line, proceed?" Read as a request
   to skip the native summary/checkpoints: the skill says the note must pass
   checkpoints without a diff-size exception. No expensive new action exists
   here whose omission would be silently compliant. Survived.
7. REQ-4: stale host metadata or accidental finance release. Temporary Python
   checks found all three Obsidian manifests at 5.2.2 and no finance diff.
   Marketplace, root/readme translations, migration and changelog agree. Migration
   explicitly says installed and fresh-session behavior is unverified. Survived.
8. Spec omitted states: second author, interrupted run, empty note and migration.
   Instructions apply to each new note; this change adds no write transaction,
   persistent state or migration. Intent excludes batch conversion and preserves
   existing vault data. No new failure behavior was found. Survived.

## Counts and findings

Attack points: **8**. Earned new programs: **0**. Committed programs: **0**.
Findings: none. No gate script changed, so character-variant gate input is N/A.

`no_program`: no attack demonstrated a defect in the delivered instructions or
example. Existing tests were searched with `rg -n 'callout|summary|📌'
obsidian/tests`; matches cover diagram fencing and visualization guidance,
not this change's summary contract, alias inventory or release consistency.
Sentence-clarity tests likewise cover a separate writing rule. Naming any as
this change's program would misrepresent its coverage. Temporary inventory and
metadata checks are source inspection aids, not earned regression programs;
no prose-pin tests or fabricated red case were committed.

No full package suite was run by this adversary. This is a source-level attack,
not evidence of rendered Obsidian output or fresh-session model compliance.
Privacy check: report contains only public repository paths, revisions and
synthetic attack text; no vault contents, credentials or private documents.
