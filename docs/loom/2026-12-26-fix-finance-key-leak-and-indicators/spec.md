# Fix the finance key leak and technical indicators — spec
intent: 2026-12-26-fix-finance-key-leak-and-indicators@d968950
confirmed-behavior: 2026-12-26 @8e13cf8
pre-build-review: required — the change affects credential privacy and the published indicator output contract

## Requirements

REQ-1 — Japanese filing errors never carry the API key
  IF a request to the Japanese filing source fails for any connection or server reason, THEN the finance plugin shall report the failed operation and its cause (HTTP status or connection-error type) without the API key, in raw or URL-encoded form, in any message, output data or saved file → Acceptance #1

REQ-2 — MACD, RSI and ATR follow the standard definitions
  WHEN enough usable prices are supplied, the technical analysis skill shall report MACD(12,26,9), RSI(14) and ATR(14) values that match independently computed reference values for the standard definitions → Acceptance #2

REQ-3 — Unusable recent data makes an indicator unavailable
  IF the most recent consecutive usable bars are fewer than an indicator needs, because of a gap, an invalid number or a short history, THEN the technical analysis skill shall report that indicator as null, its signal as `n/a` and a warning naming the reason, and shall print valid JSON for every readable input → Acceptance #3

REQ-4 — Other behavior is preserved
  The finance plugin shall keep Bollinger Band and moving-average values unchanged for complete data, keep the existing behavior of its other skills, pass the complete package tests, and record one new version consistently in every version location → Acceptance #4

## Design decision

- Sanitize at the single EDINET request function: raise a new error, outside the original exception's handler, so that neither the message, the traceback nor the exception context carries the URL query. `agent-decided` — every EDINET request passes through this function, so sanitizing each caller would leave gaps.
- Use one data rule for all indicators: compute from the latest unbroken run of usable bars. Close-based indicators need a usable close; ATR needs usable high, low and close. NaN, infinity, non-numeric values and non-object rows count as missing; numeric strings stay accepted. `agent-decided` — one rule covers stale windows, invalid numbers and undersized ATR input, and never bridges a gap.
- Report `close` as null, with a warning, when the latest bar has no usable close, even if a top-level `latest_close` is supplied. Otherwise keep the existing precedence. `agent-decided` — the supplied value may be from an earlier day.
- Separate the conventional EMA (alpha 2/(n+1), seeded with the first n-value mean) from Wilder smoothing (alpha 1/n, seeded with the first n-value mean). MACD uses the former; RSI and ATR use the latter. `agent-decided` — these are the textbook definitions. ATR's first true range needs a previous close, so it starts at the second bar.
- Report RSI as unavailable when no price moved in the run, instead of 100/overbought; a run with gains and no losses stays 100. `agent-decided` — 0/0 is undefined.
- Treat a non-finite computed result as unavailable. `agent-decided` — it cannot be represented in valid JSON.
- Keep field names, signal vocabulary and minimum counts (RSI 15, MACD 35, ATR 15, Bollinger 20, SMA n). Bump the indicator logic version tag. `agent-decided` — consumers keep working and can detect the calculation change.
- Remove `ta_client.py`'s own command and its `compute_indicators`. `agent-decided` — they duplicate the calculation with the same defects, are undocumented, have no caller, and the fetch option points to a file that does not ship beside it.
- Release as 3.3.1. `agent-decided` — all changes are fixes, which AGENTS.md rule 6 maps to patch.

## Alternatives considered

- Redact the key wherever an error is printed or stored: rejected, because a missed caller or a traceback would still leak it.
- Skip missing bars and calculate from the remaining prices: rejected, because a recent gap would be hidden.
- Carry the last price forward: rejected, because it invents observations.
- Add an indicator library: rejected, because the script is standard-library only and the formulas are short.
- Detect absent trading days with an exchange calendar: rejected, because the script accepts any market offline and has no calendar.

## Current state evidence

- Forward: `obsidian-finance/skills/technical-analysis/scripts/ta_compute.py` `compute`; `obsidian-finance/skills/data-markets/scripts/edinet_client.py` `_http_get`.
- Reverse: `obsidian-finance/skills/data-markets/scripts/pack_jp.py` runs `edinet_client.py` and copies its stderr into section errors; `obsidian-finance/skills/technical-analysis/SKILL.md` "Indicator computation" documents the output; no packaged caller uses `ta_client.compute_indicators`.
- Error: `_http_get` calls `raise_for_status()`, whose message contains the URL with `Subscription-Key` (reproduced offline with a fake key and HTTP 500); `ta_client.py` `last` returns an older value when the current one is missing.
- Data: `ta_client.py` `ema` uses alpha 1/n seeded with the first value for every indicator. On 250 synthetic closes MACD was 3.4889 against a reference of -0.1042; on 20 closes RSI was 81.85 against 67.02 and ATR 4.7447 against 4.532.
- Boundary: the memo workflow, other markets, `/tmp` paths, caching, `report.py`'s outlook flow and existing notes stay outside this change. A trading day with no row at all is not detected; `as_of` shows the latest row's date.

## UI flows

### Japanese filing data

| case | what the user does | what they see |
|---|---|---|
| success | asks for Japanese filing data with a key configured | the same data as before |
| in progress | waits for the source | the same progress lines as before, with no key |
| empty | asks for a company with no matching filings | the same empty result as before |
| server error | the source answers with an error | an error naming the operation and HTTP status, with no key; they can retry later |
| rejected key | the source rejects the key | a message to check the `EDINET_API_KEY` setting, without its value |
| connection failure | the network fails or times out | an error naming the operation and failure type, with no key; they can retry later |

### Technical indicators

The result is immediate; there is no waiting state.

| case | what the user does | what they see |
|---|---|---|
| success | supplies enough usable daily prices | values and signals for the requested indicators, and no warning |
| recent gap | the latest bar is missing a price or has an invalid one | indicators that need it are null, their signals are `n/a`, and a warning gives the reason; they can supply complete data |
| older gap | a bar further back is missing a price | indicators with enough bars after the gap are reported; the others, such as the 200-day average, are unavailable with a reason |
| too short | supplies too few bars | affected indicators are unavailable, with the available and required counts; they can supply a longer history |
| no movement | all supplied closes are equal | RSI is unavailable because the price did not move |
| empty | supplies no rows | the existing error naming the accepted input keys |
