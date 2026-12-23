# us-equity-research

## Quick start

Start or continue quarterly research on a U.S.-listed company in your Obsidian vault.

Example request: "Research NVDA 2026Q1 in this vault, with a cutoff of 2025-06-11."

The skill reads the previous quarter's research, finds what is missing, and saves
one readable note for the quarter, such as `2026Q1 NVDA NVIDIA.md`. A full note
opens by answering whether the stock is worth investing in at the cutoff price, with
a conclusion and confidence level for the short, medium and long term. It also
compares earlier forecasts with published results. Missing data lowers that
confidence and is listed under the open items. The note withholds these conclusions
and stays partial if no share price, or no usable official financial statement, can
be found.

The note sits directly in the company folder. The company's official documents it
cites and useful data files go in `data/<YYYYQq>/` there. Quarters saved earlier as
several notes stay as they are and can still be continued.
[Research notes](../../references/research-notes.md)
describes the filenames, note form and update rules.

SEC downloads need Python 3.11 or later and, on first use, a contact name and
email; see the [acquisition guide](references/sec-acquisition.md).

The skill also writes a one-off investment memo on request.

[Skill instructions](SKILL.md)
