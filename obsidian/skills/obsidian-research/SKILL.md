---
name: obsidian-research
description: Write one Obsidian research note with checked claims, citations, and a TOC. Use for "research X into a note", 「研究一下 X 寫成筆記」, or 「X を調べてノートにまとめて」, including a detailed report based on supplied local sources. Inside a vault, use for standalone web research even without the word note. Resolve the requested vault before saving to its research/ folder. Use obsidian-research-project for saved work across rounds, and obsidian-knowledge for requests to look up existing notes. Chat-only answers, quick facts, debugging, and reports not meant for the vault use their usual paths.
---

Before reading, saving or citing research, load and follow the packaged
[research-paths](../../references/research-paths.md) contract.


# Obsidian Research

Research a topic the user names and save one note a person can read end to end: conclusion first, a table of contents, chapters shaped by the topic, cited and checked claims, and next actions.

**Self-contained**: uses the host's own tools (`WebSearch`, `WebFetch`, subagents) and skills in this plugin; optional video research can also use the `yt-dlp` CLI. Never invoke a skill from another plugin — this skill must work when only `obsidian` is installed.

Frameworks are used at four layers; [references/frameworks.md](references/frameworks.md) lists them:

| Layer | Job | When |
|---|---|---|
| 0 Triage | Pick the note's structure from the question type | Step 1 |
| 1 Skeleton | A step sequence that orders the chapters — a suggestion, not a template | Step 1, Step 5 |
| 2 In-chapter tools | Matrices and checklists that break down one chapter's issue | Step 5 |
| 3 Principles and checks | Rules that hold throughout, plus checks run on the whole note | Steps 2, 4, 5, 6 |

## Pre-flight

Requests to start a saved project for ongoing rounds or to update an existing
project belong to `obsidian-research-project`. A detailed one-off comparison
or deep investigation still belongs here.

1. **Vault root**: resolve the location named by the user before using the current directory. For a vault described as under the current directory, check its immediate children for a directory containing `.obsidian/`. Without a user-specified location, walk up from the current directory to find the nearest directory containing `.obsidian/`. Verify the selected vault itself contains `.obsidian/` before creating files. If the requested location is unclear, invalid, or matches multiple vaults, ask for the vault path.
2. **Web tools**: when web research is in scope, check that the host's web search tool (`WebSearch` in Claude Code) is in this session's tool list. For an explicitly local-only request, use only the supplied local material.
   - Missing and the user gave material → continue with that material only; say so in the chat reply and in the note's limitations.
   - Missing and no material → stop: "obsidian-research needs the WebSearch tool, which this session does not have (e.g. a Cowork sandbox). Run it from Claude Code CLI, or give me the sources to work from."
3. Create `research/` under the verified vault root. Use that same root for the final save.

## Step 1 — Scope and structure

1. Restate the core question and what is out of scope in one or two lines. Ask the user only when the topic has two readings that would produce different notes; otherwise pick the plain reading and state it.
2. **Triage (layer 0)**: match the question type in the frameworks reference's question-type table. If a skeleton fits, use it to order the chapters; if none fits, order chapters by the topic's own dimensions — the aspects a reader would ask about (e.g. for a hobby or product topic: what it is → how people use it → costs → problems → where it is heading).
3. **Source languages**:

| Topic | Languages searched | Primary |
|---|---|---|
| Default (no language leaning) | English + Japanese | — (both searched in full) |
| Leans to one language — culture, history, or a specific country's market, law, society, or companies | English + Japanese + that language | That language: most queries and most cited sources in it |
| User names languages | English + Japanese + the named ones | As the user says |

English or Japanese is dropped only when the user explicitly excludes it.

Examples: 台灣半導體補助政策 → 繁中 primary + EN + JA. 江戸時代の貨幣制度 → JA primary + EN. US 401(k) rules → EN primary + JA.

## Step 2 — Expand into angles

1. Split the question into 3–6 distinct research angles — each angle is one sub-question researched on its own — written freely for this topic.
2. **Gap check (on by default)**: walk the frameworks reference's blind-spot list and the tools named for this question type in its question-type table. Add an angle only for a cell that is relevant and uncovered. Finding no gap is a valid result — do not pad.
3. Tell the user, one line each: the angles, the skeleton (or "by topic dimensions"), the languages. Then continue without waiting; the user may interrupt to change them.

## Step 3 — Research each angle

- **User material** (URLs, files, a report produced by another tool): read it first. The URLs it cites join the source pool; only sources the note actually cites get a number.
- **Web search** runs by default, even when the user gave material. The user can narrow it ("only verify key claims", "fill gaps only") or turn it off ("use only my material") — follow their scope. An angle the material already covers well needs no new search; Step 4 still runs.
- **Video sources**: read a user-provided video as material first. When relevant, search YouTube for demonstrations, interviews, firsthand experience, or differing perspectives (for example, financial or current-events commentary). Video search is optional, not a replacement for web search; skip it when other sources already answer the question. Follow the user's source and search limits.
- **Dispatch one subagent per angle, all in the same message.** Each gets: the question, its angle, the languages (primary first), and these instructions — write queries natively in each language (not translations of the English query); read 2–4 pages with `WebFetch` (or this plugin's `defuddle` skill when its CLI is installed); return each claim with a supporting quote, fact/opinion tag, how the source got the figure (measured by the author / reported from elsewhere / the vendor's own claim / estimate or model output / not stated), and the source's title, URL, publisher, language, and date; do not dispatch further subagents. If subagents are unavailable, follow the same instructions yourself, one angle after another, and say so in the method section.
- If a required language yields no usable source, record it for the limitations section instead of dropping it silently.
- Stop searching an angle when new sources stop changing its conclusions.

**Merge**: remove duplicate URLs. Sources from the same origin — a syndicated press release, several articles quoting one report, several works by the same author or organization — count as one source when judging independence (Step 4); each still gets its own source-list entry.

### Using YouTube as a source

When useful and available, `yt-dlp` can search and retrieve metadata and captions without downloading video. If missing, installation is optional: `brew install yt-dlp` or see the [yt-dlp installation instructions](https://github.com/yt-dlp/yt-dlp#installation).

```bash
yt-dlp --ignore-config --flat-playlist --no-download --print '%(title)s | %(url)s' 'ytsearch5:<keywords>'
yt-dlp --ignore-config --skip-download --no-playlist --dump-single-json '<youtube-url>'
yt-dlp --ignore-config --list-subs '<youtube-url>'
yt-dlp --ignore-config --skip-download --write-subs --write-auto-subs --sub-langs '<language-code>' '<youtube-url>'
```

For a selected video, use available original-audio information and caption tracks to prefer original-language human captions, then original-language automatic captions. Do not infer original language from the title, a default track, or caption availability alone; if it is unclear, say so. Label the language and whether captions are automatic or translated. Alternatively, the plugin's `defuddle` skill extracts a readable Markdown transcript; verify its actual language and transcript content, as its language option is a preference. If tools, metadata, or captions are unavailable, note the limitation and continue with other available sources; never treat a video description as its transcript.

Record the video URL, creator, publication date, and relevant timestamps when available. Views, likes, ratings, and channel subscriber counts are optional, time-sensitive context, not proof of credibility; mark unavailable values as unknown. Distinguish commentary from fact, check important factual claims against independent or original sources, and apply the same source-packet and citation checks as for other sources. Watch the relevant segment when the claim depends on visuals rather than captions.

## Step 4 — Verify key claims

1. Pick the claims the conclusion depends on (usually 8–10).
2. For each **fact** claim, dispatch a fresh subagent (all in one message; one subagent may take 2–3 related claims) whose job is to refute it: search for counter-evidence, find the original source, check whether it is outdated. It returns stands / refuted / uncertain with evidence and a URL. For each **opinion** claim, only confirm the cited source actually says it. If subagents are unavailable, run each refutation check yourself, one claim after another, and say so in the method section.
3. Assign confidence:
   - **High** — at least two independent sources and it survived the refutation check.
   - **Medium** — one good source, or the check was inconclusive.
   - **Low** — weak or single secondary source.
   - A source whose publisher or funder benefits from the result, or whose sample is non-random or undisclosed, caps the claim at **Medium** unless an independent source agrees. A figure that is an estimate, model output, or of unstated method cannot raise a claim above **Low** on its own.
   - "Only X", "X does not exist", "X was removed" need a source that says so; not having checked is not evidence of absence.
   - **Refuted / outdated** — moves to the disagreements section; never silently dropped.
4. Write every subagent's full report from Steps 3 and 4 into one scratch file outside the vault — the **source packet** Step 6 checks against. A packet of summaries or source lists alone makes tier 1 useless; it must carry the supporting quotes.

## Step 5 — Write the note

Write in the **user's conversation language**, whatever the source languages were. A quote may stay in its original language, but its translation into the note's language always follows it. Match the style of the vault's recent research notes: open the two or three newest files in `research/` and follow their heading style and tone (if `research/` is empty, use plain numbered headings); write plainly, define terms on first use. Keep the written register of an analytical report in the note's language: plain means clear and precise, not conversational. No spoken turns of phrase, and no "we" for the research process (✗ 「這家公司到底賺多少，沒人說得準」「價格跌掉一半」「我們沒找到」 → ✓ 「該公司的獲利沒有公開數字」「價格下跌一半」「本次研究未找到」). For the sentences in paragraphs, follow the sentence-clarity rules in the `obsidian-markdown` skill.

**Reading order differs from research order**: the conclusion and TOC come first; the chapters after them follow the skeleton from Step 1 (or the topic's dimensions). Drop skeleton steps that have nothing to say — never write an empty chapter. Inside a chapter, use a layer-2 tool when it makes the material clearer (options × criteria → a comparison table; causes → a fishbone-style breakdown).

**Shape pass (before writing each chapter)**: classify the chapter's information shape and pick its presentation — table, list, prose, or diagram. [references/tables.md](references/tables.md) holds the table types, quality rules, and density defaults.

- **Tables are mandatory** for five shapes when they hold 3+ items sharing 2+ attributes: claim checks (claim | verdict | confidence | basis), comparisons of options or subjects, number comparisons, disagreements, and next actions. Below that size, a list or a sentence is enough. The claim-check table covers **every** claim checked in Step 4 — refuted and outdated claims included, marked in the verdict column — so its row count equals the checked-claims count stated in the method section; past roughly 12 rows, group by verdict or split the table instead of excerpting.
- **Lists are the third form**, not a fallback: key–value material (method, limitations, design parameters, convention lists) goes in a bulleted list — never forced into a two-column table, never compressed into a semicolon prose wall.
- **Prose** carries causal reasoning, narrative, and nuance. The table gives the verdict and the structure; the prose gives the qualifiers and the reasons. Restating the conclusion is allowed; restating the table's details is not.
- **No placeholders**: a finished note never keeps "not stated / to be filled" cells. Fill the value or drop the column. Cell vocabulary is fixed: "not verified" means checked and not found, "not applicable" means the attribute does not apply, "—" means no corresponding value. Do not mix them.
- **Symbols and confidence**: define ◎○△× (or any graded symbol) once for the whole note; each item's confidence appears in exactly one place.
- **Citations in tables**: every table declares its basis. An evidence table states its source(s) — one source backing the whole table in the line above it once, multiple sources cited per row. A synthesis table (the author's own grouping or judgment) is labelled as such ("author's synthesis" in the note's language) with the chapters or source range it rests on, and needs no per-row citations; never pad it with unrelated citations to look sourced. A table with neither declaration fails the Step 6 readability check.
- **Limitations stay visible**: limitations are part of how the conclusion is read, so never fold them away. Method details and the source list may sit in foldable callouts.
- Line growth from tables is a structural cost (one row per line), not content growth. Never return to prose to save lines; judge by scanning speed.

The note must pass these checkpoints (layer 3 — they play the role a reporting checklist plays in science writing):

1. **Frontmatter**: follow the vault's frontmatter convention when its CLAUDE.md defines one; otherwise use `title`, `type: research`, `date`, `tags`, `status: completed`. Always add `source_count: <n>` and `source_languages: [en, ja, …]`. `related_notes` only for notes confirmed to exist in the vault.
2. **Conclusion first**: a native `> [!summary]` callout with a conclusion title in the note's language and a one-line bottom-line body. After a blank line, write one paragraph of 2–3 sentences outside the callout. Anything longer belongs in a chapter.
3. **Table of contents** right after the summary: one line per `##` section except the TOC itself, written as `[[#<exact heading text>|<label>]]`. After writing, check that every link target matches a heading character for character.
4. **Chapters follow the skeleton or the topic's dimensions**, each written after its shape pass. When table rows were produced under different conditions (hardware, version, configuration, measurement method), state them in the column headers or the line directly above the table. An opening verdict summary, when present, covers every chapter's verdict; a partial summary is dropped instead.
5. **Citations**: every non-obvious claim cites a numbered source `[n]`, including claims inside table cells; key claims show their confidence once.
6. **Disagreements and open questions**: a table (issue | positions | what evidence would settle it | basis) when 3+ items; where sources disagree, which claims were refuted or outdated, and what remains unresolved (omit only if none).
7. **Method and limitations**: the angles, the skeleton used, how many claims were checked and refuted, the Step 6 counts copied from its table (never claim a check that has no table), languages searched and any that yielded nothing, source bias, time sensitivity. Method details may fold into a callout; limitations stay unfolded. Describe what was done without the names this skill gives its own parts (subagent, gap check, layer, step numbers), in the same report register as the rest of the note.
8. **Next actions**: a table (action | priority | trigger | how to verify) when 3+ actions, most important first. When the note recommends something, add the key assumptions it rests on and one line saying the most likely reason it would turn out wrong — as a list under the table, not extra columns.
9. **Source list**: a numbered list matching the `[n]` citations — `1. Title — publisher — URL — language — accessed YYYY-MM-DD`, one URL per entry (a mirror may follow as `; mirror: URL`). It may sit in a foldable callout.

Use `obsidian-markdown` for Obsidian syntax (callouts, wikilinks). Link other vault notes only if they exist.

[references/research-note-example.md](references/research-note-example.md) shows the exact form of the frontmatter, TOC, a claim with confidence, claim-check and comparison tables, the method section, and source entries. It is not a structure to copy.

Save to `<vault-root>/research/YYYY-MM-DD <title>.md`. In the filename, replace `/` and `:` with full-width `／` and `：`. If that file exists, append ` (2)`, ` (3)`, … — never overwrite.

## Step 6 — Check citations and readability (required)

Dispatch one fresh subagent (a cheaper model when the host lets you choose) with the note path and the source packet path. It must:

1. List every checkable item in the note: each number, date, percentage, rank, attribution ("X showed…"), causal claim, "only / does not exist" claim, and quote, with its line and `[n]`.
2. Tier 1, text only: find the supporting passage in the packet under the same URL as the item's `[n]`. For a causal claim, the passage must state the cause, not only the dates. The note must also keep the source's qualifiers ("more than", "about", under which settings) and describe how the figure was obtained as the packet records it (measured, reported, vendor claim, estimate, not stated).
3. Tier 2, only for items that fail tier 1: open the cited URL and check there.
4. Return a table — item, line, `[n]`, verdict, fix — with counts: items checked, passed, failed.
5. **Readability check**, reported in the same table: structured material (3+ items sharing attributes) left in prose or semicolon walls; sentence-length table cells; tables over 5 columns; prose restating table details; placeholder cells ("not stated", "to be filled"); a claim-check table whose row count differs from the method section's checked-claims count; a table with no basis declaration (neither evidence citations nor a synthesis label); graded symbols used without the note-wide legend; confidence stated twice for one item; limitations folded away. Fix each or record why it stays.

Apply every fix to the saved note (correct, re-cite, or remove), keep the source list and `source_count` in step, run tier 1 again on the items you changed, then fill checkpoint 7's counts from the table. If subagents are unavailable, run tiers 1–2 yourself and write "self-checked" in the method section.

## Step 7 — Report

- Reply in chat with: the file path, the one-line conclusion, source counts per language, claims checked / refuted, citation-check counts, and anything skipped (a language with no results, web search unavailable, subagents unavailable).

## Related skills

- After saving, the user may ask for a diagram (`obsidian-mermaid-visualizer`) or a canvas (`obsidian-canvas`); do not add those unasked.
