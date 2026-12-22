# Research paths

Load this contract before reading, saving or citing saved research.

## Destination and permissions
Generic research uses the user's designated destination and the skill's existing
permission rules. These finance storage rules apply only to finance research
under `investing/`; they do not relocate generic projects or authorize vault access.
Preserve existing notes and edits. No migration, deletion or replacement is implied.

## Finance taxonomy
Under `investing/assets/`, sibling categories are `stocks`, `etfs`, `funds`,
`commodities`, `fx` and `bonds` (lowercase; plural except the abbreviation fx).
For filing, funds excludes ETFs; ETFs remain funds as financial products.
Non-stock categories are naming guidance only: no new acquisition workflow,
empty folders or save steps. ETF exposure does not determine its category.
Do not infer fund domicile from a listing or assign stock paths to unlisted funds.

## Company studies
New stock studies use `investing/assets/stocks/<listing-market>/<local-symbol>/`,
with lowercase directory components, for example `us/nvda` or `tw/2330`.
Listing market means the security's market, not issuer nationality. Japan naming
is not acquisition support. Verify listing_market and ticker before creating a folder;
missing identity blocks creation, not independent reading of legacy notes.
Store ticker as text. Exchange, currency, tradingview_symbol and yahoo_symbol
are separate optional verified metadata; omit unknown values and never derive
provider symbols by replacing suffixes or assuming shared namespaces.

To locate a company, check the listing-market path first and
then the legacy `investing/assets/equities/<asset-id>/` folders, both before
creating a folder. Folder basename is not identity: confirm the company name
and ticker written in the folder's notes. Take the listing market from the folder
path or, when the path does not show it, from the notes' text. Use the folder found
for saving, reading and quarter links, including quarters saved earlier in its
`cycles/<YYYYQq>/`.
Continue a legacy study in place, keeping its folder name and existing files.
If two folders claim the same company, or a folder's notes name a different
company or listing, stop writing and report the conflicting paths for explicit
reconciliation. Do not choose or create a duplicate silently.

## Industry and cross-research references
Industry studies remain topic-global at their existing or designated destinations.
Select them by business and geographic coverage and eligible evidence/cutoff,
independently of the company's listing market. Locate company results with
the company lookup above rather than constructing a fixed company path. Read the
issuer's saved fiscal-quarter research to assess completion; preserve original
source versions, publication times and cutoff rules.

## Topic research notes
Finance-related user-triggered event and topic studies live under
`investing/research/` as a flat single note `<YYYYMMDD>-<topic>`, where
`YYYYMMDD` is the event date. A finance-related event or topic study requested
through the general research skills is saved here with this naming rather than
those skills' default `research/` folder. Keep large originals in an optional
same-level `data/` subfolder beside that topic's notes. A topic grows into a
topic folder named for the topic, without the date prefix, only when it has
three or more notes. Quarterly company and industry studies keep their
existing structures; nothing existing is migrated.

## Packaging and maintenance
Canonical authoring source: `obsidian-finance/references/research-paths.md` in the
repository. Copy it byte-for-byte to `obsidian/references/research-paths.md` when
editing. Each plugin loads its own packaged copy and requires no sibling install.
Repository contract tests verify copy parity and runtime reference targets.
