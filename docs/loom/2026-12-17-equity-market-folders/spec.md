# Equity listing-market folders — spec
intent: 2026-12-17-equity-market-folders@48f2bf5
confirmed-behavior: 2026-12-17 @e7707ec
pre-build-review: required — Changes the public on-disk research contract and discovery across company and industry studies.

## Requirements
REQ-1 — Market-qualified new research
  WHEN new stock research is initialized, the research tools shall use investing/assets/stocks/<listing-market>/<local-symbol>/ with lowercase category, market and symbol directory names independent of provider identifiers → Acceptance #1
REQ-2 — Explicit listing and provider identity
  The asset entry shall support separate listing_market, exchange, ticker, currency, tradingview_symbol and yahoo_symbol properties, preserving ticker as text and leaving unverified optional values absent rather than inferred → Acceptance #2
REQ-3 — Existing research continuation
  WHEN research already exists at a legacy location, the research tools shall discover and continue that location with its existing asset_id and without creating or moving a second company study → Acceptance #3
REQ-4 — Identity conflicts
  IF multiple locations claim the same asset identity or the requested destination identifies a different listing THEN the research tools shall reject the ambiguous operation without changing either study and report the conflicting locations for explicit reconciliation → Acceptance #4
REQ-5 — Industry scope independent of listing
  The skills shall retain topic-based industry destinations and select relevant industry studies by business and geographic coverage rather than requiring the company's listing market to match an industry folder → Acceptance #5
REQ-6 — Consistent shipped contract
  The plugin shall ship mutually consistent skills, storage tools, documentation and version records with verification evidence for new paths, legacy continuation and industry-to-company continuation → Acceptance #6
REQ-7 — Self-contained skill guidance
  The US equity, Taiwan equity, industry research and technical analysis skills shall each contain the path and identity rules needed for their own operation without requiring runtime reading of the repository README or an unloaded shared reference → Acceptance #6

## Design decision
- user-decided — Listing market refers to the listed security rather than issuer nationality; US/TW/JP naming examples describe organization, not acquisition support.
- user-decided — No vault migration, deletion, existing identifier replacement, or research report rewrite is authorized.
- user-decided — ETFs and other funds use sibling categories etfs and funds, without a funds/etfs nesting level.
- agent-decided — New company research uses stocks rather than the broader equities label; legacy equities paths remain supported in place. This naming remains pending the visible-behavior confirmation.
- agent-decided — Directory names use lowercase: stocks, etfs, funds, commodities, fx and bonds. Countable category names are plural; fx is an abbreviation and has no plural suffix. Reader-facing English retains ETF/ETFs and FX capitalization; currencies retain USD/TWD notation and verified provider symbols retain their provider spelling.
- agent-decided — In this vault taxonomy funds means non-ETF funds, not all funds; this local boundary avoids duplicate placement without claiming ETF is not a fund. ETF exposure does not change its product directory.
- agent-decided — Non-stock categories are naming guidance only in this change: no empty directories, new save APIs or additional research capabilities are implemented. Do not infer fund domicile from an ETF listing market or apply stock ticker paths to non-listed funds.
- agent-decided — Resolve company locations from marked asset entries / legacy asset metadata and their stored identity, not the directory basename; a market folder must not alter logical identity.
- agent-decided — One shared location resolver serves discovery, publication, recovery and downstream traversal; use the existing bounded secure path access instead of a new registry or provider lookup service.
- agent-decided — Existing legacy-only locations win for continuation; coexisting marked claims for one identity fail rather than silently choosing a preferred copy.
- agent-decided — New locations require verified listing_market and ticker metadata. Missing listing identity blocks initialization, not independent reading of legacy notes. US and Taiwan skills supply eligible listing evidence; no new Japan acquisition workflow is introduced.
- agent-decided — Put executable path rules directly in each affected installed skill. A shared repository reference may document the broader taxonomy for maintainers, but skills must remain operational without loading it at runtime.
- agent-decided — Same-market symbol collisions fail visibly; no speculative exchange subfolder convention is introduced.
- agent-decided — Retain old saved source references and review identities. New source payloads follow the selected company's existing quarter-owned evidence rules.
- agent-decided — Provider codes and exchange labels are optional verified metadata, never calculated by replacing a suffix or assuming a universal namespace.

## Alternatives considered
- MIC-based directories: rejected because readable market grouping is the confirmed user outcome and venue identifiers do not supply permanent security identity.
- Provider-based directories: rejected because Yahoo and TradingView use distinct namespaces and platform-specific labels.
- Bulk migration: rejected because preserving the user's existing vault is a confirmed constraint.
- Documentation-only change: rejected because storage paths are currently hardcoded in the shipped helper and would contradict the skills.
- New path registry and global identifier service: rejected because local marked entries can resolve the selected study without new persistent state.

## Current state evidence
- Forward: obsidian-finance/scripts/research_store.py::_snapshot constructs equities/<asset> for each configured identity.
- Reverse: obsidian-finance/skills/industry-research/SKILL.md::Quarterly cycle with company studies tests published company quarters at the legacy path.
- Error: obsidian-finance/scripts/research_store.py::_asset_metadata requires the asset identity to equal the folder basename, preventing tw/2330 with twse-2330 identity.
- Data: obsidian-finance/skills/us-equity-research/templates/asset-entry.md stores asset_id and a finance-asset-entry record; company identity currently has no explicit listing metadata.
- Boundary: PRINCIPLES.md::Non-negotiables prohibits unapproved vault migration; industry-research/SKILL.md::Establish the study already permits topic-based destinations.

## UI flows
- Request a new supported US company study → the saved entry and quarter reports appear under the US market and local-symbol folder; reported links point there.
- Request a new supported Taiwan-listed company study → the saved entry and reports appear under the Taiwan market and local-symbol folder; its existing logical identifier convention remains intact.
- Request continuation of an existing legacy study → returned links still point to the original location; new quarterly work continues there without a second company directory.
- Request discovery before company research exists → no fabricated saved result is returned; normal initialization requires the listing identity before saving.
- Request a new study with missing listing identity → the agent names the missing listing market or local ticker and obtains eligible evidence or the missing scope before initialization; no destination is guessed.
- Request a write where competing company locations or conflicting listings exist → no study is overwritten; the error identifies the conflicting paths and asks for explicit reconciliation before retrying.
- Request company research in another listing market → it remains separate from the first listing, even when issuer names match.
- Request industry-to-company continuation → the topic's existing study remains in place; published company research is found through its actual location and logical identity.
- Request a company study supported by a global industry study → the global study remains eligible regardless of the company's listing market, subject to existing evidence and cutoff checks.
- Work is in progress → existing agent progress reporting and save-conflict handling remain applicable; there is no new interactive screen or background process.
- Abandon or retry → existing saved research remains in place; retry resolves identity and location again and preserves normal concurrent-edit checks.
- New naming and metadata guidance → users can read market, exchange, ticker, currency and verified provider symbols separately; unknown values are not invented.
- Browse the documented asset categories → stocks, etfs, funds, commodities, fx and bonds are siblings; etfs is not nested under funds, and funds is explicitly defined to exclude ETFs for filing purposes.
- Invoke a shipped research skill in a clean installation → it states its own applicable paths, legacy behavior and supported scope without asking the agent to open a repository README.
- Installation and delivery → version records advance together; the acceptance report distinguishes source tests, installed-plugin state and fresh-session observations.
