# SEC acquisition provenance

`skills/us-equity-research/scripts/sec_client.py` is a narrow adaptation of
`investing-toolkit/skills/data-markets/scripts/sec_edgar_client.py` from
[kouko/monkey-skills](https://github.com/kouko/monkey-skills), inspected at
commit `c66424d387584c8ddb8c9dd109d15bfbd08b6802` (2026-11-15).
The source is copyright (c) 2026 kouko, distributed under the MIT License;
the required notice is retained in this package's `LICENSE`.

The extracted behavior covers SEC ticker resolution, submissions archives,
parallel-column padding, companyfacts, retrieval provenance, throttling and
bounded retries. This adaptation uses Python's standard library instead of
requests, and has no runtime imports, caches or subprocess dependency on the
original project. It requires a supplied operator identity, rejects redirects
and unsafe or wrong-issuer archive names, retains per-source failures and raw
JSON evidence, and validates issuer identity before exposing analytical inputs.
No narrative parsing, accounting reconstruction or original CLI was extracted.

Every acquired JSON response retains its SHA-256 hash of the received bytes,
UTC retrieval timestamp, URL, parsed payload and original `raw_bytes`. Callers
can save those bytes verbatim and verify the hash; they must omit the bytes
field when serializing the source manifest as JSON. Parsed payloads preserve
JSON values, not original whitespace. Payloads are unfiltered latest-endpoint evidence;
downstream cutoff filtering must not treat them as historical snapshots.

The focused tests exercise enduring issuer, archive, alignment, error and
independent-import behavior using synthetic public-response shapes. They do
not execute the original source or claim live SEC or host installation checks.

## Moved investing-toolkit content

`obsidian-finance/docs/`, the skills landed in commit `c0cf727` and
`obsidian-finance/agents/data-fetcher.md` were copied verbatim from
[kouko/monkey-skills](https://github.com/kouko/monkey-skills) at commit
`02b7581440f89d0ea91d0b6d83ec45d5811918a2`: investing-toolkit v2.41.0 (skills
and docs) and domain-teams v5.11.2 (skills/investing-team). The source is
copyright (c) 2026 kouko, distributed under the MIT License; the required
notice is retained in this package's `LICENSE`.

That commit is the origin of the moved content, not a byte-identity guarantee
for the final package: later tasks in the same change merge overlapping skills
and rewrite cross-skill references in some of these files. Historical citations
to monkey-skills repository records stay verbatim, and already-dead links are
not repaired.
