# Research paths

Load this contract before reading, saving or citing saved research.

## Destination and permissions
Generic research uses the user's designated destination and the skill's existing
permission rules. These finance storage rules apply only to the managed subtree
under `investing/`; they do not relocate generic projects or authorize vault access.
Preserve existing notes and edits. No migration, deletion or replacement is implied.

## Finance taxonomy
Under `investing/assets/`, sibling categories are `stocks`, `etfs`, `funds`,
`commodities`, `fx` and `bonds` (lowercase; plural except the abbreviation fx).
For filing, funds excludes ETFs; ETFs remain funds as financial products.
Non-stock categories are naming guidance only: no new acquisition workflow,
empty folders or save APIs. ETF exposure does not determine its category.
Do not infer fund domicile from a listing or assign stock paths to unlisted funds.

## Company studies
New stock studies use `investing/assets/stocks/<listing-market>/<local-symbol>/`,
with lowercase directory components, for example `us/nvda` or `tw/2330`.
Listing market means the security's market, not issuer nationality. Japan naming
is not acquisition support. Verify listing_market and ticker before initialization;
missing identity blocks creation, not independent reading of legacy notes.
Store ticker as text. Exchange, currency, tradingview_symbol and yahoo_symbol
are separate optional verified metadata; omit unknown values and never derive
provider symbols by replacing suffixes or assuming shared namespaces.

Use `research_store.resolve_asset_path(root, asset, listing=None)` from the finance
plugin to locate a company by its stored logical asset identity. Use the returned
location for publication, discovery and quarter links, including `cycles/<YYYYQq>/`.
Continue legacy `investing/assets/equities/<asset-id>/` studies in place with their
existing asset_id and evidence references. Folder basename is not identity.
Competing identity claims or conflicting listings stop writes and report paths for
explicit reconciliation; do not choose or create a duplicate silently.

## Industry and cross-research references
Industry studies remain topic-global at their existing or designated destinations.
Select them by business and geographic coverage and eligible evidence/cutoff,
independently of the company's listing market. Resolve company results through
the company resolver rather than constructing a fixed company path. Read the
published issuer fiscal-quarter review to assess completion; preserve original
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
