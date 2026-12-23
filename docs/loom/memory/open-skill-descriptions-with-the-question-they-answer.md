---
name: open-skill-descriptions-with-the-question-they-answer
description: When a skill description decides which skill gets a question, put the question it answers within the first 105 characters and check the choice blind, on more than one model, at full and shortened length — text tests cannot show it.
type: practice
sources:
  - resource: "docs/loom/intent/2026-12-23-give-single-rating-only-when-asked.md"
  - resource: "obsidian-finance/tests/test_router.py"
  - resource: "docs/migration.md"
---

# Open skill descriptions with the question they answer

**Trigger**: any change to a skill `description` that decides which of several skills answers a question.

**Correct path**: state the question the skill answers in its opening words, then its other uses. When one skill gives a question to another, say so in both descriptions. Then give a model only the skill names and descriptions, ask each question in a fresh session, and repeat it several times. Do this on a smaller and a larger model, in the languages users write in, with full descriptions and with descriptions cut to about 105 characters. Include the requests that must stay with the skill being narrowed, and compare with the counts before the change.

**Why**: hosts can list only the beginning of a description, so a rule at the end is never seen. In the 3.2.1 change (2026-12-23), limiting `investing-team` in its own description passed every text test, yet one explicit Chinese rating request fell from 7 of 8 correct choices to 0 of 8 on Sonnet, while Opus stayed correct. 「NVDA 該買還是該賣？」 was wrong 8 of 8 times with shortened descriptions until the question moved to the front of the U.S. research description.

**Limits**: a blind choice from names and descriptions is not a real host session, and repeated runs give a rate, not a guarantee.
