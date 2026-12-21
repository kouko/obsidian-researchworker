# us-equity-research

## Quick start

Start or continue quarterly research on a U.S.-listed company in your Obsidian vault.

Example request: "Research NVDA 2026Q1 in this vault, with a cutoff of 2025-06-11."

The skill reads the previous quarter's notes, finds what is missing, and saves
one readable note per topic plus an overview. The overview compares earlier
forecasts with published results. Work stays partial when a conclusion waits for
evidence, and the overview says what is needed.

The quarter's folder holds only research notes, the company's official
documents they cite and useful data files. [Research notes](../../references/research-notes.md)
describes the filenames, note form and update rules.

SEC downloads need Python 3.11 or later and, on first use, a contact name and
email; see the [acquisition guide](references/sec-acquisition.md).

The skill also writes a one-off investment memo on request.

[Skill instructions](SKILL.md)
