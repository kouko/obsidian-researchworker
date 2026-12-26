# Fix the finance key leak and technical indicators — spec
intent: 2026-12-26-fix-finance-key-leak-and-indicators@d968950
confirmed-behavior: 2026-12-27 @81af3a5
pre-build-review: required — the change affects credential privacy and the published indicator output contract

## Requirements

REQ-1 — Japanese filing errors never carry the API key
  IF a request to the Japanese filing source fails for any connection or server reason, including an error that the source reports inside an HTTP 200 response, THEN the finance plugin shall report the failed operation and its cause (status or connection-error type) in its output, and shall not include the API key, in raw or URL-encoded form, in any message, output data or saved file → Acceptance #1

REQ-2 — MACD, RSI and ATR follow the standard definitions
  WHEN enough usable prices are supplied, the technical analysis skill shall report MACD(12,26,9), RSI(14) and ATR(14) values that match independently computed reference values for the standard definitions → Acceptance #2

REQ-3 — Unusable recent data makes an indicator unavailable
  IF the most recent consecutive usable bars are fewer than an indicator needs, because of a gap, an invalid number or a short history, or RSI is undefined because prices did not move, or a result is not a finite number, THEN the technical analysis skill shall report that indicator as null, its signal as `n/a` and a warning naming the reason, and shall print valid JSON for every readable input → Acceptance #3

REQ-4 — Other behavior is preserved
  The finance plugin shall keep the Bollinger upper, middle and lower bands and the moving-average values unchanged for complete data, except that %B and the signals may differ from 3.3.0 because they use unrounded values, keep the existing behavior of its other skills, pass the complete package tests, and record one new version consistently in every version location → Acceptance #4

## Design decision

- Sanitize at the single EDINET request function: raise a new error, outside the original exception's handler, so that neither the message, the traceback nor the exception context carries the URL query. `agent-decided` — every EDINET request passes through this function, so sanitizing each caller would leave gaps.
- Recognize an EDINET error body at the same request layer: a top-level `StatusCode` or `metadata.status` other than 200, or a JSON response to a document download. Map it to the same key-free errors as the equivalent HTTP status, never cache it, and treat an error body cached by an earlier version as a cache miss. `agent-decided` — the EDINET API v2 specification (section 3-3) returns 400, 401, 404, 429 and 500 errors with HTTP status 200.
- A command that cannot return a usable result because an EDINET request failed prints a JSON `error` on stdout and exits non-zero, including for 401 and 429, which today exit with only a stderr message. In the filing summary, a failed document download, including 401 or 429, keeps the filing's listing details and reports a key-free nested `error`. `agent-decided` — the pack keeps only the first 500 stderr characters, so progress lines can push the cause out.
- A rejected key (401) stops the scan with an error. A rate limit (429) also stops it: filings already found are kept, and the dates not scanned count as failed. `agent-decided` — further requests would fail or prolong the limit.
- When every scanned date fails, the filing list returns an `error` with the operation and cause. When only some fail, it keeps the filings and adds a `scan_failures` field with the failed-date count and causes; the filing summary carries both through. `agent-decided` — the scan now only prints a stderr line that the pack drops on success, so an outage looks like a company with no filings.
- Use one data rule for all indicators: compute from the latest unbroken run of usable bars. Close-based indicators need a usable close; ATR needs usable high, low and close. NaN, infinity, non-numeric values and non-object rows count as missing; numeric strings stay accepted. `agent-decided` — one rule covers stale windows, invalid numbers and undersized ATR input, and never bridges a gap.
- Report `close` as null, with a warning, when the latest bar has no usable close, even if a top-level `latest_close` is supplied. Otherwise keep the existing precedence, except that a non-numeric or non-finite `latest_close` is ignored with a warning and the latest bar's close is used. `agent-decided` — the supplied value may be from an earlier day or invalid.
- Take `as_of` from the latest row's date, falling back to `latest_date` when the row has none or its date is not finite. `agent-decided` — a supplied older date would hide a missing recent row.
- Replace a non-finite ticker with null, and `as_of` with null when only non-finite dates are supplied, and return a JSON error for a non-object top level or a row container that is not a list. `agent-decided` — these inputs crash or print invalid JSON today.
- Separate the conventional EMA (alpha 2/(n+1), seeded with the first n-value mean) from Wilder smoothing (alpha 1/n, seeded with the first n-value mean). MACD uses the former; RSI and ATR use the latter. `agent-decided` — these are the textbook definitions. ATR's first true range needs a previous close, so it starts at the second bar.
- Report RSI as unavailable when no price moved in the run, instead of 100/overbought; a run with gains and no losses stays 100. Bollinger output for flat prices stays as it is today. `agent-decided` — 0/0 is undefined, and REQ-4 keeps the Bollinger bands unchanged.
- Calculate %B and the signals from unrounded values, and accept that they can differ from 3.3.0. `user-decided` — on 2026-12-27 the user accepted this exception at acceptance, after seeing that 1 of 3,000 sample series at prices of 10 and above, and 90 of 1,500 below 0.1, changed a signal. Restoring the 4-decimal inputs was the rejected option, because rounding can produce wrong signals at low prices.
- Treat a non-finite computed result or a numeric overflow as unavailable. `agent-decided` — it cannot be represented in valid JSON.
- Keep field names, signal vocabulary and minimum counts (RSI 15, MACD 35, ATR 15, Bollinger 20, SMA n). MACD is first defined at 34 closes; 35 is a retained threshold. Keep the `rows_consumed=<n>` token in short-history warnings, bump the indicator logic version tag, and update the skill's formula, warning and version text. `agent-decided` — consumers keep working and can detect the calculation change.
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
- Reverse: `obsidian-finance/skills/data-markets/scripts/pack_jp.py` runs `edinet_client.py` and copies its stderr only on a non-zero exit or an error payload; `obsidian-finance/skills/technical-analysis/SKILL.md` "Indicator computation" documents the output; no packaged caller uses `ta_client.compute_indicators`.
- Error: `_http_get` calls `raise_for_status()`, whose message contains the URL with `Subscription-Key` (reproduced offline with a fake key and HTTP 500); `list_filings` skips each failed date, so an outage returns count 0 without an error; `ta_client.py` `last` returns an older value when the current one is missing.
- Data: `ta_client.py` `ema` uses alpha 1/n seeded with the first value for every indicator. On 250 synthetic closes MACD was 3.4889 against a reference of -0.1042; on 20 closes RSI was 81.85 against 67.02 and ATR 4.7447 against 4.532.
- Boundary: the memo workflow, other markets, `/tmp` paths, caching, `report.py`'s outlook flow and existing notes stay outside this change. A trading day with no row at all is not detected; `as_of` shows the latest row's date. EDINET behavior is checked with simulated responses, not a live key.

## UI flows

### Japanese filing data

| case | what the user does | what they see |
|---|---|---|
| success | asks for Japanese filing data with a key configured | the same data as before |
| in progress | waits for the source | the same progress lines as before, with no key |
| empty | asks for a company with no matching filings | the same empty result as before |
| server error | the source answers with an error | an error naming the operation and HTTP status, with no key; they can retry later |
| some dates failed | asks for filings over a period, and the source fails for part of it | the filings found, plus how many dates failed and why; they can retry later |
| one report cannot be downloaded | asks for a company's filing summary, and one report's download fails | the filing's details without its figures, plus the reason; they can retry later |
| rate limit reached | the source refuses further requests during a long search | the filings found so far, plus how many dates were not searched and why; or an error if nothing could be searched. They can retry after about an hour |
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
| invalid summary price | supplies valid daily prices but an invalid separate latest price | the latest day's close is used, with a warning |
| malformed | supplies readable JSON in the wrong shape | a JSON error naming the expected shape |
| empty | supplies no rows | the existing error naming the accepted input keys |
