---
name: open-skill-descriptions-with-the-question-they-answer
description: When a skill description decides which skill gets a question, put the question it answers and any limit on what it offers at the beginning (often about 105 characters is all that shows), then try it in real sessions crowded with other plugins — text tests and blind choices can both miss a wrong choice.
type: practice
sources:
  - resource: "docs/loom/intent/2026-12-23-give-single-rating-only-when-asked.md"
  - resource: "docs/loom/2026-12-23-give-single-rating-only-when-asked/evidence/acceptance-test-evidence.md"
  - resource: "obsidian-finance/tests/test_router.py"
  - resource: "docs/migration.md"
---

# Open skill descriptions with the question they answer

**Trigger**: any change to a skill `description` that decides which of several skills answers a question.

**Correct path**: state the question the skill answers in its opening words, together with any limit on it, then its other uses. An offer whose limit comes after the beginning (often about 105 characters) reads as unlimited. When one skill gives a question to another, say so in both descriptions, and give the skill's body an exit for a misrouted question, since descriptions alone cannot guarantee the choice. Then try it in two ways, asking each question in a fresh session and repeating it about ten times:

- Real sessions with many other plugins loaded, stopped at the first skill call. This decides. Put the old and new wording in the same batch, in turns, and repeat in several working folders with neutral names, because the folder path is part of what the model sees and can change the counts.
- Blind choices, where a model sees only skill names and descriptions, in full and cut to about 105 characters. This is quicker and useful while drafting, but does not replace the real sessions.

Use a smaller and a larger model and the languages users write in. Include the requests that must stay with the skill being narrowed.

**Why**: hosts can list only the beginning of a description, so a rule at the end is never seen. In the 3.2.1 change (2026-12-23), one wording of `investing-team` opened with "Give a single Buy/Hold/Sell rating … on any stock" and put the limit later. It passed every text test and most blind choices, including this question, but in crowded real sessions "Should I buy or sell TSMC (2330.TW)?" went to `investing-team` in 10 of 10 tries, against 3 of 10 before the change. Repeats of that wording ranged from no misses to all misses, depending on the working folder and the time. With the limit in the opening words there were none in 113 tries in nine folders, but 35 in 135 in a tenth; about twenty minutes later there were none in 53 in that folder, and the older wordings passed there too. So compare wordings only within one batch, and do not read a later clean run as a fix.

**Limits**: repeated runs give a rate, not a guarantee, and a test set of plugins is not the user's own.
