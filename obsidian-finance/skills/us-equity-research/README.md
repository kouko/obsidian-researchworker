# us-equity-research

## Quick start

Start or continue quarterly research on a U.S.-listed company in your Obsidian vault.

Example request: "Research NVDA 2026Q1 in this vault, with a cutoff of 2025-06-11."

The skill reads the previous quarter's research, finds what is missing, and saves
one readable note for the quarter, such as `2026Q1 NVDA NVIDIA.md`. The note opens
with the conclusion and compares earlier forecasts with published results. Work
stays partial when a conclusion waits for evidence, and the open items after the
conclusion say what is needed.

The note sits directly in the company folder. The company's official documents it
cites and useful data files go in `data/<YYYYQq>/` there. Quarters saved earlier as
several notes stay as they are and can still be continued.
[Research notes](../../references/research-notes.md)
describes the filenames, note form and update rules.

SEC downloads need Python 3.11 or later and, on first use, a contact name and
email; see the [acquisition guide](references/sec-acquisition.md).

The skill also writes a one-off investment memo on request.

[Skill instructions](SKILL.md)
