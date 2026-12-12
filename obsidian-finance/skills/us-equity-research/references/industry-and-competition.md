# Industry and competition

Apply the shared evidence and time rules in [research-method.md](research-method.md).

## Minimum output

Define the relevant market and the company's exposure. Show an aligned comparison with independent demand indicators or peers when available, with dates and denominators. Include a rival explanation for the company's change. If comparison evidence is absent, describe the exact market or peer input needed and withhold claims of share gain or competitive advantage.

## Research questions

What changed in the conditions shared by competitors? Which changes come from
the company itself, and what evidence bears on the persistence of its position?

## Evidence

Read eligible issuer business and risk disclosures, comparable peer filings,
and applicable dated industry or regulatory evidence. Identify market scope,
geography, periods and the original definitions used by every source.

## Analysis

Separate common demand, cycle, regulation, substitutes and distribution shifts
from issuer-specific share, pricing or execution changes. Select peers based on
revenue mix, geography and business model. Note differences in scale,
accounting or business exposure before comparing growth, margins or market
share. Use ranges or qualitative comparisons where reliable denominators or
comparables are missing.

Test claims about competitive durability against peer outcomes, customer
behavior or documented barriers to entry. Compare against operating and
financial findings when the same driver is implicated. Keep issuer estimates
distinct from independent corroboration.

## Completion

Explain the peer set and comparison limits, the best evidence for and against
the claimed position, and implications for the assumptions used downstream.
Keep required conclusions pending when comparability or corroboration is
insufficient. When the study runs under industry-research automatic expansion,
name the in-industry and direct supply-chain companies found.

## Adopt quarterly market evidence

When the user designates a saved quarterly industry or market study,
use [industry-research](../../industry-research/SKILL.md) to retrieve the exact
claim and eligible source versions at the issuer assessment cutoff. Pass the
selected vault to the market helper's `cite` command. Use its returned claim
and source versions as the citation evidence. The returned overview link
opens the current note for navigation. Use the study's
established location when the user selects a custom destination or an older
study. Preserve `claim_version` when returned, since a quarter note can
change in place. Record the issuer fiscal quarter and market observation
quarter separately. Retain
the issuer `cutoff`, the market review's `snapshot_cutoff`, the
`retrospective` flag, and each source's `published_at`. When
`retrospective` is true, describe the claim as a reconstruction from a
market review with a later cutoff based on originals eligible at the issuer
cutoff. Preserve the original sources and versions as evidence dependencies
in the issuer workflow, registered with `issuer` set to the researched issuer
as for any peer source. When an industry quarter was published before the
issuer cutoff, cite its claims this way and state where the company is
consistent with or diverges from the industry. List the adopted claims in one
ordinary quarter note without `finance_role` (for example `market-claims.md`)
with each claim ID, the issuer cutoff, `snapshot_cutoff` and `retrospective`.
Point `candidate_notes` at that note, because role notes such as this
industry and competition note cannot be candidate notes.
If lookup finds no eligible claim, continue with
independently eligible issuer evidence and report the market evidence gap.
If a pending update blocks citation, report it and preserve the vault
during the read-only lookup.
